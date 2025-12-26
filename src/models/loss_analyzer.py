"""
Loss Components Analysis Tool to identify problematic components
"""
import numpy as np
import matplotlib.pyplot as plt
import logging
from typing import Dict, List, Optional
import os

logger = logging.getLogger(__name__)


class LossComponentAnalyzer:
    """
    محلل مكونات Loss لتحديد المكون المسبب لـ Overfitting
    """
    
    def __init__(self, history: Dict[str, List[float]]):
        """
        Initialize analyzer with training history.
        
        Args:
            history: Dictionary containing training history with keys:
                - 'total_loss', 'ae_loss', 'som_loss', 'ce_loss' (training)
                - 'val_loss' (validation)
        """
        self.history = history
        # حساب عدد الـ epochs من أي قائمة متاحة
        possible_keys = ['total_loss', 'train_loss', 'val_loss', 'ae_loss', 'som_loss', 'ce_loss']
        self.epochs = 0
        for key in possible_keys:
            if key in history and len(history[key]) > 0:
                self.epochs = len(history[key])
                break
        
    def analyze_components(self) -> Dict[str, Dict]:
        """
        تحليل كل مكون من مكونات Loss لتحديد المشكلة.
        
        Returns:
            Dictionary containing analysis results for each component
        """
        analysis = {}
        
        # تحليل كل مكون
        components = ['ae_loss', 'som_loss', 'ce_loss']
        val_total = self.history.get('val_loss', [])
        
        for component in components:
            train_values = self.history.get(component, [])
            if not train_values or len(train_values) == 0:
                continue
                
            # حساب الاتجاهات (Trends)
            train_trend = self._calculate_trend(train_values)
            val_trend = self._calculate_trend(val_total) if val_total else None
            
            # حساب الفجوة (Gap)
            if val_trend is not None and len(train_values) == len(val_total):
                # تقدير الفجوة بناءً على الاتجاهات
                train_final = np.mean(train_values[-5:]) if len(train_values) >= 5 else train_values[-1]
                val_final = np.mean(val_total[-5:]) if len(val_total) >= 5 else val_total[-1]
                gap = val_final - train_final if train_final > 0 else 0
            else:
                gap = None
            
            # تحديد المشكلة
            problem_type = self._identify_problem(train_trend, val_trend, gap)
            
            # حساب معدل التحسن/التدهور
            train_improvement = self._calculate_improvement_rate(train_values)
            
            analysis[component] = {
                'train_trend': train_trend,
                'val_trend': val_trend,
                'gap': gap,
                'problem_type': problem_type,
                'train_improvement_rate': train_improvement,
                'final_train_value': train_values[-1] if train_values else None,
                'is_problematic': problem_type in ['overfitting', 'underfitting', 'diverging']
            }
        
        # تحديد المكون الأكثر مشكلة
        if analysis:
            problematic_components = {k: v for k, v in analysis.items() if v['is_problematic']}
            if problematic_components:
                # ترتيب حسب severity
                sorted_problems = sorted(
                    problematic_components.items(),
                    key=lambda x: abs(x[1]['gap']) if x[1]['gap'] else 0,
                    reverse=True
                )
                analysis['_most_problematic'] = sorted_problems[0][0]
                analysis['_problem_rank'] = {k: i+1 for i, (k, _) in enumerate(sorted_problems)}
        
        return analysis
    
    def _calculate_trend(self, values: List[float]) -> str:
        """Calculate trend: 'decreasing', 'increasing', 'stable'"""
        if len(values) < 2:
            return 'stable'
        
        # استخدام آخر 10 نقاط أو كل النقاط
        recent_values = values[-10:] if len(values) >= 10 else values
        first_half = np.mean(recent_values[:len(recent_values)//2])
        second_half = np.mean(recent_values[len(recent_values)//2:])
        
        if second_half < first_half * 0.95:  # تحسن أكثر من 5%
            return 'decreasing'
        elif second_half > first_half * 1.05:  # تدهور أكثر من 5%
            return 'increasing'
        else:
            return 'stable'
    
    def _calculate_improvement_rate(self, values: List[float]) -> float:
        """Calculate improvement rate (negative means improvement)"""
        if len(values) < 2:
            return 0.0
        initial = np.mean(values[:3]) if len(values) >= 3 else values[0]
        final = np.mean(values[-3:]) if len(values) >= 3 else values[-1]
        return (final - initial) / initial if initial > 0 else 0.0
    
    def _identify_problem(self, train_trend: str, val_trend: Optional[str], 
                         gap: Optional[float]) -> str:
        """Identify problem type"""
        if val_trend is None:
            return 'unknown'
        
        # إذا كان train_loss ينخفض و val_loss يزيد = overfitting
        if train_trend == 'decreasing' and val_trend == 'increasing':
            return 'overfitting'
        
        # إذا كان train_loss ينخفض ببطء و val_loss ثابت = overfitting
        if train_trend == 'decreasing' and val_trend == 'stable':
            return 'overfitting'
        
        # إذا كان gap كبير جداً = overfitting
        if gap is not None and gap > 0.5:  # threshold قابل للتعديل
            return 'overfitting'
        
        # إذا كان كلاهما يزيد = diverging
        if train_trend == 'increasing' and val_trend == 'increasing':
            return 'diverging'
        
        # إذا كان train_loss عالي و val_loss أيضاً = underfitting
        if train_trend == 'stable' and val_trend == 'stable':
            # نحتاج لمعرفة القيم الفعلية
            return 'possible_underfitting'
        
        return 'normal'
    
    def plot_component_analysis(self, save_path: Optional[str] = None, 
                               figsize: tuple = (15, 10)):
        """
        رسم تحليل مفصل لكل مكون.
        
        Args:
            save_path: Path to save the plot
            figsize: Figure size
        """
        fig, axes = plt.subplots(2, 2, figsize=figsize)
        fig.suptitle('Loss Components Analysis - تحليل مكونات Loss', fontsize=16, fontweight='bold')
        
        components = ['ae_loss', 'som_loss', 'ce_loss']
        val_loss = self.history.get('val_loss', [])
        
        # حساب عدد الـ epochs من البيانات المتاحة
        max_len = self.epochs
        if val_loss and len(val_loss) > max_len:
            max_len = len(val_loss)
        for comp in components:
            comp_values = self.history.get(comp, [])
            if comp_values and len(comp_values) > max_len:
                max_len = len(comp_values)
        
        if max_len == 0:
            raise ValueError("No valid loss data found in history. Please check that history contains at least one loss component.")
        
        epochs = range(1, max_len + 1)
        
        # Plot 1: جميع المكونات مع val_loss
        ax1 = axes[0, 0]
        for comp in components:
            train_values = self.history.get(comp, [])
            if train_values:
                ax1.plot(epochs, train_values, label=f'Train {comp}', linewidth=2, alpha=0.8)
        
        if val_loss:
            ax1.plot(epochs, val_loss, label='Validation Loss (Total)', 
                    linewidth=2, linestyle='--', color='red', alpha=0.8)
        
        ax1.set_xlabel('Epoch', fontsize=12)
        ax1.set_ylabel('Loss Value', fontsize=12)
        ax1.set_title('All Components Comparison', fontsize=14, fontweight='bold')
        ax1.legend(loc='best')
        ax1.grid(True, alpha=0.3)
        
        # Plot 2: AE Loss مع val_loss
        ax2 = axes[0, 1]
        ae_loss = self.history.get('ae_loss', [])
        if ae_loss:
            ax2.plot(epochs, ae_loss, label='Train AE Loss', linewidth=2, color='blue')
            if val_loss:
                # تقدير مساهمة AE في val_loss (نسبة تقريبية)
                lambda_ae = 0.2  # من config - يمكن تمريرها كـ parameter
                estimated_ae_val = [v * lambda_ae for v in ae_loss]  # تقدير تقريبي
                ax2.plot(epochs, estimated_ae_val, label='Estimated AE in Val Loss', 
                        linewidth=2, linestyle='--', color='blue', alpha=0.6)
        
        if val_loss:
            ax2.plot(epochs, val_loss, label='Total Val Loss', 
                    linewidth=2, linestyle=':', color='red', alpha=0.8)
        
        ax2.set_xlabel('Epoch', fontsize=12)
        ax2.set_ylabel('Loss Value', fontsize=12)
        ax2.set_title('AutoEncoder Loss Analysis', fontsize=14, fontweight='bold')
        ax2.legend(loc='best')
        ax2.grid(True, alpha=0.3)
        
        # Plot 3: CE Loss (Classification) مع val_loss
        ax3 = axes[1, 0]
        ce_loss = self.history.get('ce_loss', [])
        if ce_loss:
            ax3.plot(epochs, ce_loss, label='Train CE Loss', linewidth=2, color='green')
            if val_loss:
                # تقدير مساهمة CE في val_loss
                lambda_ce = 1.0  # من config
                estimated_ce_val = [v * lambda_ce for v in ce_loss]
                ax3.plot(epochs, estimated_ce_val, label='Estimated CE in Val Loss', 
                        linewidth=2, linestyle='--', color='green', alpha=0.6)
        
        if val_loss:
            ax3.plot(epochs, val_loss, label='Total Val Loss', 
                    linewidth=2, linestyle=':', color='red', alpha=0.8)
        
        ax3.set_xlabel('Epoch', fontsize=12)
        ax3.set_ylabel('Loss Value', fontsize=12)
        ax3.set_title('Classification (CE) Loss Analysis', fontsize=14, fontweight='bold')
        ax3.legend(loc='best')
        ax3.grid(True, alpha=0.3)
        
        # Plot 4: SOM Loss مع val_loss
        ax4 = axes[1, 1]
        som_loss = self.history.get('som_loss', [])
        if som_loss:
            ax4.plot(epochs, som_loss, label='Train SOM Loss', linewidth=2, color='orange')
            if val_loss:
                # تقدير مساهمة SOM في val_loss
                lambda_som = 0.3  # من config
                estimated_som_val = [v * lambda_som for v in som_loss]
                ax4.plot(epochs, estimated_som_val, label='Estimated SOM in Val Loss', 
                        linewidth=2, linestyle='--', color='orange', alpha=0.6)
        
        if val_loss:
            ax4.plot(epochs, val_loss, label='Total Val Loss', 
                    linewidth=2, linestyle=':', color='red', alpha=0.8)
        
        ax4.set_xlabel('Epoch', fontsize=12)
        ax4.set_ylabel('Loss Value', fontsize=12)
        ax4.set_title('SOM Loss Analysis', fontsize=14, fontweight='bold')
        ax4.legend(loc='best')
        ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            os.makedirs(os.path.dirname(save_path) if os.path.dirname(save_path) else '.', exist_ok=True)
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            logger.info(f"Plot saved to: {save_path}")
        
        return fig
    
    def print_analysis_report(self):
        """Print detailed analysis report"""
        analysis = self.analyze_components()
        
        logger.info("="*80)
        logger.info("Loss Components Analysis Report")
        logger.info("="*80)
        
        components = ['ae_loss', 'som_loss', 'ce_loss']
        val_loss = self.history.get('val_loss', [])
        
        # General information
        logger.info(f"Number of Epochs: {self.epochs}")
        if val_loss:
            final_train_loss = self.history.get('total_loss', [])[-1] if self.history.get('total_loss') else None
            final_val_loss = val_loss[-1]
            gap = final_val_loss - final_train_loss if final_train_loss else None
            if final_train_loss:
                logger.info(f"Final Train Loss: {final_train_loss:.4f}")
            logger.info(f"Final Val Loss: {final_val_loss:.4f}")
            if gap:
                overfitting_warning = "(Overfitting!)" if gap > 0.5 else ""
                logger.info(f"Gap (Val - Train): {gap:.4f} {overfitting_warning}")
        
        # Analyze each component
        for comp in components:
            if comp not in analysis:
                continue
            
            comp_analysis = analysis[comp]
            train_values = self.history.get(comp, [])
            
            logger.info("-"*80)
            logger.info(f"Analysis of {comp.upper()}:")
            logger.info("-"*80)
            
            if train_values:
                initial = train_values[0]
                final = train_values[-1]
                improvement = ((initial - final) / initial * 100) if initial > 0 else 0
                
                logger.info(f"  Initial value: {initial:.4f}")
                logger.info(f"  Final value: {final:.4f}")
                logger.info(f"  Improvement rate: {improvement:.2f}%")
                logger.info(f"  Training trend: {comp_analysis['train_trend']}")
                
                if comp_analysis['val_trend']:
                    logger.info(f"  Validation trend: {comp_analysis['val_trend']}")
                
                if comp_analysis['gap'] is not None:
                    logger.info(f"  Estimated gap: {comp_analysis['gap']:.4f}")
                
                logger.info(f"  Problem type: {comp_analysis['problem_type']}")
                
                if comp_analysis['is_problematic']:
                    logger.warning(f"  This component is causing problems!")
        
        # Identify most problematic component
        if '_most_problematic' in analysis:
            most_problematic = analysis['_most_problematic']
            logger.info("="*80)
            logger.info(f"Most Problematic Component: {most_problematic.upper()}")
            logger.info("="*80)
            
            # Recommendations
            logger.info("Recommendations:")
            if most_problematic == 'ce_loss':
                logger.info("  • Increase Dropout in DBN")
                logger.info("  • Increase Weight Decay")
                logger.info("  • Decrease Learning Rate")
                logger.info("  • Increase Regularization")
            elif most_problematic == 'ae_loss':
                logger.info("  • Increase Dropout in AutoEncoder")
                logger.info("  • Decrease lambda_ae (AE loss weight)")
                logger.info("  • Increase L2 penalty in AutoEncoder")
                logger.info("  • Decrease AutoEncoder complexity (latent_dim)")
            elif most_problematic == 'som_loss':
                logger.info("  • Decrease lambda_som (SOM loss weight)")
                logger.info("  • Decrease SOM map size")
                logger.info("  • Improve SOM learning rate")
        
        logger.info("="*80)

