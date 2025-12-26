"""
Custom exception hierarchy for the cybersecurity ML project.

This module provides a structured exception hierarchy to improve error handling
and make debugging easier by providing specific exception types for different error scenarios.
"""


class ModelError(Exception):
    """Base exception for model-related errors."""
    pass


class ModelLoadError(ModelError):
    """Raised when model loading fails."""
    pass


class ModelNotLoadedError(ModelError):
    """Raised when model is accessed but not loaded."""
    pass


class ModelPredictionError(ModelError):
    """Raised when model prediction fails."""
    pass


class ModelSaveError(ModelError):
    """Raised when model saving fails."""
    pass


class PreprocessingError(Exception):
    """Base exception for preprocessing-related errors."""
    pass


class DataLoadError(Exception):
    """Raised when data loading fails."""
    pass


class ConfigurationError(Exception):
    """Raised when configuration is invalid or missing."""
    pass


class ServiceError(Exception):
    """Base exception for API service-related errors."""
    pass


class ModelServiceError(ServiceError):
    """Raised when model service operations fail."""
    pass


class PreprocessorServiceError(ServiceError):
    """Raised when preprocessor service operations fail."""
    pass


class TestingServiceError(ServiceError):
    """Raised when testing service operations fail."""
    pass


class PredictionServiceError(ServiceError):
    """Raised when prediction service operations fail."""
    pass






