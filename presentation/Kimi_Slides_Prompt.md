# Kimi Slides Prompt: IoT Intrusion Detection System - Graduation Defense Presentation

## PROMPT FOR KIMI SLIDES

You are tasked with creating a professional, academically rigorous graduation defense presentation for a final-year engineering project. Generate a complete PowerPoint presentation following the specifications below.

---

## PROJECT INFORMATION

**Title:** An Integrated Real-Time Security Threat Detection System for Internet of Things (IoT) Networks

**Subtitle:** Hybrid Deep Learning, Blockchain, and Multi-Access Edge Computing Framework

**Context:** Final-year graduation project in Electrical Engineering, IBB University

**Audience:** University graduation committee and technical examiners

**Duration:** 12-15 minutes presentation + 8-10 minutes Q&A

---

## DESIGN SPECIFICATIONS

### Color Scheme (STRICTLY ENFORCE):
- **Background:** #FFFFFF (white) or #F5F7FA (light gray) - ALL slides must have completely light background
- **Titles:** #1F3C88 (Dark Blue)
- **Subtitles/Highlights:** #4A6FA5 (Steel Blue)
- **Key Results/Accents:** #3FA7A1 (Soft Teal) - Use for highlighting metrics, important numbers
- **Text:** #2E2E2E (Dark Gray)
- **Font:** Calibri, Arial, or Segoe UI (consistent throughout all slides)

### Layout Guidelines:
- **Maximum 6 bullet points per slide** (each ≤12 words)
- **Title font size:** 32-36pt
- **Bullet font size:** 16-18pt
- **Speaker notes font:** 12pt
- **Line spacing:** 1.5 for bullets
- **Margins:** Standard (1 inch/2.54cm)
- **Minimalistic, professional, academic style**
- **NO unnecessary boxes, decorations, or clutter**

---

## SLIDE-BY-SLIDE SPECIFICATIONS

### SLIDE 1: Title Slide
**Title:** An Integrated Real-Time Security Threat Detection System for Internet of Things (IoT) Networks
**Subtitle:** Hybrid Deep Learning, Blockchain, and Multi-Access Edge Computing Framework

**Content:**
- Student Name: [To be filled by author]
- Supervisor: Prof. Dr. Radwan Q. Shaddad
- Department: Electrical Engineering
- University: IBB University
- Date: [To be filled by author]

**Visual:** Minimal title slide with university logo placeholder (if available)
**Layout:** Centered text, large title (44pt), subtitle (28pt)
**Colors:** Title: #1F3C88, Subtitle: #4A6FA5, Background: #FFFFFF
**Time:** 15 seconds

---

### SLIDE 2: Abstract / Summary
**Title:** Research Summary

**Bullet Points (5 items):**
1. Integrated IoT security framework combining deep learning, blockchain, and MEC
2. Hybrid architecture: SOM, Autoencoder, DBN, and Attention mechanisms
3. Achieved 99.88% accuracy on NSL-KDD, 99.99% on CICIoT2023
4. Blockchain-based immutable audit trail for security events
5. Real-time processing: 6,800 samples/second on CPU-only hardware

**Speaker Notes (60-80 words):** This research presents an integrated security framework for IoT networks that synergistically combines hybrid deep learning models for intelligent threat detection, blockchain technology for immutable audit trails, and Multi-Access Edge Computing architectures for efficient resource utilization. The system addresses critical gaps in existing IoT security solutions by providing a unified framework capable of simultaneously achieving high detection accuracy, low-latency response, energy efficiency, and verifiable security logging in resource-constrained IoT environments.

**Visual:** None (text-only slide)
**Layout:** 5 bullet points, 18pt font, 1.5 line spacing
**Colors:** Text: #2E2E2E, Title: #1F3C88, Background: #FFFFFF
**Time:** 45 seconds

---

### SLIDE 3: Problem Definition
**Title:** Problem Statement

