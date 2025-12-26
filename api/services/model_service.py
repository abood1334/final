"""
Model Service for managing model lifecycle and operations.

This service encapsulates model loading, state management, and provides
a clean interface for model operations without global state.
"""

import logging
from pathlib import Path
from typing import Optional, Any
import glob

from src.models.hybrid_model import HybridModel
from src.exceptions import ModelLoadError, ModelNotLoadedError
from src.constants import DEFAULT_DEVICE, BEST_MODEL_NAME, RESULTS_DIR

logger = logging.getLogger(__name__)


class ModelService:
    """
    Service for managing model lifecycle and operations.
    
    Encapsulates model loading, state management, and provides dependency injection
    for FastAPI endpoints.
    """
    
    def __init__(self):
        """Initialize the model service."""
        self._model: Optional[HybridModel] = None
        self._loaded: bool = False
        self._model_path: Optional[str] = None
    
    @property
    def is_loaded(self) -> bool:
        """Check if model is loaded."""
        return self._loaded
    
    @property
    def model_path(self) -> Optional[str]:
        """Get the path of the loaded model."""
        return self._model_path
    
    async def load_model(
        self,
        model_path: Optional[str] = None,
        project_root: Optional[Path] = None,
        dataset: Optional[str] = None,
        model_type: Optional[str] = None,
        base_dir: str = RESULTS_DIR,
        device: str = DEFAULT_DEVICE
    ) -> None:
        """
        Load model from file or search for model in standard locations.
        
        Args:
            model_path: Explicit path to model file (if provided, used directly)
            project_root: Project root directory for path resolution
            dataset: Dataset name for model search
            model_type: Model type ('binary' or 'multi-class') for model search
            base_dir: Base directory for model search (default: 'Results')
            device: Device to load model on (default: 'cpu')
            
        Raises:
            ModelLoadError: If model loading fails
        """
        if model_path:
            # Use explicit path
            if not Path(model_path).exists():
                raise ModelLoadError(f"Model file not found: {model_path}")
            await self._load_model_from_path(model_path, device)
            return
        
        # Search for model in standard locations
        if not project_root or not dataset or not model_type:
            raise ModelLoadError(
                "Cannot search for model: project_root, dataset, and model_type must be provided"
            )
        
        search_paths = [
            str(project_root / base_dir / dataset / model_type / f"{BEST_MODEL_NAME}.pth"),
            str(project_root / base_dir / dataset / model_type / "hybrid_model*.pth"),
        ]
        
        logger.info(f"Searching for model in: {base_dir}/{dataset}/{model_type}/")
        
        model_path = None
        for pattern in search_paths:
            files = glob.glob(pattern)
            if files:
                files.sort(key=lambda x: Path(x).stat().st_mtime, reverse=True)
                model_path = files[0]
                logger.info(f"Found model: {model_path}")
                break
        
        if not model_path:
            error_msg = f"No model file found in {base_dir}/{dataset}/{model_type}/"
            raise ModelLoadError(error_msg)
        
        await self._load_model_from_path(model_path, device)
    
    async def _load_model_from_path(self, model_path: str, device: str) -> None:
        """
        Load model from specific file path.
        
        Args:
            model_path: Path to model file
            device: Device to load model on
            
        Raises:
            ModelLoadError: If model loading fails
        """
        try:
            self._model = HybridModel.load_model(load_path=model_path, device=device)
            self._model_path = model_path
            self._loaded = True
            logger.info("Model loaded successfully")
        except FileNotFoundError as e:
            logger.error(f"Model file not found: {model_path}", exc_info=True)
            raise ModelLoadError(f"Model file not found: {model_path}") from e
        except (OSError, PermissionError) as e:
            logger.error(f"Model file access error: {e}", exc_info=True)
            raise ModelLoadError(f"Cannot access model file: {e}") from e
        except (ValueError, RuntimeError) as e:
            logger.error(f"Model loading error: {e}", exc_info=True)
            raise ModelLoadError(f"Failed to load model: {e}") from e
        except Exception as e:
            logger.error(f"Unexpected error loading model: {e}", exc_info=True)
            raise ModelLoadError(f"Failed to load model: {e}") from e
    
    def get_model(self) -> HybridModel:
        """
        Get the loaded model instance.
        
        Returns:
            HybridModel: The loaded model
            
        Raises:
            ModelNotLoadedError: If model is not loaded
        """
        if not self._loaded or self._model is None:
            raise ModelNotLoadedError("Model not loaded. Call load_model() first.")
        return self._model
    
    def unload_model(self) -> None:
        """Unload the model and free resources."""
        self._model = None
        self._loaded = False
        self._model_path = None
        logger.info("Model unloaded")

