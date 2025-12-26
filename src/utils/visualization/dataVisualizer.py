import os
import sys
import json
import argparse
import datetime
from typing import Optional, Dict, Any, List

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt



# ----------------------------- Helper Functions -----------------------------

def _ensure_dir(path: str) -> str:
    os.makedirs(path, exist_ok=True)
    return path

def _save_fig(path: str, title: Optional[str] = None, show: bool = False):
    if title:
        plt.title(title)
    plt.tight_layout()
    plt.savefig(path, dpi=160)
    if show:
        plt.show()
    else:
        plt.close()



# ----------------------------- EDA Plots -----------------------------

def plot_target_distribution(df: pd.DataFrame, target_col: str, out_dir: str, show: bool = False):
    counts = df[target_col].value_counts(dropna=False)

    plt.figure(figsize=(7, 4.5))

    bars = plt.bar(
        counts.index.astype(str),
        counts.values
    )

    # العناوين
    plt.title(f"Target Class Distribution ({target_col})", fontsize=12)
    plt.xlabel("Class Label", fontsize=10)
    plt.ylabel("Number of Samples", fontsize=10)

    # تدوير المحاور
    plt.xticks(rotation=45, ha='right', fontsize=9)
    plt.yticks(fontsize=9)

    # شبكة أكاديمية خفيفة
    plt.grid(
        axis='y',
        linestyle='--',
        linewidth=0.6,
        alpha=0.6
    )

    # القيم أعلى الأعمدة
    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height,
            f"{int(height)}",
            ha='center',
            va='bottom',
            fontsize=9
        )



    plt.tight_layout()

    _save_fig(
        os.path.join(out_dir, "eda_01_target_distribution.png"),
        f"Target Distribution: {target_col}",
        show=show
    )

def plot_missing_values(df: pd.DataFrame, out_dir: str, top_n: int = 30, show: bool = False):
    missing = df.isnull().sum().sort_values(ascending=False)
    missing = missing[missing > 0].head(top_n)
    plt.figure()
    if missing.empty:
        plt.text(0.5, 0.5, "No missing values detected", ha='center', va='center')
        plt.axis('off')
    else:
        plt.bar(missing.index.astype(str), missing.values)
        plt.xticks(rotation=90)
        plt.ylabel("Missing count")
    _save_fig(os.path.join(out_dir, "eda_02_missing_values.png"), show=show)

def plot_numeric_histograms(df: pd.DataFrame, out_dir: str, exclude_cols: Optional[List[str]] = None, top_n: int = 12, bins: int = 30, show: bool = False):
    exclude_cols = exclude_cols or []
    num_df = df.select_dtypes(include=[np.number]).drop(columns=exclude_cols, errors='ignore')
    if num_df.empty:
        return
    cols = num_df.var().sort_values(ascending=False).head(top_n).index.tolist()
    
    # Calculate grid dimensions
    n_cols = len(cols)
    if n_cols == 0:
        return
    
    # Determine subplot layout (prefer 3 columns)
    n_plot_cols = min(3, n_cols)
    n_plot_rows = (n_cols + n_plot_cols - 1) // n_plot_cols
    
    # Create figure with subplots
    fig, axes = plt.subplots(n_plot_rows, n_plot_cols, figsize=(5 * n_plot_cols, 4 * n_plot_rows))
    fig.suptitle('Numeric Feature Histograms', fontsize=14, fontweight='bold', y=0.995)
    
    # Flatten axes array if needed
    if n_cols == 1:
        axes = [axes]
    elif n_plot_rows == 1:
        axes = axes if isinstance(axes, list) else [axes]
    else:
        axes = axes.flatten()
    
    # Plot each histogram
    for i, col in enumerate(cols):
        ax = axes[i]
        ax.hist(num_df[col].dropna().values, bins=bins, edgecolor='black', alpha=0.7)
        ax.set_xlabel(col, fontsize=9)
        ax.set_ylabel("Frequency", fontsize=9)
        ax.grid(True, alpha=0.3)
        ax.tick_params(labelsize=8)
    
    # Hide unused subplots
    for i in range(n_cols, len(axes)):
        axes[i].axis('off')
    
    plt.tight_layout()
    _save_fig(os.path.join(out_dir, "eda_03_histograms_combined.png"), "Numeric Feature Histograms", show=show)

