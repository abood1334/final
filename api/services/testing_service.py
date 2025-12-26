"""
Testing Service for model testing and evaluation operations.

This service encapsulates model testing logic, data loading, preprocessing,
and result formatting without global state.
"""

import logging
import random
from datetime import datetime
from pathlib import Path
from typing import Optional, List
import numpy as np
import pandas as pd

from src.models.hybrid_model import HybridModel
from src.utils.dataset_loader import DatasetLoader
from src.utils.preprocessing import DataPreprocessor
from api.utils import safe_preprocess, adjust_model_input_dimensions
from src.exceptions import TestingServiceError
from src.constants import DEFAULT_DATASET_NAME, DEFAULT_N_SAMPLES, NORMAL_CLASS_INDEX

logger = logging.getLogger(__name__)


class TestingService:
    """
    Service for managing model testing and evaluation operations.
    
    Encapsulates test data loading, preprocessing, prediction, and result formatting.
    """
    
    def __init__(
        self,
        model: HybridModel,
        preprocessor: Optional[DataPreprocessor] = None
    ):
        """
        Initialize the testing service.
        
        Args:
            model: The model to test
            preprocessor: Optional preprocessor for data transformation
        """
        self.model = model
        self.preprocessor = preprocessor
    
    def _load_test_data(
        self,
        dataset_name: str,
        n_samples: int
    ) -> tuple[pd.DataFrame, pd.Series]:
        """
        Load and sample test data from dataset.
        
        Args:
            dataset_name: Name of the dataset
            n_samples: Number of samples to use for testing
            
        Returns:
            Tuple of (X, y) - features and labels
            
        Raises:
            TestingServiceError: If data loading fails
        """
        try:
            logger.info(f"Loading {dataset_name} dataset...")
            dataset_loader = DatasetLoader(dataset_name)
            df = dataset_loader.load()
            logger.info(f"Dataset loaded: {len(df)} total samples")
            
            # Split features and labels
            target_cols = ['class', 'binary_class']
            available_cols = [col for col in target_cols if col in df.columns]
            
            if not available_cols:
                error_msg = f"No target columns found. Available columns: {df.columns.tolist()[:10]}..."
                logger.error(error_msg)
                raise TestingServiceError(error_msg)
            
            X = df.drop(available_cols, axis=1)
            y = df[available_cols[0]]
            
            logger.info(f"Features shape: {X.shape}")
            logger.info(f"Labels shape: {y.shape}")
            
            # Sample data if dataset is large
            total_samples = len(X)
            if total_samples > n_samples:
                random.seed(42)
                indices = random.sample(range(total_samples), n_samples)
                X_sampled = X.iloc[indices]
                y_sampled = y.iloc[indices]
            else:
                X_sampled = X
                y_sampled = y
                n_samples = total_samples
            
            logger.info(f"Testing on {n_samples} samples")
            return X_sampled, y_sampled
            
        except (FileNotFoundError, ValueError) as e:
            logger.error(f"Test data loading error: {e}", exc_info=True)
            raise TestingServiceError(f"Test data loading error: {e}") from e
        except Exception as e:
            logger.error(f"Failed to load test data: {e}", exc_info=True)
            raise TestingServiceError(f"Failed to load test data: {e}") from e
    
    def _preprocess_test_data(self, X: pd.DataFrame) -> np.ndarray:
        """
        Preprocess test data.
        
        Args:
            X: Input features as DataFrame
            
        Returns:
            Preprocessed data as numpy array
        """
        # Convert DataFrame to list of lists for preprocessing
        samples_list = X.values.tolist()
        processed_data = safe_preprocess(samples_list, self.preprocessor, logger)
        
        # Adjust dimensions to match model input
        processed_data = adjust_model_input_dimensions(processed_data, self.model, logger)
        
        return processed_data
    
    def _make_predictions(
        self,
        processed_data: np.ndarray,
        device: str = "cpu"
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """
        Make predictions with the model.
        
        Args:
            processed_data: Preprocessed input data
            device: Device to run predictions on
            
        Returns:
            Tuple of (attack_predictions, probabilities, anomaly_scores)
        """
        logger.info("Making predictions...")
        attack_preds, probabilities, anomaly_scores, _, _ = self.model.predict(
            processed_data, device=device, return_anomaly_scores=True
        )
        return attack_preds, probabilities, anomaly_scores
    
    def _format_results(
        self,
        attack_preds: np.ndarray,
        probabilities: np.ndarray,
        anomaly_scores: np.ndarray
    ) -> List[dict]:
        """
        Format prediction results.
        
        Args:
            attack_preds: Attack type predictions
            probabilities: Prediction probabilities
            anomaly_scores: Anomaly scores
            
        Returns:
            List of formatted prediction dictionaries
        """
        from api.simple_api_server import PredictionResponse
        
        results_list = []
        for i in range(len(attack_preds)):
            confidence = float(probabilities[i][attack_preds[i]])
            anomaly_score = float(anomaly_scores[i])
            anomaly_pred = int(attack_preds[i] != NORMAL_CLASS_INDEX)
            
            prediction = PredictionResponse(
                anomaly_prediction=anomaly_pred,
                attack_type=int(attack_preds[i]),
                anomaly_score=anomaly_score,
                confidence=confidence,
                timestamp=datetime.now().isoformat()
            )
            results_list.append(prediction)
        
        return results_list
    
    async def test_model(
        self,
        dataset_name: str = DEFAULT_DATASET_NAME,
        n_samples: int = DEFAULT_N_SAMPLES,
        device: str = "cpu"
    ) -> dict:
        """
        Test model on dataset.
        
        Args:
            dataset_name: Name of the dataset to test on
            n_samples: Number of samples to test
            device: Device to run predictions on
            
        Returns:
            Dictionary containing test results
            
        Raises:
            TestingServiceError: If testing fails
        """
        start_time = datetime.now()
        
        try:
            # Load test data
            X, y = self._load_test_data(dataset_name, n_samples)
            
            # Preprocess data
            processed_data = self._preprocess_test_data(X)
            
            # Make predictions
            attack_preds, probabilities, anomaly_scores = self._make_predictions(
                processed_data, device
            )
            
            # Format results
            results_list = self._format_results(attack_preds, probabilities, anomaly_scores)
            
            # Calculate statistics
            processing_time = (datetime.now() - start_time).total_seconds()
            anomalies_count = sum(1 for r in results_list if r.anomaly_prediction == 1)
            anomaly_rate = (anomalies_count / len(results_list)) * 100 if results_list else 0
            
            logger.info(f"Testing completed in {processing_time:.2f}s")
            logger.info(f"Results: {anomalies_count}/{len(results_list)} anomalies ({anomaly_rate:.1f}%)")
            
            from api.simple_api_server import TestResults
            return TestResults(
                dataset_used=dataset_name,
                total_samples=len(results_list),
                anomalies_detected=anomalies_count,
                anomaly_rate=anomaly_rate,
                processing_time=processing_time,
                sample_predictions=results_list
            )
            
        except Exception as e:
            logger.error(f"Testing failed: {e}", exc_info=True)
            raise TestingServiceError(f"Testing failed: {e}") from e

