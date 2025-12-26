"""
مصنع لإنشاء مكونات النموذج باستخدام Factory Pattern.
"""

import logging
import inspect
from typing import Dict, Any, Optional, Type
from .interfaces import IComponent, ITrainableComponent
from .som import SOM
from .autoencoder import AutoEncoder
from .dbn import DBN
from .attention import Attention

logger = logging.getLogger(__name__)


class ComponentFactory:
    """مصنع لإنشاء مكونات النموذج"""
    
    # سجل المكونات المسجلة
    _component_registry: Dict[str, Type[IComponent]] = {}
    
    @classmethod
    def register_component(cls, name: str, component_class: Type[IComponent]):
        """تسجيل مكون جديد في المصنع"""
        cls._component_registry[name] = component_class
        logger.debug(f"Registered component: {name}")
    
    @classmethod
    def create_component(cls, component_type: str, config: Dict[str, Any], **kwargs) -> IComponent:
        """إنشاء مكون بناءً على النوع والإعدادات"""
        
        # العثور على الفئة المناسبة
        component_class = cls._component_registry.get(component_type)
        
        if not component_class:
            raise ValueError(f"Unknown component type: {component_type}. "
                           f"Available: {list(cls._component_registry.keys())}")
        
        try:
            # دمج الإعدادات مع kwargs
            merged_config = {**config, **kwargs}
            
            # تصفية المعاملات غير المدعومة تلقائياً
            # الحصول على signature الدالة __init__
            init_signature = inspect.signature(component_class.__init__)
            valid_params = set(init_signature.parameters.keys())
            # إزالة 'self' من المعاملات الصالحة
            valid_params.discard('self')
            
            # تصفية config لإزالة المعاملات غير المدعومة
            filtered_config = {k: v for k, v in merged_config.items() if k in valid_params}
            
            # تحذير إذا تمت إزالة معاملات
            removed_params = set(merged_config.keys()) - set(filtered_config.keys())
            if removed_params:
                logger.debug(f"⚠️ Removed unsupported parameters for {component_type}: {removed_params}")
            
            # إنشاء المكون
            component = component_class(**filtered_config)
            logger.info(f"✅ Created component: {component_type}")
            
            return component
            
        except Exception as e:
            logger.error(f"❌ Failed to create component {component_type}: {e}")
            raise
    
    @classmethod
    def create_from_pipeline(cls, pipeline_config: Dict[str, Dict[str, Any]]) -> Dict[str, IComponent]:
        """إنشاء خط إنتاج كامل من المكونات"""
        components = {}
        
        for component_name, config in pipeline_config.items():
            component_type = config.get("type", component_name)
            component = cls.create_component(component_type, config)
            components[component_name] = component
        
        logger.info(f"Created pipeline with {len(components)} components")
        return components


# تسجيل المكونات الافتراضية
ComponentFactory.register_component("som", SOM)
ComponentFactory.register_component("autoencoder", AutoEncoder)
ComponentFactory.register_component("dbn", DBN)
ComponentFactory.register_component("attention", Attention)


class PipelineBuilder:
    """باني خطوط الإنتاج باستخدام Builder Pattern"""
    
    def __init__(self):
        self._components = {}
        self._component_order = []
    
    def add_component(self, name: str, component_type: str, config: Dict[str, Any]) -> 'PipelineBuilder':
        """إضافة مكون إلى خط الإنتاج"""
        component = ComponentFactory.create_component(component_type, config)
        self._components[name] = component
        self._component_order.append(name)
        return self
    
    def set_component_order(self, order: list) -> 'PipelineBuilder':
        """تعيين ترتيب المكونات في خط الإنتاج"""
        self._component_order = order
        return self
    
    def build(self) -> Dict[str, IComponent]:
        """بناء خط الإنتاج النهائي"""
        # التحقق من أن جميع المكونات في الترتيب موجودة
        for name in self._component_order:
            if name not in self._components:
                raise ValueError(f"Component {name} not found in pipeline")
        
        logger.info(f"✅ Built pipeline with order: {self._component_order}")
        return {"components": self._components, "order": self._component_order}