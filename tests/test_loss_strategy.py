"""
Unit tests for loss strategy components.

Tests verify that loss weight normalization works correctly and weights
don't decay during training.
"""
import pytest
import torch
import numpy as np
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.models.loss_strategy import (
    CompositeLossStrategy,
    ReconstructionLossStrategy,
    ClusteringLossStrategy,
    ClassificationLossStrategy
)


class TestCompositeLossStrategy:
    """Test composite loss strategy weight normalization."""
    
    def test_weight_normalization_on_add(self):
        """Test that weights are normalized when strategies are added."""
        strategy = CompositeLossStrategy(normalize_weights=True)
        
        strategy.add_strategy("reconstruction", ReconstructionLossStrategy(weight=0.5))
        strategy.add_strategy("clustering", ClusteringLossStrategy(weight=0.5))
        
        weights = strategy.get_weights()
        total = sum(weights.values())
        
        # Weights should sum to 1.0 after normalization
        assert abs(total - 1.0) < 1e-6, f"Weights should sum to 1.0, got {total}"
    
    def test_weights_stable_during_computation(self):
        """Test that weights don't change during loss computation."""
        strategy = CompositeLossStrategy(normalize_weights=True)
        
        strategy.add_strategy("reconstruction", ReconstructionLossStrategy(weight=0.33))
        strategy.add_strategy("clustering", ClusteringLossStrategy(weight=0.33))
        strategy.add_strategy("classification", ClassificationLossStrategy(weight=0.34))
        
        initial_weights = strategy.get_weights().copy()
        
        # Create dummy data
        predictions = torch.randn(32, 10)
        targets = torch.randint(0, 10, (32,))
        original = torch.randn(32, 100)
        reconstructed = torch.randn(32, 100)
        som_features = torch.randn(32, 3)
        
        # Compute loss multiple times
        for _ in range(10):
            strategy.compute_total_loss(
                predictions=predictions,
                targets=targets,
                original_input=original,
                reconstructed_input=reconstructed,
                som_features=som_features
            )
            current_weights = strategy.get_weights()
            
            # Weights should remain constant
            for name in initial_weights:
                assert abs(current_weights[name] - initial_weights[name]) < 1e-6, \
                    f"Weight {name} changed from {initial_weights[name]} to {current_weights[name]}"
    
    def test_no_normalization_option(self):
        """Test that normalization can be disabled."""
        strategy = CompositeLossStrategy(normalize_weights=False)
        
        strategy.add_strategy("reconstruction", ReconstructionLossStrategy(weight=0.5))
        strategy.add_strategy("clustering", ClusteringLossStrategy(weight=0.5))
        
        weights = strategy.get_weights()
        total = sum(weights.values())
        
        # Weights should sum to 1.0 (0.5 + 0.5) without normalization
        assert abs(total - 1.0) < 1e-6, f"Weights should sum to 1.0, got {total}"
    
    def test_loss_computation(self):
        """Test that loss computation works correctly."""
        strategy = CompositeLossStrategy(normalize_weights=True)
        
        strategy.add_strategy("reconstruction", ReconstructionLossStrategy(weight=0.33))
        strategy.add_strategy("classification", ClassificationLossStrategy(weight=0.67))
        
        predictions = torch.randn(32, 10)
        targets = torch.randint(0, 10, (32,))
        original = torch.randn(32, 100)
        reconstructed = original + torch.randn(32, 100) * 0.1  # Small reconstruction error
        
        total_loss, loss_details = strategy.compute_total_loss(
            predictions=predictions,
            targets=targets,
            original_input=original,
            reconstructed_input=reconstructed
        )
        
        assert isinstance(total_loss, torch.Tensor)
        assert total_loss.item() > 0, "Loss should be positive"
        assert "total_loss" in loss_details
        assert "reconstruction_reconstruction_loss" in loss_details
        assert "classification_classification_loss" in loss_details


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

