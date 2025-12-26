"""
Self-Organizing Map (SOM) Implementation
Based on the paper: Optimized Detection of Cyber-Attacks on IoT Networks via Hybrid Deep Learning Models
"""

import numpy as np
import torch
import torch.nn as nn
import logging
import matplotlib.pyplot as plt
from sklearn.metrics import pairwise_distances
from tqdm import tqdm
import warnings
warnings.filterwarnings('ignore')

logger = logging.getLogger(__name__)

class SOM(nn.Module):
    """
    Self-Organizing Map implementation using PyTorch
    """
    
    def __init__(self, map_size, input_dim, learning_rate=0.1, sigma=1.0, decay_function='exponential', lattice: str = 'square'):
        """
        Initialize SOM
        
        Args:
            map_size: tuple (height, width) of the SOM grid
            input_dim: dimension of input data
            learning_rate: initial learning rate
            sigma: initial neighborhood radius
            decay_function: type of decay ('exponential', 'linear', 'inverse')
            lattice: neighborhood topology ('square' or 'hex')
        """
        super(SOM, self).__init__()
        
        self.map_size = map_size
        self.input_dim = input_dim
        self.learning_rate = learning_rate
        self.sigma = sigma
        self.decay_function = decay_function
        self.lattice = lattice
        
        # Weights of neurons (N, D)
        self.weights = nn.Parameter(torch.randn(map_size[0] * map_size[1], input_dim))
        
        # Register non-trainable buffers so they move with .to(device)
        # coords: offset grid coordinates for visualization
        coords_offset = self._create_offset_grid()
        self.register_buffer('coords', coords_offset)  # (N, 2)
        
        # Distance matrix per lattice type
        if self.lattice == 'hex':
            axial_coords = self._create_axial_coords()
            distance_matrix = self._compute_hex_distance_matrix(axial_coords)
        else:
            distance_matrix = self._compute_euclidean_distance_matrix(coords_offset)
        self.register_buffer('distance_matrix', distance_matrix)  # (N, N)
        
        adjacency_matrix = self._build_adjacency_matrix(distance_matrix)
        self.register_buffer('adjacency_matrix', adjacency_matrix)  # (N, N), bool
        
    def _create_offset_grid(self):
        """Create offset coordinate grid for visualization and square lattice."""
        coords = []
        for i in range(self.map_size[0]):
            for j in range(self.map_size[1]):
                coords.append([i, j])
        return torch.tensor(coords, dtype=torch.float32)
    
    def _create_axial_coords(self):
        """Create axial coordinates (q, r) for hex lattice using odd-r offset to axial conversion.
        Reference: https://www.redblobgames.com/grids/hex-grids/#coordinates
        """
        q_list = []
        r_list = []
        for i in range(self.map_size[0]):  # row (r)
            for j in range(self.map_size[1]):  # col
                # odd-r offset -> axial
                q = j - ((i - (i & 1)) // 2)
                r = i
                q_list.append(q)
                r_list.append(r)
        axial = torch.stack([torch.tensor(q_list, dtype=torch.float32),
                             torch.tensor(r_list, dtype=torch.float32)], dim=1)
        return axial  # (N, 2) -> (q, r)

    def _get_neighborhood_function(self, distances, sigma):
        """Calculate neighborhood function (Gaussian)"""
        return torch.exp(-distances**2 / (2 * sigma**2))
    
    def _compute_euclidean_distance_matrix(self, coords):
        """Compute pairwise Euclidean distances between offset coordinates (square lattice)."""
        coords0 = coords.unsqueeze(0)              # (1, N, 2)
        coords1 = coords.unsqueeze(1)              # (N, 1, 2)
        distances = torch.sqrt(torch.sum((coords0 - coords1) ** 2, dim=2))  # (N, N)
        return distances

    def _compute_hex_distance_matrix(self, axial_coords):
        """Compute pairwise hex distances using axial coordinates.
        Hex distance between (q1,r1) and (q2,r2) equals cube distance with x=q, z=r, y=-x-z.
        """
        q = axial_coords[:, 0]
        r = axial_coords[:, 1]
        x = q
        z = r
        y = -x - z

        # Broadcast to compute |dx|, |dy|, |dz|
        dx = (x.unsqueeze(0) - x.unsqueeze(1)).abs()
        dy = (y.unsqueeze(0) - y.unsqueeze(1)).abs()
        dz = (z.unsqueeze(0) - z.unsqueeze(1)).abs()
        distances = torch.max(torch.max(dx, dy), dz)
        return distances
    
    def _build_adjacency_matrix(self, distance_matrix):
        """Build adjacency matrix per lattice (exclude self)."""
        if self.lattice == 'hex':
            # Neighbors are hex cells at distance exactly 1
            adjacency = (distance_matrix == 1)
        else:
            # 8-connected grid neighbors within sqrt(2)
            adjacency = (distance_matrix <= (np.sqrt(2.0) + 1e-6)) & (distance_matrix > 0)
        return adjacency
    
    def _get_distance_matrix(self):
        """Return precomputed distance matrix between neurons (grid-based)."""
        return self.distance_matrix
    
    def _find_bmu(self, x):
        """Find Best Matching Unit (BMU) for input x"""
        # Calculate distances between input and all weights
        distances = torch.norm(self.weights - x.unsqueeze(0), dim=1)
        bmu_idx = torch.argmin(distances)
        return bmu_idx, distances[bmu_idx]
    
    def _get_decay_factor(self, epoch, max_epochs):
        """Calculate decay factor based on epoch"""
        if self.decay_function == 'exponential':
            return np.exp(-epoch / max_epochs)
        elif self.decay_function == 'linear':
            return 1 - (epoch / max_epochs)
        elif self.decay_function == 'inverse':
            return 1 / (1 + epoch)
        else:
            return 1.0
    
    def forward(self, x):
        """
        Forward pass: find BMU and return features
        
        Args:
            x: input tensor (batch_size, input_dim)
            
        Returns:
            bmu_indices: indices of BMUs (batch_size,)
            bmu_distances: distances to BMUs (batch_size,)
            som_features: SOM features (batch_size, 3) [bmu_idx_norm, bmu_dist_norm, u_matrix_error_norm]
        """
        device = x.device
        # Distances from each sample to all neuron weights: (B, N)
        # torch.cdist is vectorized and efficient on GPU
        distances = torch.cdist(x, self.weights)
        
        # BMU per sample
        bmu_distances, bmu_indices = torch.min(distances, dim=1)  # (B,), (B,)
        
        # U-matrix error per sample: mean distance to neighbors of BMU using adjacency
        neighbor_mask = self.adjacency_matrix[bmu_indices]        # (B, N), bool
        neighbor_counts = neighbor_mask.sum(dim=1).clamp_min(1)   # (B,)
        u_matrix_errors = (distances * neighbor_mask.float()).sum(dim=1) / neighbor_counts  # (B,)
        
        # Normalize features (numerically stable)
        # NOTE: This uses per-batch normalization which may cause inconsistency across batches.
        # For production use, consider using running statistics or global normalization factors
        # computed during training. However, for SOM, batch normalization is often acceptable
        # as the features are relative measures of similarity.
        n_neurons = self.map_size[0] * self.map_size[1]
        bmu_indices_norm = bmu_indices.float() / max(n_neurons - 1, 1)
        bmu_distances_norm = bmu_distances / bmu_distances.max().clamp_min(1e-8)
        u_matrix_errors_norm = u_matrix_errors / u_matrix_errors.max().clamp_min(1e-8)
        
        som_features = torch.stack([bmu_indices_norm, bmu_distances_norm, u_matrix_errors_norm], dim=1)  # (B, 3)
        return bmu_indices, bmu_distances, som_features

    def encode_soft(self, x: torch.Tensor, tau: float = 1.0) -> torch.Tensor:
        """
        Compute a soft assignment code over SOM neurons for each sample.

        Args:
            x: input tensor (batch_size, input_dim)
            tau: temperature parameter for softmax (lower -> sharper)

        Returns:
            codes: tensor (batch_size, num_neurons) where rows sum to 1
        """
        # Distances to all neuron weights (B, N)
        distances = torch.cdist(x, self.weights)
        tau = max(float(tau), 1e-6)
        # Soft one-hot on BMU neighborhood (lower tau -> sharper assignment)
        codes = torch.softmax(-distances / tau, dim=1)
        return codes
    
    def _calculate_u_matrix_error(self, x, bmu_indices, distances=None):
        """Calculate U-Matrix error for each sample using precomputed adjacency.
        
        Args:
            x: tensor (B, D)
            bmu_indices: tensor (B,) long
            distances: optional tensor (B, N) to reuse; if None it will be computed
        """
        if distances is None:
            distances = torch.cdist(x, self.weights)  # (B, N)
        neighbor_mask = self.adjacency_matrix[bmu_indices]        # (B, N), bool
        neighbor_counts = neighbor_mask.sum(dim=1).clamp_min(1)   # (B,)
        u_matrix_errors = (distances * neighbor_mask.float()).sum(dim=1) / neighbor_counts
        return u_matrix_errors
    
    def train_step(self, x, epoch, max_epochs):
        """
        Single training step (vectorized)
        
        Args:
            x: input batch (batch_size, input_dim)
            epoch: current epoch
            max_epochs: total number of epochs
        """
        # Decay schedules
        lr_decay = self._get_decay_factor(epoch, max_epochs)
        sigma_decay = self._get_decay_factor(epoch, max_epochs)
        
        current_lr = float(self.learning_rate) * float(lr_decay)
        current_sigma = float(self.sigma) * float(sigma_decay)
        current_sigma = max(current_sigma, 1e-6)
        
        # Compute BMUs for the batch
        distances = torch.cdist(x, self.weights)              # (B, N)
        bmu_distances, bmu_indices = torch.min(distances, dim=1)  # (B,), (B,)
        
        # Neighborhoods for each BMU over all neurons: (B, N)
        distances_to_bmu = self.distance_matrix[bmu_indices]  # (B, N)
        neighborhood = torch.exp(-(distances_to_bmu ** 2) / (2.0 * (current_sigma ** 2)))  # (B, N)
        
        # Residuals between each sample and each neuron weight: (B, N, D)
        residuals = x.unsqueeze(1) - self.weights.unsqueeze(0)
        
        # Aggregate updates over batch: (N, D)
        delta_w = current_lr * (neighborhood.unsqueeze(-1) * residuals).sum(dim=0)
        
        # Safe in-place update without tracking gradients
        with torch.no_grad():
            self.weights.add_(delta_w)
    
    def fit(self, X, epochs=100, batch_size=128, verbose=True):
        """
        Train SOM on data
        
        Args:
            X: input data (n_samples, input_dim)
            epochs: number of training epochs
            batch_size: batch size for training
            verbose: whether to print progress
        """
        # Ensure tensor is on the same device as weights
        X_tensor = torch.as_tensor(X, dtype=torch.float32, device=self.weights.device)
        n_samples = X_tensor.shape[0]
        
        if verbose:
            logger.info(f"Training SOM for {epochs} epochs...")
        
        pbar = tqdm(range(epochs), desc="Training SOM", unit="epoch") if verbose else range(epochs)
        
        for epoch in pbar:
            indices = torch.randperm(n_samples, device=X_tensor.device)
            X_shuffled = X_tensor.index_select(0, indices)
            
            for i in range(0, n_samples, batch_size):
                batch = X_shuffled[i:i+batch_size]
                self.train_step(batch, epoch, epochs)
            
            if verbose:
                current_lr = self.learning_rate * self._get_decay_factor(epoch, epochs)
                if hasattr(pbar, "set_postfix"):
                    pbar.set_postfix({'Epoch': f'{epoch + 1}/{epochs}', 'LR': f'{current_lr:.4f}'})
    
    def transform(self, X):
        """
        Transform data using trained SOM
        
        Args:
            X: input data (n_samples, input_dim)
            
        Returns:
            som_features: SOM features (n_samples, 3)
        """
        X_tensor = torch.tensor(X, dtype=torch.float32)
        with torch.no_grad():
            _, _, som_features = self.forward(X_tensor)
        return som_features.numpy()
    
    def get_u_matrix(self):
        """Get U-Matrix for visualization"""
        u_matrix = np.zeros(self.map_size)
        
        for i in range(self.map_size[0]):
            for j in range(self.map_size[1]):
                idx = i * self.map_size[1] + j
                weight = self.weights[idx].detach().numpy()
                
                # Calculate average distance to neighbors
                neighbor_distances = []
                for di in [-1, 0, 1]:
                    for dj in [-1, 0, 1]:
                        if di == 0 and dj == 0:
                            continue
                        ni, nj = i + di, j + dj
                        if 0 <= ni < self.map_size[0] and 0 <= nj < self.map_size[1]:
                            neighbor_idx = ni * self.map_size[1] + nj
                            neighbor_weight = self.weights[neighbor_idx].detach().numpy()
                            dist = np.linalg.norm(weight - neighbor_weight)
                            neighbor_distances.append(dist)
                
                u_matrix[i, j] = np.mean(neighbor_distances) if neighbor_distances else 0
        
        return u_matrix
    
    def visualize(self, X=None, y=None, save_path=None):
        """
        Visualize SOM with U-Matrix and data points
        
        Args:
            X: input data for visualization
            y: labels for coloring
            save_path: path to save plot
        """
        fig, axes = plt.subplots(1, 2, figsize=(15, 6))
        
        # U-Matrix
        u_matrix = self.get_u_matrix()
        im1 = axes[0].imshow(u_matrix, cmap='hot', interpolation='nearest')
        axes[0].set_title('U-Matrix')
        axes[0].set_xlabel('Width')
        axes[0].set_ylabel('Height')
        plt.colorbar(im1, ax=axes[0])
        
        if X is not None and y is not None:
            # Data points on SOM
            bmu_indices, _, _ = self.forward(torch.tensor(X, dtype=torch.float32))
            bmu_coords = self.coords[bmu_indices].numpy()
            
            scatter = axes[1].scatter(bmu_coords[:, 1], bmu_coords[:, 0], c=y, cmap='tab10', alpha=0.7)
            axes[1].set_title('Data Points on SOM')
            axes[1].set_xlabel('Width')
            axes[1].set_ylabel('Height')
            axes[1].set_xlim(-0.5, self.map_size[1] - 0.5)
            axes[1].set_ylim(-0.5, self.map_size[0] - 0.5)
            axes[1].invert_yaxis()
            plt.colorbar(scatter, ax=axes[1])
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
    
    def get_anomaly_scores(self, X, use_all_features=True):
        """
        Enhanced anomaly detection using all SOM features.
        
        Args:
            X: input data (n_samples, input_dim) - numpy array or tensor
            use_all_features: إذا True، يستخدم جميع الميزات الثلاث، وإلا يستخدم BMU distance فقط
            
        Returns:
            anomaly_scores: anomaly scores (n_samples,)
        """
        # تحويل إلى tensor إذا لزم الأمر
        if isinstance(X, np.ndarray):
            X_tensor = torch.tensor(X, dtype=torch.float32)
            return_numpy = True
        else:
            X_tensor = X
            return_numpy = False
        
        # التأكد من أن X_tensor على نفس device مع weights
        if hasattr(self, 'weights'):
            X_tensor = X_tensor.to(self.weights.device)
        
        with torch.no_grad():
            _, bmu_distances, som_features = self.forward(X_tensor)
            # som_features: (B, 3) = [bmu_idx_norm, bmu_dist_norm, u_matrix_error_norm]
        
        if use_all_features and som_features.size(1) >= 3:
            # استخراج الميزات الثلاث
            bmu_dist_norm = som_features[:, 1]  # مسافة عن BMU (normalized)
            u_matrix_error_norm = som_features[:, 2]  # خطأ U-matrix (normalized)
            bmu_idx_norm = som_features[:, 0]  # موقع BMU في الخريطة
            
            # 1. BMU Distance Score (المسافة عن أقرب خلية)
            # كلما زادت المسافة = كلما كان الشذوذ أكبر
            distance_score = bmu_dist_norm.clone()
            
            # 2. U-Matrix Error Score (استقرار المنطقة في الخريطة)
            # المناطق غير المستقرة = شاذة
            u_matrix_score = u_matrix_error_norm.clone()
            
            # 3. Margin Score (موقع في الخريطة)
            # الخلايا الهامشية (على الحواف) قد تكون شاذة
            margin_score = torch.minimum(bmu_idx_norm, 1.0 - bmu_idx_norm)
            margin_score = 1.0 - margin_score  # حواف = قيم عالية
            
            # Normalize كل score إلى [0, 1] بشكل مستقل
            def normalize_tensor(tensor):
                tensor_min = tensor.min()
                tensor_max = tensor.max()
                if tensor_max > tensor_min:
                    return (tensor - tensor_min) / (tensor_max - tensor_min + 1e-8)
                return tensor
            
            distance_score = normalize_tensor(distance_score)
            u_matrix_score = normalize_tensor(u_matrix_score)
            margin_score = normalize_tensor(margin_score)
            
            # دمج الميزات الثلاث بأوزان
            # يمكن تعديل الأوزان حسب التجربة
            weight_distance = 0.5   # الأهم: المسافة عن BMU
            weight_u_matrix = 0.3   # متوسط: استقرار المنطقة
            weight_margin = 0.2     # أقل: موقع في الخريطة
            
            anomaly_scores = (weight_distance * distance_score + 
                            weight_u_matrix * u_matrix_score + 
                            weight_margin * margin_score)
            
            if return_numpy:
                return anomaly_scores.cpu().numpy()
            return anomaly_scores
        else:
            # الطريقة القديمة (BMU distance فقط)
            max_dist = torch.max(bmu_distances)
            anomaly_scores = bmu_distances / max_dist if max_dist > 0 else bmu_distances
            
            if return_numpy:
                return anomaly_scores.cpu().numpy()
            return anomaly_scores