**Bullet Points (5 items):**
1. IoT devices projected to reach 30 billion by 2027
2. Expanded attack surface with resource constraints
3. Traditional IDS lack unified framework integration
4. Existing solutions deploy technologies in isolation
5. Need for integrated detection, audit, and edge deployment

**Speaker Notes (60-80 words):** The widespread deployment of IoT devices across critical infrastructure introduces complex security vulnerabilities. The heterogeneous nature of IoT networks, combined with resource constraints and diverse communication protocols, creates an environment where conventional intrusion detection systems exhibit significant limitations. Existing solutions demonstrate partial effectiveness but suffer from fundamental gaps—they predominantly deploy AI, blockchain, and MEC technologies in isolation, lacking a unified framework that integrates their complementary strengths while addressing scalability, energy efficiency, and real-time processing requirements.

**Visual:** None
**Layout:** 5 bullet points, 18pt font
**Colors:** Text: #2E2E2E, Title: #1F3C88, Background: #FFFFFF
**Time:** 50 seconds

---

### SLIDE 4: Motivation & Importance
**Title:** Research Motivation and Significance

**Bullet Points (5 items):**
1. Critical infrastructure sectors require robust IoT security
2. Data breaches and service disruptions have severe consequences
3. AI, blockchain, and MEC offer promising but isolated solutions
4. Integration gap prevents comprehensive security realization
5. Addresses real-world IoT deployment challenges

**Speaker Notes (60-80 words):** IoT technologies are increasingly deployed across critical domains including smart homes, healthcare systems, and industrial automation. Security failures in these environments can have severe consequences for safety, privacy, and operational continuity. Emerging technologies such as artificial intelligence, blockchain, and Multi-Access Edge Computing offer promising approaches, but the absence of an integrated security framework prevents the realization of a comprehensive solution capable of simultaneously achieving high detection accuracy, low-latency response, energy efficiency, and verifiable security logging.

**Visual:** None
**Layout:** 5 bullet points, 18pt font
**Colors:** Text: #2E2E2E, Title: #1F3C88, Background: #FFFFFF
**Time:** 45 seconds

---

### SLIDE 5: Project Objectives
**Title:** Research Objectives

**Bullet Points (5 items):**
1. Develop hybrid deep learning model (SOM, AE, DBN, Attention)
2. Integrate blockchain for immutable security event logging
3. Design MEC-based architecture for low-latency deployment
4. Evaluate on NSL-KDD, UNSW-NB15, and CICIoT2023 datasets
5. Compare performance against state-of-the-art methods

**Speaker Notes (60-80 words):** This research aims to design, develop, and evaluate an integrated security framework with four specific objectives. First, develop and evaluate a hybrid deep learning model integrating Self-Organizing Maps, Autoencoders, Deep Belief Networks, and Attention Mechanisms to achieve superior detection accuracy. Second, investigate blockchain integration to establish immutable, decentralized audit trails. Third, design and validate a MEC-based architecture that optimizes deployment. Fourth, empirically evaluate the integrated framework using multiple benchmark datasets and compare results against state-of-the-art intrusion detection systems.

**Visual:** None
**Layout:** 5 bullet points, 18pt font
**Colors:** Text: #2E2E2E, Title: #1F3C88, Background: #FFFFFF
**Time:** 50 seconds

---

### SLIDE 6: Proposed System Overview
**Title:** Proposed System Architecture

**Bullet Points (5 items):**
1. Layered architecture: Data, Model, Detection, Blockchain, Notification, API
2. Hybrid model: Autoencoder → SOM → Attention → DBN pipeline
3. Real-time detection with anomaly scoring and confidence thresholds
4. Blockchain logging for high-confidence attack events
5. RESTful API for system interaction and monitoring

**Speaker Notes (60-80 words):** The proposed system adopts a layered architecture where each layer implements distinct functionalities yet contributes to a unified detection pipeline. The data layer handles preprocessing and feature extraction. The hybrid model layer implements the SOM-Autoencoder-DBN-Attention pipeline with a compound loss function. The detection layer performs real-time inference and constructs attack records. The blockchain layer provides immutable logging via smart contracts. The notification layer sends severity-aware alerts, and the API layer exposes system functionality through web endpoints.

