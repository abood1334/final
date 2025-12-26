"""
Validation helpers to eliminate repeated validation and error checking patterns
"""
from typing import Any, Optional, Callable, Tuple, Dict
import torch
import numpy as np
import pandas as pd
import logging

logger = logging.getLogger(__name__)


def safe_get_with_default(
    obj: Any,
    attr: str,
    default: Any = None,
    check_hasattr: bool = True
) -> Any:
    """
    Safely get attribute with default, eliminating repeated hasattr/getattr patterns.
    
    This helper eliminates the repeated pattern:
        if hasattr(obj, attr):
            value = getattr(obj, attr)
        else:
            value = default
    
    Args:
        obj: Object to get attribute from
        attr: Attribute name
        default: Default value if attribute doesn't exist
        check_hasattr: Whether to check hasattr first (default: True)
        
    Returns:
        Attribute value or default
    """
    if not check_hasattr:
        return getattr(obj, attr, default)
    if not hasattr(obj, attr):
        return default
    return getattr(obj, attr, default)


def validate_tensor_input(
    x: torch.Tensor,
    expected_dim: Optional[int] = None,
    expected_shape: Optional[Tuple] = None,
    check_nan: bool = True,
    check_inf: bool = True,
    logger_instance: Optional[logging.Logger] = None
) -> None:
    """
    Validate tensor input with common checks.
    
    This helper eliminates repeated validation patterns:
        if x is None: raise ValueError
        if not torch.is_tensor(x): raise TypeError
        if x.ndim != 2: raise ValueError
        if x.shape[1] != expected_dim: raise ValueError
        if torch.isnan(x).any(): logger.warning
    
    Args:
        x: Input tensor to validate
        expected_dim: Expected last dimension (e.g., input_dim)
        expected_shape: Expected full shape tuple
        check_nan: Whether to check for NaN values
        check_inf: Whether to check for Inf values
        logger_instance: Logger instance (defaults to module logger)
        
    Raises:
        ValueError: If validation fails
        TypeError: If input is not a tensor
    """
    log = logger_instance or logger
    
    if x is None:
        raise ValueError("Input tensor cannot be None")
    
    if not torch.is_tensor(x):
        raise TypeError(f"Input must be a torch.Tensor, got {type(x)}")
    
    if expected_shape is not None:
        if x.shape != expected_shape:
            raise ValueError(f"Input shape mismatch: expected {expected_shape}, got {x.shape}")
    elif expected_dim is not None:
        if x.ndim != 2:
            raise ValueError(f"Input must be 2D tensor, got shape {x.shape}")
        if x.shape[1] != expected_dim:
            raise ValueError(f"Input dimension mismatch: expected {expected_dim}, got {x.shape[1]}")
    
    if check_nan and torch.isnan(x).any():
        log.warning("Input contains NaN values")
    
    if check_inf and torch.isinf(x).any():
        log.warning("Input contains Inf values")


def validate_array_input(
    x: np.ndarray,
    expected_dim: Optional[int] = None,
    min_dim: int = 1,
    max_dim: Optional[int] = None,
    check_empty: bool = True,
    logger_instance: Optional[logging.Logger] = None
) -> None:
    """
    Validate numpy array input with common checks.
    
    This helper eliminates repeated validation patterns for numpy arrays.
    
    Args:
        x: Input array to validate
        expected_dim: Expected last dimension
        min_dim: Minimum number of dimensions
        max_dim: Maximum number of dimensions
        check_empty: Whether to check if array is empty
        logger_instance: Logger instance (defaults to module logger)
        
    Raises:
        ValueError: If validation fails
        TypeError: If input is not a numpy array
    """
    log = logger_instance or logger
    
    if x is None:
        raise ValueError("Input array cannot be None")
    
    if not isinstance(x, np.ndarray):
        x = np.asarray(x)
    
    if check_empty and x.shape[0] == 0:
        raise ValueError("Input array is empty")
    
    if x.ndim < min_dim:
        raise ValueError(f"Input must have at least {min_dim} dimensions, got {x.ndim}")
    
    if max_dim is not None and x.ndim > max_dim:
        raise ValueError(f"Input must have at most {max_dim} dimensions, got {x.ndim}")
    
    if expected_dim is not None and x.ndim >= 2:
        if x.shape[1] != expected_dim:
            raise ValueError(f"Input dimension mismatch: expected {expected_dim}, got {x.shape[1]}")


def safe_convert_to_float(
    value: Any,
    default: float = 0.0,
    logger_instance: Optional[logging.Logger] = None
) -> float:
    """
    Safely convert value to float with error handling.
    
    This helper eliminates the repeated pattern:
        try:
            value = float(value)
        except Exception:
            logger.warning("Invalid value, using default")
            value = default
    
    Args:
        value: Value to convert
        default: Default value if conversion fails
        logger_instance: Logger instance (optional)
        
    Returns:
        Converted float value or default
    """
    try:
        return float(value)
    except (ValueError, TypeError) as e:
        if logger_instance:
            logger_instance.warning(f"Failed to convert {value} to float: {e}, using default {default}")
        return default


