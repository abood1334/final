import os
import sys
import logging
import numpy as np
import pandas as pd
from datetime import datetime
from pathlib import Path
from typing import Any, Optional, List

# Setup project path using shared utility
from api.utils import setup_project_path, safe_preprocess, adjust_model_input_dimensions
project_root = setup_project_path(__file__)

from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, Field
import uvicorn
from fastapi.middleware.cors import CORSMiddleware

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="Cyber Attack Detection API - Simple",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8080",
        "http://localhost:8081",
        "https://yourdomain.com"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Import services
from api.services.model_service import ModelService
from api.services.preprocessor_service import PreprocessorService
from api.services.testing_service import TestingService
from api.services.prediction_service import PredictionService
from src.exceptions import ModelNotLoadedError, TestingServiceError, PredictionServiceError
from src.constants import DEFAULT_DATASET_NAME, DEFAULT_N_SAMPLES

# Service instances (will be initialized on startup)
model_service: Optional[ModelService] = None
preprocessor_service: Optional[PreprocessorService] = None
testing_service: Optional[TestingService] = None
prediction_service: Optional[PredictionService] = None
test_results = None

# Pydantic models
class PredictionRequest(BaseModel):
    features: List[float] = Field(..., description="List of feature values")

class PredictionResponse(BaseModel):
    anomaly_prediction: int = Field(..., description="0 for normal, 1 for anomaly")
    attack_type: int = Field(..., description="Predicted attack type class")
    anomaly_score: Optional[float] = Field(None, description="Anomaly score")
    confidence: Optional[float] = Field(None, description="Prediction confidence")
    timestamp: str = Field(..., description="Prediction timestamp")

class TestResults(BaseModel):
    dataset_used: str
    total_samples: int
    anomalies_detected: int
    anomaly_rate: float
    processing_time: float
    sample_predictions: List[PredictionResponse]

# Dependency injection functions
def get_model_service() -> ModelService:
    """Get model service instance."""
    if model_service is None:
        raise HTTPException(status_code=503, detail="Model service not initialized")
    return model_service


def get_preprocessor_service() -> Optional[PreprocessorService]:
    """Get preprocessor service instance."""
    return preprocessor_service


def get_testing_service() -> TestingService:
    """Get testing service instance."""
    if testing_service is None:
        raise HTTPException(status_code=503, detail="Testing service not initialized")
    return testing_service


def get_prediction_service() -> PredictionService:
    """Get prediction service instance."""
    if prediction_service is None:
        raise HTTPException(status_code=503, detail="Prediction service not initialized")
    return prediction_service

# API Endpoints
@app.get("/")
async def root():
    """Root endpoint"""
    model_svc = model_service
    return {
        "message": "Cyber Attack Detection API - Simple Version",
        "model_loaded": model_svc.is_loaded if model_svc else False,
        "dataset": preprocessor_service.dataset_name if preprocessor_service else DEFAULT_DATASET_NAME,
        "endpoints": ["/health", "/status", "/predict", "/test-results"]
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    model_svc = model_service
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "model_loaded": model_svc.is_loaded if model_svc else False
    }


@app.get("/status")
async def get_status():
    """Get model and system status"""
    model_svc = model_service
    preprocessor_svc = preprocessor_service
    
    model = None
    if model_svc and model_svc.is_loaded:
        try:
            model = model_svc.get_model()
        except ModelNotLoadedError:
            pass
    
    return {
        "model_loaded": model_svc.is_loaded if model_svc else False,
        "dataset": preprocessor_svc.dataset_name if preprocessor_svc else DEFAULT_DATASET_NAME,
        "preprocessor_ready": preprocessor_svc.is_initialized if preprocessor_svc else False,
        "test_completed": test_results is not None,
        "input_dimensions": getattr(model, 'input_dim', None) if model else None
    }


@app.post("/predict", response_model=PredictionResponse)
async def predict_single(
    request: PredictionRequest,
    service: PredictionService = Depends(get_prediction_service)
):
    """Make prediction on a single sample"""
    try:
        return await service.predict_single(request.features, device="cpu")
    except PredictionServiceError as e:
        logger.error(f"Prediction failed: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")
    except Exception as e:
        logger.error(f"Unexpected error during prediction: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")


@app.get("/test-results", response_model=TestResults)
async def get_test_results():
    """Get model test results on dataset"""
    if test_results is None:
        raise HTTPException(
            status_code=404,
            detail="No test results available. Model testing may have failed."
        )
    return test_results


@app.on_event("startup")
async def startup_event():
    """Initialize services on startup"""
    global model_service, preprocessor_service, testing_service, prediction_service, test_results
    
    logger.info("Starting Cyber Attack Detection API...")
    
    try:
        # Initialize model service
        model_service = ModelService()
        project_root = Path(__file__).parent.parent
        model_dir = project_root / "notebooks/models"
        
        # Look for the latest model checkpoint
        if model_dir.exists():
            model_files = list(model_dir.glob("hybrid_model_*.pth"))
            if model_files:
                latest_model = max(model_files, key=lambda p: p.stat().st_mtime)
                logger.info(f"Found model: {latest_model.name}")
                await model_service.load_model(
                    model_path=str(latest_model),
                    device="cpu"
                )
            else:
                logger.error("No model files found in notebooks/models directory")
        else:
            logger.error(f"Model directory not found: {model_dir}")
        
        # Initialize preprocessor service (optional)
        preprocessor_service = PreprocessorService()
        try:
            await preprocessor_service.initialize(dataset_name=DEFAULT_DATASET_NAME)
        except Exception as e:
            logger.warning(f"Preprocessor initialization failed: {e}")
            preprocessor_service = None
        
        # Initialize testing and prediction services
        if model_service.is_loaded:
            model = model_service.get_model()
            testing_service = TestingService(model, preprocessor_service.get_preprocessor() if preprocessor_service else None)
            prediction_service = PredictionService(model, preprocessor_service.get_preprocessor() if preprocessor_service else None)
            
            # Run initial test
            try:
                test_results = await testing_service.test_model(
                    dataset_name=DEFAULT_DATASET_NAME,
                    n_samples=DEFAULT_N_SAMPLES
                )
                logger.info("API ready!")
            except TestingServiceError as e:
                logger.warning(f"Initial model test failed: {e}")
                test_results = None
        else:
            logger.warning("API started but model loading failed")
            
    except Exception as e:
        logger.error(f"Startup failed: {e}", exc_info=True)
        raise

if __name__ == "__main__":
    logger.info("Starting Simple Cyber Attack Detection API...")
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