**Visual:** System architecture diagram showing 6-layer structure (Data → Model → Detection → Blockchain → Notification → API) with arrows indicating data flow
**Visual Type:** Flow diagram
**Visual Placement:** Right side of slide
**Visual Caption:** "System Architecture Layers"
**Visual Colors:** Layer boxes: #4A6FA5, Flow arrows: #3FA7A1
**Layout:** Left: bullet points, Right: architecture diagram
**Colors:** Title: #1F3C88, Background: #FFFFFF
**Time:** 60 seconds

---

### SLIDE 7: System Architecture (Detailed)
**Title:** System Architecture Layers

**Bullet Points (6 items):**
1. Data Layer: Preprocessing, encoding, normalization, splitting
2. Hybrid Model Layer: Feature extraction, anomaly scoring, classification
3. Detection Layer: Batched inference, filtering, attack record generation
4. Blockchain Layer: Immutable logging and verification
5. Notification Layer: Severity-aware alerting
6. API Layer: RESTful endpoints for prediction and monitoring

**Speaker Notes (60-80 words):** The system follows a modular, multi-layered architecture ensuring organized processing and scalability. The data layer ingests raw datasets and produces standardized numerical tensors. The model layer defines and trains the hybrid deep learning architecture. The detection layer embeds the trained model into a real-time service. The blockchain layer provides cryptographically verifiable logging. The notification system translates critical detections into actionable alerts. The API layer provides a RESTful interface for external systems and dashboards.

**Visual:** Detailed vertical flow diagram showing data progression through each layer with bidirectional arrows where applicable
**Visual Type:** Vertical flow diagram
**Visual Placement:** Right side of slide
**Visual Caption:** "Data Flow Through System Layers"
**Visual Colors:** Layer boxes: #4A6FA5, Flow arrows: #3FA7A1
**Layout:** Left: bullet points, Right: detailed layer diagram
**Colors:** Title: #1F3C88, Background: #FFFFFF
**Time:** 55 seconds

---

### SLIDE 8: Workflow / Process Flow
**Title:** End-to-End Data Flow

**Bullet Points (5 items):**
1. Raw traffic → Preprocessing → Feature vectors
2. Training: Compound loss optimization (reconstruction, topology, classification)
3. Runtime: Inference → Anomaly scoring → Threshold filtering
4. High-confidence attacks → Blockchain logging → Transaction hash
5. Medium/high severity → Notification alerts → Administrator dashboard

**Speaker Notes (60-80 words):** The end-to-end data flow begins with raw network traffic records ingested from standardized intrusion detection datasets. The data processing pipeline cleans, encodes, normalizes, and splits data into training, validation, and test sets. During training, the hybrid model minimizes a compound loss that jointly optimizes reconstruction fidelity, topological structure, and classification accuracy. At runtime, the detection layer performs inference, computes anomaly scores, applies decision thresholds, and emits high-confidence attack records. Selected records are transmitted to the blockchain layer for immutable storage, and medium-to-high severity detections trigger notification alerts.

**Visual:** Horizontal process flow diagram with 5 main stages connected by arrows, including decision points (threshold filtering)
**Visual Type:** Horizontal flowchart
**Visual Placement:** Center of slide below bullets
**Visual Caption:** "End-to-End Processing Workflow"
**Visual Colors:** Process boxes: #4A6FA5, Decision diamonds: #3FA7A1, Arrows: #2E2E2E
**Layout:** Bullets at top, flowchart below
**Colors:** Title: #1F3C88, Background: #FFFFFF
**Time:** 65 seconds

---

### SLIDE 9: Hybrid Model Architecture
**Title:** Hybrid Deep Learning Model

**Bullet Points (5 items):**
1. Autoencoder: Dimensionality reduction and feature extraction
2. SOM: Topological clustering on latent representations
3. Attention: Channel-wise feature weighting and selection
4. DBN: Hierarchical classification through stacked RBMs
5. Compound loss: Classification + Reconstruction + Topology