def plot_numeric_boxplots(df: pd.DataFrame, out_dir: str, exclude_cols: Optional[List[str]] = None, top_n: int = 12, show: bool = False):
    exclude_cols = exclude_cols or []
    num_df = df.select_dtypes(include=[np.number]).drop(columns=exclude_cols, errors='ignore')
    if num_df.empty:
        return
    cols = num_df.var().sort_values(ascending=False).head(top_n).index.tolist()
    
    # Calculate grid dimensions
    n_cols = len(cols)
    if n_cols == 0:
        return
    
    # Determine subplot layout (prefer 3 columns)
    n_plot_cols = min(3, n_cols)
    n_plot_rows = (n_cols + n_plot_cols - 1) // n_plot_cols
    
    # Create figure with subplots
    fig, axes = plt.subplots(n_plot_rows, n_plot_cols, figsize=(5 * n_plot_cols, 4 * n_plot_rows))
    fig.suptitle('Numeric Feature Boxplots', fontsize=14, fontweight='bold', y=0.995)
    
    # Flatten axes array if needed
    if n_cols == 1:
        axes = [axes]
    elif n_plot_rows == 1:
        axes = axes if isinstance(axes, list) else [axes]
    else:
        axes = axes.flatten()
    
    # Plot each boxplot
    for i, col in enumerate(cols):
        ax = axes[i]
        bp = ax.boxplot(num_df[col].dropna().values, vert=True, showfliers=False, patch_artist=True)
        # Color the boxes
        for patch in bp['boxes']:
            patch.set_facecolor('lightblue')
            patch.set_alpha(0.7)
        ax.set_ylabel(col, fontsize=9)
        ax.grid(True, alpha=0.3, axis='y')
        ax.tick_params(labelsize=8)
    
    # Hide unused subplots
    for i in range(n_cols, len(axes)):
        axes[i].axis('off')
    
    plt.tight_layout()
    _save_fig(os.path.join(out_dir, "eda_04_boxplots_combined.png"), "Numeric Feature Boxplots", show=show)

def plot_correlation_heatmap(df: pd.DataFrame, out_dir: str, exclude_cols: Optional[List[str]] = None, top_n: int = 30, show: bool = False):
    exclude_cols = exclude_cols or []
    num_df = df.select_dtypes(include=[np.number]).drop(columns=exclude_cols, errors='ignore')
    if num_df.shape[1] < 2:
        return
    cols = num_df.var().sort_values(ascending=False).head(top_n).index.tolist()
    corr = num_df[cols].corr().fillna(0)
    plt.figure(figsize=(max(8, len(cols)*0.3), max(6, len(cols)*0.3)))
    plt.imshow(corr.values, aspect='auto')
    plt.colorbar()
    plt.xticks(range(len(cols)), cols, rotation=90, fontsize=7)
    plt.yticks(range(len(cols)), cols, fontsize=7)
    _save_fig(os.path.join(out_dir, "eda_05_correlation_heatmap.png"), "Correlation Heatmap", show=show)

# ----------------------------- Preprocessing Diagnostics -----------------------------

def plot_feature_count_progression(stats: Dict[str, Any], out_dir: str, show: bool = False):
    feature_counts = stats.get("feature_counts", {})
    if not feature_counts:
        return
    steps, counts = zip(*[(str(k), int(v)) for k,v in feature_counts.items()])
    plt.figure()
    plt.plot(range(len(steps)), counts, marker='o')
    plt.xticks(range(len(steps)), steps, rotation=45, ha='right')
    plt.ylabel("Number of features")
    _save_fig(os.path.join(out_dir, "preprocessing_10_feature_count_progression.png"), "Feature Count Progression", show=show)

def plot_removed_features_bar(constant_features: List[str], correlated_features: List[str], out_dir: str, show: bool = False):
    plt.figure()
    labels = ["Constant removed", "Correlated removed"]
    values = [len(constant_features or []), len(correlated_features or [])]
    plt.bar(labels, values)
    plt.ylabel("Count")
    _save_fig(os.path.join(out_dir, "preprocessing_11_removed_features_summary.png"), "Removed Features Summary", show=show)

