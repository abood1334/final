

import torch
import torch.nn as nn
from torch.cuda.amp import autocast, GradScaler
import torch.optim as optim
import numpy as np
from torch.utils.data import DataLoader, TensorDataset
import logging
from typing import Dict, Optional, Tuple, Union, List, Any
from tqdm import tqdm
import os
import glob
import copy
from datetime import datetime

from .interfaces import IComponent, IFeatureExtractor
from .config_validator import ConfigValidator
from .component_factory import ComponentFactory, PipelineBuilder
from .loss_strategy import (
    CompositeLossStrategy, 
    ReconstructionLossStrategy,
    ClusteringLossStrategy, 
    ClassificationLossStrategy
)

from src.utils.common import setup_logger
from src.constants import BEST_MODEL_NAME, DEFAULT_DEVICE

logger = setup_logger(__name__)


class HybridModel(nn.Module):
    """
    نموذج هجين محسن يجمع بين SOM، AutoEncoder، Attention، و DBN.
    
    الميزات:
    1. فصل المسؤوليات باستخدام Factory Pattern
    2. إدارة الذاكرة باستخدام Gradient Accumulation و Mixed Precision
    3. تحقق شامل من الإعدادات والبيانات
    4. نظام تسجيل متكامل
    5. معالجة محسنة للأخطاء
    """
    
    def __init__(self, config: Dict[str, Any], input_dim: int, num_classes: int, 
                 save_dir: Optional[str] = None, dataset: Optional[str] = None, 
                 model_type: Optional[str] = None):
        """
        تهيئة النموذج الهجين.
        
        Args:
            config: إعدادات النموذج
            input_dim: بعد بيانات الإدخال
            num_classes: عدد الفئات في التصنيف
            save_dir: مسار الحفظ المخصص (اختياري)
            dataset: اسم مجموعة البيانات (لإنشاء المسار تلقائياً)
            model_type: نوع النموذج "binary" أو "multi-class" (لإنشاء المسار تلقائياً)
        
        Raises:
            ValueError: إذا كانت الإعدادات غير صحيحة
        """
        super(HybridModel, self).__init__()
        
        # إعداد التسجيل
        self._setup_logging()
        
        # Store original config for accessing detection/anomaly config later
        original_config = copy.deepcopy(config)
        
        # دعم كلا الشكلين: config من config.yaml (hybrid_model) أو config مباشر
        # إذا كان config يحتوي على "hybrid_model"، استخدمه
        if "hybrid_model" in config:
            config = copy.deepcopy(config["hybrid_model"])
            logger.info("📋 Using config from 'hybrid_model' section in config.yaml")
            # Store root config for anomaly detection access
            self._root_config = original_config
        else:
            # Use deep copy to avoid modifying original config
            config = copy.deepcopy(config)
            self._root_config = original_config
        
        # تحويل map_size من list إلى tuple إذا لزم الأمر (YAML يقرأه كـ list)
        if "model" in config and "som" in config["model"]:
            if "map_size" in config["model"]["som"]:
                map_size = config["model"]["som"]["map_size"]
                if isinstance(map_size, list):
                    config["model"]["som"]["map_size"] = tuple(map_size)
                    logger.debug(f"Converted map_size from list to tuple: {config['model']['som']['map_size']}")
        
        # إضافة input_dim للمكونات التي تحتاجه
        for component_name in ["som", "autoencoder", "attention"]:
            if component_name in config["model"]:
                config["model"][component_name]["input_dim"] = input_dim
        
        # إضافة input_dim و num_classes لـ DBN
        # input_dim لـ DBN هو latent_dim من AutoEncoder
        if "dbn" in config["model"] and "autoencoder" in config["model"]:
            latent_dim = config["model"]["autoencoder"].get("latent_dim")
            if latent_dim is not None:
                config["model"]["dbn"]["input_dim"] = latent_dim
            config["model"]["dbn"]["num_classes"] = num_classes
        
        # Validate configuration
        logger.info("🔍 Validating configuration...")
        self.config_validator = ConfigValidator()
        is_valid, error_msg = self.config_validator.validate(config)
        
        if not is_valid:
            logger.error(f"❌ Invalid configuration: {error_msg}")
            raise ValueError(f"Invalid configuration: {error_msg}")
        
        # Clean configuration
        self.config = self.config_validator.sanitize(config)
        self.input_dim = input_dim
        self.num_classes = num_classes
        
        # Setup save path
        self.save_dir = self._setup_save_dir(save_dir, dataset, model_type)
        
        # Initialize components
        self.components = {}
        self.component_order = []
        self._init_components()
        
        # Setup loss strategy
        self.loss_strategy = CompositeLossStrategy()
        self._setup_loss_strategies()
        
        # Setup gradient scaler for mixed precision
        self.scaler = GradScaler(enabled=self.config["training"].get("mixed_precision", False))
        
        # Setup optimization
        self.gradient_accumulation_steps = self.config["training"].get("gradient_accumulation_steps", 1)
        self.current_step = 0
        
        logger.info("✅ Hybrid model initialized successfully")
    
    def _setup_logging(self):
        """إعداد نظام التسجيل"""
        # Logging is now handled by setup_logger in common utilities
        # This method kept for backward compatibility but is no longer needed
        pass
    
    def _setup_save_dir(self, save_dir: Optional[str], dataset: Optional[str], 
                        model_type: Optional[str]) -> Optional[str]:
        """
        إعداد مسار الحفظ بناءً على الإعدادات أو المعاملات الممررة.
        
        Args:
            save_dir: مسار الحفظ المخصص (إذا كان None، سيتم بناءه تلقائياً)
            dataset: اسم مجموعة البيانات
            model_type: نوع النموذج ("binary" أو "multi-class")
        
        Returns:
            str: مسار الحفظ النهائي أو None
        """
        # إذا تم تمرير save_dir مباشرة، استخدمه
        if save_dir:
            os.makedirs(save_dir, exist_ok=True)
            logger.info(f"📁 Using custom save directory: {save_dir}")
            return save_dir
        
        # محاولة بناء المسار من الإعدادات
        save_config = self.config.get("save", {})
        auto_create = save_config.get("auto_create_path", True)
        
        if not auto_create:
            logger.info("📁 Auto-create path disabled, no save directory set")
            return None
        
        # الحصول على base_dir من الإعدادات
        base_dir = save_config.get("base_dir", "Results")
        
        # الحصول على dataset و model_type من المعاملات أو الإعدادات
        dataset = dataset or save_config.get("dataset")
        model_type = model_type or save_config.get("model_type")
        
        # إذا لم يتم تحديد dataset أو model_type، لا ننشئ مسار
        if not dataset or not model_type:
            logger.info("📁 Dataset or model_type not specified, no save directory set")
            return None
        
        # بناء المسار: Results/{dataset}/{model_type}/
        save_path = os.path.join(base_dir, dataset, model_type)
        os.makedirs(save_path, exist_ok=True)
        
        logger.info(f"📁 Auto-created save directory: {save_path}")
        return save_path
    
    def _init_components(self):
        """تهيئة مكونات النموذج باستخدام المصنع"""
        logger.info("🏭 Initializing model components...")
        
        try:
            builder = PipelineBuilder()
            
            # Helper function to add component with common pattern
            def add_component_with_config(
                name: str,
                component_type: str,
                input_dim: int,
                extra_config: Optional[Dict] = None,
                remove_params: Optional[list] = None
            ):
                """Helper to eliminate repeated component initialization pattern"""
                config = self.config["model"][component_type].copy()
                config["input_dim"] = input_dim
                if extra_config:
                    config.update(extra_config)
                if remove_params:
                    for param in remove_params:
                        config.pop(param, None)
                builder.add_component(name, component_type, config)
            
            # إضافة مكون AutoEncoder (أولاً)
            add_component_with_config("autoencoder", "autoencoder", self.input_dim)
            ae_config = self.config["model"]["autoencoder"]
            latent_dim = ae_config["latent_dim"]
            
            # إضافة مكون SOM (بعد AutoEncoder - يعمل على latent features)
            add_component_with_config(
                "som", "som", latent_dim,
                remove_params=["num_iterations", "max_epochs", "loss_weights"]
            )
            
            # إضافة مكون Attention (بعد SOM - يعمل على latent features)
            add_component_with_config(
                "attention", "attention", latent_dim,
                remove_params=["num_heads"]
            )
            
            # إضافة مكون DBN (آخراً - يعمل على attended features)
            add_component_with_config(
                "dbn", "dbn", latent_dim,
                extra_config={"num_classes": self.num_classes}
            )
            
            # بناء خط الإنتاج بالترتيب الجديد: autoencoder → som → attention → dbn
            pipeline = builder.set_component_order(["autoencoder", "som", "attention", "dbn"]).build()
            
            # تسجيل المكونات كـ submodules حتى يتم نقلها تلقائياً إلى الجهاز
            self.components = {}
            for name, component in pipeline["components"].items():
                self.add_module(name, component)
                self.components[name] = component
            
            self.component_order = pipeline["order"]
            
            logger.info(f"✅ Components initialized: {list(self.components.keys())}")
            
        except Exception as e:
            logger.error(f"❌ Failed to initialize components: {e}")
            raise
    
    def _setup_loss_strategies(self):
        """إعداد استراتيجيات الخسارة"""
        logger.info("⚙️ Setting up loss strategies...")
        
        # Extract repeated pattern: get weight, create strategy, add to loss_strategy
        training_config = self.config["training"]
        
        # استراتيجية إعادة البناء
        rec_strategy = ReconstructionLossStrategy(
            weight=training_config.get("reconstruction_weight", 0.33)
        )
        self.loss_strategy.add_strategy("reconstruction", rec_strategy)
        
        # استراتيجية التجميع (مع معاملات إضافية)
        som_loss_weights = self.config["model"]["som"].get("loss_weights", {"alpha": 0.7, "beta": 0.3})
        clus_strategy = ClusteringLossStrategy(
            weight=training_config.get("clustering_weight", 0.33),
            alpha=som_loss_weights.get("alpha", 0.7),
            beta=som_loss_weights.get("beta", 0.3)
        )
        self.loss_strategy.add_strategy("clustering", clus_strategy)
        
        # استراتيجية التصنيف
        class_strategy = ClassificationLossStrategy(
            weight=training_config.get("classification_weight", 0.34)
        )
        self.loss_strategy.add_strategy("classification", class_strategy)
        
        logger.info("✅ Loss strategies setup completed")
    
    def compute_class_weights(self, y_train: Union[np.ndarray, torch.Tensor]) -> torch.Tensor:
        """
        حساب أوزان الفئات لمعالجة عدم التوازن.
        
        Args:
            y_train: بيانات التدريب
        
        Returns:
            Tensor: أوزان الفئات
        """
        from sklearn.utils.class_weight import compute_class_weight
        
        logger.info("📊 Computing class weights...")
        
        try:
            if isinstance(y_train, torch.Tensor):
                y_np = y_train.detach().cpu().numpy()
            else:
                y_np = np.asarray(y_train)
            
            # التحقق من صحة البيانات
            if len(y_np) == 0:
                logger.warning("Empty training labels, using uniform weights")
                return torch.ones(self.num_classes, dtype=torch.float32)
            
            classes = np.unique(y_np)
            
            # التحقق من أن جميع الفئات موجودة
            if len(classes) < self.num_classes:
                logger.warning(f"Only {len(classes)} classes found in training data, expected {self.num_classes}")
            
            # حساب الأوزان
            weights = compute_class_weight(class_weight="balanced", classes=classes, y=y_np)
            
            weight_tensor = torch.ones(self.num_classes, dtype=torch.float32)
            for cls, w in zip(classes, weights):
                if 0 <= int(cls) < self.num_classes:
                    weight_tensor[int(cls)] = float(w)
                else:
                    logger.warning(f"Class {cls} out of range [0, {self.num_classes-1}]")
            
            # تحديث استراتيجية التصنيف
            for name, strategy in self.loss_strategy.strategies:
                if name == "classification":
                    strategy.class_weights = weight_tensor
            
            logger.info(f"✅ Class weights computed: {dict(zip(classes.tolist(), weights.tolist()))}")
            return weight_tensor
            
        except Exception as e:
            logger.error(f"❌ Failed to compute class weights: {e}")
            return torch.ones(self.num_classes, dtype=torch.float32)
    
    def forward(self, x: torch.Tensor) -> Tuple[torch.Tensor, ...]:
        """
        تمرير البيانات للأمام عبر جميع المكونات.
        
        Args:
            x: بيانات الإدخال
        
        Returns:
            Tuple: مخرجات جميع المكونات
        """
        # التحقق من صحة الإدخال
        self._validate_input(x)
        
        intermediate_outputs = {}
        current_output = x
        
        try:
            # Use component processor to eliminate if/elif chain
            from src.utils.component_processor import create_hybrid_model_processor
            
            processor = create_hybrid_model_processor()
            intermediate_outputs = processor.process_pipeline(
                self.components,
                self.component_order,
                current_output
            )
            
            # تجميع النتائج
            return self._pack_outputs(intermediate_outputs)
            
        except Exception as e:
            logger.error(f"❌ Forward pass failed: {e}")
            raise
    
    def _validate_input(self, x: torch.Tensor):
        """التحقق من صحة بيانات الإدخال"""
        from src.utils.validation_helpers import validate_tensor_input
        validate_tensor_input(x, expected_dim=self.input_dim, logger_instance=logger)
    
    def _pack_outputs(self, intermediate_outputs: Dict) -> Tuple:
        """تغليف المخرجات الوسيطة في tuple منظم"""
        from src.utils.component_processor import pack_hybrid_model_outputs
        return pack_hybrid_model_outputs(intermediate_outputs)
    
    def train_step(self, 
                  x: torch.Tensor, 
                  y: torch.Tensor, 
                  optimizer: optim.Optimizer,
                  device: str,
                  epoch: int,
                  max_epochs: int) -> Tuple[Dict[str, float], torch.Tensor]:
        """
        خطوة تدريب واحدة مع دعم gradient accumulation و mixed precision.
        
        Args:
            x: بيانات التدريب
            y: التسميات
            optimizer: محسن الأوزان
            device: الجهاز (cpu/cuda)
            epoch: العصر الحالي
            max_epochs: العدد الكلي للعصور
        
        Returns:
            Tuple: الخسائر والمخرجات
        """
        self.train()
        
        losses = {}
        output = None
        
        try:
            with autocast(enabled=self.config["training"].get("mixed_precision", False)):
                # تمرير البيانات للأمام
                forward_result = self.forward(x)
                dbn_output, attended_features, _, reconstructed_x, ae_features, som_features, _ = forward_result
                
                # حساب الخسارة
                total_loss, loss_details = self.loss_strategy.compute_total_loss(
                    predictions=dbn_output,
                    targets=y,
                    original_input=x,
                    reconstructed_input=reconstructed_x,
                    som_features=som_features
                )
                
                # تطبيع الخسارة لـ gradient accumulation
                total_loss = total_loss / self.gradient_accumulation_steps
            
            # حساب التدرجات
            self.scaler.scale(total_loss).backward()
            
            losses = loss_details
            output = dbn_output
            
            # تحديث الأوزان إذا وصلنا إلى عدد خطوات التراكم
            self.current_step += 1
            if self.current_step % self.gradient_accumulation_steps == 0:
                # Check for overflow before updating (mixed precision training)
                if self.scaler.get_scale() != self.scaler.get_scale():
                    # NaN check: if scale is NaN, overflow occurred
                    logger.warning("Gradient overflow detected, skipping update")
                    optimizer.zero_grad()
                    # Return zeros to avoid breaking training loop
                    return {k: 0.0 for k in loss_details}, output
                
                # Unscale gradients for clipping (if needed)
                self.scaler.unscale_(optimizer)
                # Optional: Gradient clipping
                torch.nn.utils.clip_grad_norm_(self.parameters(), max_norm=1.0)
                
                self.scaler.step(optimizer)
                self.scaler.update()
                optimizer.zero_grad()
            
            # تحديث أوزان استراتيجيات الخسارة
            self.loss_strategy.update_strategy_weights(epoch, max_epochs)
            
            return losses, output
            
        except Exception as e:
            logger.error(f"❌ Training step failed: {e}")
            # تنظيف التدرجات في حالة الخطأ
            optimizer.zero_grad()
            raise
    
    def fit(self, 
           X_train: np.ndarray, 
           y_train: np.ndarray,
           X_val: Optional[np.ndarray] = None,
           y_val: Optional[np.ndarray] = None,
           verbose: bool = True,
           device: str = "cpu") -> Dict[str, list]:
        """
        Train the model with validation and early stopping support.
        
        Args:
            X_train: Training data
            y_train: Training labels
            X_val: Validation data (optional)
            y_val: Validation labels (optional)
            verbose: Show progress
            device: Device (cpu/cuda)
        
        Returns:
            Dict: Training history
        """
        logger.info("Starting model training...")
        
        # Prepare training environment
        train_loader, val_loader, optimizer, scheduler, early_stopping, history = \
            self._prepare_training_environment(X_train, y_train, X_val, y_val, device)
        
        # Run training loop
        best_val_loss = self._run_training_loop(
            train_loader, val_loader, optimizer, scheduler, early_stopping,
            history, verbose, device
        )
        
        logger.info("Training completed successfully")
        self.training_history = history
        
        return history
    
    def _prepare_training_environment(
        self,
        X_train: np.ndarray,
        y_train: np.ndarray,
        X_val: Optional[np.ndarray],
        y_val: Optional[np.ndarray],
        device: str
    ) -> tuple:
        """
        Prepare all components needed for training.
        
        Returns:
            Tuple of (train_loader, val_loader, optimizer, scheduler, early_stopping, history)
        """
        # Validate training data
        self._validate_training_data(X_train, y_train, X_val, y_val)
        
        # Compute class weights
        self.compute_class_weights(y_train)
        
        # Move model to device
        self.to(device)
        
        # Prepare data loaders
        train_loader, val_loader = self._prepare_data_loaders(
            X_train, y_train, X_val, y_val, device
        )
        
        # Setup optimizer and scheduler
        optimizer, scheduler = self._setup_optimizer_and_scheduler()
        
        # Setup early stopping
        early_stopping = self._setup_early_stopping()
        
        # Initialize history
        history = self._initialize_history()
        
        return train_loader, val_loader, optimizer, scheduler, early_stopping, history
    
    def _run_training_loop(
        self,
        train_loader: DataLoader,
        val_loader: DataLoader,
        optimizer: optim.Optimizer,
        scheduler: Optional[optim.lr_scheduler._LRScheduler],
        early_stopping: Any,
        history: Dict[str, list],
        verbose: bool,
        device: str
    ) -> float:
        """
        Run the main training loop.
        
        Returns:
            Best validation loss achieved
        """
        
        best_val_loss = float('inf')
        max_epochs = self.config["training"]["max_epochs"]
        
        epoch_pbar = tqdm(range(max_epochs), desc="Training", disable=not verbose)
        
        for epoch in epoch_pbar:
            # Train epoch
            train_losses, train_accuracy = self._train_epoch(
                train_loader, optimizer, device, epoch, max_epochs
            )
            
            # Validate epoch
            val_loss, val_accuracy = self._validate_epoch(
                val_loader, device, scheduler, epoch, max_epochs
            )
            
            # Update learning rate scheduler
            self._update_scheduler(scheduler, val_loss)
            
            # Update early stopping
            early_stopping(val_loss)
            if early_stopping.early_stop:
                logger.info(f"Early stopping at epoch {epoch + 1}")
                break
            
            # Save best model
            if val_loss < best_val_loss:
                best_val_loss = val_loss
                self.save_model(model_name=BEST_MODEL_NAME)
            
            # Update training history
            self._update_history(history, train_losses, train_accuracy, val_loss, val_accuracy)
            
            # Update progress bar
            if verbose:
                self._update_progress_bar(
                    epoch_pbar, train_losses, train_accuracy, val_loss, val_accuracy
                )
        
        return best_val_loss
    
    def _update_scheduler(
        self,
        scheduler: Optional[optim.lr_scheduler._LRScheduler],
        val_loss: float
    ) -> None:
        """Update learning rate scheduler."""
        if scheduler:
            if isinstance(scheduler, optim.lr_scheduler.ReduceLROnPlateau):
                scheduler.step(val_loss)
            else:
                scheduler.step()
    
    def _update_progress_bar(
        self,
        pbar: tqdm,
        train_losses: Dict[str, float],
        train_accuracy: float,
        val_loss: float,
        val_accuracy: float
    ) -> None:
        """Update training progress bar."""
        pbar.set_postfix({
            'loss': f'{train_losses.get("total_loss", 0):.4f}',
            'acc': f'{train_accuracy:.4f}',
            'val_loss': f'{val_loss:.4f}',
            'val_acc': f'{val_accuracy:.4f}'
        })
    
    def _validate_training_data(self, X_train, y_train, X_val, y_val):
        """Validate training data"""
        if X_train is None or len(X_train) == 0:
            raise ValueError("Training data cannot be empty")
        
        if y_train is None or len(y_train) == 0:
            raise ValueError("Training labels cannot be empty")
        
        if len(X_train) != len(y_train):
            raise ValueError(f"Training data and labels length mismatch: "
                           f"{len(X_train)} != {len(y_train)}")
        
        if X_val is not None and y_val is not None:
            if len(X_val) != len(y_val):
                raise ValueError(f"Validation data and labels length mismatch: "
                               f"{len(X_val)} != {len(y_val)}")
    
    def _prepare_data_loaders(self, X_train, y_train, X_val, y_val, device):
        """Prepare DataLoaders with optimized memory management"""
        batch_size = self.config["training"]["batch_size"]
        
        # إنشاء TensorDatasets
        train_dataset = TensorDataset(
            torch.tensor(X_train, dtype=torch.float32),
            torch.tensor(y_train, dtype=torch.long)
        )
        
        # إنشاء DataLoader مع prefetching لتحسين الأداء
        train_loader = DataLoader(
            train_dataset,
            batch_size=batch_size,
            shuffle=True,
            pin_memory=device == "cuda",
            num_workers=2 if device == "cuda" else 0
        )
        
        val_loader = None
        if X_val is not None and y_val is not None:
            val_dataset = TensorDataset(
                torch.tensor(X_val, dtype=torch.float32),
                torch.tensor(y_val, dtype=torch.long)
            )
            val_loader = DataLoader(
                val_dataset,
                batch_size=batch_size,
                shuffle=False,
                pin_memory=device == "cuda",
                num_workers=2 if device == "cuda" else 0
            )
        
        logger.info(f"✅ Data loaders prepared: "
                   f"train batches={len(train_loader)}, "
                   f"val batches={len(val_loader) if val_loader else 0}")
        
        return train_loader, val_loader
    
    def _setup_optimizer_and_scheduler(self):
        """إعداد المحسن وجدولة معدل التعلم"""
        training_config = self.config["training"]
        
        # جمع معاملات جميع المكونات
        params = []
        for component in self.components.values():
            if hasattr(component, 'parameters'):
                params.extend(component.parameters())
        
        # إنشاء المحسن
        optimizer = optim.AdamW(
            params,
            lr=training_config["learning_rate"],
            weight_decay=training_config["weight_decay"]
        )
        
        # جدولة معدل التعلم
        scheduler_config = training_config.get("learning_rate_scheduler", {"type": "none"})
        scheduler = None
        
        if scheduler_config["type"] == "cosine":
            scheduler = optim.lr_scheduler.CosineAnnealingLR(
                optimizer,
                T_max=training_config["max_epochs"]
            )
        elif scheduler_config["type"] == "reduce_on_plateau":
            scheduler = optim.lr_scheduler.ReduceLROnPlateau(
                optimizer,
                mode='min',
                patience=scheduler_config.get("patience", 10),
                factor=scheduler_config.get("factor", 0.5)
            )
        
        return optimizer, scheduler
    
    def _setup_early_stopping(self):
        """إعداد الوقف المبكر"""
        early_stopping_config = self.config["training"].get("early_stopping", {})
        
        class EarlyStopping:
            def __init__(self, patience=10, min_delta=0.001):
                self.patience = patience
                self.min_delta = min_delta
                self.counter = 0
                self.best_loss = float('inf')
                self.early_stop = False
            
            def __call__(self, val_loss):
                if val_loss < self.best_loss - self.min_delta:
                    self.best_loss = val_loss
                    self.counter = 0
                else:
                    self.counter += 1
                    if self.counter >= self.patience:
                        self.early_stop = True
        
        return EarlyStopping(
            patience=early_stopping_config.get("patience", 10),
            min_delta=early_stopping_config.get("min_delta", 0.001)
        )
    
    def _initialize_history(self):
        """تهيئة سجل التدريب"""
        return {
            "train_loss": [],
            "train_accuracy": [],
            "val_loss": [],
            "val_accuracy": [],
            "learning_rate": [],
            "component_losses": {
                name: [] for name in self.loss_strategy.get_strategy_names()
            }
        }
    
    def _train_epoch(self, train_loader, optimizer, device, epoch, max_epochs):
        """تدريب عصر واحد"""
        self.train()
        
        # Reset step counter at the beginning of each epoch to prevent accumulation across epochs
        self.current_step = 0
        
        epoch_losses = {"total_loss": 0.0}
        correct = 0
        total = 0
        
        for batch_idx, (x, y) in enumerate(train_loader):
            x, y = x.to(device), y.to(device)
            
            # خطوة التدريب
            losses, output = self.train_step(x, y, optimizer, device, epoch, max_epochs)
            
            # جمع الإحصائيات
            for key, value in losses.items():
                if key not in epoch_losses:
                    epoch_losses[key] = 0.0
                epoch_losses[key] += value
            
            # حساب الدقة
            with torch.no_grad():
                _, predicted = torch.max(output.data, 1)
                total += y.size(0)
                correct += (predicted == y).sum().item()
        
        # حساب المتوسطات
        num_batches = len(train_loader)
        for key in epoch_losses:
            epoch_losses[key] /= num_batches
        
        accuracy = correct / total if total > 0 else 0.0
        
        return epoch_losses, accuracy
    
    def _validate_epoch(self, val_loader, device, scheduler, epoch, max_epochs):
        """تقييم العصر على بيانات التحقق"""
        if val_loader is None:
            return 0.0, 0.0
        
        self.eval()
        val_loss = 0.0
        val_correct = 0
        val_total = 0
        
        with torch.no_grad():
            for x, y in val_loader:
                x, y = x.to(device), y.to(device)
                
                # تمرير البيانات للأمام
                forward_result = self.forward(x)
                dbn_output, _, _, reconstructed_x, _, som_features, _ = forward_result
                
                # حساب الخسارة
                total_loss, _ = self.loss_strategy.compute_total_loss(
                    predictions=dbn_output,
                    targets=y,
                    original_input=x,
                    reconstructed_input=reconstructed_x,
                    som_features=som_features
                )
                
                val_loss += total_loss.item()
                
                # حساب الدقة
                _, predicted = torch.max(dbn_output.data, 1)
                val_total += y.size(0)
                val_correct += (predicted == y).sum().item()
        
        val_loss /= len(val_loader)
        val_accuracy = val_correct / val_total if val_total > 0 else 0.0
        
        return val_loss, val_accuracy
    
    def _update_history(self, history, train_losses, train_accuracy, val_loss, val_accuracy):
        """تحديث سجل التدريب"""
        history["train_loss"].append(train_losses.get("total_loss", 0))
        history["train_accuracy"].append(train_accuracy)
        history["val_loss"].append(val_loss)
        history["val_accuracy"].append(val_accuracy)
        
        # تسجيل خسائر المكونات
        for name in self.loss_strategy.get_strategy_names():
            component_loss = train_losses.get(f"{name}_weighted", 0)
            history["component_losses"][name].append(component_loss)
    
    def predict(self, X: np.ndarray, device: str = "cpu", return_dict: bool = False, **kwargs) -> Union[Dict[str, np.ndarray], Tuple]:
        """
        التنبؤ بالبيانات الجديدة مع إرجاع نتائج مفصلة.
        
        Args:
            X: بيانات الإدخال
            device: الجهاز
            return_dict: إذا True، يرجع dictionary، وإلا يرجع tuple (predictions, probabilities, features, attention_weights)
            **kwargs: معاملات إضافية
        
        Returns:
            Dict أو Tuple: النتائج المفصلة
                - إذا return_dict=True: Dict مع keys: predictions, probabilities, attended_features, attention_weights, ...
                - إذا return_dict=False: Tuple (predictions, probabilities, attended_features, attention_weights)
        """
        self.eval()
        
        # التحقق من صحة بيانات الإدخال
        if not isinstance(X, np.ndarray):
            X = np.array(X)
        
        if len(X.shape) == 1:
            X = X.reshape(1, -1)
        
        with torch.no_grad():
            X_tensor = torch.tensor(X, dtype=torch.float32).to(device)
            
            # تمرير البيانات للأمام
            dbn_output, attended_features, attention_weights, \
            reconstructed_x, ae_features, som_features, dbn_features = self.forward(X_tensor)
            
            # حساب التوقعات والاحتمالات
            probabilities = torch.softmax(dbn_output, dim=1).cpu().numpy()
            predictions = torch.argmax(dbn_output, dim=1).cpu().numpy()
            
            # تحويل attention_weights إلى numpy
            attention_weights_np = attention_weights.cpu().numpy() if attention_weights is not None else None
            
            # إذا طُلب إرجاع dictionary
            if return_dict:
                results = {
                    "predictions": predictions,
                    "probabilities": probabilities,
                    "attended_features": attended_features.cpu().numpy(),
                    "reconstructed_features": reconstructed_x.cpu().numpy(),
                    "encoded_features": ae_features.cpu().numpy()
                }
                
                if attention_weights_np is not None:
                    results["attention_weights"] = attention_weights_np
                
                if som_features is not None:
                    results["som_features"] = som_features.cpu().numpy()
                
                # حساب درجات الشذوذ إذا مطلوب
                if kwargs.get("return_anomaly_scores", False):
                    anomaly_scores = self._compute_anomaly_scores(
                        X_tensor, reconstructed_x, som_features
                    )
                    results["anomaly_scores"] = anomaly_scores
                
                return results
            else:
                # إرجاع tuple للتوافق مع الكود القديم
                return (predictions, probabilities, attended_features.cpu().numpy(), attention_weights_np)
    
    def get_anomaly_scores(self, X: np.ndarray, device: str = "cpu") -> np.ndarray:
        """
        حساب درجات الشذوذ للبيانات.
        
        Args:
            X: بيانات الإدخال (numpy array)
            device: الجهاز (cpu/cuda)
        
        Returns:
            np.ndarray: درجات الشذوذ لكل عينة
        """
        self.eval()
        
        # التحقق من صحة بيانات الإدخال
        if not isinstance(X, np.ndarray):
            X = np.array(X)
        
        if len(X.shape) == 1:
            X = X.reshape(1, -1)
        
        # نقل النموذج إلى الجهاز المطلوب
        self.to(device)
        
        with torch.no_grad():
            X_tensor = torch.tensor(X, dtype=torch.float32).to(device)
            
            # تمرير البيانات للأمام
            dbn_output, attended_features, attention_weights, \
            reconstructed_x, ae_features, som_features, dbn_features = self.forward(X_tensor)
            
            # حساب درجات الشذوذ
            anomaly_scores = self._compute_anomaly_scores(
                X_tensor, reconstructed_x, som_features
            )
            
            return anomaly_scores
    
    def _compute_anomaly_scores(self, original, reconstructed, som_features):
        """
        Compute anomaly scores using hybrid approach: AutoEncoder reconstruction error + SOM features.
        
        This implements the anomaly detection fusion as specified in the configuration:
        - AutoEncoder provides reconstruction error (how well the input is reconstructed)
        - SOM provides clustering-based anomaly scores (distance from learned clusters)
        - Scores are normalized independently and fused using weighted combination
        
        Args:
            original: Original input tensor (B, D)
            reconstructed: Reconstructed input tensor (B, D)
            som_features: SOM features tensor (B, 3) containing [bmu_idx_norm, bmu_dist_norm, u_matrix_error_norm]
            
        Returns:
            numpy array of fused anomaly scores (B,)
        """
        # Get fusion weights from config
        # Try multiple config paths for compatibility
        anomaly_config = None
        if "detection" in self.config:
            anomaly_config = self.config["detection"].get("anomaly_detection")
        elif "anomaly_detection" in self.config:
            anomaly_config = self.config["anomaly_detection"]
        else:
            # Fallback: check root level config if accessed through hybrid_model section
            root_config = getattr(self, '_root_config', None)
            if root_config:
                anomaly_config = root_config.get("detection", {}).get("anomaly_detection") or \
                               root_config.get("anomaly_detection")
        
        # Default weights if config not found
        if anomaly_config and "weights" in anomaly_config:
            weights = anomaly_config["weights"]
            alpha = weights.get("alpha", 0.5)  # AutoEncoder weight
            beta = weights.get("beta", 0.5)    # SOM weight
        else:
            # Default: equal weights
            alpha = 0.5
            beta = 0.5
            logger.warning("Anomaly detection weights not found in config, using defaults (alpha=0.5, beta=0.5)")
        
        # Normalize weights to sum to 1.0
        total_weight = alpha + beta
        if total_weight > 0:
            alpha = alpha / total_weight
            beta = beta / total_weight
        
        # 1. AutoEncoder reconstruction error
        reconstruction_error = torch.mean((original - reconstructed) ** 2, dim=1)  # (B,)
        
        # 2. SOM anomaly score
        if som_features is not None and som_features.size(1) >= 2:
            # Use SOM component's get_anomaly_scores if available
            if "som" in self.components:
                try:
                    # Get latent features for SOM (SOM operates on latent space)
                    with torch.no_grad():
                        latent = self.components["autoencoder"].encode(original)
                        # Convert to numpy for SOM (if needed)
                        if isinstance(latent, torch.Tensor):
                            latent_np = latent.detach().cpu().numpy()
                        else:
                            latent_np = latent
                        
                        # Get SOM anomaly scores
                        som_scores_tensor = self.components["som"].get_anomaly_scores(
                            latent_np,
                            use_all_features=anomaly_config.get("som_features", {}).get("use_all_features", True) if anomaly_config else True
                        )
                        
                        # Convert back to tensor if needed
                        if isinstance(som_scores_tensor, np.ndarray):
                            som_scores = torch.tensor(som_scores_tensor, device=original.device, dtype=torch.float32)
                        else:
                            som_scores = som_scores_tensor.to(original.device)
                except Exception as e:
                    logger.warning(f"Failed to compute SOM anomaly scores using component method: {e}. Using SOM features directly.")
                    # Fallback: use BMU distance from som_features
                    som_scores = som_features[:, 1]  # BMU distance (already normalized in forward pass)
            else:
                # Fallback: use BMU distance from som_features
                som_scores = som_features[:, 1]  # BMU distance
        else:
            # No SOM features available, use zero scores (pure AE)
            logger.warning("SOM features not available, using AutoEncoder scores only")
            som_scores = torch.zeros_like(reconstruction_error)
            beta = 0.0
            alpha = 1.0
        
        # Normalize each score type independently to [0, 1]
        def normalize_tensor(t: torch.Tensor) -> torch.Tensor:
            """Normalize tensor to [0, 1] range"""
            t_min = t.min()
            t_max = t.max()
            if t_max > t_min:
                return (t - t_min) / (t_max - t_min + 1e-8)
            return torch.zeros_like(t)
        
        ae_normalized = normalize_tensor(reconstruction_error)
        som_normalized = normalize_tensor(som_scores)
        
        # Fused score: weighted combination
        fused_scores = alpha * ae_normalized + beta * som_normalized
        
        return fused_scores.cpu().numpy()
    
    def save_model(self, save_path: Optional[str] = None, model_name: str = BEST_MODEL_NAME):
        """
        حفظ النموذج مع جميع الإعدادات والمكونات.
        
        Args:
            save_path: مسار حفظ النموذج الكامل (اختياري، إذا كان None سيستخدم self.save_dir)
            model_name: اسم الملف (بدون امتداد) - يستخدم فقط إذا كان save_path None
        """
        try:
            # تحديد مسار الحفظ
            if save_path is None:
                # استخدام self.save_dir إذا كان موجوداً
                if self.save_dir:
                    save_path = os.path.join(self.save_dir, f"{model_name}.pth")
                else:
                    # استخدام المسار الافتراضي في المجلد الحالي
                    save_path = f"{model_name}.pth"
                    logger.warning(f"⚠️ No save directory set, saving to current directory: {save_path}")
            
            checkpoint = {
                'model_state_dict': self.state_dict(),
                'config': self.config,
                'input_dim': self.input_dim,
                'num_classes': self.num_classes,
                'component_order': self.component_order,
                'loss_strategy_weights': {
                    name: strategy.get_weight() for name, strategy in self.loss_strategy.strategies
                },
                'pytorch_version': torch.__version__,
                'save_timestamp': datetime.now().isoformat()
            }
            
            # إنشاء المجلد إذا لم يكن موجوداً
            save_dir = os.path.dirname(save_path)
            if save_dir:  # فقط إذا كان هناك مجلد في المسار
                os.makedirs(save_dir, exist_ok=True)
            
            # حفظ النموذج
            torch.save(checkpoint, save_path)
            
            # حفظ الإعدادات بشكل منفصل في نفس المجلد
            config_path = save_path.replace('.pth', '_config.json')
            self.config_validator.save_config(self.config, config_path)
            
            logger.info(f"✅ Model saved successfully to {save_path}")
            logger.info(f"✅ Config saved successfully to {config_path}")
            
        except Exception as e:
            logger.error(f"❌ Failed to save model: {e}")
            raise
    
    @classmethod
    def load_model(cls, load_path: str, device: str = "cpu"):
        """
        تحميل النموذج المحفوظ.
        
        Args:
            load_path: مسار النموذج
            device: الجهاز
        
        Returns:
            HybridModel: النموذج المحمل
        """
        try:
            # تحميل checkpoint
            checkpoint = torch.load(load_path, map_location=device, weights_only=False)
            
            # التحقق من الإصدار
            if 'pytorch_version' in checkpoint:
                logger.info(f"Model saved with PyTorch version: {checkpoint['pytorch_version']}")
            
            # إنشاء النموذج
            model = cls(
                config=checkpoint['config'],
                input_dim=checkpoint['input_dim'],
                num_classes=checkpoint['num_classes']
            )
            
            # تحميل الأوزان
            model.load_state_dict(checkpoint['model_state_dict'])
            
            # استعادة ترتيب المكونات
            if 'component_order' in checkpoint:
                model.component_order = checkpoint['component_order']
            
            # نقل النموذج إلى الجهاز
            model.to(device)
            model.eval()
            
            logger.info(f"✅ Model loaded successfully from {load_path}")
            
            return model
            
        except Exception as e:
            logger.error(f"❌ Failed to load model: {e}")
            raise
    
    def profile_model(self, input_shape: Tuple[int, int], device: str = "cpu"):
        """
        تحليل أداء النموذج باستخدام profiling.
        
        Args:
            input_shape: شكل بيانات الإدخال
            device: الجهاز
        """
        import torch.autograd.profiler as profiler
        
        logger.info("📈 Profiling model performance...")
        
        # إنشاء بيانات اختبار
        test_input = torch.randn(input_shape).to(device)
        
        # تحليل الأداء
        with profiler.profile(use_cuda=device=="cuda", record_shapes=True) as prof:
            with profiler.record_function("model_forward"):
                _ = self.forward(test_input)
        
        # Log profiling results
        prof_table = prof.key_averages().table(sort_by="cuda_time_total" if device=="cuda" else "cpu_time_total")
        logger.info(f"Profiling results:\n{prof_table}")
        
        return prof
    
    def get_memory_usage(self, input_shape: Tuple[int, int], device: str = "cpu") -> Dict[str, float]:
        """
        قياس استخدام الذاكرة للنموذج.
        
        Args:
            input_shape: شكل بيانات الإدخال
            device: الجهاز
        
        Returns:
            Dict: إحصائيات استخدام الذاكرة
        """
        import torch.cuda as cuda
        
        if device == "cuda" and cuda.is_available():
            cuda.empty_cache()
            cuda.reset_peak_memory_stats()
            
            # قياس الذاكرة قبل
            memory_before = cuda.memory_allocated() / 1024**2  # MB
            
            # تمرير البيانات
            test_input = torch.randn(input_shape).cuda()
            _ = self.forward(test_input)
            
            # قياس الذاكرة بعد
            memory_after = cuda.max_memory_allocated() / 1024**2  # MB
            memory_used = memory_after - memory_before
            
            return {
                "memory_before_mb": memory_before,
                "memory_after_mb": memory_after,
                "memory_used_mb": memory_used,
                "peak_memory_mb": cuda.max_memory_allocated() / 1024**2
            }
        
        return {"error": "CUDA not available"}

