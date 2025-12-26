# IoT IDS System Architecture - Mermaid Diagram
## Ready-to-Use Mermaid Code

---

## 🎨 OPTION 1: Detailed Flow Diagram

```mermaid
graph TB
    subgraph "DATA LAYER"
        direction TB
        A1["📥 Data Ingestion<br/>NSL-KDD, UNSW-NB15, CICIoT2023<br/>148K+ records"]
        A2["🔧 Preprocessing<br/>• Duplicate Removal<br/>• Encoding (Label)<br/>• Scaling (Min-Max/Standard/Robust)<br/>• Feature Selection (correlation 0.95)"]
        A3["⚖️ Class Balancing<br/>SMOTEENN<br/>Train: 70%, Val: 15%, Test: 15%"]
        A1 --> A2 --> A3
    end
    
    subgraph "HYBRID MODEL LAYER"
        direction TB
        B1["🧠 Autoencoder<br/>Encoder: d→128→64→32<br/>Decoder: 32→64→128→d<br/>Loss: L_rec = ||x - x̂||²"]
        B2["🗺️ SOM<br/>10×10 Grid (100 neurons)<br/>BMU Selection<br/>Topological Clustering"]
        B3["👁️ Attention<br/>Channel-wise (SE-like)<br/>Reduction: r=8<br/>h̃ = s ⊙ h"]
        B4["🔬 DBN<br/>RBMs: 256→128→64<br/>Pre-training: CD (50 epochs)<br/>Fine-tuning: CE (100 epochs)"]
        B5["🐝 PSO<br/>40 particles, 30 iterations<br/>Optimizes: Map size, Latent dim,<br/>DBN layers, Attention ratio"]
        B1 -->|Latent z| B2
        B2 -->|Features| B3
        B3 -->|Weighted| B4
        B5 -.->|Hyperparams| B1
        B5 -.->|Hyperparams| B2
        B5 -.->|Hyperparams| B3
        B5 -.->|Hyperparams| B4
    end
    
    subgraph "DETECTION LAYER"
        direction TB
        C1["⚡ Inference Engine<br/>Batch Size: 128<br/>Forward Pass"]
        C2["📊 Anomaly Scoring<br/>s_AE: Reconstruction Error<br/>s_SOM: BMU Distance<br/>s = 0.5·s_AE + 0.5·s_SOM"]
        C3["🎯 Threshold Filter<br/>τ_conf = 0.7<br/>Decision Logic"]
        C4["📝 Attack Record<br/>• ID, Timestamp<br/>• Type, Confidence<br/>• Anomaly Score<br/>• Network Metadata"]
        C1 --> C2 --> C3 --> C4
    end
    
    subgraph "BLOCKCHAIN LAYER"
        direction TB
        D1["📜 Smart Contract<br/>AttackRegistry.sol<br/>Solidity 0.8.28"]
        D2["🔗 Blockchain Client<br/>Web3.py<br/>Transaction Manager"]
        D3["⛓️ Ethereum Network<br/>Gas: 1 Gwei<br/>Async Processing"]
        D1 --> D2 --> D3
    end
    
    subgraph "NOTIFICATION LAYER"
        direction TB
        E1["🚨 Alert Classifier<br/>Severity: Critical/High<br/>c ≥ 0.7"]
        E2["📧 Email Service<br/>SMTP + TLS<br/>HTML Format"]
        E1 --> E2
    end
    
    subgraph "API LAYER"
        direction TB
        F1["🌐 RESTful API<br/>FastAPI + Uvicorn<br/>CORS Enabled"]
        F2["📡 Endpoints<br/>/predict, /detect<br/>/attacks, /stats<br/>Throughput: 6,800/s"]
        F1 --> F2
    end
    
    A3 -->|"Feature Vectors<br/>(Normalized)"| B1
    B4 -->|"Class Probabilities<br/>p = (p₁, ..., pₖ)"| C1
    C4 -->|"High Confidence<br/>Attack Records"| D1
    C4 -->|"Critical/High<br/>Severity"| E1
    C4 -->|"All Attack<br/>Records"| F1
    D3 -.->|"Transaction Hash<br/>Block Number"| E2
    D3 -.->|"Transaction Hash<br/>Block Number"| F1
    
    style A1 fill:#E3F2FD,stroke:#1976D2,stroke-width:2px
    style A2 fill:#E3F2FD,stroke:#1976D2,stroke-width:2px
    style A3 fill:#E3F2FD,stroke:#1976D2,stroke-width:2px
    style B1 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style B2 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style B3 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style B4 fill:#3FA7A1,stroke:#00695C,stroke-width:2px,color:#fff
    style B5 fill:#1F3C88,stroke:#0D47A1,stroke-width:2px,color:#fff
    style C1 fill:#FFB74D,stroke:#F57C00,stroke-width:2px
    style C2 fill:#FFB74D,stroke:#F57C00,stroke-width:2px
    style C3 fill:#FFB74D,stroke:#F57C00,stroke-width:2px
    style C4 fill:#FFB74D,stroke:#F57C00,stroke-width:2px
    style D1 fill:#7986CB,stroke:#3F51B5,stroke-width:2px,color:#fff
    style D2 fill:#7986CB,stroke:#3F51B5,stroke-width:2px,color:#fff
    style D3 fill:#7986CB,stroke:#3F51B5,stroke-width:2px,color:#fff
    style E1 fill:#E91E63,stroke:#C2185B,stroke-width:2px,color:#fff
    style E2 fill:#E91E63,stroke:#C2185B,stroke-width:2px,color:#fff
    style F1 fill:#2196F3,stroke:#1565C0,stroke-width:2px,color:#fff
    style F2 fill:#2196F3,stroke:#1565C0,stroke-width:2px,color:#fff
```

