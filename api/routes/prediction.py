"""
Prediction Endpoints - تنبؤات بسيطة بدون كشف كامل
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
import numpy as np
import logging

# Setup project path and imports
from api.utils import setup_project_path, safe_preprocess, adjust_model_input_dimensions
setup_project_path(__file__)

from api.dependencies import get_model_service, get_preprocessor_service
from api.services.prediction_service import PredictionService
from fastapi import Depends

router = APIRouter()
logger = logging.getLogger(__name__)


class PredictionRequest(BaseModel):
    """طلب التنبؤ"""
    features: List[float] = Field(..., description="قائمة القيم للميزات")


class PredictionResponse(BaseModel):
    """استجابة التنبؤ"""
    prediction: int = Field(..., description="التصنيف المتوقع (0-5)")
    class_name: str = Field(..., description="اسم نوع الهجوم")
    confidence: float = Field(..., description="نسبة الثقة")
    anomaly_score: float = Field(..., description="درجة الشذوذ")
    timestamp: str = Field(..., description="وقت التنبؤ")


def get_prediction_service_dependency() -> PredictionService:
    """Get prediction service for dependency injection."""
    model_svc = get_model_service()
    preprocessor_svc = get_preprocessor_service()
    model = model_svc.get_model()
    preprocessor = preprocessor_svc.get_preprocessor() if preprocessor_svc else None
    return PredictionService(model, preprocessor)


@router.post("/predict", response_model=PredictionResponse)
async def predict(
    request: PredictionRequest,
    service: PredictionService = Depends(get_prediction_service_dependency)
):
    """
    Simple prediction - uses only classification without full detection.
    """
    try:
        result = await service.predict_single(request.features, device="cpu")
        
        # Map to class names
        class_names = ['dos', 'normal', 'other', 'probe', 'r2l', 'u2r']
        pred_class = result.attack_type
        class_name = class_names[pred_class] if pred_class < len(class_names) else "unknown"
        
        return PredictionResponse(
            prediction=pred_class,
            class_name=class_name,
            confidence=result.confidence,
            anomaly_score=result.anomaly_score,
            timestamp=result.timestamp
        )
        
    except (ValueError, TypeError) as e:
        logger.error(f"Invalid prediction input: {e}", exc_info=True)
        raise HTTPException(status_code=400, detail=f"Invalid input: {str(e)}")
    except Exception as e:
        logger.error(f"Prediction error: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")
