"""
Detection Layer for IoT Intrusion Detection System
This module provides real-time attack detection capabilities with blockchain integration
"""

from .attack_detector import AttackDetector, AttackRecord, AttackType, DetectionConfidence, DetectionConfig
from .blockchain_service import BlockchainService
from .notification_service import NotificationService

__all__ = [
    'AttackDetector',
    'AttackRecord', 
    'AttackType',
    'DetectionConfidence',
    'DetectionConfig',
    'BlockchainService',
    'NotificationService'
]