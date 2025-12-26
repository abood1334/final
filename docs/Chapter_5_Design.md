# Chapter 5: Design & Implementation

## 5.1 Introduction

This chapter presents the design and implementation of a hybrid deep
learning-blockchain‑based intrusion detection system for Internet of
Things (IoT) networks. The description follows the logical sequence from
raw data acquisition and preprocessing through model training and
optimization, to real‑time detection, blockchain logging, and user
interaction via a web‑based dashboard.

## 5.2 Development Environment

The system is implemented using a set of complementary programming
languages, scientific computing frameworks, and blockchain development
tools that collectively support machine learning, web services, and
smart‑contract execution.

### 5.2.1 Programming Languages {#programming-languages-1}

**Python** \[80\] serves as the primary language for implementing the hybrid model components (autoencoder, Self-Organizing Map, Deep Belief Network, attention mechanism), data processing pipelines, real-time detection layer, and RESTful backend services. **Solidity** \[73\] is employed to implement the smart contract that records high-confidence attack events on an Ethereum-compatible blockchain \[79\], specifying on-chain data structures, record creation and verification rules, and events for off-chain monitoring. **TypeScript** \[81\] and **JavaScript** \[82\] are used for blockchain project configuration and scripting (contract compilation and deployment workflows) and for the client-side web dashboard that communicates with the backend API and renders interactive visualizations.

### 5.2.2 Frameworks and Libraries

The implementation integrates key frameworks and libraries that collectively support the theoretical components described in Chapter 3. **PyTorch** \[68\] provides tensor computation and automatic differentiation for implementing and training the autoencoder, SOM, DBN, and attention modules. **FastAPI** \[69\] serves as the RESTful backend web framework \[78\], exposing endpoints for prediction, detection, attack management, and statistics. **Web3.py** \[75\] functions as the Ethereum client library, enabling blockchain service integration for connecting to Ethereum-compatible nodes, loading smart contract ABIs, and managing transactions. The scientific Python stack (**NumPy** \[70\], **pandas** \[71\], **scikit-learn** \[72\]) supports numerical computation, tabular data management, and preprocessing tasks such as label encoding and scaling. Front-end libraries (**Tailwind CSS** \[76\] for styling, **ECharts** \[77\] for interactive visualizations) enable the dashboard layer for real-time monitoring and analytics.

### 5.2.3 Blockchain Development Tools {#blockchain-development-tools-1}

The blockchain integration is realized using the following tools:

1.  **Hardhat** \[74\]\
    Hardhat is used as the Solidity development environment. It manages
    contract compilation, testing, network configuration, and the
    generation of contract artifacts. The configuration specifies
    Solidity version 0.8.28 and enables optimizer settings to reduce gas
    consumption.

2.  **Local Ethereum‑Compatible Network**\
    A local blockchain node (such as a Ganache‑style environment) is
    configured to provide a deterministic and controlled runtime for
    contracts. This environment offers pre‑funded accounts, a fixed
    chain identifier, and tunable gas limits and gas prices, simplifying
    testing and iteration.

3.  **Remote Endpoints (Testnet/Mainnet)**\
    The configuration allows connections to public networks (for
    example, via HTTP endpoints) when required. This ensures that the
    same contract code and client logic can, in principle, be deployed
    beyond the local setting.

## 5.3 System Architecture

The system follows a modular, multi-layered architecture, where each
layer has a clear and defined responsibility to ensure organized
processing, efficient performance, and scalability. As illustrated in
Figure 5.1, the data flow begins with the raw data input stage, then
proceeds to the data layer, which handles cleaning, transformation,
initialization, and feature extraction, resulting in pre-processed
features and ready-to-use labels. These outputs are then fed to the
model layer to train the hybrid model and build a learning model capable
of accurately distinguishing between legitimate and attack patterns.
When new samples arrive, the detection layer analyzes them using the
trained model to generate attack logs and statistics. The results are
then sent to the blockchain and notification layers to reliably store
attack logs, enhance integrity, and trigger alerts when necessary.
Finally, the outputs are collected via the API layer and made available
to the dashboard layer and external clients, ensuring clear results
display and facilitating integration with other systems and services.

Figure 5.1 illustrates the system architecture and data flow, showing how raw data progresses through the data layer (preprocessing and feature extraction), model layer (hybrid deep learning components: autoencoder, SOM, attention, DBN), detection layer (real-time analysis and attack identification), blockchain layer (immutable logging of high-confidence detections), and finally to the API and dashboard layers for user interaction and monitoring.

