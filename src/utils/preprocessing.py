
import sys
import os
import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler, OneHotEncoder, RobustScaler, MinMaxScaler
from sklearn.impute import SimpleImputer, KNNImputer
from sklearn.model_selection import train_test_split
from sklearn.feature_selection import SelectFromModel, RFE, VarianceThreshold
from sklearn.ensemble import RandomForestClassifier
from typing import Tuple, Union, Dict, Optional, List, Any, Set
import warnings
import yaml
from pathlib import Path
import json
import logging
import argparse
import joblib
from datetime import datetime

# Try to import optional dependencies
try:
    from sklearn.experimental import enable_iterative_imputer
    from sklearn.impute import IterativeImputer
    ITERATIVE_IMPUTER_AVAILABLE = True
except ImportError:
    ITERATIVE_IMPUTER_AVAILABLE = False

try:
    from category_encoders import TargetEncoder
    TARGET_ENCODER_AVAILABLE = True
except ImportError:
    TARGET_ENCODER_AVAILABLE = False

try:
    from imblearn.over_sampling import SMOTE, ADASYN
    from imblearn.combine import SMOTETomek, SMOTEENN
    IMBLEARN_AVAILABLE = True
except ImportError:
    IMBLEARN_AVAILABLE = False

# Import data loaders
try:
    from src.utils.dataset_loader import DatasetLoader
except ImportError:
    # Fallback for relative import
    from src.utils.common import get_project_root
    project_root = get_project_root()
    if str(project_root) not in sys.path:
        sys.path.insert(0, str(project_root))
    try:
        from src.utils.dataset_loader import DatasetLoader
    except ImportError as e:
        raise ImportError(f"Failed to import DatasetLoader: {str(e)}")

# Note: dataVisualizer functions are imported lazily in generate_visualizations() to avoid circular import


