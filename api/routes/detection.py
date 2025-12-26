"""
Detection Endpoints - كشف الهجمات الكامل مع البلوك تشين والإشعارات
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
import numpy as np
import logging

# Setup project path and imports
from api.utils import setup_project_path, safe_preprocess, attack_record_to_attack_info
setup_project_path(__file__)

from api.dependencies import get_detector, get_preprocessor_service

router = APIRouter()
logger = logging.getLogger(__name__)


class DetectionRequest(BaseModel):
    """طلب كشف الهجمات"""
    samples: List[List[float]] = Field(..., description="قائمة العينات للفحص")
    metadata: Optional[List[Dict[str, Any]]] = Field(None, description="معلومات إضافية لكل عينة")


class NetworkTrafficRequest(BaseModel):
    """طلب ترافك الشبكة"""
    traffic: List[Dict[str, Any]] = Field(..., description="قائمة بيانات ترافك الشبكة")
    """
    كل عنصر في traffic يجب أن يحتوي على:
    - metadata: Dict (source_ip, destination_ip, protocol, port, device_name, mac_address)
    - features: List[float] (قائمة القيم للميزات)
    """


class AttackInfo(BaseModel):
    """معلومات الهجوم"""
    attack_id: str
    timestamp: str
    attack_type: str
    confidence: float
    anomaly_score: float
    source_ip: Optional[str] = None
    destination_ip: Optional[str] = None
    protocol: Optional[str] = None
    port: Optional[int] = None
    device_name: Optional[str] = None
    mac_address: Optional[str] = None
    verified: bool = False
    blockchain_tx_hash: Optional[str] = None


class DetectionResponse(BaseModel):
    """استجابة كشف الهجمات"""
    total_samples: int
    attacks_detected: int
    detection_rate: float
    attacks: List[AttackInfo]
    processing_time: float
    timestamp: str


class StatsResponse(BaseModel):
    """إحصائيات الكشف"""
    total_detections: int
    verified_attacks: int
    false_positives: int
    by_type: Dict[str, int]
    performance: Dict[str, Any]


@router.post("/detect", response_model=DetectionResponse)
async def detect_attacks(request: DetectionRequest):
    """
    كشف الهجمات الكامل - يستخدم AttackDetector مع:
    - تسجيل على البلوك تشين (إذا كان مفعّل)
    - إرسال إشعارات بالبريد للهجمات الحرجة
    - حفظ في قائمة الانتظار
    """
    try:
        detector = get_detector()
        preprocessor_svc = get_preprocessor_service()
        preprocessor = preprocessor_svc.get_preprocessor() if preprocessor_svc else None
        
        start_time = datetime.now()
        
        # Preprocess using utility function
        X_processed = safe_preprocess(request.samples, preprocessor, logger)
        
        # Detect attacks
        detected_attacks = detector.detect_batch(X_processed, metadata_list=request.metadata)
        
        # تحويل النتائج باستخدام utility function
        attacks_info = [
            AttackInfo(**attack_record_to_attack_info(attack))
            for attack in detected_attacks
        ]
        
        processing_time = (datetime.now() - start_time).total_seconds()
        
        return DetectionResponse(
            total_samples=len(request.samples),
            attacks_detected=len(detected_attacks),
            detection_rate=len(detected_attacks) / len(request.samples) * 100,
            attacks=attacks_info,
            processing_time=processing_time,
            timestamp=datetime.now().isoformat()
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Detection failed: {str(e)}")


@router.get("/attacks", response_model=List[AttackInfo])
async def get_attacks(limit: Optional[int] = 50):
    """
    الحصول على قائمة الهجمات المكتشفة مؤخراً
    """
    try:
        detector = get_detector()
        attacks = detector.get_attack_queue(limit=limit)
        
        return [
            AttackInfo(**attack_record_to_attack_info(attack))
            for attack in attacks
        ]
        
    except (ValueError, TypeError) as e:
        logger.error(f"Invalid request parameter: {e}", exc_info=True)
        raise HTTPException(status_code=400, detail=f"Invalid parameter: {str(e)}")
    except Exception as e:
        logger.error(f"Failed to get attacks: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to get attacks: {str(e)}")


@router.get("/attacks/{attack_id}", response_model=AttackInfo)
async def get_attack_by_id(attack_id: str):
    """
    الحصول على تفاصيل هجوم محدد
    """
    try:
        detector = get_detector()
        attack = detector.get_attack_by_id(attack_id)
        
        if not attack:
            raise HTTPException(status_code=404, detail="Attack not found")
        
        return AttackInfo(**attack_record_to_attack_info(attack))
        
    except HTTPException:
        raise
    except (ValueError, TypeError) as e:
        logger.error(f"Invalid attack ID: {e}", exc_info=True)
        raise HTTPException(status_code=400, detail=f"Invalid attack ID: {str(e)}")
    except Exception as e:
        logger.error(f"Failed to get attack: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to get attack: {str(e)}")


@router.get("/stats", response_model=StatsResponse)
async def get_detection_stats():
    """
    الحصول على إحصائيات الكشف والأداء
    """
    try:
        detector = get_detector()
        
        stats = detector.get_detection_stats()
        performance = detector.get_performance_metrics()
        
        return StatsResponse(
            total_detections=stats['total_detections'],
            verified_attacks=stats['verified_attacks'],
            false_positives=stats['false_positives'],
            by_type=stats['by_type'],
            performance=performance
        )
        
    except (AttributeError, KeyError) as e:
        logger.error(f"Stats data structure error: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Stats data error: {str(e)}")
    except Exception as e:
        logger.error(f"Failed to get stats: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to get stats: {str(e)}")


@router.post("/attacks/{attack_id}/verify")
async def verify_attack(attack_id: str, validator_id: str):
    """
    التحقق من هجوم (للمراجعة اليدوية)
    """
    try:
        detector = get_detector()
        success = detector.verify_attack(attack_id, validator_id)
        
        if not success:
            raise HTTPException(status_code=404, detail="Attack not found")
        
        return {
            "status": "verified",
            "attack_id": attack_id,
            "validator_id": validator_id,
            "timestamp": datetime.now().isoformat()
        }
        
    except HTTPException:
        raise
    except (ValueError, TypeError) as e:
        logger.error(f"Invalid verification parameters: {e}", exc_info=True)
        raise HTTPException(status_code=400, detail=f"Invalid parameters: {str(e)}")
    except Exception as e:
        logger.error(f"Verification failed: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Verification failed: {str(e)}")


@router.delete("/attacks")
async def clear_attack_queue():
    """
    مسح قائمة الهجمات (للصيانة)
    """
    try:
        detector = get_detector()
        detector.clear_queue()
        
        return {
            "status": "cleared",
            "timestamp": datetime.now().isoformat()
        }
        
    except (AttributeError, RuntimeError) as e:
        logger.error(f"Queue operation error: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Queue operation failed: {str(e)}")
    except Exception as e:
        logger.error(f"Failed to clear queue: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Failed to clear queue: {str(e)}")


@router.post("/network-traffic", response_model=DetectionResponse)
async def process_network_traffic(request: NetworkTrafficRequest):
    """
    معالجة ترافك الشبكة - يستقبل بيانات ترافك الشبكة من مصادر خارجية
    
    **صيغة البيانات المتوقعة:**
    ```json
    {
        "traffic": [
            {
                "metadata": {
                    "source_ip": "192.168.1.100",
                    "destination_ip": "10.0.0.1",
                    "protocol": "tcp",
                    "port": 80,
                    "device_name": "Device-1",
                    "mac_address": "00:11:22:33:44:55"
                },
                "features": [0.1, 0.2, 0.3, ...]
            }
        ]
    }
    ```
    """
    try:
        detector = get_detector()
        preprocessor_svc = get_preprocessor_service()
        preprocessor = preprocessor_svc.get_preprocessor() if preprocessor_svc else None
        
        start_time = datetime.now()
        
        # Extract samples and metadata
        samples = []
        metadata_list = []
        
        for item in request.traffic:
            if 'features' not in item:
                logger.warning("Missing 'features' in traffic item, skipping")
                continue
            
            samples.append(item['features'])
            
            # Extract metadata (optional)
            metadata = item.get('metadata', {})
            metadata_list.append(metadata)
        
        if not samples:
            raise HTTPException(status_code=400, detail="No valid samples found in traffic data")
        
        logger.info(f"Processing {len(samples)} network traffic samples")
        
        # Preprocess using utility function
        X_processed = safe_preprocess(samples, preprocessor, logger)
        
        # كشف الهجمات
        detected_attacks = detector.detect_batch(X_processed, metadata_list=metadata_list)
        
        # تحويل النتائج باستخدام utility function
        attacks_info = [
            AttackInfo(**attack_record_to_attack_info(attack))
            for attack in detected_attacks
        ]
        
        processing_time = (datetime.now() - start_time).total_seconds()
        
        logger.info(f"Processed {len(samples)} samples in {processing_time:.3f}s. "
                   f"Detected {len(detected_attacks)} attacks")
        
        return DetectionResponse(
            total_samples=len(samples),
            attacks_detected=len(detected_attacks),
            detection_rate=len(detected_attacks) / len(samples) * 100 if samples else 0,
            attacks=attacks_info,
            processing_time=processing_time,
            timestamp=datetime.now().isoformat()
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to process network traffic: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail=f"Processing failed: {str(e)}")
