"""
Common utilities for src modules
Centralizes logging setup, config loading, and path resolution to eliminate duplication
"""
import os
import logging
import yaml
import copy
from pathlib import Path
from typing import Optional, Dict, Any, List


def get_project_root() -> Path:
    """
    Get the project root directory.
    
    This function eliminates duplication of project root path resolution
    across multiple modules.
    
    Returns:
        Path: Project root directory path
    """
    # Start from src/utils/common.py
    # Go up: src/utils -> src -> project root
    current_file = Path(__file__).resolve()
    project_root = current_file.parent.parent.parent
    return project_root


def resolve_relative_path(relative_path: str, base_path: Optional[Path] = None) -> Path:
    """
    Resolve a relative path to an absolute path relative to project root.
    
    Args:
        relative_path: Relative path string
        base_path: Base path to resolve from (defaults to project root)
        
    Returns:
        Path: Absolute path
    """
    if os.path.isabs(relative_path):
        return Path(relative_path)
    
    base = base_path or get_project_root()
    return (base / relative_path).resolve()


def find_config_file(config_name: str = "config.yaml") -> Optional[Path]:
    """
    Find config file by searching common locations.
    
    This function eliminates duplication of config file finding logic
    across multiple modules.
    
    Args:
        config_name: Name of the config file (default: "config.yaml")
        
    Returns:
        Path: Path to config file if found, None otherwise
    """
    project_root = get_project_root()
    
    # Common config file locations
    possible_paths = [
        project_root / "config" / config_name,
        project_root.parent / "config" / config_name,
        Path("config") / config_name,
        Path("../config") / config_name,
        Path("../../config") / config_name,
    ]
    
    for path in possible_paths:
        if path.exists():
            return path.resolve()
    
    return None


def load_yaml_config(config_path: Optional[str] = None, config_name: str = "config.yaml", 
                     load_env: bool = True) -> Dict[str, Any]:
    """
    Load YAML configuration file with optional environment variable substitution.
    
    This function eliminates duplication of YAML config loading logic
    across multiple modules. Secrets can be loaded from environment variables
    to avoid hardcoding them in the config file.
    
    Args:
        config_path: Explicit path to config file (if None, will search)
        config_name: Name of config file if searching (default: "config.yaml")
        load_env: If True, load environment variables and substitute secrets
        
    Returns:
        Dict: Loaded configuration with environment variables substituted
        
    Raises:
        FileNotFoundError: If config file is not found
        ValueError: If YAML parsing fails
    """
    if config_path is None:
        config_file = find_config_file(config_name)
        if config_file is None:
            raise FileNotFoundError(
                f"Config file '{config_name}' not found. "
                f"Searched in: {get_project_root() / 'config'}"
            )
        config_path = str(config_file)
    
    config_path = Path(config_path)
    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")
    
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = yaml.safe_load(f) or {}
        
        # Load environment variables and substitute secrets
        if load_env:
            config = _substitute_env_variables(config)
        
        return config
    except yaml.YAMLError as e:
        raise ValueError(f"Invalid YAML configuration: {str(e)}")