**Speaker Notes (60-80 words):** The hybrid model integrates four deep learning components in a sequential pipeline. Autoencoders provide dimensionality reduction and feature extraction through encoder-decoder architecture. Self-Organizing Maps operate on the latent space, performing topological clustering that preserves spatial relationships. A channel-wise attention mechanism refines features by emphasizing globally important dimensions. Deep Belief Networks process attention-weighted features through hierarchical probabilistic learning using stacked Restricted Boltzmann Machines. The model is trained using a compound loss function that balances classification accuracy, reconstruction fidelity, and topological organization.

**Visual:** Horizontal pipeline diagram showing sequential flow: Input → Autoencoder → SOM → Attention → DBN → Output, with component labels
**Visual Type:** Sequential pipeline diagram
**Visual Placement:** Center of slide below bullets
**Visual Caption:** "Hybrid Model Component Pipeline"
**Visual Colors:** Component boxes: #4A6FA5, Data flow arrows: #3FA7A1
**Layout:** Bullets at top, pipeline diagram below
**Colors:** Title: #1F3C88, Background: #FFFFFF
**Time:** 70 seconds

---

### SLIDE 10: Algorithms / Models - Component Details
**Title:** Model Components: Theoretical Foundations

**Bullet Points (5 items):**
1. Autoencoder: Encoder z=f_enc(x), Decoder x̂=f_dec(z), Reconstruction loss
2. SOM: BMU selection, Neighborhood function, Topological preservation
3. Attention: Global pooling → Bottleneck network → Sigmoid weights
4. DBN: Layer-wise RBM pre-training, Supervised fine-tuning
5. PSO: Hyperparameter optimization across all components

**Speaker Notes (60-80 words):** Each component addresses specific theoretical challenges. Autoencoders reduce high-dimensional feature spaces while preserving discriminative information. SOMs preserve topological relationships through unsupervised clustering, enabling anomaly detection without labeled attack patterns. Attention mechanisms emphasize globally important feature dimensions. DBNs capture complex dependencies through hierarchical probabilistic learning. Particle Swarm Optimization systematically explores hyperparameter spaces to identify optimal configurations across all components simultaneously.

**Visual:** 2x2 grid diagram showing 4 component boxes (Autoencoder, SOM, Attention, DBN) with key formulas/equations inside each box
**Visual Type:** Component detail diagram
**Visual Placement:** Right side of slide
**Visual Caption:** "Component Architecture Details"
**Visual Colors:** Component boxes: #4A6FA5, Formulas: #2E2E2E
**Layout:** Left: bullet points, Right: 2x2 grid diagram
**Colors:** Title: #1F3C88, Background: #FFFFFF
**Time:** 75 seconds

---

### SLIDE 11: Dataset & Preprocessing
**Title:** Datasets and Preprocessing

**Bullet Points (5 items):**
1. NSL-KDD: 148,517 records, 41 features → 33 after preprocessing
2. UNSW-NB15: 583,082 records, 44 features → 38 after preprocessing
3. CICIoT2023: IoT-specific attacks, 47 features, 33 attack types
4. Preprocessing: Duplicate removal, encoding, scaling, SMOTEENN
5. Feature selection: Correlation-based filtering (threshold: 0.95)

**Speaker Notes (60-80 words):** Three benchmark datasets were employed to ensure comprehensive coverage of diverse attack patterns. NSL-KDD contains 148,517 records with 41 features, reduced to 33 after preprocessing. UNSW-NB15 contains approximately 583,082 records with 44 features, reduced to 38. CICIoT2023 is a modern IoT-specific dataset with 47 features and 33 distinct attack types. Preprocessing includes duplicate removal, categorical encoding, feature scaling (Min-Max for NSL-KDD, Standard for UNSW-NB15, Robust for CICIoT2023), and SMOTEENN class balancing for training sets. Correlation-based feature selection removes highly correlated features using a 0.95 threshold.

