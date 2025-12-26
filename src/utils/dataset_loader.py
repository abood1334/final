import os
import glob
import yaml
import pandas as pd
import numpy as np
import logging
from typing import Dict, Any, Optional, Union

logger = logging.getLogger(__name__)


class DatasetLoader:
    """
    Unified loader for multiple cybersecurity datasets using config.yaml.
    
    This class handles loading and BASIC data cleaning of various cybersecurity datasets
    based on configuration provided in a YAML file.
    
    IMPORTANT: This class only does BASIC data cleaning (column standardization, 
    constant value filling). It does NOT do actual preprocessing (encoding, feature 
    selection, scaling). All preprocessing is handled by DataPreprocessor after 
    train/test split to prevent data leakage.
    
    The preprocessed_data.parquet file is just a cache of raw data after basic 
    cleaning, NOT fully preprocessed data.
    """
    
    def __init__(self, dataset_name: str, config_path: Optional[str] = None):
        """
        Initialize the dataset loader with the specified dataset and configuration.
        
        Args:
            dataset_name: Name of the dataset (e.g., 'CICIoT2023', 'NSL-KDD', 'UNSW-NB15')
            config_path: Optional path to the config YAML file. If None, looks for config.yaml in the config directory.
            
        Raises:
            ValueError: If the specified dataset is not found in the configuration.
            FileNotFoundError: If the configuration file is not found.
        """
        self.dataset_name = dataset_name
        
        # Load configuration using shared utility
        from src.utils.common import load_yaml_config, get_dataset_config
        
        self.config = load_yaml_config(config_path)
        self.dataset_config = get_dataset_config(self.config, dataset_name)
        self.common_config = self.config.get('common', {})
        
        # Set default values if not specified
        self.min_class_count = self.dataset_config.get('min_class_count', 
                                                     self.common_config.get('min_class_count', 2))

        # Set base directories using shared utility
        from src.utils.common import get_project_root, resolve_path_from_config
        
        project_root = get_project_root()
        configured_path = self.dataset_config.get(
            'data_path',
            os.path.join(self.common_config.get('base_path', './data'), dataset_name, 'raw')
        )
        
        # Resolve path using shared utility
        configured_path = str(resolve_path_from_config(configured_path, project_root))
        self.base_dir = os.path.abspath(configured_path)
        
        # processed directory is sibling of raw directory
        self.processed_dir = os.path.join(
            os.path.dirname(self.base_dir), 'processed'
        )
        os.makedirs(self.processed_dir, exist_ok=True)

    def load(self, force_reload: bool = False) -> pd.DataFrame:
        """
        Load the dataset based on the configuration.
        
        Args:
            force_reload: If True, forces reloading from raw data even if preprocessed_data.parquet exists.
                         This ensures compatibility with the new preprocessing pipeline v2.0.
        
        Returns:
            pd.DataFrame: The loaded dataset (raw data after basic cleaning, not fully preprocessed)
            
        Raises:
            ValueError: If the dataset name is not supported
            
        Note:
            This method loads RAW data after basic cleaning (column standardization, basic missing value handling).
            The actual preprocessing (encoding, feature selection, etc.) is done by DataPreprocessor.
            The preprocessed_data.parquet file is just a cache of raw data loading, not final processed data.
        """
        processed_path = os.path.join(self.processed_dir, 'preprocessed_data.parquet')
        
        # Only load from cache if force_reload is False and file exists
        if not force_reload and os.path.exists(processed_path):
            logger.info(f"Loading cached raw data from {processed_path}")
            logger.debug("Note: This is raw data cache. Full preprocessing will be done by DataPreprocessor.")
            return pd.read_parquet(processed_path)
            
        # Load raw data from source files
        logger.info(f"Loading raw data from source files...")
        if self.dataset_name == "CICIoT2023":
            df = self._load_ciciot2023()
        elif self.dataset_name == "NSL-KDD":
            df = self._load_nslkdd()
        elif self.dataset_name == "UNSW-NB15":
            df = self._load_unswnb15()
        else:
            raise ValueError(f"Unsupported dataset: {self.dataset_name}")
            
        # Save as cache for future use (this is just raw data, not fully preprocessed)
        # The new pipeline will do all preprocessing separately
        if force_reload or not os.path.exists(processed_path):
            df.to_parquet(processed_path, index=False)
            logger.info(f"Cached raw data to {processed_path}")
            
        return df

    # ------------------- Private loaders -------------------
    def _load_ciciot2023(self) -> pd.DataFrame:
        """Load and preprocess CICIoT2023 dataset."""
        target_col = self.dataset_config['target_column']
        binary_col = self.dataset_config['binary_target_column']
        
        # Load data
        file_pattern = self.dataset_config.get("train_file", "*.parquet")
        files = glob.glob(os.path.join(self.base_dir, file_pattern))
        
        if not files:
            raise FileNotFoundError(f"No CICIoT2023 files found in {self.base_dir} matching pattern {file_pattern}")
        
        # Read and concatenate all parquet files
        df = pd.concat([pd.read_parquet(f) for f in files], ignore_index=True)
        
        # Rename target column if needed
        if target_col != 'label':
            df.rename(columns={target_col: 'label'}, inplace=True)
            
        # Create binary label (0 for normal, 1 for attack)
        if binary_col not in df.columns:
            df[binary_col] = df['label'].apply(
                lambda x: 0 if str(x).lower() == 'benign' or str(x).lower() == 'normal' else 1
            )
            
        return df
    def _load_nslkdd(self) -> pd.DataFrame:
        """
        Load and preprocess NSL-KDD dataset:
        - Load train and test CSV files
        - Combine datasets
        - Drop unnecessary columns
        - Map detailed attacks to general categories
        - Handle rare or unknown attacks
        Returns:
            pd.DataFrame: preprocessed NSL-KDD dataset
        """
      

        target_col = self.dataset_config['target_column']

   
        detailed_attacks = {
            'normal': 'normal',

            # DoS attacks
            'back': 'dos', 'land': 'dos', 'neptune': 'dos', 'pod': 'dos', 
            'smurf': 'dos', 'teardrop': 'dos', 'apache2': 'dos', 
            'mailbomb': 'dos', 'udpstorm': 'dos', 'processtable': 'dos', 'worm': 'dos',

            # Probe attacks
            'ipsweep': 'probe', 'nmap': 'probe', 'portsweep': 'probe', 
            'satan': 'probe', 'mscan': 'probe', 'saint': 'probe', 
            'snmpguess': 'probe', 'snmpgetattack': 'probe',

            # R2L attacks
            'ftp_write': 'r2l', 'guess_passwd': 'r2l', 'imap': 'r2l', 
            'multihop': 'r2l', 'phf': 'r2l', 'spy': 'r2l', 
            'warezclient': 'r2l', 'warezmaster': 'r2l', 'sendmail': 'r2l', 
            'named': 'r2l', 'xlock': 'r2l', 'xsnoop': 'r2l', 'sqlattack': 'r2l',
            'httptunnel': 'r2l',

            # U2R attacks
            'buffer_overflow': 'u2r', 'loadmodule': 'u2r', 'perl': 'u2r', 
            'rootkit': 'u2r', 'xterm': 'u2r', 'ps': 'u2r'
       
        }

 
        train_path = os.path.join(self.base_dir, self.dataset_config["train_file"])
        test_path = os.path.join(self.base_dir, self.dataset_config["test_file"])
        columns = self.dataset_config.get("columns")


        train = pd.read_csv(train_path, header=None, names=columns)
        test = pd.read_csv(test_path, header=None, names=columns)

      
        combined = pd.concat([train, test], ignore_index=True)


        if "difficulty" in combined.columns:
            combined.drop("difficulty", axis=1, inplace=True)


        if 'class' in combined.columns and target_col != 'class':
            combined.rename(columns={'class': target_col}, inplace=True)


        logger.info("Applying attack category mapping...")
        logger.debug(f"Original classes: {combined[target_col].unique()}")

        combined['attack_category'] = combined[target_col].map(detailed_attacks)

        combined['attack_category'] = combined['attack_category'].fillna('other')

     
        combined[target_col] = combined['attack_category']

    
        combined.drop('attack_category', axis=1, inplace=True)

        return combined
        

    def _load_unswnb15(self) -> pd.DataFrame:
        """Load and preprocess UNSW-NB15 dataset."""
        target_col = self.dataset_config['target_column']
        # binary_col = self.dataset_config['binary_target_column']
        attack_col = self.dataset_config.get('attack_type_column', 'attack_cat')
        
        # Find all CSV files in the directory
        files = glob.glob(os.path.join(self.base_dir, "*.csv"))
        if not files:
            raise FileNotFoundError(
                f"No UNSW-NB15 CSV files found in {self.base_dir}"
            )
        
        # Read and concatenate all CSV files
        dfs = []
        for file in files:
            try:
                df = pd.read_csv(file)
                # Standardize column names
                df.columns = [
                    c.strip().replace("/", "_").replace(" ", "_").lower() 
                    for c in df.columns
                ]
                dfs.append(df)
            except Exception as e:
                logger.warning(f"Could not read {file}: {str(e)}")
                continue
        
        if not dfs:
            raise ValueError("No valid CSV files could be read")
            
        data = pd.concat(dfs, axis=0, ignore_index=True)
        
        # Handle missing values
        if attack_col in data.columns:
            data[attack_col] = data[attack_col].fillna("normal")
            
        # Clean service column if it exists
        # Replace "-" and fill NaN values with "others" to preserve data
        if "service" in data.columns:
                data["service"] = data["service"].replace("-", "others").fillna("others")
            
        # Drop unnecessary columns
        drop_cols = ["id"]      
        
        if drop_cols:
            data.drop(columns=drop_cols, inplace=True, errors='ignore')
            
   
            
        return data