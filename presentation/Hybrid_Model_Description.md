# Hybrid Deep Learning Model Architecture Description
## وصف تفصيلي للنموذج المقترح - للرسم الاحترافي

---

## 📋 MODEL OVERVIEW

**Model Name:** Hybrid Deep Learning Model for IoT Intrusion Detection

**Architecture Type:** Sequential Pipeline with Parallel Components

**Components:** 5 Integrated Components
1. Autoencoder (AE)
2. Self-Organizing Map (SOM)
3. Attention Mechanism
4. Deep Belief Network (DBN)
5. Particle Swarm Optimization (PSO)

**Pipeline Flow:** Autoencoder → SOM → Attention → DBN → Output

---

## 🔄 DATA FLOW OVERVIEW

```
Input Features (x ∈ R^d)
    ↓
[Autoencoder] → Latent Space (z ∈ R^32)
    ↓                    ↓
[SOM] ←───────────┐  [Attention]
    ↓              │      ↓
SOM Features       │  Weighted Features (h̃)
    ↓              │      ↓
    └──────────────┴──→ [DBN] → Class Probabilities (p ∈ R^K)
                              ↓
                         Output: Attack Type Classification
```

---

## 🧠 COMPONENT 1: AUTOENCODER (AE)

### **Architecture:**
**Type:** Symmetric Encoder-Decoder

**Encoder Path:**
```
Input (x) → FC Layer 1 (128) → ReLU → FC Layer 2 (64) → ReLU → Latent Space (32)
Dimensions: d → 128 → 64 → 32
```

**Decoder Path:**
```
Latent Space (32) → FC Layer 1 (64) → ReLU → FC Layer 2 (128) → ReLU → Output (x̂)
Dimensions: 32 → 64 → 128 → d
```

### **Mathematical Formulation:**
- **Encoder:** `z = f_enc(x; θ_enc) ∈ R^32`
- **Decoder:** `x̂ = f_dec(z; θ_dec)`
- **Reconstruction Loss:** `L_rec = (1/N) Σ ||x^(n) - x̂^(n)||²`

### **Regularization:**
- **L2 Weight Decay:** λ_L2 = 10⁻⁴
- **Dropout:** p = 0.2 (on hidden layers)
- **Total AE Loss:** `L_AE = L_rec + λ_L2·||θ||²₂`

### **Function:**
- Dimensionality reduction: Compresses high-dimensional input (d features) to compact latent space (32 dimensions)
- Feature extraction: Learns discriminative representations
- Noise reduction: Filters irrelevant information

### **Output:**
- **Latent Representation:** z ∈ R^32 (compressed features)
- **Reconstructed Input:** x̂ (for loss calculation)

