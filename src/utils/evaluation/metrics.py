"""
Comprehensive Evaluation Metrics Module for IoT Intrusion Detection

This module provides a complete set of evaluation metrics for classification tasks,
specifically designed for intrusion detection systems. Includes:
- Standard classification metrics (Accuracy, Precision, Recall, F1-Score)
- Advanced metrics (MCC, G-Mean, Balanced Accuracy, F2-Score)
- ROC and Precision-Recall curve analysis
- Per-class and overall metrics
- Visualization capabilities
- Export functionality

Based on the paper: Optimized Detection of Cyber-Attacks on IoT Networks 
via Hybrid Deep Learning Models
"""

import numpy as np
import torch
import logging
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, roc_auc_score, roc_curve, precision_recall_curve,
    matthews_corrcoef, classification_report, average_precision_score,
    cohen_kappa_score, hamming_loss, jaccard_score, log_loss
)
from sklearn.preprocessing import label_binarize
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Dict, List, Tuple, Optional, Union
import json
import warnings

logger = logging.getLogger(__name__)
warnings.filterwarnings('ignore')


class MetricsCalculator:
    """
    Comprehensive metrics calculator for intrusion detection classification tasks
    
    Supports both binary and multi-class classification with extensive
    metric calculations and visualization capabilities.
    """
    
    def __init__(self, class_names: Optional[List[str]] = None):
        """
        Initialize metrics calculator
        
        Args:
            class_names: List of class names for labeling. If None, uses default names.
        """
        self.class_names = class_names if class_names else [
            'Normal', 'DoS', 'Probe', 'R2L', 'U2R'
        ]
        self.n_classes = len(self.class_names)
        
        # Set plotting style
        sns.set_style("whitegrid")
        plt.rcParams['figure.dpi'] = 100
        plt.rcParams['savefig.dpi'] = 300
    
    def calculate_all_metrics(self, y_true: np.ndarray, y_pred: np.ndarray, 
                            y_prob: Optional[np.ndarray] = None) -> Dict:
        """
        Calculate comprehensive set of evaluation metrics
        
        Computes:
        - Standard metrics: Accuracy, Precision, Recall, F1-Score
        - Advanced metrics: MCC, G-Mean, Balanced Accuracy, F2-Score
        - ROC AUC scores (if probabilities provided)
        - Per-class and macro-averaged metrics
        - Additional metrics: Cohen's Kappa, Hamming Loss, Jaccard Score
        
        Args:
            y_true: True class labels (n_samples,)
            y_pred: Predicted class labels (n_samples,)
            y_prob: Prediction probabilities (n_samples, n_classes). Optional.
            
        Returns:
            Dictionary containing all calculated metrics
        """
        # Validate inputs
        y_true = np.asarray(y_true)
        y_pred = np.asarray(y_pred)
        
        if y_true.shape != y_pred.shape:
            raise ValueError(f"Shape mismatch: y_true {y_true.shape} != y_pred {y_pred.shape}")
        
        metrics = {}
        
        # ====================================================================
        # BASIC CLASSIFICATION METRICS
        # ====================================================================
        
        # Overall accuracy
        metrics['accuracy'] = float(accuracy_score(y_true, y_pred))
        
        # Macro-averaged metrics
        metrics['precision_macro'] = float(precision_score(
            y_true, y_pred, average='macro', zero_division=0
        ))
        metrics['recall_macro'] = float(recall_score(
            y_true, y_pred, average='macro', zero_division=0
        ))
        metrics['f1_macro'] = float(f1_score(
            y_true, y_pred, average='macro', zero_division=0
        ))
        
        # Weighted-averaged metrics
        metrics['precision_weighted'] = float(precision_score(
            y_true, y_pred, average='weighted', zero_division=0
        ))
        metrics['recall_weighted'] = float(recall_score(
            y_true, y_pred, average='weighted', zero_division=0
        ))
        metrics['f1_weighted'] = float(f1_score(
            y_true, y_pred, average='weighted', zero_division=0
        ))
        
        # Per-class metrics
        # Use labels parameter to ensure consistent shape with confusion matrix
        labels = range(self.n_classes)
        metrics['precision_per_class'] = precision_score(
            y_true, y_pred, average=None, labels=labels, zero_division=0
        ).tolist()
        metrics['recall_per_class'] = recall_score(
            y_true, y_pred, average=None, labels=labels, zero_division=0
        ).tolist()
        metrics['f1_per_class'] = f1_score(
            y_true, y_pred, average=None, labels=labels, zero_division=0
        ).tolist()
        
        # ====================================================================
        # ADVANCED METRICS
        # ====================================================================
        
        # Matthews Correlation Coefficient
        metrics['mcc'] = float(matthews_corrcoef(y_true, y_pred))
        
        # Cohen's Kappa Score
        metrics['kappa'] = float(cohen_kappa_score(y_true, y_pred))
        
        # Hamming Loss
        metrics['hamming_loss'] = float(hamming_loss(y_true, y_pred))
        
        # Jaccard Score (macro-averaged)
        metrics['jaccard_macro'] = float(jaccard_score(
            y_true, y_pred, average='macro', zero_division=0
        ))
        
        # G-Mean (Geometric Mean)
        metrics['g_mean'] = float(self._calculate_g_mean(y_true, y_pred))
        
        # Balanced Accuracy
        metrics['balanced_accuracy'] = float(self._calculate_balanced_accuracy(y_true, y_pred))
        
        # F2-Score (emphasizes recall)
        metrics['f2_score'] = float(self._calculate_f2_score(y_true, y_pred))
        
        # ====================================================================
        # CONFUSION MATRIX
        # ====================================================================
        metrics['confusion_matrix'] = confusion_matrix(y_true, y_pred, labels=range(self.n_classes)).tolist()
        
        # Calculate True/False Positives/Negatives from confusion matrix
        cm = confusion_matrix(y_true, y_pred, labels=range(self.n_classes))
        metrics['tp_per_class'], metrics['fp_per_class'], \
        metrics['tn_per_class'], metrics['fn_per_class'] = \
            self._calculate_confusion_components(cm)
        
        # ====================================================================
        # ROC AUC METRICS (if probabilities provided)
        # ====================================================================
        if y_prob is not None:
            y_prob = np.asarray(y_prob)
            
            # Determine actual number of classes from data
            unique_classes_in_data = len(np.unique(y_true))
            num_prob_columns = y_prob.shape[1] if len(y_prob.shape) > 1 else 1
            
            # Check if binary classification
            # Binary if: (1) only 2 unique classes in y_true, OR (2) y_prob has exactly 2 columns
            is_binary = (unique_classes_in_data == 2) and (num_prob_columns == 2)
            
            if is_binary:
                # Binary classification
                # For binary, use the positive class probabilities (column 1)
                # Ensure y_prob_binary is 1D array
                if num_prob_columns == 2:
                    y_prob_binary = y_prob[:, 1].flatten()
                else:
                    y_prob_binary = y_prob.flatten()
                
                # Ensure y_true is also 1D and contains only 0 and 1
                y_true_binary = np.asarray(y_true).flatten()
                
                metrics['auc_roc'] = float(roc_auc_score(y_true_binary, y_prob_binary))
                metrics['auc_pr'] = float(average_precision_score(y_true_binary, y_prob_binary))
                
                # Log loss
                try:
                    metrics['log_loss'] = float(log_loss(y_true_binary, y_prob))
                except (ValueError, IndexError, TypeError):
                    metrics['log_loss'] = None
            else:
                # Multi-class classification
                # Ensure y_prob has correct shape for multi-class
                if num_prob_columns != unique_classes_in_data:
                    # If shape mismatch, try to handle it
                    if num_prob_columns == 2 and unique_classes_in_data > 2:
                        # This shouldn't happen, but handle gracefully
                        raise ValueError(
                            f"Shape mismatch: y_prob has {num_prob_columns} columns but "
                            f"y_true has {unique_classes_in_data} unique classes"
                        )
                
                metrics['auc_roc_macro'] = float(roc_auc_score(
                    y_true, y_prob, multi_class='ovr', average='macro'
                ))
                metrics['auc_roc_weighted'] = float(roc_auc_score(
                    y_true, y_prob, multi_class='ovr', average='weighted'
                ))
                metrics['auc_roc_per_class'] = roc_auc_score(
                    y_true, y_prob, multi_class='ovr', average=None
                ).tolist()
                
                # Average Precision (macro-averaged)
                y_true_bin = label_binarize(y_true, classes=range(self.n_classes))
                metrics['auc_pr_macro'] = float(average_precision_score(
                    y_true_bin, y_prob, average='macro'
                ))
                
                # Log loss
                try:
                    metrics['log_loss'] = float(log_loss(y_true, y_prob))
                except (ValueError, IndexError, TypeError):
                    metrics['log_loss'] = None
        
        # ====================================================================
        # CLASS DISTRIBUTION
        # ====================================================================
        unique_true, counts_true = np.unique(y_true, return_counts=True)
        unique_pred, counts_pred = np.unique(y_pred, return_counts=True)
        
        metrics['class_distribution_true'] = {
            str(int(cls)): int(count) 
            for cls, count in zip(unique_true, counts_true)
        }
        metrics['class_distribution_pred'] = {
            str(int(cls)): int(count) 
            for cls, count in zip(unique_pred, counts_pred)
        }
        
        return metrics
    
    def _calculate_g_mean(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """
        Calculate geometric mean (G-Mean)
        
        G-Mean = sqrt(Sensitivity * Specificity) for each class, then averaged
        
        Args:
            y_true: True labels
            y_pred: Predicted labels
            
        Returns:
            G-Mean score
        """
        # Use labels parameter to ensure consistent shape with specificity calculation
        labels = range(self.n_classes)
        recall_per_class = recall_score(y_true, y_pred, average=None, labels=labels, zero_division=0)
        specificity_per_class = self._calculate_specificity_per_class(y_true, y_pred)
        g_mean_per_class = np.sqrt(recall_per_class * specificity_per_class)
        return float(np.mean(g_mean_per_class))
    
    def _calculate_specificity_per_class(self, y_true: np.ndarray, y_pred: np.ndarray) -> np.ndarray:
        """
        Calculate specificity (True Negative Rate) for each class
        
        Args:
            y_true: True labels
            y_pred: Predicted labels
            
        Returns:
            Array of specificity scores per class
        """
        cm = confusion_matrix(y_true, y_pred, labels=range(self.n_classes))
        specificity = []
        
        for i in range(self.n_classes):
            tn = np.sum(cm) - (np.sum(cm[i, :]) + np.sum(cm[:, i]) - cm[i, i])
            fp = np.sum(cm[:, i]) - cm[i, i]
            specificity.append(tn / (tn + fp) if (tn + fp) > 0 else 0.0)
        
        return np.array(specificity)
    
    def _calculate_balanced_accuracy(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """
        Calculate balanced accuracy
        
        Balanced Accuracy = (Sensitivity + Specificity) / 2, averaged across classes
        
        Args:
            y_true: True labels
            y_pred: Predicted labels
            
        Returns:
            Balanced accuracy score
        """
        # Use labels parameter to ensure consistent shape with specificity calculation
        labels = range(self.n_classes)
        recall_per_class = recall_score(y_true, y_pred, average=None, labels=labels, zero_division=0)
        specificity_per_class = self._calculate_specificity_per_class(y_true, y_pred)
        balanced_acc_per_class = (recall_per_class + specificity_per_class) / 2
        return float(np.mean(balanced_acc_per_class))
    
    def _calculate_f2_score(self, y_true: np.ndarray, y_pred: np.ndarray) -> float:
        """
        Calculate F2 score (beta=2, emphasizes recall)
        
        F2 = (1 + beta^2) * (precision * recall) / (beta^2 * precision + recall)
        with beta=2
        
        Args:
            y_true: True labels
            y_pred: Predicted labels
            
        Returns:
            F2 score (macro-averaged)
        """
        # Use labels parameter to ensure consistent shape
        labels = range(self.n_classes)
        precision_per_class = precision_score(y_true, y_pred, average=None, labels=labels, zero_division=0)
        recall_per_class = recall_score(y_true, y_pred, average=None, labels=labels, zero_division=0)
        
        f2_per_class = []
        for p, r in zip(precision_per_class, recall_per_class):
            if p + r > 0:
                f2 = (5 * p * r) / (4 * p + r)  # beta^2 = 4
                f2_per_class.append(f2)
            else:
                f2_per_class.append(0.0)
        
        return float(np.mean(f2_per_class))
    
    def _calculate_confusion_components(self, cm: np.ndarray) -> Tuple[List, List, List, List]:
        """
        Calculate TP, FP, TN, FN for each class from confusion matrix
        
        Args:
            cm: Confusion matrix
            
        Returns:
            Tuple of (TP, FP, TN, FN) lists per class
        """
        tp_list, fp_list, tn_list, fn_list = [], [], [], []
        
        for i in range(self.n_classes):
            tp = cm[i, i]
            fp = np.sum(cm[:, i]) - tp
            fn = np.sum(cm[i, :]) - tp
            tn = np.sum(cm) - (tp + fp + fn)
            
            tp_list.append(int(tp))
            fp_list.append(int(fp))
            tn_list.append(int(tn))
            fn_list.append(int(fn))
        
        return tp_list, fp_list, tn_list, fn_list
    
    # ========================================================================
    # VISUALIZATION METHODS
    # ========================================================================
    
    def plot_confusion_matrix(self, cm: np.ndarray, save_path: Optional[str] = None, 
                            normalize: bool = True, figsize: Tuple[int, int] = (10, 8), show: bool = False):
        """
        Plot confusion matrix with optional normalization
        
        Args:
            cm: Confusion matrix
            save_path: Path to save figure
            normalize: Whether to normalize the matrix
            figsize: Figure size
            show: Whether to display the plot (default: False)
        """
        plt.figure(figsize=figsize)
        
        # Determine actual number of classes in the confusion matrix
        cm_shape = cm.shape[0]
        
        # Get class names for the actual classes present in the matrix
        # If cm has fewer classes than self.n_classes, use only the first cm_shape classes
        if cm_shape <= len(self.class_names):
            class_labels = self.class_names[:cm_shape]
        else:
            # If cm has more classes than expected, create generic labels
            class_labels = [f'Class {i}' for i in range(cm_shape)]
        
        if normalize:
            # Avoid division by zero for rows with no samples
            row_sums = cm.sum(axis=1)
            cm_normalized = cm.astype('float')
            for i in range(cm_shape):
                if row_sums[i] > 0:
                    cm_normalized[i, :] = cm_normalized[i, :] / row_sums[i]
                else:
                    cm_normalized[i, :] = 0.0
            cm_plot = cm_normalized
            fmt = '.3f'
            title = 'Confusion Matrix (Normalized)'
        else:
            cm_plot = cm
            fmt = 'd'
            title = 'Confusion Matrix'
        
        sns.heatmap(cm_plot, annot=True, fmt=fmt, cmap='Blues',
                   xticklabels=class_labels, yticklabels=class_labels,
                   cbar_kws={'label': 'Proportion' if normalize else 'Count'})
        
        plt.title(title, fontsize=14, fontweight='bold')
        plt.xlabel('Predicted Label', fontsize=12)
        plt.ylabel('True Label', fontsize=12)
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            logger.info(f"Confusion matrix saved to: {save_path}")
        
        if show:
            plt.show()
        else:
            plt.close()
    
    def plot_roc_curves(self, y_true: np.ndarray, y_prob: np.ndarray, 
                       save_path: Optional[str] = None, figsize: Tuple[int, int] = (12, 8), show: bool = False):
        """
        Plot ROC curves for all classes
        
        Args:
            y_true: True labels
            y_prob: Prediction probabilities
            save_path: Path to save figure
            figsize: Figure size
            show: Whether to display the plot (default: False)
        """
        plt.figure(figsize=figsize)
        
        # Determine actual number of classes from data
        y_true = np.asarray(y_true)
        y_prob = np.asarray(y_prob)
        unique_classes_in_data = len(np.unique(y_true))
        num_prob_columns = y_prob.shape[1] if len(y_prob.shape) > 1 else 1
        
        # Check if binary classification
        is_binary = (unique_classes_in_data == 2) and (num_prob_columns == 2)
        
        if is_binary:
            # Binary classification
            # Use the positive class probabilities (column 1)
            y_prob_binary = y_prob[:, 1].flatten() if num_prob_columns == 2 else y_prob.flatten()
            y_true_binary = np.asarray(y_true).flatten()
            
            fpr, tpr, _ = roc_curve(y_true_binary, y_prob_binary)
            auc_score = roc_auc_score(y_true_binary, y_prob_binary)
            
            plt.plot(fpr, tpr, linewidth=2, 
                    label=f'ROC Curve (AUC = {auc_score:.3f})')
        else:
            # Multi-class classification
            # Use the actual number of classes from data, not self.n_classes
            actual_n_classes = max(unique_classes_in_data, num_prob_columns)
            
            # Ensure y_prob has correct shape
            if num_prob_columns != unique_classes_in_data:
                if num_prob_columns == 2 and unique_classes_in_data > 2:
                    raise ValueError(
                        f"Shape mismatch: y_prob has {num_prob_columns} columns but "
                        f"y_true has {unique_classes_in_data} unique classes"
                    )
            
            y_true_bin = label_binarize(y_true, classes=range(actual_n_classes))
            
            fpr = dict()
            tpr = dict()
            roc_auc = dict()
            
            # Only plot curves for classes that actually exist in the data
            for i in range(actual_n_classes):
                # Check if this class has any positive samples
                class_mask = y_true_bin[:, i] == 1
                if np.sum(class_mask) == 0:
                    # Skip classes with no positive samples
                    continue
                
                try:
                    fpr[i], tpr[i], _ = roc_curve(y_true_bin[:, i], y_prob[:, i])
                    roc_auc[i] = roc_auc_score(y_true_bin[:, i], y_prob[:, i])
                    class_name = self.class_names[i] if i < len(self.class_names) else f'Class {i}'
                    plt.plot(fpr[i], tpr[i], linewidth=2,
                            label=f'{class_name} (AUC = {roc_auc[i]:.3f})')
                except Exception as e:
                    # Skip classes that cause errors (e.g., all zeros in y_true_bin)
                    logger.warning(f"Could not plot ROC curve for class {i}: {e}")
                    continue
            
            # Micro-average ROC (only if we have valid classes)
            if len(fpr) > 0:
                try:
                    fpr["micro"], tpr["micro"], _ = roc_curve(y_true_bin.ravel(), y_prob.ravel())
                    roc_auc["micro"] = roc_auc_score(y_true_bin, y_prob, multi_class="ovr", average="micro")
                    plt.plot(fpr["micro"], tpr["micro"], linewidth=2,
                            label=f'Micro-average (AUC = {roc_auc["micro"]:.3f})', 
                            linestyle='--')
                except Exception as e:
                    logger.warning(f"Could not plot micro-average ROC: {e}")
        
        plt.plot([0, 1], [0, 1], 'k--', linewidth=1, label='Random Classifier')
        plt.xlim([0.0, 1.0])
        plt.ylim([0.0, 1.05])
        plt.xlabel('False Positive Rate', fontsize=12)
        plt.ylabel('True Positive Rate', fontsize=12)
        plt.title('ROC Curves', fontsize=14, fontweight='bold')
        plt.legend(loc="lower right", fontsize=10)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            logger.info(f"ROC curves saved to: {save_path}")
        
        if show:
            plt.show()
        else:
            plt.close()
    
    def plot_precision_recall_curves(self, y_true: np.ndarray, y_prob: np.ndarray,
                                   save_path: Optional[str] = None, 
                                   figsize: Tuple[int, int] = (12, 8), show: bool = False):
        """
        Plot precision-recall curves for all classes
        
        Args:
            y_true: True labels
            y_prob: Prediction probabilities
            save_path: Path to save figure
            figsize: Figure size
            show: Whether to display the plot (default: False)
        """
        plt.figure(figsize=figsize)
        
        # Determine actual number of classes from data
        y_true = np.asarray(y_true)
        y_prob = np.asarray(y_prob)
        unique_classes_in_data = len(np.unique(y_true))
        num_prob_columns = y_prob.shape[1] if len(y_prob.shape) > 1 else 1
        
        # Check if binary classification
        is_binary = (unique_classes_in_data == 2) and (num_prob_columns == 2)
        
        if is_binary:
            # Binary classification
            # Use the positive class probabilities (column 1)
            y_prob_binary = y_prob[:, 1].flatten() if num_prob_columns == 2 else y_prob.flatten()
            y_true_binary = np.asarray(y_true).flatten()
            
            precision, recall, _ = precision_recall_curve(y_true_binary, y_prob_binary)
            avg_precision = average_precision_score(y_true_binary, y_prob_binary)
            
            plt.plot(recall, precision, linewidth=2,
                    label=f'PR Curve (AP = {avg_precision:.3f})')
        else:
            # Multi-class classification
            # Use the actual number of classes from data, not self.n_classes
            actual_n_classes = max(unique_classes_in_data, num_prob_columns)
            
            # Ensure y_prob has correct shape
            if num_prob_columns != unique_classes_in_data:
                if num_prob_columns == 2 and unique_classes_in_data > 2:
                    raise ValueError(
                        f"Shape mismatch: y_prob has {num_prob_columns} columns but "
                        f"y_true has {unique_classes_in_data} unique classes"
                    )
            
            y_true_bin = label_binarize(y_true, classes=range(actual_n_classes))
            
            # Only plot curves for classes that actually exist in the data
            for i in range(actual_n_classes):
                # Check if this class has any positive samples
                class_mask = y_true_bin[:, i] == 1
                if np.sum(class_mask) == 0:
                    # Skip classes with no positive samples
                    continue
                
                try:
                    precision, recall, _ = precision_recall_curve(y_true_bin[:, i], y_prob[:, i])
                    avg_precision = average_precision_score(y_true_bin[:, i], y_prob[:, i])
                    class_name = self.class_names[i] if i < len(self.class_names) else f'Class {i}'
                    plt.plot(recall, precision, linewidth=2,
                            label=f'{class_name} (AP = {avg_precision:.3f})')
                except Exception as e:
                    # Skip classes that cause errors (e.g., all zeros in y_true_bin)
                    logger.warning(f"Could not plot PR curve for class {i}: {e}")
                    continue
        
        plt.xlim([0.0, 1.0])
        plt.ylim([0.0, 1.05])
        plt.xlabel('Recall', fontsize=12)
        plt.ylabel('Precision', fontsize=12)
        plt.title('Precision-Recall Curves', fontsize=14, fontweight='bold')
        plt.legend(loc="lower left", fontsize=10)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            logger.info(f"Precision-Recall curves saved to: {save_path}")
        
        if show:
            plt.show()
        else:
            plt.close()
    
    def plot_class_distribution(self, y_true: np.ndarray, y_pred: np.ndarray,
                              save_path: Optional[str] = None, 
                              figsize: Tuple[int, int] = (15, 6), show: bool = False):
        """
        Plot class distribution comparison
        
        Args:
            y_true: True labels
            y_pred: Predicted labels
            save_path: Path to save figure
            figsize: Figure size
            show: Whether to display the plot (default: False)
        """
        fig, axes = plt.subplots(1, 2, figsize=figsize)
        
        # True labels distribution
        unique_true, counts_true = np.unique(y_true, return_counts=True)
        axes[0].bar(range(len(counts_true)), counts_true, alpha=0.7, color='steelblue')
        axes[0].set_title('True Labels Distribution', fontsize=12, fontweight='bold')
        axes[0].set_xlabel('Class')
        axes[0].set_ylabel('Count')
        axes[0].set_xticks(range(len(self.class_names)))
        axes[0].set_xticklabels(self.class_names, rotation=45, ha='right')
        axes[0].grid(True, alpha=0.3, axis='y')
        
        # Predicted labels distribution
        unique_pred, counts_pred = np.unique(y_pred, return_counts=True)
        axes[1].bar(range(len(counts_pred)), counts_pred, alpha=0.7, color='coral')
        axes[1].set_title('Predicted Labels Distribution', fontsize=12, fontweight='bold')
        axes[1].set_xlabel('Class')
        axes[1].set_ylabel('Count')
        axes[1].set_xticks(range(len(self.class_names)))
        axes[1].set_xticklabels(self.class_names, rotation=45, ha='right')
        axes[1].grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            logger.info(f"Class distribution saved to: {save_path}")
        
        if show:
            plt.show()
        else:
            plt.close()
    
    def plot_metrics_comparison(self, metrics_list: List[Dict], 
                              model_names: List[str], 
                              save_path: Optional[str] = None,
                              figsize: Tuple[int, int] = (15, 12)):
        """
        Plot metrics comparison between multiple models
        
        Args:
            metrics_list: List of metrics dictionaries
            model_names: List of model names
            save_path: Path to save figure
            figsize: Figure size
        """
        metrics_to_plot = ['accuracy', 'precision_macro', 'recall_macro', 
                          'f1_macro', 'mcc', 'g_mean', 'balanced_accuracy', 'f2_score']
        
        n_metrics = len(metrics_to_plot)
        n_cols = 2
        n_rows = (n_metrics + n_cols - 1) // n_cols
        
        fig, axes = plt.subplots(n_rows, n_cols, figsize=figsize)
        if n_rows == 1:
            axes = axes.reshape(1, -1)
        axes = axes.ravel()
        
        for i, metric in enumerate(metrics_to_plot):
            if i < len(axes):
                values = [m.get(metric, 0) for m in metrics_list]
                
                bars = axes[i].bar(model_names, values, alpha=0.7)
                axes[i].set_title(f'{metric.replace("_", " ").title()}', 
                                 fontsize=11, fontweight='bold')
                axes[i].set_ylabel('Score', fontsize=10)
                axes[i].set_ylim(0, 1)
                
                # Add value labels
                for bar, value in zip(bars, values):
                    axes[i].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                               f'{value:.3f}', ha='center', va='bottom', fontsize=9)
                
                axes[i].tick_params(axis='x', rotation=45)
                axes[i].grid(True, alpha=0.3, axis='y')
        
        # Hide extra subplots
        for i in range(n_metrics, len(axes)):
            axes[i].axis('off')
        
        plt.suptitle('Metrics Comparison', fontsize=14, fontweight='bold')
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            logger.info(f"Metrics comparison saved to: {save_path}")
        plt.close()
    
    # ========================================================================
    # REPORTING METHODS
    # ========================================================================
    
    def print_metrics(self, metrics: Dict, detailed: bool = True):
        """
        Print metrics in a formatted way
        
        Args:
            metrics: Metrics dictionary
            detailed: Whether to print detailed per-class metrics
        """
        logger.info("=" * 70)
        logger.info("EVALUATION METRICS REPORT")
        logger.info("=" * 70)
        
        # Overall metrics
        logger.info("OVERALL METRICS:")
        logger.info("-" * 70)
        logger.info(f"{'Accuracy':<25} {metrics['accuracy']:.6f}")
        logger.info(f"{'Precision (Macro)':<25} {metrics['precision_macro']:.6f}")
        logger.info(f"{'Recall (Macro)':<25} {metrics['recall_macro']:.6f}")
        logger.info(f"{'F1-Score (Macro)':<25} {metrics['f1_macro']:.6f}")
        logger.info(f"{'Precision (Weighted)':<25} {metrics.get('precision_weighted', 'N/A'):.6f}")
        logger.info(f"{'Recall (Weighted)':<25} {metrics.get('recall_weighted', 'N/A'):.6f}")
        logger.info(f"{'F1-Score (Weighted)':<25} {metrics.get('f1_weighted', 'N/A'):.6f}")
        logger.info(f"{'MCC':<25} {metrics['mcc']:.6f}")
        logger.info(f"{'Cohens Kappa':<25} {metrics.get('kappa', 'N/A'):.6f}")
        logger.info(f"{'G-Mean':<25} {metrics['g_mean']:.6f}")
        logger.info(f"{'Balanced Accuracy':<25} {metrics['balanced_accuracy']:.6f}")
        logger.info(f"{'F2-Score':<25} {metrics['f2_score']:.6f}")
        logger.info(f"{'Hamming Loss':<25} {metrics.get('hamming_loss', 'N/A'):.6f}")
        logger.info(f"{'Jaccard Score':<25} {metrics.get('jaccard_macro', 'N/A'):.6f}")
        
        if 'auc_roc_macro' in metrics:
            logger.info(f"{'AUC-ROC (Macro)':<25} {metrics['auc_roc_macro']:.6f}")
        if 'auc_pr_macro' in metrics:
            logger.info(f"{'AUC-PR (Macro)':<25} {metrics['auc_pr_macro']:.6f}")
        if 'log_loss' in metrics and metrics['log_loss'] is not None:
            logger.info(f"{'Log Loss':<25} {metrics['log_loss']:.6f}")
        
        if detailed:
            logger.info("PER-CLASS METRICS:")
            logger.info("-" * 70)
            logger.info(f"{'Class':<20} {'Precision':<12} {'Recall':<12} {'F1-Score':<12} "
                  f"{'Support':<12}")
            logger.info("-" * 70)
            
            cm = np.array(metrics['confusion_matrix'])
            support_per_class = cm.sum(axis=1)
            
            for i, class_name in enumerate(self.class_names):
                if i < len(metrics['precision_per_class']):
                    precision = metrics['precision_per_class'][i]
                    recall = metrics['recall_per_class'][i]
                    f1 = metrics['f1_per_class'][i]
                    support = int(support_per_class[i]) if i < len(support_per_class) else 0
                    
                    logger.info(f"{class_name:<20} {precision:<12.6f} {recall:<12.6f} "
                          f"{f1:<12.6f} {support:<12}")
            
            # Log confusion matrix
            logger.info("CONFUSION MATRIX:")
            logger.info("-" * 70)
            cm = np.array(metrics['confusion_matrix'])
            
            # Log header
            true_pred_label = "True\\Pred"
            header = f"{true_pred_label:<15}"
            for class_name in self.class_names:
                header += f"{class_name[:10]:<12}"
            logger.info(header)
            logger.info("-" * 70)
            
            # Log each row
            for i, class_name in enumerate(self.class_names):
                if i < len(cm):
                    row = f"{class_name:<15}"
                    for j in range(len(self.class_names)):
                        if j < len(cm[i]):
                            row += f"{int(cm[i, j]):<12}"
                        else:
                            row += f"{0:<12}"
                    logger.info(row)
            
            # Log normalized confusion matrix
            logger.info("CONFUSION MATRIX (Normalized):")
            logger.info("-" * 70)
            cm_normalized = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]
            
            # Log header
            logger.info(header)
            logger.info("-" * 70)
            
            # Log each row
            for i, class_name in enumerate(self.class_names):
                if i < len(cm_normalized):
                    row = f"{class_name:<15}"
                    for j in range(len(self.class_names)):
                        if j < len(cm_normalized[i]):
                            row += f"{cm_normalized[i, j]:<12.3f}"
                        else:
                            row += f"{0.0:<12.3f}"
                    logger.info(row)
    
    def save_metrics_report(self, metrics: Dict, filepath: str, format: str = 'txt'):
        """
        Save metrics report to file
        
        Args:
            metrics: Metrics dictionary
            filepath: Path to save report
            format: Format to save ('txt', 'json', or 'both')
        """
        if format in ['txt', 'both']:
            txt_path = filepath if filepath.endswith('.txt') else f"{filepath}.txt"
            with open(txt_path, 'w') as f:
                f.write("EVALUATION METRICS REPORT\n")
                f.write("=" * 70 + "\n\n")
                
                # Overall metrics
                f.write("OVERALL METRICS:\n")
                f.write("-" * 70 + "\n")
                f.write(f"{'Accuracy':<25} {metrics['accuracy']:.6f}\n")
                f.write(f"{'Precision (Macro)':<25} {metrics['precision_macro']:.6f}\n")
                f.write(f"{'Recall (Macro)':<25} {metrics['recall_macro']:.6f}\n")
                f.write(f"{'F1-Score (Macro)':<25} {metrics['f1_macro']:.6f}\n")
                f.write(f"{'MCC':<25} {metrics['mcc']:.6f}\n")
                f.write(f"{'G-Mean':<25} {metrics['g_mean']:.6f}\n")
                f.write(f"{'Balanced Accuracy':<25} {metrics['balanced_accuracy']:.6f}\n")
                f.write(f"{'F2-Score':<25} {metrics['f2_score']:.6f}\n")
                
                if 'auc_roc_macro' in metrics:
                    f.write(f"{'AUC-ROC (Macro)':<25} {metrics['auc_roc_macro']:.6f}\n")
                
                # Per-class metrics
                f.write("\nPER-CLASS METRICS:\n")
                f.write("-" * 70 + "\n")
                f.write(f"{'Class':<20} {'Precision':<12} {'Recall':<12} {'F1-Score':<12}\n")
                f.write("-" * 70 + "\n")
                
                for i, class_name in enumerate(self.class_names):
                    if i < len(metrics['precision_per_class']):
                        precision = metrics['precision_per_class'][i]
                        recall = metrics['recall_per_class'][i]
                        f1 = metrics['f1_per_class'][i]
                        f.write(f"{class_name:<20} {precision:<12.6f} {recall:<12.6f} "
                               f"{f1:<12.6f}\n")
                
                # Confusion matrix
                f.write("\nCONFUSION MATRIX:\n")
                f.write("-" * 70 + "\n")
                cm = metrics['confusion_matrix']
                f.write("True\\Pred\t" + "\t".join(self.class_names) + "\n")
                for i, class_name in enumerate(self.class_names):
                    if i < len(cm):
                        f.write(f"{class_name}\t\t" + "\t".join(map(str, cm[i])) + "\n")
            
            logger.info(f"Metrics report (TXT) saved to: {txt_path}")
        
        if format in ['json', 'both']:
            json_path = filepath if filepath.endswith('.json') else f"{filepath}.json"
            with open(json_path, 'w') as f:
                json.dump(metrics, f, indent=2)
            logger.info(f"Metrics report (JSON) saved to: {json_path}")
    
    def tune_thresholds(self, y_true: np.ndarray, y_prob: np.ndarray, 
                       metric: str = 'f1', per_class: bool = True) -> Dict:
        """
        Tune classification thresholds for optimal performance on imbalanced classes.
        
        This method finds optimal thresholds for each class using Precision-Recall curves,
        which are more suitable for imbalanced datasets than ROC curves.
        
        Args:
            y_true: True class labels (n_samples,)
            y_prob: Prediction probabilities (n_samples, n_classes)
            metric: Metric to optimize ('f1', 'f2', 'precision', 'recall', 'balanced')
            per_class: If True, optimize threshold per class. If False, use single threshold.
            
        Returns:
            Dictionary containing:
            - 'thresholds': Optimal thresholds per class (n_classes,)
            - 'metrics_before': Metrics before threshold tuning
            - 'metrics_after': Metrics after threshold tuning
            - 'improvement': Improvement in metrics
        """
        from sklearn.preprocessing import label_binarize
        
        y_true = np.asarray(y_true)
        y_prob = np.asarray(y_prob)
        
        # Binarize labels for multi-class
        y_true_bin = label_binarize(y_true, classes=range(self.n_classes))
        
        if y_true_bin.shape[1] == 1:
            # Binary classification
            y_true_bin = np.hstack([1 - y_true_bin, y_true_bin])
        
        thresholds = np.zeros(self.n_classes)
        metrics_before = {}
        metrics_after = {}
        
        # Calculate metrics before threshold tuning
        y_pred_before = np.argmax(y_prob, axis=1)
        metrics_before = {
            'precision_per_class': precision_score(y_true, y_pred_before, average=None, zero_division=0).tolist(),
            'recall_per_class': recall_score(y_true, y_pred_before, average=None, zero_division=0).tolist(),
            'f1_per_class': f1_score(y_true, y_pred_before, average=None, zero_division=0).tolist(),
            'f1_macro': f1_score(y_true, y_pred_before, average='macro', zero_division=0),
            'precision_macro': precision_score(y_true, y_pred_before, average='macro', zero_division=0),
            'recall_macro': recall_score(y_true, y_pred_before, average='macro', zero_division=0)
        }
        
        # Find optimal threshold for each class
        for class_idx in range(self.n_classes):
            if np.sum(y_true_bin[:, class_idx]) == 0:
                # No positive samples for this class
                thresholds[class_idx] = 0.5
                continue
            
            # Get precision-recall curve
            precision, recall, thresh = precision_recall_curve(
                y_true_bin[:, class_idx], 
                y_prob[:, class_idx]
            )
            
            # Calculate metric for each threshold
            if metric == 'f1':
                scores = 2 * (precision * recall) / (precision + recall + 1e-8)
            elif metric == 'f2':
                # F2-score gives more weight to recall
                scores = 5 * (precision * recall) / (4 * precision + recall + 1e-8)
            elif metric == 'precision':
                scores = precision
            elif metric == 'recall':
                scores = recall
            elif metric == 'balanced':
                # Balanced F1 (harmonic mean of precision and recall)
                scores = 2 * (precision * recall) / (precision + recall + 1e-8)
            else:
                scores = 2 * (precision * recall) / (precision + recall + 1e-8)
            
            # Find best threshold
            best_idx = np.argmax(scores)
            
            # Handle edge cases
            if best_idx >= len(thresh):
                thresholds[class_idx] = thresh[-1] if len(thresh) > 0 else 0.5
            else:
                thresholds[class_idx] = thresh[best_idx]
            
            # Ensure threshold is in valid range
            thresholds[class_idx] = np.clip(thresholds[class_idx], 0.0, 1.0)
        
        # Apply thresholds and calculate metrics after
        y_pred_after = self.apply_thresholds(y_prob, thresholds)
        metrics_after = {
            'precision_per_class': precision_score(y_true, y_pred_after, average=None, zero_division=0).tolist(),
            'recall_per_class': recall_score(y_true, y_pred_after, average=None, zero_division=0).tolist(),
            'f1_per_class': f1_score(y_true, y_pred_after, average=None, zero_division=0).tolist(),
            'f1_macro': f1_score(y_true, y_pred_after, average='macro', zero_division=0),
            'precision_macro': precision_score(y_true, y_pred_after, average='macro', zero_division=0),
            'recall_macro': recall_score(y_true, y_pred_after, average='macro', zero_division=0)
        }
        
        # Calculate improvement
        improvement = {
            'f1_macro': metrics_after['f1_macro'] - metrics_before['f1_macro'],
            'precision_macro': metrics_after['precision_macro'] - metrics_before['precision_macro'],
            'recall_macro': metrics_after['recall_macro'] - metrics_before['recall_macro'],
            'f1_per_class': [
                after - before for after, before in 
                zip(metrics_after['f1_per_class'], metrics_before['f1_per_class'])
            ]
        }
        
        return {
            'thresholds': thresholds.tolist(),
            'metric_used': metric,
            'metrics_before': metrics_before,
            'metrics_after': metrics_after,
            'improvement': improvement
        }
    
    def apply_thresholds(self, y_prob: np.ndarray, thresholds: Union[np.ndarray, List, Dict]) -> np.ndarray:
        """
        Apply class-specific thresholds to probability predictions.
        
        Args:
            y_prob: Prediction probabilities (n_samples, n_classes)
            thresholds: Thresholds to apply. Can be:
                - Array/list of thresholds (one per class)
                - Dictionary mapping class index to threshold
                - Single float (applied to all classes)
                
        Returns:
            Predicted class labels after applying thresholds (n_samples,)
        """
        y_prob = np.asarray(y_prob)
        
        # Convert thresholds to array
        if isinstance(thresholds, dict):
            threshold_array = np.array([thresholds.get(i, 0.5) for i in range(self.n_classes)])
        elif isinstance(thresholds, (list, np.ndarray)):
            threshold_array = np.asarray(thresholds)
            if threshold_array.shape == ():
                # Single threshold for all classes
                threshold_array = np.full(self.n_classes, float(threshold_array))
        else:
            # Single float threshold
            threshold_array = np.full(self.n_classes, float(thresholds))
        
        # Ensure threshold array has correct shape
        if len(threshold_array) != self.n_classes:
            raise ValueError(f"Threshold array length {len(threshold_array)} != n_classes {self.n_classes}")
        
        # Apply thresholds: predict class if probability >= threshold
        # For multi-class, we use a different strategy:
        # 1. For each sample, find classes that exceed their threshold
        # 2. Among those, predict the class with highest probability
        # 3. If no class exceeds threshold, predict the class with highest probability
        
        predictions = np.zeros(y_prob.shape[0], dtype=int)
        
        for i in range(y_prob.shape[0]):
            # Find classes that exceed their threshold
            above_threshold = y_prob[i] >= threshold_array
            
            if np.any(above_threshold):
                # Among classes above threshold, choose the one with highest probability
                candidate_classes = np.where(above_threshold)[0]
                predictions[i] = candidate_classes[np.argmax(y_prob[i, candidate_classes])]
            else:
                # No class exceeds threshold, use standard argmax
                predictions[i] = np.argmax(y_prob[i])
        
        return predictions