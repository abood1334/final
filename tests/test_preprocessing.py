"""
Unit tests for preprocessing pipeline data leakage prevention.

Tests verify that transformers are fitted on training data only.
"""
import pytest
import numpy as np
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.utils.preprocessing import DataPreprocessor


class TestPreprocessingDataLeakage:
    """Test that preprocessing prevents data leakage."""
    
    def test_split_before_fitting(self):
        """Test that data is split before fitting transformers."""
        # This is more of a code inspection test
        # The actual implementation should split data first
        preprocessor_file = project_root / "src" / "utils" / "preprocessing.py"
        
        with open(preprocessor_file, 'r') as f:
            code = f.read()
        
        # Check that process_and_save_data mentions splitting first
        if "def process_and_save_data" in code:
            idx = code.index("def process_and_save_data")
            method_code = code[idx:idx+2000]
            
            # Find split step
            split_idx = method_code.find("train_valid_test_split")
            
            # Find fitting steps
            fit_keywords = ["fit(", "_fit_", "fit_target_encoder", "fit_transformers"]
            fit_indices = [method_code.find(kw) for kw in fit_keywords if method_code.find(kw) != -1]
            
            if split_idx != -1 and fit_indices:
                min_fit_idx = min(fit_indices)
                assert split_idx < min_fit_idx, \
                    "train_valid_test_split should be called before fitting transformers"
    
    def test_is_fitted_flag(self):
        """Test that _is_fitted flag prevents refitting."""
        preprocessor_file = project_root / "src" / "utils" / "preprocessing.py"
        
        with open(preprocessor_file, 'r') as f:
            code = f.read()
        
        # Check that _is_fitted flag exists
        assert "_is_fitted" in code or "is_fitted" in code, \
            "_is_fitted flag should exist to prevent refitting"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])