### **Visual Description:**
- **Shape:** Funnel (Encoder narrows down) → Bottleneck (Latent Space) → Inverted Funnel (Decoder expands)
- **Color:** Soft Teal (#3FA7A1)
- **Icons:** Compression/Funnel icon for Encoder, Expansion icon for Decoder

---

## 🗺️ COMPONENT 2: SELF-ORGANIZING MAP (SOM)

### **Architecture:**
**Type:** 2D Grid of Neurons

**Grid Configuration:**
- **Size:** 10×10 grid (100 neurons total)
- **Optimization Range:** [10, 20] via PSO
- **Topology:** Rectangular/Hexagonal lattice
- **Each Neuron:** Weight vector w_i ∈ R^32 (matches latent space dimension)

### **Mathematical Formulation:**

**BMU Selection:**
```
c = arg min_i ||z - w_i||_2
```
- Finds the Best Matching Unit (closest neuron) to input z

**Neighborhood Function:**
```
h_ci(t) = exp(-d_grid²(c,i) / (2σ²(t)))
```
- Gaussian function that decays with grid distance
- σ(t): Time-dependent neighborhood radius (decays over epochs)

**Weight Update:**
```
w_i(t+1) = w_i(t) + α(t)·h_ci(t)·(z - w_i(t))
```
- α(t): Learning rate (starts at 0.01, decays linearly)
- Updates BMU and neighboring neurons

### **Output Features:**
1. **BMU Index:** c (which neuron matches best)
2. **BMU Distance:** ||z - w_c||_2 (quantization error)
3. **U-matrix Statistic:** Average distance to neighboring weights (topological smoothness)

### **SOM Loss:**
```
L_SOM = α·(1/N)Σ d_BMU^(n) + β·(1/N)Σ u^(n)
```
- Penalizes large BMU distances
- Encourages well-structured map topology

### **Function:**
- Topological clustering: Groups similar patterns together
- Unsupervised learning: No labels required
- Preserves spatial relationships: Similar inputs map to nearby neurons

### **Visual Description:**
- **Shape:** 10×10 grid of squares (100 cells)
- **Color:** Soft Teal (#3FA7A1)
- **Highlight:** BMU cell in bright color, neighborhood in gradient
- **Icons:** Grid/Map icon

---

## 👁️ COMPONENT 3: ATTENTION MECHANISM

### **Architecture:**
**Type:** Channel-wise Attention (Squeeze-and-Excitation style)

**Pipeline:**
```
Input Features (h ∈ R^50)
    ↓
[Global Average Pooling] → Summary Vector (50-dim)
    ↓
[Bottleneck Network]
    ├─→ FC1: 50 → 6 (with ReLU)
    └─→ FC2: 6 → 50 (with ReLU)
    ↓
[Sigmoid Activation] → Attention Weights (s ∈ [0,1]^50)
    ↓
[Element-wise Multiplication] → Weighted Features (h̃ = s ⊙ h)
```

### **Mathematical Formulation:**

**Global Pooling:**
```
g = (1/d) Σ h_i  (global average)
```

**Bottleneck Network:**
```
s = σ(W₂·δ(W₁·g))
```
- W₁: FC layer (50 → 6), reduction ratio r = 8
- δ: ReLU activation
- W₂: FC layer (6 → 50)
- σ: Sigmoid activation

**Weighted Output:**
```
h̃ = s ⊙ h  (element-wise multiplication)
```

### **Parameters:**
- **Input Dimension:** 50 (latent features)
- **Reduction Ratio:** r = 8 (optimized via PSO in range [4, 16])
- **Bottleneck Dimension:** 50/r = 6
- **Output Dimension:** 50 (same as input)

### **Function:**
- Feature weighting: Emphasizes important features, suppresses irrelevant ones
- Data-dependent selection: Adapts to each input sample
- Global context: Considers all features when computing weights

### **Visual Description:**
- **Shape:** Horizontal flow (5 stages)
- **Color:** Soft Teal (#3FA7A1)
- **Icons:** Eye/Focus icon
- **Special:** Show attention weights as bar chart visualization

---

## 🔬 COMPONENT 4: DEEP BELIEF NETWORK (DBN)

### **Architecture:**
**Type:** Stacked Restricted Boltzmann Machines (RBMs) + Classifier

**Structure:**
```
Input Features (50-dim)
    ↓
[RBM Layer 1] → 256 hidden units
    ↓
[RBM Layer 2] → 128 hidden units
    ↓
[RBM Layer 3] → 64 hidden units
    ↓
[Softmax Classifier] → K classes (K = 2 for binary, 5-34 for multi-class)
```

### **RBM Energy Function:**
```
E(v,h) = -aᵀv - bᵀh - vᵀWh
```
- v: Visible layer (input)
- h: Hidden layer
- W: Weight matrix
- a, b: Bias vectors

### **Training Process:**

**Phase 1: Pre-training (Unsupervised)**
- Each RBM trained independently using Contrastive Divergence (CD)
- Training epochs: 50 per RBM
- Learns hierarchical feature representations

**Phase 2: Fine-tuning (Supervised)**
- Full network trained end-to-end
- Loss: Cross-Entropy `L_CE = -Σ y_k·log(p_k)`
- Training epochs: 100
- Optimizes classification accuracy

### **Classification Output:**
```
p = (p₁, p₂, ..., p_K)  (probability distribution over K classes)
```

### **Function:**
- Hierarchical learning: Captures complex dependencies across multiple levels
- Probabilistic modeling: Incorporates uncertainty in predictions
- Multi-scale pattern recognition: From low-level features to high-level behaviors

### **Visual Description:**
- **Shape:** Vertical stack (narrowing from top to bottom)
- **Color:** Soft Teal (#3FA7A1) for RBMs, Dark Teal for Classifier
- **Icons:** Stack/Layers icon
- **Special:** Show bidirectional connections in RBMs (visible ↔ hidden)

---

## 🐝 COMPONENT 5: PARTICLE SWARM OPTIMIZATION (PSO)

### **Algorithm:**
**Type:** Metaheuristic Optimization

**Swarm Configuration:**
- **Swarm Size:** 40 particles
- **Max Iterations:** 30
- **Each Particle:** Represents a hyperparameter configuration

### **Mathematical Formulation:**

**Velocity Update:**
```
v_i(t+1) = ω·v_i(t) + c₁·r₁·(p_i - x_i(t)) + c₂·r₂·(g - x_i(t))
```

**Position Update:**
```
x_i(t+1) = x_i(t) + v_i(t+1)
```

**Parameters:**
- ω: Inertia weight (starts at 0.7, decays to 0.3)
- c₁, c₂: Cognitive and social coefficients (both = 1.5)
- r₁, r₂: Random values ~ U(0,1)
- p_i: Personal best position of particle i
- g: Global best position of entire swarm

### **Hyperparameters Optimized:**

1. **SOM:**
   - Map size: [10, 20]
   - Learning rate: [0.001, 0.1]
   - Neighborhood radius: [1.0, 5.0]

2. **Autoencoder:**
   - Latent dimension: [64, 256]
   - L2 regularization: [10⁻⁵, 10⁻³]

3. **DBN:**
   - First layer size: [64, 512]
   - Learning rate: [0.0005, 0.01]

4. **Attention:**
   - Reduction ratio: [4, 16]

5. **Loss Weights:**
   - λ_AE: [0.1, 1.0]
   - λ_SOM: [0.1, 1.0]
   - λ_CE: [1.0, 2.0]

### **Objective Function:**
```
F(x) = α·Accuracy(x) + β·F1_macro(x) - δ·False_Positive_Rate(x)
```
- α, β, δ: Weight coefficients
- Maximizes accuracy and F1-score while minimizing false positives

### **Function:**
- Systematic hyperparameter search: Explores high-dimensional space efficiently
- Multi-objective optimization: Balances multiple performance metrics
- Reproducible: Provides optimal configuration for model training

### **Visual Description:**
- **Shape:** Flowchart with decision diamonds
- **Color:** Dark Blue (#1F3C88)
- **Icons:** Swarm/Optimization icon
- **Connections:** Dashed lines to all other components (shows optimization control)

---

## 🔗 COMPONENT INTERACTIONS

### **Sequential Flow:**
1. **Autoencoder** processes input → produces latent z
2. **SOM** operates on z → produces clustering features
3. **Attention** operates on z (parallel to SOM) → produces weighted features
4. **DBN** processes weighted features → produces class probabilities

### **Parallel Processing:**
- **SOM** and **Attention** both operate on the same latent space z
- They process in parallel but serve different purposes:
  - SOM: Topological clustering
  - Attention: Feature weighting

### **PSO Control:**
- **PSO** optimizes hyperparameters for all components
- Connected to all components via dashed lines (optimization control)
- Runs before training to find optimal configuration

---

## 📊 COMPOUND LOSS FUNCTION

### **Total Loss:**
```
L_total = λ_CE·L_CE + λ_AE(t)·L_AE + λ_SOM·L_SOM
```

**Components:**
1. **Classification Loss (L_CE):**
   - Cross-Entropy: `L_CE = -Σ y_k·log(p_k)`
   - Weight: λ_CE = 1.0

2. **Autoencoder Loss (L_AE):**
   - Reconstruction: `L_rec = (1/N)Σ ||x - x̂||²`
   - Regularization: `L_reg = λ_L2·||θ||²₂`
   - Total: `L_AE = L_rec + L_reg`
   - Weight: λ_AE = 0.5 (may decay: λ_AE(t) = λ_AE(0)·exp(-γt))

3. **SOM Loss (L_SOM):**
   - BMU Distance: `(1/N)Σ d_BMU`
   - Topological: `(1/N)Σ u` (U-matrix)
   - Total: `L_SOM = α·d_BMU + β·u`
   - Weight: λ_SOM = 0.5

**Loss Weights:**
- λ_CE = 1.0 (highest priority - classification)
- λ_AE = 0.5 (moderate - representation learning)
- λ_SOM = 0.5 (moderate - topological structure)

---

## 🎨 VISUAL DESIGN SPECIFICATIONS

### **Layout Options:**

#### **Option 1: Horizontal Sequential Flow**
```
[Input] → [AE] → [SOM] → [Attention] → [DBN] → [Output]
           ↓        ↓         ↓
          [PSO] ←──┴─────────┘
```

#### **Option 2: Vertical Stack with Parallel Branches**
```
                    [Input]
                      ↓
                  [Autoencoder]
                      ↓
            ┌─────────┴─────────┐
            ↓                   ↓
          [SOM]            [Attention]
            │                   ↓
            └─────────┬─────────┘
                      ↓
                    [DBN]
                      ↓
                   [Output]
            [PSO] ←───┴───→ (optimizes all)
```

### **Color Scheme:**
- **Autoencoder:** Soft Teal (#3FA7A1)
- **SOM:** Soft Teal (#3FA7A1)
- **Attention:** Soft Teal (#3FA7A1)
- **DBN:** Soft Teal (#3FA7A1)
- **PSO:** Dark Blue (#1F3C88)
- **Input/Output:** Light Gray (#F5F7FA)

### **Connections:**
- **Solid Arrows (→):** Primary data flow
- **Dashed Arrows (- - →):** Optimization control (PSO to components)
- **Bidirectional (↔):** For RBM connections in DBN

### **Labels on Arrows:**
- "Feature Vectors (x)"
- "Latent Space (z)"
- "SOM Features"
- "Weighted Features (h̃)"
- "Class Probabilities (p)"
- "Hyperparameters" (for PSO connections)

---

## 📐 DRAW.IO INSTRUCTIONS

### **Step 1: Create Main Components**
1. Draw 5 main boxes:
   - Autoencoder (left)
   - SOM (center-left)
   - Attention (center-right, parallel to SOM)
   - DBN (right)
   - PSO (top-center, connected to all)

### **Step 2: Add Internal Details**

**Autoencoder Box:**
- Show Encoder: d → 128 → 64 → 32
- Show Latent Space: z = 32 (highlighted)
- Show Decoder: 32 → 64 → 128 → d
- Add formula: L_rec = ||x - x̂||²

**SOM Box:**
- Show 10×10 grid (simplified as small squares)
- Add formula: BMU = arg min ||z - w_i||
- Show neighborhood function

**Attention Box:**
- Show 5 stages: Input → Pooling → Bottleneck → Sigmoid → Output
- Add formula: h̃ = s ⊙ h
- Show dimensions: 50 → 50 → 6 → 50 → 50

**DBN Box:**
- Show vertical stack: Input → RBM1 (256) → RBM2 (128) → RBM3 (64) → Softmax (K)
- Add training labels: Pre-training / Fine-tuning

**PSO Box:**
- Show flowchart: Initialize → Evaluate → Update → Iterate
- Add formula: v_i(t+1) = ...

### **Step 3: Add Arrows**
- Input → Autoencoder
- Autoencoder → SOM (solid)
- Autoencoder → Attention (solid, parallel)
- SOM → DBN (optional, if combined)
- Attention → DBN (solid)
- DBN → Output
- PSO → All components (dashed)

### **Step 4: Add Labels and Formulas**
- Dimension labels on each component
- Mathematical formulas
- Loss function display

---

## 🔷 MERMAID CODE FOR HYBRID MODEL

```mermaid
graph LR
    subgraph "INPUT"
        I[Feature Vector<br/>x ∈ R^d<br/>d features]
    end
    
    subgraph "AUTOENCODER"
        E[Encoder<br/>d → 128 → 64 → 32]
        Z[Latent Space<br/>z ∈ R^32<br/>Compressed Features]
        D[Decoder<br/>32 → 64 → 128 → d]
        E --> Z --> D
    end
    
    subgraph "SOM"
        S[Self-Organizing Map<br/>10×10 Grid<br/>100 Neurons<br/>BMU Selection]
    end
    
    subgraph "ATTENTION"
        A1[Global Pooling<br/>50-dim]
        A2[Bottleneck<br/>50 → 6 → 50<br/>r = 8]
        A3[Sigmoid<br/>Attention Weights<br/>s ∈ [0,1]^50]
        A4[Weighted Output<br/>h̃ = s ⊙ h]
        A1 --> A2 --> A3 --> A4
    end
    
    subgraph "DBN"
        R1[RBM Layer 1<br/>256 units<br/>Pre-training: CD]
        R2[RBM Layer 2<br/>128 units<br/>Pre-training: CD]
        R3[RBM Layer 3<br/>64 units<br/>Pre-training: CD]
        CL[Softmax Classifier<br/>K classes<br/>Fine-tuning: CE]
        R1 --> R2 --> R2 --> R3 --> CL
    end
    
    subgraph "PSO"
        P[Particle Swarm<br/>40 particles<br/>30 iterations<br/>Optimizes all]
    end
    
    subgraph "OUTPUT"
        O[Class Probabilities<br/>p = p₁, ..., pₖ<br/>Attack Type]
    end
    
    I --> E
    Z --> S
    Z --> A1
    S -.->|SOM Features| R1
    A4 --> R1
    CL --> O
    P -.->|Hyperparameters| E
    P -.->|Hyperparameters| S
    P -.->|Hyperparameters| A2
    P -.->|Hyperparameters| R1
    
    style I fill:#F5F7FA,stroke:#2E2E2E,stroke-width:2px
    style E fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style Z fill:#3FA7A1,stroke:#00695C,stroke-width:3px,color:#fff
    style D fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style S fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style A1 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style A2 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style A3 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style A4 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style R1 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style R2 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style R3 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style CL fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style P fill:#1F3C88,stroke:#0D47A1,stroke-width:2px,color:#fff
    style O fill:#FFB74D,stroke:#F57C00,stroke-width:2px
```

---

## 📝 TEXTUAL DESCRIPTION FOR AI TOOLS

**Hybrid Deep Learning Model Architecture:**

The hybrid model consists of five integrated components arranged in a sequential pipeline with parallel processing. The Autoencoder component uses a symmetric encoder-decoder architecture: the encoder compresses input features from dimension d through layers of 128 and 64 neurons to a 32-dimensional latent space, while the decoder reconstructs the input through inverse layers. The reconstruction loss L_rec = ||x - x̂||² measures fidelity, with L2 regularization (λ=10⁻⁴) and dropout (p=0.2) preventing overfitting. The Self-Organizing Map (SOM) operates on the 32-dimensional latent space using a 10×10 grid of 100 neurons. It finds the Best Matching Unit (BMU) via arg min ||z - w_i|| and updates weights using a Gaussian neighborhood function. The SOM outputs BMU index, BMU distance, and U-matrix statistics. The Attention mechanism processes the same latent features in parallel with SOM, using channel-wise attention: global average pooling creates a summary vector, which passes through a bottleneck network (50→6→50 with reduction ratio r=8), followed by sigmoid activation to produce attention weights s ∈ [0,1]^50. Element-wise multiplication h̃ = s ⊙ h creates weighted features. The Deep Belief Network (DBN) receives attention-weighted features and processes them through three stacked Restricted Boltzmann Machines (RBMs) with dimensions 256, 128, and 64, followed by a Softmax classifier outputting K class probabilities. Each RBM is pre-trained unsupervised using Contrastive Divergence (50 epochs), then the full network is fine-tuned supervised using Cross-Entropy loss (100 epochs). Particle Swarm Optimization (PSO) with 40 particles and 30 iterations optimizes hyperparameters across all components, including SOM map size [10,20], Autoencoder latent dimension [64,256], DBN layer sizes [64,512], attention reduction ratio [4,16], and loss weights. The compound loss function L_total = λ_CE·L_CE + λ_AE·L_AE + λ_SOM·L_SOM (with weights 1.0, 0.5, 0.5) jointly optimizes classification accuracy, reconstruction fidelity, and topological structure.

---

## 🎯 KEY SPECIFICATIONS

### **Dimensions:**
- **Input:** d features (varies by dataset: 33 for NSL-KDD, 38 for UNSW-NB15)
- **Latent Space:** 32 dimensions
- **Attention Input/Output:** 50 dimensions
- **DBN Layers:** 256 → 128 → 64 → K classes
- **Output:** K class probabilities (K = 2 for binary, 5-34 for multi-class)

### **Hyperparameters:**
- **SOM Map Size:** 10×10 (optimized: [10, 20])
- **AE Latent Dim:** 32 (optimized: [64, 256])
- **Attention Ratio:** r = 8 (optimized: [4, 16])
- **DBN First Layer:** 256 (optimized: [64, 512])
- **Learning Rate:** 0.001 (Adam optimizer)
- **Batch Size:** 128
- **Epochs:** 100 (with early stopping at patience 15)

### **Loss Weights:**
- λ_CE = 1.0 (Classification)
- λ_AE = 0.5 (Reconstruction)
- λ_SOM = 0.5 (Topology)

---

## ✅ CHECKLIST FOR DRAWING

- [ ] All 5 components created
- [ ] Sequential flow: AE → SOM/Attention → DBN
- [ ] Parallel processing: SOM and Attention both use latent z
- [ ] PSO connected to all components (dashed lines)
- [ ] Dimensions labeled on each component
- [ ] Mathematical formulas included
- [ ] Color scheme applied (Teal for components, Dark Blue for PSO)
- [ ] Arrows showing data flow
- [ ] Compound loss function displayed
- [ ] Export as high-resolution image

---

**Last Updated:** 2024
**Version:** 1.0

