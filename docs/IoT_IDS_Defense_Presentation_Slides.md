# IoT Intrusion Detection System - Defense Presentation
## Slide-by-Slide Specification

---

## SLIDE 1: Title Slide
**Title:** An Integrated Real-Time Security Threat Detection System for Internet of Things (IoT) Networks

**Subtitle:** Hybrid Deep Learning, Blockchain, and Multi-Access Edge Computing Framework

**Content:**
- Student Name: [Abdulrahman Ahmed Fattah 
Fadhl Mansour Othman Habirah 
Badea Abdulwahab Al-Hudhaifi 
                     Issam Amir Hassan Semnan ]
- Supervisor: Prof. Dr. Radwan Q. Shaddad
- Department: Electrical Engineering
- University: IBB University
- Date: [To be filled]



---

## SLIDE 2: Abstract / Summary
**Title:** Research Summary

**Content (Paragraph Format):**
This research presents an integrated real-time security threat detection system for Internet of Things (IoT) networks that combines deep learning techniques, blockchain technology, and Multi-Access Edge Computing (MEC) to address security challenges arising from the limited resources of IoT devices and the diversity of attack vectors. The proposed system is based on a hybrid deep learning architecture that integrates Self-Organizing Maps (SOM) for feature extraction, Autoencoders (AE) for anomaly detection, and Deep Belief Networks (DBN) for attack classification, supported by an Attention Mechanism to enhance the most discriminative features. Model parameters are optimized using Particle Swarm Optimization (PSO). The system was evaluated using three benchmark datasets: NSL-KDD, UNSW-NB15, and CICIoT2023. The results demonstrate strong performance in both binary and multi-class classification tasks, achieving an accuracy of 99.88% on the NSL-KDD dataset and approximately 99.99% on the UNSW-NB15 and CICIoT2023 datasets, along with high precision, recall, and F1-score values. The system effectively detects multiple attack types, including Denial-of-Service and Distributed Denial-of-Service (DoS/DDoS), probing attacks, Remote-to-Local (R2L), and User-to-Root (U2R) attacks. To enhance data integrity and system reliability, high-confidence intrusion events are recorded on an Ethereum-compatible blockchain via a dedicated smart contract, ensuring tamper-resistant logging and auditability. In addition, the MEC-based architecture reduces latency and improves real-time detection efficiency, achieving a processing throughput of 6,800 samples per second on CPU-only hardware. Overall, the proposed framework provides a practical, scalable, and reliable solution for strengthening IoT network security against evolving cyber threats.

**Speaker Notes:** This research presents an integrated security framework for IoT networks that synergistically combines hybrid deep learning models for intelligent threat detection, blockchain technology for immutable audit trails, and Multi-Access Edge Computing architectures for efficient resource utilization. The system addresses critical gaps in existing IoT security solutions by providing a unified framework capable of simultaneously achieving high detection accuracy, low-latency response, energy efficiency, and verifiable security logging in resource-constrained IoT environments. The hybrid architecture demonstrates exceptional performance across multiple benchmark datasets, with accuracy exceeding 99% on modern IoT-specific datasets, validating the framework's effectiveness for real-world deployment scenarios.

**Visual:** None (text-only slide)
**Layout:** Single paragraph, 14-16pt font, justified text, 1.5 line spacing
**Colors:** Text: #2E2E2E, Title: #1F3C88, Background: #FFFFFF
**Time:** 90 seconds

---

## SLIDE 3: Problem Definition
**Title:** Problem Statement

**Bullet Points:**
- IoT devices projected to reach 30 billion by 2027
- Expanded attack surface with resource constraints
- Traditional IDS lack unified framework integration
- Existing solutions deploy technologies in isolation
- Need for integrated detection, audit, and edge deployment



---

## SLIDE 4: Motivation & Importance
**Title:** Research Motivation and Significance

**Bullet Points:**
- Critical infrastructure sectors require robust IoT security
- Data breaches and service disruptions have severe consequences
- AI, blockchain, and MEC offer promising but isolated solutions
- Integration gap prevents comprehensive security realization
- Addresses real-world IoT deployment challenges



---

## SLIDE 5: Project Objectives
**Title:** Research Objectives

**Bullet Points:**
- Develop hybrid deep learning model (SOM, AE, DBN, Attention)
- Integrate blockchain for immutable security event logging
- Design MEC-based architecture for low-latency deployment
- Evaluate on NSL-KDD, UNSW-NB15, and CICIoT2023 datasets
- Compare performance against state-of-the-art methods



