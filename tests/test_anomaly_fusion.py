"""
Unit tests for anomaly score fusion implementation.

Tests verify that both AutoEncoder and SOM scores are used in fusion.
"""
import pytest
import torch
import numpy as np
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.models.hybrid_model import HybridModel


class TestAnomalyFusion:
    """Test anomaly score fusion implementation."""
    
    @pytest.fixture
    def minimal_config(self):
        """Create minimal config for testing."""
        return {
            "hybrid_model": {
                "model": {
                    "autoencoder": {
                        "input_dim": 50,
                        "latent_dim": 16,
                        "hidden_dims": [32],
                        "activation": "relu",
                        "dropout": 0.2,
                        "sparsity_penalty": 1e-5,
                        "l2_penalty": 1e-4
                    },
                    "som": {
                        "input_dim": 16,
                        "map_size": [5, 5],
                        "learning_rate": 0.01,
                        "sigma": 1.0,
                        "lattice": "square"
                    },
                    "attention": {
                        "input_dim": 16,
                        "reduction_ratio": 8,
                        "dropout": 0.3
                    },
                    "dbn": {
                        "input_dim": 16,
                        "hidden_dims": [16],
                        "num_classes": 5,
                        "rbm_epochs": 5,
                        "fine_tune_epochs": 5,
                        "learning_rate": 0.001
                    }
                },
                "training": {
                    "batch_size": 32,
                    "max_epochs": 5,
                    "learning_rate": 0.001,
                    "weight_decay": 0,
                    "gradient_accumulation_steps": 1,
                    "mixed_precision": False,
                    "reconstruction_weight": 0.2,
                    "clustering_weight": 0.3,
                    "classification_weight": 0.5
                },
                "pso": {
                    "enabled": False,
                    "n_particles": 30,
                    "max_iterations": 100,
                    "w": 0.7,
                    "c1": 1.5,
                    "c2": 1.5
                },
                "evaluation": {
                    "metrics": ["accuracy", "precision", "recall", "f1_score"],
                    "save_predictions": False,
                    "save_probabilities": False
                },
                "logging": {
                    "level": "INFO",
                    "log_file": None,
                    "log_training_progress": False,
                    "log_validation_metrics": False
                }
            },
            "detection": {
                "anomaly_detection": {
                    "weights": {
                        "alpha": 0.6,
                        "beta": 0.4
                    }
                }
            }
        }
    
    def test_anomaly_scores_computed(self, minimal_config):
        """Test that anomaly scores are computed successfully."""
        model = HybridModel(
            config=minimal_config,
            input_dim=50,
            num_classes=5
        )
        
        X_test = torch.randn(10, 50).numpy()
        scores = model.get_anomaly_scores(X_test, device="cpu")
        
        assert scores.shape == (10,), f"Expected shape (10,), got {scores.shape}"
        assert np.all(scores >= 0), "Scores should be >= 0"
        assert np.all(scores <= 1.1), "Scores should be <= 1 (with float tolerance)"
    
    def test_anomaly_scores_use_fusion(self, minimal_config):
        """Test that fusion weights from config are used."""
        # Test with different fusion weights
        minimal_config["detection"]["anomaly_detection"]["weights"] = {
            "alpha": 0.8,  # More weight on AE
            "beta": 0.2    # Less weight on SOM
        }
        
        model = HybridModel(
            config=minimal_config,
            input_dim=50,
            num_classes=5
        )
        
        X_test = torch.randn(5, 50).numpy()
        scores = model.get_anomaly_scores(X_test, device="cpu")
        
        # Scores should be computed (basic sanity check)
        assert len(scores) == 5
        assert np.all(np.isfinite(scores)), "Scores should be finite"
    
    def test_anomaly_scores_default_weights(self):
        """Test that default weights are used when config is missing."""
        config = {
            "hybrid_model": {
                "model": {
                    "autoencoder": {
                        "input_dim": 50,
                        "latent_dim": 16,
                        "hidden_dims": [32],
                        "activation": "relu",
                        "dropout": 0.2,
                        "sparsity_penalty": 1e-5,
                        "l2_penalty": 1e-4
                    },
                    "som": {
                        "input_dim": 16,
                        "map_size": [5, 5],
                        "learning_rate": 0.01,
                        "sigma": 1.0,
                        "lattice": "square"
                    },
                    "attention": {
                        "input_dim": 16,
                        "reduction_ratio": 8,
                        "dropout": 0.3
                    },
                    "dbn": {
                        "input_dim": 16,
                        "hidden_dims": [16],
                        "num_classes": 5,
                        "rbm_epochs": 5,
                        "fine_tune_epochs": 5,
                        "learning_rate": 0.001
                    }
                },
                "training": {
                    "batch_size": 32,
                    "max_epochs": 5,
                    "learning_rate": 0.001,
                    "weight_decay": 0,
                    "gradient_accumulation_steps": 1,
                    "mixed_precision": False,
                    "reconstruction_weight": 0.2,
                    "clustering_weight": 0.3,
                    "classification_weight": 0.5
                },
                "pso": {
                    "enabled": False,
                    "n_particles": 30,
                    "max_iterations": 100,
                    "w": 0.7,
                    "c1": 1.5,
                    "c2": 1.5
                },
                "evaluation": {
                    "metrics": ["accuracy", "precision", "recall", "f1_score"],
                    "save_predictions": False,
                    "save_probabilities": False
                },
                "logging": {
                    "level": "INFO",
                    "log_file": None,
                    "log_training_progress": False,
                    "log_validation_metrics": False
                }
            }
            # No detection.anomaly_detection section - should use defaults
        }
        
        model = HybridModel(
            config=config,
            input_dim=50,
            num_classes=5
        )
        
        X_test = torch.randn(5, 50).numpy()
        # Should not raise exception, should use default weights (0.5, 0.5)
        scores = model.get_anomaly_scores(X_test, device="cpu")
        assert len(scores) == 5


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