**Visual:** Comparison table with 3 columns (Dataset, Records, Features) and 3 rows (NSL-KDD, UNSW-NB15, CICIoT2023)
**Visual Type:** Comparison table
**Visual Placement:** Center of slide below bullets
**Visual Caption:** "Dataset Characteristics"
**Visual Colors:** Table header: #1F3C88, Table cells: #F5F7FA, Text: #2E2E2E
**Layout:** Bullets at top, table below
**Colors:** Title: #1F3C88, Background: #FFFFFF
**Time:** 60 seconds

---

### SLIDE 12: Experimental Setup
**Title:** Experimental Configuration

**Bullet Points (5 items):**
1. Hardware: HP ZBook 15 G6, Intel Core, 32GB RAM, CPU-only
2. Software: Python, PyTorch, FastAPI, Web3.py, scikit-learn
3. Training: 100 epochs, batch size 128, Adam optimizer, LR=0.001
4. Early stopping: Patience 15 epochs, minimum delta 0.0001
5. Loss weights: λ_CE=1.0, λ_AE=0.5, λ_SOM=0.5

**Speaker Notes (60-80 words):** All experiments were conducted on an HP ZBook 15 G6 workstation without GPU acceleration, reflecting realistic resource constraints. The software stack includes Python with PyTorch for deep learning, FastAPI for web services, Web3.py for blockchain integration, and scikit-learn for preprocessing. Training configuration: 100 epochs maximum, batch size 128, Adam optimizer with initial learning rate 0.001 and manual decay schedule. Early stopping monitors validation loss with patience of 15 epochs. The compound loss function uses weights of 1.0 for classification, 0.5 for autoencoder, and 0.5 for SOM losses.

**Visual:** None
**Layout:** 5 bullet points, 18pt font
**Colors:** Text: #2E2E2E, Title: #1F3C88, Background: #FFFFFF
**Time:** 50 seconds

---

### SLIDE 13: Results - NSL-KDD Performance
**Title:** Results: NSL-KDD Dataset

**Bullet Points (5 items):**
1. Binary classification: **99.88%** accuracy, **99.85%** precision, **99.90%** recall
2. Multi-class: **98.09%** accuracy, **98.43%** precision, **98.09%** recall
3. F1-score: **99.87%** (binary), **98.18%** (multi-class)
4. MCC: **0.9975** (binary), **0.9685** (multi-class)
5. AUC-ROC: **0.9997** (binary), **0.9990** (multi-class)

**Speaker Notes (60-80 words):** On the NSL-KDD dataset, the hybrid model achieved exceptional performance. Binary classification reached 99.88% accuracy with balanced precision and recall above 99.85%. Multi-class classification achieved 98.09% accuracy, successfully distinguishing between five attack categories: DoS, Probe, R2L, U2R, and Normal. The high F1-scores and Matthews Correlation Coefficients demonstrate robust performance across all evaluation metrics. The near-perfect AUC-ROC scores indicate excellent discriminative ability across different threshold settings.

**Visual:** Side-by-side bar chart comparing binary vs multi-class performance metrics (Accuracy, Precision, Recall, F1-Score)
**Visual Type:** Bar chart
**Visual Placement:** Center of slide below bullets
**Visual Caption:** "Performance Metrics: Binary vs Multi-Class Classification"
**Visual Colors:** Bars: #3FA7A1 (highlight key results), Chart background: #FFFFFF
**Layout:** Bullets at top, chart below
**Colors:** Title: #1F3C88, Key metrics in bullets: #3FA7A1, Background: #FFFFFF
**Time:** 55 seconds

---

### SLIDE 14: Results - UNSW-NB15 Performance
**Title:** Results: UNSW-NB15 Dataset

**Bullet Points (5 items):**
1. Binary classification: **84.48%** accuracy, **90.93%** recall
2. Multi-class: **71.02%** accuracy, **84.91%** weighted precision
3. F1-score: **51.52%** (binary), **74.79%** weighted (multi-class)
4. Handles 10 attack categories with severe class imbalance
5. Strong performance on dominant classes (Generic, Normal)

