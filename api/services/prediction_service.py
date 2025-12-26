"""
Prediction Service for making predictions on single samples or batches.

This service encapsulates prediction logic, preprocessing, and result formatting
without global state.
"""

import logging
from typing import List, Optional
import numpy as np
from datetime import datetime

from src.models.hybrid_model import HybridModel
from src.utils.preprocessing import DataPreprocessor
from api.utils import safe_preprocess, adjust_model_input_dimensions
from src.exceptions import PredictionServiceError, ModelNotLoadedError
from src.constants import NORMAL_CLASS_INDEX

logger = logging.getLogger(__name__)


class PredictionService:
    """
    Service for managing prediction operations.
    
    Encapsulates single and batch prediction logic with proper preprocessing.
    """
    
    def __init__(
        self,
        model: HybridModel,
        preprocessor: Optional[DataPreprocessor] = None
    ):
        """
        Initialize the prediction service.
        
        Args:
            model: The model to use for predictions
            preprocessor: Optional preprocessor for data transformation
        """
        self.model = model
        self.preprocessor = preprocessor
    
    async def predict_single(
        self,
        features: List[float],
        device: str = "cpu"
    ) -> dict:
        """
        Make prediction on a single sample.
        
        Args:
            features: List of feature values
            device: Device to run prediction on
            
        Returns:
            Dictionary containing prediction results
            
        Raises:
            PredictionServiceError: If prediction fails
            ModelNotLoadedError: If model is not available
        """
        try:
            # Preprocess input
            X = safe_preprocess([features], self.preprocessor, logger)
            
            # Adjust dimensions
            X = adjust_model_input_dimensions(X, self.model, logger)
            
            # Make prediction
            attack_pred, probabilities, anomaly_scores, _, _ = self.model.predict(
                X, device=device, return_anomaly_scores=True
            )
            
            # Convert to anomaly prediction
            anomaly_pred = (attack_pred != NORMAL_CLASS_INDEX).astype(int)
            
            # Get confidence and anomaly score
            confidence = float(probabilities[0][attack_pred[0]])
            anomaly_score = float(anomaly_scores[0])
            
            from api.simple_api_server import PredictionResponse
            return PredictionResponse(
                anomaly_prediction=int(anomaly_pred[0]),
                attack_type=int(attack_pred[0]),
                anomaly_score=anomaly_score,
                confidence=confidence,
                timestamp=datetime.now().isoformat()
            )
            
        except Exception as e:
            logger.error(f"Prediction failed: {e}", exc_info=True)
            raise PredictionServiceError(f"Prediction failed: {e}") from e
    
    async def predict_batch(
        self,
        samples: List[List[float]],
        device: str = "cpu"
    ) -> List[dict]:
        """
        Make predictions on a batch of samples.
        
        Args:
            samples: List of feature vectors
            device: Device to run predictions on
            
        Returns:
            List of prediction result dictionaries
            
        Raises:
            PredictionServiceError: If prediction fails
        """
        try:
            # Preprocess input
            X = safe_preprocess(samples, self.preprocessor, logger)
            
            # Adjust dimensions
            X = adjust_model_input_dimensions(X, self.model, logger)
            
            # Make predictions
            attack_preds, probabilities, anomaly_scores, _, _ = self.model.predict(
                X, device=device, return_anomaly_scores=True
            )
            
            # Format results
            from api.simple_api_server import PredictionResponse
            results = []
            for i in range(len(attack_preds)):
                anomaly_pred = int(attack_preds[i] != NORMAL_CLASS_INDEX)
                confidence = float(probabilities[i][attack_preds[i]])
                anomaly_score = float(anomaly_scores[i])
                
                results.append(PredictionResponse(
                    anomaly_prediction=anomaly_pred,
                    attack_type=int(attack_preds[i]),
                    anomaly_score=anomaly_score,
                    confidence=confidence,
                    timestamp=datetime.now().isoformat()
                ))
            
            return results
            
        except (ValueError, TypeError) as e:
            logger.error(f"Invalid batch prediction input: {e}", exc_info=True)
            raise PredictionServiceError(f"Invalid input: {e}") from e
        except Exception as e:
            logger.error(f"Batch prediction failed: {e}", exc_info=True)
            raise PredictionServiceError(f"Batch prediction failed: {e}") from e

