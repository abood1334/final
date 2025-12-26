# Hybrid Model Architecture - Mermaid Diagrams
## كود Mermaid جاهز للنموذج المقترح فقط

---

## 🎨 OPTION 1: Detailed Sequential Flow

```mermaid
graph LR
    subgraph "INPUT"
        I["📥 Input Features<br/>x ∈ R^d<br/>d dimensions"]
    end
    
    subgraph "AUTOENCODER"
        direction TB
        E1["Encoder Layer 1<br/>128 neurons<br/>ReLU"]
        E2["Encoder Layer 2<br/>64 neurons<br/>ReLU"]
        Z["💎 Latent Space<br/>z ∈ R^32<br/>Compressed Features"]
        D1["Decoder Layer 1<br/>64 neurons<br/>ReLU"]
        D2["Decoder Layer 2<br/>128 neurons<br/>ReLU"]
        E1 --> E2 --> Z --> D1 --> D2
    end
    
    subgraph "SOM"
        S["🗺️ Self-Organizing Map<br/>10×10 Grid (100 neurons)<br/>BMU: arg min ||z - w_i||<br/>Topological Clustering"]
    end
    
    subgraph "ATTENTION"
        direction TB
        A1["Global Avg Pooling<br/>50-dim"]
        A2["Bottleneck FC1<br/>50 → 6<br/>ReLU"]
        A3["Bottleneck FC2<br/>6 → 50<br/>ReLU"]
        A4["Sigmoid<br/>Attention Weights<br/>s ∈ [0,1]^50"]
        A5["Element-wise Mul<br/>h̃ = s ⊙ h<br/>50-dim"]
        A1 --> A2 --> A3 --> A4 --> A5
    end
    
    subgraph "DBN"
        direction TB
        R1["RBM Layer 1<br/>256 hidden units<br/>Pre-training: CD (50 epochs)"]
        R2["RBM Layer 2<br/>128 hidden units<br/>Pre-training: CD (50 epochs)"]
        R3["RBM Layer 3<br/>64 hidden units<br/>Pre-training: CD (50 epochs)"]
        CL["Softmax Classifier<br/>K classes<br/>Fine-tuning: CE (100 epochs)"]
        R1 --> R2 --> R2 --> R3 --> CL
    end
    
    subgraph "PSO"
        P["🐝 Particle Swarm Optimization<br/>40 particles, 30 iterations<br/>Optimizes: Map size, Latent dim,<br/>DBN layers, Attention ratio, Loss weights"]
    end
    
    subgraph "OUTPUT"
        O["📊 Class Probabilities<br/>p = (p₁, ..., pₖ)<br/>Attack Type Classification"]
    end
    
    I -->|"d features"| E1
    Z -->|"Latent z (32-dim)"| S
    Z -->|"Latent z (32-dim)"| A1
    S -.->|"SOM Features<br/>(optional)"| R1
    A5 -->|"Weighted Features<br/>h̃ (50-dim)"| R1
    CL -->|"Probabilities<br/>p ∈ R^K"| O
    P -.->|"Hyperparameters"| E1
    P -.->|"Hyperparameters"| S
    P -.->|"Hyperparameters"| A2
    P -.->|"Hyperparameters"| R1
    
    style I fill:#F5F7FA,stroke:#2E2E2E,stroke-width:3px
    style E1 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style E2 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style Z fill:#3FA7A1,stroke:#00695C,stroke-width:4px,color:#fff
    style D1 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style D2 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style S fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style A1 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style A2 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style A3 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style A4 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style A5 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style R1 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style R2 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style R3 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style CL fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style P fill:#1F3C88,stroke:#0D47A1,stroke-width:3px,color:#fff
    style O fill:#FFB74D,stroke:#F57C00,stroke-width:3px
```

---

## 🎨 OPTION 2: Simplified High-Level Flow