**Speaker Notes (60-80 words):** The UNSW-NB15 dataset presents a more challenging scenario with ten distinct attack categories and severe class imbalance. Binary classification achieved 84.48% accuracy with high recall of 90.93%, demonstrating effective attack detection. Multi-class classification reached 71.02% accuracy with weighted precision of 84.91% and weighted F1-score of 74.79%. The model shows strong performance on dominant classes such as Generic (F1: 0.9107) and Normal (F1: 0.8328), while maintaining reasonable performance across minority classes despite the challenging imbalance.

**Visual:** Horizontal bar chart showing per-class F1-scores for 10 classes (Analysis, Backdoor, DoS, Exploits, Fuzzers, Generic, Normal, Reconnaissance, Shellcode, Worms)
**Visual Type:** Horizontal bar chart
**Visual Placement:** Center of slide below bullets
**Visual Caption:** "Per-Class F1-Score Performance"
**Visual Colors:** Bars: #3FA7A1, Chart background: #FFFFFF
**Layout:** Bullets at top, chart below
**Colors:** Title: #1F3C88, Key metrics: #3FA7A1, Background: #FFFFFF
**Time:** 55 seconds

---

### SLIDE 15: Results - CICIoT2023 Performance
**Title:** Results: CICIoT2023 Dataset

**Bullet Points (5 items):**
1. Binary classification: **98.98%** accuracy, **99.99%** precision
2. Multi-class (34 classes): **99.99%** accuracy, **99.99%** F1-score
3. Multi-class (8 classes): **99.99%** accuracy, **99.99%** MCC
4. Test time: **0.38-0.50 seconds** (12.8× faster than DNN-BiLSTM)
5. Training time: **93-114.8 seconds** (9× faster than CNN-BiLSTM)

**Speaker Notes (60-80 words):** On the CICIoT2023 dataset, the system achieved exceptional performance across all classification modes. Binary classification reached 98.98% accuracy. Multi-class classification with 34 classes achieved 99.99% across all metrics, representing the most challenging scenario yet maintaining near-perfect performance. The system demonstrates superior computational efficiency: test times of 0.38-0.50 seconds represent a 12.8× speedup compared to DNN-BiLSTM, while training times of 93-114.8 seconds represent a 9× speedup compared to CNN-BiLSTM, validating the MEC deployment approach.

**Visual:** Dual-axis chart showing accuracy bars (left axis) and processing time line (right axis) for different classification modes
**Visual Type:** Dual-axis chart (bar + line)
**Visual Placement:** Center of slide below bullets
**Visual Caption:** "Performance vs Computational Efficiency"
**Visual Colors:** Accuracy bars: #3FA7A1, Time line: #4A6FA5
**Layout:** Bullets at top, chart below
**Colors:** Title: #1F3C88, Key metrics: #3FA7A1, Background: #FFFFFF
**Time:** 60 seconds

---

### SLIDE 16: Comparison with Related Work
**Title:** Comparison with State-of-the-Art Methods

**Bullet Points (5 items):**
1. NSL-KDD: **99.88%** vs DCAE 96.08% (+3.80%), MSRC 93.79% (+6.09%)
2. UNSW-NB15: **84.48%** vs baseline methods, competitive performance
3. CICIoT2023: **99.99%** vs CNN 99.10%, DNN-BiLSTM 93.13%
4. Statistical significance: p-values < **0.0001** for all comparisons
5. Superior efficiency: **9× faster** training, **12.8× faster** inference

**Speaker Notes (60-80 words):** Comparative analysis demonstrates significant improvements over prior methods. On NSL-KDD, the proposed system achieves 99.88% accuracy, surpassing DCAE by 3.80 percentage points and MSRC by 6.09 percentage points. On CICIoT2023, the system achieves 99.99% accuracy, outperforming CNN (99.10%) and DNN-BiLSTM (93.13%). Statistical significance testing yields p-values less than 0.0001, confirming that performance improvements are genuine and not due to random variation. The system also demonstrates superior computational efficiency with 9× faster training and 12.8× faster inference compared to baseline methods.

