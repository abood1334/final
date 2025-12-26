"""
Health Check Endpoints
"""
from fastapi import APIRouter
from datetime import datetime

router = APIRouter()


@router.get("/health")
async def health_check():
    """فحص صحة الـ API"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "service": "Cyber Attack Detection System"
    }


@router.get("/")
async def root():
    """الصفحة الرئيسية"""
    return {
        "message": "🛡️ Cyber Attack Detection System API",
        "version": "2.0.0",
        "endpoints": {
            "health": "/api/v1/health",
            "predict": "/api/v1/predict",
            "detect": "/api/v1/detect",
            "attacks": "/api/v1/attacks",
            "stats": "/api/v1/stats"
        },
        "docs": "/docs"
    }
