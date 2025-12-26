"""
Preprocessor Service for managing data preprocessing operations.

This service encapsulates preprocessor initialization, loading, and provides
a clean interface for preprocessing operations without global state.
"""

import logging
from typing import Optional

from src.utils.preprocessing import DataPreprocessor
from src.exceptions import PreprocessorServiceError
from src.constants import DEFAULT_DATASET_NAME

logger = logging.getLogger(__name__)


class PreprocessorService:
    """
    Service for managing data preprocessor lifecycle and operations.
    
    Encapsulates preprocessor initialization, transformer loading, and provides
    dependency injection for FastAPI endpoints.
    """
    
    def __init__(self):
        """Initialize the preprocessor service."""
        self._preprocessor: Optional[DataPreprocessor] = None
        self._initialized: bool = False
        self._dataset_name: Optional[str] = None
    
    @property
    def is_initialized(self) -> bool:
        """Check if preprocessor is initialized."""
        return self._initialized
    
    @property
    def dataset_name(self) -> Optional[str]:
        """Get the dataset name for the preprocessor."""
        return self._dataset_name
    
    async def initialize(
        self,
        dataset_name: str = DEFAULT_DATASET_NAME,
        config_path: Optional[str] = None
    ) -> None:
        """
        Initialize the preprocessor for a specific dataset.
        
        Args:
            dataset_name: Name of the dataset
            config_path: Optional path to config file
            
        Raises:
            PreprocessorServiceError: If initialization fails
        """
        try:
            self._preprocessor = DataPreprocessor(
                dataset_name=dataset_name,
                config_path=config_path
            )
            
            # Load saved transformers
            self._preprocessor.load_transformers()
            
            # Verify preprocessor is ready
            if not self._preprocessor._is_fitted:
                logger.warning("Preprocessor transformers not loaded correctly")
            else:
                logger.info(f"Preprocessor initialized for dataset: {dataset_name}")
            
            # Check scaler
            if 'scaler' not in self._preprocessor.scalers or self._preprocessor.scalers['scaler'] is None:
                logger.warning("Scaler not loaded, data may not be normalized correctly")
            else:
                scaler_type = type(self._preprocessor.scalers['scaler']).__name__
                logger.info(f"Scaler loaded: {scaler_type}")
            
            # Check feature names
            if hasattr(self._preprocessor, 'feature_names_after_encoding') and \
               self._preprocessor.feature_names_after_encoding:
                logger.info(
                    f"Feature names loaded: {len(self._preprocessor.feature_names_after_encoding)} features"
                )
            else:
                logger.warning("Feature names not loaded, preprocessor may not work correctly")
            
            self._dataset_name = dataset_name
            self._initialized = True
            
        except (ValueError, FileNotFoundError) as e:
            logger.error(f"Preprocessor configuration error: {e}", exc_info=True)
            raise PreprocessorServiceError(f"Preprocessor configuration error: {e}") from e
        except Exception as e:
            logger.error(f"Preprocessor initialization failed: {e}", exc_info=True)
            raise PreprocessorServiceError(f"Failed to initialize preprocessor: {e}") from e
    
    def get_preprocessor(self) -> Optional[DataPreprocessor]:
        """
        Get the preprocessor instance.
        
        Returns:
            DataPreprocessor: The preprocessor instance, or None if not initialized
        """
        return self._preprocessor
    
    def unload_preprocessor(self) -> None:
        """Unload the preprocessor and free resources."""
        self._preprocessor = None
        self._initialized = False
        self._dataset_name = None
        logger.info("Preprocessor unloaded")