```mermaid
flowchart LR
    I[Input Features<br/>x ∈ R^d] --> AE[Autoencoder<br/>Encoder: d→128→64→32<br/>Decoder: 32→64→128→d<br/>Loss: L_rec = ||x - x̂||²]
    AE -->|Latent z| SOM[SOM<br/>10×10 Grid<br/>BMU Selection<br/>Topological Clustering]
    AE -->|Latent z| ATT[Attention<br/>Channel-wise<br/>h̃ = s ⊙ h<br/>r = 8]
    SOM -.->|Features| DBN[DBN<br/>RBMs: 256→128→64<br/>Softmax: K classes<br/>Pre-training + Fine-tuning]
    ATT -->|Weighted| DBN
    DBN --> O[Output<br/>Class Probabilities<br/>p = p₁, ..., pₖ]
    PSO[PSO<br/>40 particles<br/>Optimizes all] -.-> AE
    PSO -.-> SOM
    PSO -.-> ATT
    PSO -.-> DBN
    
    style I fill:#F5F7FA,stroke:#2E2E2E,stroke-width:3px
    style AE fill:#3FA7A1,stroke:#00695C,stroke-width:3px,color:#fff
    style SOM fill:#3FA7A1,stroke:#00695C,stroke-width:3px,color:#fff
    style ATT fill:#3FA7A1,stroke:#00695C,stroke-width:3px,color:#fff
    style DBN fill:#3FA7A1,stroke:#00695C,stroke-width:3px,color:#fff
    style PSO fill:#1F3C88,stroke:#0D47A1,stroke-width:3px,color:#fff
    style O fill:#FFB74D,stroke:#F57C00,stroke-width:3px
```

---

## 🎨 OPTION 3: Detailed Component Breakdown