def _substitute_env_variables(config: Dict[str, Any]) -> Dict[str, Any]:
    """
    Substitute environment variables for sensitive configuration values.
    
    This function replaces hardcoded secrets in the config with values from
    environment variables, following security best practices.
    
    Args:
        config: Configuration dictionary loaded from YAML
        
    Returns:
        Dict: Configuration with environment variables substituted
    """
    import os
    
    # Try to load python-dotenv if available (for .env file support)
    try:
        from dotenv import load_dotenv
        load_dotenv()  # Load .env file if it exists
    except ImportError:
        # python-dotenv not installed, use system environment only
        pass
    
    # Map of config paths to environment variable names
    env_mappings = {
        # Blockchain secrets
        ('blockchain', 'private_key'): 'BLOCKCHAIN_PRIVATE_KEY',
        ('blockchain', 'rpc_url'): 'BLOCKCHAIN_RPC_URL',
        ('blockchain', 'contract_address'): 'BLOCKCHAIN_CONTRACT_ADDRESS',
        
        # Email secrets
        ('email', 'username'): 'EMAIL_USERNAME',
        ('email', 'password'): 'EMAIL_PASSWORD',
        ('email', 'from_email'): 'EMAIL_FROM_EMAIL',
        ('email', 'to_emails'): 'EMAIL_TO_EMAILS',  # Comma-separated list
        ('email', 'smtp_host'): 'EMAIL_SMTP_HOST',
        ('email', 'smtp_port'): 'EMAIL_SMTP_PORT',
    }
    
    # Create a deep copy to avoid modifying original
    config = copy.deepcopy(config)
    
    # Substitute environment variables
    for (section, key), env_var in env_mappings.items():
        env_value = os.getenv(env_var)
        if env_value is not None:
            # Navigate to the config section
            if section in config:
                # Handle special cases
                if key == 'to_emails' and isinstance(env_value, str):
                    # Convert comma-separated string to list
                    config[section][key] = [e.strip() for e in env_value.split(',')]
                elif key == 'smtp_port' and isinstance(env_value, str):
                    # Convert port to integer
                    try:
                        config[section][key] = int(env_value)
                    except ValueError:
                        pass  # Keep original value if conversion fails
                else:
                    config[section][key] = env_value
    
    return config


def setup_logger(
    name: Optional[str] = None,
    level: int = logging.INFO,
    format_string: Optional[str] = None
) -> logging.Logger:
    """
    Setup and configure a logger with standard formatting.
    
    This function eliminates duplication of logging setup logic
    across multiple modules.
    
    Args:
        name: Logger name (defaults to calling module name)
        level: Logging level (default: INFO)
        format_string: Custom format string (default: standard format)
        
    Returns:
        logging.Logger: Configured logger instance
    """
    if name is None:
        import inspect
        frame = inspect.currentframe().f_back
        name = frame.f_globals.get('__name__', 'unknown')
    
    logger = logging.getLogger(name)
    
    # Only add handler if logger doesn't have one
    if not logger.handlers:
        handler = logging.StreamHandler()
        if format_string is None:
            format_string = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        formatter = logging.Formatter(format_string)
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(level)
    
    return logger


def get_dataset_config(config: Dict[str, Any], dataset_name: str) -> Dict[str, Any]:
    """
    Extract dataset-specific configuration from main config.
    
    Args:
        config: Full configuration dictionary
        dataset_name: Name of the dataset
        
    Returns:
        Dict: Dataset-specific configuration
        
    Raises:
        KeyError: If dataset not found in config
    """
    # Get dataset-specific config
    excluded_keys = {'model', 'pso', 'training', 'paths', 'common', 'api', 'blockchain', 'detection'}
    available_datasets = [k for k in config.keys() if k not in excluded_keys]
    
    if dataset_name not in config:
        raise KeyError(
            f"Dataset '{dataset_name}' not found in config. "
            f"Available datasets: {available_datasets}"
        )
    
    return config[dataset_name]


def resolve_path_from_config(
    config_path: str,
    base_path: Optional[Path] = None,
    fallback_to_cwd: bool = True
) -> Path:
    """
    Resolve a path from config, handling both absolute and relative paths.
    
    This function eliminates duplication of path resolution logic,
    especially for handling paths that might be relative to project root
    or current working directory.
    
    Args:
        config_path: Path string from config (can be absolute or relative)
        base_path: Base path for resolution (defaults to project root)
        fallback_to_cwd: If True, try current working directory if path not found
        
    Returns:
        Path: Resolved absolute path
    """
    if os.path.isabs(config_path):
        return Path(config_path)
    
    # Try relative to project root first
    project_root = base_path or get_project_root()
    resolved = project_root / config_path
    
    if resolved.exists():
        return resolved.resolve()
    
    # Fallback to current working directory
    if fallback_to_cwd:
        cwd_path = Path(os.getcwd()) / config_path
        if cwd_path.exists():
            return cwd_path.resolve()
    
    # Return the resolved path even if it doesn't exist
    # (caller can check existence)
    return resolved.resolve()

