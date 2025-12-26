"""
Deep Belief Network (DBN) Implementation
Based on the paper: Optimized Detection of Cyber-Attacks on IoT Networks via Hybrid Deep Learning Models
"""

import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
import logging
from torch.utils.data import DataLoader, TensorDataset
import matplotlib.pyplot as plt
from tqdm import tqdm
import warnings
warnings.filterwarnings('ignore')

logger = logging.getLogger(__name__)

class RBM(nn.Module):
    """
    Restricted Boltzmann Machine (RBM) implementation
    """
    
    def __init__(self, visible_dim, hidden_dim, learning_rate=0.01, momentum=0.9):
        """
        Initialize RBM
        
        Args:
            visible_dim: dimension of visible layer
            hidden_dim: dimension of hidden layer
            learning_rate: learning rate
            momentum: momentum for parameter updates
        """
        super(RBM, self).__init__()
        
        self.visible_dim = visible_dim
        self.hidden_dim = hidden_dim
        self.learning_rate = learning_rate
        self.momentum = momentum
        
        # Initialize parameters
        self.W = nn.Parameter(torch.randn(visible_dim, hidden_dim) * 0.1)
        self.v_bias = nn.Parameter(torch.zeros(visible_dim))
        self.h_bias = nn.Parameter(torch.zeros(hidden_dim))
        
        # Momentum for parameter updates
        self.W_momentum = torch.zeros_like(self.W)
        self.v_bias_momentum = torch.zeros_like(self.v_bias)
        self.h_bias_momentum = torch.zeros_like(self.h_bias)
    
    def forward(self, v):
        """Forward pass: visible to hidden"""
        h_prob = torch.sigmoid(torch.matmul(v, self.W) + self.h_bias)
        return h_prob
    
    def sample_hidden(self, v):
        """Sample hidden units given visible units"""
        h_prob = self.forward(v)
        h_sample = torch.bernoulli(h_prob)
        return h_prob, h_sample
    
    def sample_visible(self, h):
        """
        Sample visible units given hidden units.
        
        NOTE: This uses Bernoulli sampling which is appropriate for binary data.
        For continuous data, consider implementing Gaussian RBM with Gaussian visible units.
        """
        v_prob = torch.sigmoid(torch.matmul(h, self.W.t()) + self.v_bias)
        v_sample = torch.bernoulli(v_prob)
        return v_prob, v_sample
    
    def contrastive_divergence(self, v, k=1):
        """
        Contrastive Divergence (CD-k) algorithm
        
        Args:
            v: visible units (batch_size, visible_dim)
            k: number of Gibbs sampling steps
        """
        batch_size = v.shape[0]
        
        # Positive phase
        h0_prob, h0_sample = self.sample_hidden(v)
        
        # Negative phase (Gibbs sampling)
        vk = v.clone()
        hk_prob = h0_prob.clone()
        hk_sample = h0_sample.clone()
        
        for _ in range(k):
            vk_prob, vk_sample = self.sample_visible(hk_sample)
            hk_prob, hk_sample = self.sample_hidden(vk_sample)
        
        # Compute gradients
        pos_grad = torch.matmul(v.t(), h0_prob)
        neg_grad = torch.matmul(vk_sample.t(), hk_prob)
        
        grad_W = (pos_grad - neg_grad) / batch_size
        grad_v_bias = torch.mean(v - vk_sample, dim=0)
        grad_h_bias = torch.mean(h0_prob - hk_prob, dim=0)
        
        # Update parameters with momentum
        # NOTE: This uses manual parameter updates. For better training stability,
        # consider using PyTorch optimizers (e.g., SGD with momentum) which provide
        # gradient clipping and other safety features.
        self.W_momentum = self.momentum * self.W_momentum + self.learning_rate * grad_W
        self.v_bias_momentum = self.momentum * self.v_bias_momentum + self.learning_rate * grad_v_bias
        self.h_bias_momentum = self.momentum * self.h_bias_momentum + self.learning_rate * grad_h_bias
        
        # Apply updates
        self.W.data += self.W_momentum
        self.v_bias.data += self.v_bias_momentum
        self.h_bias.data += self.h_bias_momentum
    
    def free_energy(self, v):
        """Calculate free energy of visible units"""
        v_bias_term = torch.matmul(v, self.v_bias)
        h_bias_term = torch.sum(torch.log(1 + torch.exp(torch.matmul(v, self.W) + self.h_bias)), dim=1)
        return -v_bias_term - h_bias_term
    
    def train_step(self, v):
        """Single training step"""
        self.contrastive_divergence(v)

