"""
استراتيجيات حساب الخسارة باستخدام Strategy Pattern.
"""

import torch
import torch.nn as nn
import logging
from abc import ABC, abstractmethod
from typing import Dict, Tuple, Optional
import numpy as np

logger = logging.getLogger(__name__)


class ILossStrategy(ABC):
    """واجهة استراتيجية الخسارة"""
    
    @abstractmethod
    def compute_loss(self, 
                    predictions: torch.Tensor,
                    targets: torch.Tensor,
                    **kwargs) -> Tuple[torch.Tensor, Dict[str, float]]:
        """حساب الخسارة"""
        pass
    
    @abstractmethod
    def get_weight(self) -> float:
        """الحصول على وزن الاستراتيجية"""
        pass
    
    @abstractmethod
    def update_weight(self, epoch: int, max_epochs: int):
        """تحديث الوزن ديناميكياً"""
        pass


class ReconstructionLossStrategy(ILossStrategy):
    """استراتيجية خسارة إعادة البناء"""
    
    def __init__(self, weight: float = 0.33, decay_rate: float = 0.01):
        self.weight = weight
        self.initial_weight = weight
        self.decay_rate = decay_rate
        self.loss_fn = nn.MSELoss()
    
    def compute_loss(self, 
                    predictions: torch.Tensor,
                    targets: torch.Tensor,
                    **kwargs) -> Tuple[torch.Tensor, Dict[str, float]]:
        
        original_input = kwargs.get("original_input")
        reconstructed_input = kwargs.get("reconstructed_input")
        
        if original_input is None or reconstructed_input is None:
            return torch.tensor(0.0, device=predictions.device), {"reconstruction_loss": 0.0}
        
        loss = self.loss_fn(reconstructed_input, original_input)
        return loss, {"reconstruction_loss": loss.item()}
    
    def get_weight(self) -> float:
        return self.weight
    
    def update_weight(self, epoch: int, max_epochs: int):
        """تخفيض الوزن تدريجياً خلال التدريب"""
        decay_factor = np.exp(-self.decay_rate * epoch)
        self.weight = self.initial_weight * decay_factor


class ClusteringLossStrategy(ILossStrategy):
    """استراتيجية خسارة التجميع"""
    
    def __init__(self, weight: float = 0.33, alpha: float = 0.7, beta: float = 0.3):
        self.weight = weight
        self.alpha = alpha
        self.beta = beta
    
    def compute_loss(self, 
                    predictions: torch.Tensor,
                    targets: torch.Tensor,
                    **kwargs) -> Tuple[torch.Tensor, Dict[str, float]]:
        
        som_features = kwargs.get("som_features")
        
        if som_features is None or som_features.size(1) < 2:
            return torch.tensor(0.0, device=predictions.device), {"clustering_loss": 0.0}
        
        # حساب خسارة التجميع من SOM
        if som_features.size(1) >= 3:
            bmu_term = torch.mean(som_features[:, 1])
            u_term = torch.mean(som_features[:, 2])
            loss = self.alpha * bmu_term + self.beta * u_term
        else:
            loss = torch.mean(som_features[:, 1])
        
        return loss, {"clustering_loss": loss.item()}
    
    def get_weight(self) -> float:
        return self.weight
    
    def update_weight(self, epoch: int, max_epochs: int):
        """زيادة الوزن تدريجياً خلال التدريب"""
        # خسارة التجميع تزداد أهمية مع مرور الوقت
        progress = epoch / max_epochs
        self.weight = min(0.5, 0.33 + 0.2 * progress)


class ClassificationLossStrategy(ILossStrategy):
    """استراتيجية خسارة التصنيف"""
    
    def __init__(self, weight: float = 0.34, class_weights: Optional[torch.Tensor] = None):
        self.weight = weight
        self.class_weights = class_weights
    
    def compute_loss(self, 
                    predictions: torch.Tensor,
                    targets: torch.Tensor,
                    **kwargs) -> Tuple[torch.Tensor, Dict[str, float]]:
        
        if self.class_weights is not None:
            loss_fn = nn.CrossEntropyLoss(weight=self.class_weights.to(predictions.device))
        else:
            loss_fn = nn.CrossEntropyLoss()
        
        loss = loss_fn(predictions, targets)
        return loss, {"classification_loss": loss.item()}
    
    def get_weight(self) -> float:
        return self.weight
    
    def update_weight(self, epoch: int, max_epochs: int):
        """الحفاظ على الوزن ثابتاً أو تعديله حسب الحاجة"""
        # يمكن تعديل هذا حسب استراتيجية التدريب
        pass