def safe_get_index(
    arr: np.ndarray,
    index: int,
    default: Any = None,
    logger_instance: Optional[logging.Logger] = None
) -> Any:
    """
    Safely get array index with bounds checking.
    
    This helper eliminates the repeated pattern:
        if index < 0 or index >= len(arr):
            logger.warning("Index out of range")
            return default
        return arr[index]
    
    Args:
        arr: Array to index
        index: Index to access
        default: Default value if index is out of bounds
        logger_instance: Logger instance (optional)
        
    Returns:
        Array element or default
    """
    if index < 0 or index >= len(arr):
        if logger_instance:
            logger_instance.warning(f"Index {index} out of range [0, {len(arr)}), using default")
        return default
    return arr[index]


def conditional_execute(
    condition: bool,
    func: Callable,
    *args,
    logger_instance: Optional[logging.Logger] = None,
    log_message: Optional[str] = None,
    **kwargs
) -> Optional[Any]:
    """
    Conditionally execute a function with optional logging.
    
    This helper eliminates the repeated pattern:
        if condition:
            if logger:
                logger.info(message)
            return func(*args, **kwargs)
        else:
            if logger:
                logger.info(f"{message} disabled (skipping)")
            return None
    
    Args:
        condition: Whether to execute the function
        func: Function to execute
        *args: Positional arguments for func
        logger_instance: Logger instance (optional)
        log_message: Message to log (optional)
        **kwargs: Keyword arguments for func
        
    Returns:
        Function result if condition is True, None otherwise
    """
    log = logger_instance or logger
    
    if not condition:
        if log and log_message:
            log.info(f"{log_message} disabled (skipping)")
        return None
    
    if log and log_message:
        log.info(log_message)
    return func(*args, **kwargs)


def safe_try_except(
    func: Callable,
    *args,
    default: Any = None,
    error_message: Optional[str] = None,
    logger_instance: Optional[logging.Logger] = None,
    raise_on_error: bool = False,
    **kwargs
) -> Any:
    """
    Safely execute function with error handling and optional logging.
    
    This helper eliminates the repeated pattern:
        try:
            return func(*args, **kwargs)
        except Exception as e:
            if logger:
                logger.error(f"{error_message}: {e}")
            if raise_on_error:
                raise
            return default
    
    Args:
        func: Function to execute
        *args: Positional arguments for func
        default: Default value if function fails
        error_message: Error message for logging
        logger_instance: Logger instance (optional)
        raise_on_error: Whether to re-raise exception
        **kwargs: Keyword arguments for func
        
    Returns:
        Function result or default if error occurs
    """
    log = logger_instance or logger
    
    try:
        return func(*args, **kwargs)
    except Exception as e:
        if log and error_message:
            log.error(f"{error_message}: {e}")
        if raise_on_error:
            raise
        return default


def process_with_skip_on_error(
    items: list,
    process_func: Callable,
    skip_condition: Optional[Callable[[Exception], bool]] = None,
    logger_instance: Optional[logging.Logger] = None,
    error_prefix: str = "Error processing item"
) -> list:
    """
    Process items with skip-on-error pattern.
    
    This helper eliminates the repeated pattern:
        results = []
        for i, item in enumerate(items):
            try:
                result = process_func(item)
                results.append(result)
            except Exception as e:
                logger.warning(f"{error_prefix} {i}: {e}, skipping")
                continue
        return results
    
    Args:
        items: List of items to process
        process_func: Function to process each item
        skip_condition: Optional function to determine if error should be skipped
        logger_instance: Logger instance (optional)
        error_prefix: Prefix for error messages
        
    Returns:
        List of successfully processed items
    """
    log = logger_instance or logger
    results = []
    
    for i, item in enumerate(items):
        try:
            results.append(process_func(item, i))
        except Exception as e:
            if skip_condition and not skip_condition(e):
                raise
            if log:
                log.warning(f"{error_prefix} {i}: {e}, skipping")
    
    return results


def validate_positive_values(
    config: Dict[str, Any],
    keys: Dict[str, str],
    logger_instance: Optional[logging.Logger] = None
) -> Tuple[bool, Optional[str]]:
    """
    Validate that specified config values are positive numbers.
    
    This helper eliminates the repeated pattern:
        if key in config and config[key] <= 0:
            return False, f"{key} must be positive"
    
    Args:
        config: Configuration dictionary
        keys: Dictionary mapping config keys to error messages
        logger_instance: Logger instance (optional)
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    for key, error_msg in keys.items():
        if key in config and config[key] <= 0:
            return False, error_msg
    return True, None