def plot_class_distribution_compare(y_train, y_val, y_test, out_dir, class_names: Optional[List[str]] = None, show: bool = False):
    """
    Create an enhanced class distribution plot that clearly shows all classes,
    including those with very few samples (addressing class imbalance visualization).
    
    Args:
        y_train: Training set labels
        y_val: Validation set labels
        y_test: Test set labels
        out_dir: Output directory for saving the plot

        show: Whether to display the plot
    """
    def counts(y): return pd.Series(y).value_counts().sort_index()
    c_train, c_val, c_test = counts(y_train), counts(y_val), counts(y_test)
    all_idx = sorted(set(c_train.index) | set(c_val.index) | set(c_test.index))
    train_vals = [int(c_train.get(i,0)) for i in all_idx]
    val_vals = [int(c_val.get(i,0)) for i in all_idx]
    test_vals = [int(c_test.get(i,0)) for i in all_idx]

    # Use class names if provided, otherwise use indices
    if class_names is None:
        labels = [str(i) for i in all_idx]
    else:
        labels = [class_names[int(i)] if int(i) < len(class_names) else str(i) for i in all_idx]

    # Create figure with single plot showing all classes with log scale
    fig, ax = plt.subplots(1, 1, figsize=(13, 10))
    
    x = np.arange(len(all_idx))
    width = 0.28
    
    bars1 = ax.bar(x - width, train_vals, width, label='Train')
    bars2 = ax.bar(x, val_vals, width, label='Val')
    bars3 = ax.bar(x + width, test_vals, width, label='Test')
    
    # Add value labels on bars
    for bars, vals in [(bars1, train_vals), (bars2, val_vals), (bars3, test_vals)]:
        for bar, val in zip(bars, vals):
            if val > 0:
                height = bar.get_height()
                # Use log scale for label positioning
                label_y = height * 1.15 if height > 0 else 1
                ax.text(bar.get_x() + bar.get_width()/2., label_y,
                        f'{val:,}',
                        ha='center', va='bottom')
    
    ax.set_xlabel('Class')
    ax.set_ylabel('Count')
    ax.set_title('Class Distribution: Train vs Val vs Test')
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=45, ha='right')
    ax.legend()
    ax.set_yscale('log')
    ax.set_ylim(bottom=1)  # Start from 1 for log scale
    
    plt.tight_layout()
    
    # Save figure
    save_path = os.path.join(out_dir, "preprocessing_12_class_distribution.png")
    fig.savefig(save_path, dpi=300, bbox_inches='tight')
    if show:
        plt.show()
    else:
        plt.close()

def plot_class_balancing_effect(stats: Dict[str, Any], out_dir: str, class_names: Optional[List[str]] = None, show: bool = False):
    """
    Plot class distribution after class balancing.
    
    Args:
        stats: Preprocessing statistics dictionary containing class_balancing info
        out_dir: Output directory for saving the plot
        class_names: Optional list of class names (e.g., ['dos', 'normal', 'probe', 'r2l', 'u2r', 'other'])
        show: Whether to display the plot
    """
    cb = stats.get("class_balancing", {})
    class_distribution = cb.get("class_distribution")
    method = cb.get("method", "unknown")
    initial_samples = cb.get("initial_samples")
    final_samples = cb.get("final_samples")
    
    fig, ax = plt.subplots(figsize=(14, 11))
    
    if class_distribution is None:
        # Class balancing was not applied or distribution not available
        ax.text(0.5, 0.5, "Class Balancing Not Applied\n(disabled in configuration or distribution not available)", 
                ha='center', va='center',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5),
                transform=ax.transAxes)
        ax.axis('off')
        title = "Class Distribution After Balancing (Not Applied)"
    else:
        # Extract class indices and counts from distribution
        # class_distribution is a dict like {0: 53000, 1: 53000, ...} or {'0': 53000, '1': 53000, ...}
        # Handle both string and integer keys
        class_data = {}
        for k, v in class_distribution.items():
            # Convert key to int if possible
            try:
                key_int = int(k)
                class_data[key_int] = int(v)
            except (ValueError, TypeError):
                class_data[k] = int(v) if v is not None else 0
        
        class_indices = sorted(class_data.keys())
        class_counts = [class_data[idx] for idx in class_indices]
        
        # Use class names if provided
        if class_names is None:
            labels = [str(idx) for idx in class_indices]
        else:
            labels = [class_names[int(idx)] if int(idx) < len(class_names) else str(idx) for idx in class_indices]
        
        # Create bar chart
        x = np.arange(len(class_indices))
        bars = ax.bar(x, class_counts, color='steelblue', alpha=0.8, edgecolor='black', linewidth=1.5)
        
        # Add value labels on bars
        for bar, count in zip(bars, class_counts):
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                    f'{count:,}',
                    ha='center', va='bottom')
        
        # Customize plot (using default font settings)
        ax.set_xlabel('Class')
        ax.set_ylabel('Number of Samples')
        
        # Create title with method and sample counts if available
        title_parts = [f"Class Distribution After Balancing ({method})"]
        if initial_samples is not None and final_samples is not None:
            title_parts.append(f"Total: {initial_samples:,} → {final_samples:,} samples")
        ax.set_title('\n'.join(title_parts))
        
        ax.set_xticks(x)
        ax.set_xticklabels(labels, rotation=45, ha='right')
        ax.grid(True, alpha=0.3, axis='y', linestyle='--')
        
        # Add summary statistics as text
        if len(class_counts) > 0:
            min_count = min(class_counts)
            max_count = max(class_counts)
            mean_count = np.mean(class_counts)
            std_count = np.std(class_counts)
            
            stats_text = f"Min: {min_count:,} | Max: {max_count:,} | Mean: {mean_count:,.0f} | Std: {std_count:,.0f}"
            ax.text(0.02, 0.98, stats_text, transform=ax.transAxes, 
                   verticalalignment='top',
                   bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        
        title = f"Class Distribution After Balancing ({method})"
    
    plt.tight_layout()
    _save_fig(os.path.join(out_dir, "preprocessing_13_class_balancing.png"), title, show=show)
