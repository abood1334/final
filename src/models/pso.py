"""
Particle Swarm Optimization (PSO) Implementation
Based on the paper: Optimized Detection of Cyber-Attacks on IoT Networks via Hybrid Deep Learning Models
"""

import numpy as np
import torch
import random
import logging
from typing import Dict, List, Tuple, Callable, Any
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

logger = logging.getLogger(__name__)

class Particle:
    """
    Particle class for PSO
    """
    
    def __init__(self, position: np.ndarray, velocity: np.ndarray, bounds: Dict[str, Tuple[float, float]]):
        """
        Initialize particle
        
        Args:
            position: current position of the particle
            velocity: current velocity of the particle
            bounds: bounds for each parameter
        """
        self.position = position.copy()
        self.velocity = velocity.copy()
        self.bounds = bounds
        self.best_position = position.copy()
        self.best_fitness = float('inf')
        self.fitness = float('inf')
    
    def update_velocity(self, global_best_position: np.ndarray, w: float, c1: float, c2: float, grad: np.ndarray | None = None, eta: float = 0.0):
        """
        Update particle velocity
        
        Args:
            global_best_position: global best position
            w: inertia weight
            c1: cognitive parameter
            c2: social parameter
        """
        r1 = np.random.random(self.position.shape)
        r2 = np.random.random(self.position.shape)
        
        cognitive = c1 * r1 * (self.best_position - self.position)
        social = c2 * r2 * (global_best_position - self.position)

        grad_term = -eta * grad if grad is not None else 0.0  # Gradient-guided component
        
        self.velocity = w * self.velocity + cognitive + social + grad_term
    
    def update_position(self):
        """Update particle position"""
        self.position += self.velocity
        
        # Apply bounds
        self._apply_bounds()
    
    def _apply_bounds(self):
        """Apply bounds to position"""
        for i, (param_name, (min_val, max_val)) in enumerate(self.bounds.items()):
            self.position[i] = np.clip(self.position[i], min_val, max_val)
    
    def update_best(self):
        """Update personal best if current fitness is better"""
        if self.fitness < self.best_fitness:
            self.best_fitness = self.fitness
            self.best_position = self.position.copy()