**Visual:** Comparison table with columns: Method, Dataset, Accuracy, showing our method vs DCAE, MSRC, CNN, DNN-BiLSTM
**Visual Type:** Comparison table
**Visual Placement:** Center of slide below bullets
**Visual Caption:** "Performance Comparison with Prior Methods"
**Visual Colors:** Our method row: #3FA7A1 (highlight), Other rows: #4A6FA5, Table header: #1F3C88
**Layout:** Bullets at top, table below
**Colors:** Title: #1F3C88, Our results: #3FA7A1, Background: #FFFFFF
**Time:** 65 seconds

---

### SLIDE 17: Discussion & Analysis
**Title:** Key Findings and Analysis

**Bullet Points (5 items):**
1. Hybrid architecture creates synergistic effect exceeding individual components
2. Consistent performance across diverse datasets validates generalizability
3. SMOTEENN + class weights effectively handle class imbalance
4. Computational efficiency validates MEC deployment feasibility
5. Rare classes (u2r) still present challenges requiring specialized techniques

**Speaker Notes (60-80 words):** The empirical evaluation reveals several important findings. The integration of SOM, Autoencoder, DBN, and Attention mechanisms creates a synergistic effect that exceeds the sum of individual components. The compound loss function successfully balances multiple objectives, enabling the model to learn both meaningful latent representations and accurate decision boundaries. The framework demonstrates consistent performance across diverse datasets with varying feature spaces and attack taxonomies, validating generalizability. The combination of SMOTEENN class balancing and class weights effectively addresses class imbalance, though extremely rare classes such as u2r with only 17 test samples still present challenges. The system's superior computational efficiency validates the MEC deployment approach.

**Visual:** None
**Layout:** 5 bullet points, 18pt font
**Colors:** Text: #2E2E2E, Title: #1F3C88, Background: #FFFFFF
**Time:** 60 seconds

---

### SLIDE 18: Limitations
**Title:** Research Limitations

**Bullet Points (5 items):**
1. Evaluation on benchmark datasets rather than real-world IoT traffic
2. Blockchain performance metrics are configuration-based, not empirical
3. Rare attack classes show lower precision (e.g., u2r: 28.21%)
4. MEC architecture evaluation focuses on simulated scenarios
5. Centralized training paradigm assumes complete dataset access

**Speaker Notes (60-80 words):** Several limitations should be acknowledged. The evaluation was conducted exclusively on benchmark datasets rather than real-world IoT network traffic, which may not fully capture the complexity and evolving nature of attacks in operational deployments. Quantitative blockchain performance metrics are configuration-based rather than empirically measured across large numbers of transactions. Extremely rare attack classes such as u2r demonstrate lower precision (28.21%), indicating the need for specialized techniques for minority classes. The MEC architecture evaluation focuses on simulated scenarios rather than actual edge infrastructure deployment. The current system assumes centralized access to complete training datasets, which may not be feasible in distributed IoT environments with privacy constraints.

**Visual:** None
**Layout:** 5 bullet points, 18pt font
**Colors:** Text: #2E2E2E, Title: #1F3C88, Background: #FFFFFF
**Time:** 50 seconds

---

### SLIDE 19: Conclusion
**Title:** Conclusion

**Bullet Points (5 items):**
1. Successfully achieved all four research objectives
2. Hybrid architecture demonstrates superior detection performance
3. Blockchain integration provides immutable audit trails
4. MEC-based architecture validates deployment feasibility
5. Framework addresses real-world IoT security challenges