class CompositeLossStrategy:
    """
    Composite loss strategy that combines multiple loss strategies.
    
    Weights are normalized once when strategies are added, not during loss computation.
    This prevents weights from decaying exponentially during training.
    """
    
    def __init__(self, normalize_weights: bool = True):
        """
        Initialize composite loss strategy.
        
        Args:
            normalize_weights: If True, normalize weights to sum to 1.0 when adding strategies.
                              If False, use raw weights as provided.
        """
        self.strategies = []
        self.strategy_weights = {}  # Normalized weights (if normalization enabled)
        self.raw_weights = {}  # Store raw weights for reference
        self.normalize_weights = normalize_weights
    
    def add_strategy(self, name: str, strategy: ILossStrategy, weight: Optional[float] = None):
        """
        Add a loss strategy.
        
        Args:
            name: Strategy name
            strategy: Loss strategy instance
            weight: Optional weight override. If None, uses strategy's get_weight()
        """
        self.strategies.append((name, strategy))
        raw_weight = weight if weight is not None else strategy.get_weight()
        self.raw_weights[name] = raw_weight
        self.strategy_weights[name] = raw_weight
        
        # Normalize weights after adding new strategy (if enabled)
        if self.normalize_weights:
            self._normalize_weights()
    
    def _normalize_weights(self):
        """
        Normalize weights so they sum to 1.0.
        This is called once after adding strategies, not during loss computation.
        """
        total_weight = sum(self.strategy_weights.values())
        if total_weight > 0 and abs(total_weight - 1.0) > 1e-6:
            factor = 1.0 / total_weight
            for name in self.strategy_weights:
                self.strategy_weights[name] *= factor
    
    def compute_total_loss(self,
                          predictions: torch.Tensor,
                          targets: torch.Tensor,
                          **kwargs) -> Tuple[torch.Tensor, Dict[str, float]]:
        """
        Compute total loss from all strategies.
        
        IMPORTANT: This method does NOT modify weights. Weights are normalized
        only when strategies are added, preventing exponential decay.
        
        Args:
            predictions: Model predictions
            targets: Target labels
            **kwargs: Additional arguments for loss computation
            
        Returns:
            Tuple of (total_loss, loss_details_dict)
        """
        total_loss = 0.0
        loss_details = {}
        
        for name, strategy in self.strategies:
            strategy_loss, details = strategy.compute_loss(predictions, targets, **kwargs)
            
            # Apply weight (weights are already normalized if normalize_weights=True)
            weight = self.strategy_weights[name]
            weighted_loss = weight * strategy_loss
            
            total_loss += weighted_loss
            loss_details.update({f"{name}_{k}": v for k, v in details.items()})
            loss_details[f"{name}_weighted"] = weighted_loss.item()
        
        loss_details["total_loss"] = total_loss.item()
        
        # DO NOT normalize weights here - this was the bug!
        # Weights should remain constant during loss computation
        
        return total_loss, loss_details
    
    def update_strategy_weights(self, epoch: int, max_epochs: int):
        """
        Update strategy weights dynamically based on epoch.
        
        This updates the underlying strategy weights, then re-normalizes
        the composite weights if normalization is enabled.
        
        Args:
            epoch: Current epoch
            max_epochs: Maximum number of epochs
        """
        # Update individual strategy weights
        for _, strategy in self.strategies:
            strategy.update_weight(epoch, max_epochs)
        
        # Update composite weights from strategy weights
        for name, strategy in self.strategies:
            # Use raw weight from strategy, but respect normalization setting
            raw_weight = strategy.get_weight()
            self.raw_weights[name] = raw_weight
            self.strategy_weights[name] = raw_weight
        
        # Re-normalize if enabled
        if self.normalize_weights:
            self._normalize_weights()
    
    def get_strategy_names(self) -> list:
        """Get list of strategy names"""
        return [name for name, _ in self.strategies]
    
    def get_weights(self) -> Dict[str, float]:
        """Get current strategy weights"""
        return self.strategy_weights.copy()