class PSO:
    """
    Particle Swarm Optimization implementation
    """
    
    def __init__(self, objective_function: Callable, bounds: Dict[str, Tuple[float, float]], 
                 swarm_size: int = 20, max_iterations: int = 100, w: float = 0.9, 
                 c1: float = 2.0, c2: float = 2.0, verbose: bool = True):
        """
        Initialize PSO
        
        Args:
            objective_function: function to optimize
            bounds: bounds for each parameter
            swarm_size: number of particles
            max_iterations: maximum number of iterations
            w: inertia weight
            c1: cognitive parameter
            c2: social parameter
            verbose: whether to print progress
        """
        self.objective_function = objective_function
        self.bounds = bounds
        self.swarm_size = swarm_size
        self.max_iterations = max_iterations
        self.w = w
        self.c1 = c1
        self.c2 = c2
        self.verbose = verbose
        
        # Parameter names and bounds
        self.param_names = list(bounds.keys())
        self.param_bounds = list(bounds.values())
        self.n_params = len(self.param_names)
        
        # Initialize particles
        self.particles = []
        self.global_best_position = None
        self.global_best_fitness = float('inf')
        
        # History
        self.fitness_history = []
        self.best_fitness_history = []
        
        self._initialize_particles()
    
    def _initialize_particles(self):
        """Initialize particles with random positions and velocities"""
        for _ in range(self.swarm_size):
            # Random position within bounds
            position = np.array([
                np.random.uniform(min_val, max_val) 
                for min_val, max_val in self.param_bounds
            ])
            
            # Random velocity
            velocity = np.array([
                np.random.uniform(-(max_val - min_val), (max_val - min_val)) 
                for min_val, max_val in self.param_bounds
            ]) * 0.1
            
            particle = Particle(position, velocity, self.bounds)
            self.particles.append(particle)
    
    def _evaluate_particles(self, *args, **kwargs):
        """Evaluate all particles"""
        for particle in self.particles:
            # Convert position to parameter dictionary
            params = dict(zip(self.param_names, particle.position))
            
            # Evaluate fitness
            try:
                particle.fitness = self.objective_function(params, *args, **kwargs)
            except Exception as e:
                if self.verbose:
                    logger.warning(f"Error evaluating particle: {e}")
                particle.fitness = float('inf')
            
            # Update personal best
            particle.update_best()
            
            # Update global best
            if particle.fitness < self.global_best_fitness:
                self.global_best_fitness = particle.fitness
                self.global_best_position = particle.position.copy()
    
    def _update_particles(self, grads: list[tuple[np.ndarray | None]] | None = None, eta: float = 0.0):
        """Update all particles with optional gradient guidance"""
        for idx, particle in enumerate(self.particles):
            grad_vec = None if grads is None else grads[idx]
            particle.update_velocity(self.global_best_position, self.w, self.c1, self.c2, grad_vec, eta)
            particle.update_position()
    
    def optimize(self, *args, **kwargs):
        """
        Run PSO optimization
        
        Args:
            *args: additional arguments for objective function
            **kwargs: additional keyword arguments for objective function
            
        Returns:
            best_params: best parameters found
            best_fitness: best fitness value
            history: optimization history
        """
        if self.verbose:
            logger.info(f"Starting PSO optimization with {self.swarm_size} particles for {self.max_iterations} iterations...")
        
        # Initial evaluation
        self._evaluate_particles(*args, **kwargs)
        
        for iteration in range(self.max_iterations):
            # Update particles
            self._update_particles()
            
            # Evaluate particles
            self._evaluate_particles(*args, **kwargs)
            
            # Record history
            current_fitnesses = [p.fitness for p in self.particles]
            self.fitness_history.append(current_fitnesses)
            self.best_fitness_history.append(self.global_best_fitness)
            
            # Log progress
            if self.verbose and (iteration + 1) % 10 == 0:
                logger.info(f"Iteration {iteration + 1}/{self.max_iterations}")
                logger.info(f"  Best fitness: {self.global_best_fitness:.6f}")
                logger.info(f"  Average fitness: {np.mean(current_fitnesses):.6f}")
                logger.debug(f"  Best parameters: {dict(zip(self.param_names, self.global_best_position))}")
        
        if self.verbose:
            logger.info("Optimization completed!")
            logger.info(f"Best fitness: {self.global_best_fitness:.6f}")
            logger.info(f"Best parameters: {dict(zip(self.param_names, self.global_best_position))}")
        
        return dict(zip(self.param_names, self.global_best_position)), self.global_best_fitness, {
            'fitness_history': self.fitness_history,
            'best_fitness_history': self.best_fitness_history
        }
    
    def visualize_convergence(self, save_path=None):
        """
        Visualize convergence of PSO
        
        Args:
            save_path: path to save plot
        """
        fig, axes = plt.subplots(1, 2, figsize=(15, 6))
        
        # Fitness history
        fitness_array = np.array(self.fitness_history)
        axes[0].plot(fitness_array.T, alpha=0.3, color='blue')
        axes[0].plot(self.best_fitness_history, color='red', linewidth=2, label='Best Fitness')
        axes[0].set_title('PSO Convergence')
        axes[0].set_xlabel('Iteration')
        axes[0].set_ylabel('Fitness')
        axes[0].legend()
        axes[0].grid(True)
        
        # Best fitness history
        axes[1].plot(self.best_fitness_history, color='red', linewidth=2)
        axes[1].set_title('Best Fitness Over Time')
        axes[1].set_xlabel('Iteration')
        axes[1].set_ylabel('Best Fitness')
        axes[1].grid(True)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
    
    def get_parameter_importance(self):
        """
        Get parameter importance based on sensitivity analysis
        
        Returns:
            importance: parameter importance scores
        """
        # Calculate variance in each parameter across particles
        positions = np.array([p.position for p in self.particles])
        variances = np.var(positions, axis=0)
        
        # Normalize to [0, 1]
        importance = variances / np.max(variances)
        
        return dict(zip(self.param_names, importance))