### 5.3.1 Data Layer {#data-layer-1}

The data layer ingests raw intrusion detection datasets and produces
standardized numerical tensors for training and evaluation. Its
responsibilities include: (1) loading datasets such as NSL‑KDD, UNSW‑NB15, and CICIoT2023 from their original formats, (2) performing integrity checks, including counting missing values, detecting duplicate records, and reporting data types and memory usage, (3) applying data cleaning (as detailed in Chapter 4) and recording preprocessing statistics, (4) encoding categorical attributes into numerical representations and normalizing continuous attributes to a shared scale, (5) splitting the data into training, validation, and test sets with stratified sampling when label distributions permit, and (6) persisting processed features, labels, and metadata for reuse in offline experiments and online inference.

In formal terms, if $X_{\text{raw}}$ denotes the matrix of raw features
and $y_{\text{raw}}$ the vector of raw labels, the data layer applies a
transformation

$$\left( X_{\text{raw}},y_{\text{raw}} \right) \mapsto \left( X_{\text{train}},y_{\text{train}},X_{\text{val}},y_{\text{val}},X_{\text{test}},y_{\text{test}} \right),\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (5.1)$$

where all $X$ matrices are numerical and normalized, and all $y$ vectors
are encoded as integer class identifiers.

![Figure 5.1: System Architecture Data Flow](media/media/image1.png){width="5.929861111111111in"
height="6.939480533683289in"}

**Figure 5.1:** System Architecture Data Flow

### 5.3.2 Model Layer

The model layer is responsible for defining and training the hybrid deep
learning architecture. It comprises:

1.  A **sparse autoencoder** for non‑linear dimensionality reduction and
    denoising.
2.  A **Self‑Organizing Map (SOM)** operating on the latent space for
    topological mapping and anomaly‑sensitive feature extraction.
3.  A **Deep Belief Network (DBN)** for hierarchical supervised
    representation learning and multi‑class classification.
4.  A **channel‑wise attention mechanism** applied to latent features (shared with SOM) before DBN processing to re‑weight them according to learned importance scores.

The data flow through the hybrid model follows a sequential pipeline: Raw Input → Autoencoder (dimensionality reduction) → SOM (topological clustering on latent features) → Attention (feature selection on latent features) → DBN (hierarchical classification on attention-weighted features) → Output. This architecture ensures that each component operates on appropriately transformed representations, enabling efficient processing while preserving discriminative information.

The layer also defines the compound loss function

$$L_{\text{total}} = \alpha L_{\text{CE}} + \beta L_{\text{AE}} + \gamma L_{\text{SOM}},\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (5.2)$$

where $\alpha$, $\beta$, and $\gamma$ are scalar weights balancing classification, reconstruction, and clustering losses, respectively, matching the notation used in Chapter 3 (equation 3.11).

The layer provides methods for: (1) full training with configurable epochs and batch size, (2) hyperparameter optimization using Particle Swarm Optimization (see Section 5.3.2.1), and (3) prediction of class probabilities and computation of combined anomaly scores for new samples.

#### 5.3.2.1 Hyperparameter Optimization via Particle Swarm Optimization {#hyperparameter-optimization-via-particle-swarm-optimization-1}

Particle Swarm Optimization (PSO) is employed for systematic hyperparameter search across the hybrid model components (SOM, Autoencoder, DBN, and Attention). PSO enables efficient exploration of the hyperparameter space, optimizing parameters such as SOM map size, autoencoder latent dimensions, DBN hidden layer sizes, attention reduction ratio, and loss function weights. The optimization process evaluates candidate configurations by training the hybrid model and assessing performance on validation data. Detailed descriptions of the PSO algorithm, particle update rules, and optimization procedure are provided in Chapter 4 (Methodology), while optimization results and selected hyperparameters are presented in Chapter 6 (Results and Analysis).

### 5.3.3 Detection Layer

