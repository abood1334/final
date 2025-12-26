"""
Pattern helpers to eliminate code duplication
Extracts common patterns like fit/transform, config access, and conditional processing
"""
from typing import Callable, Tuple, Optional, Any, Dict, List
import pandas as pd
import numpy as np


def fit_transform_splits(
    fit_func: Callable,
    transform_func: Callable,
    X_train: pd.DataFrame,
    X_val: pd.DataFrame,
    X_test: pd.DataFrame,
    *fit_args,
    **fit_kwargs
) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Apply fit on training data and transform on all splits.
    
    This helper eliminates the repeated pattern:
        fit_func(X_train, *fit_args, **fit_kwargs)
        X_train = transform_func(X_train)
        X_val = transform_func(X_val)
        X_test = transform_func(X_test)
    
    Args:
        fit_func: Function to fit on training data
        transform_func: Function to transform data
        X_train: Training features
        X_val: Validation features
        X_test: Test features
        *fit_args: Additional positional arguments for fit_func
        **fit_kwargs: Additional keyword arguments for fit_func
        
    Returns:
        Tuple of (X_train_transformed, X_val_transformed, X_test_transformed)
    """
    # Fit on training data only
    fit_func(X_train, *fit_args, **fit_kwargs)
    
    # Transform all splits
    X_train = transform_func(X_train)
    X_val = transform_func(X_val)
    X_test = transform_func(X_test)
    
    return X_train, X_val, X_test


def apply_to_splits(
    func: Callable,
    X_train: pd.DataFrame,
    X_val: pd.DataFrame,
    X_test: pd.DataFrame,
    *args,
    **kwargs
) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Apply the same function to all data splits.
    
    This helper eliminates the repeated pattern:
        X_train = func(X_train)
        X_val = func(X_val)
        X_test = func(X_test)
    
    Args:
        func: Function to apply to each split
        X_train: Training features
        X_val: Validation features
        X_test: Test features
        *args: Additional positional arguments for func
        **kwargs: Additional keyword arguments for func
        
    Returns:
        Tuple of (X_train_transformed, X_val_transformed, X_test_transformed)
    """
    return (
        func(X_train, *args, **kwargs),
        func(X_val, *args, **kwargs),
        func(X_test, *args, **kwargs)
    )


def safe_get_nested(config: Dict[str, Any], *keys, default: Any = None) -> Any:
    """
    Safely get nested config value without repeated existence checks.
    
    This helper eliminates the repeated pattern:
        if "key1" in config and "key2" in config["key1"]:
            value = config["key1"]["key2"]
    
    Args:
        config: Configuration dictionary
        *keys: Sequence of keys to traverse
        default: Default value if path doesn't exist
        
    Returns:
        Value at nested path or default
        
    Example:
        >>> config = {"model": {"som": {"map_size": (10, 10)}}}
        >>> safe_get_nested(config, "model", "som", "map_size")  # (10, 10)
        >>> safe_get_nested(config, "model", "dbn", "input_dim", default=32)  # 32
    """
    current = config
    for key in keys:
        if not isinstance(current, dict) or key not in current:
            return default
        current = current[key]
    return current


def set_nested_config(config: Dict[str, Any], value: Any, *keys) -> None:
    """
    Safely set nested config value, creating intermediate dictionaries as needed.
    
    This helper eliminates the repeated pattern:
        if "key1" in config:
            if "key2" not in config["key1"]:
                config["key1"]["key2"] = {}
            config["key1"]["key2"]["key3"] = value
    
    Args:
        config: Configuration dictionary (modified in place)
        value: Value to set
        *keys: Sequence of keys to traverse
        
    Example:
        >>> config = {}
        >>> set_nested_config(config, 32, "model", "dbn", "input_dim")
        >>> config  # {"model": {"dbn": {"input_dim": 32}}}
    """
    current = config
    for key in keys[:-1]:
        if key not in current:
            current[key] = {}
        current = current[key]
    current[keys[-1]] = value


