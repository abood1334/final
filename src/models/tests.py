"""
اختبارات الوحدة للنموذج الهجين المحسن.
"""

import unittest
import numpy as np
import torch
import tempfile
import os

from hybrid_model import HybridModel
from config_validator import ConfigValidator


class TestHybridModel(unittest.TestCase):
    """اختبارات فئة HybridModel"""
    
    def setUp(self):
        """إعداد بيانات الاختبار"""
        self.config = {
            "model": {
                "som": {
                    "map_size": (10, 10),
                    "learning_rate": 0.5,
                    "sigma": 1.0
                },
                "autoencoder": {
                    "latent_dim": 32,
                    "hidden_dims": [64, 32],
                    "activation": "relu",
                    "dropout": 0.1
                },
                "dbn": {
                    "hidden_dims": [64, 32],
                    "rbm_epochs": 10,
                    "fine_tune_epochs": 50,
                    "learning_rate": 0.01
                },
                "attention": {
                    "reduction_ratio": 4,
                    "dropout": 0.1
                }
            },
            "training": {
                "batch_size": 32,
                "max_epochs": 100,
                "learning_rate": 0.001,
                "weight_decay": 0.0001,
                "gradient_accumulation_steps": 2,
                "mixed_precision": False
            },
            "evaluation": {},
            "logging": {},
            "pso": {}
        }
        
        self.input_dim = 100
        self.num_classes = 5
        self.batch_size = 16
        self.num_samples = 100
        
        # إنشاء بيانات عشوائية
        np.random.seed(42)
        self.X_train = np.random.randn(self.num_samples, self.input_dim).astype(np.float32)
        self.y_train = np.random.randint(0, self.num_classes, self.num_samples)
        
        self.X_val = np.random.randn(self.num_samples // 2, self.input_dim).astype(np.float32)
        self.y_val = np.random.randint(0, self.num_classes, self.num_samples // 2)
    
    def test_model_initialization(self):
        """اختبار تهيئة النموذج"""
        model = HybridModel(self.config, self.input_dim, self.num_classes)
        
        self.assertIsInstance(model, HybridModel)
        self.assertEqual(model.input_dim, self.input_dim)
        self.assertEqual(model.num_classes, self.num_classes)
        self.assertIn('som', model.components)
        self.assertIn('autoencoder', model.components)
        self.assertIn('dbn', model.components)
        self.assertIn('attention', model.components)
    
    def test_forward_pass(self):
        """اختبار تمرير البيانات للأمام"""
        model = HybridModel(self.config, self.input_dim, self.num_classes)
        
        # إنشاء بيانات اختبار
        test_input = torch.randn(self.batch_size, self.input_dim)
        
        # تمرير البيانات
        outputs = model.forward(test_input)
        
        # التحقق من عدد المخرجات
        self.assertEqual(len(outputs), 7)
        
        # التحقق من أشكال المخرجات
        dbn_output, attended_features, _, reconstructed_x, ae_features, som_features, dbn_features = outputs
        
        self.assertEqual(dbn_output.shape, (self.batch_size, self.num_classes))
        self.assertEqual(attended_features.shape, (self.batch_size, self.input_dim))
        self.assertEqual(reconstructed_x.shape, (self.batch_size, self.input_dim))
        self.assertEqual(ae_features.shape, (self.batch_size, self.config["model"]["autoencoder"]["latent_dim"]))
    
    def test_class_weight_computation(self):
        """اختبار حساب أوزان الفئات"""
        model = HybridModel(self.config, self.input_dim, self.num_classes)
        
        # حساب الأوزان
        class_weights = model.compute_class_weights(self.y_train)
        
        self.assertIsInstance(class_weights, torch.Tensor)
        self.assertEqual(class_weights.shape, (self.num_classes,))
        self.assertTrue(torch.all(class_weights >= 0))
    
    def test_training_step(self):
        """اختبار خطوة التدريب"""
        model = HybridModel(self.config, self.input_dim, self.num_classes)
        optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
        
        # بيانات التدريب
        x = torch.randn(self.batch_size, self.input_dim)
        y = torch.randint(0, self.num_classes, (self.batch_size,))
        
        # خطوة التدريب
        losses, output = model.train_step(x, y, optimizer, "cpu", 0, 100)
        
        self.assertIsInstance(losses, dict)
        self.assertIn('total_loss', losses)
        self.assertEqual(output.shape, (self.batch_size, self.num_classes))
    
    def test_model_save_load(self):
        """اختبار حفظ وتحميل النموذج"""
        model = HybridModel(self.config, self.input_dim, self.num_classes)
        
        with tempfile.TemporaryDirectory() as tmpdir:
            save_path = os.path.join(tmpdir, "test_model.pth")
            
            # حفظ النموذج
            model.save_model(save_path)
            self.assertTrue(os.path.exists(save_path))
            
            # تحميل النموذج
            loaded_model = HybridModel.load_model(save_path, device="cpu")
            
            # التحقق من أن النموذجين متماثلان
            self.assertEqual(model.input_dim, loaded_model.input_dim)
            self.assertEqual(model.num_classes, loaded_model.num_classes)
    
    def test_invalid_config(self):
        """اختبار إعدادات غير صحيحة"""
        invalid_config = self.config.copy()
        invalid_config["model"]["autoencoder"]["latent_dim"] = -1  # قيمة غير صحيحة
        
        with self.assertRaises(ValueError):
            HybridModel(invalid_config, self.input_dim, self.num_classes)
    
    def test_predict_method(self):
        """اختبار طريقة التنبؤ"""
        model = HybridModel(self.config, self.input_dim, self.num_classes)
        model.eval()
        
        # بيانات الاختبار
        X_test = np.random.randn(10, self.input_dim).astype(np.float32)
        
        # التنبؤ
        results = model.predict(X_test, device="cpu", return_anomaly_scores=True)
        
        # التحقق من النتائج
        self.assertIn('predictions', results)
        self.assertIn('probabilities', results)
        self.assertIn('anomaly_scores', results)
        
        self.assertEqual(results['predictions'].shape[0], 10)
        self.assertEqual(results['probabilities'].shape, (10, self.num_classes))
        self.assertEqual(results['anomaly_scores'].shape[0], 10)
    
    def test_memory_profiling(self):
        """اختبار قياس استخدام الذاكرة"""
        model = HybridModel(self.config, self.input_dim, self.num_classes)
        
        if torch.cuda.is_available():
            model = model.cuda()
            memory_stats = model.get_memory_usage((32, self.input_dim), device="cuda")
            
            self.assertIn('memory_used_mb', memory_stats)
            self.assertIn('peak_memory_mb', memory_stats)
        else:
            self.skipTest("CUDA not available")


class TestConfigValidator(unittest.TestCase):
    """اختبارات محقق الإعدادات"""
    
    def setUp(self):
        self.validator = ConfigValidator()
    
    def test_valid_config(self):
        """اختبار إعدادات صحيحة"""
        config = {
            "model": {
                "som": {
                    "map_size": (10, 10),
                    "input_dim": 100,
                    "learning_rate": 0.5,
                    "sigma": 1.0
                },
                "autoencoder": {
                    "input_dim": 100,
                    "latent_dim": 32,
                    "hidden_dims": [64, 32]
                },
                "dbn": {
                    "input_dim": 32,
                    "num_classes": 10,
                    "hidden_dims": [64, 32]
                },
                "attention": {
                    "input_dim": 100,
                    "reduction_ratio": 4
                }
            },
            "training": {
                "batch_size": 32,
                "max_epochs": 100
            },
            "pso": {},
            "evaluation": {},
            "logging": {}
        }
        
        is_valid, error = self.validator.validate(config)
        self.assertTrue(is_valid)
        self.assertIsNone(error)
    
    def test_invalid_config(self):
        """اختبار إعدادات غير صحيحة"""
        config = {
            "model": {
                "som": {
                    # مفقود: input_dim
                    "map_size": (10, 10),
                    "learning_rate": 0.5,
                    "sigma": 1.0
                }
            },
            "training": {},
            "pso": {},
            "evaluation": {},
            "logging": {}
        }
        
        is_valid, error = self.validator.validate(config)
        self.assertFalse(is_valid)
        self.assertIsNotNone(error)
    
    def test_sanitize_config(self):
        """اختبار تنقية الإعدادات"""
        config = {
            "model": {
                "som": {
                    "map_size": (10, 10),
                    "input_dim": 100,
                    "learning_rate": 0.5,
                    "sigma": 1.0
                    # lattice مفقود (اختياري)
                }
            },
            "training": {},
            "pso": {},
            "evaluation": {},
            "logging": {}
        }
        
        sanitized = self.validator.sanitize(config)
        
        # التحقق من تعبئة القيم الافتراضية
        self.assertEqual(sanitized["model"]["som"]["lattice"], "square")
        self.assertEqual(sanitized["training"]["batch_size"], 32)
    
    def test_save_load_config(self):
        """اختبار حفظ وتحميل الإعدادات"""
        config = {
            "model": {
                "som": {
                    "map_size": (10, 10),
                    "input_dim": 100,
                    "learning_rate": 0.5,
                    "sigma": 1.0
                }
            },
            "training": {
                "batch_size": 32,
                "max_epochs": 100
            },
            "pso": {},
            "evaluation": {},
            "logging": {}
        }
        
        with tempfile.TemporaryDirectory() as tmpdir:
            config_path = os.path.join(tmpdir, "test_config.json")
            
            # حفظ الإعدادات
            success = self.validator.save_config(config, config_path)
            self.assertTrue(success)
            self.assertTrue(os.path.exists(config_path))
            
            # تحميل الإعدادات
            loaded_config, error = self.validator.load_config(config_path)
            self.assertIsNotNone(loaded_config)
            self.assertIsNone(error)
            self.assertEqual(loaded_config["model"]["som"]["map_size"], (10, 10))


if __name__ == '__main__':
    unittest.main()