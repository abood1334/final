# Architecture Description for AI Drawing Tools
## Complete Textual Description for Draw.io AI, ChatGPT, or Other AI Tools

---

## 🎯 PROMPT FOR AI TOOLS

**Create a professional system architecture diagram for an IoT Intrusion Detection System with the following specifications:**

---

## 📐 LAYOUT SPECIFICATIONS

**Layout Type:** Horizontal Flow Diagram (Left to Right)
**Orientation:** Landscape
**Style:** Modern, Clean, Academic
**Background:** White (#FFFFFF)

---

## 🏗️ LAYER 1: DATA LAYER

**Position:** Far Left
**Shape:** Large Rectangle (Width: 200px, Height: 300px)
**Color:** Light Blue (#E3F2FD)
**Border:** Dark Blue (#1976D2), 2px solid
**Icon:** Database/Storage icon (top-left corner)

**Title:** "DATA LAYER" (Bold, 18pt, Dark Blue #1976D2)

**Sub-Components (3 boxes inside, stacked vertically):**

1. **Data Ingestion Module**
   - Box: Light Blue background
   - Text: "Data Ingestion" (Bold, 14pt)
   - Sub-text: "NSL-KDD, UNSW-NB15, CICIoT2023" (12pt)
   - Sub-text: "148K+ records" (10pt, italic)
   - Icon: Cloud/Download icon

2. **Preprocessing Pipeline**
   - Box: Light Blue background
   - Text: "Preprocessing Pipeline" (Bold, 14pt)
   - Bullet points (10pt):
     - "• Duplicate Removal"
     - "• Categorical Encoding (Label)"
     - "• Feature Scaling (Min-Max/Standard/Robust)"
     - "• Feature Selection (correlation threshold: 0.95)"
     - "• SMOTEENN Class Balancing"
   - Icon: Gear/Processing icon

3. **Data Splitting Module**
   - Box: Light Blue background
   - Text: "Data Splitting" (Bold, 14pt)
   - Sub-text: "Train: 70% | Validation: 15% | Test: 15%" (12pt)
   - Icon: Split/Divide icon

**Output Arrow:** Right-pointing arrow labeled "Feature Vectors (Normalized)"

---

## 🧠 LAYER 2: HYBRID MODEL LAYER

**Position:** Center-Left
**Shape:** Large Rectangle (Width: 400px, Height: 400px)
**Color:** Soft Teal (#3FA7A1)
**Border:** Dark Teal (#00695C), 2px solid
**Icon:** Neural Network/Brain icon (top-left corner)

**Title:** "HYBRID MODEL LAYER" (Bold, 18pt, White #FFFFFF)

**Sub-Components (5 boxes, arranged in sequence):**

1. **Autoencoder (Top)**
   - Box: Teal background, white text
   - Text: "Autoencoder" (Bold, 14pt)
   - Architecture diagram inside:
     - "Encoder: d → 128 → 64 → 32" (arrow pointing right)
     - "Latent Space: z ∈ R³²" (center, highlighted)
     - "Decoder: 32 → 64 → 128 → d" (arrow pointing right)
   - Formula: "L_rec = ||x - x̂||²" (10pt, italic)
   - Icon: Funnel/Compression icon

2. **SOM (Below Autoencoder)**
   - Box: Teal background, white text
   - Text: "Self-Organizing Map (SOM)" (Bold, 14pt)
   - Sub-text: "10×10 Grid (100 neurons)" (12pt)
   - Sub-text: "BMU Selection: arg min ||z - w_i||" (10pt, italic)
   - Sub-text: "Topological Clustering" (12pt)
   - Icon: Grid/Map icon

3. **Attention (Right of SOM)**
   - Box: Teal background, white text
   - Text: "Attention Mechanism" (Bold, 14pt)
   - Sub-text: "Channel-wise (SE-like)" (12pt)
   - Sub-text: "Reduction Ratio: r=8" (12pt)
   - Formula: "h̃ = s ⊙ h" (10pt, italic)
   - Icon: Eye/Focus icon

4. **DBN (Below Attention)**
   - Box: Teal background, white text
   - Text: "Deep Belief Network (DBN)" (Bold, 14pt)
   - Architecture: "RBM₁ (256) → RBM₂ (128) → RBM₃ (64) → Softmax (K classes)"
   - Sub-text: "Pre-training: Contrastive Divergence" (10pt)
   - Sub-text: "Fine-tuning: Cross-Entropy" (10pt)
   - Icon: Stack/Layers icon

5. **PSO (Top-Right, connected to all)**
   - Box: Dark Blue (#1F3C88), white text
   - Text: "PSO Optimization" (Bold, 14pt)
   - Sub-text: "40 particles, 30 iterations" (12pt)
   - Sub-text: "Optimizes: Map size, Latent dim, DBN layers" (10pt)
   - Icon: Swarm/Optimization icon
   - **Connections:** Dashed lines to all 4 components above

**Internal Flow:**
- Autoencoder → SOM (arrow: "Latent z")
- SOM → Attention (arrow: "Features")
- Attention → DBN (arrow: "Weighted Features")
- PSO → All components (dashed arrows: "Hyperparameters")

**Output Arrow:** Right-pointing arrow labeled "Class Probabilities p = (p₁, ..., pₖ)"

**Compound Loss Display (bottom of layer):**
- Box: Light Teal background
- Text: "L_total = λ_CE·L_CE + λ_AE·L_AE + λ_SOM·L_SOM" (12pt, italic)
- Sub-text: "λ_CE=1.0, λ_AE=0.5, λ_SOM=0.5" (10pt)

---

## 🛡️ LAYER 3: DETECTION LAYER

**Position:** Center-Right
**Shape:** Large Rectangle (Width: 250px, Height: 350px)
**Color:** Orange (#FFB74D)
**Border:** Dark Orange (#F57C00), 2px solid
**Icon:** Shield/Security icon (top-left corner)

**Title:** "DETECTION LAYER" (Bold, 18pt, Dark Orange #F57C00)

**Sub-Components (4 boxes, stacked vertically):**

1. **Inference Engine**
   - Box: Orange background
   - Text: "Inference Engine" (Bold, 14pt)
   - Sub-text: "Batch Size: 128" (12pt)
   - Sub-text: "Forward Pass" (12pt)
   - Icon: Lightning/Processing icon

2. **Anomaly Score Calculator**
   - Box: Orange background
   - Text: "Anomaly Scoring" (Bold, 14pt)
   - Formula: "s_AE = MSE(x, x̂)" (10pt)
   - Formula: "s_SOM = BMU Distance + U-matrix" (10pt)
   - Formula: "s = 0.5·s_AE + 0.5·s_SOM" (12pt, bold)
   - Icon: Calculator/Score icon

3. **Threshold Filter**
   - Box: Orange background
   - Text: "Threshold Filter" (Bold, 14pt)
   - Sub-text: "τ_conf = 0.7" (12pt, bold)
   - Decision logic:
     - "If: class ≠ 'normal' AND c ≥ τ_conf" (10pt)
     - "Then: → Attack Record" (10pt, green)
     - "Else: → Normal (discard)" (10pt, gray)
   - Icon: Filter/Gate icon

4. **Attack Record Generator**
   - Box: Orange background
   - Text: "Attack Record Generator" (Bold, 14pt)
   - Fields list (10pt):
     - "• Attack ID (unique)"
     - "• Timestamp (UTC)"
     - "• Attack Type"
     - "• Confidence Score (c)"
     - "• Anomaly Score (s)"
     - "• Network Metadata"
   - Severity levels:
     - "Critical: c ≥ 0.9" (red)
     - "High: 0.7 ≤ c < 0.9" (orange)
     - "Medium: 0.4 ≤ c < 0.7" (yellow)
   - Icon: Document/Record icon

**Output Arrows:**
- Right arrow: "Attack Records" → Blockchain Layer
- Down-right arrow: "High Confidence" → Notification Layer
- Right arrow: "All Records" → API Layer

---

## ⛓️ LAYER 4: BLOCKCHAIN LAYER

**Position:** Bottom-Center
**Shape:** Large Rectangle (Width: 300px, Height: 200px)
**Color:** Purple (#7986CB)
**Border:** Dark Purple (#3F51B5), 2px solid
**Icon:** Blockchain/Chain icon (top-left corner)

**Title:** "BLOCKCHAIN LAYER" (Bold, 18pt, White #FFFFFF)

**Sub-Components (3 boxes, horizontal flow):**

1. **Smart Contract**
   - Box: Purple background, white text
   - Text: "Smart Contract" (Bold, 14pt)
   - Sub-text: "AttackRegistry.sol" (12pt)
   - Sub-text: "Solidity 0.8.28" (10pt, italic)
   - Functions list (10pt):
     - "• recordAttack()"
     - "• verifyAttack()"
     - "• getAttackCount()"
   - Icon: Contract/Code icon

2. **Blockchain Client**
   - Box: Purple background, white text
   - Text: "Blockchain Client" (Bold, 14pt)
   - Sub-text: "Web3.py" (12pt)
   - Sub-text: "Transaction Manager" (12pt)
   - Sub-text: "Gas: 1 Gwei" (10pt)
   - Icon: Client/Connection icon

3. **Ethereum Network**
   - Box: Purple background, white text
   - Text: "Ethereum Network" (Bold, 14pt)
   - Sub-text: "Async Processing" (12pt)
   - Sub-text: "Transaction Confirmation" (12pt)
   - Icon: Network/Blockchain icon

**Flow:** Smart Contract → Blockchain Client → Ethereum Network

**Output Arrows (dashed, upward):**
- "Transaction Hash" → Notification Layer
- "Transaction Hash" → API Layer

---

## 📧 LAYER 5: NOTIFICATION LAYER

**Position:** Bottom-Right
**Shape:** Medium Rectangle (Width: 200px, Height: 150px)
**Color:** Pink/Red (#E91E63)
**Border:** Dark Pink (#C2185B), 2px solid
**Icon:** Bell/Alert icon (top-left corner)

**Title:** "NOTIFICATION LAYER" (Bold, 18pt, White #FFFFFF)

**Sub-Components (2 boxes, stacked):**

1. **Alert Classifier**
   - Box: Pink background, white text
   - Text: "Alert Classifier" (Bold, 14pt)
   - Sub-text: "Severity Filter" (12pt)
   - Sub-text: "Critical/High (c ≥ 0.7)" (12pt)
   - Icon: Classifier/Filter icon

2. **Email Service**
   - Box: Pink background, white text
   - Text: "Email Service" (Bold, 14pt)
   - Sub-text: "SMTP + TLS" (12pt)
   - Sub-text: "HTML Format" (12pt)
   - Icon: Email/Mail icon

**Flow:** Alert Classifier → Email Service

**Output Arrow:** Right arrow labeled "Email Alerts → Administrators"

---

## 🌐 LAYER 6: API LAYER

**Position:** Top-Right
**Shape:** Medium Rectangle (Width: 250px, Height: 200px)
**Color:** Blue (#2196F3)
**Border:** Dark Blue (#1565C0), 2px solid
**Icon:** API/Network icon (top-left corner)

**Title:** "API LAYER" (Bold, 18pt, White #FFFFFF)

**Sub-Components:**

1. **RESTful API**
   - Box: Blue background, white text
   - Text: "RESTful API" (Bold, 14pt)
   - Sub-text: "FastAPI + Uvicorn" (12pt)
   - Sub-text: "CORS Enabled" (12pt)
   - Icon: API/Server icon

2. **Endpoints List** (below RESTful API box)
   - Text: "Endpoints:" (Bold, 12pt)
   - List (10pt):
     - "• GET /health"
     - "• POST /predict"
     - "• POST /detect"
     - "• GET /attacks"
     - "• GET /stats"
   - Highlight: "Throughput: 6,800 samples/s" (12pt, bold, yellow highlight)

**Output Arrow:** Right arrow labeled "JSON Responses → Dashboard/External Clients"

---

## 🔄 CONNECTIONS AND ARROWS

**Primary Data Flow (Solid Arrows, 2px, Dark Gray #424242):**
1. Data Layer → Model Layer: "Feature Vectors (Normalized)"
2. Model Layer → Detection Layer: "Class Probabilities p = (p₁, ..., pₖ)"
3. Detection Layer → Blockchain Layer: "High Confidence Attack Records"
4. Detection Layer → Notification Layer: "Critical/High Severity"
5. Detection Layer → API Layer: "All Attack Records"
6. Notification Layer → External: "Email Alerts → Administrators"
7. API Layer → External: "JSON Responses → Dashboard/Clients"

**Secondary Flow (Dashed Arrows, 1px, Gray #757575):**
1. Blockchain Layer → Notification Layer: "Transaction Hash" (dashed, upward)
2. Blockchain Layer → API Layer: "Transaction Hash" (dashed, upward)

**Internal Model Flow (within Hybrid Model Layer):**
- Autoencoder → SOM: "Latent z"
- SOM → Attention: "Features"
- Attention → DBN: "Weighted Features"
- PSO → All components: "Hyperparameters" (dashed)

---

## 📊 KEY METRICS BOX

**Position:** Top-Center (above all layers)
**Shape:** Horizontal Banner
**Color:** Light Gray (#F5F7FA)
**Border:** Gray (#BDBDBD), 1px

**Content:**
- "System Performance:" (Bold, 14pt)
- "Accuracy: 99.88% (NSL-KDD binary) | 98.09% (multi-class)" (12pt)
- "Throughput: 6,800 samples/second | Test Time: 0.38-0.50s" (12pt)
- "Training Time: 93-114.8s | Efficiency: 9× faster training, 12.8× faster inference" (12pt)

---

## 🎨 COLOR SCHEME SUMMARY

| Layer | Background Color | Border Color | Text Color |
|-------|-----------------|--------------|------------|
| Data Layer | #E3F2FD (Light Blue) | #1976D2 (Dark Blue) | #1976D2 |
| Model Layer | #3FA7A1 (Soft Teal) | #00695C (Dark Teal) | #FFFFFF |
| Detection Layer | #FFB74D (Orange) | #F57C00 (Dark Orange) | #000000 |
| Blockchain Layer | #7986CB (Purple) | #3F51B5 (Dark Purple) | #FFFFFF |
| Notification Layer | #E91E63 (Pink) | #C2185B (Dark Pink) | #FFFFFF |
| API Layer | #2196F3 (Blue) | #1565C0 (Dark Blue) | #FFFFFF |

---

## 📝 ADDITIONAL ELEMENTS

**Legend Box (Bottom-Left):**
- "Legend:" (Bold, 12pt)
- Solid Arrow: "Primary Data Flow"
- Dashed Arrow: "Secondary/Async Flow"
- Colors: Show color swatches for each layer

**Title (Top):**
- "IoT Intrusion Detection System Architecture" (Bold, 24pt, Dark Blue #1F3C88)
- "Hybrid Deep Learning, Blockchain, and MEC Framework" (18pt, Gray #757575)

---

## ✅ FINAL CHECKLIST

- [ ] All 6 layers created with correct colors
- [ ] Sub-components added inside each layer
- [ ] Arrows showing data flow (solid and dashed)
- [ ] Labels on all arrows
- [ ] Icons for each layer
- [ ] Key metrics box at top
- [ ] Legend box at bottom
- [ ] Title at top
- [ ] Professional, clean appearance
- [ ] High contrast for readability
- [ ] Export as SVG/PNG (300 DPI minimum)

---

**This description can be used with:**
- Draw.io AI features
- ChatGPT/DALL-E for diagram generation
- Claude for architecture visualization
- Any AI tool that generates diagrams from text