def conditional_fit_transform(
    enabled: bool,
    fit_func: Callable,
    transform_func: Callable,
    X_train: pd.DataFrame,
    X_val: pd.DataFrame,
    X_test: pd.DataFrame,
    step_name: str,
    logger: Optional[Any] = None,
    *fit_args,
    **fit_kwargs
) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Conditionally apply fit/transform pattern with logging.
    
    This helper eliminates the repeated pattern:
        if enabled:
            logger.info(f"STEP X: {step_name}...")
            fit_func(X_train)
            X_train = transform_func(X_train)
            X_val = transform_func(X_val)
            X_test = transform_func(X_test)
        else:
            logger.info(f"STEP X: {step_name} disabled (skipping)")
    
    Args:
        enabled: Whether to perform the operation
        fit_func: Function to fit on training data
        transform_func: Function to transform data
        X_train: Training features
        X_val: Validation features
        X_test: Test features
        step_name: Name of the step for logging
        logger: Logger instance (optional)
        *fit_args: Additional positional arguments for fit_func
        **fit_kwargs: Additional keyword arguments for fit_func
        
    Returns:
        Tuple of (X_train, X_val, X_test) - transformed if enabled, unchanged otherwise
    """
    if not enabled:
        if logger:
            logger.info(f"{step_name} disabled (skipping)")
        return X_train, X_val, X_test
    
    if logger:
        logger.info(f"{step_name}...")
    return fit_transform_splits(
        fit_func, transform_func, X_train, X_val, X_test,
        *fit_args, **fit_kwargs
    )


def extract_nested_config(config: Dict[str, Any], top_key: str) -> Dict[str, Any]:
    """
    Extract nested config section, with fallback to full config.
    
    This helper eliminates the repeated pattern:
        if top_key in config:
            config = config[top_key]
        else:
            config = config  # or copy.deepcopy(config)
    
    Args:
        config: Full configuration dictionary
        top_key: Top-level key to extract
        
    Returns:
        Extracted config section or full config if key not found
    """
    if top_key not in config:
        return config
    value = config[top_key]
    return value.copy() if isinstance(value, dict) else value


def normalize_config_types(
    config: Dict[str, Any],
    type_conversions: Dict[str, Callable[[Any], Any]]
) -> Dict[str, Any]:
    """
    Apply type conversions to config values based on path patterns.
    
    This helper eliminates repeated type conversion logic like:
        if "model" in config and "som" in config["model"]:
            if "map_size" in config["model"]["som"]:
                if isinstance(config["model"]["som"]["map_size"], list):
                    config["model"]["som"]["map_size"] = tuple(...)
    
    Args:
        config: Configuration dictionary (modified in place)
        type_conversions: Dict mapping config paths to conversion functions
                        Paths use dot notation, e.g., "model.som.map_size"
        
    Returns:
        Modified config dictionary
        
    Example:
        >>> config = {"model": {"som": {"map_size": [10, 10]}}}
        >>> normalize_config_types(config, {
        ...     "model.som.map_size": lambda x: tuple(x) if isinstance(x, list) else x
        ... })
    """
    for path, converter in type_conversions.items():
        keys = path.split(".")
        value = safe_get_nested(config, *keys)
        if value is not None:
            converted = converter(value)
            set_nested_config(config, converted, *keys)
    return config


def apply_to_components(
    config: Dict[str, Any],
    component_names: List[str],
    func: Callable[[Dict[str, Any], str], None]
) -> None:
    """
    Apply a function to multiple components in config.
    
    This helper eliminates the repeated pattern:
        for component_name in ["som", "autoencoder", "attention"]:
            if component_name in config["model"]:
                func(config["model"][component_name], component_name)
    
    Args:
        config: Configuration dictionary
        component_names: List of component names to process
        func: Function to apply, receives (component_config, component_name)
    """
    if "model" not in config:
        return
    
    for component_name in component_names:
        if component_name in config["model"]:
            func(config["model"][component_name], component_name)