The detection layer embeds the trained hybrid model into a real‑time
service. For each batch of preprocessed feature vectors
$X \in \mathbb{R}^{B \times d}$, it: (1) validates the batch (shape and numerical finiteness), (2) computes predicted class labels ${\widehat{y}}_{i}$ and class probability vectors $p^{(i)}$ for each sample $i$, (3) computes an anomaly score $s^{(i)}$ that combines autoencoder and SOM statistics, (4) filters out samples that are predicted as "normal" or have a confidence below a threshold $\tau_{\text{conf}}$, (5) converts the remaining samples into structured attack records that include timestamps, attack types, confidence values, anomaly scores, and optional network metadata, and (6) updates online statistics such as the total number of processed samples, the total number of detections, the detection rate, and the average processing time per batch.

Specifically, the anomaly score $s^{(i)}$ integrates two components: (a) Autoencoder reconstruction error, computed as the mean squared error (MSE) between the original input and its reconstructed version, and (b) SOM features, including the Best Matching Unit (BMU) distance and U-matrix error. These scores are normalized independently to the range $[0,1]$ and then fused using a weighted combination, where the weights balance the contribution of reconstruction fidelity and topological clustering quality.

The detection rate for a batch is computed as

$$\text{DetectionRate} = \frac{\text{attacks\_detected}}{\text{total\_samples}} \times 100\%.\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (5.3)$$

This layer forms the operational core that transforms model outputs into
concrete, traceable security events.

### 5.3.4 API Layer

The API layer, implemented with FastAPI \[69\], provides a RESTful interface \[78\]
that allows external systems and the dashboard to interact with the
model and detection logic. Its primary responsibilities are: (1) exposing endpoints for prediction, detection, attack retrieval, verification, and statistics, (2) enforcing request and response schemas through typed data models, enhancing robustness and clarity, (3) handling cross‑origin resource sharing (CORS) to allow browser‑based clients to access the API, and (4) managing application lifecycle events such as startup (loading the model, initializing services) and shutdown (releasing resources).

From the perspective of information flow, the API layer maps HTTP
requests into internal function calls in the detection and blockchain
layers, and maps internal data structures back into JSON responses.

### 5.3.5 Dashboard Layer

The dashboard layer provides a visual and interactive front‑end for
monitoring the system. It: (1) periodically queries the API for health status, detection statistics, and recent attack records, (2) updates visual components such as threat‑level indicators, counters of critical and non‑critical alerts, uptime and incident summaries, and charts of attack type distributions, (3) displays a list of recent alerts and security events with essential attributes (attack type, confidence, anomaly score, time), and (4) offers controls for running test scenarios that generate synthetic traffic features and send them to the detection endpoint, with results visualized in real time.

This layer ensures that the entire pipeline---from raw data, through
model inference and blockchain logging, to human‑level awareness---is
accessible and interpretable to security operators.

## 5.4 Database Design

The system does not rely on a traditional relational database management system; instead, it uses a combination of serialized files, in-memory data structures, and on-chain records to persist data and models.

### 5.4.1 Data Structure

Processed datasets are stored in serialized form, including numerical feature matrices ($X_{\text{train}},X_{\text{val}},X_{\text{test}}$) and label vectors ($y_{\text{train}},y_{\text{val}},y_{\text{test}}$) for training, validation, and test sets. Metadata includes feature names, label mappings (from string labels to integer codes), preprocessing statistics (duplicates removed, features dropped, memory usage), and configuration information (train/validation/test split ratios). During runtime, the detection layer maintains an in-memory attack queue of bounded capacity, where each entry is a structured attack record containing attack identifier, timestamp, attack type, confidence and anomaly score, network metadata (source/destination IP, protocol, port, device information), verification status, validator identifier, and blockchain transaction hash if logged on-chain. The queue implements a first-in-first-out regime when capacity is exceeded, with an accompanying index mapping attack identifiers to records for efficient retrieval.

### 5.4.2 Model Storage {#model-storage-1}

The trained hybrid model is stored as a serialized checkpoint that includes the complete state of all sub-models (autoencoder, SOM, DBN, attention, final classifier), architectural and training configuration (input dimensionality, number of classes, hyperparameters, loss weights), optional hyperparameters from optimization experiments, optional class weights for handling label imbalance, and auxiliary metadata (training timestamps, framework version identifiers). Upon service startup, the system loads the most recent checkpoint, reconstructs the hybrid model architecture, restores weights and configuration, and sets the model to evaluation mode. This design supports reproducible deployment and simplifies model version management across experiments. In parallel, the smart contract's storage on the blockchain functions as a distributed database for critical attack events, as elaborated in Section 5.6.

## 5.5 API Design

