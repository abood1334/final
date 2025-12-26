"""
Centralized constants for the cybersecurity ML project.

This module contains all magic numbers and strings used throughout the codebase
to improve maintainability and reduce duplication.
"""

# Model-related constants
BEST_MODEL_NAME = "best_model"
DEFAULT_MODEL_NAME = "hybrid_model"

# Device constants
DEFAULT_DEVICE = "cpu"
CUDA_DEVICE = "cuda"

# Training constants
DEFAULT_BATCH_SIZE = 128
DEFAULT_LEARNING_RATE = 0.001
EARLY_STOPPING_PATIENCE = 10
EARLY_STOPPING_MIN_DELTA = 0.001

# Detection constants
MIN_CONFIDENCE_THRESHOLD = 0.5
DEFAULT_ANOMALY_THRESHOLD = 0.5
DEFAULT_BATCH_SIZE_DETECTION = 32
MAX_QUEUE_SIZE = 1000

# Class indices
NORMAL_CLASS_INDEX = 0

# Dataset constants
DEFAULT_DATASET_NAME = "NSL-KDD"
DEFAULT_N_SAMPLES = 1000

# API constants
DEFAULT_API_PORT = 8000
DEFAULT_API_HOST = "0.0.0.0"

# File paths
RESULTS_DIR = "Results"
MODELS_DIR = "models"
CONFIG_DIR = "config"
CONFIG_FILE_NAME = "config.yaml"

# Preprocessing constants
DEFAULT_RANDOM_STATE = 42
DEFAULT_TRAIN_RATIO = 0.7
DEFAULT_VAL_RATIO = 0.15
DEFAULT_TEST_RATIO = 0.15

# Loss weights (defaults)
DEFAULT_RECONSTRUCTION_WEIGHT = 0.33
DEFAULT_CLUSTERING_WEIGHT = 0.33
DEFAULT_CLASSIFICATION_WEIGHT = 0.34