```mermaid
graph TB
    subgraph "AUTOENCODER DETAILED"
        direction LR
        AE_IN[Input x<br/>d-dim]
        AE_E1[FC: d → 128<br/>ReLU + Dropout]
        AE_E2[FC: 128 → 64<br/>ReLU + Dropout]
        AE_Z[Latent z<br/>32-dim<br/>L2: λ=10⁻⁴]
        AE_D1[FC: 32 → 64<br/>ReLU]
        AE_D2[FC: 64 → 128<br/>ReLU]
        AE_OUT[Reconstructed x̂<br/>d-dim]
        AE_LOSS[Loss: L_rec = ||x - x̂||²]
        AE_IN --> AE_E1 --> AE_E2 --> AE_Z --> AE_D1 --> AE_D2 --> AE_OUT
        AE_OUT --> AE_LOSS
    end
    
    subgraph "SOM DETAILED"
        direction TB
        SOM_IN[Latent z<br/>32-dim]
        SOM_GRID[10×10 Grid<br/>100 Neurons<br/>w_i ∈ R^32]
        SOM_BMU[BMU Selection<br/>c = arg min ||z - w_i||]
        SOM_UPDATE[Weight Update<br/>w_i(t+1) = w_i(t) + α·h_ci·(z - w_i)]
        SOM_OUT[Output Features<br/>BMU index, distance, U-matrix]
        SOM_IN --> SOM_GRID --> SOM_BMU --> SOM_UPDATE --> SOM_OUT
    end
    
    subgraph "ATTENTION DETAILED"
        direction LR
        ATT_IN[Features h<br/>50-dim]
        ATT_POOL[Global Avg Pooling<br/>g = (1/d)Σ h_i]
        ATT_FC1[FC: 50 → 6<br/>ReLU<br/>r = 8]
        ATT_FC2[FC: 6 → 50<br/>ReLU]
        ATT_SIG[Sigmoid<br/>s = σ(W₂·δ(W₁·g))<br/>s ∈ [0,1]^50]
        ATT_MUL[Element-wise Mul<br/>h̃ = s ⊙ h<br/>50-dim]
        ATT_IN --> ATT_POOL --> ATT_FC1 --> ATT_FC2 --> ATT_SIG --> ATT_MUL
    end
    
    subgraph "DBN DETAILED"
        direction TB
        DBN_IN[Weighted Features<br/>h̃ (50-dim)]
        DBN_R1[RBM 1<br/>Visible: 50<br/>Hidden: 256<br/>Energy: E(v,h) = -aᵀv - bᵀh - vᵀWh]
        DBN_R2[RBM 2<br/>Visible: 256<br/>Hidden: 128]
        DBN_R3[RBM 3<br/>Visible: 128<br/>Hidden: 64]
        DBN_CLASS[Softmax<br/>Input: 64<br/>Output: K classes<br/>p = (p₁, ..., pₖ)]
        DBN_IN --> DBN_R1 --> DBN_R2 --> DBN_R3 --> DBN_CLASS
    end
    
    subgraph "PSO DETAILED"
        direction TB
        PSO_INIT[Initialize Swarm<br/>40 particles<br/>Random positions]
        PSO_EVAL[Evaluate Fitness<br/>F(x) = α·Acc + β·F1 - δ·FPR<br/>Train model 20-30 epochs]
        PSO_UPDATE[Update Velocity & Position<br/>v_i(t+1) = ω·v_i + c₁·r₁·(p_i - x_i) + c₂·r₂·(g - x_i)]
        PSO_CHECK{Max Iterations?}
        PSO_BEST[Return Best Configuration]
        PSO_INIT --> PSO_EVAL --> PSO_UPDATE --> PSO_CHECK
        PSO_CHECK -->|No| PSO_EVAL
        PSO_CHECK -->|Yes| PSO_BEST
    end
    
    AE_Z --> SOM_IN
    AE_Z --> ATT_IN
    ATT_MUL --> DBN_IN
    PSO_BEST -.->|Optimizes| AE_E1
    PSO_BEST -.->|Optimizes| SOM_GRID
    PSO_BEST -.->|Optimizes| ATT_FC1
    PSO_BEST -.->|Optimizes| DBN_R1
    
    style AE_IN fill:#F5F7FA,stroke:#2E2E2E
    style AE_E1 fill:#3FA7A1,stroke:#00695C,color:#fff
    style AE_E2 fill:#3FA7A1,stroke:#00695C,color:#fff
    style AE_Z fill:#3FA7A1,stroke:#00695C,stroke-width:3px,color:#fff
    style AE_D1 fill:#3FA7A1,stroke:#00695C,color:#fff
    style AE_D2 fill:#3FA7A1,stroke:#00695C,color:#fff
    style AE_OUT fill:#F5F7FA,stroke:#2E2E2E
    style AE_LOSS fill:#FFB74D,stroke:#F57C00
    style SOM_IN fill:#F5F7FA,stroke:#2E2E2E
    style SOM_GRID fill:#3FA7A1,stroke:#00695C,color:#fff
    style SOM_BMU fill:#3FA7A1,stroke:#00695C,color:#fff
    style SOM_UPDATE fill:#3FA7A1,stroke:#00695C,color:#fff
    style SOM_OUT fill:#F5F7FA,stroke:#2E2E2E
    style ATT_IN fill:#F5F7FA,stroke:#2E2E2E
    style ATT_POOL fill:#3FA7A1,stroke:#00695C,color:#fff
    style ATT_FC1 fill:#3FA7A1,stroke:#00695C,color:#fff
    style ATT_FC2 fill:#3FA7A1,stroke:#00695C,color:#fff
    style ATT_SIG fill:#3FA7A1,stroke:#00695C,color:#fff
    style ATT_MUL fill:#3FA7A1,stroke:#00695C,color:#fff
    style DBN_IN fill:#F5F7FA,stroke:#2E2E2E
    style DBN_R1 fill:#3FA7A1,stroke:#00695C,color:#fff
    style DBN_R2 fill:#3FA7A1,stroke:#00695C,color:#fff
    style DBN_R3 fill:#3FA7A1,stroke:#00695C,color:#fff
    style DBN_CLASS fill:#3FA7A1,stroke:#00695C,color:#fff
    style PSO_INIT fill:#1F3C88,stroke:#0D47A1,color:#fff
    style PSO_EVAL fill:#1F3C88,stroke:#0D47A1,color:#fff
    style PSO_UPDATE fill:#1F3C88,stroke:#0D47A1,color:#fff
    style PSO_CHECK fill:#1F3C88,stroke:#0D47A1,color:#fff
    style PSO_BEST fill:#1F3C88,stroke:#0D47A1,color:#fff
```