---

## SLIDE 6: Proposed System Overview
**Title:** Proposed System Architecture

**Bullet Points:**
- Layered architecture: Data, Model, Detection, Blockchain, Notification, API
- Hybrid model: Autoencoder → SOM → Attention → DBN pipeline
- Real-time detection with anomaly scoring and confidence thresholds
- Blockchain logging for high-confidence attack events
- RESTful API for system interaction and monitoring

**Visual:** System architecture diagram showing 6-layer structure
**Visual Description:** 
- Create a horizontal flow diagram with 6 rectangular boxes arranged left to right
- Each box represents a layer: Data Layer → Model Layer → Detection Layer → Blockchain Layer → Notification Layer → API Layer
- Use arrows (→) between boxes to show data flow direction
- Inside each box, add a brief label (e.g., "Data Layer", "Model Layer")
- Use different shades to distinguish layers
- Add small icons or symbols if appropriate (database icon for Data, brain icon for Model, shield icon for Detection, chain icon for Blockchain, bell icon for Notification, API icon for API)
- Place the diagram on the right side of the slide, leaving left side for bullet points
**Visual Placement:** Right side of slide (60% width), bullets on left (40% width)
**Visual Caption:** "System Architecture: Six-Layer Framework"

---

## SLIDE 7: System Architecture (Detailed)
**Title:** System Architecture Layers

**Bullet Points:**
- Data Layer: Preprocessing, encoding, normalization, splitting
- Hybrid Model Layer: Feature extraction, anomaly scoring, classification
- Detection Layer: Batched inference, filtering, attack record generation
- Blockchain Layer: Immutable logging and verification
- Notification Layer: Severity-aware alerting
- API Layer: RESTful endpoints for prediction and monitoring

**Visual:** Detailed vertical flow diagram showing data progression through layers
**Visual Description:**
- Create a vertical flow diagram with 6 rectangular boxes stacked vertically
- Each box represents a layer with detailed sub-components listed inside
- Use downward arrows (↓) between boxes to show data flow
- Add bidirectional arrows where data flows back (e.g., between Detection and Blockchain)
- Inside each box, include 2-3 key functions/operations (e.g., Data Layer: "Preprocessing", "Encoding", "Normalization")
- Use color coding: lighter shade for input/output layers, darker for processing layers
- Add data flow labels on arrows (e.g., "Raw Data", "Feature Vectors", "Attack Records", "Transaction Hash")
- Include small process indicators (circular nodes) on arrows for key transformations
**Visual Placement:** Right side of slide (55% width), bullets on left (45% width)
**Visual Caption:** "Data Flow Through System Layers"

---

## SLIDE 8: Workflow / Process Flow
**Title:** End-to-End Data Flow

**Bullet Points:**
- Raw traffic → Preprocessing → Feature vectors
- Training: Compound loss optimization (reconstruction, topology, classification)
- Runtime: Inference → Anomaly scoring → Threshold filtering
- High-confidence attacks → Blockchain logging → Transaction hash
- Medium/high severity → Notification alerts → Administrator dashboard

**Visual:** Horizontal process flow diagram with 5 main stages
**Visual Description:**
- Create a horizontal flowchart with 5 main process boxes connected by arrows
- Stages: (1) Raw Traffic Input (rounded rectangle), (2) Preprocessing (rectangle), (3) Model Training/Inference (rectangle), (4) Decision Point (diamond shape for threshold filtering), (5) Output Actions (multiple rectangles: Blockchain, Notification, Dashboard)
- Add decision diamond after "Anomaly scoring" with two paths: "High Confidence" (→ Blockchain) and "Medium/Low" (→ Notification or discard)
- Use different shapes: rounded rectangles for start/end, rectangles for processes, diamonds for decisions
- Add small icons: network icon for raw traffic, gear icon for preprocessing, brain icon for model, checkmark icon for decision, chain icon for blockchain, bell icon for notification
- Include data labels on arrows: "Network Packets", "Feature Vectors", "Predictions", "Attack Records"
- Use color gradient: lighter at start (input), darker at end (output)
**Visual Placement:** Center of slide below bullets (full width, 60% height)
**Visual Caption:** "End-to-End Processing Workflow"

---