The API design adheres to RESTful principles \[78\] and provides a clear
separation between functionalities: simple prediction, full detection,
attack management, and system monitoring.

### 5.5.1 RESTful Endpoints

The API provides RESTful endpoints organized into five categories: (1) **Health and Root Endpoints**: health status indicator with timestamp and service identifier, root endpoint with service description, API version, endpoint map, and link to interactive documentation. (2) **Prediction Endpoint**: POST endpoint for single-sample prediction, accepting a feature vector and returning predicted class index, class name, confidence value, anomaly score, and prediction timestamp. (3) **Detection Endpoints**: POST endpoint for batch detection accepting feature vectors and optional metadata, returning total processed samples, number of detected attacks, detection rate (computed as in equation 5.3), detailed attack records, and processing time; POST endpoint for network traffic ingestion with explicit feature-metadata association. (4) **Attack Management Endpoints**: GET endpoint for recent attacks (optionally limited), GET endpoint for single attack details, POST endpoint for attack verification, DELETE endpoint for clearing attack queue. (5) **Statistics Endpoint**: GET endpoint returning detection statistics (total detections, verified attacks, false positives, counts by type) and performance statistics (total processed samples, average processing time per batch, approximate throughput in samples per second).

$$\text{Throughput} \approx \frac{N_{\text{total}}}{\sum_{b = 1}^{B}T_{b}}.\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (5.4)$$

### 5.5.2 Request and Response Models

All endpoints use explicit request and response models, which: (1) define the shape and type of each field (e.g., lists of floats, strings, integers, booleans, nested dictionaries), (2) document each field with descriptions (e.g., "attack type", "anomaly score", "blockchain transaction hash"), and (3) ensure that malformed requests are rejected early with clear error messages.

> This schema‑driven approach improves interoperability, facilitates
> automatic generation of OpenAPI documentation, and provides a stable
> contract between the backend and the dashboard or other clients.

## 5.6 Smart Contract Design

The blockchain component is built around a **Solidity** \[73\] smart contract that
formalizes the on‑chain representation of attacks and the operations
that can be performed on them.

### 5.6.1 AttackRegistry Contract {#attackregistry-contract-1}

The contract defines a structured **attack record** comprising: (1) a detection timestamp (block‑independent or derived from the off‑chain event), (2) an attack type represented as a string (e.g., "dos", "probe"), (3) a confidence value encoded as an integer (often representing the real‑valued confidence scaled by a factor), (4) source and target IP addresses as strings, (5) a validator address, initially set to a null address, and (6) a Boolean flag indicating whether the attack has been verified.

> The contract maintains: (1) a mapping from a fixed‑length identifier (a hash value) to the attack record, and (2) an array of attack identifiers used to enumerate and paginate historical attacks.

From a data‑model perspective, this mapping corresponds to a function

$$\text{AttackID} \mapsto (\text{timestamp},\ \text{attackType},\ \text{confidence},\ \text{sourceIp},\ \text{targetIp },\text{validator},\ \text{verified }).$$

### 5.6.2 Events {#events-1}

The primary functions exposed by the contract are:

1.  **Record Attack Function**

- Accepts parameters: timestamp, attack type, confidence, source IP, and
  target IP.

- Computes a unique attack identifier as a cryptographic hash (e.g., keccak256) of the input parameters (timestamp, attack type, confidence, source IP, target IP) combined with on-chain context (current block timestamp, caller address). This ensures uniqueness and prevents duplicate attack records while maintaining cryptographic integrity.

- Stores the corresponding attack record in the mapping and appends the
  identifier to the list of attacks.

- Emits an AttackRecorded event and returns the attack identifier.

2.  **Verify Attack Function**

- Accepts an existing attack identifier.

- Ensures that a corresponding record exists and has not already been
  verified.

- Sets the validator address to the caller address and marks the record
  as verified.

- Emits an AttackVerified event.

3.  **Auxiliary Query Functions**

- Provide read‑only access to the total number of stored attacks.

- Return segments of the attack identifier array, enabling off‑chain
  components to retrieve subsets of attacks without scanning the entire
  mapping.

The blockchain service in the Python backend wraps these functions,
managing the construction, signing, and sending of transactions using
**Web3.py** \[75\], and updating local attack records with transaction hashes and
block numbers upon confirmation.

## 5.7 User Interface (Dashboard)