class AdaptivePSO(PSO):
    """
    Adaptive PSO with dynamic parameter adjustment
    """
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.w_min = 0.4
        self.w_max = 0.9
        self.c1_max = 2.5
        self.c1_min = 0.5
        self.c2_max = 2.5
        self.c2_min = 0.5
        
        # Initialize stagnation tracking (fixes AttributeError)
        self.stagnation_counter = 0
        self.stagnation_threshold = 5
        self.eta_init = 1e-2
        self.eta_min = 1e-4
    
    def _update_parameters(self, iteration):
        """Update PSO parameters adaptively"""
        # Adaptive inertia weight
        self.w = self.w_max - (self.w_max - self.w_min) * (iteration / self.max_iterations)
        
        # Adaptive cognitive and social parameters
        self.c1 = self.c1_max - (self.c1_max - self.c1_min) * (iteration / self.max_iterations)
        self.c2 = self.c2_min + (self.c2_max - self.c2_min) * (iteration / self.max_iterations)
    
    def _compute_eta(self):
        """Adaptive learning rate coefficient for gradient term."""
        progress = min(1.0, self.stagnation_counter / self.stagnation_threshold)
        return self.eta_init * (1.0 - progress) + self.eta_min * progress

    def optimize(self, *args, objective_grad: Callable | None = None, **kwargs):
        """Run adaptive PSO optimization"""
        if self.verbose:
            logger.info("Starting Adaptive PSO optimization...")
        
        # Initial evaluation
        self._evaluate_particles(*args, **kwargs)
        
        # Stagnation tracking (already initialized in __init__, but ensure it's set here too)
        if not hasattr(self, 'stagnation_counter'):
            self.stagnation_counter = 0
        if not hasattr(self, 'stagnation_threshold'):
            self.stagnation_threshold = 5  # per paper
        if not hasattr(self, 'eta_init'):
            self.eta_init = 1e-2
        if not hasattr(self, 'eta_min'):
            self.eta_min = 1e-4

        for iteration in range(self.max_iterations):
            # Update parameters (w, c1, c2)
            self._update_parameters(iteration)

            # Compute gradients if function provided
            grads = []
            if objective_grad is not None:
                for p in self.particles:
                    grad_dict = objective_grad(dict(zip(self.param_names, p.position)), *args, **kwargs)
                    grads.append(np.array([grad_dict[name] for name in self.param_names]))
            else:
                grads = [None] * len(self.particles)

            eta = self._compute_eta()

            # Update particles with gradient guidance
            self._update_particles(grads, eta)

            # Evaluate particles
            self._evaluate_particles(*args, **kwargs)

            # Stagnation check
            if self.best_fitness_history and abs(self.global_best_fitness - self.best_fitness_history[-1]) < 1e-6:
                self.stagnation_counter += 1
            else:
                self.stagnation_counter = 0

            if self.stagnation_counter >= self.stagnation_threshold:
                # Reinitialize 20% worst particles around global best
                num_reinit = max(1, int(0.2 * self.swarm_size))
                worst_particles = sorted(self.particles, key=lambda p: p.fitness, reverse=True)[:num_reinit]
                for wp in worst_particles:
                    perturb = np.random.uniform(-0.1, 0.1, size=self.n_params)
                    wp.position = self.global_best_position + perturb
                    wp._apply_bounds()
                    wp.velocity = np.zeros_like(wp.velocity)
                self.stagnation_counter = 0
            
            # Record history
            current_fitnesses = [p.fitness for p in self.particles]
            self.fitness_history.append(current_fitnesses)
            self.best_fitness_history.append(self.global_best_fitness)
            
            # Log progress
            if self.verbose and (iteration + 1) % 10 == 0:
                logger.info(f"Iteration {iteration + 1}/{self.max_iterations}")
                logger.info(f"  w={self.w:.3f}, c1={self.c1:.3f}, c2={self.c2:.3f}")
                logger.info(f"  Best fitness: {self.global_best_fitness:.6f}")
        
        return dict(zip(self.param_names, self.global_best_position)), self.global_best_fitness, {
            'fitness_history': self.fitness_history,
            'best_fitness_history': self.best_fitness_history
        }

def create_hybrid_model_bounds(config):
    """
    Create parameter bounds for hybrid model optimization
    
    Args:
        config: configuration dictionary
        
    Returns:
        bounds: parameter bounds dictionary
    """
    bounds = {}
    
    # SOM parameters
    bounds['som_size'] = tuple(config['pso']['bounds']['som_size'])
    bounds['som_learning_rate'] = (0.01, 0.5)
    bounds['som_sigma'] = (0.5, 2.0)
    
    # AutoEncoder parameters
    bounds['ae_latent_dim'] = tuple(config['pso']['bounds']['ae_latent'])
    bounds['ae_learning_rate'] = tuple(config['pso']['bounds']['learning_rate'])
    bounds['ae_sparsity_penalty'] = (1e-6, 1e-3)
    bounds['ae_l2_penalty'] = (1e-6, 1e-3)
    
    # DBN parameters
    bounds['dbn_hidden_dim'] = tuple(config['pso']['bounds']['dbn_hidden'])
    bounds['dbn_learning_rate'] = tuple(config['pso']['bounds']['learning_rate'])
    
    # Attention parameters
    bounds['attention_reduction_ratio'] = (4, 16)
    
    # Loss weights
    bounds['lambda_ae'] = tuple(config['pso']['bounds']['lambda_ae'])
    bounds['lambda_som'] = tuple(config['pso']['bounds']['lambda_som'])
    bounds['lambda_ce'] = tuple(config['pso']['bounds']['lambda_ce'])
    
    return bounds

def optimize_hybrid_model(objective_function, config, use_adaptive=True, **kwargs):
    """
    Optimize hybrid model using PSO
    
    Args:
        objective_function: function to optimize
        config: configuration dictionary
        use_adaptive: whether to use adaptive PSO
        **kwargs: additional arguments for objective function
        
    Returns:
        best_params: best parameters found
        best_fitness: best fitness value
        history: optimization history
    """
    # Create bounds
    bounds = create_hybrid_model_bounds(config)
    
    # Create PSO optimizer
    if use_adaptive:
        pso = AdaptivePSO(
            objective_function=objective_function,
            bounds=bounds,
            swarm_size=config['pso']['swarm_size'],
            max_iterations=config['pso']['max_iterations'],
            w=config['pso']['w'],
            c1=config['pso']['c1'],
            c2=config['pso']['c2'],
            verbose=True
        )
    else:
        pso = PSO(
            objective_function=objective_function,
            bounds=bounds,
            swarm_size=config['pso']['swarm_size'],
            max_iterations=config['pso']['max_iterations'],
            w=config['pso']['w'],
            c1=config['pso']['c1'],
            c2=config['pso']['c2'],
            verbose=True
        )
    
    # Run optimization
    best_params, best_fitness, history = pso.optimize(**kwargs)
    
    # Visualize convergence
    pso.visualize_convergence()
    
    return best_params, best_fitness, history