class DBN(nn.Module):
    """
    Deep Belief Network implementation
    """
    
    def __init__(self, input_dim, hidden_dims, num_classes, rbm_epochs=50, 
                 fine_tune_epochs=100, learning_rate=0.001, cd_k=1):
        """
        Initialize DBN
        
        Args:
            input_dim: input dimension
            hidden_dims: list of hidden layer dimensions
            num_classes: number of output classes
            rbm_epochs: number of epochs for RBM pretraining
            fine_tune_epochs: number of epochs for fine-tuning
            learning_rate: learning rate for fine-tuning
            cd_k: number of Gibbs sampling steps for Contrastive Divergence (default=1, increase for better training)
        """
        super(DBN, self).__init__()
        
        self.input_dim = input_dim
        self.hidden_dims = hidden_dims
        self.num_classes = num_classes
        self.rbm_epochs = rbm_epochs
        self.fine_tune_epochs = fine_tune_epochs
        self.learning_rate = learning_rate
        self.cd_k = cd_k  # Store CD-k value for RBM training
        
        # Create RBMs
        self.rbms = nn.ModuleList()
        prev_dim = input_dim
        
        for hidden_dim in hidden_dims:
            rbm = RBM(prev_dim, hidden_dim)
            self.rbms.append(rbm)
            prev_dim = hidden_dim
        
        # Create classifier head
        self.classifier = nn.Sequential(
            nn.Linear(hidden_dims[-1], hidden_dims[-1] // 2),
            nn.ReLU(),
            nn.Dropout(0.5),
            nn.Linear(hidden_dims[-1] // 2, num_classes)
        )
        
        # Initialize classifier weights
        self._initialize_classifier()
    
    def _initialize_classifier(self):
        """Initialize classifier weights"""
        for module in self.classifier.modules():
            if isinstance(module, nn.Linear):
                nn.init.xavier_uniform_(module.weight)
                if module.bias is not None:
                    nn.init.zeros_(module.bias)
    
    def forward(self, x):
        """
        Forward pass through DBN
        
        Args:
            x: input tensor (batch_size, input_dim)
            
        Returns:
            output: classifier output (batch_size, num_classes)
            features: extracted features from last RBM
        """
        # Forward through RBMs
        features = x
        for rbm in self.rbms:
            features, _ = rbm.sample_hidden(features)
        
        # Forward through classifier
        output = self.classifier(features)
        
        return output, features
    
    def pretrain_rbms(self, X, batch_size=128, verbose=True):
        """
        Pretrain RBMs using Contrastive Divergence
        
        Args:
            X: input data (n_samples, input_dim)
            batch_size: batch size for training
            verbose: whether to print progress
        """
        X_tensor = torch.tensor(X, dtype=torch.float32)
        n_samples = X_tensor.shape[0]
        
        if verbose:
            logger.info("Pretraining RBMs...")
        
        for i, rbm in enumerate(self.rbms):
            if verbose:
                logger.info(f"Training RBM {i+1}/{len(self.rbms)} (dim: {rbm.visible_dim} -> {rbm.hidden_dim})")
            
            # Create data loader
            dataset = TensorDataset(X_tensor)
            dataloader = DataLoader(dataset, batch_size=batch_size, shuffle=True)
            
            # Create progress bar for RBM training
            pbar = tqdm(range(self.rbm_epochs), desc=f"RBM {i+1}/{len(self.rbms)}", unit="epoch") if verbose else range(self.rbm_epochs)
            
            # Train RBM
            for epoch in pbar:
                total_loss = 0
                
                for batch in dataloader:
                    v = batch[0]
                    # Use configurable CD-k (default k=1, but can be increased for better training)
                    rbm.contrastive_divergence(v, k=self.cd_k)
                    
                    # Calculate free energy (for monitoring)
                    free_energy = rbm.free_energy(v)
                    total_loss += torch.mean(free_energy).item()
                
                avg_loss = total_loss / len(dataloader)
                
                # Update progress bar
                if verbose:
                    pbar.set_postfix({
                        'Loss': f'{avg_loss:.6f}',
                        'Epoch': f'{epoch + 1}/{self.rbm_epochs}'
                    })
            
            # Transform data for next RBM
            with torch.no_grad():
                X_tensor, _ = rbm.sample_hidden(X_tensor)
    
    def finetune(self, X, y, validation_data=None, batch_size=128, verbose=True):
        """
        Fine-tune DBN with supervised learning
        
        Args:
            X: input data (n_samples, input_dim)
            y: labels (n_samples,)
            validation_data: tuple (X_val, y_val) for validation
            batch_size: batch size for training
            verbose: whether to print progress
        """
        # Convert to tensors
        X_tensor = torch.tensor(X, dtype=torch.float32)
        y_tensor = torch.tensor(y, dtype=torch.long)
        
        # Create data loader
        dataset = TensorDataset(X_tensor, y_tensor)
        dataloader = DataLoader(dataset, batch_size=batch_size, shuffle=True)
        
        # Optimizer
        optimizer = optim.Adam(self.parameters(), lr=self.learning_rate)
        scheduler = optim.lr_scheduler.ReduceLROnPlateau(optimizer, mode='min', 
                                                        patience=10, factor=0.5)
        
        # Loss function
        criterion = nn.CrossEntropyLoss()
        
        # Training history
        train_losses = []
        train_accuracies = []
        val_losses = []
        val_accuracies = []
        
        if verbose:
            logger.info("Fine-tuning DBN...")
        
        # Create progress bar for fine-tuning
        pbar = tqdm(range(self.fine_tune_epochs), desc="Fine-tuning DBN", unit="epoch") if verbose else range(self.fine_tune_epochs)
        
        for epoch in pbar:
            # Training
            self.train()
            train_loss = 0
            train_correct = 0
            train_total = 0
            
            for batch in dataloader:
                x, y_batch = batch
                
                optimizer.zero_grad()
                output, _ = self.forward(x)
                loss = criterion(output, y_batch)
                
                loss.backward()
                optimizer.step()
                
                train_loss += loss.item()
                _, predicted = torch.max(output.data, 1)
                train_total += y_batch.size(0)
                train_correct += (predicted == y_batch).sum().item()
            
            # Validation
            if validation_data is not None:
                X_val, y_val = validation_data
                X_val_tensor = torch.tensor(X_val, dtype=torch.float32)
                y_val_tensor = torch.tensor(y_val, dtype=torch.long)
                
                self.eval()
                with torch.no_grad():
                    val_output, _ = self.forward(X_val_tensor)
                    val_loss = criterion(val_output, y_val_tensor).item()
                    
                    _, val_predicted = torch.max(val_output.data, 1)
                    val_correct = (val_predicted == y_val_tensor).sum().item()
                    val_accuracy = val_correct / len(y_val)
                    
                    val_losses.append(val_loss)
                    val_accuracies.append(val_accuracy)
                    
                    # Learning rate scheduling
                    scheduler.step(val_loss)
            
            # Calculate metrics
            train_loss /= len(dataloader)
            train_accuracy = train_correct / train_total
            
            train_losses.append(train_loss)
            train_accuracies.append(train_accuracy)
            
            # Update progress bar
            if verbose:
                pbar.set_postfix({
                    'Train_Loss': f'{train_loss:.4f}',
                    'Train_Acc': f'{train_accuracy:.4f}',
                    'Val_Loss': f'{val_loss:.4f}' if validation_data is not None else 'N/A',
                    'Val_Acc': f'{val_accuracy:.4f}' if validation_data is not None else 'N/A'
                })
            
            # Log detailed progress every 20 epochs
            if verbose and (epoch + 1) % 20 == 0:
                logger.info(f"Epoch {epoch + 1}/{self.fine_tune_epochs}")
                logger.info(f"  Train Loss: {train_loss:.6f}, Train Acc: {train_accuracy:.4f}")
                if validation_data is not None:
                    logger.info(f"  Val Loss: {val_loss:.6f}, Val Acc: {val_accuracy:.4f}")
        
        return {
            'train_losses': train_losses,
            'train_accuracies': train_accuracies,
            'val_losses': val_losses,
            'val_accuracies': val_accuracies
        }
    
    def fit(self, X, y, validation_data=None, batch_size=128, verbose=True):
        """
        Complete training: pretrain RBMs + fine-tune
        
        Args:
            X: input data (n_samples, input_dim)
            y: labels (n_samples,)
            validation_data: tuple (X_val, y_val) for validation
            batch_size: batch size for training
            verbose: whether to print progress
        """
        # Pretrain RBMs
        self.pretrain_rbms(X, batch_size, verbose)
        
        # Fine-tune
        history = self.finetune(X, y, validation_data, batch_size, verbose)
        
        return history
    
    def predict(self, X):
        """
        Make predictions
        
        Args:
            X: input data (n_samples, input_dim)
            
        Returns:
            predictions: predicted classes (n_samples,)
            probabilities: prediction probabilities (n_samples, num_classes)
        """
        self.eval()
        
        with torch.no_grad():
            X_tensor = torch.tensor(X, dtype=torch.float32)
            output, _ = self.forward(X_tensor)
            
            probabilities = torch.softmax(output, dim=1)
            predictions = torch.argmax(output, dim=1)
            
        return predictions.numpy(), probabilities.numpy()
    
    def extract_features(self, X):
        """
        Extract features from the last RBM layer
        
        Args:
            X: input data (n_samples, input_dim)
            
        Returns:
            features: extracted features (n_samples, hidden_dims[-1])
        """
        self.eval()
        
        with torch.no_grad():
            X_tensor = torch.tensor(X, dtype=torch.float32)
            features = X_tensor
            
            # Forward through RBMs
            for rbm in self.rbms:
                features, _ = rbm.sample_hidden(features)
            
        return features.numpy()
    
    def visualize_training(self, history, save_path=None):
        """
        Visualize training history
        
        Args:
            history: training history dictionary
            save_path: path to save plot
        """
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # Training loss
        axes[0, 0].plot(history['train_losses'])
        axes[0, 0].set_title('Training Loss')
        axes[0, 0].set_xlabel('Epoch')
        axes[0, 0].set_ylabel('Loss')
        
        # Training accuracy
        axes[0, 1].plot(history['train_accuracies'])
        axes[0, 1].set_title('Training Accuracy')
        axes[0, 1].set_xlabel('Epoch')
        axes[0, 1].set_ylabel('Accuracy')
        
        # Validation loss
        if history['val_losses']:
            axes[1, 0].plot(history['val_losses'])
            axes[1, 0].set_title('Validation Loss')
            axes[1, 0].set_xlabel('Epoch')
            axes[1, 0].set_ylabel('Loss')
        
        # Validation accuracy
        if history['val_accuracies']:
            axes[1, 1].plot(history['val_accuracies'])
            axes[1, 1].set_title('Validation Accuracy')
            axes[1, 1].set_xlabel('Epoch')
            axes[1, 1].set_ylabel('Accuracy')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
    
    def get_layer_activations(self, X, layer_idx):
        """
        Get activations from a specific layer
        
        Args:
            X: input data (n_samples, input_dim)
            layer_idx: index of the layer (0-based)
            
        Returns:
            activations: layer activations (n_samples, layer_dim)
        """
        self.eval()
        
        with torch.no_grad():
            X_tensor = torch.tensor(X, dtype=torch.float32)
            features = X_tensor
            
            # Forward through RBMs up to specified layer
            for i in range(min(layer_idx + 1, len(self.rbms))):
                features, _ = self.rbms[i].sample_hidden(features)
            
        return features.numpy()
