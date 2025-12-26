"""
واجهات موحدة لمكونات النموذج الهجين.
"""

from abc import ABC, abstractmethod
from typing import Dict, Tuple, Optional, Any
import torch
import torch.nn as nn


class IComponent(ABC):
    """واجهة أساسية لجميع مكونات النموذج"""
    
    @abstractmethod
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """تمرير البيانات للأمام"""
        pass
    
    @abstractmethod
    def get_config(self) -> Dict[str, Any]:
        """الحصول على إعدادات المكون"""
        pass


class ITrainableComponent(IComponent):
    """واجهة للمكونات القابلة للتدريب"""
    
    @abstractmethod
    def train_step(self, x: torch.Tensor, y: Optional[torch.Tensor] = None) -> Dict[str, float]:
        """خطوة تدريب واحدة"""
        pass
    
    @abstractmethod
    def eval_step(self, x: torch.Tensor) -> Dict[str, Any]:
        """خطوة تقييم واحدة"""
        pass


class IFeatureExtractor(IComponent):
    """واجهة لمستخلصات الميزات"""
    
    @abstractmethod
    def extract_features(self, x: torch.Tensor) -> torch.Tensor:
        """استخراج الميزات من البيانات"""
        pass


class IAnomalyDetector(IComponent):
    """واجهة لكاشفات الشذوذ"""
    
    @abstractmethod
    def detect_anomalies(self, x: torch.Tensor) -> Tuple[torch.Tensor, torch.Tensor]:
        """كشف الشذوذ في البيانات"""
        pass


class IConfigValidator(ABC):
    """واجهة للتحقق من صحة الإعدادات"""
    
    @abstractmethod
    def validate(self, config: Dict[str, Any]) -> Tuple[bool, Optional[str]]:
        """التحقق من صحة الإعدادات"""
        pass
    
    @abstractmethod
    def sanitize(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """تنقية الإعدادات وتعبئة القيم الافتراضية"""
        pass