class DataPreprocessor:
    """
    A robust data preprocessing pipeline for cybersecurity datasets.
    
    This class handles loading, cleaning, encoding, and splitting of cybersecurity
    datasets for machine learning tasks with comprehensive error handling and
    performance optimizations for large datasets.
    
    IMPORTANT: This pipeline is designed to prevent data leakage by:
    1. Splitting data FIRST into train/val/test
    2. Fitting all transformers on TRAINING data only
    3. Transforming all sets using the train-fitted transformers
    
    Version: 3.0 (Fixed all identified issues)
    """
    
    def __init__(self, dataset_name: str, config_path: Optional[str] = None, 
                 random_state: int = 42, logger: Optional[logging.Logger] = None):
        """
        Initialize the data preprocessor.
        
        Args:
            dataset_name: Name of the dataset (NSL-KDD, UNSW-NB15, CICIoT2023)
            config_path: Path to the config YAML file
            random_state: Random seed for reproducible results
            logger: Logger instance for logging (if None, will create one)
            
        Raises:
            FileNotFoundError: If config file is not found
            KeyError: If dataset configuration is not found in config
            ValueError: If split ratios are invalid
        """
        self.dataset_name = dataset_name
        self.random_state = random_state
        self.data = None
        
        # Setup logging using shared utility
        from src.utils.common import setup_logger
        self.logger = logger or setup_logger(f"DataPreprocessor_{self.dataset_name}")
        
        # Load configuration
        self._load_configuration(config_path)
        
        # Initialize transformers and state (will be fitted on training data only)
        self.label_encoders = {}
        self.target_encoders = {}
        self.onehot_encoders = {}
        self.scalers = {}
        self.imputers = {}
        self.feature_selector = None
        self.preprocessing_stats = {}
        
        # Feature tracking for consistent transformation
        self.constant_features_to_drop = []
        self.correlated_features_to_drop = []
        self.selected_features = []
        self.feature_names_after_encoding = []
        self.missing_indicators_cols = []
        
        # Fitted state tracking
        self._is_fitted = False
        
        # Initialize dataset loader
        try:
            self.loader = DatasetLoader(dataset_name, config_path)
        except Exception as e:
            self.logger.error(f"Failed to initialize DatasetLoader: {str(e)}")
            raise
        
        self.logger.info(f"DataPreprocessor initialized for dataset: {dataset_name}")
        self._log_available_features()

    def _log_available_features(self):
        """Log which optional features are available."""
        if not TARGET_ENCODER_AVAILABLE:
            self.logger.warning("category_encoders not installed. TargetEncoder unavailable. Install with: pip install category-encoders")
        if not IMBLEARN_AVAILABLE:
            self.logger.warning("imbalanced-learn not installed. SMOTE unavailable. Install with: pip install imbalanced-learn")
        if not ITERATIVE_IMPUTER_AVAILABLE:
            self.logger.warning("IterativeImputer not available in this sklearn version.")

    def _load_configuration(self, config_path: Optional[str]) -> None:
        """Load and validate configuration from YAML file."""
        from src.utils.common import load_yaml_config, get_dataset_config
        
        # Load config using shared utility
        self.config = load_yaml_config(config_path)
        self.logger.info(f"Loading configuration from: {config_path or 'default location'}")
        
        # Get dataset-specific config using shared utility
        self.dataset_config = get_dataset_config(self.config, self.dataset_name)
        self.common_config = self.config.get('common', {})
        
        # Set dataset parameters with validation
        self._validate_and_set_config()
        
        self.logger.info(f"Successfully loaded configuration for dataset: {self.dataset_name}")

    def _validate_and_set_config(self) -> None:
        """Validate and set configuration parameters."""
        # Required configuration keys
        required_keys = ['target_column']
        for key in required_keys:
            if key not in self.dataset_config:
                raise ValueError(f"Required configuration key '{key}' not found for dataset {self.dataset_name}")
        
        self.target_col = self.dataset_config['target_column']
        self.binary_col = self.dataset_config.get('binary_target_column')
        self.attack_type_col = self.dataset_config.get('attack_type_column')
        
        # Feature types configuration
        self.feature_types = self.dataset_config.get('feature_types', {})
        self.numeric_cols = self.feature_types.get('numeric', [])
        self.categorical_cols = self.feature_types.get('categorical', [])
        self.binary_cols = self.feature_types.get('binary', [])
        
        # Preprocessing configuration (from dataset-specific only)
        dataset_preprocessing = self.dataset_config.get('preprocessing', {})
        if not dataset_preprocessing:
            raise ValueError(
                f"preprocessing configuration is required for dataset '{self.dataset_name}'. "
                f"Please add a complete 'preprocessing' section in the dataset configuration."
            )
        self.preprocessing_config = dataset_preprocessing
        
        # Class imbalance configuration (merged from common and dataset-specific)
        common_class_imbalance = self.common_config.get('class_imbalance', {
            'enabled': False,
            'method': 'smote_tomek'
        })
        dataset_class_imbalance = self.dataset_config.get('class_imbalance', {})
        self.class_imbalance_config = {**common_class_imbalance, **dataset_class_imbalance}
        
        # Feature selection configuration
        self.feature_selection_config = self.common_config.get('feature_selection', {
            'method': 'correlation',
            'multicollinearity_threshold': 0.95,
            'min_variance_threshold': 0.01,
            'importance_threshold': 'median',
            'n_features_rfe': 30,
            'correlation_sample_size': 10000  # For large datasets
        })
        
        # Columns to drop
        self.drop_cols = self.dataset_config.get('drop_columns', [])
        
        # Set split ratios with validation
        self._validate_split_ratios()
        
        # Binary labels configuration
        self.binary_labels_config = self.dataset_config.get('binary_labels', {
            'normal': ['normal', 'benign'],
            'attack': []
        })

    def _validate_split_ratios(self) -> None:
        """Validate and set data split ratios."""
        self.training_size = self.dataset_config.get(
            'train_ratio', 
            self.common_config.get('train_ratio', 0.7)
        )
        self.validation_size = self.dataset_config.get(
            'val_ratio', 
            self.common_config.get('val_ratio', 0.15)
        )
        self.testing_size = self.dataset_config.get(
            'test_ratio', 
            self.common_config.get('test_ratio', 0.15)
        )
        
        # Validate that sizes sum to 1.0
        total = self.training_size + self.validation_size + self.testing_size
        if abs(total - 1.0) > 1e-10:
            raise ValueError(
                f"The sum of training_size ({self.training_size}), "
                f"validation_size ({self.validation_size}), and testing_size "
                f"({self.testing_size}) must equal 1.0. Current sum: {total}"
            )

    def _detect_categorical_columns(self, df: pd.DataFrame, max_categories: int = 50) -> List[str]:
        """
        Automatically detect categorical columns in the data.
        
        Detection is based on data type (object/category) only, not by unique
        value count. This ensures consistent identification of categorical features
        regardless of their cardinality.
        
        Args:
            df: DataFrame to analyze
            max_categories: Not used (kept for API compatibility)
            
        Returns:
            List: Names of categorical columns found in the DataFrame
        """
        # Detection based on data type only
        object_columns = df.select_dtypes(
            include=['object', 'category']
        ).columns.tolist()
        
        # Exclude target columns
        target_columns = self.get_target_columns()
        categorical_columns = [col for col in object_columns if col not in target_columns]
        
        # Print detected categorical columns
        if categorical_columns:
            self.logger.info(f"Detected {len(categorical_columns)} categorical columns by data type: {categorical_columns}")
        else:
            self.logger.info("No categorical columns detected")
        
        return categorical_columns
    
    def get_target_columns(self) -> List[str]:
        """
        Return target and binary target column names.
        
        Returns:
            List of target column names
        """
        cols = []
        if self.target_col:
            cols.append(self.target_col)
        if self.binary_col and self.binary_col != self.target_col:
            cols.append(self.binary_col)
        return cols
    
    def load_data(self, force_reload: bool = False) -> pd.DataFrame:
        """
        Load data using the DatasetLoader.
        
        Args:
            force_reload: If True, forces reloading from raw data even if processed data exists
            
        Returns:
            DataFrame: Loaded and preprocessed data
            
        Raises:
            ValueError: If target column is not found in the dataset
            RuntimeError: If data loading fails
        """
        if self.data is not None and not force_reload:
            self.logger.info("Using cached data")
            return self.data
            
        try:
            # Load data using the DatasetLoader (pass force_reload to respect the flag)
            self.data = self.loader.load(force_reload=force_reload)
            self.logger.info(f"Loaded {self.dataset_name} with shape {self.data.shape}")
            
            # Ensure target columns exist
            if self.target_col not in self.data.columns:
                raise ValueError(f"Target column '{self.target_col}' not found in the dataset")
            
            return self.data
            
        except Exception as e:
            self.logger.error(f"Failed to load data: {str(e)}")
            raise RuntimeError(f"Data loading failed: {str(e)}")
    
    def check_data_integrity(self) -> Dict[str, Union[int, pd.Series]]:
        """
        Check basic data integrity.
        
        Returns:
            Dict: Inspection results including missing and duplicate values
            
        Raises:
            ValueError: If data is not loaded
        """
        if self.data is None:
            raise ValueError("Data not loaded. Please load data first.")
        
        result = {
            "null_count": self.data.isnull().sum().sum(),
            "null_details": self.data.isnull().sum(),
            "duplicate_count": self.data.duplicated().sum(),
            "data_types": self.data.dtypes,
            "shape": self.data.shape,
            "memory_usage_mb": self.data.memory_usage(deep=True).sum() / 1024**2
        }
        
        self.logger.info(f"Data dimensions: {result['shape']}")
        self.logger.info(f"Number of missing values: {result['null_count']}")
        self.logger.info(f"Number of duplicate rows: {result['duplicate_count']}")
        self.logger.info(f"Memory usage: {result['memory_usage_mb']:.2f} MB")
        
        if result['null_count'] > 0:
            self.logger.warning("Missing values detected:")
            null_cols = result['null_details'][result['null_details'] > 0]
            for col, count in null_cols.items():
                self.logger.warning(f"  {col}: {count} missing values")
        
        return result

    # =========================================================================
    # DUPLICATE REMOVAL (Applied before split)
    # =========================================================================


    def generate_visualizations(self, output_dir: str = None, show: bool = False):
        """
        Generate visualizations after preprocessing.

        Args:
            output_dir: Directory to save the visualizations. If None, defaults to
                       data/{dataset_name}/visualizations
            show: Whether to display plots on screen (default: False)
        """
        # Determine output directory
        if output_dir is None:
            from src.utils.common import get_project_root
            project_root = get_project_root()
            output_dir = os.path.join(project_root, "data", self.dataset_name, "visualizations")
        
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
        
        # Lazy import to avoid circular import
        try:
            from src.utils.visualization.dataVisualizer import (
                plot_target_distribution, 
                plot_missing_values, 
                plot_numeric_histograms, 
                plot_numeric_boxplots,  # noqa: boxplots is a valid statistical term
                plot_correlation_heatmap,
                plot_feature_count_progression,
                plot_removed_features_bar,
                plot_class_distribution_compare,
                plot_class_balancing_effect
            )
        except ImportError:
            from src.utils.common import get_project_root
            project_root = get_project_root()
            if str(project_root) not in sys.path:
                sys.path.insert(0, str(project_root))
            from src.utils.visualization.dataVisualizer import (
                plot_target_distribution, 
                plot_missing_values, 
                plot_numeric_histograms, 
                plot_numeric_boxplots, 
                plot_correlation_heatmap,
                plot_feature_count_progression,
                plot_removed_features_bar,
                plot_class_distribution_compare,
                plot_class_balancing_effect
            )

        # Generate visualizations
        if self.data is not None:
            plot_target_distribution(self.data, self.target_col, output_dir, show=show)
            plot_missing_values(self.data, output_dir, show=show)
            plot_numeric_histograms(self.data, output_dir, exclude_cols=self.get_target_columns(), show=show)
            plot_numeric_boxplots(self.data, output_dir, exclude_cols=self.get_target_columns(), show=show)
            plot_correlation_heatmap(self.data, output_dir, exclude_cols=self.get_target_columns(), show=show)

            plot_feature_count_progression(getattr(self, 'preprocessing_stats', {}), output_dir, show=show)
            plot_removed_features_bar(getattr(self, 'constant_features_to_drop', []), 
                                    getattr(self, 'correlated_features_to_drop', []), 
                                    output_dir, show=show)
            plot_class_distribution_compare(self.data[self.target_col], 
                                            self.data[self.target_col], 
                                            self.data[self.target_col], 
                                            output_dir, show=show)
            
            # Plot class balancing effect (will show message if not applied)
            stats = getattr(self, 'preprocessing_stats', {})
            cb_info = stats.get('class_balancing', {})
            if cb_info.get('initial_samples') is not None:
                self.logger.info("Plotting class balancing effect...")
            else:
                self.logger.info("Class balancing was not applied (plotting info message)")
            
            # Try to get class names for the plot
            class_names = None
            try:
                if hasattr(self, '_is_fitted') and self._is_fitted:
                    class_names = self.get_class_names()
                elif hasattr(self, 'label_encoders') and self.target_col in self.label_encoders:
                    le = self.label_encoders[self.target_col]
                    if hasattr(le, 'classes_'):
                        class_names = list(le.classes_)
            except Exception as e:
                self.logger.warning(f"Could not get class names for visualization: {e}")
            
            plot_class_balancing_effect(stats, output_dir, class_names=class_names, show=show)
            
            self.logger.info(f"Visualizations saved to: {output_dir}")
        else:
            self.logger.error("Data is not loaded. Cannot generate visualizations.")

    
    def remove_duplicate_rows(self, keep: str = 'first', subset: Optional[List[str]] = None) -> int:
        """
        Remove duplicate rows from the data.
        
        Args:
            keep: Which duplicate to keep ('first', 'last', or False to drop all)
            subset: Columns to consider for duplicates (default: all except target)
            
        Returns:
            int: Number of rows removed
        """
        if self.data is None:
            raise ValueError("Data not loaded. Please load data first.")
        
        initial_size = len(self.data)
        
        # By default, exclude target column from duplicate detection
        if subset is None:
            subset = [col for col in self.data.columns if col != self.target_col]
        
        self.data.drop_duplicates(subset=subset, keep=keep, inplace=True)
        self.data.reset_index(drop=True, inplace=True)
        
        removed_count = initial_size - len(self.data)
        removal_pct = (removed_count / initial_size) * 100 if initial_size > 0 else 0
        
        self.logger.info(f"Removed {removed_count} duplicate rows ({removal_pct:.1f}%)")
        self.preprocessing_stats['duplicate_rows_removed'] = removed_count
        
        return removed_count

    # =========================================================================
    # DATA SPLITTING (Happens FIRST, before any fitting)
    # =========================================================================
    
    def _validate_stratification(self, y: pd.Series) -> Tuple[bool, List[Tuple[Any, int]]]:
        """
        Validate if stratification is possible for the given labels.
        
        Args:
            y: Target labels
            
        Returns:
            Tuple: (bool, list) - (True if stratification is possible, list of rare classes with their counts)
        """
        value_counts = y.value_counts()
        min_samples = value_counts.min()
        
        # Check if each class has at least 2 samples (required for stratified split)
        can_stratify = min_samples >= 2
        
        # Find rare classes (classes with < 2 samples)
        rare_classes = []
        for class_label, count in value_counts.items():
            if count < 2:
                rare_classes.append((class_label, count))
        
        return can_stratify, rare_classes
 
    def train_valid_test_split(self, X: pd.DataFrame = None, y: pd.Series = None) -> Tuple:
        """
        Split data into training, validation, and test sets while preserving class distribution.
        
        Args:
            X: Features DataFrame (if None, will extract from self.data)
            y: Target Series (if None, will extract from self.data)
        
        Returns:
            Tuple: Contains (X_train, y_train), (X_val, y_val), (X_test, y_test)
            
        Raises:
            ValueError: If data is not loaded or target column not found
        """
        if X is None or y is None:
            if self.data is None:
                raise ValueError("Data not loaded. Please load data first.")
            
            target_col = self.target_col
            
            # Ensure target column exists
            if target_col not in self.data.columns:
                raise ValueError(f"Target column {target_col} not found in data")
            
            # Exclude unwanted columns
            drop_cols = [col for col in self.drop_cols if col in self.data.columns]
            feature_cols = [col for col in self.data.columns if col not in drop_cols + [target_col]]
            
            X = self.data[feature_cols].copy()
            y = self.data[target_col].copy()
        
        self.logger.info(f"Splitting data: {self.training_size:.1%} train, "
                        f"{self.validation_size:.1%} validation, "
                        f"{self.testing_size:.1%} test")
        
        # Check if stratification is possible
        can_stratify, rare_classes = self._validate_stratification(y)
        
        if not can_stratify:
            # Build warning message with rare class details
            # Since split happens before encoding, y contains original class names/values
            rare_class_details = []
            for class_label, count in rare_classes:
                # class_label is the actual value from y (could be string or number)
                class_name = str(class_label)
                percentage = (count / len(y)) * 100
                rare_class_details.append(f"'{class_name}': {count} sample(s) ({percentage:.2f}%)")
            
            rare_classes_str = "; ".join(rare_class_details)
            
            self.logger.warning(
                f"Some classes have only 1 sample, using non-stratified split. "
                f"Rare classes: {rare_classes_str}. "
                f"Consider removing rare classes or collecting more data."
            )
        
        # Initial split into training and the rest
        X_train, X_temp, y_train, y_temp = train_test_split(
            X, y,
            test_size=(self.validation_size + self.testing_size),
            random_state=self.random_state,
            stratify=y if can_stratify else None
        )
        
        # Split the rest into validation and test
        test_ratio = self.testing_size / (self.validation_size + self.testing_size)
        
        # Check stratification for the second split
        can_stratify_val_test, rare_classes_val_test = self._validate_stratification(y_temp)
        
        X_val, X_test, y_val, y_test = train_test_split(
            X_temp, y_temp,
            test_size=test_ratio,
            random_state=self.random_state,
            stratify=y_temp if can_stratify_val_test else None
        )
        
        self.logger.info(
            f"Data split completed: "
            f"Training {X_train.shape}, "
            f"Validation {X_val.shape}, "
            f"Testing {X_test.shape}"
        )
        
        return (X_train, y_train), (X_val, y_val), (X_test, y_test)

    # =========================================================================
    # IMPUTATION (Fit on train only)
    # =========================================================================
    
    def _fit_imputer(self, X_train: pd.DataFrame) -> None:
        """
        Fit imputers on training data only.
        
        Args:
            X_train: Training features DataFrame
        """
        imputation_method = self.preprocessing_config.get('imputation_method', 'simple')
        n_neighbors = self.preprocessing_config.get('imputation_neighbors', 5)
        
        # Separate numeric and categorical columns
        numeric_cols = X_train.select_dtypes(include=[np.number]).columns.tolist()
        categorical_cols = X_train.select_dtypes(include=['object', 'category']).columns.tolist()
        
        # Store column names separately for transformation
        self.imputer_numeric_cols = numeric_cols
        self.imputer_categorical_cols = categorical_cols
        
        # Numeric imputer
        if numeric_cols:
            if imputation_method == 'knn':
                self.imputers['numeric'] = KNNImputer(n_neighbors=n_neighbors)
            elif imputation_method == 'iterative' and ITERATIVE_IMPUTER_AVAILABLE:
                self.imputers['numeric'] = IterativeImputer(random_state=self.random_state)
            else:
                self.imputers['numeric'] = SimpleImputer(strategy='median')
            
            # Only fit if there are missing values
            if X_train[numeric_cols].isnull().sum().sum() > 0:
                self.imputers['numeric'].fit(X_train[numeric_cols])
                self.logger.info(f"Fitted {imputation_method} imputer on {len(numeric_cols)} numeric columns")
        
        # Categorical imputer (always use mode)
        if categorical_cols:
            self.imputers['categorical'] = SimpleImputer(strategy='most_frequent')
            if X_train[categorical_cols].isnull().sum().sum() > 0:
                self.imputers['categorical'].fit(X_train[categorical_cols])
                self.logger.info(f"Fitted mode imputer on {len(categorical_cols)} categorical columns")
        
        # Track columns with missing values for indicator creation
        if self.preprocessing_config.get('add_missing_indicators', False):
            self.missing_indicators_cols = X_train.columns[X_train.isnull().any()].tolist()
            self.logger.info(f"Will add missing indicators for {len(self.missing_indicators_cols)} columns")

    def _transform_imputer(self, X: pd.DataFrame) -> pd.DataFrame:
        """
        Transform data using fitted imputers.
        
        Args:
            X: Features DataFrame to transform
            
        Returns:
            DataFrame: Transformed features
        """
        X = X.copy()
        
        # Add missing indicators if configured
        if self.preprocessing_config.get('add_missing_indicators', False) and self.missing_indicators_cols:
            for col in self.missing_indicators_cols:
                if col in X.columns:
                    X[f'{col}_was_missing'] = X[col].isnull().astype(int)
        
        # Impute numeric columns
        numeric_cols = [c for c in self.imputer_numeric_cols if c in X.columns]
        if numeric_cols and 'numeric' in self.imputers and X[numeric_cols].isnull().sum().sum() > 0:
            X[numeric_cols] = self.imputers['numeric'].transform(X[numeric_cols])
        
        # Impute categorical columns
        categorical_cols = [c for c in self.imputer_categorical_cols if c in X.columns]
        if categorical_cols and 'categorical' in self.imputers and X[categorical_cols].isnull().sum().sum() > 0:
            X[categorical_cols] = self.imputers['categorical'].transform(X[categorical_cols])
        
        return X

    # =========================================================================
    # CATEGORICAL ENCODING (Fit on train only)
    # =========================================================================
        
    def _fit_encoders(self, X_train: pd.DataFrame, y_train: pd.Series = None) -> None:
        """
        Fit categorical encoders using pd.Categorical (TRAIN ONLY).
        """
        self.categorical_maps = {}

        categorical_columns = self._detect_categorical_columns(X_train)
        categorical_columns = [
            col for col in categorical_columns
            if col not in self.get_target_columns()
        ]

        if not categorical_columns:
            self.logger.info("No categorical columns detected")
            return

        self.logger.info(
            f"Fitting pd.Categorical encoders for {len(categorical_columns)} columns"
        )

        for col in categorical_columns:
            categories = (
                X_train[col]
                .astype(str)
                .dropna()
                .unique()
            )
            self.categorical_maps[col] = categories

        self.preprocessing_stats['categorical_columns_encoded'] = len(categorical_columns)

    def _transform_encoders(self, X: pd.DataFrame, y: pd.Series = None) -> pd.DataFrame:
        """
        Transform categorical columns using pd.Categorical (FAST & SAFE).
        """
        if not hasattr(self, 'categorical_maps') or not self.categorical_maps:
            return X

        X = X.copy()

        for col, categories in self.categorical_maps.items():
            if col not in X.columns:
                continue

            X[col] = (
                pd.Categorical(
                    X[col].astype(str),
                    categories=categories
                )
                .codes
                .astype(np.int32)
            )

        return X


    def _fit_target_encoder(self, X_train: pd.DataFrame, y_train: pd.Series) -> None:
        """
        Fit target encoder using sklearn LabelEncoder (TRAIN ONLY).
        """
        # Clean target labels (VERY IMPORTANT)
        y_clean = (
            y_train
            .astype(str)
            .str.strip()
        )

        # Create and fit LabelEncoder
        le = LabelEncoder()
        le.fit(y_clean)
        
        # Store encoder in label_encoders dictionary
        self.label_encoders[self.target_col] = le

        self.logger.info(
            f"Encoded target column '{self.target_col}' "
            f"with {len(le.classes_)} classes"
        )

        # Log mapping if number of classes is small
        if len(le.classes_) <= 20:
            mapping = {str(cls): int(idx) for idx, cls in enumerate(le.classes_)}
            self.logger.info(f"Target encoding mapping: {mapping}")


    def _transform_target(self, y: pd.Series) -> pd.Series:
        """
        Transform target labels using sklearn LabelEncoder (FAST & SAFE).
        """
        if self.target_col not in self.label_encoders:
            return y

        le = self.label_encoders[self.target_col]
        
        # Clean target labels
        y_clean = (
            y
            .astype(str)
            .str.strip()
        )

        # Transform using LabelEncoder
        encoded = le.transform(y_clean)

        return pd.Series(encoded.astype(np.int32), index=y.index)

    # =========================================================================
    # FEATURE SELECTION (Fit on train only)
    # =========================================================================
    
    def _fit_constant_feature_selector(self, X_train: pd.DataFrame, threshold: float = 0.01) -> None:
        """
        Identify constant or near-constant features using training data only.
        
        Args:
            X_train: Training features DataFrame
            threshold: Minimum standard deviation threshold
        """
        target_cols = self.get_target_columns()
        numeric_cols = [
            col for col in X_train.select_dtypes(include=np.number).columns
            if col not in target_cols
        ]
        
        if len(numeric_cols) == 0:
            self.logger.info("No numerical columns to check for constant features")
            return
        
        data_std = X_train[numeric_cols].std()
        self.constant_features_to_drop = data_std[data_std < threshold].index.tolist()
        
        if self.constant_features_to_drop:
            self.logger.info(f"Identified {len(self.constant_features_to_drop)} constant features to remove")
            self.preprocessing_stats['constant_features_removed'] = self.constant_features_to_drop
        else:
            self.logger.info("No constant features found")

    def _fit_correlation_selector(self, X_train: pd.DataFrame, threshold: float = 0.95) -> None:
        """
        Identify highly correlated features using training data only.
        
        Args:
            X_train: Training features DataFrame
            threshold: Correlation threshold for feature removal
        """
        # First remove constant features
        X_train_filtered = X_train.drop(columns=self.constant_features_to_drop, errors='ignore')
        
        target_cols = self.get_target_columns()
        numeric_cols = [
            col for col in X_train_filtered.select_dtypes(include=np.number).columns
            if col not in target_cols
        ]
        
        if len(numeric_cols) < 2:
            self.logger.info("Not enough numerical columns to check correlation")
            return
        
        self.logger.info(f"Checking correlation among {len(numeric_cols)} numerical features")
        
        # For large datasets, use sampling to speed up correlation calculation
        sample_size = self.feature_selection_config.get('correlation_sample_size', 10000)
        if len(X_train_filtered) > sample_size:
            sample_data = X_train_filtered[numeric_cols].sample(n=sample_size, random_state=self.random_state)
            self.logger.info(f"Using sample of {sample_size} rows for correlation calculation")
            corr_matrix = sample_data.corr().abs()
        else:
            corr_matrix = X_train_filtered[numeric_cols].corr().abs()
        
        # Find features with correlation greater than threshold
        to_drop = set()
        for i in range(len(corr_matrix.columns)):
            for j in range(i):
                if corr_matrix.iloc[i, j] > threshold:
                    colname = corr_matrix.columns[i]
                    to_drop.add(colname)
        
        self.correlated_features_to_drop = list(to_drop)
        
        if self.correlated_features_to_drop:
            self.logger.info(f"Identified {len(self.correlated_features_to_drop)} highly correlated features to remove")
            self.preprocessing_stats['correlated_features_removed'] = self.correlated_features_to_drop
        else:
            self.logger.info("No highly correlated features found")

    def _fit_importance_selector(self, X_train: pd.DataFrame, y_train: pd.Series) -> None:
        """
        Fit tree-based feature importance selector on training data.
        
        Args:
            X_train: Training features DataFrame (should be encoded)
            y_train: Training labels (should be encoded)
        """
        method = self.feature_selection_config.get('method', 'correlation')
        
        if method not in ['tree_importance', 'rfe']:
            return
        
        # Ensure all features are numeric
        X_numeric = X_train.select_dtypes(include=[np.number])
        non_numeric_cols = X_train.select_dtypes(exclude=[np.number]).columns.tolist()
        
        if X_numeric.shape[1] == 0:
            self.logger.warning("No numeric features available for importance-based selection")
            return
        
        self.logger.info(f"Fitting {method} feature selector...")
        
        if method == 'tree_importance':
            threshold = self.feature_selection_config.get('importance_threshold', 'median')
            rf = RandomForestClassifier(n_estimators=100, random_state=self.random_state, n_jobs=-1)
            selector = SelectFromModel(rf, threshold=threshold)
            selector.fit(X_numeric, y_train)
            
            # Get selected feature names
            mask = selector.get_support()
            selected_numeric_features = X_numeric.columns[mask].tolist()
            self.selected_features = selected_numeric_features + non_numeric_cols
            self.feature_selector = selector
            self.logger.info(f"Selected {len(selected_numeric_features)}/{X_numeric.shape[1]} numeric features by importance")
            
        elif method == 'rfe':
            n_features = self.feature_selection_config.get('n_features_rfe', 30)
            n_features = min(n_features, X_numeric.shape[1])
            rf = RandomForestClassifier(n_estimators=50, random_state=self.random_state, n_jobs=-1)
            selector = RFE(rf, n_features_to_select=n_features, step=0.1)
            selector.fit(X_numeric, y_train)
            
            mask = selector.get_support()
            selected_numeric_features = X_numeric.columns[mask].tolist()
            self.selected_features = selected_numeric_features + non_numeric_cols
            self.feature_selector = selector
            self.logger.info(f"Selected {len(selected_numeric_features)}/{X_numeric.shape[1]} features by RFE")

    def _transform_feature_selection(self, X: pd.DataFrame) -> pd.DataFrame:
        """
        Apply feature selection to data.
        
        Args:
            X: Features DataFrame
            
        Returns:
            DataFrame: Filtered features
        """
        X_transformed = X.copy()
        
        # Remove constant features
        X_transformed = X_transformed.drop(
            columns=[c for c in self.constant_features_to_drop if c in X_transformed.columns], 
            errors='ignore'
        )
        
        # Remove correlated features
        X_transformed = X_transformed.drop(
            columns=[c for c in self.correlated_features_to_drop if c in X_transformed.columns], 
            errors='ignore'
        )
        
        # Apply importance-based selection if fitted
        if self.selected_features and self.feature_selector is not None:
            # Keep only selected features
            available_selected = [c for c in self.selected_features if c in X_transformed.columns]
            X_transformed = X_transformed[available_selected]
        
        return X_transformed

    # =========================================================================
    # SCALING (Fit on train only, applied before class balancing)
    # =========================================================================
    
    def _fit_scaler(self, X_train: pd.DataFrame) -> None:
        """
        Fit scaler on training data only.
        
        Args:
            X_train: Training features DataFrame
        """
        scaling_method = self.preprocessing_config.get('scaling_method', 'standard')
        
        if scaling_method == 'standard':
            self.scalers['scaler'] = StandardScaler()
        elif scaling_method == 'minmax':
            self.scalers['scaler'] = MinMaxScaler()
        elif scaling_method == 'robust':
            self.scalers['scaler'] = RobustScaler()
        else:
            self.logger.warning(f"Unknown scaling method: {scaling_method}. Using StandardScaler.")
            self.scalers['scaler'] = StandardScaler()
        
        # Fit on training data only
        self.scalers['scaler'].fit(X_train)
        self.logger.info(f"Fitted {scaling_method} scaler on training data")

    def _transform_scaler(self, X: pd.DataFrame) -> pd.DataFrame:
        """
        Transform data using fitted scaler.
        
        Args:
            X: Features DataFrame to transform
            
        Returns:
            DataFrame: Scaled features
        """
        if 'scaler' not in self.scalers:
            return X
        
        X_scaled = self.scalers['scaler'].transform(X)
        X_scaled = pd.DataFrame(X_scaled, columns=X.columns, index=X.index)
        return X_scaled

    # =========================================================================
    # CLASS IMBALANCE HANDLING (Applied to training data only)
    # =========================================================================
    
    def apply_class_balancing(self, X_train: pd.DataFrame, y_train: pd.Series) -> Tuple[pd.DataFrame, pd.Series]:
        """
        Apply class balancing to training data using SMOTEENN.
        
        Args:
            X_train: Training features (should be numeric after encoding)
            y_train: Training labels
            
        Returns:
            Tuple: Resampled (X_train, y_train)
        """
        if not IMBLEARN_AVAILABLE:
            self.logger.warning("imbalanced-learn not installed. Skipping class balancing.")
            return X_train, y_train
        
        initial_shape = X_train.shape[0]
        
        try:
            # Use SMOTEENN
            sampler = SMOTEENN(random_state=self.random_state)
            X_resampled, y_resampled = sampler.fit_resample(X_train, y_train)
            
            # Convert back to DataFrame/Series
            X_resampled = pd.DataFrame(X_resampled, columns=X_train.columns, index=range(len(X_resampled)))
            y_resampled = pd.Series(y_resampled, name=y_train.name)
            
            final_shape = X_resampled.shape[0]
            self.logger.info(f"Class balancing with SMOTEENN: {initial_shape} -> {final_shape} samples")
            
            # Log class distribution
            class_dist = y_resampled.value_counts().to_dict()
            self.logger.info(f"Class distribution after resampling: {class_dist}")
            
            self.preprocessing_stats['class_balancing'] = {
                'method': 'SMOTEENN',
                'initial_samples': initial_shape,
                'final_samples': final_shape,
                'class_distribution': class_dist
            }
            
            return X_resampled, y_resampled
            
        except Exception as e:
            self.logger.error(f"Class balancing failed: {str(e)}. Returning original data.")
            import traceback
            self.logger.error(traceback.format_exc())
            return X_train, y_train

    # =========================================================================
    # HELPER METHODS
    # =========================================================================
    
    def _ensure_dataframe(self, data: Union[pd.DataFrame, np.ndarray], 
                         feature_names: Optional[List[str]], 
                         split_name: str) -> pd.DataFrame:
        """
        Convert numpy array to DataFrame with proper column names.
        
        Args:
            data: DataFrame or numpy array to convert
            feature_names: List of feature names to use (if available)
            split_name: Name of the split (for logging)
            
        Returns:
            DataFrame: Converted DataFrame with proper column names
        """
        if isinstance(data, pd.DataFrame):
            return data
        
        # Try to use provided feature names if they match the shape
        if feature_names and len(feature_names) == data.shape[1]:
            return pd.DataFrame(data, columns=feature_names)
        else:
            # Fallback to generic feature names
            return pd.DataFrame(data, columns=[f'feature_{i}' for i in range(data.shape[1])])
    
    def _create_binary_labels(self, series: pd.Series) -> pd.Series:
        """
        Convert labels to binary format (0 for normal, 1 for attack).
        
        This method supports both numeric labels (0/1) and text-based labels.
        Text labels are matched against configuration-defined normal and attack
        label lists. Unmatched labels default to attack (1).
        
        Args:
            series: Series containing labels to convert
            
        Returns:
            Series: Binary labels (0 for normal, 1 for attack)
        """
        # Prepare text-based normal/attack lists from config
        normal_labels = [str(label).lower() for label in self.binary_labels_config.get('normal', ['normal', 'benign'])]
        attack_labels = [str(label).lower() for label in self.binary_labels_config.get('attack', ['attack'])]

        def label_mapper(value):
            """
            Map a single label value to binary format.
            
            Handles both numeric (0/1) and text-based labels by checking
            against configured normal and attack label lists.
            """
            # Handle numeric values (including string numbers like "0", "1")
            try:
                num_val = float(value)
                if num_val == 0:
                    return 0  # 0 = normal
                elif num_val == 1:
                    return 1  # 1 = attack
                # If numeric but not 0 or 1, treat as attack
                return 1
            except (ValueError, TypeError):
                pass  # Not numeric, treat as text
            
            # Handle text-based labels
            str_val = str(value).strip().lower()
            
            # Check if it's a normal label
            if str_val in normal_labels:
                return 0
            
            # Check if it's an attack label (if specified in config)
            if attack_labels and str_val in attack_labels:
                return 1
            
            # Default: if not normal, consider it attack
            return 1

        return series.apply(label_mapper)


    def remove_duplicate_columns(self, X: pd.DataFrame) -> pd.DataFrame:
        """
        Remove duplicate columns from the data.
        
        Identifies and removes columns with identical names, keeping only
        the first occurrence. This prevents issues with feature selection
        and model training.
        
        Args:
            X: Features DataFrame
            
        Returns:
            DataFrame: DataFrame with duplicate columns removed
        """
        duplicate_cols = X.columns[X.columns.duplicated()].tolist()
        
        if duplicate_cols:
            X = X.loc[:, ~X.columns.duplicated()]
            self.logger.info(f"Removed {len(duplicate_cols)} duplicate columns: {duplicate_cols}")
            self.preprocessing_stats['duplicate_columns_removed'] = duplicate_cols
        
        return X
    
    def _get_output_paths(self) -> Dict[str, str]:
        """
        Get output paths for processed data within the project directory.
        
        Creates the necessary directory structure and returns a dictionary
        mapping file types to their corresponding file paths. The directory
        structure follows: data/{dataset_name}/processed/{split}/
        
        Returns:
            Dict: Mapping of file type to file path (e.g., 'train_features' -> path)

        Raises:
            OSError: If directory creation fails
        """
        try:
            self.logger.info(f"Preparing output paths for dataset: {self.dataset_name}")
            
            # Get project root directory using shared utility
            from src.utils.common import get_project_root
            project_root = get_project_root()
            
            # Create the base output directory
            output_base = os.path.join(project_root, 'data', self.dataset_name, 'processed')
            output_base = os.path.normpath(output_base)
            
            self.logger.info(f"Output directory: {output_base}")
            
            # Create the directory structure
            os.makedirs(output_base, exist_ok=True)
            
            # Create subdirectories
            subdirs = ['train', 'val', 'test']
            paths = {}
            
            for subdir in subdirs:
                dir_path = os.path.join(output_base, subdir)
                os.makedirs(dir_path, exist_ok=True)
                
                # Set up file paths
                paths[f'{subdir}_features'] = os.path.join(dir_path, f'X_{subdir}.pkl')
                paths[f'{subdir}_normal_features'] = os.path.join(dir_path, f'X_{subdir}_normal.pkl')
                paths[f'{subdir}_labels'] = os.path.join(dir_path, f'y_{subdir}.pkl')
                paths[f'{subdir}_labels_binary'] = os.path.join(dir_path, f'y_{subdir}_binary.pkl')
            
            # Metadata and additional paths
            paths['processed_root'] = output_base
            paths['feature_names'] = os.path.join(output_base, 'feature_names.json')
            paths['label_mappings'] = os.path.join(output_base, 'label_mappings.json')
            paths['preprocessing_stats'] = os.path.join(output_base, 'preprocessing_stats.json')
            paths['encoders'] = os.path.join(output_base, 'encoders.joblib')
            paths['config'] = os.path.join(output_base, 'preprocessing_config.json')
            paths['transformers'] = os.path.join(output_base, 'transformers.joblib')
            
            return paths
            
        except Exception as e:
            self.logger.error(f"Failed to create output directories: {str(e)}")
            raise
        
    def _save_processed_data(self, X_train: pd.DataFrame, X_val: pd.DataFrame, X_test: pd.DataFrame,
                            y_train: pd.Series, y_val: pd.Series, y_test: pd.Series) -> None:
        """
        Save processed data to disk with comprehensive metadata.
        
        Saves features, labels (both original and binary), and normal-only
        subsets for each split (train/val/test). Also saves metadata including
        feature names, label mappings, and preprocessing statistics.
        
        Args:
            X_train, X_val, X_test: Feature DataFrames for each split
            y_train, y_val, y_test: Label Series for each split
            
        Raises:
            OSError: If file writing fails
        """
        # Create binary labels
        y_train_binary = self._create_binary_labels(y_train)
        y_val_binary = self._create_binary_labels(y_val)
        y_test_binary = self._create_binary_labels(y_test)

        # Get normal data (for anomaly detection)
        X_train_normal = X_train[y_train_binary == 0]
        X_val_normal = X_val[y_val_binary == 0]
        X_test_normal = X_test[y_test_binary == 0]
        
        # Get output paths
        paths = self._get_output_paths()
        
        try:
            # Ensure DataFrames for saving (preserve column names)
            feature_names = getattr(self, 'feature_names_after_encoding', None)
            X_train = self._ensure_dataframe(X_train, feature_names, 'train')
            X_val = self._ensure_dataframe(X_val, feature_names, 'val')
            X_test = self._ensure_dataframe(X_test, feature_names, 'test')
            
            # Save features
            X_train.to_pickle(paths['train_features'])
            X_val.to_pickle(paths['val_features'])
            X_test.to_pickle(paths['test_features'])
            
            # Save normal features (for anomaly detection)
            if len(X_train_normal) > 0:
                X_train_normal = self._ensure_dataframe(X_train_normal, feature_names, 'train_normal')
                X_train_normal.to_pickle(paths['train_normal_features'])
            
            if len(X_val_normal) > 0:
                X_val_normal = self._ensure_dataframe(X_val_normal, feature_names, 'val_normal')
                X_val_normal.to_pickle(paths['val_normal_features'])
            
            if len(X_test_normal) > 0:
                X_test_normal = self._ensure_dataframe(X_test_normal, feature_names, 'test_normal')
                X_test_normal.to_pickle(paths['test_normal_features'])
            
            # Ensure Series for labels (convert numpy arrays to Series)
            y_train = pd.Series(y_train, name=self.target_col) if isinstance(y_train, np.ndarray) else y_train
            y_val = pd.Series(y_val, name=self.target_col) if isinstance(y_val, np.ndarray) else y_val
            y_test = pd.Series(y_test, name=self.target_col) if isinstance(y_test, np.ndarray) else y_test
            
            # Save labels
            y_train.to_pickle(paths['train_labels'])
            y_val.to_pickle(paths['val_labels'])
            y_test.to_pickle(paths['test_labels'])
            
            # Save binary labels
            y_train_binary.to_pickle(paths['train_labels_binary'])
            y_val_binary.to_pickle(paths['val_labels_binary'])
            y_test_binary.to_pickle(paths['test_labels_binary'])
            
            # Save metadata
            self._save_metadata(paths, X_train)
            
            # Save all transformers
            self._save_transformers(paths)
            
            self.logger.info(f"Processed data saved to: {paths['processed_root']}")
            
        except Exception as e:
            self.logger.error(f"Failed to save processed data: {str(e)}")
            import traceback
            self.logger.error(traceback.format_exc())
            raise

    def _save_metadata(self, paths: Dict[str, str], X_train: pd.DataFrame) -> None:
        """
        Save preprocessing metadata and configurations to disk.
        
        This method saves feature names, label mappings, preprocessing statistics,
        and configuration summaries in JSON format for later reference and
        reproducibility.
        
        Args:
            paths: Dictionary mapping file types to file paths
            X_train: Training features DataFrame (used to extract feature names)
        """
        try:
            # Save feature names
            feature_names = list(X_train.columns)
            
            with open(paths['feature_names'], 'w', encoding='utf-8') as f:
                json.dump(feature_names, f, ensure_ascii=False, indent=2)
            
            # Save label mappings
            label_mappings = {}
            # Save from label_encoders (sklearn LabelEncoder)
            for col, le in self.label_encoders.items():
                if hasattr(le, 'classes_'):
                    mapping = {str(cls): int(idx) for idx, cls in enumerate(le.classes_)}
                    label_mappings[col] = mapping
            
            with open(paths['label_mappings'], 'w', encoding='utf-8') as f:
                json.dump(label_mappings, f, ensure_ascii=False, indent=2)
            
            # Save preprocessing statistics
            stats = {
                'dataset': self.dataset_name,
                'timestamp': datetime.now().isoformat(),
                'preprocessing_stats': self.preprocessing_stats,
                'data_shape_before_preprocessing': getattr(self, 'initial_shape', None),
                'data_shape_after_preprocessing': X_train.shape,
                'random_state': int(self.random_state),
                'pipeline_version': '3.0',  # Fixed version with all issues resolved
                'features_removed': {
                    'constant': self.constant_features_to_drop,
                    'correlated': self.correlated_features_to_drop
                },
                'features_selected': self.selected_features if self.selected_features else 'all'
            }
            
            # Convert numpy types to native Python types for JSON serialization
            def convert_numpy_types(obj):
                """
                Recursively convert numpy types to native Python types.
                
                This is necessary because JSON serialization doesn't support
                numpy types directly.
                """
                if isinstance(obj, np.integer):
                    return int(obj)
                elif isinstance(obj, np.floating):
                    return float(obj)
                elif isinstance(obj, np.ndarray):
                    return obj.tolist()
                elif isinstance(obj, dict):
                    return {key: convert_numpy_types(value) for key, value in obj.items()}
                elif isinstance(obj, list):
                    return [convert_numpy_types(item) for item in obj]
                elif isinstance(obj, tuple):
                    return tuple(convert_numpy_types(item) for item in obj)
                return obj
            
            stats = convert_numpy_types(stats)
            
            with open(paths['preprocessing_stats'], 'w', encoding='utf-8') as f:
                json.dump(stats, f, ensure_ascii=False, indent=2)
            
            # Save configuration
            config_summary = {
                'dataset_config': self.dataset_config,
                'preprocessing_config': self.preprocessing_config,
                'class_imbalance_config': self.class_imbalance_config,
                'feature_selection_config': self.feature_selection_config,
                'split_ratios': {
                    'train': self.training_size,
                    'val': self.validation_size,
                    'test': self.testing_size
                }
            }
            
            with open(paths['config'], 'w', encoding='utf-8') as f:
                json.dump(config_summary, f, ensure_ascii=False, indent=2)
                
            self.logger.info("Metadata saved successfully")
            
        except Exception as e:
            self.logger.warning(f"Failed to save metadata: {str(e)}")

    def _save_transformers(self, paths: Dict[str, str]) -> None:
        """
        Save all fitted transformers for inference.
        
        Saves encoders, imputers, scalers, and feature selectors that were
        fitted during training. These transformers are needed to preprocess
        new data in the same way as the training data.
        
        Args:
            paths: Dictionary mapping file types to file paths
        """
        transformers = {
            'label_encoders': self.label_encoders,
            'target_encoders': self.target_encoders,
            'onehot_encoders': self.onehot_encoders,
            'imputers': self.imputers,
            'scalers': self.scalers,
            'feature_selector': self.feature_selector,
            'constant_features_to_drop': self.constant_features_to_drop,
            'correlated_features_to_drop': self.correlated_features_to_drop,
            'selected_features': self.selected_features,
            'missing_indicators_cols': self.missing_indicators_cols,
            'imputer_numeric_cols': getattr(self, 'imputer_numeric_cols', []),
            'imputer_categorical_cols': getattr(self, 'imputer_categorical_cols', [])
        }
        
        joblib.dump(transformers, paths['transformers'])
        
        # Also save encoders separately for backward compatibility
        if self.label_encoders:
            joblib.dump(self.label_encoders, paths['encoders'])

    def validate_preprocessing(self, X_train: pd.DataFrame, X_val: pd.DataFrame, X_test: pd.DataFrame, 
                             y_train: pd.Series, y_val: pd.Series, y_test: pd.Series) -> Dict[str, bool]:
        """
        Validate the preprocessing results for data quality and consistency.
        
        Args:
            X_train, X_val, X_test: Feature sets
            y_train, y_val, y_test: Label sets
            
        Returns:
            Dict: Validation results
        """
        validation_results = {}
        
        # Convert to DataFrames if needed
        if isinstance(X_train, np.ndarray):
            X_train = pd.DataFrame(X_train)
        if isinstance(X_val, np.ndarray):
            X_val = pd.DataFrame(X_val)
        if isinstance(X_test, np.ndarray):
            X_test = pd.DataFrame(X_test)
        
        # Check for missing values
        validation_results['no_missing_values'] = all(
            df.isnull().sum().sum() == 0 
            for df in [X_train, X_val, X_test]
        )
        
        # Check feature consistency
        validation_results['consistent_features'] = (
            X_train.shape[1] == X_val.shape[1] == X_test.shape[1]
        )
        
        # Check for new classes in validation/test sets
        train_classes = set(pd.Series(y_train).unique())
        val_classes = set(pd.Series(y_val).unique())
        test_classes = set(pd.Series(y_test).unique())
        
        validation_results['no_new_classes_in_val'] = val_classes.issubset(train_classes)
        validation_results['no_new_classes_in_test'] = test_classes.issubset(train_classes)
        
        # Check for duplicates between train and test (data leakage check)
        if isinstance(X_train, pd.DataFrame) and isinstance(X_test, pd.DataFrame):
            # Use hashing for efficient comparison of large datasets
            try:
                # Create hash of each row for comparison
                train_hashes = pd.util.hash_pandas_object(X_train, index=False).values
                test_hashes = pd.util.hash_pandas_object(X_test, index=False).values
                
                # Check for intersection between train and test sets
                train_hash_set = set(train_hashes)
                test_hash_set = set(test_hashes)
                overlap = len(train_hash_set.intersection(test_hash_set))
                
                validation_results['no_train_test_overlap'] = overlap == 0
                if overlap > 0:
                    self.logger.warning(
                        f"Potential data leakage: {overlap} overlapping samples found between train and test sets"
                    )
            except Exception:
                # Fallback to sample-based check if hashing fails
                sample_size = min(1000, len(X_train), len(X_test))
                train_sample = X_train.head(sample_size).values.tolist()
                test_sample = X_test.head(sample_size).values.tolist()
                overlap = len(set(map(tuple, train_sample)) & set(map(tuple, test_sample)))
                validation_results['no_train_test_overlap'] = overlap == 0
                if overlap > 0:
                    self.logger.warning(
                        f"Potential data leakage: {overlap} overlapping samples found in sample check"
                    )
        else:
            validation_results['no_train_test_overlap'] = True
        
        # Check data types - all should be numeric after encoding
        validation_results['all_numeric'] = all(
            df.select_dtypes(include=[np.number]).shape[1] == df.shape[1]
            for df in [X_train, X_val, X_test]
        )
        
        # Log validation results
        for check, result in validation_results.items():
            status = "PASS" if result else "FAIL"
            level = logging.INFO if result else logging.WARNING
            self.logger.log(level, f"Validation check {check}: {status}")
        
        # Overall validation
        all_passed = all(validation_results.values())
        validation_results['overall_validation_passed'] = all_passed
        
        if all_passed:
            self.logger.info("All validation checks passed")
        else:
            self.logger.warning("Some validation checks failed")
        
        return validation_results

    # =========================================================================
    # LOAD SAVED DATA AND TRANSFORMERS (For inference)
    # =========================================================================
    
    def load_transformers(self) -> None:
        """
        Load saved transformers from disk.
        
        Raises:
            FileNotFoundError: If transformers file not found
        """
        paths = self._get_output_paths()
        transformers_path = paths['transformers']
        
        if not os.path.exists(transformers_path):
            raise FileNotFoundError(f"Transformers not found at: {transformers_path}")
        
        transformers = joblib.load(transformers_path)
        
        # Load all transformers
        self.label_encoders = transformers.get('label_encoders', {})
        self.target_encoders = transformers.get('target_encoders', {})
        self.onehot_encoders = transformers.get('onehot_encoders', {})
        self.imputers = transformers.get('imputers', {})
        self.scalers = transformers.get('scalers', {})
        self.feature_selector = transformers.get('feature_selector', None)
        self.constant_features_to_drop = transformers.get('constant_features_to_drop', [])
        self.correlated_features_to_drop = transformers.get('correlated_features_to_drop', [])
        self.selected_features = transformers.get('selected_features', [])
        self.missing_indicators_cols = transformers.get('missing_indicators_cols', [])
        self.imputer_numeric_cols = transformers.get('imputer_numeric_cols', [])
        self.imputer_categorical_cols = transformers.get('imputer_categorical_cols', [])
        
        # Load feature names
        feature_names_path = paths['feature_names']
        if os.path.exists(feature_names_path):
            with open(feature_names_path, 'r', encoding='utf-8') as f:
                self.feature_names_after_encoding = json.load(f)
        
        self._is_fitted = True
        self.logger.info(f"Loaded transformers from: {transformers_path}")

    def get_class_names(self, target_column: Optional[str] = None) -> List[str]:
        """
        Get class names from the target column encoder.
        
        Args:
            target_column: Optional target column name. If None, uses configured target_column.
        
        Returns:
            List[str]: List of class names ordered by encoded indices.
        
        Raises:
            RuntimeError: If transformers are not loaded
            ValueError: If target column encoder not found
        """
        if not hasattr(self, '_is_fitted') or not self._is_fitted:
            self.load_transformers()
        
        target_col = target_column or self.target_col
        
        # Get from label_encoders (sklearn LabelEncoder)
        if target_col in self.label_encoders:
            le = self.label_encoders[target_col]
            if hasattr(le, 'classes_'):
                return list(le.classes_)
            else:
                raise ValueError(f"Label encoder for '{target_col}' does not have 'classes_' attribute")
        
        # Try to get from label_mappings.json as fallback
        paths = self._get_output_paths()
        label_mappings_path = paths.get('label_mappings')
        if label_mappings_path and os.path.exists(label_mappings_path):
            try:
                with open(label_mappings_path, 'r', encoding='utf-8') as f:
                    label_mappings = json.load(f)
                    if target_col in label_mappings:
                        # Reverse the mapping to get class names
                        mapping = label_mappings[target_col]
                        # Create sorted list of class names by their encoded index
                        sorted_classes = sorted(mapping.items(), key=lambda x: x[1])
                        return [cls for cls, idx in sorted_classes]
            except Exception as e:
                self.logger.warning(f"Could not load label mappings: {e}")
        
        raise ValueError(f"Label encoder not found for '{target_col}'. Available encoders: {list(self.label_encoders.keys())}")
    def load_processed_data(
        self, 
        split: str = 'all'
    ) -> Dict[str, Tuple[np.ndarray, np.ndarray, Optional[np.ndarray]]]:
   

        paths = self._get_output_paths()
        splits = {}

        split_names = [split] if split != 'all' else ['train', 'val', 'test']

        for split_name in split_names:
            features_path = paths[f'{split_name}_features']
            labels_path = paths[f'{split_name}_labels']
            binary_labels_path = paths.get(f'{split_name}_labels_binary')

            if not os.path.exists(features_path):
                raise FileNotFoundError(f"Features file not found: {features_path}")
            if not os.path.exists(labels_path):
                raise FileNotFoundError(f"Labels file not found: {labels_path}")

            # Load DataFrames
            X_df = pd.read_pickle(features_path)
            y_df = pd.read_pickle(labels_path)

            # Convert to NumPy
            X = X_df.values
            y = y_df.values

            # Optional binary labels
            if binary_labels_path and os.path.exists(binary_labels_path):
                y_binary_df = pd.read_pickle(binary_labels_path)
                y_binary = y_binary_df.values
            else:
                y_binary = None

            splits[split_name] = (X, y, y_binary)

            self.logger.info(
                f"Loaded {split_name} data: {X.shape}, binary: {y_binary is not None}"
            )

        return splits



    def is_preprocessing_complete(self) -> bool:
        """
        Check if preprocessing has been completed and data is saved.
        
        Returns:
            bool: True if all required files exist
        """
        paths = self._get_output_paths()
        
        required_files = [
            paths['transformers'],
            paths['feature_names'],
            paths['train_features'],
            paths['train_labels'],
            paths['val_features'],
            paths['val_labels'],
            paths['test_features'],
            paths['test_labels']
        ]
        
        return all(os.path.exists(f) for f in required_files)

    # =========================================================================
    # TRANSFORM NEW DATA (For inference)
    # =========================================================================
    
    def transform(self, new_data: pd.DataFrame) -> pd.DataFrame:
        """
        Apply the full preprocessing pipeline to new data.
        
        This method applies the same transformations that were fitted during training:
        1. Remove constant/correlated features
        2. Imputation
        3. Categorical encoding
        4. Feature selection
        5. Column alignment
        6. Scaling
        
        Args:
            new_data: DataFrame with raw data (same structure as training data)
            
        Returns:
            DataFrame: Preprocessed data ready for model prediction
            
        Raises:
            RuntimeError: If transformers are not loaded
        """
        if not self._is_fitted:
            raise RuntimeError("Transformers not loaded. Call load_transformers() first.")
        
        X = new_data.copy()
        
        # STEP 1: Remove constant and correlated features
        features_to_drop = [
            c for c in self.constant_features_to_drop + self.correlated_features_to_drop 
            if c in X.columns
        ]
        X = X.drop(columns=features_to_drop, errors='ignore')
        
        # STEP 2: Imputation for numeric columns
        if 'numeric' in self.imputers and self.imputer_numeric_cols:
            numeric_imputer = self.imputers['numeric']
            for col in self.imputer_numeric_cols:
                if col in X.columns and X[col].isnull().any():
                    X[col] = numeric_imputer.transform(X[[col]])
        
        # STEP 2.5: Imputation for categorical columns
        if 'categorical' in self.imputers and self.imputer_categorical_cols:
            categorical_imputer = self.imputers['categorical']
            for col in self.imputer_categorical_cols:
                if col in X.columns and X[col].isnull().any():
                    X[col] = categorical_imputer.transform(X[[col]]).ravel()
        
        # STEP 3: Categorical encoding using fitted label encoders
        for col, le in self.label_encoders.items():
            if col in X.columns:
                # Handle unseen categories by mapping them to a special value
                unseen_value = len(le.classes_)
                X[col] = X[col].astype(str).apply(
                    lambda x: le.transform([x])[0] if x in le.classes_ else unseen_value
                )
        
        # STEP 4: Feature selection - keep only selected features
        if self.selected_features:
            available_features = [f for f in self.selected_features if f in X.columns]
            X = X[available_features]
            # Add missing features with zeros to maintain feature count
            for feat in self.selected_features:
                if feat not in X.columns:
                    X[feat] = 0
        
        # Apply tree-based feature selector if available
        if self.feature_selector is not None:
            X_numeric = X.select_dtypes(include=[np.number])
            if X_numeric.shape[1] > 0:
                try:
                    X_selected = self.feature_selector.transform(X_numeric)
                    selected_cols = X_numeric.columns[self.feature_selector.get_support()]
                    X = pd.DataFrame(X_selected, columns=selected_cols, index=X.index)
                except Exception as e:
                    self.logger.warning(f"Feature selector failed: {e}, using all features")
        
        # STEP 5: Align columns with expected feature names from training
        if hasattr(self, 'feature_names_after_encoding') and self.feature_names_after_encoding:
            # Add missing columns with zeros to match training feature set
            for col in self.feature_names_after_encoding:
                if col not in X.columns:
                    X[col] = 0
            # Reorder columns to match training order
            X = X[self.feature_names_after_encoding]
        
        # STEP 6: Coerce remaining object types to numeric and fill NaN values
        for c in X.columns:
            if X[c].dtype == object:
                X[c] = pd.to_numeric(X[c], errors='coerce')
        X = X.fillna(0)
        
        # STEP 7: Apply scaling transformation
        if 'scaler' in self.scalers:
            scaler = self.scalers['scaler']
            X_scaled = scaler.transform(X)
            X = pd.DataFrame(X_scaled, columns=X.columns, index=X.index)
            self.logger.debug("Applied scaler transformation")
        
        return X

    def transform_to_array(self, new_data: pd.DataFrame) -> np.ndarray:
        """
        Apply preprocessing and return as numpy array (for model prediction).
        
        Args:
            new_data: DataFrame with raw data
            
        Returns:
            np.ndarray: Preprocessed data as numpy array
        """
        X_processed = self.transform(new_data)
        return X_processed.values.astype(float)

    # =========================================================================
    # MAIN PIPELINE (Restructured to prevent data leakage)
    # =========================================================================

    def process_and_save_data(self, force_reload: bool = False) -> bool:
        """
        Run the full preprocessing pipeline and save the processed data.
        
        IMPORTANT: This pipeline is designed to prevent data leakage:
        1. Load data and remove duplicates
        2. Split into train/val/test FIRST
        3. Fit all transformers on TRAINING data only
        4. Transform all sets using train-fitted transformers
        5. Apply class balancing to training data only
        
        Args:
            force_reload: If True, forces reloading from raw data even if processed data exists
            
        Returns:
            bool: True if preprocessing was successful, False otherwise
        """
        try:
            self.logger.info("=" * 60)
            self.logger.info("Starting preprocessing pipeline (v3.0 - All Issues Fixed)")
            self.logger.info("=" * 60)
            self.logger.info(f"Preprocessing config used: {self.preprocessing_config}")
            
            # =========================================================
            # STEP 1: Load data
            # =========================================================
            self.logger.info("STEP 1: Loading data...")
            self.load_data(force_reload=force_reload)
            self.initial_shape = self.data.shape
            
            # Perform data quality checks
            integrity_report = self.check_data_integrity()
            
            # =========================================================
            # STEP 2: Remove duplicate ROWS (before split)
            # =========================================================
            self.logger.info("STEP 2: Removing duplicate rows...")
            if self.preprocessing_config.get('remove_duplicates', True):
                self.remove_duplicate_rows()
            
            # =========================================================
            # STEP 3: SPLIT DATA FIRST (Critical for preventing leakage)
            # =========================================================
            self.logger.info("STEP 3: Splitting data into train/val/test...")
            (X_train, y_train), (X_val, y_val), (X_test, y_test) = self.train_valid_test_split()
            
            self.logger.info(f"  Train: {X_train.shape}, Val: {X_val.shape}, Test: {X_test.shape}")
            
            # =========================================================
            # STEP 4: Fit target encoder on train labels
            # =========================================================
            self.logger.info("STEP 4: Encoding target variable...")
            self._fit_target_encoder(X_train, y_train)
            y_train = self._transform_target(y_train)
            y_val = self._transform_target(y_val)
            y_test = self._transform_target(y_test)
            
            # =========================================================
            # STEP 5: Fit imputers on training data only
            # =========================================================
            from src.utils.pattern_helpers import conditional_fit_transform
            X_train, X_val, X_test = conditional_fit_transform(
                enabled=self.preprocessing_config.get('enable_imputation', True),
                fit_func=self._fit_imputer,
                transform_func=self._transform_imputer,
                X_train=X_train,
                X_val=X_val,
                X_test=X_test,
                step_name="STEP 5: Fitting and applying imputers",
                logger=self.logger
            )
                
            # =========================================================
            # STEP 6: Fit encoders on training data only
            # =========================================================
            self.logger.info("STEP 6: Fitting and applying categorical encoders...")
            # Encoders need y_train/y_val/y_test, so we handle manually
            self._fit_encoders(X_train, y_train)
            X_train = self._transform_encoders(X_train, y_train)
            X_val = self._transform_encoders(X_val, y_val)
            X_test = self._transform_encoders(X_test, y_test)
            
            # Store feature names after encoding
            self.feature_names_after_encoding = list(X_train.columns)
            
            # Remove duplicate columns using shared utility
            from src.utils.pattern_helpers import apply_to_splits
            X_train, X_val, X_test = apply_to_splits(
                self.remove_duplicate_columns,
                X_train, X_val, X_test
            )
            
            # =========================================================
            # STEP 7: Fit feature selection on training data only
            # =========================================================
            if self.preprocessing_config.get('enable_feature_selection', True):
                self.logger.info("STEP 7: Fitting and applying feature selection...")
                
                # Constant features
                if self.preprocessing_config.get('remove_constant_features', True):
                    threshold = self.feature_selection_config.get('min_variance_threshold', 0.01)
                    self._fit_constant_feature_selector(X_train, threshold)
                
                # Correlated features
                if self.preprocessing_config.get('remove_correlated_features', True):
                    threshold = self.feature_selection_config.get('multicollinearity_threshold', 0.95)
                    self._fit_correlation_selector(X_train, threshold)
                
                # Apply feature selection using shared utility
                from src.utils.pattern_helpers import apply_to_splits
                X_train, X_val, X_test = apply_to_splits(
                    self._transform_feature_selection,
                    X_train, X_val, X_test
                )
                
                # Tree-based feature selection (optional)
                feature_method = self.feature_selection_config.get('method', 'correlation')
                if feature_method in ['tree_importance', 'rfe']:
                    # Ensure numeric data
                    X_train_numeric = X_train.select_dtypes(include=[np.number])
                    if X_train_numeric.shape[1] > 0:
                        self._fit_importance_selector(X_train_numeric, y_train)
                        X_train = self._transform_feature_selection(X_train)
                        X_val = self._transform_feature_selection(X_val)
                        X_test = self._transform_feature_selection(X_test)
                
                self.logger.info(f"  Features after selection: {X_train.shape[1]}")
            else:
                self.logger.info("STEP 7: Feature selection disabled (skipping)")
            
            # =========================================================
            # STEP 7.5: Apply scaling (before class balancing)
            # =========================================================
            from src.utils.pattern_helpers import conditional_fit_transform
            X_train, X_val, X_test = conditional_fit_transform(
                enabled=self.preprocessing_config.get('enable_scaling', True),
                fit_func=self._fit_scaler,
                transform_func=self._transform_scaler,
                X_train=X_train,
                X_val=X_val,
                X_test=X_test,
                step_name="STEP 7.5: Fitting and applying scaler",
                logger=self.logger
            )
            
            # =========================================================
            # STEP 8: Apply class balancing to training data only
            # =========================================================
            if self.class_imbalance_config.get('enabled', False):
                self.logger.info("STEP 8: Applying class balancing to training data using SMOTEENN...")
                X_train, y_train = self.apply_class_balancing(X_train, y_train)
                if self.class_imbalance_config.get('balance_validation', False):
                    self.logger.info("STEP 8.5: Applying class balancing to validation data...")
                    X_val, y_val = self.apply_class_balancing(X_val, y_val)
            else:
                self.logger.info("STEP 8: Class balancing disabled (skipping)")
            
            # =========================================================
            # STEP 9: Validate preprocessing results
            # =========================================================
            self.logger.info("STEP 9: Validating preprocessing results...")
            validation_results = self.validate_preprocessing(
                X_train, X_val, X_test, y_train, y_val, y_test
            )
            
            if not validation_results['overall_validation_passed']:
                self.logger.warning("Preprocessing validation failed, but continuing...")
            
            # =========================================================
            # STEP 10: Save processed data
            # =========================================================
            self.logger.info("STEP 10: Saving processed data and transformers...")
            self._save_processed_data(X_train, X_val, X_test, y_train, y_val, y_test)
            
            # Generate visualizations after data processing
            self.logger.info("STEP 10.5: Generating visualizations...")
            # Use None to let generate_visualizations create default path
            self.generate_visualizations(output_dir=None, show=True)
            
            self._is_fitted = True
            
            self.logger.info("=" * 60)
            self.logger.info("Preprocessing completed successfully!")
            self.logger.info(f"  Final training shape: {X_train.shape}")
            self.logger.info(f"  Final validation shape: {X_val.shape}")
            self.logger.info(f"  Final test shape: {X_test.shape}")
            self.logger.info("=" * 60)
            
            return True
            
        except Exception as e:
            from src.utils.validation_helpers import safe_try_except
            # Use helper for consistent error handling
            self.logger.error(f"Preprocessing pipeline failed: {str(e)}")
            import traceback
            self.logger.error(traceback.format_exc())
            return False




class DeprecationError(Exception):
    """Custom exception for deprecated methods."""


def main():
    """Main function to run the preprocessor from command line."""
    parser = argparse.ArgumentParser(description='Data preprocessing pipeline')
    parser.add_argument('--dataset', type=str, required=True,
                       help='Dataset name (e.g., NSL-KDD, UNSW-NB15)')
    parser.add_argument('--config', type=str, default=None,
                       help='Path to config YAML file')
    parser.add_argument('--random-state', type=int, default=42,
                       help='Random seed for reproducibility')
    parser.add_argument('--force-reload', action='store_true',
                       help='Force reload from raw data')
    
    args = parser.parse_args()
    
    try:
        preprocessor = DataPreprocessor(
            dataset_name=args.dataset,
            config_path=args.config,
            random_state=args.random_state
        )
        
        success = preprocessor.process_and_save_data(force_reload=args.force_reload)
        
        if success:
            logger.info(f"Preprocessing completed successfully for dataset: {args.dataset}")
            return 0
        else:
            logger.error(f"Preprocessing failed for dataset: {args.dataset}")
            return 1
            
    except Exception as e:
        logger.error(f"Error: {str(e)}", exc_info=True)
        return 1


if __name__ == "__main__":
    sys.exit(main())