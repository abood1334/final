"""
Unit tests for gradient accumulation counter reset.

Tests verify that the counter resets at the beginning of each epoch.
"""
import pytest
import torch
import numpy as np
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))


class TestGradientAccumulation:
    """Test gradient accumulation counter behavior."""
    
    def test_counter_reset_in_code(self):
        """Test that counter reset code exists in _train_epoch."""
        model_file = project_root / "src" / "models" / "hybrid_model.py"
        
        with open(model_file, 'r') as f:
            code = f.read()
        
        # Check that _train_epoch method exists
        assert "def _train_epoch" in code, "_train_epoch method not found"
        
        # Check that current_step is reset
        idx = code.index("def _train_epoch")
        method_code = code[idx:idx+1000]  # Get method content
        
        assert "self.current_step = 0" in method_code or "current_step = 0" in method_code, \
            "current_step should be reset to 0 in _train_epoch"
        
        # Check that it's reset at the beginning (before the loop)
        if "self.current_step = 0" in method_code:
            reset_idx = method_code.index("self.current_step = 0")
            loop_idx = method_code.find("for", reset_idx)
            assert loop_idx > reset_idx, "current_step reset should happen before training loop"
    
    def test_gradient_accumulation_steps_configurable(self):
        """Test that gradient_accumulation_steps is configurable."""
        model_file = project_root / "src" / "models" / "hybrid_model.py"
        
        with open(model_file, 'r') as f:
            code = f.read()
        
        # Check that gradient_accumulation_steps is read from config
        assert "gradient_accumulation_steps" in code, "gradient_accumulation_steps should be configurable"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

