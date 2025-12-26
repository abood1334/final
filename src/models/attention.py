"""
Attention Mechanisms Implementation
Based on the paper: Optimized Detection of Cyber-Attacks on IoT Networks via Hybrid Deep Learning Models
"""

import torch
import torch.nn as nn
import torch.nn.functional as F
import numpy as np
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

# =====================================================================
# Minimal Attention implementation as described in the reference paper
# Only a single-head feature-wise gate is provided. All previous complex
# attention variants (SE, CBAM, SelfAttention) are removed for clarity.
# =====================================================================


class PaperAttention(nn.Module):
    """
    Single-head feature-wise attention gate (exact paper implementation).
    
    This is a feature-wise (channel-wise) attention mechanism similar to Squeeze-and-Excitation,
    NOT a sequence attention mechanism. It applies attention weights to feature dimensions,
    not to temporal/sequence positions.
    
    IMPORTANT: This does NOT support multi-head attention or sequence data processing.
    If you need sequence attention or multi-head attention, consider implementing
    a Transformer-based attention mechanism instead.
    
    Args:
        input_dim: Input feature dimension
        reduction_ratio: Reduction ratio for the squeeze operation
        dropout: Dropout probability
    """

    def __init__(self, input_dim: int, reduction_ratio: int = 8, dropout: float = 0.1):
        super().__init__()

        squeeze_dim = max(1, input_dim // reduction_ratio)

        self.global_pool = nn.AdaptiveAvgPool1d(1)
        self.fc1 = nn.Linear(input_dim, squeeze_dim)
        self.fc2 = nn.Linear(squeeze_dim, input_dim)
        self.dropout = nn.Dropout(dropout)

        nn.init.xavier_uniform_(self.fc1.weight)
        nn.init.xavier_uniform_(self.fc2.weight)
        nn.init.zeros_(self.fc1.bias)
        nn.init.zeros_(self.fc2.bias)

    def forward(self, x):
        # x: (B, D) or (B, L, D)
        if x.ndim == 2:
            x_pool = x.unsqueeze(-1)  # (B, D, 1)
        else:
            x_pool = x.transpose(1, 2)  # (B, D, L)

        z = self.global_pool(x_pool).squeeze(-1)  # (B, D)

        s = torch.relu(self.fc1(z))
        s = self.dropout(s)
        s = torch.sigmoid(self.fc2(s))

        if x.ndim == 2:
            out = x * s
        else:
            out = x * s.unsqueeze(1)

        return out, s


# Simple helper to obtain the attention layer (kept for API compatibility)


class AttentionFactory:
    """
    Factory for creating attention mechanisms.
    
    Currently only supports PaperAttention (feature-wise single-head attention).
    Multi-head attention and sequence attention are not implemented.
    
    Note: The config parameter 'num_heads' is ignored as the current implementation
    only supports single-head feature-wise attention.
    """
    @staticmethod
    def create_attention(*, input_dim: int, **kwargs):
        """
        Create attention mechanism.
        
        Args:
            input_dim: Input feature dimension
            **kwargs: Additional arguments (only 'reduction_ratio' and 'dropout' are used)
                     Note: 'num_heads' is ignored - single-head only
        
        Returns:
            PaperAttention instance
        """
        allowed = {"reduction_ratio", "dropout"}
        filt_kwargs = {k: v for k, v in kwargs.items() if k in allowed}
        # Explicitly ignore num_heads if provided (not supported)
        if "num_heads" in kwargs:
            import warnings
            warnings.warn(
                "num_heads parameter is ignored. PaperAttention only supports single-head attention. "
                "For multi-head attention, implement a Transformer-based attention mechanism.",
                UserWarning
            )
        return PaperAttention(input_dim=input_dim, **filt_kwargs)


# Alias for backward compatibility
Attention = PaperAttention

def visualize_attention_weights(attention_weights, feature_names=None, save_path=None):
    """
    Visualize attention weights
    
    Args:
        attention_weights: attention weights tensor
        feature_names: names of features
        save_path: path to save plot
    """
    if isinstance(attention_weights, tuple):
        # Handle CBAM (channel, spatial)
        channel_weights, spatial_weights = attention_weights
        
        fig, axes = plt.subplots(1, 2, figsize=(15, 6))
        
        # Channel attention
        if len(channel_weights.shape) == 2:
            channel_weights = channel_weights.mean(dim=0)
        
        axes[0].bar(range(len(channel_weights)), channel_weights.numpy())
        axes[0].set_title('Channel Attention Weights')
        axes[0].set_xlabel('Feature Index')
        axes[0].set_ylabel('Attention Weight')
        
        if feature_names:
            axes[0].set_xticks(range(len(feature_names)))
            axes[0].set_xticklabels(feature_names, rotation=45, ha='right')
        
        # Spatial attention
        if len(spatial_weights.shape) == 3:
            spatial_weights = spatial_weights.mean(dim=0)
        
        axes[1].bar(range(len(spatial_weights)), spatial_weights.numpy())
        axes[1].set_title('Spatial Attention Weights')
        axes[1].set_xlabel('Position Index')
        axes[1].set_ylabel('Attention Weight')
        
    else:
        # Single attention weights
        plt.figure(figsize=(12, 6))
        
        if len(attention_weights.shape) == 3:
            attention_weights = attention_weights.mean(dim=0)
        
        plt.bar(range(len(attention_weights)), attention_weights.numpy())
        plt.title('Attention Weights')
        plt.xlabel('Feature Index')
        plt.ylabel('Attention Weight')
        
        if feature_names:
            plt.xticks(range(len(feature_names)), feature_names, rotation=45, ha='right')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
    
    plt.show()

def get_attention_importance(attention_weights, feature_names=None):
    """
    Get feature importance from attention weights
    
    Args:
        attention_weights: attention weights tensor
        feature_names: names of features
        
    Returns:
        importance: feature importance scores
    """
    if isinstance(attention_weights, tuple):
        # Use channel attention for importance
        channel_weights, _ = attention_weights
        if len(channel_weights.shape) == 2:
            importance = channel_weights.mean(dim=0)
        else:
            importance = channel_weights
    else:
        if len(attention_weights.shape) == 3:
            importance = attention_weights.mean(dim=0)
        else:
            importance = attention_weights
    
    importance = importance.numpy()
    
    if feature_names is not None:
        importance_dict = dict(zip(feature_names, importance))
        return importance_dict
    else:
        return importance