The user interface is a single-page dashboard that provides a comprehensive overview of the system's behavior and security state, designed for clarity, responsiveness, and real-time operation. The main components include: (1) **Header and Navigation**: system name, branding, and navigation links to dashboard, API documentation, device section, and analytics. (2) **Security Status Cards**: current threat level (LOW, MEDIUM, HIGH) derived from recent detection statistics, counts of active threats by severity (critical, medium, low), and network health statistics (uptime, time since last incident). (3) **Global Threat Distribution Illustration**: world-map-style visualization representing threat distribution across regions or sources with high, medium, and low-risk markers. (4) **IoT Device Grid**: responsive grid listing connected or monitored IoT devices, optionally filtered by category (cameras, sensors, controllers). (5) **AI Analytics Panel**: chart visualizing threat prediction statistics (distribution of detected attack types over time) and list of recent anomalies with attack type and severity. (6) **Blockchain Security Ledger Panel**: summary of recent blocks, core smart contracts status, and high-level consensus information (agreement rate among validators). (7) **Alerts and Events Sidebar**: scrollable list of recent security alerts (severity icon, title, attack type, timestamp, description) and chronological history of detections and actions. (8) **Control Panel and Testing Tools**: controls for automated testing with synthetic samples, displaying test summary metrics (total test samples, detected attacks, test detection rate computed as in equation 5.3, processing time).

The dashboard continuously polls the API at fixed intervals, updating
its components with the latest statistics and attacks. In this way, it
provides a real‑time, end‑to‑end view of the system from normalized
input features processed by the hybrid deep learning model, through
detection, blockchain logging, and verification, to the alerts and
visual feedback ultimately consumed by human operators.

## References

\[68\] A. Paszke et al., "PyTorch: An Imperative Style, High-Performance Deep Learning Library," in *Advances in Neural Information Processing Systems 32 (NeurIPS 2019)*, Vancouver, BC, Canada, 2019, pp. 8024--8035.

\[69\] S. Ramírez, "FastAPI: Modern Python Web Framework," 2018. [Online]. Available: https://fastapi.tiangolo.com/

\[70\] P. Van der Walt, S. Colbert, and G. Varoquaux, "The NumPy Array: A Structure for Efficient Numerical Computation," *Computing in Science & Engineering*, vol. 13, no. 2, pp. 22--30, Mar. 2011, doi: 10.1109/MCSE.2011.37.

\[71\] W. McKinney, "Data Structures for Statistical Computing in Python," in *Proceedings of the 9th Python in Science Conference*, Austin, TX, USA, 2010, pp. 56--61, doi: 10.25080/Majora-92bf1922-00a.

\[72\] F. Pedregosa et al., "Scikit-learn: Machine Learning in Python," *Journal of Machine Learning Research*, vol. 12, pp. 2825--2830, 2011.

\[73\] Ethereum Foundation, "Solidity Documentation," 2024. [Online]. Available: https://docs.soliditylang.org/

\[74\] Nomic Foundation, "Hardhat: Ethereum Development Environment," 2024. [Online]. Available: https://hardhat.org/

\[75\] Web3.py Contributors, "Web3.py: Python Library for Interacting with Ethereum," 2024. [Online]. Available: https://web3py.readthedocs.io/

\[76\] Tailwind Labs, "Tailwind CSS: A Utility-First CSS Framework," 2024. [Online]. Available: https://tailwindcss.com/

\[77\] Apache Software Foundation, "Apache ECharts: A Powerful, Interactive Charting and Visualization Library," 2024. [Online]. Available: https://echarts.apache.org/

\[78\] R. T. Fielding, "Architectural Styles and the Design of Network-based Software Architectures," Ph.D. dissertation, University of California, Irvine, 2000.

\[79\] G. Wood, "Ethereum: A Secure Decentralised Generalised Transaction Ledger," Ethereum Project Yellow Paper, 2014. [Online]. Available: https://ethereum.github.io/yellowpaper/paper.pdf

\[80\] Python Software Foundation, "Python Programming Language," 2024. [Online]. Available: https://www.python.org/

\[81\] Microsoft Corporation, "TypeScript: JavaScript with Syntax for Types," 2024. [Online]. Available: https://www.typescriptlang.org/

\[82\] ECMA International, "ECMAScript Language Specification," ECMA-262, 2024. [Online]. Available: https://www.ecma-international.org/publications-and-standards/standards/ecma-262/
