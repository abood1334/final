"""
Comprehensive Visualization Module for Hybrid Deep Learning Model

This module provides all visualization functions for:
- Model components (SOM, AutoEncoder, DBN, Attention)
- Training metrics and history
- Evaluation metrics (Confusion Matrix, ROC, etc.)
- Anomaly detection analysis
- Model interpretability
"""

import numpy as np
import torch
import matplotlib.pyplot as plt
import seaborn as sns
import logging
from sklearn.metrics import roc_curve, auc, precision_recall_curve
from sklearn.manifold import TSNE
from sklearn.decomposition import PCA
from typing import Dict, List, Optional, Tuple
import warnings
warnings.filterwarnings("ignore")

logger = logging.getLogger(__name__)


def _save_figure_helper(save_path: Optional[str], log_message: Optional[str], show: bool = False):
    """
    Helper function to save and optionally display matplotlib figures.
    
    This eliminates duplication of the figure saving pattern across visualization methods.
    
    Args:
        save_path: Path to save the figure (optional)
        log_message: Message to log when saving (optional)
        show: Whether to display the plot (default: False)
    """
    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        if log_message:
            logger.info(log_message)
    
    if show:
        plt.show()
    else:
        plt.close()


class ModelVisualizer:
    """
    Comprehensive visualizer for Hybrid Deep Learning Model
    """
    
    def __init__(self, class_names: Optional[List[str]] = None):
        """
        Initialize visualizer
        
        Args:
            class_names: List of class names for labeling
        """
        self.class_names = class_names if class_names else None
        self.colors = plt.cm.tab10(np.linspace(0, 1, 10))
        sns.set_style("whitegrid")
        plt.rcParams['figure.dpi'] = 100
        plt.rcParams['savefig.dpi'] = 300
        
    # ========================================================================
    # MODEL COMPONENT VISUALIZATIONS
    # ========================================================================
    
    def plot_som_distance_map(self, model, save_path=None, device="cpu", show=False):
        """
        Plot SOM distance map (U-Matrix) using SOM's plot_distance_map method
        
        Args:
            model: HybridModel instance
            save_path: Path to save the plot (optional)
            device: Device to use
            show: Whether to display the plot (default: False)
        """
        if hasattr(model, 'som') and model.som is not None:
            try:
                model.som.plot_distance_map(save_path=save_path, show=show)
            except Exception as e:
                logger.warning(f"SOM distance map plotting failed: {e}")
        else:
            logger.warning("SOM component not found in model")
    
    def visualize_som(self, model, X, y=None, save_path=None, device="cpu", show=False):
        """
        Visualize SOM with U-Matrix and data points using SOM's visualize method
        
        Args:
            model: HybridModel instance
            X: Input data (raw input, will be processed through model)
            y: Labels (optional)
            save_path: Path to save the plot (optional)
            device: Device to use
            show: Whether to display the plot (default: False)
        """
        if hasattr(model, 'som') and model.som is not None:
            try:
                model.eval()
                with torch.no_grad():
                    # Get SOM input (AE latent features in ae_first mode)
                    X_tensor = torch.tensor(X, dtype=torch.float32).to(device)
                    _, _, _, _, ae_features, _, _ = model.forward(X_tensor)
                    som_input = ae_features.cpu().numpy()
                
                # Use SOM's visualize method
                model.som.visualize(X=som_input, y=y, save_path=save_path, show=show)
            except Exception as e:
                logger.warning(f"SOM visualization failed: {e}")
        else:
            logger.warning("SOM component not found in model")
    
    def plot_som_winner_markers(self, model, X, y, markers=None, colors=None, 
                                save_path=None, device="cpu", show=False):
        """
        Plot SOM distance map with markers for each class on winner positions
        
        Args:
            model: HybridModel instance
            X: Input data (raw input, will be processed through model)
            y: Labels for each data point
            markers: List of marker styles for each class (optional)
            colors: List of colors for each class (optional)
            save_path: Path to save the plot (optional)
            device: Device to use
            show: Whether to display the plot (default: False)
        """
        if hasattr(model, 'som') and model.som is not None:
            try:
                model.eval()
                with torch.no_grad():
                    # Get SOM input (AE latent features in ae_first mode)
                    X_tensor = torch.tensor(X, dtype=torch.float32).to(device)
                    _, _, _, _, ae_features, _, _ = model.forward(X_tensor)
                    som_input = ae_features.cpu().numpy()
                
                # Use SOM's plot_winner_markers method
                model.som.plot_winner_markers(som_input, y, markers=markers, 
                                            colors=colors, save_path=save_path, show=show)
            except Exception as e:
                logger.warning(f"SOM winner markers plotting failed: {e}")
        else:
            logger.warning("SOM component not found in model")
    
    def plot_som_winner_scatter(self, model, X, y, colors=None, labels=None,
                               save_path=None, device="cpu", show=False):
        """
        Plot SOM distance map with scatter plot of winners with random offset to avoid overlaps
        
        Args:
            model: HybridModel instance
            X: Input data (raw input, will be processed through model)
            y: Labels for each data point
            colors: List of colors for each class (optional)
            labels: List of labels for legend (optional)
            save_path: Path to save the plot (optional)
            device: Device to use
            show: Whether to display the plot (default: False)
        """
        if hasattr(model, 'som') and model.som is not None:
            try:
                model.eval()
                with torch.no_grad():
                    # Get SOM input (AE latent features in ae_first mode)
                    X_tensor = torch.tensor(X, dtype=torch.float32).to(device)
                    _, _, _, _, ae_features, _, _ = model.forward(X_tensor)
                    som_input = ae_features.cpu().numpy()
                
                # Use SOM's plot_winner_scatter method
                model.som.plot_winner_scatter(som_input, y, colors=colors, 
                                             labels=labels, save_path=save_path, show=show)
            except Exception as e:
                logger.warning(f"SOM winner scatter plotting failed: {e}")
        else:
            logger.warning("SOM component not found in model")
    
    def visualize_autoencoder_reconstruction(self, model, X, n_samples=5, save_path=None, device="cpu", show=False):
        """
        Visualize AutoEncoder reconstruction quality
        
        Args:
            model: HybridModel instance
            X: Input data
            n_samples: Number of samples to visualize
            save_path: Path to save plot
            device: Device to use
            show: Whether to display the plot (default: False)
        """
        model.eval()
        
        with torch.no_grad():
            X_tensor = torch.tensor(X[:n_samples], dtype=torch.float32).to(device)
            _, _, _, reconstructed_x, _, _, _ = model.forward(X_tensor)
            
            X_np = X_tensor.cpu().numpy()
            recon_np = reconstructed_x.cpu().numpy()
            
            fig, axes = plt.subplots(2, n_samples, figsize=(n_samples * 3, 6))
            
            for i in range(n_samples):
                # Original samples
                axes[0, i].plot(X_np[i])
                axes[0, i].set_title(f'Original Sample {i+1}')
                axes[0, i].set_ylim([X_np.min(), X_np.max()])
                axes[0, i].grid(True, alpha=0.3)
                
                # Reconstructed samples
                axes[1, i].plot(recon_np[i])
                axes[1, i].set_title(f'Reconstructed Sample {i+1}')
                axes[1, i].set_ylim([X_np.min(), X_np.max()])
                axes[1, i].grid(True, alpha=0.3)
            
            plt.suptitle('AutoEncoder Reconstruction Comparison', fontsize=14, y=1.02)
            plt.tight_layout()
            
            _save_figure_helper(save_path, f"AutoEncoder reconstruction saved to: {save_path}", show)
    
    def visualize_attention_weights(self, model, X, n_samples=10, save_path=None, device="cpu", show=False):
        """
        Visualize attention weights heatmap
        
        Args:
            model: HybridModel instance
            X: Input data
            n_samples: Number of samples to visualize
            save_path: Path to save plot
            device: Device to use
            show: Whether to display the plot (default: False)
        """
        model.eval()
        
        with torch.no_grad():
            X_tensor = torch.tensor(X[:n_samples], dtype=torch.float32).to(device)
            _, _, attention_weights, _, _, _, _ = model.forward(X_tensor)
            
            if attention_weights is not None:
                # Handle multi-head attention
                if len(attention_weights.shape) == 3:
                    attention_weights = attention_weights.mean(dim=1)
                
                att_weights_np = attention_weights.cpu().numpy()
                
                plt.figure(figsize=(12, 8))
                sns.heatmap(att_weights_np, cmap="viridis", cbar=True, 
                           xticklabels=False, yticklabels=False)
                plt.title(f'Attention Weights Heatmap (First {n_samples} Samples)')
                plt.xlabel('Feature Index')
                plt.ylabel('Sample Index')
                
                _save_figure_helper(save_path, f"Attention weights saved to: {save_path}", show)
    
    # ========================================================================
    # TRAINING HISTORY VISUALIZATIONS
    # ========================================================================
    
    def visualize_training_history(self, history: Dict, save_path=None, show=False):
        """
        Visualize complete training history
        
        Args:
            history: Training history dictionary containing losses and accuracies
            save_path: Path to save plot
            show: Whether to display the plot (default: False)
        """
        fig, axes = plt.subplots(2, 3, figsize=(18, 10))
        
        # Determine number of epochs from available data
        if 'train_loss' in history and len(history['train_loss']) > 0:
            epochs = range(1, len(history['train_loss']) + 1)
        elif 'val_loss' in history and len(history['val_loss']) > 0:
            epochs = range(1, len(history['val_loss']) + 1)
        else:
            # Fallback: try to get from component_losses
            component_losses = history.get('component_losses', {})
            if component_losses:
                first_key = list(component_losses.keys())[0]
                epochs = range(1, len(component_losses[first_key]) + 1)
            else:
                logger.warning("No training history data found")
                return
        
        # Total Loss (train_loss)
        if 'train_loss' in history and len(history['train_loss']) > 0:
            axes[0, 0].plot(epochs, history['train_loss'], 'b-', linewidth=2, label='Train Loss')
            if 'val_loss' in history and len(history['val_loss']) > 0:
                axes[0, 0].plot(epochs, history['val_loss'], 'r--', linewidth=2, label='Val Loss')
            axes[0, 0].set_title('Total Loss', fontsize=12, fontweight='bold')
            axes[0, 0].set_xlabel('Epoch')
            axes[0, 0].set_ylabel('Loss')
            axes[0, 0].grid(True, alpha=0.3)
            axes[0, 0].legend()
        
        # Reconstruction Loss (from component_losses)
        component_losses = history.get('component_losses', {})
        if 'reconstruction' in component_losses and len(component_losses['reconstruction']) > 0:
            axes[0, 1].plot(epochs, component_losses['reconstruction'], 'g-', linewidth=2, label='Reconstruction Loss')
            axes[0, 1].set_title('Reconstruction Loss', fontsize=12, fontweight='bold')
            axes[0, 1].set_xlabel('Epoch')
            axes[0, 1].set_ylabel('Loss')
            axes[0, 1].grid(True, alpha=0.3)
            axes[0, 1].legend()
        else:
            axes[0, 1].text(0.5, 0.5, 'No Reconstruction Loss Data', 
                           ha='center', va='center', transform=axes[0, 1].transAxes)
            axes[0, 1].set_title('Reconstruction Loss', fontsize=12, fontweight='bold')
        
        # Clustering Loss (from component_losses)
        if 'clustering' in component_losses and len(component_losses['clustering']) > 0:
            axes[0, 2].plot(epochs, component_losses['clustering'], 'r-', linewidth=2, label='Clustering Loss')
            axes[0, 2].set_title('Clustering Loss', fontsize=12, fontweight='bold')
            axes[0, 2].set_xlabel('Epoch')
            axes[0, 2].set_ylabel('Loss')
            axes[0, 2].grid(True, alpha=0.3)
            axes[0, 2].legend()
        else:
            axes[0, 2].text(0.5, 0.5, 'No Clustering Loss Data', 
                           ha='center', va='center', transform=axes[0, 2].transAxes)
            axes[0, 2].set_title('Clustering Loss', fontsize=12, fontweight='bold')
        
        # Classification Loss (from component_losses)
        if 'classification' in component_losses and len(component_losses['classification']) > 0:
            axes[1, 0].plot(epochs, component_losses['classification'], 'm-', linewidth=2, label='Classification Loss')
            axes[1, 0].set_title('Classification Loss', fontsize=12, fontweight='bold')
            axes[1, 0].set_xlabel('Epoch')
            axes[1, 0].set_ylabel('Loss')
            axes[1, 0].grid(True, alpha=0.3)
            axes[1, 0].legend()
        else:
            axes[1, 0].text(0.5, 0.5, 'No Classification Loss Data', 
                           ha='center', va='center', transform=axes[1, 0].transAxes)
            axes[1, 0].set_title('Classification Loss', fontsize=12, fontweight='bold')
        
        # Training Accuracy
        if 'train_accuracy' in history and len(history['train_accuracy']) > 0:
            axes[1, 1].plot(epochs, history['train_accuracy'], 'c-', linewidth=2, label='Train Acc')
            axes[1, 1].set_title('Training Accuracy', fontsize=12, fontweight='bold')
            axes[1, 1].set_xlabel('Epoch')
            axes[1, 1].set_ylabel('Accuracy')
            axes[1, 1].grid(True, alpha=0.3)
            axes[1, 1].legend()
        else:
            axes[1, 1].text(0.5, 0.5, 'No Training Accuracy Data', 
                           ha='center', va='center', transform=axes[1, 1].transAxes)
            axes[1, 1].set_title('Training Accuracy', fontsize=12, fontweight='bold')
        
        # Validation Accuracy and Loss (combined or separate)
        if history.get('val_accuracy') and len(history['val_accuracy']) > 0 and history.get('val_loss') and len(history['val_loss']) > 0:
            # Plot both validation metrics on the same subplot
            ax1 = axes[1, 2]
            ax2 = ax1.twinx()  # Create a second y-axis
            
            # Plot validation accuracy on left y-axis
            line1 = ax1.plot(epochs, history['val_accuracy'], 'orange', linewidth=2, label='Val Acc')
            ax1.set_xlabel('Epoch')
            ax1.set_ylabel('Validation Accuracy', color='orange')
            ax1.tick_params(axis='y', labelcolor='orange')
            ax1.grid(True, alpha=0.3)
            
            # Plot validation loss on right y-axis
            line2 = ax2.plot(epochs, history['val_loss'], 'r--', linewidth=2, label='Val Loss')
            ax2.set_ylabel('Validation Loss', color='r')
            ax2.tick_params(axis='y', labelcolor='r')
            
            # Combine legends
            lines = line1 + line2
            labels = [l.get_label() for l in lines]
            ax1.legend(lines, labels, loc='best')
            axes[1, 2].set_title('Validation Metrics', fontsize=12, fontweight='bold')
        elif history.get('val_accuracy') and len(history['val_accuracy']) > 0:
            # Only validation accuracy available
            axes[1, 2].plot(epochs, history['val_accuracy'], 'orange', linewidth=2, label='Val Acc')
            axes[1, 2].set_title('Validation Accuracy', fontsize=12, fontweight='bold')
            axes[1, 2].set_xlabel('Epoch')
            axes[1, 2].set_ylabel('Accuracy')
            axes[1, 2].grid(True, alpha=0.3)
            axes[1, 2].legend()
        elif history.get('val_loss'):
            # Only validation loss available
            axes[1, 2].plot(epochs, history['val_loss'], 'r--', linewidth=2, label='Val Loss')
            axes[1, 2].set_title('Validation Loss', fontsize=12, fontweight='bold')
            axes[1, 2].set_xlabel('Epoch')
            axes[1, 2].set_ylabel('Loss')
            axes[1, 2].grid(True, alpha=0.3)
            axes[1, 2].legend()
        else:
            # No validation data - hide the subplot
            axes[1, 2].axis('off')
            axes[1, 2].text(0.5, 0.5, 'No Validation Data', 
                           ha='center', va='center', fontsize=12, 
                           transform=axes[1, 2].transAxes)
        
        plt.suptitle('Training History', fontsize=16, fontweight='bold', y=0.995)
        plt.tight_layout(rect=[0, 0, 1, 0.99])  # Leave space for suptitle
        
        _save_figure_helper(save_path, f"Training history saved to: {save_path}", show)
    
    def visualize_loss_components(self, history: Dict, save_path=None, show=False):
        """
        Visualize loss components comparison
        
        Args:
            history: Training history dictionary
            save_path: Path to save plot
            show: Whether to display the plot (default: False)
        """
        # Determine number of epochs from available data
        if 'train_loss' in history and len(history['train_loss']) > 0:
            epochs = range(1, len(history['train_loss']) + 1)
        elif 'val_loss' in history and len(history['val_loss']) > 0:
            epochs = range(1, len(history['val_loss']) + 1)
        else:
            # Fallback: try to get from component_losses
            component_losses = history.get('component_losses', {})
            if component_losses:
                first_key = list(component_losses.keys())[0]
                epochs = range(1, len(component_losses[first_key]) + 1)
            else:
                logger.warning("No training history data found")
                return
        
        # Create subplots: one for training losses, one for validation if available
        if history.get('val_loss') and len(history['val_loss']) > 0:
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
        else:
            fig, ax1 = plt.subplots(1, 1, figsize=(12, 6))
            ax2 = None
        
        # Training losses from component_losses
        component_losses = history.get('component_losses', {})
        
        if 'reconstruction' in component_losses and len(component_losses['reconstruction']) > 0:
            ax1.plot(epochs, component_losses['reconstruction'], label='Reconstruction Loss', linewidth=2, color='green')
        if 'clustering' in component_losses and len(component_losses['clustering']) > 0:
            ax1.plot(epochs, component_losses['clustering'], label='Clustering Loss', linewidth=2, color='red')
        if 'classification' in component_losses and len(component_losses['classification']) > 0:
            ax1.plot(epochs, component_losses['classification'], label='Classification Loss', linewidth=2, color='magenta')
        
        # Total loss (train_loss)
        if 'train_loss' in history and len(history['train_loss']) > 0:
            ax1.plot(epochs, history['train_loss'], label='Total Loss', linewidth=2, linestyle='--', color='blue')
        
        ax1.set_title('Training Loss Components', fontsize=14, fontweight='bold')
        ax1.set_xlabel('Epoch')
        ax1.set_ylabel('Loss')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Validation loss if available
        if ax2 is not None and history.get('val_loss') and len(history['val_loss']) > 0:
            ax2.plot(epochs, history['val_loss'], label='Validation Loss', linewidth=2, color='orange')
            ax2.set_title('Validation Loss', fontsize=14, fontweight='bold')
            ax2.set_xlabel('Epoch')
            ax2.set_ylabel('Loss')
            ax2.legend()
            ax2.grid(True, alpha=0.3)
        
        plt.suptitle('Loss Components Comparison', fontsize=16, fontweight='bold', y=1.02)
        plt.tight_layout(rect=[0, 0, 1, 0.98])
        
        _save_figure_helper(save_path, f"Loss components saved to: {save_path}", show)
    
    # ========================================================================
    # EVALUATION METRICS VISUALIZATIONS
    # ========================================================================
    
    # Note: plot_confusion_matrix, plot_roc_curves, plot_precision_recall_curves, 
    # and plot_class_distribution have been removed to avoid duplication.
    # Use MetricsCalculator methods instead (they have show parameter support).
    
    # ========================================================================
    # ANOMALY DETECTION VISUALIZATIONS
    # ========================================================================
    
    def plot_anomaly_scores(self, anomaly_scores: np.ndarray, y_true: np.ndarray, save_path=None, show=False):
        """
        Plot anomaly scores distribution and by class
        
        Args:
            anomaly_scores: Anomaly scores array
            y_true: True labels
            save_path: Path to save plot
            show: Whether to display the plot (default: False)
        """
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        
        # Overall distribution
        axes[0].hist(anomaly_scores, bins=50, alpha=0.7, color='steelblue', edgecolor='black')
        axes[0].set_title('Anomaly Scores Distribution', fontsize=12, fontweight='bold')
        axes[0].set_xlabel('Anomaly Score')
        axes[0].set_ylabel('Frequency')
        axes[0].grid(True, alpha=0.3, axis='y')
        
        # Distribution by class
        unique_classes = np.unique(y_true)
        for i, class_label in enumerate(unique_classes):
            class_mask = y_true == class_label
            class_name = self.class_names[class_label] if self.class_names else f'Class {class_label}'
            axes[1].hist(anomaly_scores[class_mask], bins=20, alpha=0.6, 
                        label=class_name, color=self.colors[i % len(self.colors)])
        
        axes[1].set_title('Anomaly Scores by Class', fontsize=12, fontweight='bold')
        axes[1].set_xlabel('Anomaly Score')
        axes[1].set_ylabel('Frequency')
        axes[1].legend()
        axes[1].grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        
        _save_figure_helper(save_path, f"Anomaly scores saved to: {save_path}", show)

    # ========================================================================
    # ENHANCED SOM VISUALIZATIONS
    # ========================================================================
    
    # ========================================================================
    # ENHANCED AUTOENCODER VISUALIZATIONS
    # ========================================================================
    
    def visualize_ae_reconstruction_error(self, model, X, y=None, save_path=None, device="cpu", show=False):
        """
        Visualize AutoEncoder reconstruction error distribution
        
        Args:
            model: HybridModel instance
            X: Input data
            y: Labels (optional)
            save_path: Path to save plot
            device: Device to use
            show: Whether to display the plot (default: False)
        """
        model.eval()
        
        with torch.no_grad():
            X_tensor = torch.tensor(X, dtype=torch.float32).to(device)
            _, _, _, reconstructed_x, _, _, _ = model.forward(X_tensor)
            
            # Calculate reconstruction errors
            recon_errors = torch.mean((X_tensor - reconstructed_x) ** 2, dim=1).cpu().numpy()
            
            fig, axes = plt.subplots(1, 2, figsize=(14, 5))
            
            # Overall error distribution
            axes[0].hist(recon_errors, bins=50, alpha=0.7, color='steelblue', edgecolor='black')
            axes[0].set_title('Reconstruction Error Distribution', fontsize=12, fontweight='bold')
            axes[0].set_xlabel('Mean Squared Error')
            axes[0].set_ylabel('Frequency')
            axes[0].axvline(recon_errors.mean(), color='red', linestyle='--', 
                           label=f'Mean: {recon_errors.mean():.4f}')
            axes[0].legend()
            axes[0].grid(True, alpha=0.3, axis='y')
            
            # Error by class
            if y is not None:
                unique_classes = np.unique(y)
                for i, class_label in enumerate(unique_classes):
                    class_mask = y == class_label
                    class_name = self.class_names[class_label] if self.class_names else f'Class {class_label}'
                    axes[1].hist(recon_errors[class_mask], bins=30, alpha=0.6, 
                                label=class_name, color=self.colors[i % len(self.colors)])
                
                axes[1].set_title('Reconstruction Error by Class', fontsize=12, fontweight='bold')
                axes[1].set_xlabel('Mean Squared Error')
                axes[1].set_ylabel('Frequency')
                axes[1].legend()
                axes[1].grid(True, alpha=0.3, axis='y')
            
            plt.tight_layout()
            
            _save_figure_helper(save_path, f"AE reconstruction error saved to: {save_path}", show)
    
    def visualize_ae_encoder_weights(self, model, save_path=None, show=False):
        """
        Visualize AutoEncoder encoder layer weights
        
        Args:
            model: HybridModel instance
            save_path: Path to save plot
            show: Whether to display the plot (default: False)
        """
        if hasattr(model, 'autoencoder') and model.autoencoder is not None:
            try:
                ae = model.autoencoder
                
                # Get encoder layers
                encoder_layers = []
                for name, module in ae.named_modules():
                    if 'encoder' in name.lower() and isinstance(module, torch.nn.Linear):
                        encoder_layers.append((name, module))
                
                if not encoder_layers:
                    logger.warning("No encoder layers found for visualization")
                    return
                
                n_layers = len(encoder_layers)
                fig, axes = plt.subplots(1, n_layers, figsize=(5*n_layers, 5))
                
                if n_layers == 1:
                    axes = [axes]
                
                for idx, (name, layer) in enumerate(encoder_layers):
                    weights = layer.weight.cpu().detach().numpy()
                    
                    # Visualize weight distribution
                    axes[idx].hist(weights.flatten(), bins=50, alpha=0.7, 
                                  color=self.colors[idx % len(self.colors)], edgecolor='black')
                    axes[idx].set_title(f'{name}\nWeight Distribution', fontsize=11, fontweight='bold')
                    axes[idx].set_xlabel('Weight Value')
                    axes[idx].set_ylabel('Frequency')
                    axes[idx].grid(True, alpha=0.3, axis='y')
                
                plt.suptitle('AutoEncoder Encoder Weights', fontsize=14, fontweight='bold')
                plt.tight_layout()
                
                _save_figure_helper(save_path, f"AE encoder weights saved to: {save_path}", show)
            except Exception as e:
                logger.warning(f"AE encoder weights visualization failed: {e}")
    
    # ========================================================================
    # ENHANCED DBN VISUALIZATIONS
    # ========================================================================
    
    def visualize_dbn_layer_activations(self, model, X, n_samples=5, save_path=None, device="cpu", show=False):
        """
        Visualize DBN layer activations across different layers
        
        Args:
            model: HybridModel instance
            X: Input data
            n_samples: Number of samples to visualize
            save_path: Path to save plot
            device: Device to use
            show: Whether to display the plot (default: False)
        """
        model.eval()
        
        if not hasattr(model, 'dbn') or model.dbn is None:
            print("DBN component not found")
            return
        
        try:
            with torch.no_grad():
                X_tensor = torch.tensor(X[:n_samples], dtype=torch.float32).to(device)
                _, _, _, _, ae_features, _, _ = model.forward(X_tensor)
                
                # Get activations from DBN layers
                dbn = model.dbn
                activations = []
                
                # Get activations from each RBM layer
                x_input = ae_features
                for name, module in dbn.named_modules():
                    if isinstance(module, torch.nn.Linear) and 'rbm' in name.lower():
                        x_input = torch.relu(module(x_input))
                        activations.append((name, x_input.cpu().numpy()))
                
                if not activations:
                    logger.warning("No RBM layers found for visualization")
                    return
                
                n_layers = len(activations)
                fig, axes = plt.subplots(n_layers, n_samples, figsize=(3*n_samples, 3*n_layers))
                
                if n_layers == 1:
                    axes = axes.reshape(1, -1)
                if n_samples == 1:
                    axes = axes.reshape(-1, 1)
                
                for layer_idx, (layer_name, layer_activations) in enumerate(activations):
                    for sample_idx in range(n_samples):
                        ax = axes[layer_idx, sample_idx]
                        ax.plot(layer_activations[sample_idx])
                        if sample_idx == 0:
                            ax.set_ylabel(f'{layer_name}\nActivation', fontsize=10)
                        if layer_idx == 0:
                            ax.set_title(f'Sample {sample_idx+1}', fontsize=10)
                        ax.grid(True, alpha=0.3)
                
                plt.suptitle('DBN Layer Activations', fontsize=14, fontweight='bold')
                plt.tight_layout()
                
                _save_figure_helper(save_path, f"DBN layer activations saved to: {save_path}", show)
        except Exception as e:
            logger.warning(f"DBN layer activations visualization failed: {e}")
    
    def visualize_dbn_feature_extraction(self, model, X, y=None, save_path=None, device="cpu", show=False):
        """
        Visualize DBN feature extraction process
        
        Args:
            model: HybridModel instance
            X: Input data
            y: Labels (optional)
            save_path: Path to save plot
            device: Device to use
            show: Whether to display the plot (default: False)
        """
        model.eval()
        
        if not hasattr(model, 'dbn') or model.dbn is None:
            print("DBN component not found")
            return
        
        try:
            with torch.no_grad():
                X_tensor = torch.tensor(X, dtype=torch.float32).to(device)
                _, _, _, _, ae_features, _, _ = model.forward(X_tensor)
                
                # Extract features at different stages
                dbn = model.dbn
                features_stages = []
                
                x_input = ae_features.cpu().numpy()
                features_stages.append(('AE Latent', x_input))
                
                # Get features from each DBN layer
                x_tensor = ae_features
                for name, module in dbn.named_modules():
                    if isinstance(module, torch.nn.Linear) and 'rbm' in name.lower():
                        x_tensor = torch.relu(module(x_tensor))
                        features_stages.append((name, x_tensor.cpu().numpy()))
                
                n_stages = len(features_stages)
                fig, axes = plt.subplots(1, n_stages, figsize=(5*n_stages, 5))
                
                if n_stages == 1:
                    axes = [axes]
                
                for idx, (stage_name, stage_features) in enumerate(features_stages):
                    # Reduce to 2D using PCA if needed
                    if stage_features.shape[1] > 2:
                        pca = PCA(n_components=2, random_state=42)
                        features_2d = pca.fit_transform(stage_features)
                    else:
                        features_2d = stage_features
                    
                    if y is not None:
                        scatter = axes[idx].scatter(features_2d[:, 0], features_2d[:, 1], 
                                                   c=y, cmap='tab10', alpha=0.6, s=30)
                        plt.colorbar(scatter, ax=axes[idx])
                    else:
                        axes[idx].scatter(features_2d[:, 0], features_2d[:, 1], alpha=0.6, s=30)
                    
                    axes[idx].set_title(f'{stage_name}\nFeature Space', fontsize=11, fontweight='bold')
                    axes[idx].set_xlabel('Component 1')
                    axes[idx].set_ylabel('Component 2')
                    axes[idx].grid(True, alpha=0.3)
                
                plt.suptitle('DBN Feature Extraction Pipeline', fontsize=14, fontweight='bold')
                plt.tight_layout()
                
                _save_figure_helper(save_path, f"DBN feature extraction saved to: {save_path}", show)
        except Exception as e:
            logger.warning(f"DBN feature extraction visualization failed: {e}")
    
    # ========================================================================
    # ENHANCED ATTENTION VISUALIZATIONS
    # ========================================================================
    
    def visualize_attention_statistics(self, model, X, y=None, save_path=None, device="cpu", show=False):
        """
        Visualize attention weight statistics
        
        Args:
            model: HybridModel instance
            X: Input data
            y: Labels (optional)
            save_path: Path to save plot
            device: Device to use
            show: Whether to display the plot (default: False)
        """
        model.eval()
        
        with torch.no_grad():
            X_tensor = torch.tensor(X, dtype=torch.float32).to(device)
            _, _, attention_weights, _, _, _, _ = model.forward(X_tensor)
            
            if attention_weights is not None:
                try:
                    # Handle multi-head attention
                    if len(attention_weights.shape) == 3:
                        attention_weights = attention_weights.mean(dim=1)
                    
                    att_weights_np = attention_weights.cpu().numpy()
                    
                    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
                    
                    # Mean attention per feature
                    mean_attention = att_weights_np.mean(axis=0)
                    axes[0, 0].bar(range(len(mean_attention)), mean_attention, 
                                  color='steelblue', alpha=0.7)
                    axes[0, 0].set_title('Mean Attention per Feature', fontsize=12, fontweight='bold')
                    axes[0, 0].set_xlabel('Feature Index')
                    axes[0, 0].set_ylabel('Mean Attention Weight')
                    axes[0, 0].grid(True, alpha=0.3, axis='y')
                    
                    # Attention variance per feature
                    var_attention = att_weights_np.var(axis=0)
                    axes[0, 1].bar(range(len(var_attention)), var_attention, 
                                  color='coral', alpha=0.7)
                    axes[0, 1].set_title('Attention Variance per Feature', fontsize=12, fontweight='bold')
                    axes[0, 1].set_xlabel('Feature Index')
                    axes[0, 1].set_ylabel('Variance')
                    axes[0, 1].grid(True, alpha=0.3, axis='y')
                    
                    # Attention distribution
                    axes[1, 0].hist(att_weights_np.flatten(), bins=50, alpha=0.7, 
                                   color='green', edgecolor='black')
                    axes[1, 0].set_title('Attention Weight Distribution', fontsize=12, fontweight='bold')
                    axes[1, 0].set_xlabel('Attention Weight')
                    axes[1, 0].set_ylabel('Frequency')
                    axes[1, 0].grid(True, alpha=0.3, axis='y')
                    
                    # Attention by class
                    if y is not None:
                        unique_classes = np.unique(y)
                        for i, class_label in enumerate(unique_classes):
                            class_mask = y == class_label
                            class_name = self.class_names[class_label] if self.class_names else f'Class {class_label}'
                            class_attention = att_weights_np[class_mask].mean(axis=0)
                            axes[1, 1].plot(class_attention, label=class_name, 
                                           color=self.colors[i % len(self.colors)], linewidth=2)
                        
                        axes[1, 1].set_title('Mean Attention by Class', fontsize=12, fontweight='bold')
                        axes[1, 1].set_xlabel('Feature Index')
                        axes[1, 1].set_ylabel('Mean Attention Weight')
                        axes[1, 1].legend()
                        axes[1, 1].grid(True, alpha=0.3)
                    else:
                        axes[1, 1].axis('off')
                    
                    plt.suptitle('Attention Weight Statistics', fontsize=16, fontweight='bold')
                    plt.tight_layout()
                    
                    _save_figure_helper(save_path, f"Attention statistics saved to: {save_path}", show)
                except Exception as e:
                    logger.warning(f"Attention statistics visualization failed: {e}")
    
    def visualize_attention_top_features(self, model, X, top_k=10, save_path=None, device="cpu", show=False):
        """
        Visualize top-K most attended features
        
        Args:
            model: HybridModel instance
            X: Input data
            top_k: Number of top features to visualize
            save_path: Path to save plot
            device: Device to use
            show: Whether to display the plot (default: False)
        """
        model.eval()
        
        with torch.no_grad():
            X_tensor = torch.tensor(X, dtype=torch.float32).to(device)
            _, _, attention_weights, _, _, _, _ = model.forward(X_tensor)
            
            if attention_weights is not None:
                try:
                    # Handle multi-head attention
                    if len(attention_weights.shape) == 3:
                        attention_weights = attention_weights.mean(dim=1)
                    
                    att_weights_np = attention_weights.cpu().numpy()
                    mean_attention = att_weights_np.mean(axis=0)
                    
                    # Get top-k features
                    top_indices = np.argsort(mean_attention)[-top_k:][::-1]
                    top_values = mean_attention[top_indices]
                    
                    plt.figure(figsize=(12, 6))
                    bars = plt.barh(range(top_k), top_values, color='steelblue', alpha=0.7)
                    plt.yticks(range(top_k), [f'Feature {idx}' for idx in top_indices])
                    plt.xlabel('Mean Attention Weight', fontsize=12)
                    plt.ylabel('Feature Index', fontsize=12)
                    plt.title(f'Top {top_k} Most Attended Features', fontsize=14, fontweight='bold')
                    plt.gca().invert_yaxis()
                    
                    # Add value labels
                    for i, (idx, val) in enumerate(zip(top_indices, top_values)):
                        plt.text(val, i, f' {val:.4f}', va='center')
                    
                    plt.grid(True, alpha=0.3, axis='x')
                    plt.tight_layout()
                    
                    _save_figure_helper(save_path, f"Top attention features saved to: {save_path}", show)
                except Exception as e:
                    logger.warning(f"Top attention features visualization failed: {e}")
    
    # ========================================================================
    # COMPREHENSIVE VISUALIZATION FUNCTION
    # ========================================================================
    
    def visualize_all(self, model, X, y_true, y_pred, y_prob, history: Dict, 
                     anomaly_scores: np.ndarray = None, save_dir: str = None, device="cpu", show=False,
                     metrics_calculator=None):
        """
        Generate all visualizations in one call
        
        Args:
            model: HybridModel instance
            X: Input data
            y_true: True labels
            y_pred: Predicted labels
            y_prob: Prediction probabilities
            history: Training history dictionary
            anomaly_scores: Anomaly scores (optional)
            save_dir: Directory to save all visualizations
            device: Device to use
            show: Whether to display plots (default: False)
            metrics_calculator: MetricsCalculator instance (optional, will be created if not provided)
        """
        import os
        from src.utils.evaluation.metrics import MetricsCalculator
        
        if save_dir:
            os.makedirs(save_dir, exist_ok=True)
        
        # Create MetricsCalculator if not provided
        if metrics_calculator is None:
            metrics_calculator = MetricsCalculator(class_names=self.class_names)
        
        logger.info("=" * 60)
        logger.info("GENERATING ALL VISUALIZATIONS")
        logger.info("=" * 60)
        
        # Model Component Visualizations
        logger.info("Generating model component visualizations...")
        if save_dir:
            # SOM visualizations using methods from som.py
            self.visualize_som(model, X, y_true, 
                              save_path=f"{save_dir}/som_visualization.png", device=device, show=show)
            self.plot_som_distance_map(model, 
                                      save_path=f"{save_dir}/som_distance_map.png", device=device, show=show)
            if y_true is not None:
                self.plot_som_winner_markers(model, X, y_true,
                                           save_path=f"{save_dir}/som_winner_markers.png", device=device, show=show)
                self.plot_som_winner_scatter(model, X, y_true,
                                          save_path=f"{save_dir}/som_winner_scatter.png", device=device, show=show)
            self.visualize_autoencoder_reconstruction(model, X, 
                                                     save_path=f"{save_dir}/ae_reconstruction.png", device=device, show=show)
            self.visualize_attention_weights(model, X, 
                                            save_path=f"{save_dir}/attention_weights.png", device=device, show=show)
        
        # Training History
        logger.info("Generating training history visualizations...")
        if save_dir:
            self.visualize_training_history(history, 
                                           save_path=f"{save_dir}/training_history.png", show=show)
            self.visualize_loss_components(history, 
                                          save_path=f"{save_dir}/loss_components.png", show=show)
        
                # Enhanced Model Component Visualizations
        logger.info("Generating enhanced component visualizations...")
        if save_dir:
            
            # Enhanced AutoEncoder visualizations
            self.visualize_ae_reconstruction_error(model, X, y_true, 
                                                  save_path=f"{save_dir}/ae_reconstruction_error.png", device=device, show=show)
            self.visualize_ae_encoder_weights(model, 
                                             save_path=f"{save_dir}/ae_encoder_weights.png", show=show)
            
            # Enhanced DBN visualizations
            self.visualize_dbn_layer_activations(model, X, 
                                                save_path=f"{save_dir}/dbn_activations.png", device=device, show=show)
            self.visualize_dbn_feature_extraction(model, X, y_true, 
                                                 save_path=f"{save_dir}/dbn_feature_extraction.png", device=device, show=show)
            
            # Enhanced Attention visualizations
            self.visualize_attention_statistics(model, X, y_true, 
                                              save_path=f"{save_dir}/attention_statistics.png", device=device, show=show)
            self.visualize_attention_top_features(model, X, 
                                                 save_path=f"{save_dir}/attention_top_features.png", device=device, show=show)
        
        # Evaluation Metrics (using MetricsCalculator)
        logger.info("Generating evaluation metric visualizations...")
        from sklearn.metrics import confusion_matrix
        cm = confusion_matrix(y_true, y_pred)
        
        if save_dir:
            metrics_calculator.plot_confusion_matrix(cm, 
                                      save_path=f"{save_dir}/confusion_matrix.png", show=show)
            metrics_calculator.plot_roc_curves(y_true, y_prob, 
                                save_path=f"{save_dir}/roc_curves.png", show=show)
            metrics_calculator.plot_precision_recall_curves(y_true, y_prob, 
                                             save_path=f"{save_dir}/pr_curves.png", show=show)
            metrics_calculator.plot_class_distribution(y_true, y_pred, 
                                        save_path=f"{save_dir}/class_distribution.png", show=show)
        
        # Anomaly Detection
        if anomaly_scores is not None:
            logger.info("Generating anomaly detection visualizations...")
            if save_dir:
                self.plot_anomaly_scores(anomaly_scores, y_true, 
                                        save_path=f"{save_dir}/anomaly_scores.png", show=show)
        
        logger.info("=" * 60)
        logger.info("ALL VISUALIZATIONS GENERATED SUCCESSFULLY!")
        logger.info(f"Saved to: {save_dir}")
        logger.info("=" * 60)