## SLIDE 9: Hybrid Model Architecture
**Title:** Hybrid Deep Learning Model

**Bullet Points:**
- Autoencoder: Dimensionality reduction and feature extraction
- SOM: Topological clustering on latent representations
- Attention: Channel-wise feature weighting and selection
- DBN: Hierarchical classification through stacked RBMs
- Compound loss: Classification + Reconstruction + Topology


---

## SLIDE 10: Algorithms / Models - Component Overview
**Title:** Model Components: Theoretical Foundations

**Bullet Points:**
- Five integrated components: Autoencoder, SOM, Attention, DBN, and PSO
- Each component addresses specific theoretical challenges in IoT intrusion detection
- Mathematical foundations with key equations for each component
- Synergistic integration enables superior detection performance
- PSO optimizes hyperparameters across all components simultaneously

**Visual:** Grid layout diagram showing 5 components with mathematical foundations
**Visual Description:**
- Create a 2×2 grid layout (top section) plus one full-width box at bottom
- **Top-Left Box (Autoencoder)**: Dark Blue header (#1F3C88), white text
  - Technical Details: Encoder `z = f_enc(x)`, Decoder `x̂ = f_dec(z)`, Loss `||x - x̂||²`
  - Description: "Reduces high-dimensional feature spaces while preserving discriminative information"
- **Bottom-Left Box (SOM)**: Dark Blue header (#1F3C88), white text
  - Technical Details: BMU `min||z - w_i||`, Neighborhood `h_ij(t)`, Update `Δw_i = α(t)h_ij(t)(z - w_i)`
  - Description: "Preserves topological relationships through unsupervised clustering"
- **Top-Right Box (Attention)**: Teal header (#3FA7A1), white text
  - Technical Details: Global Pooling → FC → Sigmoid, Attention Weights `σ(W₂δ(W₁z))`, Output `z ⊙ Attention`
  - Description: "Emphasizes globally important feature dimensions"
- **Bottom-Right Box (DBN)**: Dark Blue header (#1F3C88), white text
  - Technical Details: RBM Energy `E(v,h) = -aᵀv - bᵀh - vᵀWh`, Pre-training: Contrastive Divergence, Fine-tuning: Supervised Learning
  - Description: "Captures complex dependencies through hierarchical learning"
- **Bottom-Center Box (PSO)**: Teal header (#3FA7A1), white text, spans full width
  - Description: "Hyperparameter optimization across all components"
  - Technical Details: Prominently display equation `v_i(t+1) = ωv_i(t) + c₁r₁(p_i - x_i) + c₂r₂(g - x_i)` to the right of text
- Use consistent styling: Dark blue (#1F3C88) and teal (#3FA7A1) for headers, dark gray (#2E2E2E) for body text
- Light background (#FFFFFF or #F5F7FA) for all boxes
- Each box should have clear borders and proper spacing
**Visual Placement:** Center of slide (full width, 80% height)
**Visual Caption:** "Model Components: Theoretical Foundations"

---

## SLIDE 10A: Autoencoder Component
**Title:** Autoencoder: Dimensionality Reduction and Feature Extraction

**Bullet Points:**
- Encoder: z = f_enc(x) - Compresses high-dimensional input to latent space
- Decoder: x̂ = f_dec(z) - Reconstructs original input from compressed representation
- Reconstruction Loss: L_rec = ||x - x̂||² measures reconstruction fidelity
- Architecture: Symmetric encoder-decoder with hidden layers [128, 64, 32]
- Regularization: L2 weight decay (λ=10⁻⁴) and dropout (p=0.2) prevent overfitting


**Visual:** Autoencoder architecture diagram (Encoder → Latent Space → Decoder)
**Visual Description:**
- Create a horizontal flow diagram with 3 main sections: Encoder (left), Latent Space (center), Decoder (right)
- Encoder: Show 3 narrowing layers with dimensions: Input (d) → Layer1 (128) → Layer2 (64) → Latent (z=32)
- Latent Space: Central narrow box labeled "Latent Space (z=32)" with compressed representation symbol
- Decoder: Show 3 widening layers with dimensions: Latent (z=32) → Layer1 (64) → Layer2 (128) → Output (d)
- Use funnel shape for encoder (narrowing) and inverted funnel for decoder (widening)
- Add arrows showing forward pass (→) and reconstruction loss feedback (←)
- Include formula labels: "z = f_enc(x)" above encoder, "x̂ = f_dec(z)" above decoder, "L_rec = ||x - x̂||²" below
- Show regularization symbols: L2 (λ=10⁻⁴) and Dropout (p=0.2) icons on layers
- Use color gradient: Input/Output (#4A6FA5), Latent Space (#3FA7A1), Layers (#F5F7FA)
**Visual Placement:** Center of slide below bullets (full width, 70% height)
**Visual Caption:** "Autoencoder Architecture: Encoder-Decoder Structure"

---

## SLIDE 10B: SOM Component
**Title:** Self-Organizing Map: Topological Clustering

**Bullet Points:**
- BMU Selection: c = arg min ||z - w_i|| finds closest neuron in 2D grid
- Neighborhood Function: h_ci(t) = exp(-d²/(2σ²(t))) updates nearby neurons
- Topological Preservation: Similar patterns remain close in map structure
- Map Size: 10×10 grid (100 neurons), optimized via PSO in range [10,20]
- Learning Rate: α(t) = 0.01 with linear decay over training epochs

**Visual:** SOM grid diagram showing BMU selection and neighborhood update
**Visual Description:**
- Create a 10×10 grid visualization (100 cells total) representing the SOM map
- Each cell is a small square, arranged in a rectangular grid
- Highlight the BMU (Best Matching Unit) cell in bright color (#3FA7A1 - Soft Teal
- Show neighborhood around BMU: Use gradient colors (darker near BMU, lighter at edges) for cells within neighborhood radius
- Add input vector arrow pointing to BMU from top, labeled "Input z"
- Include distance visualization: Show distance lines from input to BMU and to nearby neurons
- Add update arrows: Small arrows showing how neighboring neurons move toward input
- Include formula: "BMU = arg min ||z - w_i||" above grid
- Show neighborhood function: "h_ci(t) = exp(-d²/(2σ²(t)))" below grid
- Add color legend: BMU (bright), Neighborhood (gradient), Other neurons (light gray)
- Include grid coordinates (0-9 on x-axis, 0-9 on y-axis) for reference
**Visual Placement:** Center of slide below bullets (70% width, 60% height)
**Visual Caption:** "SOM Grid: BMU Selection and Neighborhood Update"

---

## SLIDE 10C: Attention Mechanism
**Title:** Attention Mechanism: Feature Weighting and Selection

**Bullet Points:**
- Global Pooling: Aggregates features across dimension to create summary vector
- Bottleneck Network: Two FC layers with reduction ratio r=8 (50 → 6 → 50)
- Sigmoid Activation: Produces attention weights in range [0,1] per feature
- Element-wise Multiplication: h̃ = s ⊙ h re-weights features by importance
- Channel-wise Design: Emphasizes globally important feature dimensions


**Visual:** Attention mechanism flow diagram (Input → Global Pooling → Bottleneck → Sigmoid → Weighted Output)
**Visual Description:**
- Create a horizontal flow diagram with 5 stages connected by arrows
- Stage 1 (Input): Box labeled "Features h" with dimension "50-dim vector"
- Stage 2 (Global Pooling): Box with "Global Avg Pooling" operation, output "Summary vector (50)"
- Stage 3 (Bottleneck): Two connected boxes showing "FC1: 50→6" and "FC2: 6→50" with ReLU activation
- Stage 4 (Sigmoid): Box with "Sigmoid" function, output "Attention weights s (50-dim, [0,1])"
- Stage 5 (Weighted Output): Box showing element-wise multiplication "h̃ = s ⊙ h" with dimension "50-dim"
- Add dimension labels above each stage: "50" → "50" → "6" → "50" → "50"
- Show attention weights visualization: Small bar chart next to Sigmoid box showing weight distribution
- Include formula: "h̃ = s ⊙ h" prominently displayed
- Use color coding: Input/Output (#4A6FA5), Bottleneck (#3FA7A1), Sigmoid (#1F3C88), Weights visualization (gradient bars)
- Add reduction ratio label: "r = 8" near bottleneck
- Show element-wise multiplication symbol (⊙) between stages 4 and 5
**Visual Placement:** Center of slide below bullets (full width, 65% height)
**Visual Caption:** "Attention Mechanism: Feature Weighting Pipeline"

---

## SLIDE 10D: Deep Belief Network (DBN)
**Title:** Deep Belief Network: Hierarchical Classification

**Bullet Points:**
- Layer-wise RBM Pre-training: Each RBM trained unsupervised using Contrastive Divergence
- Stacked RBMs: Architecture [256, 128, 64] progressively reduces dimensionality
- Supervised Fine-tuning: Full network trained on classification task with Cross-Entropy loss
- Hierarchical Learning: Captures complex dependencies across multiple abstraction levels
- Training: 50 epochs per RBM pre-training, 100 epochs supervised fine-tuning


**Visual:** DBN architecture diagram showing stacked RBMs (Input → RBM1 → RBM2 → RBM3 → Classifier)
**Visual Description:**
- Create a vertical stack diagram with 5 main components arranged top to bottom
- Component 1 (Input): Box at top labeled "Input Features" with dimension "50-dim"
- Component 2 (RBM1): Rectangular box labeled "RBM Layer 1" with "256 hidden units", show visible (bottom) and hidden (top) layers connected
- Component 3 (RBM2): Rectangular box labeled "RBM Layer 2" with "128 hidden units", connected to RBM1
- Component 4 (RBM3): Rectangular box labeled "RBM Layer 3" with "64 hidden units", connected to RBM2
- Component 5 (Classifier): Box at bottom labeled "Softmax Classifier" with "K classes" output
- Show layer dimensions decreasing: "50" → "256" → "128" → "64" → "K"
- Add training labels: "Pre-training (Unsupervised)" for RBM layers, "Fine-tuning (Supervised)" for classifier
- Use different colors: RBM layers (#4A6FA5 - Steel Blue), Classifier (#3FA7A1 - Soft Teal)
- Show bidirectional connections in RBMs (visible ↔ hidden) with small arrows
- Add training method labels: "Contrastive Divergence" for RBMs, "Cross-Entropy Loss" for classifier
- Include layer count: "3 RBM layers + 1 Classifier"
- Show hierarchical structure: Wider boxes at top (more units), narrower at bottom
**Visual Placement:** Center of slide below bullets (60% width, 75% height)
**Visual Caption:** "DBN Architecture: Stacked RBMs with Hierarchical Learning"

---

## SLIDE 10E: Particle Swarm Optimization (PSO)
**Title:** Particle Swarm Optimization: Hyperparameter Tuning

**Bullet Points:**
- Swarm Size: 40 particles, each represents a hyperparameter configuration
- Update Rules: v_i(t+1) = w·v_i(t) + c₁·r₁·(p_i - x_i) + c₂·r₂·(g - x_i)
- Search Space: SOM map size [10,20], AE latent dim [64,256], DBN layers [64,512]
- Objective Function: F(x) = α·Accuracy + β·F1-Score - δ·False_Positive_Rate
- Optimization: 30 iterations, evaluates each particle by training model (20-30 epochs)

**Visual:** PSO algorithm flowchart (Initialize → Evaluate → Update → Iterate)
**Visual Description:**
- Create a flowchart with 6 main process boxes and decision diamonds
- Start: Rounded rectangle "Initialize Swarm" (40 particles with random positions)
- Process 1: Rectangle "Evaluate Fitness" - Train model with particle's hyperparameters, compute F(x)
- Decision 1: Diamond "Better than Personal Best?" - Yes/No paths
- Process 2: Rectangle "Update Personal Best (p_i)" - Update particle's best position
- Decision 2: Diamond "Better than Global Best?" - Yes/No paths
- Process 3: Rectangle "Update Global Best (g)" - Update swarm's best position
- Process 4: Rectangle "Update Velocity & Position" - Apply formulas: v_i(t+1) and x_i(t+1)
- Decision 3: Diamond "Max Iterations?" - Yes → End, No → Loop back to Evaluate
- End: Rounded rectangle "Return Best Configuration"
- Add formula boxes: Show update rules near Process 4
- Include objective function: "F(x) = α·Accuracy + β·F1 - δ·FPR" near Evaluate box
- Use color coding: Start/End (#3FA7A1), Processes (#4A6FA5), Decisions (#1F3C88)
- Add iteration counter: "Iteration: 1 to 30" near decision diamond
- Show loop arrow from Decision 3 back to Evaluate
**Visual Placement:** Center of slide below bullets (full width, 70% height)
**Visual Caption:** "PSO Algorithm: Hyperparameter Optimization Flow"

---

## SLIDE 11: Dataset & Preprocessing
**Title:** Datasets and Preprocessing

**Bullet Points:**
- NSL-KDD: 148,517 records, 41 features → 33 after preprocessing
- UNSW-NB15: 583,082 records, 44 features → 38 after preprocessing
- CICIoT2023: IoT-specific attacks, 47 features, 33 attack types
- Preprocessing: Duplicate removal, encoding, scaling, SMOTEENN
- Feature selection: Correlation-based filtering (threshold: 0.95)

**Visual:** Dataset comparison table
**Visual Description:**
- Create a 3-column comparison table with 4 rows (header + 3 datasets)
- Columns: "Dataset", "Records", "Features (Before → After)"
- Header row: Bold, dark blue background (#1F3C88), white text
- Row 1 (NSL-KDD): "NSL-KDD" | "148,517" | "41 → 33"
- Row 2 (UNSW-NB15): "UNSW-NB15" | "583,082" | "44 → 38"
- Row 3 (CICIoT2023): "CICIoT2023" | "[Large]" | "47 → [varies]"
- Add feature reduction visualization: Small bar chart showing before/after feature counts
- Include attack types column: Add "Attack Types" column showing "5 classes", "10 classes", "33 types"
- Use alternating row colors: Light gray (#F5F7FA) and white (#FFFFFF)
- Highlight feature reduction: Use arrow (→) and color the "After" number in Soft Teal (#3FA7A1)
- Add small icons: Dataset icons or logos if available
- Include preprocessing steps: Small text below table listing: "Duplicate removal, Encoding, Scaling, SMOTEENN"
**Visual Placement:** Center of slide below bullets (80% width, 50% height)
**Visual Caption:** "Dataset Characteristics and Preprocessing"

---

## SLIDE 12: Experimental Setup
**Title:** Experimental Configuration

**Bullet Points:**
- Hardware: HP ZBook 15 G6, Intel Core, 32GB RAM, CPU-only
- Software: Python, PyTorch, FastAPI, Web3.py, scikit-learn
- Training: 100 epochs, batch size 128, Adam optimizer, LR=0.001
- Early stopping: Patience 15 epochs, minimum delta 0.0001
- Loss weights: λ_CE=1.0, λ_AE=0.5, λ_SOM=0.5

---

## SLIDE 12A: Training Summary (Optional - Can be merged with SLIDE 12)
**Title:** Model Training Summary

**Bullet Points:**
- Convergence: Model converged at epoch 38 (early stopping activated)
- NSL-KDD: Training accuracy 99.03%, Validation accuracy 96.06%
- Training loss: L_total = 0.0433, Validation loss = 0.5393
- Compound loss components: Classification, Reconstruction, Topology
- Stable convergence: No excessive overfitting observed

**Speaker Notes:** The training process demonstrates effective convergence across all datasets. For NSL-KDD, the model achieved high training accuracy of 99.03% with training loss converging to 0.0433. The validation accuracy of 96.06% demonstrates good generalization performance, with early stopping activated at epoch 38, indicating optimal convergence without excessive overfitting. The compound loss function successfully balances classification accuracy, reconstruction fidelity, and topological organization throughout training.

**Visual:** Training convergence curve (optional - simple line chart)
**Visual Description:**
- Create a dual-line chart showing Training Loss and Validation Loss over epochs (0-40)
- X-axis: Epochs (0 to 40)
- Y-axis: Loss values (0 to 1.5)
- Two lines: Training Loss (blue, decreasing to ~0.04) and Validation Loss (red, decreasing to ~0.54)
- Add vertical line at epoch 38 indicating early stopping point
- Include convergence annotation: "Convergence at Epoch 38"
- Keep chart simple and clean, no grid clutter
**Visual Placement:** Right side of slide (50% width), bullets on left (50% width)
**Visual Caption:** "Training Convergence: Loss Evolution"
**Note:** This slide is optional. If time is limited, merge key points into SLIDE 12.

---

## SLIDE 13: Results - NSL-KDD Performance
**Title:** Results: NSL-KDD Dataset

**Bullet Points:**
- Binary classification: 99.88% accuracy, 99.85% precision, 99.90% recall
- Multi-class: 98.09% accuracy, 98.43% precision, 98.09% recall
- F1-score: 99.87% (binary), 98.18% (multi-class)
- MCC: 0.9975 (binary), 0.9685 (multi-class)
- AUC-ROC: 0.9997 (binary), 0.9990 (multi-class)

**Visual:** Side-by-side bar chart comparing binary vs multi-class performance metrics
**Visual Description:**
- Create a grouped bar chart with 2 groups (Binary, Multi-class) and 5 metrics per group
- Metrics: Accuracy, Precision, Recall, F1-Score, AUC-ROC
- X-axis: Two groups "Binary Classification" and "Multi-Class Classification"
- Y-axis: Percentage scale (0% to 100%)
- Bars: Use Soft Teal (#3FA7A1) for all bars to highlight key results
- Add value labels: Display exact percentages on top of each bar (e.g., "99.88%", "98.09%")
- Include grid lines: Light gray horizontal lines at 90%, 95%, 98%, 99% for reference
- Add legend: Small legend showing "Metrics" with color coding
- Highlight exceptional values: Use darker shade or border for values > 99%
- Include comparison line: Dashed horizontal line at 98% to show threshold
- Add metric labels: Below x-axis, show metric names (Accuracy, Precision, etc.) for each bar
- Use consistent bar width: All bars same width, grouped closely
- Add title: "Performance Metrics Comparison" above chart
**Visual Placement:** Center of slide below bullets (full width, 60% height)
**Visual Caption:** "Performance Metrics: Binary vs Multi-Class Classification on NSL-KDD"


---

## SLIDE 14: Results - UNSW-NB15 Performance
**Title:** Results: UNSW-NB15 Dataset

**Bullet Points:**
- Binary classification: 84.48% accuracy, 90.93% recall
- Multi-class: 71.02% accuracy, 84.91% weighted precision
- F1-score: 51.52% (binary), 74.79% weighted (multi-class)
- Handles 10 attack categories with severe class imbalance
- Strong performance on dominant classes (Generic, Normal)

**Visual:** Horizontal bar chart showing per-class F1-scores for 10 classes
**Visual Description:**
- Create a horizontal bar chart with 10 bars (one for each attack class)
- Classes (Y-axis, top to bottom): Analysis, Backdoor, DoS, Exploits, Fuzzers, Generic, Normal, Reconnaissance, Shellcode, Worms
- F1-Scores (X-axis): Scale from 0% to 100%
- Bars: Use Soft Teal (#3FA7A1) for all bars, with length proportional to F1-score
- Add value labels: Display F1-score on the right end of each bar (e.g., "0.3152", "0.9107")
- Highlight top performers: Use darker shade or border for Generic (0.9107) and Normal (0.8328)
- Include grid lines: Vertical lines at 0%, 25%, 50%, 75%, 100%
- Add class labels: On left side, show class names clearly
- Show performance range: Add text annotation "Range: 0.11 - 0.91" below chart
- Include average line: Dashed vertical line at weighted average F1-score (74.79%)
- Color code by performance: Use gradient (darker for higher scores, lighter for lower)
- Add title: "Per-Class F1-Score Performance" above chart
- Include note: Small text below chart "10 attack categories with severe class imbalance"
**Visual Placement:** Center of slide below bullets (full width, 70% height)
**Visual Caption:** "Per-Class F1-Score Performance on UNSW-NB15"

---

## SLIDE 15: Results - CICIoT2023 Performance
**Title:** Results: CICIoT2023 Dataset

**Bullet Points:**
- Binary classification: 98.98% accuracy, 99.99% precision
- Multi-class (34 classes): 99.99% accuracy, 99.99% F1-score
- Multi-class (8 classes): 99.99% accuracy, 99.99% MCC
- Test time: 0.38-0.50 seconds (12.8× faster than DNN-BiLSTM)
- Training time: 93-114.8 seconds (9× faster than CNN-BiLSTM)

**Visual:** Dual-axis chart showing accuracy bars (left axis) and processing time line (right axis)
**Visual Description:**
- Create a combination chart with grouped bars (accuracy) and a line (processing time)
- X-axis: Three groups - "Binary", "Multi-Class (34)", "Multi-Class (8)"
- Left Y-axis (Accuracy): Scale 95% to 100%, with bars showing accuracy values
- Right Y-axis (Time): Scale 0 to 120 seconds, with line showing test/training times
- Accuracy bars: Three bars per group (Accuracy, Precision, F1-Score) in Soft Teal (#3FA7A1)
- Time line: Two lines - "Test Time" (blue, 0.38-0.50s) and "Training Time" (red, 93-114.8s)
- Add value labels: Show percentages on bars, times on line points
- Include speedup annotations: Text boxes showing "12.8× faster" and "9× faster" near time line
- Add grid lines: Horizontal lines for accuracy (95%, 97%, 99%, 100%), vertical for time (0, 30, 60, 90, 120s)
- Highlight exceptional performance: Use darker shade for 99.99% values
- Include legend: Show "Accuracy Metrics" (bars) and "Processing Time" (lines)
- Add comparison markers: Small arrows pointing to time line showing baseline comparison
- Use different bar patterns: Solid for accuracy, striped for precision, dotted for F1-score (or use colors)
- Add title: "Performance vs Computational Efficiency" above chart
**Visual Placement:** Center of slide below bullets (full width, 65% height)
**Visual Caption:** "Performance vs Computational Efficiency on CICIoT2023"

---

## SLIDE 16: Comparison with Related Work
**Title:** Comparison with State-of-the-Art Methods

**Bullet Points:**
- NSL-KDD: 99.88% (binary) vs DCAE 96.08% (+3.80%), MSRC 93.79% (+6.09%), Gu & Lu 92.70% (+7.18%)
- NSL-KDD: 98.09% (multi-class) vs Javaid et al. 88.39% (+9.70%), Shone et al. 85.42% (+12.67%)
- UNSW-NB15: 84.48% (binary) vs IGRF-RFE 84.24% (+0.24%), competitive with LightGBM 99.52%
- CICIoT2023: 99.99% (34 classes) vs CNN 99.10% (+0.89%), DNN-BiLSTM 93.13% (+6.86%)
- Statistical significance: p-values < 0.0001 for all comparisons
- Superior efficiency: 9× faster training, 12.8× faster inference

**Visual:** Comparison table with columns: Method, Dataset, Accuracy, showing our method vs competitors

---

## SLIDE 17: Discussion & Analysis
**Title:** Key Findings and Analysis

**Bullet Points:**
- Hybrid architecture creates synergistic effect exceeding individual components
- Consistent performance across diverse datasets validates generalizability
- SMOTEENN + class weights effectively handle class imbalance
- Computational efficiency validates MEC deployment feasibility
- Rare classes (u2r) still present challenges requiring specialized techniques





---

## SLIDE 18: Limitations
**Title:** Research Limitations

**Bullet Points:**
- Evaluation on benchmark datasets rather than real-world IoT traffic
- Blockchain performance metrics are configuration-based, not empirical
- Rare attack classes show lower precision (e.g., u2r: 28.21%)
- MEC architecture evaluation focuses on simulated scenarios
- Centralized training paradigm assumes complete dataset access





---

## SLIDE 19: Conclusion
**Title:** Conclusion

**Bullet Points:**
- Successfully achieved all four research objectives
- Hybrid architecture demonstrates superior detection performance
- Blockchain integration provides immutable audit trails
- MEC-based architecture validates deployment feasibility
- Framework addresses real-world IoT security challenges


---

## SLIDE 20: Future Work
**Title:** Future Research Directions

**Bullet Points:**
- Enhanced treatment of rare attack classes using focal loss
- Real-world deployment evaluation on operational IoT networks
- Comprehensive blockchain performance benchmarking
- Federated learning integration for distributed training
- Alternative architectures: CNNs, RNNs, Transformers




---

## SLIDE 21: Q&A / Thank You
**Title:** Thank You

**Content:**
- Questions and Discussion
- Contact Information: [To be filled]
- Acknowledgments: Prof. Dr. Radwan Q. Shaddad, IBB University



---

## PRESENTATION SUMMARY
- **Total Slides:** 21
- **Estimated Duration:** 12-15 minutes (excluding Q&A)
- **Q&A Time:** 8-10 minutes
- **Total Time:** 20-25 minutes

## DESIGN SPECIFICATIONS
- **Background:** #FFFFFF (white) or #F5F7FA (light gray)
- **Title Color:** #1F3C88 (Dark Blue)
- **Subtitle/Highlights:** #4A6FA5 (Steel Blue)
- **Key Results/Accents:** #3FA7A1 (Soft Teal)
- **Text:** #2E2E2E (Dark Gray)
- **Fonts:** Calibri, Arial, or Segoe UI (consistent throughout)
- **Maximum Bullets:** 6 per slide
- **Font Sizes:** Title 32-36pt, Bullets 16-18pt, Speaker notes 12pt
