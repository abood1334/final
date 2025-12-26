"""
AutoEncoder Implementation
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

class AutoEncoder(nn.Module):
    """
    AutoEncoder with sparsity and L2 regularization
    """
    
    def __init__(self, input_dim, latent_dim, hidden_dims=None, activation='relu', 
                 dropout=0.2, sparsity_penalty=1e-4, l2_penalty=1e-5, use_weight_decay=False):
        """
        Initialize AutoEncoder
        
        Args:
            input_dim: input dimension
            latent_dim: latent dimension (bottleneck)
            hidden_dims: list of hidden layer dimensions
            activation: activation function ('relu', 'tanh', 'sigmoid')
            dropout: dropout rate
            sparsity_penalty: sparsity regularization weight
            l2_penalty: L2 regularization weight (only used if use_weight_decay=False)
            use_weight_decay: If True, L2 regularization via optimizer weight_decay is used,
                            and manual L2 loss is skipped to avoid double-counting
        """
        super(AutoEncoder, self).__init__()
        
        self.input_dim = input_dim
        self.latent_dim = latent_dim
        self.sparsity_penalty = float(sparsity_penalty)
        self.l2_penalty = float(l2_penalty) if not use_weight_decay else 0.0
        self.use_weight_decay = use_weight_decay
        
        if hidden_dims is None:
            hidden_dims = [input_dim // 2, input_dim // 4]
        
        # Encoder
        encoder_layers = []
        prev_dim = input_dim
        
        for hidden_dim in hidden_dims:
            encoder_layers.extend([
                nn.Linear(prev_dim, hidden_dim),
                self._get_activation(activation),
                nn.Dropout(dropout)
            ])
            prev_dim = hidden_dim
        
        # Latent layer
        encoder_layers.append(nn.Linear(prev_dim, latent_dim))
        self.encoder = nn.Sequential(*encoder_layers)
        
        # Decoder
        decoder_layers = []
        prev_dim = latent_dim
        
        # Reverse hidden dimensions
        for hidden_dim in reversed(hidden_dims):
            decoder_layers.extend([
                nn.Linear(prev_dim, hidden_dim),
                self._get_activation(activation),
                nn.Dropout(dropout)
            ])
            prev_dim = hidden_dim
        
        # Output layer
        decoder_layers.append(nn.Linear(prev_dim, input_dim))
        self.decoder = nn.Sequential(*decoder_layers)
        
        # Initialize weights
        self._initialize_weights()
    
    def _get_activation(self, activation):
        """Get activation function"""
        if activation == 'relu':
            return nn.ReLU()
        elif activation == 'tanh':
            return nn.Tanh()
        elif activation == 'sigmoid':
            return nn.Sigmoid()
        else:
            return nn.ReLU()
    
    def _initialize_weights(self):
        """Initialize weights using Xavier initialization"""
        for module in self.modules():
            if isinstance(module, nn.Linear):
                nn.init.xavier_uniform_(module.weight)
                if module.bias is not None:
                    nn.init.zeros_(module.bias)
    
    def forward(self, x):
        """
        Forward pass
        
        Args:
            x: input tensor (batch_size, input_dim)
            
        Returns:
            reconstructed: reconstructed input
            latent: latent representation
        """
        latent = self.encoder(x)
        reconstructed = self.decoder(latent)
        return reconstructed, latent
    
    def encode(self, x):
        """Encode input to latent space"""
        with torch.no_grad():
            latent = self.encoder(x)
        return latent
    
    def decode(self, z):
        """Decode latent representation to input space"""
        with torch.no_grad():
            reconstructed = self.decoder(z)
        return reconstructed
    
    def get_reconstruction_error(self, x):
        """Calculate reconstruction error"""
        with torch.no_grad():
            reconstructed, _ = self.forward(x)
            error = torch.mean((x - reconstructed)**2, dim=1)
        return error
    
    def get_anomaly_scores(self, x):
        """
        Calculate anomaly scores based on reconstruction error.
        
        Note: This uses per-batch normalization which may be inconsistent across batches.
        For production use, consider using global statistics or running normalization.
        
        Args:
            x: Input tensor
            
        Returns:
            Anomaly scores normalized to [0, 1] range
        """
        with torch.no_grad():
            reconstruction_error = self.get_reconstruction_error(x)
            # Normalize to [0, 1] using per-batch statistics
            # TODO: Consider using global/running statistics for consistency
            err_min = torch.min(reconstruction_error)
            err_max = torch.max(reconstruction_error)
            if err_max > err_min:
                scores = (reconstruction_error - err_min) / (err_max - err_min + 1e-8)
            else:
                scores = torch.zeros_like(reconstruction_error)
        return scores.cpu().numpy()
    
    def sparsity_loss(self, latent):
        """
        Calculate sparsity loss using L1 penalty.
        
        Note: For true sparsity (encouraging zeros), consider using KL divergence
        sparsity constraint instead. L1 encourages small values but doesn't
        explicitly push towards zero like KL divergence does.
        
        Args:
            latent: Latent representation tensor
            
        Returns:
            Sparsity loss value
        """
        # L1 penalty on latent activations (encourages small values)
        return torch.mean(torch.abs(latent))
    
    def l2_loss(self):
        """
        Calculate L2 regularization loss.
        
        WARNING: This should NOT be used if the optimizer uses weight_decay,
        as that would double-count L2 regularization. Set use_weight_decay=True
        in __init__ to disable this manual L2 loss.
        
        Returns:
            L2 regularization loss (0.0 if use_weight_decay is True)
        """
        if self.use_weight_decay:
            # Skip manual L2 if using optimizer weight_decay to avoid double-counting
            return torch.tensor(0.0, device=next(self.parameters()).device)
        
        l2_loss = 0.0
        for param in self.parameters():
            l2_loss += torch.norm(param, 2)
        return l2_loss
    
    def total_loss(self, x, reconstructed, latent):
        """Calculate total loss including regularization"""
        # Reconstruction loss (MSE)
        reconstruction_loss = nn.MSELoss()(x, reconstructed)
        
        # Sparsity loss
        sparsity_loss = self.sparsity_loss(latent)
        
        # L2 loss
        l2_loss = self.l2_loss()
        
        # Total loss
        total_loss = reconstruction_loss + \
                    self.sparsity_penalty * sparsity_loss + \
                    self.l2_penalty * l2_loss
        
        return total_loss, reconstruction_loss, sparsity_loss, l2_loss
    
    def fit(self, X, epochs=100, batch_size=128, learning_rate=0.001, 
            validation_split=0.2, verbose=True, device='cpu'):
        """
        Train AutoEncoder
        
        Args:
            X: input data (n_samples, input_dim)
            epochs: number of training epochs
            batch_size: batch size
            learning_rate: learning rate
            validation_split: validation split ratio
            verbose: whether to print progress
            device: device to use ('cpu' or 'cuda')
        """
        self.to(device)
        
        # Convert to tensor
        X_tensor = torch.tensor(X, dtype=torch.float32).to(device)
        
        # Split data
        n_samples = X_tensor.shape[0]
        n_val = int(n_samples * validation_split)
        n_train = n_samples - n_val
        
        indices = torch.randperm(n_samples)
        train_indices = indices[:n_train]
        val_indices = indices[n_train:]
        
        X_train = X_tensor[train_indices]
        X_val = X_tensor[val_indices]
        
        # Create data loaders
        train_dataset = TensorDataset(X_train)
        val_dataset = TensorDataset(X_val)
        
        train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
        val_loader = DataLoader(val_dataset, batch_size=batch_size, shuffle=False)
        
        # Optimizer
        optimizer = optim.Adam(self.parameters(), lr=learning_rate)
        scheduler = optim.lr_scheduler.ReduceLROnPlateau(optimizer, mode='min', 
                                                        patience=10, factor=0.5)
        
        # Training history
        train_losses = []
        val_losses = []
        
        if verbose:
            logger.info(f"Training AutoEncoder for {epochs} epochs...")
            logger.info(f"Training samples: {n_train}, Validation samples: {n_val}")
        
        # Create progress bar
        pbar = tqdm(range(epochs), desc="Training AutoEncoder", unit="epoch") if verbose else range(epochs)
        
        for epoch in pbar:
            # Training
            self.train()
            train_loss = 0
            train_recon_loss = 0
            train_sparsity_loss = 0
            train_l2_loss = 0
            
            for batch in train_loader:
                x = batch[0]
                
                optimizer.zero_grad()
                reconstructed, latent = self.forward(x)
                total_loss, recon_loss, sparsity_loss, l2_loss = self.total_loss(x, reconstructed, latent)
                
                total_loss.backward()
                optimizer.step()
                
                train_loss += total_loss.item()
                train_recon_loss += recon_loss.item()
                train_sparsity_loss += sparsity_loss.item()
                train_l2_loss += l2_loss.item()
            
            # Validation
            self.eval()
            val_loss = 0
            val_recon_loss = 0
            
            with torch.no_grad():
                for batch in val_loader:
                    x = batch[0]
                    reconstructed, latent = self.forward(x)
                    total_loss, recon_loss, _, _ = self.total_loss(x, reconstructed, latent)
                    
                    val_loss += total_loss.item()
                    val_recon_loss += recon_loss.item()
            
            # Average losses
            train_loss /= len(train_loader)
            val_loss /= len(val_loader)
            train_recon_loss /= len(train_loader)
            val_recon_loss /= len(val_loader)
            train_sparsity_loss /= len(train_loader)
            train_l2_loss /= len(train_loader)
            
            train_losses.append(train_loss)
            val_losses.append(val_loss)
            
            # Learning rate scheduling
            scheduler.step(val_loss)
            
            # Update progress bar
            if verbose:
                pbar.set_postfix({
                    'Train_Loss': f'{train_loss:.4f}',
                    'Val_Loss': f'{val_loss:.4f}',
                    'LR': f'{optimizer.param_groups[0]["lr"]:.6f}'
                })
            
       
        
        return {
            'train_losses': train_losses,
            'val_losses': val_losses
        }
    
    def visualize_reconstruction(self, X, n_samples=5, save_path=None):
        """
        Visualize reconstruction quality
        
        Args:
            X: input data
            n_samples: number of samples to visualize
            save_path: path to save plot
        """
        self.eval()
        
        with torch.no_grad():
            X_tensor = torch.tensor(X[:n_samples], dtype=torch.float32)
            reconstructed, _ = self.forward(X_tensor)
            
            X_np = X_tensor.numpy()
            recon_np = reconstructed.numpy()
            
            fig, axes = plt.subplots(2, n_samples, figsize=(n_samples * 3, 6))
            
            for i in range(n_samples):
                # Original
                axes[0, i].plot(X_np[i])
                axes[0, i].set_title(f'Original {i+1}')
                axes[0, i].set_ylim([X_np.min(), X_np.max()])
                
                # Reconstructed
                axes[1, i].plot(recon_np[i])
                axes[1, i].set_title(f'Reconstructed {i+1}')
                axes[1, i].set_ylim([X_np.min(), X_np.max()])
            
            plt.tight_layout()
            
            # Save and display figure using consistent pattern
            if save_path:
                plt.savefig(save_path, dpi=300, bbox_inches='tight')
                logger.info(f"AutoEncoder reconstruction saved to: {save_path}")
            
            plt.show()
    
    def visualize_latent_space(self, X, y=None, save_path=None):
        """
        Visualize latent space using t-SNE or PCA
        
        Args:
            X: input data
            y: labels for coloring
            save_path: path to save plot
        """
        from sklearn.manifold import TSNE
        from sklearn.decomposition import PCA
        
        self.eval()
        
        with torch.no_grad():
            X_tensor = torch.tensor(X, dtype=torch.float32)
            latent = self.encode(X_tensor)
            latent_np = latent.numpy()
        
        # Use t-SNE if latent_dim > 2, otherwise use PCA
        if latent_np.shape[1] > 2:
            reducer = TSNE(n_components=2, random_state=42)
            latent_2d = reducer.fit_transform(latent_np)
        else:
            latent_2d = latent_np
        
        plt.figure(figsize=(10, 8))
        
        if y is not None:
            scatter = plt.scatter(latent_2d[:, 0], latent_2d[:, 1], c=y, cmap='tab10', alpha=0.7)
            plt.colorbar(scatter)
        else:
            plt.scatter(latent_2d[:, 0], latent_2d[:, 1], alpha=0.7)
        
        plt.title('Latent Space Visualization')
        plt.xlabel('Component 1')
        plt.ylabel('Component 2')
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
    
    def get_feature_importance(self, X, feature_names=None):
        """
        Calculate feature importance based on reconstruction error
        
        Args:
            X: input data
            feature_names: names of features
            
        Returns:
            importance: feature importance scores
        """
        self.eval()
        
        with torch.no_grad():
            X_tensor = torch.tensor(X, dtype=torch.float32)
            reconstructed, _ = self.forward(X_tensor)
            
            # Calculate reconstruction error per feature
            feature_errors = torch.mean((X_tensor - reconstructed)**2, dim=0)
            
            # Normalize to [0, 1]
            importance = feature_errors / torch.max(feature_errors)
            
            if feature_names is not None:
                importance_dict = dict(zip(feature_names, importance.numpy()))
                return importance_dict
            else:
                return importance.numpy()