**Speaker Notes (60-80 words):** This research successfully addressed a critical gap in IoT security frameworks by developing an integrated solution that synergistically combines hybrid deep learning models, blockchain technology, and MEC architectures. All four research objectives were achieved: the hybrid model demonstrated superior performance, blockchain integration established immutable audit trails, the MEC-based architecture validated deployment feasibility, and comprehensive evaluation across multiple datasets confirmed the framework's effectiveness. The end-to-end system realization demonstrates practical viability for operational deployment, providing security practitioners with a deployable solution that addresses real-world IoT security challenges through improved detection accuracy, reduced false positive rates, and enhanced audit capabilities.

**Visual:** None
**Layout:** 5 bullet points, 18pt font
**Colors:** Text: #2E2E2E, Title: #1F3C88, Background: #FFFFFF
**Time:** 55 seconds

---

### SLIDE 20: Future Work
**Title:** Future Research Directions

**Bullet Points (5 items):**
1. Enhanced treatment of rare attack classes using focal loss
2. Real-world deployment evaluation on operational IoT networks
3. Comprehensive blockchain performance benchmarking
4. Federated learning integration for distributed training
5. Alternative architectures: CNNs, RNNs, Transformers

**Speaker Notes (60-80 words):** Several promising avenues for future work are proposed. Enhanced treatment of rare attack classes could explore focal loss or class-dependent weighting schemes. Real-world deployment evaluation would extend validation to operational IoT environments with live network traffic. Comprehensive blockchain performance benchmarking would provide empirical measurements of transaction latency and gas consumption. Federated learning integration would enable collaborative training without sharing sensitive network data, addressing privacy and regulatory constraints. Alternative and complementary architectures such as CNNs for sequence modeling, RNNs for temporal dependencies, or Transformers for long-range dependencies could further enhance robustness and generalization.

**Visual:** None
**Layout:** 5 bullet points, 18pt font
**Colors:** Text: #2E2E2E, Title: #1F3C88, Background: #FFFFFF
**Time:** 50 seconds

---

### SLIDE 21: Q&A / Thank You
**Title:** Thank You

**Content:**
- Questions and Discussion
- Contact Information: [To be filled by author]
- Acknowledgments: Prof. Dr. Radwan Q. Shaddad, IBB University

**Visual:** Minimal thank you slide
**Layout:** Centered text
**Colors:** Title: #1F3C88, Text: #2E2E2E, Background: #FFFFFF
**Time:** 15 seconds

---

## CRITICAL REQUIREMENTS

1. **ALL slides MUST have completely light background** (#FFFFFF or #F5F7FA)
2. **Maximum 6 bullet points per slide** (each ≤12 words)
3. **Key metrics and important numbers** must be highlighted in #3FA7A1 (Soft Teal)
4. **All visuals must be professional, minimal, and necessary only**
5. **Speaker notes must be included for ALL slides** (40-80 words each)
6. **Consistent font usage** throughout (Calibri, Arial, or Segoe UI)
7. **No unnecessary decorations, boxes, or clutter**
8. **Academic, professional tone** throughout

## OUTPUT REQUIREMENTS

Generate the following deliverables:

1. **PPTX file:** `IoT_IDS_Defense_Presentation.pptx`
2. **PDF file:** `IoT_IDS_Defense_Presentation.pdf`
3. **Speaker Notes DOCX:** `IoT_IDS_Speaker_Notes.docx` (all speaker notes compiled)
4. **Assets folder:** `IoT_IDS_Assets/` containing:
   - System architecture diagram (SVG/PNG)
   - Workflow diagram (SVG/PNG)
   - Model architecture diagram (SVG/PNG)
   - Component detail diagrams (SVG/PNG)
   - Dataset comparison table (CSV/PNG)
   - Performance charts (PNG/SVG)
   - Comparison tables (CSV/PNG)
5. **README.txt:** Instructions for updating figures or data

## PRESENTATION SUMMARY

- **Total Slides:** 21
- **Estimated Duration:** 12-15 minutes (excluding Q&A)
- **Q&A Time:** 8-10 minutes
- **Total Time:** 20-25 minutes

---

**END OF PROMPT**

Generate the presentation following these specifications exactly. Ensure all design guidelines are strictly enforced, especially the light background requirement for all slides.

