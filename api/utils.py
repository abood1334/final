"""
Shared utilities for API routes
"""
import sys
import logging
from pathlib import Path
from typing import List, Optional, Dict, Any
import numpy as np
import pandas as pd

logger = logging.getLogger(__name__)


def setup_project_path(file_path: str) -> Path:
    """
    Setup project root path and add it to sys.path.
    
    Args:
        file_path: __file__ from the calling module
        
    Returns:
        Path: Project root path
    """
    # Determine project root based on file location
    # api/ files: parent.parent
    # api/routes/ files: parent.parent.parent
    current_file = Path(file_path)
    if current_file.parent.name == "routes":
        project_root = current_file.parent.parent.parent
    elif current_file.parent.name == "api":
        project_root = current_file.parent.parent
    else:
        project_root = current_file.parent.parent
    
    if str(project_root) not in sys.path:
        sys.path.insert(0, str(project_root))
    
    return project_root


def preprocess_features(
    features_list: List[List[float]], 
    preprocessor
) -> np.ndarray:
    """
    Convert list of lists to DataFrame and process using DataPreprocessor.
    
    This is a shared utility function to avoid duplication across routes.
    
    Args:
        features_list: List of lists containing feature values
        preprocessor: DataPreprocessor instance
        
    Returns:
        np.ndarray: Processed features as numpy array
    """
    if not preprocessor:
        return np.array(features_list)
    
    try:
        # Get feature names
        if hasattr(preprocessor, 'feature_names_after_encoding') and preprocessor.feature_names_after_encoding:
            feature_names = preprocessor.feature_names_after_encoding
        else:
            # Fallback: use default names
            num_features = len(features_list[0]) if features_list else 0
            feature_names = [f'feature_{i}' for i in range(num_features)]
            logger.warning(f"⚠️ Using default feature names ({num_features} features)")
        
        # Create DataFrame
        df = pd.DataFrame(features_list, columns=feature_names[:len(features_list[0])])
        
        # Process data
        df_processed = preprocessor.transform(df)
        
        # Convert to numpy array
        return df_processed.values.astype(float)
        
    except Exception as e:
        logger.error(f"❌ Preprocessing error: {e}")
        import traceback
        logger.debug(traceback.format_exc())
        # Fallback: return data as-is
        return np.array(features_list)


def attack_record_to_attack_info(attack) -> Dict[str, Any]:
    """
    Convert AttackRecord to AttackInfo dictionary.
    
    This helper function eliminates duplication of conversion logic
    across multiple endpoints.
    
    Args:
        attack: AttackRecord instance
        
    Returns:
        Dict[str, Any]: Dictionary with AttackInfo fields
    """
    return {
        "attack_id": attack.attack_id,
        "timestamp": attack.timestamp,
        "attack_type": attack.attack_type.value,
        "confidence": attack.confidence,
        "anomaly_score": attack.anomaly_score,
        "source_ip": attack.source_ip,
        "destination_ip": attack.destination_ip,
        "protocol": attack.protocol,
        "port": attack.port,
        "device_name": attack.device_name,
        "mac_address": attack.mac_address,
        "verified": attack.verified,
        "blockchain_tx_hash": getattr(attack, 'blockchain_tx_hash', None)
    }


def safe_preprocess(
    samples: List[List[float]],
    preprocessor,
    logger_instance: Optional[logging.Logger] = None
) -> np.ndarray:
    """
    Safely preprocess samples with error handling and fallback.
    
    Args:
        samples: List of feature lists
        preprocessor: DataPreprocessor instance or None
        logger_instance: Optional logger instance (defaults to module logger)
        
    Returns:
        np.ndarray: Processed features
    """
    log = logger_instance or logger
    
    if not preprocessor:
        log.warning("⚠️ No preprocessor available, using raw features")
        return np.array(samples)
    
    try:
        # Try using preprocessor's transform method directly if it accepts list of lists
        if hasattr(preprocessor, 'transform') and hasattr(preprocessor.transform, '__code__'):
            # Check if transform accepts list of lists (some implementations do)
            try:
                X_processed = preprocessor.transform(samples, apply_scaler=True)
                log.info(f"✅ Preprocessing successful. Shape: {X_processed.shape}")
                return X_processed
            except (TypeError, AttributeError):
                # Fall back to DataFrame conversion
                pass
        
        # Use shared preprocess_features utility
        X_processed = preprocess_features(samples, preprocessor)
        log.info(f"✅ Preprocessing successful. Shape: {X_processed.shape}")
        return X_processed
        
    except Exception as e:
        log.warning(f"⚠️ Preprocessing failed: {e}, using raw features")
        return np.array(samples)


def adjust_model_input_dimensions(
    X: np.ndarray,
    model,
    logger_instance: Optional[logging.Logger] = None
) -> np.ndarray:
    """
    Adjust input dimensions to match model's expected input_dim.
    
    This helper function eliminates duplication of dimension adjustment logic
    across multiple endpoints and files.
    
    Args:
        X: Input features array (n_samples, n_features)
        model: Model instance with optional input_dim attribute
        logger_instance: Optional logger instance (defaults to module logger)
        
    Returns:
        np.ndarray: Adjusted features array with correct dimensions
    """
    log = logger_instance or logger
    
    if not hasattr(model, 'input_dim') or not model.input_dim:
        return X
    
    expected_dim = model.input_dim
    actual_dim = X.shape[1]
    
    if actual_dim == expected_dim:
        return X
    
    log.warning(f"⚠️ Dimension mismatch: got {actual_dim}, expected {expected_dim}")
    
    if actual_dim > expected_dim:
        # Truncate excess dimensions
        X_adjusted = X[:, :expected_dim]
        log.info(f"✂️ Truncated to {expected_dim} dimensions")
        return X_adjusted
    elif actual_dim < expected_dim:
        # Pad with zeros
        padding = np.zeros((X.shape[0], expected_dim - actual_dim))
        X_adjusted = np.hstack([X, padding])
        log.info(f"📏 Padded to {expected_dim} dimensions")
        return X_adjusted
    
    return X

