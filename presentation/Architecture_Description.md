# System Architecture Description for IoT IDS
## Complete Architecture Specification for Draw.io / Mermaid

---

## 📋 SYSTEM OVERVIEW

**System Name:** Integrated Real-Time Security Threat Detection System for IoT Networks

**Architecture Type:** Layered Architecture (6 Layers)

**Main Components:** Hybrid Deep Learning Model, Blockchain Integration, MEC-based Deployment

---

## 🏗️ LAYER-BY-LAYER ARCHITECTURE DESCRIPTION

### **LAYER 1: DATA LAYER**
**Position:** Top/Left (Entry Point)
**Color:** Light Blue (#E3F2FD)
**Icon:** Database/Storage Icon

**Components:**
1. **Data Ingestion Module**
   - Input: Raw network traffic from datasets (NSL-KDD, UNSW-NB15, CICIoT2023)
   - Format: CSV files, network packet captures
   - Volume: 148K+ records (NSL-KDD), 583K+ records (UNSW-NB15)

2. **Preprocessing Pipeline**
   - Duplicate Removal: Removes redundant records
   - Missing Value Handling: Imputation or removal
   - Categorical Encoding: Label encoding for protocol_type, service, flag
   - Feature Scaling: Min-Max (NSL-KDD), Standard (UNSW-NB15), Robust (CICIoT2023)
   - Feature Selection: Correlation-based filtering (threshold: 0.95)
   - Class Balancing: SMOTEENN for training sets

3. **Data Splitting Module**
   - Train/Validation/Test Split: 70:15:15 ratio
   - Stratified sampling for class distribution preservation

**Output:** Standardized feature vectors (X_train, X_val, X_test) and labels (y_train, y_val, y_test)

**Data Flow:** Raw Data → Preprocessing → Feature Vectors

---

### **LAYER 2: HYBRID MODEL LAYER**
**Position:** Center (Processing Core)
**Color:** Teal/Green (#3FA7A1)
**Icon:** Neural Network/Brain Icon

**Components (Sequential Pipeline):**

1. **Autoencoder (AE)**
   - **Encoder:** Input (d-dim) → Layer1 (128) → Layer2 (64) → Latent Space (32)
   - **Decoder:** Latent Space (32) → Layer1 (64) → Layer2 (128) → Output (d-dim)
   - **Function:** Dimensionality reduction, feature extraction, noise reduction
   - **Loss:** Reconstruction Loss L_rec = ||x - x̂||²
   - **Regularization:** L2 weight decay (λ=10⁻⁴), Dropout (p=0.2)

2. **Self-Organizing Map (SOM)**
   - **Grid Size:** 10×10 (100 neurons), optimized via PSO [10,20]
   - **Input:** Latent representations from Autoencoder (32-dim)
   - **Function:** Topological clustering, BMU selection
   - **Output:** BMU index, BMU distance, U-matrix statistics
   - **Loss:** SOM Loss L_SOM (BMU distance + topological smoothness)

3. **Attention Mechanism**
   - **Type:** Channel-wise attention (SE-like)
   - **Input:** Latent features (shared with SOM)
   - **Process:** Global Pooling → Bottleneck FC (50→6→50) → Sigmoid → Attention Weights
   - **Output:** Weighted features h̃ = s ⊙ h
   - **Reduction Ratio:** r=8 (optimized via PSO [4,16])

4. **Deep Belief Network (DBN)**
   - **Architecture:** Stacked RBMs [256, 128, 64] → Softmax Classifier
   - **Pre-training:** Unsupervised (Contrastive Divergence, 50 epochs per RBM)
   - **Fine-tuning:** Supervised (Cross-Entropy Loss, 100 epochs)
   - **Input:** Attention-weighted features
   - **Output:** Class probabilities p = (p₁, ..., pₖ) for K classes

5. **Particle Swarm Optimization (PSO)**
   - **Swarm Size:** 40 particles
   - **Iterations:** 30
   - **Optimizes:** SOM map size, AE latent dim, DBN layers, attention ratio, loss weights
   - **Objective:** F(x) = α·Accuracy + β·F1-Score - δ·False_Positive_Rate

**Compound Loss Function:**
```
L_total = λ_CE·L_CE + λ_AE(t)·L_AE + λ_SOM·L_SOM
where:
- L_CE: Classification loss (Cross-Entropy)
- L_AE: Autoencoder reconstruction loss
- L_SOM: SOM topological loss
- λ_CE = 1.0, λ_AE = 0.5, λ_SOM = 0.5
```

**Data Flow:** Feature Vectors → Autoencoder → SOM → Attention → DBN → Class Probabilities

---

### **LAYER 3: DETECTION LAYER**
**Position:** Right of Model Layer
**Color:** Orange/Amber (#FFB74D)
**Icon:** Shield/Security Icon

**Components:**

1. **Inference Engine**
   - **Input:** Preprocessed feature vectors (batch size: 128)
   - **Process:** Forward pass through hybrid model
   - **Output:** Predicted class labels, class probabilities, anomaly scores

2. **Anomaly Score Calculator**
   - **Components:**
     - Autoencoder reconstruction error: s_AE = MSE(x, x̂)
     - SOM-based score: s_SOM = BMU distance + U-matrix error
   - **Combined Score:** s = 0.5·s_AE + 0.5·s_SOM (normalized to [0,1])

3. **Threshold Filter**
   - **Confidence Threshold:** τ_conf = 0.7 (configurable)
   - **Decision Logic:**
     - If predicted class ≠ "normal" AND confidence ≥ τ_conf → Attack Record
     - Else → Normal Traffic (discard)

4. **Attack Record Generator**
   - **Fields:**
     - Attack ID (unique identifier)
     - Timestamp (UTC)
     - Attack Type (DoS, Probe, R2L, U2R, etc.)
     - Confidence Score (c ∈ [0,1])
     - Anomaly Score (s ∈ [0,1])
     - Network Metadata (source IP, destination IP, protocol, port, device info)
   - **Severity Levels:**
     - Critical: c ≥ 0.9
     - High: 0.7 ≤ c < 0.9
     - Medium: 0.4 ≤ c < 0.7
     - Low: c < 0.4

**Data Flow:** Feature Vectors → Inference → Anomaly Scoring → Threshold Filter → Attack Records

---

### **LAYER 4: BLOCKCHAIN LAYER**
**Position:** Below Detection Layer
**Color:** Purple/Indigo (#7986CB)
**Icon:** Blockchain/Chain Icon

**Components:**

1. **Smart Contract (AttackRegistry)**
   - **Platform:** Ethereum-compatible blockchain
   - **Language:** Solidity 0.8.28
   - **Functions:**
     - `recordAttack()`: Stores attack record on-chain
     - `verifyAttack()`: Marks attack as verified
     - `getAttackCount()`: Returns total recorded attacks
   - **Data Structure:**
     ```solidity
     struct AttackRecord {
         uint256 timestamp;
         string attackType;
         uint256 confidence;
         string sourceIp;
         string targetIp;
         address validator;
         bool verified;
     }
     ```

2. **Blockchain Client (Web3.py)**
   - **Function:** Connects to Ethereum node, manages transactions
   - **Process:**
     - Constructs transaction with attack parameters
     - Signs transaction with private key
     - Submits to blockchain network
     - Waits for confirmation
     - Returns transaction hash and block number

3. **Transaction Manager**
   - **Gas Configuration:** Max gas limit, gas price (1 Gwei)
   - **Async Processing:** Background worker thread (non-blocking)
   - **Error Handling:** Retry logic, transaction status monitoring

**Data Flow:** Attack Records → Smart Contract → Blockchain Network → Transaction Hash

**Output:** Transaction hash, block number, confirmation status

---

### **LAYER 5: NOTIFICATION LAYER**
**Position:** Right of Blockchain Layer
**Color:** Red/Pink (#E91E63)
**Icon:** Bell/Alert Icon

**Components:**

1. **Alert Classifier**
   - **Input:** Attack records with severity levels
   - **Filter:** Only Critical and High severity (c ≥ 0.7)
   - **Medium/Low:** Optional (configurable)

2. **Email Service**
   - **Protocol:** SMTP with TLS/SSL
   - **Format:** HTML-formatted email
   - **Content:**
     - Attack identifier, type, confidence
     - Anomaly score
     - Detection timestamp
     - Network context (IPs, protocol, port)
     - Blockchain transaction hash (if logged)

3. **Notification Queue**
   - **Type:** In-memory queue with bounded capacity
   - **Priority:** Critical > High > Medium > Low
   - **Rate Limiting:** Prevents email spam

**Data Flow:** Attack Records → Severity Filter → Email Service → Administrator Inbox

---

### **LAYER 6: API LAYER**
**Position:** Top/Right (External Interface)
**Color:** Blue (#2196F3)
**Icon:** API/Network Icon

**Components:**

1. **RESTful API (FastAPI)**
   - **Framework:** FastAPI (Python)
   - **Server:** Uvicorn ASGI server
   - **Endpoints:**
     - `GET /health`: Health check
     - `POST /predict`: Single sample prediction
     - `POST /detect`: Batch detection
     - `GET /attacks`: Retrieve attack history
     - `GET /attacks/{attack_id}`: Get specific attack details
     - `POST /attacks/{attack_id}/verify`: Verify attack
     - `GET /stats`: System statistics

2. **Request/Response Models**
   - **Input:** JSON with feature vectors and optional metadata
   - **Output:** JSON with predictions, attack records, statistics
   - **Validation:** Pydantic models for type checking

3. **CORS Support**
   - **Configuration:** Allows browser-based clients
   - **Security:** Configurable origin whitelist

**Data Flow:** HTTP Requests → API Endpoints → Detection Layer → JSON Responses

**Throughput:** ~6,800 samples/second (CPU-only)

---

## 🔄 END-TO-END DATA FLOW

### **Training Phase:**
```
Raw Dataset → Data Layer (Preprocessing) → Feature Vectors
→ Hybrid Model Layer (Training) → Trained Model (Saved)
```

### **Inference Phase:**
```
New Traffic → Data Layer (Preprocessing) → Feature Vectors
→ Detection Layer (Inference) → Attack Records
→ Blockchain Layer (Logging) → Transaction Hash
→ Notification Layer (Alerting) → Email Alerts
→ API Layer (Exposure) → Dashboard/External Clients
```

---

## 🎨 VISUAL DESIGN SPECIFICATIONS

### **Color Scheme:**
- **Data Layer:** Light Blue (#E3F2FD)
- **Model Layer:** Teal (#3FA7A1)
- **Detection Layer:** Orange (#FFB74D)
- **Blockchain Layer:** Purple (#7986CB)
- **Notification Layer:** Red/Pink (#E91E63)
- **API Layer:** Blue (#2196F3)

### **Connections:**
- **Solid Arrows (→):** Primary data flow
- **Dashed Arrows (- - →):** Optional/secondary flow
- **Bidirectional Arrows (↔):** Two-way communication

### **Labels on Arrows:**
- "Raw Data"
- "Feature Vectors"
- "Latent Representations"
- "Class Probabilities"
- "Attack Records"
- "Transaction Hash"
- "Email Alerts"
- "HTTP Requests/Responses"

---

## 📐 DRAW.IO INSTRUCTIONS

### **Step 1: Create 6 Main Boxes (Horizontal Layout)**
1. Draw 6 rectangular boxes arranged left to right
2. Label each: "Data Layer", "Model Layer", "Detection Layer", "Blockchain Layer", "Notification Layer", "API Layer"
3. Apply colors as specified above

### **Step 2: Add Sub-Components**
- **Data Layer:** Add 3 boxes inside: "Data Ingestion", "Preprocessing", "Data Splitting"
- **Model Layer:** Add 5 boxes: "Autoencoder", "SOM", "Attention", "DBN", "PSO"
- **Detection Layer:** Add 4 boxes: "Inference", "Anomaly Scoring", "Threshold Filter", "Record Generator"
- **Blockchain Layer:** Add 2 boxes: "Smart Contract", "Blockchain Client"
- **Notification Layer:** Add 2 boxes: "Alert Classifier", "Email Service"
- **API Layer:** Add 1 box: "RESTful API"

### **Step 3: Add Arrows**
- Connect boxes with arrows showing data flow
- Add labels on arrows
- Use different arrow styles for different flow types

### **Step 4: Add Icons**
- Database icon for Data Layer
- Brain/Neural Network icon for Model Layer
- Shield icon for Detection Layer
- Chain icon for Blockchain Layer
- Bell icon for Notification Layer
- API/Network icon for API Layer

---

## 🔷 MERMAID CODE (Ready to Use)

```mermaid
graph TB
    subgraph "DATA LAYER"
        A1[Data Ingestion<br/>NSL-KDD, UNSW-NB15, CICIoT2023]
        A2[Preprocessing Pipeline<br/>Encoding, Scaling, Feature Selection]
        A3[Data Splitting<br/>Train/Val/Test 70:15:15]
        A1 --> A2 --> A3
    end
    
    subgraph "HYBRID MODEL LAYER"
        B1[Autoencoder<br/>Encoder: d→128→64→32<br/>Decoder: 32→64→128→d]
        B2[SOM<br/>10×10 Grid<br/>Topological Clustering]
        B3[Attention<br/>Channel-wise<br/>r=8]
        B4[DBN<br/>RBMs: 256→128→64<br/>Softmax Classifier]
        B5[PSO<br/>Hyperparameter Optimization<br/>40 particles, 30 iterations]
        B1 --> B2 --> B3 --> B4
        B5 -.-> B1
        B5 -.-> B2
        B5 -.-> B3
        B5 -.-> B4
    end
    
    subgraph "DETECTION LAYER"
        C1[Inference Engine<br/>Batch Processing]
        C2[Anomaly Scoring<br/>s = 0.5·s_AE + 0.5·s_SOM]
        C3[Threshold Filter<br/>τ_conf = 0.7]
        C4[Attack Record Generator<br/>ID, Type, Confidence, Metadata]
        C1 --> C2 --> C3 --> C4
    end
    
    subgraph "BLOCKCHAIN LAYER"
        D1[Smart Contract<br/>AttackRegistry.sol]
        D2[Blockchain Client<br/>Web3.py]
        D3[Ethereum Network<br/>Transaction Confirmation]
        D1 --> D2 --> D3
    end
    
    subgraph "NOTIFICATION LAYER"
        E1[Alert Classifier<br/>Severity: Critical/High]
        E2[Email Service<br/>SMTP with TLS]
        E1 --> E2
    end
    
    subgraph "API LAYER"
        F1[RESTful API<br/>FastAPI]
        F2[Endpoints<br/>/predict, /detect, /attacks, /stats]
        F1 --> F2
    end
    
    A3 -->|Feature Vectors| B1
    B4 -->|Class Probabilities| C1
    C4 -->|Attack Records| D1
    C4 -->|High Confidence| E1
    C4 -->|Attack Records| F1
    D3 -.->|Transaction Hash| E2
    D3 -.->|Transaction Hash| F1
    
    style A1 fill:#E3F2FD
    style A2 fill:#E3F2FD
    style A3 fill:#E3F2FD
    style B1 fill:#3FA7A1
    style B2 fill:#3FA7A1
    style B3 fill:#3FA7A1
    style B4 fill:#3FA7A1
    style B5 fill:#3FA7A1
    style C1 fill:#FFB74D
    style C2 fill:#FFB74D
    style C3 fill:#FFB74D
    style C4 fill:#FFB74D
    style D1 fill:#7986CB
    style D2 fill:#7986CB
    style D3 fill:#7986CB
    style E1 fill:#E91E63
    style E2 fill:#E91E63
    style F1 fill:#2196F3
    style F2 fill:#2196F3
```

---

## 📝 TEXTUAL DESCRIPTION FOR AI TOOLS

**System Architecture:**
The IoT Intrusion Detection System follows a 6-layer architecture. The Data Layer ingests raw network traffic from benchmark datasets (NSL-KDD, UNSW-NB15, CICIoT2023) and applies preprocessing including duplicate removal, categorical encoding, feature scaling, and class balancing using SMOTEENN. The Hybrid Model Layer implements a sequential pipeline: Autoencoder reduces dimensionality from input features to 32-dimensional latent space, SOM performs topological clustering on latent representations using a 10×10 grid, Attention mechanism applies channel-wise weighting to emphasize important features, and DBN performs hierarchical classification through stacked RBMs. PSO optimizes hyperparameters across all components. The Detection Layer performs real-time inference, computes anomaly scores combining autoencoder reconstruction error and SOM-based metrics, applies confidence thresholds, and generates structured attack records. The Blockchain Layer records high-confidence attacks on Ethereum-compatible blockchain via smart contract, ensuring immutability. The Notification Layer sends severity-aware email alerts for critical and high-severity detections. The API Layer exposes RESTful endpoints for prediction, batch detection, attack history retrieval, and statistics, achieving throughput of 6,800 samples/second on CPU-only hardware.

---

## 🎯 KEY METRICS TO DISPLAY

- **Throughput:** 6,800 samples/second
- **Accuracy:** 99.88% (NSL-KDD binary), 98.09% (multi-class)
- **Latency:** 0.38-0.50 seconds (test time)
- **Training Time:** 93-114.8 seconds (CICIoT2023)
- **Model Size:** [To be specified]
- **Blockchain:** Ethereum-compatible, async logging

---

## ✅ CHECKLIST FOR DRAW.IO

- [ ] Create 6 main layer boxes (horizontal layout)
- [ ] Apply color scheme to each layer
- [ ] Add sub-components inside each layer
- [ ] Draw arrows showing data flow
- [ ] Add labels on arrows
- [ ] Add icons for each layer
- [ ] Include key metrics/numbers
- [ ] Add legend for arrow types
- [ ] Export as SVG/PNG (high resolution)

---

**Last Updated:** 2024
**Version:** 1.0



