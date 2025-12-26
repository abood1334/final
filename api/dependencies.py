"""
API Dependencies - Manages service initialization and shutdown.

This module provides dependency injection for FastAPI endpoints using service classes
instead of global state.
"""
import logging
from pathlib import Path
from typing import Optional
import yaml

# Setup project path using shared utility
from api.utils import setup_project_path
project_root = setup_project_path(__file__)

from src.detection.attack_detector import AttackDetector, DetectionConfig
from src.detection.blockchain_service import BlockchainService
from api.services.model_service import ModelService
from api.services.preprocessor_service import PreprocessorService
from src.exceptions import ModelLoadError, ConfigurationError
from src.constants import DEFAULT_DEVICE, RESULTS_DIR, BEST_MODEL_NAME, DEFAULT_DATASET_NAME

logger = logging.getLogger(__name__)

# Service instances (initialized on startup)
model_service: Optional[ModelService] = None
preprocessor_service: Optional[PreprocessorService] = None
detector: Optional[AttackDetector] = None
blockchain_service: Optional[BlockchainService] = None
config: Optional[dict] = None


def load_config() -> dict:
    """Load configuration file."""
    try:
        config_path = Path(__file__).parent.parent / "config" / "config.yaml"
        if not config_path.exists():
            raise ConfigurationError(f"Config file not found: {config_path}")
        with open(config_path, 'r', encoding='utf-8') as f:
            config_data = yaml.safe_load(f)
            if not config_data:
                raise ConfigurationError("Config file is empty or invalid")
            return config_data
    except yaml.YAMLError as e:
        logger.error(f"Failed to parse config YAML: {e}", exc_info=True)
        raise ConfigurationError(f"Invalid YAML in config file: {e}") from e
    except Exception as e:
        logger.error(f"Failed to load config: {e}", exc_info=True)
        raise ConfigurationError(f"Failed to load config: {e}") from e


async def startup_services():
    """Initialize all services on API startup."""
    global model_service, preprocessor_service, detector, blockchain_service, config
    
    logger.info("Starting services...")
    
    # 1. Load configuration
    try:
        config = load_config()
        logger.info("Config loaded")
    except ConfigurationError as e:
        logger.error(f"Configuration error: {e}", exc_info=True)
        raise
    except (FileNotFoundError, PermissionError) as e:
        logger.error(f"Config file access error: {e}", exc_info=True)
        raise ConfigurationError(f"Cannot access config file: {e}") from e
    
    # 2. Initialize model service
    try:
        api_config = config.get('api', {})
        model_config = api_config.get('model', {})
        
        # Get model configuration with fallbacks
        dataset = (model_config.get('dataset') or 
                  config.get('hybrid_model', {}).get('save', {}).get('dataset') or 
                  config.get('dataset', {}).get('name'))
        model_type = (model_config.get('model_type') or 
                     config.get('hybrid_model', {}).get('save', {}).get('model_type'))
        base_dir = model_config.get('base_dir', RESULTS_DIR)
        device = model_config.get('device', DEFAULT_DEVICE)
        
        model_service = ModelService()
        
        if dataset and model_type:
            await model_service.load_model(
                project_root=project_root,
                dataset=dataset,
                model_type=model_type,
                base_dir=base_dir,
                device=device
            )
        else:
            logger.warning("Dataset or model_type not specified in config.yaml")
            logger.warning("Please add to config.yaml:")
            logger.warning("  api:")
            logger.warning("    model:")
            logger.warning("      dataset: 'UNSW-NB15'  # or your dataset name")
            logger.warning("      model_type: 'binary'  # or 'multi-class'")
            raise ModelLoadError(
                "Cannot load model: dataset and model_type must be specified in config.yaml"
            )
    except ModelLoadError as e:
        logger.error(f"Failed to load model: {e}", exc_info=True)
        raise
    except Exception as e:
        logger.error(f"Unexpected error loading model: {e}", exc_info=True)
        raise ModelLoadError(f"Failed to load model: {e}") from e
    
    # 3. Initialize preprocessor service
    try:
        api_config = config.get('api', {})
        preprocessor_config = api_config.get('preprocessor', {})
        dataset_name = (preprocessor_config.get('dataset_name') or 
                       config.get('dataset', {}).get('name', DEFAULT_DATASET_NAME))
        
        preprocessor_service = PreprocessorService()
        await preprocessor_service.initialize(dataset_name=dataset_name)
    except Exception as e:
        logger.warning(f"Preprocessor initialization failed: {e}", exc_info=True)
        preprocessor_service = None
    
    # 4. Initialize blockchain service (optional)
    api_config = config.get('api', {})
    api_blockchain = api_config.get('blockchain', {})
    blockchain_config = api_blockchain if api_blockchain else config.get('blockchain', {})
    
    if blockchain_config.get('enabled', False):
        try:
            logger.info("Attempting to connect to blockchain network...")
            blockchain_service = BlockchainService(blockchain_config)
            logger.info("Blockchain service initialized successfully")
        except Exception as e:
            logger.warning(f"Blockchain service not available: {e}")
            logger.info("System will continue without blockchain. All features except blockchain logging will work normally.")
            blockchain_service = None
    else:
        logger.info("Blockchain disabled in config (enabled: false)")
    
    # 5. Initialize attack detector
    try:
        api_config = config.get('api', {})
        api_detection = api_config.get('detection', {})
        detection_cfg = api_detection if api_detection else config.get('detection', {})
        
        detection_config = DetectionConfig(
            anomaly_threshold=detection_cfg.get('anomaly_threshold', 0.5),
            confidence_threshold=detection_cfg.get('confidence_threshold', 0.5),
            blockchain_enabled=detection_cfg.get('blockchain_enabled', False),
            auto_verify=detection_cfg.get('auto_verify', False),
            alert_on_high_confidence=detection_cfg.get('alert_on_high_confidence', True),
            alert_on_critical=detection_cfg.get('alert_on_critical', True),
            batch_size=detection_cfg.get('batch_size', 32),
            max_queue_size=detection_cfg.get('max_queue_size', 1000),
            enable_async_processing=detection_cfg.get('enable_async_processing', True),
            device=detection_cfg.get('device', 'cpu')
        )
        
        model = model_service.get_model()
        detector = AttackDetector(
            model=model,
            config=detection_config,
            blockchain_service=blockchain_service
        )
        logger.info("AttackDetector initialized")
    except Exception as e:
        logger.error(f"Failed to initialize AttackDetector: {e}", exc_info=True)
        raise
    
    logger.info("All services started successfully!")


async def shutdown_services():
    """Shutdown all services safely."""
    global detector, model_service, preprocessor_service
    
    logger.info("Shutting down services...")
    
    if detector:
        try:
            detector.close()
            logger.info("AttackDetector closed")
        except Exception as e:
            logger.error(f"Error closing detector: {e}", exc_info=True)
    
    if model_service:
        model_service.unload_model()
    
    if preprocessor_service:
        preprocessor_service.unload_preprocessor()
    
    logger.info("Services shutdown complete")


def get_model_service() -> ModelService:
    """Get model service instance."""
    if model_service is None:
        raise RuntimeError("Model service not initialized")
    return model_service


def get_preprocessor_service() -> Optional[PreprocessorService]:
    """Get preprocessor service instance."""
    return preprocessor_service


def get_detector() -> AttackDetector:
    """Get detector instance."""
    if detector is None:
        raise RuntimeError("Detector not initialized")
    return detector


def get_config() -> dict:
    """Get configuration."""
    if config is None:
        raise RuntimeError("Config not loaded")
    return config
