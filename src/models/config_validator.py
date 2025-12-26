"""
فئة للتحقق من صحة وتنقية إعدادات النموذج.
"""

import json
import logging
from typing import Dict, Tuple, Optional, Any, List
import numpy as np
from dataclasses import dataclass, field
from .interfaces import IConfigValidator

logger = logging.getLogger(__name__)


@dataclass
class ComponentConfig:
    """إعدادات المكونات"""
    name: str
    required_params: List[str] = field(default_factory=list)
    optional_params: Dict[str, Any] = field(default_factory=dict)
    param_ranges: Dict[str, Tuple[Any, Any]] = field(default_factory=dict)


class ConfigValidator(IConfigValidator):
    """محقق إعدادات شامل"""
    
    # تعريف إعدادات المكونات
    COMPONENT_CONFIGS = {
        "som": ComponentConfig(
            name="som",
            required_params=["map_size", "input_dim", "learning_rate", "sigma"],
            optional_params={
                "lattice": "square",
                "decay_function": "exponential",
                "num_iterations": 1000
            },
            param_ranges={
                "map_size": ((3, 3), (100, 100)),
                "learning_rate": (0.001, 1.0),
                "sigma": (0.1, 10.0)
            }
        ),
        "autoencoder": ComponentConfig(
            name="autoencoder",
            required_params=["input_dim", "latent_dim", "hidden_dims"],
            optional_params={
                "activation": "relu",
                "dropout": 0.0,
                "sparsity_penalty": 0.01,
                "l2_penalty": 0.001
            },
            param_ranges={
                "latent_dim": (2, 512),
                "dropout": (0.0, 0.9)
            }
        ),
        "dbn": ComponentConfig(
            name="dbn",
            required_params=["input_dim", "num_classes", "hidden_dims"],
            optional_params={
                "rbm_epochs": 10,
                "fine_tune_epochs": 50,
                "learning_rate": 0.01
            },
            param_ranges={
                "learning_rate": (0.0001, 0.1),
                "rbm_epochs": (1, 1000)
            }
        ),
        "attention": ComponentConfig(
            name="attention",
            required_params=["input_dim", "reduction_ratio"],
            optional_params={
                "dropout": 0.1,
                "num_heads": 4
            },
            param_ranges={
                "reduction_ratio": (2, 32),
                "dropout": (0.0, 0.5)
            }
        )
    }
    
    def __init__(self, config_schema_path: Optional[str] = None):
        """تهيئة المحقق بالإعدادات"""
        self.schema_path = config_schema_path
        
    def validate(self, config: Dict[str, Any]) -> Tuple[bool, Optional[str]]:
        """التحقق الشامل من الإعدادات"""
        
        # التحقق من البنية الأساسية
        required_sections = ["model", "training", "pso", "evaluation", "logging"]
        for section in required_sections:
            if section not in config:
                return False, f"Missing required section: {section}"
        
        # التحقق من أقسام الموديل
        model_sections = ["som", "autoencoder", "dbn", "attention"]
        for section in model_sections:
            if section not in config["model"]:
                return False, f"Missing model component: {section}"
        
        # التحقق من كل مكون
        for component_name, component_config in config["model"].items():
            if component_name not in self.COMPONENT_CONFIGS:
                logger.warning(f"Unknown component: {component_name}")
                continue
            
            comp_config = self.COMPONENT_CONFIGS[component_name]
            
            # التحقق من المعاملات المطلوبة
            for param in comp_config.required_params:
                if param not in component_config:
                    return False, f"Missing required parameter '{param}' in '{component_name}'"
            
            # التحقق من نطاق القيم
            for param, value in component_config.items():
                if param in comp_config.param_ranges:
                    min_val, max_val = comp_config.param_ranges[param]
                    if isinstance(value, (int, float)):
                        if not (min_val <= value <= max_val):
                            return False, f"Parameter '{param}' in '{component_name}' out of range: {value} not in [{min_val}, {max_val}]"
        
        # التحقق من إعدادات التدريب - استخدام helper للتحقق من القيم الموجبة
        from src.utils.validation_helpers import validate_positive_values
        
        training_config = config["training"]
        positive_checks = {
            "max_epochs": "max_epochs must be positive",
            "batch_size": "batch_size must be positive"
        }
        
        for key, error_msg in positive_checks.items():
            if key in training_config and training_config[key] <= 0:
                return False, error_msg
        
        # التحقق من توافق الأبعاد
        self._validate_dimension_compatibility(config)
        
        logger.info("✅ Configuration validation passed")
        return True, None
    
    def _validate_dimension_compatibility(self, config: Dict[str, Any]) -> bool:
        """التحقق من توافق أبعاد المكونات"""
        model_config = config["model"]
        
        # التحقق من أن latent_dim أقل من input_dim
        if "autoencoder" in model_config and "latent_dim" in model_config["autoencoder"]:
            if "input_dim" in model_config["autoencoder"]:
                latent_dim = model_config["autoencoder"]["latent_dim"]
                input_dim = model_config["autoencoder"]["input_dim"]
                if latent_dim >= input_dim:
                    logger.warning(f"⚠️ latent_dim ({latent_dim}) should be less than input_dim ({input_dim})")
        
        return True
    
    def sanitize(self, config: Dict[str, Any]) -> Dict[str, Any]:
        """تنقية الإعدادات وتعبئة القيم الافتراضية"""
        sanitized_config = config.copy()
        
        # تنقية إعدادات الموديل
        for component_name, component_config in sanitized_config.get("model", {}).items():
            if component_name in self.COMPONENT_CONFIGS:
                comp_config = self.COMPONENT_CONFIGS[component_name]
                
                # تعبئة القيم الافتراضية للمعاملات الاختيارية
                for param, default_value in comp_config.optional_params.items():
                    if param not in component_config:
                        component_config[param] = default_value
                        logger.debug(f"Set default {param}={default_value} for {component_name}")
        
        # تعبئة إعدادات التدريب الافتراضية
        training_defaults = {
            "batch_size": 32,
            "max_epochs": 100,
            "learning_rate": 0.001,
            "weight_decay": 0.0,
            "gradient_accumulation_steps": 1,
            "mixed_precision": False,
            "early_stopping": {
                "patience": 10,
                "min_delta": 0.001
            }
        }
        
        training_config = sanitized_config.get("training", {})
        for key, default_value in training_defaults.items():
            if key not in training_config:
                training_config[key] = default_value
        
        sanitized_config["training"] = training_config
        
        return sanitized_config
    
    def save_config(self, config: Dict[str, Any], path: str) -> bool:
        """حفظ الإعدادات في ملف"""
        try:
            with open(path, 'w') as f:
                json.dump(config, f, indent=2)
            logger.info(f"✅ Configuration saved to {path}")
            return True
        except Exception as e:
            logger.error(f"❌ Failed to save config: {e}")
            return False
    
    def load_config(self, path: str) -> Tuple[Optional[Dict[str, Any]], Optional[str]]:
        """تحميل الإعدادات من ملف"""
        try:
            with open(path, 'r') as f:
                config = json.load(f)
            
            # التحقق من صحة الإعدادات المحملة
            is_valid, error_msg = self.validate(config)
            if not is_valid:
                return None, error_msg
            
            # تنقية الإعدادات
            config = self.sanitize(config)
            
            logger.info(f"✅ Configuration loaded from {path}")
            return config, None
        except Exception as e:
            logger.error(f"❌ Failed to load config: {e}")
            return None, str(e)