---

## 🎨 OPTION 4: Mathematical Formulation View

```mermaid
graph TB
    subgraph "MATHEMATICAL FORMULATION"
        M1["Input: x ∈ R^d"]
        M2["Encoder: z = f_enc(x; θ_enc) ∈ R^32"]
        M3["Decoder: x̂ = f_dec(z; θ_dec)"]
        M4["Reconstruction Loss: L_rec = (1/N)Σ ||x^(n) - x̂^(n)||²"]
        M5["SOM BMU: c = arg min_i ||z - w_i||_2"]
        M6["SOM Update: w_i(t+1) = w_i(t) + α(t)·h_ci(t)·(z - w_i(t))"]
        M7["Attention: s = σ(W₂·δ(W₁·g)), h̃ = s ⊙ h"]
        M8["DBN Energy: E(v,h) = -aᵀv - bᵀh - vᵀWh"]
        M9["Classification: L_CE = -Σ y_k·log(p_k)"]
        M10["Total Loss: L_total = λ_CE·L_CE + λ_AE·L_AE + λ_SOM·L_SOM"]
        M11["PSO: v_i(t+1) = ω·v_i + c₁·r₁·(p_i - x_i) + c₂·r₂·(g - x_i)"]
        
        M1 --> M2 --> M3 --> M4
        M2 --> M5 --> M6
        M2 --> M7
        M7 --> M8 --> M9
        M4 --> M10
        M6 --> M10
        M9 --> M10
        M11 -.-> M2
        M11 -.-> M5
        M11 -.-> M7
        M11 -.-> M8
    end
    
    style M1 fill:#F5F7FA,stroke:#2E2E2E
    style M2 fill:#3FA7A1,stroke:#00695C,color:#fff
    style M3 fill:#3FA7A1,stroke:#00695C,color:#fff
    style M4 fill:#3FA7A1,stroke:#00695C,color:#fff
    style M5 fill:#3FA7A1,stroke:#00695C,color:#fff
    style M6 fill:#3FA7A1,stroke:#00695C,color:#fff
    style M7 fill:#3FA7A1,stroke:#00695C,color:#fff
    style M8 fill:#3FA7A1,stroke:#00695C,color:#fff
    style M9 fill:#3FA7A1,stroke:#00695C,color:#fff
    style M10 fill:#FFB74D,stroke:#F57C00,stroke-width:3px
    style M11 fill:#1F3C88,stroke:#0D47A1,color:#fff
```

---

## 📋 USAGE INSTRUCTIONS

### **For Mermaid Live Editor:**
1. Go to: https://mermaid.live/
2. Copy any of the 4 options above
3. Paste into editor
4. Export as PNG/SVG

### **Recommendations:**
- **Option 1:** For detailed documentation
- **Option 2:** For presentation slides (simplified)
- **Option 3:** For technical deep-dive
- **Option 4:** For mathematical/theoretical presentations

---

## 🎨 COLOR SCHEME

- **Input/Output:** Light Gray (#F5F7FA)
- **All Model Components:** Soft Teal (#3FA7A1)
- **PSO:** Dark Blue (#1F3C88)
- **Loss Functions:** Orange (#FFB74D)

---

**Note:** All diagrams focus solely on the Hybrid Model architecture, excluding system layers (Data, Detection, Blockchain, Notification, API).