---

## 🎨 OPTION 2: Simplified High-Level Architecture

```mermaid
flowchart LR
    A[📊 Data Layer<br/>Preprocessing<br/>Feature Extraction] --> B[🧠 Hybrid Model<br/>AE → SOM → Attention → DBN]
    B --> C[🛡️ Detection Layer<br/>Inference & Scoring<br/>Attack Records]
    C --> D[⛓️ Blockchain Layer<br/>Immutable Logging<br/>Smart Contract]
    C --> E[📧 Notification Layer<br/>Email Alerts<br/>Severity-based]
    C --> F[🌐 API Layer<br/>RESTful Endpoints<br/>6,800 samples/s]
    D -.-> E
    D -.-> F
    
    style A fill:#E3F2FD,stroke:#1976D2,stroke-width:3px
    style B fill:#3FA7A1,stroke:#00695C,stroke-width:3px,color:#fff
    style C fill:#FFB74D,stroke:#F57C00,stroke-width:3px
    style D fill:#7986CB,stroke:#3F51B5,stroke-width:3px,color:#fff
    style E fill:#E91E63,stroke:#C2185B,stroke-width:3px,color:#fff
    style F fill:#2196F3,stroke:#1565C0,stroke-width:3px,color:#fff
```

---

## 🎨 OPTION 3: Hybrid Model Internal Architecture

```mermaid
graph LR
    subgraph "Input"
        I[Feature Vector<br/>x ∈ R^d]
    end
    
    subgraph "Autoencoder"
        E[Encoder<br/>d → 128 → 64 → 32]
        Z[Latent Space<br/>z ∈ R^32]
        D[Decoder<br/>32 → 64 → 128 → d]
        E --> Z --> D
    end
    
    subgraph "SOM"
        S[SOM Grid<br/>10×10<br/>Topological Clustering]
        Z --> S
    end
    
    subgraph "Attention"
        A[Channel-wise<br/>Attention<br/>h̃ = s ⊙ h]
        Z --> A
    end
    
    subgraph "DBN"
        R1[RBM Layer 1<br/>256 units]
        R2[RBM Layer 2<br/>128 units]
        R3[RBM Layer 3<br/>64 units]
        CL[Softmax<br/>Classifier<br/>K classes]
        A --> R1 --> R2 --> R3 --> CL
    end
    
    subgraph "PSO"
        P[Particle Swarm<br/>Optimization<br/>40 particles]
        P -.-> E
        P -.-> S
        P -.-> A
        P -.-> R1
    end
    
    I --> E
    CL --> O[Output<br/>Class Probabilities<br/>p = p₁, ..., pₖ]
    
    style I fill:#E3F2FD,stroke:#1976D2
    style E fill:#3FA7A1,stroke:#00695C,color:#fff
    style Z fill:#3FA7A1,stroke:#00695C,color:#fff
    style D fill:#3FA7A1,stroke:#00695C,color:#fff
    style S fill:#3FA7A1,stroke:#00695C,color:#fff
    style A fill:#3FA7A1,stroke:#00695C,color:#fff
    style R1 fill:#3FA7A1,stroke:#00695C,color:#fff
    style R2 fill:#3FA7A1,stroke:#00695C,color:#fff
    style R3 fill:#3FA7A1,stroke:#00695C,color:#fff
    style CL fill:#3FA7A1,stroke:#00695C,color:#fff
    style P fill:#1F3C88,stroke:#0D47A1,color:#fff
    style O fill:#FFB74D,stroke:#F57C00
```

---

## 📋 USAGE INSTRUCTIONS

### **For Mermaid Live Editor:**
1. Go to: https://mermaid.live/
2. Copy any of the above Mermaid code blocks
3. Paste into the editor
4. Export as PNG/SVG

### **For GitHub/GitLab:**
1. Create a `.md` file
2. Paste the Mermaid code in a code block with `mermaid` language
3. GitHub will render it automatically

### **For Draw.io:**
1. Use the textual description from `Architecture_Description.md`
2. Manually create the diagram using the specifications
3. Apply colors and icons as described

### **For Documentation:**
- Use Option 1 for detailed architecture
- Use Option 2 for high-level overview slides
- Use Option 3 for model component details

---

**Note:** All diagrams use the official color scheme:
- Data Layer: #E3F2FD (Light Blue)
- Model Layer: #3FA7A1 (Soft Teal)
- Detection Layer: #FFB74D (Orange)
- Blockchain Layer: #7986CB (Purple)
- Notification Layer: #E91E63 (Pink)
- API Layer: #2196F3 (Blue)



