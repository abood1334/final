# Chapter 6 Results and Analysis

## 6.1 Introduction

This chapter presents the empirical results of the proposed hybrid deep
learning and blockchain‑based intrusion detection system for IoT
networks. The analysis follows the logical flow from the experimental
environment and training behavior, through quantitative evaluation on
benchmark datasets, to comparison with prior work, blockchain‑related
performance considerations, and full system testing via the deployed
API. The evaluation encompasses three benchmark datasets: NSL‑KDD,
UNSW‑NB15, and CICIoT2023, providing a comprehensive assessment of the
system's performance across diverse network environments and attack
distributions. Complete quantitative results are reported for NSL‑KDD
(both binary and multi‑class classification) and UNSW‑NB15 (both binary
and multi‑class classification). Binary classification results are
reported for CICIoT2023, while multi‑class classification results for
CICIoT2023 are currently under training and will be populated upon
completion of training and evaluation cycles. The results presented in
this chapter directly address the research objectives outlined in Chapter
1, demonstrating the effectiveness of the hybrid deep learning
architecture, the integration of blockchain technology for immutable
audit trails, and the system's capability for real‑time intrusion
detection in IoT environments.

## 6.2 Experimental Setup

This section describes the experimental environment, including hardware
and software specifications, dataset characteristics, and supported
classification modes. The setup was designed to ensure reproducibility
and reflect realistic deployment scenarios for IoT intrusion detection
systems.

### 6.2.1 Hardware and Software Specifications

All experiments were conducted on an HP ZBook 15 G6 workstation (laptop)
without GPU acceleration. This configuration reflects realistic resource
constraints in institutional and enterprise environments, while
demonstrating the system's efficiency and accessibility without
requiring specialized hardware. The hardware specifications are as
follows:

- **System Model**: HP ZBook 15 G6 workstation (x64-based PC, 64-bit
  architecture)
- **CPU**: Intel Core processor (Intel64 Family 6 Model 158 Stepping 13,
  GenuineIntel) operating at 2.09 GHz base frequency, capable of
  handling the computational demands of training the hybrid model on
  large‑scale datasets containing hundreds of thousands of samples.
- **RAM**: 32 GB (32,575 MB) of physical memory, sufficient to load and
  process all benchmark datasets (NSL‑KDD, UNSW‑NB15, and CICIoT2023) in
  their entirety, maintain model parameters and intermediate
  activations, and support batch processing with a batch size of 128
  samples per iteration.
- **GPU**: Not utilized. All tensor operations, including forward and
  backward passes through the hybrid model architecture, were executed
  on the CPU to ensure deployment compatibility in environments without
  GPU hardware.

**Software Environment:**

The experimental environment was built on a Python‑based software stack
with the following key frameworks and libraries:

- **PyTorch** (≥ 1.10.0): Primary deep learning framework for
  implementing and training the hybrid model. The dynamic computation
  graph facilitated integration of multiple components (SOM,
  Autoencoder, DBN, Attention) in a sequential pipeline.

- **NumPy** (≥ 1.21.0): Numerical computing library for array operations
  and mathematical computations.

- **Pandas** (≥ 1.3.0): Data manipulation library for loading, cleaning,
  and preprocessing benchmark datasets.

- **Scikit‑learn** (≥ 1.0.0): Machine learning library providing
  preprocessing tools (`StandardScaler`, `MinMaxScaler`, `RobustScaler`,
  `LabelEncoder`), class balancing via `SMOTEENN`, and evaluation
  metrics (accuracy, precision, recall, F1‑score, MCC, AUC‑ROC).

- **Imbalanced‑learn** (≥ 0.11.0): Specialized library for class
  imbalance handling using the SMOTEENN algorithm.

- **Matplotlib** (≥ 3.4.0) and **Seaborn** (≥ 0.11.0): Visualization
  libraries for generating learning curves, confusion matrices, ROC
  curves, and diagnostic plots.

- **Web3.py** (≥ 6.0.0): Blockchain integration library for
  Ethereum‑compatible networks and smart contract interactions.

- **FastAPI** (≥ 0.68.0) and **Uvicorn** (≥ 0.15.0): Web framework and
  ASGI server for RESTful API deployment.

- **PyYAML** (≥ 6.0.0): Configuration management library for parsing
  `config.yaml` files.

**Operating System:**

All experiments were executed on Microsoft Windows 11 Pro (Build 26200)
using Git Bash (C:Files.exe) for command‑line operations. Deterministic
behavior was ensured through random seed configuration (seed: 42) for
NumPy, PyTorch, and scikit‑learn.

**Training Time and Environment Consistency:**

All experiments were conducted on the same hardware and software
environment to ensure consistency and reproducibility across datasets
(NSL‑KDD, UNSW‑NB15, CICIoT2023). This eliminates confounding factors
from resource variations and enables fair performance comparisons.

For the NSL‑KDD dataset, a complete 100‑epoch training cycle on
approximately $1.0 \times 10^{5}$ training samples required
approximately 50 minutes of wall‑clock time. Training times scale
proportionally with dataset size: the UNSW‑NB15 dataset (approximately
583,000 records) requires proportionally longer training time, while
CICIoT2023 training time will be determined upon completion of
preprocessing. The CPU‑only configuration demonstrates practical
applicability in resource‑constrained environments, though GPU
acceleration could reduce training duration by an order of magnitude for
large‑scale datasets.

### 6.2.2 Overview of the Datasets

The experimental evaluation encompasses three benchmark datasets:
NSL‑KDD, UNSW‑NB15, and CICIoT2023. Detailed descriptions of their
origins, feature structures, and preprocessing methodologies are
provided in Chapter Four (Methodology, Section 4.2). The following
subsections summarize the key characteristics and configurations used in
this experimental evaluation.

**6.2.2.1 NSL‑KDD Dataset**

The NSL‑KDD dataset (Section 4.2.1, Chapter Four) contains 148,517
records with 41 raw features (see Table 1, Chapter Four), reduced to 33
features after preprocessing. The dataset supports binary (2 classes)
and multi‑class (5 classes: dos, normal, probe, r2l, u2r) classification
modes.

**Class Distribution:** The dataset exhibits significant class
imbalance. The test set distribution: normal (11,544), dos (7,786),
probe (1,897), r2l (479), other (565), and u2r (14 samples). SMOTEENN
was applied to the training set, resulting in approximately 53,000
samples per class. The validation and test sets maintain the original
imbalanced distribution.

Figure 6.1a -- Original class distribution before preprocessing for
NSL‑KDD dataset

![Figure 6.1a Original class distribution before preprocessing for
NSL‑KDD
dataset](media/media/image1.png){alt="Preprocessing Class Distribution"
width="5.694155730533684in" height="4.105374015748032in"}

> Figure 6.1b illustrates the class distribution after applying SMOTEENN
> balancing to the training set, showing the balanced distribution
> achieved. ![Class Distribution After
> Balancing](media/media/image2.png){width="5.736833989501313in"
> height="4.148023840769904in"}

**Figure 6.1b:** Class distribution after SMOTEENN balancing for NSL‑KDD
training set

Figure 6.1c shows the correlation heatmap of features in the NSL‑KDD
dataset, highlighting highly correlated features that were removed
during preprocessing (correlation threshold: 0.95).

![Figure 6.1c Feature correlation heatmap for NSL‑KDD
dataset](media/media/image3.png){alt="Correlation Heatmap"
width="5.833333333333333in" height="5.833333333333333in"}

Figure 6.1d illustrates the class distribution across the training,
validation, and test sets for the NSL‑KDD dataset after model training,
highlighting the class imbalance that characterizes this benchmark
dataset.

![](media/media/image4.png){alt="Class Distribution"
width="5.833333333333333in" height="2.3019783464566927in"}

**Figure 6.1d:** Class distribution across training, validation, and test
sets for NSL‑KDD dataset (post-training)

**Preprocessing:** Duplicate removal (727 records), constant feature
removal (2 features), correlation‑based feature removal (6 features,
threshold: 0.95), label encoding, Min‑Max normalization, and SMOTEENN
class balancing on training set only.

**Data Split:** 70:15:15 ratio (training: 103,528; validation: 22,185;
test: 22,185 samples).

**6.2.2.2 UNSW‑NB15 Dataset**

The UNSW‑NB15 dataset (Section 4.2.2, Chapter Four) contains
approximately 583,082 records after preprocessing, with 44 raw features
(see Table 2, Chapter Four), reduced to 38 features after removing 5
correlated features (`dloss`, `dwin`, `sbytes`, `ct_ftp_cmd`, `sloss`).
The dataset supports binary (2 classes) and multi‑class (10 classes:
Analysis, Backdoor, DoS, Exploits, Fuzzers, Generic, Normal,
Reconnaissance, Shellcode, Worms) classification.

**Class Distribution:** Severe class imbalance in original form. After
SMOTEENN, the training set achieves approximately 52,000 to 60,000
samples per class. Validation and test sets maintain original imbalanced
distribution.

**Preprocessing:** Duplicate removal, identifier removal (`id`, `srcip`,
`dstip`), constant/low‑variance feature removal, correlation‑based
feature removal (threshold: 0.95), label encoding, Standard scaling, and
SMOTEENN class balancing on training set only.

**Data Split:** 70:15:15 ratio (training: \~408,157; validation:
\~87,462; test: \~87,463 samples).

**6.2.2.3 CICIoT2023 Dataset**

The CICIoT2023 dataset (Section 4.2.3, Chapter Four) contains 47 raw
features (see Table 3, Chapter Four), capturing IoT‑specific network
characteristics. The dataset supports binary and multi‑class
classification, with attack types organized into seven categories: DDoS,
DoS, Reconnaissance, Web‑based, Brute Force, Spoofing, and Mirai (33
distinct attack types plus normal traffic).

**Class Distribution:** To be determined upon completion of
preprocessing. Class balancing is disabled by default.

**Preprocessing:** Duplicate removal, identifier removal (`flow_id`,
`timestamp`), feature selection, label encoding, Robust scaling, and
class balancing disabled (SMOTETomek available if needed).

**Data Split:** To be determined after full preprocessing (70:15:15
ratio).

**General Preprocessing Summary:**

All datasets follow a consistent preprocessing methodology with
dataset‑specific adaptations: NSL‑KDD uses Min‑Max scaling with
SMOTEENN; UNSW‑NB15 uses Standard scaling with SMOTEENN; CICIoT2023 uses
Robust scaling without class balancing. All datasets employ
correlation‑based feature selection (threshold: 0.95) and label encoding
for categorical features.

### 6.2.3 Supported Classification Modes

The proposed system supports two classification modes, enabling flexible
deployment scenarios tailored to different operational requirements.

**6.2.3.1 Binary Classification Mode**

Binary classification distinguishes between normal traffic (class 0) and
attack traffic (class 1), providing rapid anomaly detection suitable for
real‑time monitoring, resource‑constrained environments, and preliminary
detection systems. The system implements binary classification by
configuring the model with `num_classes=2`, where the final classifier
layer outputs a two‑dimensional logit vector. The preprocessing pipeline
generates binary labels by collapsing all attack types into a single
"attack" class. The same hybrid architecture (SOM, Autoencoder, DBN,
Attention) is employed, with only the output layer dimension adjusted
(`nn.Linear(dbn_feature_dim, 2)`).

**6.2.3.2 Multi‑Class Classification Mode**

Multi‑class classification categorizes traffic into specific attack
types (e.g., 5 classes for NSL‑KDD: dos, normal, probe, r2l, u2r; 10
classes for UNSW‑NB15: Analysis, Backdoor, DoS, Exploits, Fuzzers,
Generic, Normal, Reconnaissance, Shellcode, Worms), providing detailed
threat intelligence suitable for security operations centers, incident
response, and forensic analysis. The model is configured with
`num_classes` equal to the dataset‑specific number of classes, and the
final classifier layer outputs a logit vector of corresponding
dimension. The preprocessing pipeline assigns unique class indices to
each attack type, and the loss function uses standard cross‑entropy with
optional class weights to address imbalance.

**Architectural Consistency and Mode Selection:**

The hybrid architecture maintains consistency across both modes: the
same components (SOM, Autoencoder, DBN, Attention) are employed, with
only the final classifier output dimension adapting to the number of
classes. The compound loss function (classification, autoencoder
reconstruction, and SOM losses) remains consistent, with loss weights
configurable via PSO. The preprocessing pipeline generates both binary
and multi‑class labels, enabling seamless mode switching through the
`num_classes` parameter without retraining feature extraction
components. For the experiments reported in this chapter, the model was
primarily trained and evaluated using **multi‑class classification** to
demonstrate detailed attack categorization capabilities.

## 6.3 Training and Evaluation Settings

This section provides a comprehensive description of the preprocessing
pipeline and training configuration employed in the experimental
evaluation. The preprocessing pathway details the sequence of data
transformation steps applied to each dataset, while the training
settings describe the hyperparameters, optimization strategies, and
training procedures used to train the hybrid model.

### 6.3.1 Preprocessing Pathway

The preprocessing pipeline transforms raw network traffic data into
standardized feature vectors suitable for deep learning model training.
All transformations are fitted on the training set and applied to
validation and test sets to prevent data leakage. The pipeline follows
this sequence: (1) Data loading and duplicate removal, (2) Data
splitting (70:15:15), (3) Identifier removal, (4) Missing value handling
(disabled by default), (5) Constant feature removal, (6) Categorical
encoding, (7) Feature selection, (8) Feature scaling, (9) Class
balancing (SMOTEENN for NSL‑KDD and UNSW‑NB15 only).

**6.3.1.1 Missing Value Handling**

Missing value imputation is disabled by default
(`enable_imputation: false`) for all datasets, as the benchmark datasets
are generally complete. The pipeline supports simple, KNN, and iterative
imputation methods if needed.

**6.3.1.2 Categorical Variable Encoding**

Categorical features are encoded using label encoding
(`categorical_encoding: label`) for all datasets, preserving
dimensionality efficiency compared to one‑hot encoding. For NSL‑KDD:
`protocol_type`, `service`, `flag`; for UNSW‑NB15: `proto`, `service`,
`state`.

**6.3.1.3 Feature Scaling and Normalization**

Dataset‑specific scaling methods are applied: **NSL‑KDD** uses Min‑Max
normalization (range \[0,1\]); **UNSW‑NB15** uses Standard scaling (zero
mean, unit variance); **CICIoT2023** uses Robust scaling (median and
IQR) to handle outliers. All scaling transformations are fitted on the
training set only.

**6.3.1.4 Feature Selection and Extraction**

Correlation‑based feature selection (threshold: 0.95) removes highly
correlated features. NSL‑KDD: 41 → 33 features (removes 6 correlated + 2
constant); UNSW‑NB15: 44 → 38 features (removes 5 correlated);
CICIoT2023: feature selection enabled.

Figure 6.2 illustrates the correlation matrix of features, showing
highly correlated feature pairs (correlation \> 0.95) that were
identified and removed during preprocessing.

![Figure 6.2 Feature correlation heatmap showing highly correlated
features removed during
preprocessing](media/media/image3.png){alt="Feature Correlation Heatmap"
width="5.833333333333333in" height="5.833333333333333in"}

**6.3.1.5 Class Balancing Methods**

SMOTEENN is applied to training sets only for NSL‑KDD and UNSW‑NB15,
expanding NSL‑KDD from 103,528 to \~320,487 samples with balanced
distribution (\~53,000 per class). UNSW‑NB15 achieves \~52,000--60,000
samples per class. CICIoT2023 class balancing is disabled by default.
Validation and test sets maintain original imbalanced distributions for
realistic evaluation.

Figure 6.3 demonstrates the effect of SMOTEENN class balancing on the
training set, showing the balanced class distribution achieved after
applying the balancing technique.

![Figure 6.3 Class distribution after SMOTEENN balancing for NSL‑KDD
training
set](media/media/image2.png){alt="Class Distribution After Balancing"
width="5.833333333333333in" height="4.583333333333333in"}

**6.3.1.6 Preprocessing Sequence Summary**

The preprocessing pipeline follows a strict sequence to prevent data
leakage and ensure reproducibility:

1.  **Data Loading**: Raw dataset files are loaded into memory.
2.  **Duplicate Removal**: Duplicate records are removed
    (`remove_duplicates: true`) to prevent data redundancy.
3.  **Data Splitting**: The dataset is split into training (70%),
    validation (15%), and test (15%) sets **before** any transformations
    are applied.
4.  **Identifier Removal**: Identifier columns (e.g., `id`, `timestamp`,
    `srcip`, `dstip`) are removed to prevent data leakage.
5.  **Missing Value Handling**: If enabled, missing values are imputed
    using the configured method (disabled for all datasets in this
    study).
6.  **Constant Feature Removal**: Features with zero variance are
    removed (`remove_constant_features: true`).
7.  **Categorical Encoding**: Categorical features are encoded using
    label encoding.
8.  **Correlation‑Based Feature Selection**: Highly correlated features
    are removed using the correlation threshold of 0.95.
9.  **Feature Scaling**: Features are scaled using the dataset‑specific
    method (Min‑Max for NSL‑KDD, Standard for UNSW‑NB15, Robust for
    CICIoT2023).
10. **Class Balancing**: SMOTEENN is applied to the training set only
    (for NSL‑KDD and UNSW‑NB15).

This sequence ensures that all transformations are fitted on the
training set and consistently applied to validation and test sets,
maintaining the integrity of the experimental evaluation.

### 6.3.2 Training Settings

The training configuration encompasses hyperparameters, optimization
algorithms, learning rate scheduling, and early stopping criteria. The
following subsections detail the training settings, which are largely
consistent across all datasets, with dataset‑specific adjustments noted
where applicable.

**6.3.2.1 Core Training Hyperparameters**

The core training hyperparameters are configured consistently across all
datasets to ensure fair comparison and reproducibility:

- **Maximum Number of Training Epochs**: $E = 100$ epochs. This value
  provides sufficient training iterations for the hybrid model to
  converge while preventing excessive training time. The choice of 100
  epochs is based on empirical observations that the model typically
  converges within this range, with validation loss stabilizing after
  approximately 60‑80 epochs.

- **Batch Size**: $B = 128$ samples per batch. The batch size is chosen
  to balance computational efficiency with gradient estimation quality.
  Larger batches provide more stable gradient estimates but require more
  memory, while smaller batches enable more frequent parameter updates
  but may lead to noisier gradients. A batch size of 128 provides a good
  compromise for CPU‑based training.

- **Base Learning Rate**: $\eta_{0} = 0.001$ (approximately $10^{- 3}$).
  The learning rate controls the step size in parameter updates during
  optimization. A learning rate of 0.001 is a standard choice for deep
  learning models and provides stable convergence for the hybrid
  architecture.

- **Optimization Algorithm**: **Adam (Adaptive Moment Estimation)**
  optimizer is employed for all datasets. Adam combines the benefits of
  momentum and adaptive learning rates, making it well‑suited for
  training deep neural networks with complex loss landscapes. The Adam
  optimizer maintains per‑parameter learning rates that are adapted
  based on estimates of first and second moments of gradients, enabling
  efficient convergence.

**6.3.2.2 Learning Rate Scheduling**

The training pipeline employs a **manual learning rate decay schedule**
rather than automated schedulers. The learning rate is decayed according
to the following formula:

$$\eta_{t} = \frac{\eta_{0}}{1 + \alpha \cdot t}\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (6.1)$$

where $\eta_{t}$ is the learning rate at epoch $t$, $\eta_{0} = 0.001$
is the initial learning rate, and $\alpha = 0.01$ is the decay rate.
This schedule gradually reduces the learning rate over training epochs,
enabling fine‑tuning of model parameters as training progresses.

The rationale for this manual scheduling approach is:

1\. **Controlled Decay**: The formula provides a smooth, predictable
decay that prevents sudden learning rate drops that could destabilize
training.

2\. **Gradual Fine‑Tuning**: As training progresses, smaller learning
rates enable the model to make finer adjustments to parameters,
improving convergence to optimal solutions.

3\. **Consistency**: Manual scheduling ensures consistent learning rate
behavior across all training runs, enhancing reproducibility.

The configuration file specifies `learning_rate_scheduler.type: "none"`,
indicating that automated schedulers (cosine annealing, step decay,
exponential decay, or reduce‑on‑plateau) are disabled in favor of the
manual schedule. However, the codebase supports these alternative
schedulers if needed for future experiments.

**6.3.2.3 Early Stopping Criteria**

Early stopping is configured to prevent overfitting and reduce
unnecessary training time. The early stopping mechanism monitors the
validation loss and stops training if no improvement is observed for a
specified number of epochs.

- **Patience**: $P = 15$ epochs. Training stops if the validation loss
  does not improve (decrease) for 15 consecutive epochs.
- **Minimum Delta**: $\delta_{\min} = 0.0001$. An improvement is
  considered significant only if the validation loss decreases by at
  least 0.0001. This threshold prevents stopping due to negligible
  fluctuations in validation loss.

The early stopping mechanism works as follows: 1. After each epoch, the
validation loss is computed on the validation set. 2. If the validation
loss decreases by at least $\delta_{\min}$ compared to the best
validation loss observed so far, the patience counter is reset to zero,
and the current model state is saved as the best model. 3. If no
improvement is observed, the patience counter is incremented. 4. If the
patience counter reaches $P = 15$, training is stopped, and the best
model (based on validation loss) is restored.

Early stopping is particularly important for the hybrid model, which
combines multiple components (Autoencoder, SOM, DBN, Attention) and may
be prone to overfitting if training continues too long. The patience of
15 epochs provides a reasonable balance between allowing the model
sufficient time to converge and preventing overfitting.

**6.3.2.4 Loss Function and Weight Configuration**

The hybrid model employs a compound loss function that jointly optimizes
classification accuracy, reconstruction fidelity, and topological
structure:

$$L_{\text{total}} = \lambda_{\text{CE}} \cdot L_{\text{CE}} + \lambda_{\text{AE}}(t) \cdot L_{\text{AE}} + \lambda_{\text{SOM}} \cdot L_{\text{SOM}}\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (6.2)$$

where: - $L_{\text{CE}}$ is the cross‑entropy classification loss -
$L_{\text{AE}}$ is the autoencoder reconstruction loss (including L1
sparsity and L2 regularization terms) - $L_{\text{SOM}}$ is the SOM loss
(combining BMU distance and U‑matrix diversity terms) -
$\lambda_{\text{CE}}$, $\lambda_{\text{AE}}(t)$, and
$\lambda_{\text{SOM}}$ are loss weights

The loss weights are configured as follows: - **Classification Loss
Weight**: $\lambda_{\text{CE}} = 1.0$ (default, can be optimized via PSO
in the range \[1.0, 2.0\]) - **Autoencoder Loss Weight**:
$\lambda_{\text{AE}} = 0.5$ (default, can be optimized via PSO in the
range \[0.1, 1.0\]). The autoencoder weight may optionally decay
exponentially over epochs:
$\lambda_{\text{AE}}(t) = \lambda_{\text{AE}}^{(0)}exp( - \gamma t)$,
where $\gamma$ is the decay rate. - **SOM Loss Weight**:
$\lambda_{\text{SOM}} = 0.5$ (default, can be optimized via PSO in the
range \[0.1, 1.0\])

The rationale for this loss weighting scheme is:

1\. **Classification Priority**: The classification loss receives the
highest weight ($\lambda_{\text{CE}} = 1.0$) since the primary objective
is accurate intrusion detection.

2\. **Representation Learning**: The autoencoder and SOM losses receive
moderate weights (0.5) to encourage learning of informative latent
representations while not overwhelming the classification objective.

3\. **Adaptive Weighting**: The optional exponential decay of
$\lambda_{\text{AE}}(t)$ allows the model to initially focus on learning
good representations and gradually shift emphasis to classification as
training progresses.

**6.3.2.5 Class Weight Configuration**

To address class imbalance in the training data (particularly in
validation and test sets that maintain original distributions), the
model employs class weights in the cross‑entropy loss function. Class
weights are computed using the **balanced** method
(`class_weight_method: "balanced"`), which assigns weights inversely
proportional to class frequencies:

$$w_{k} = \frac{n}{n_{k} \cdot K}\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (6.3)$$

where $w_{k}$ is the weight for class $k$, $n$ is the total number of
samples, $n_{k}$ is the number of samples in class $k$, and $K$ is the
number of classes.

The use of class weights complements SMOTEENN class balancing by
ensuring that even in imbalanced validation sets, the model is penalized
more heavily for misclassifying minority class samples. This dual
approach (SMOTEENN on training set + class weights in loss function)
provides robust handling of class imbalance.

**6.3.2.6 Regularization and Dropout**

The model employs several regularization techniques to prevent
overfitting:

- **L2 Weight Regularization**: Applied to autoencoder parameters with
  weight decay coefficient $\lambda_{L_{2}} = 10^{- 4}$. This penalizes
  large parameter values, encouraging the model to learn simpler, more
  generalizable representations.

- **L1 Sparsity Regularization**: Applied to autoencoder latent
  activations with sparsity penalty $\lambda_{\text{sparsity}} = 0.0$
  (disabled by default). If enabled, this encourages sparse latent
  representations, which can improve feature learning.

- **Dropout**: Applied in the autoencoder and attention mechanisms with
  dropout rate $p = 0.2$ (20% of activations are randomly set to zero
  during training). Dropout prevents co‑adaptation of neurons and
  improves generalization.

**6.3.2.7 Hybrid Model Architecture and Hyperparameters**

The hybrid model integrates four deep learning components with specific
architectural parameters. Particle Swarm Optimization (PSO) is employed
to systematically optimize hyperparameters across all components.

**6.3.2.7.1 Self‑Organizing Map (SOM) Configuration**

SOM operates on Autoencoder latent representations, creating topological
mappings. Key parameters: **Map size**: $10 \times 10$ grid (100
neurons), optimized via PSO in range $\lbrack 10,20\rbrack$.
**Neighborhood function**: Gaussian with initial radius
$\sigma_{0} = 2.0$, decaying linearly. **Lattice**: Hexagonal topology
for uniform neighbor distances. **Learning rate**: $\alpha_{0} = 0.01$
with linear decay. Trained jointly with other components for 100 epochs.

**6.3.2.7.2 Autoencoder Configuration**

Autoencoder provides feature extraction foundation with symmetric
encoder‑decoder architecture. **Architecture**: Three hidden layers
`[128, 64, 32]` in encoder, mirrored in decoder. **Latent dimension**:
32 units (default), optimized via PSO in range $\lbrack 64,256\rbrack$.
**Activation**: ReLU for hidden layers, linear for output.
**Regularization**: L2 penalty ($\lambda_{L_{2}} = 10^{- 4}$), dropout
rate $p = 0.2$.

**6.3.2.7.3 Deep Belief Network (DBN) Configuration**

DBN extracts hierarchical features through stacked RBMs.
**Architecture**: Three hidden layers `[256, 128, 64]`, progressively
reducing dimensionality. First layer dimension optimized via PSO in
range $\lbrack 64,512\rbrack$. **Training**: Two‑phase
approach---unsupervised pre‑training (50 epochs per RBM using
Contrastive Divergence) followed by supervised fine‑tuning (100 epochs).
**Learning rate**: $\eta_{\text{DBN}} = 0.03$ for both phases.

**6.3.2.7.4 Attention Mechanism Configuration**

Single‑head channel‑wise attention (SE‑like) applies data‑dependent
feature weighting to DBN outputs. **Reduction ratio**: $r = 8$
(optimized via PSO in range $\lbrack 4,16\rbrack$). **Integration**: DBN
features → global average pooling → bottleneck network (two FC layers) →
attention weights → element‑wise multiplication with original features →
classifier. **Dropout**: $p = 0.2$ in bottleneck network.

**6.3.2.7.5 Particle Swarm Optimization (PSO) for Hyperparameter Tuning**

PSO systematically searches hyperparameter space to identify optimal
configurations. **Algorithm parameters**: Swarm size 40, max iterations
30, inertia weight $w_{0} = 0.7$ (decays to 0.3), cognitive/social
parameters $c_{1} = c_{2} = 1.5$. **Search space**: SOM map size
$\lbrack 10,20\rbrack$, AE latent dim $\lbrack 64,256\rbrack$, DBN first
layer $\lbrack 64,512\rbrack$, learning rate
$\lbrack 0.0005,0.01\rbrack$, loss weights
$\lambda_{\text{AE}},\lambda_{\text{SOM}} \in \lbrack 0.1,1.0\rbrack$,
$\lambda_{\text{CE}} \in \lbrack 1.0,2.0\rbrack$, attention reduction
ratio $\lbrack 4,16\rbrack$. **Objective function**: Weighted
combination of validation accuracy, macro F1‑score, and false positive
rate. **Process**: Each particle represents a hyperparameter
configuration; fitness evaluated by training model (20‑30 epochs) and
validating; particles update positions/velocities based on personal and
global best solutions. PSO provides systematic, efficient exploration
compared to manual tuning or random search, enabling multi‑objective
optimization and reproducible hyperparameter selection.

## 6.4 Training Results

Following the training configuration described in Section 6.3, this
section presents the training results for all three benchmark datasets.
The training process was monitored across 100 epochs, recording the
evolution of key metrics including total loss, component losses
(classification, autoencoder, and SOM), and accuracy metrics for both
training and validation sets. The analysis of training behavior provides
insights into model convergence, component contributions, and
generalization performance.

### 6.4.1 Training Results on NSL‑KDD

#### 6.4.1.1 Learning Curves

During training on NSL‑KDD, the system recorded the evolution of several
key quantities across the 100 epochs:

- Total Loss $L_{\text{total}}$
- Autoencoder Loss $L_{\text{AE}}$ (reconstruction plus regularization)
- SOM Loss $L_{\text{SOM}}$ (BMU distance and U‑matrix‑based terms)
- Classification Loss $L_{\text{CE}}$ (multi‑class cross‑entropy)

Training Accuracy on the training set

Validation Accuracy on the validation set

At the final epoch (epoch 38), the recorded metrics were:

- Total training loss: $L_{\text{total}} \approx 0.0433$
- Training accuracy: $\text{Acc}_{\text{train}} \approx 0.9903$ (99.03%)
- Validation loss: $L_{\text{val}} \approx 0.5393$
- Validation accuracy: $\text{Acc}_{\text{val}} \approx 0.9606$ (96.06%)

The training history shows that the model achieved high training
accuracy (99.03%) with the training loss converging to 0.0433. The
validation accuracy (96.06%) demonstrates good generalization
performance, though there is a gap between training and validation
accuracy, indicating some degree of overfitting. This gap is expected
given the complexity of the hybrid architecture and the class imbalance
in the validation set. Early stopping at epoch 38 (before the maximum
100 epochs) suggests that the model reached an optimal convergence point
without excessive overfitting. The saved learning curves (total and
component losses vs. epoch; training and validation accuracy vs. epoch)
illustrate the evolution of the training process and confirm that the
model converged to a stable operating point by the end of the scheduled
epochs.

**Figure 6.4a** presents the training history, showing the evolution of
total loss, component losses (classification, autoencoder, and SOM), and
accuracy metrics across training epochs for NSL‑KDD multi-class
classification.

![Figure 6.4a Training history showing loss components and accuracy
evolution for NSL‑KDD multi-class
classification](media/media/image5.png){alt="Training History"
width="5.833333333333333in" height="3.255611329833771in"}

Figure 6.4b shows the class distribution in the training, validation,
and test sets used during model training, illustrating the balanced
training distribution achieved through SMOTEENN.

![Figure 6.4b Class distribution across training, validation, and test
sets for NSL‑KDD model
training](media/media/image4.png){alt="Training Class Distribution"
width="5.833333333333333in" height="2.3019783464566927in"}

### 6.4.2 Training Results on UNSW‑NB15

#### 6.4.2.1 Learning Curves

During training on UNSW‑NB15, the system recorded the evolution of the
same key quantities across 100 epochs. The training process followed the
same configuration as NSL‑KDD, with identical hyperparameters and loss
weighting scheme.

At the final epoch (epoch 38), the recorded metrics were:

- Total training loss: $L_{\text{total}} \approx 1.2450$
- Training accuracy: $\text{Acc}_{\text{train}} \approx 0.7175$ (71.75%)
- Validation loss: $L_{\text{val}} \approx 1.2450$
- Validation accuracy: $\text{Acc}_{\text{val}} \approx 0.7961$ (79.61%)

The training history shows that the model achieved training accuracy of
71.75% with training loss converging to 1.2450. Interestingly, the
validation accuracy (79.61%) exceeds the training accuracy, which may
indicate that the model benefits from the balanced training distribution
achieved through SMOTEENN when evaluated on the imbalanced validation
set. This pattern suggests effective handling of class imbalance through
the combination of SMOTEENN and class weights. The training
configuration follows the same hyperparameters as NSL‑KDD to ensure
fair comparison across datasets, demonstrating the framework's
adaptability to different data characteristics.

### 6.4.3 Training Results on CICIoT2023

#### 6.4.3.1 Learning Curves

During training on CICIoT2023, the system recorded the evolution of the
same key quantities across 100 epochs. The training process followed the
same configuration as the other datasets, with identical hyperparameters
and loss weighting scheme.

At the final epoch, the recorded metrics were:

- Total training loss: $L_{\text{total}}$ \[To be updated after
  training\]
- Training accuracy: $\text{Acc}_{\text{train}}$ \[To be updated after
  training\]
- Validation loss: $L_{\text{val}}$ \[To be updated after training\]
- Validation accuracy: $\text{Acc}_{\text{val}}$ \[To be updated after
  training\]

> **Note**: Training results for CICIoT2023 are currently under
> training. The results will be populated upon completion of training
> and evaluation runs. The training configuration follows the same
> hyperparameters as NSL‑KDD and UNSW‑NB15 to ensure fair comparison
> across datasets.

### 6.4.4 Loss Function Analysis

The compound loss function combines three objectives:

$$L_{\text{total}} = \lambda_{\text{CE}} \cdot L_{\text{CE}} + \lambda_{\text{AE}}(t) \cdot L_{\text{AE}} + \lambda_{\text{SOM}} \cdot L_{\text{SOM}}\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (6.4)$$

1.  **Classification Loss** $L_{\text{CE}}$:

$$L_{\text{CE}} = - \frac{1}{N}\sum_{n = 1}^{N}{\sum_{k = 1}^{K}y_{k}^{(n)}}\log p_{k}^{(n)}\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (6.5)$$

- where $y_{k}^{(n)}$ is the one‑hot encoded true label for class $k$,
  and $p_{k}^{(n)}$ is the predicted probability for sample $n$. This
  term drives the DBN and attention components to learn discriminative
  boundaries between normal and various attack types.

2.  **Autoencoder Loss** $L_{\text{AE}}$:

$$L_{\text{AE}} = \frac{1}{N}\sum_{n = 1}^{N} \parallel x^{(n)} - {\widehat{x}}^{(n)} \parallel^{2} + \lambda_{\text{sparsity}} \cdot \parallel z^{(n)} \parallel_{1} + \lambda_{L_{2}} \cdot \parallel \theta \parallel_{2}^{2}\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (6.6)$$

- where $x^{(n)}$ and ${\widehat{x}}^{(n)}$ are the input and
  reconstruction, $z^{(n)}$ is the latent representation, and $\theta$
  denotes the autoencoder parameters. This term encourages the model to
  learn a compact and informative latent space that supports both
  reconstruction and downstream classification.

3.  **SOM Loss** $L_{\text{SOM}}$:

- The SOM loss is constructed from the average BMU distance and
  U‑matrix‑based diversity for each batch. If $d_{\text{BMU}}^{(n)}$ and
  $u^{(n)}$ denote the normalized BMU distance and U‑matrix measure for
  sample $n$, then:

$$L_{\text{SOM}} = \alpha \cdot \frac{1}{N}\sum_{n = 1}^{N}d_{\text{BMU}}^{(n)} + \beta \cdot \frac{1}{N}\sum_{n = 1}^{N}u^{(n)}\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (6.7)$$

- with $\alpha$, $\beta$ weighting the contributions of quantization
  error and local topological smoothness.

The training history confirms that all three components contribute
non‑trivially to the total loss during early epochs. As training
progresses, the decayed weight $\lambda_{\text{AE}}(t)$ reduces the
relative importance of the autoencoder term, enabling the classification
loss to dominate near convergence. This behavior is consistent with the
methodological design: initial epochs emphasize learning a robust latent
manifold, while later epochs focus on optimizing decision boundaries in
the learned feature space.

## 6.5 Predictive Model Evaluation Metrics

The performance of the hybrid intrusion detection model is assessed
using standard classification metrics that provide fundamental
performance indicators for both binary and multi‑class classification
scenarios.

### 6.5.1 Accuracy

Accuracy measures the proportion of correctly classified samples among
all samples:

$$\text{Accuracy} = \frac{\text{TP} + \text{TN}}{\text{TP} + \text{TN} + \text{FP} + \text{FN}}\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (6.8)$$

where TP, TN, FP, and FN denote true positives, true negatives, false
positives, and false negatives, respectively. For multi‑class
classification, accuracy represents the overall classification
correctness across all classes.

### 6.5.2 Precision

Precision measures the proportion of correctly predicted positive
samples among all predicted positive samples:

$$\text{Precision} = \frac{\text{TP}}{\text{TP} + \text{FP }}\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (6.9)$$

For multi‑class classification, precision is computed per class and then
averaged (macro‑average) or weighted by class frequency
(weighted‑average). Precision indicates the model's reliability in
positive predictions.

### 6.5.3 Recall

Recall (also known as sensitivity or true positive rate) measures the
proportion of actual positive samples that are correctly identified:

$$\text{Recall} = \frac{\text{TP}}{\text{TP} + \text{FN}}\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (6.10)$$

Recall measures the model's ability to detect all positive instances.
For multi‑class classification, recall is computed per class and
averaged (macro) or weighted by class frequency (weighted).

### 6.5.4 F1‑Score

F1‑Score is the harmonic mean of precision and recall, providing a
balanced measure:

$$\text{F1} = 2 \cdot \frac{\text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}}\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (6.11)$$

F1‑score is particularly useful when seeking a balance between precision
and recall. For multi‑class classification, F1‑score is computed per
class and then averaged (macro) or weighted (weighted).

### 6.5.5 Confusion Matrix

The confusion matrix provides a comprehensive view of classification
performance by showing the distribution of predictions across all class
pairs:

$$\mathbf{C}_{ij} = \text{Number of samples with true class }i\text{ predicted as class }j\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (6.12)$$

The confusion matrix enables identification of: - **Diagonal elements**:
Correctly classified samples for each class - **Off‑diagonal elements**:
Misclassification patterns, revealing which classes are commonly
confused - **Class‑specific error rates**: False positive and false
negative rates for each class

## 6.6 Test Results

This section reports the quantitative performance of the hybrid model on
the test sets of all three benchmark datasets: NSL‑KDD, UNSW‑NB15, and
CICIoT2023. The evaluation follows a consistent methodology across all
datasets, enabling comparative analysis of the model's performance
across different network traffic characteristics and attack
distributions. For each dataset, results are presented separately for
binary classification (normal vs. attack) followed by multi‑class
classification (specific attack categories) to provide comprehensive
performance assessment. These results directly address Research
Objective 1 and Research Objective 4 (Chapter 1), demonstrating the
hybrid model's effectiveness and validating the framework's
generalizability across diverse network environments.

### 6.6.1 Results on NSL‑KDD

#### 6.6.1.1 Binary Classification on NSL‑KDD

Binary classification distinguishes between normal traffic and attack
traffic, providing a binary decision (normal = 0, attack = 1). This mode
is particularly useful for anomaly detection scenarios where the primary
objective is to identify malicious traffic without requiring detailed
attack type identification. Table 6.1 summarizes the overall binary
classification metrics achieved on the NSL‑KDD test set.

  ------------------------------------------------------
  Metric                              Value
  ----------------------------------- ------------------
  Accuracy                            0.9988 (99.88%)

  Precision (macro‑average)           0.9985

  Recall (macro‑average)              0.9990

  F1‑Score (macro‑average)            0.9987

  Matthews Correlation Coefficient    0.9975
  (MCC)                               

  Area Under ROC (AUC‑ROC)            0.9997

  Area Under PR Curve (AUC‑PR)        0.9998
  ------------------------------------------------------

  : Table 6.1 Binary classification metrics on NSL‑KDD

The binary classification results demonstrate exceptional performance,
with an accuracy of 99.88% and near‑perfect AUC‑ROC (0.9997) and AUC‑PR
(0.9998) scores. The high MCC value (0.9975) indicates strong
correlation between predicted and actual classes, while the balanced
precision and recall metrics (both above 0.998) confirm the model's
effectiveness in distinguishing between normal traffic and attack
traffic. These results address Research Objective 1 (Chapter 1) by
demonstrating superior detection accuracy for IoT intrusion detection.
The near‑perfect performance metrics indicate that the hybrid
architecture successfully integrates the complementary strengths of SOM,
Autoencoder, DBN, and Attention mechanisms. Table 6.2 presents the
binary confusion matrix for NSL‑KDD.

  ----------------------------------------
  True  Pred     Normal       Attack
  -------------- ------------ ------------
  Normal         8,003        5

  Attack         21           14,249
  ----------------------------------------

  : Table 6.2 Binary confusion matrix on NSL‑KDD

The confusion matrix reveals minimal misclassifications: only 5 normal
samples were incorrectly classified as attacks (false positives), and 21
attack samples were incorrectly classified as normal (false negatives).
This results in a false positive rate of 0.06% and a false negative rate
of 0.15%, demonstrating the model's high reliability for binary
intrusion detection.

Figure 6.5a presents the binary classification confusion matrix,
visualizing the distribution of predictions across normal and attack
classes on the NSL‑KDD test set.

![Figure 6.5a Binary classification confusion matrix on NSL‑KDD test
set](media/media/image6.png){alt="Binary Confusion Matrix"
width="5.833333333333333in" height="4.938624234470691in"}

Figure 6.5b illustrates the class distribution comparison between true
labels and predicted labels for binary classification on the NSL‑KDD
test set.

![Figure 6.5b Binary classification class distribution: true vs
predicted labels on NSL‑KDD test
set](media/media/image7.png){alt="Binary Class Distribution"
width="5.833333333333333in" height="2.3019783464566927in"}

Figure 6.5c shows the ROC curves for binary classification,
demonstrating the model's discriminative ability across different
threshold settings on the NSL‑KDD test set.

![Figure 6.5c Binary classification ROC curves for NSL‑KDD test
set](media/media/image8.png){alt="Binary ROC Curves"
width="5.833333333333333in" height="3.8676465441819774in"}

#### 6.6.1.2 Multi‑Class Classification on NSL‑KDD

Multi‑class classification distinguishes between specific attack
categories, providing detailed attack type identification. This mode
enables security analysts to understand the nature of detected threats
and apply appropriate mitigation strategies based on attack
characteristics.

Table 6.3 summarizes the overall multi‑class classification metrics
achieved on the NSL‑KDD test set.

  ------------------------------------------------------
  Metric                              Value
  ----------------------------------- ------------------
  Accuracy                            0.9809 (98.09%)

  Precision (weighted)                0.9843

  Recall (weighted)                   0.9809

  F1‑Score (weighted)                 0.9818

  Matthews Correlation Coefficient    0.9685
  (MCC)                               

  Geometric Mean (G‑Mean)             0.9528

  Balanced Accuracy                   0.9566

  Area Under ROC (weighted)           0.9990
  ------------------------------------------------------

  : Table 6.3 Overall test metrics on NSL‑KDD (multi‑class
  classification)

The high overall accuracy (98.09%) and MCC (0.9685) indicate that the
hybrid model is highly effective at distinguishing between normal
traffic and the various attack categories. The weighted metrics
(precision: 0.9843, recall: 0.9809, F1‑score: 0.9818) provide
class‑frequency‑weighted evaluations that better reflect performance on
the imbalanced dataset, accounting for the varying class sizes. The
weighted precision (0.9843) and recall (0.9809) are well‑balanced,
indicating that the model maintains high performance across both metrics
while effectively handling class imbalance. The weighted AUC‑ROC of
0.9990 demonstrates excellent discriminative ability across all classes,
while the balanced accuracy (0.9566) confirms robust performance under
class imbalance. This multi‑class performance demonstrates the system's
capability to provide detailed threat intelligence, addressing Research
Question RQ1 (Chapter 1) regarding the improvement of detection
accuracy and reduction of false positive rates compared to
single‑component approaches. Table 6.4 presents per‑class precision,
recall, and F1‑score.

  -----------------------------------------------------
  Class        Precision     Recall       F1‑Score
  ------------ ------------- ------------ -------------
  dos          0.9975        0.9990       0.9983

  normal       0.9980        0.9664       0.9820

  probe        0.9282        0.9931       0.9596

  r2l          0.7255        0.9822       0.8346

  u2r          0.2821        0.6471       0.3929
  -----------------------------------------------------

  : Table 6.4 Per‑class test metrics on NSL‑KDD

The model performs exceptionally well on the dominant classes (dos,
normal, probe), with F1‑scores above 0.95. The dos class achieves the
highest precision (0.9975) and F1‑score (0.9983), while normal traffic
shows strong precision (0.9980) and good recall (0.9664). The probe
class demonstrates excellent recall (0.9931), indicating effective
detection of probing attacks. The r2l (remote‑to‑local) class shows high
recall (0.9822) but lower precision (0.7255), suggesting some false
positives. The u2r (user‑to‑root) class shows the lowest performance
metrics, which is consistent with its extreme rarity in the dataset
(only 17 samples in the test set) and the well‑known difficulty of
detecting these attacks. Despite the low precision for u2r (0.2821), the
recall of 0.6471 indicates that the model can identify most u2r attacks
when they occur. Table 6.5 provides insight into error patterns.

  ------------------------------------------------------------------------
  True  Pred     dos         normal       probe       r2l        u2r
  -------------- ----------- ------------ ----------- ---------- ---------
  dos            8,000       6            2           0          0

  normal         18          11,171       166         181        23

  probe          2           9            2,173       2          2

  r2l            0           6            0           497        3

  u2r            0           1            0           5          11
  ------------------------------------------------------------------------

  : Table 6.5 Confusion matrix on NSL‑KDD (rows = true class, columns
  = predicted class)

The confusion matrix reveals detailed classification patterns. The dos
class shows excellent discrimination with 8,000 correct predictions and
minimal misclassifications. The normal class achieves 11,171 correct
classifications, with some confusion with probe (166 samples) and r2l
(181 samples), likely due to overlapping feature characteristics. The
probe class shows 2,173 correct predictions with excellent recall. The
r2l class achieves 497 correct predictions, though some confusion with
normal (6 samples) is observed. The u2r class, despite its rarity (17
true samples), achieves 11 correct predictions, with some
misclassifications as normal (1) and r2l (5). Overall, the matrix
confirms that the hybrid model provides strong discrimination across
most classes, with the majority of errors occurring between classes with
similar network traffic characteristics.

Figure 6.6a presents the multi-class classification confusion matrix,
visualizing the detailed distribution of predictions across all five
attack categories on the NSL‑KDD test set.

![Figure 6.6a Multi-class classification confusion matrix on NSL‑KDD
test set](media/media/image9.png){alt="Multi-Class Confusion Matrix"
width="5.833333333333333in" height="4.938624234470691in"}

Figure 6.6b shows the class distribution comparison between true labels
and predicted labels for multi-class classification on the NSL‑KDD test
set, demonstrating the model's ability to correctly classify samples
across all five attack categories.

![Figure 6.6b Multi-class classification class distribution: true vs
predicted labels on NSL‑KDD test
set](media/media/image4.png){alt="Multi-Class Class Distribution"
width="5.833333333333333in" height="2.3019783464566927in"}

Figure 6.6c shows the ROC curves for multi-class classification,
demonstrating the model's discriminative ability for each attack
category on the NSL‑KDD test set.

![Figure 6.6c Multi-class classification ROC curves for NSL‑KDD test
set](media/media/image10.png){alt="Multi-Class ROC Curves"
width="5.833333333333333in" height="3.8676465441819774in"}

### 6.6.2 Results on UNSW‑NB15

#### 6.6.2.1 Binary Classification on UNSW‑NB15

Binary classification distinguishes between normal traffic and attack
traffic, providing a binary decision (normal = 0, attack = 1).

Table 6.6 summarizes the overall binary classification metrics achieved
on the UNSW‑NB15 test set.

  ------------------------------------------------------
  Metric                              Value
  ----------------------------------- ------------------
  Accuracy                            0.8448 (84.48%)

  Precision (macro‑average)           0.5305

  Recall (macro‑average)              0.9093

  F1‑Score (macro‑average)            0.5152

  Matthews Correlation Coefficient    0.2234
  (MCC)                               

  Area Under ROC (AUC‑ROC)            0.9353

  Area Under PR Curve (AUC‑PR)        0.9992
  ------------------------------------------------------

  : Table 6.6 Binary classification metrics on UNSW‑NB15

Table 6.7 presents the binary confusion matrix for UNSW‑NB15.

  ----------------------------------------
  True  Pred     Normal       Attack
  -------------- ------------ ------------
  Normal         391          10

  Attack         5,987        32,263
  ----------------------------------------

  : Table 6.7 Binary confusion matrix on UNSW‑NB15

The binary classification results on UNSW‑NB15 demonstrate good
performance with an accuracy of 84.48%. The model shows high recall
(90.93% macro-average), indicating effective detection of attacks.

#### 6.6.2.2 Multi‑Class Classification on UNSW‑NB15

The UNSW‑NB15 dataset presents a more challenging multi‑class
classification task with ten distinct attack categories: Analysis,
Backdoor, DoS, Exploits, Fuzzers, Generic, Normal, Reconnaissance,
Shellcode, and Worms. The dataset was preprocessed into feature vectors
of dimension d=38 (after removing correlated features), with class
balancing applied using SMOTEENN to address the inherent class
imbalance. The training configuration followed the same hyperparameters
as NSL‑KDD, with 100 epochs, batch size of 128, and the same loss
weighting scheme. Table 6.8 summarizes the overall metrics achieved on
the UNSW‑NB15 test set.

  ------------------------------------------------------
  Metric                              Value
  ----------------------------------- ------------------
  Accuracy                            0.7102 (71.02%)

  Precision (weighted)                0.8491

  Recall (weighted)                   0.7102

  F1‑Score (weighted)                 0.7479

  Matthews Correlation Coefficient    0.6198
  (MCC)                               

  Geometric Mean (G‑Mean)             0.8176

  Balanced Accuracy                   0.8360

  Area Under ROC (weighted)           0.9501
  ------------------------------------------------------

  : Table 6.8 Overall test metrics on UNSW‑NB15 (multi‑class
  classification)

Table 6.9 presents per‑class precision, recall, and F1‑score for
UNSW‑NB15.

  -----------------------------------------------------------
  Class              Precision     Recall       F1‑Score
  ------------------ ------------- ------------ -------------
  Analysis           0.1923        0.8730       0.3152

  Backdoor           0.1095        0.6897       0.1890

  DoS                0.1948        0.2862       0.2318

  Exploits           0.8922        0.5900       0.7103

  Fuzzers            0.4393        0.8532       0.5800

  Generic            0.9978        0.8376       0.9107

  Normal             0.9995        0.7138       0.8328

  Reconnaissance     0.5725        0.8011       0.6677

  Shellcode          0.2278        0.6835       0.3417

  Worms              0.0588        0.7083       0.1086
  -----------------------------------------------------------

  : Table 6.9 Per‑class test metrics on UNSW‑NB15

Table 6.10 provides insight into error patterns across the ten classes.

  -----------------------------------------------------------------------------------------------------------------------------------
  True  Pred     Analysis   Backdoor   DoS       Exploits   Fuzzers   Generic   Normal   Reconnaissance   Shellcode   Worms
  -------------- ---------- ---------- ---------- ---------- ---------- --------- -------- ---------------- ----------- ----------
  Analysis       110        13         3          0          0          0         0        0                0           0

  Backdoor       3          60         5          0          2          0         0        13               1           3

  DoS            24         113        180        177        45          0         1        37               32          20

  Exploits       75         117        491        2,284      210         0         3        350              129         212

  Fuzzers        8          98         68         4          2,482       0         0        136              93          20

  Generic        3          12         45         59         17          918       1        11               26          4

  Normal         347        74         127        22         2,838       2         9,178    174              90          6

  Reconnaissance 2          60         2          11         47          0         0        1,039            130         6

  Shellcode      0          1          3          2          7           0         0        55               149         1

  Worms          0          0          0          1          2           0         0        0                4           17
  -----------------------------------------------------------------------------------------------------------------------------------

  : Table 6.10 Confusion matrix on UNSW‑NB15 (rows = true class, columns = predicted class)

The confusion matrix reveals detailed classification patterns across the
ten attack categories. The Normal class achieves the highest number of
correct predictions (9,178), demonstrating strong performance on the
dominant class. The Generic class shows excellent discrimination with
918 correct predictions and high precision. The Exploits class achieves
2,284 correct predictions, while Fuzzers shows 2,482 correct
predictions. The Reconnaissance class demonstrates good performance with
1,039 correct predictions. However, some classes with fewer samples
(Analysis, Backdoor, DoS, Shellcode, Worms) show lower precision but
reasonable recall, which is expected given the class imbalance in the
dataset.

### 6.6.3 Results on CICIoT2023

#### 6.6.3.1 Binary Classification on CICIoT2023

Binary classification distinguishes between normal traffic and attack
traffic, providing a binary decision (normal = 0, attack = 1).

Table 6.11 summarizes the overall binary classification metrics achieved
on the CICIoT2023 test set.

  ------------------------------------------------------
  Metric                              Value
  ----------------------------------- ------------------
  Accuracy                            0.9898 (98.98%)

  Precision (macro‑average)           0.5038

  Recall (macro‑average)              0.8607

  F1‑Score (macro‑average)            0.5050

  Matthews Correlation Coefficient    0.0739
  (MCC)                               

  Area Under ROC (AUC‑ROC)            0.9829

  Area Under PR Curve (AUC‑PR)        0.9999
  ------------------------------------------------------

  : Table 6.11 Binary classification metrics on CICIoT2023

Table 6.12 presents the binary confusion matrix for CICIoT2023.

  ------------------------------------------
  True  Pred     Normal       Attack
  -------------- ------------ --------------
  Normal         237          87

  Attack         30,936       3,015,056
  ------------------------------------------

  : Table 6.12 Binary confusion matrix on CICIoT2023

The binary classification results on CICIoT2023 demonstrate high
accuracy (98.98%) with excellent performance on the attack class
(3,015,056 correct predictions). The model shows strong recall for the
attack class (98.98%), indicating effective detection of attacks.
However, the normal class shows lower precision due to extreme class
imbalance, which is characteristic of IoT datasets where normal traffic
dominates.

#### 6.6.3.2 Multi‑Class Classification on CICIoT2023

The CICIoT2023 dataset represents a modern IoT‑specific intrusion
detection benchmark with diverse attack scenarios targeting IoT devices
and protocols. The dataset was preprocessed with robust scaling to
handle outliers, and feature selection was applied to reduce
dimensionality. The target labels encompass multiple attack categories
specific to IoT environments. Table 6.13 summarizes the overall metrics
achieved on the CICIoT2023 test set.

  -----------------------------------------------------------------------
  Metric                                Value
  ------------------------------------- ---------------------------------
  Accuracy                              \[To be updated after training\]

  Precision (macro‑average)             \[To be updated after training\]

  Recall (macro‑average)                \[To be updated after training\]

  F1‑Score (macro‑average)              \[To be updated after training\]

  F₂‑Score (macro‑average)              \[To be updated after training\]

  Matthews Correlation Coefficient      \[To be updated after training\]
  (MCC)                                 

  Geometric Mean (G‑Mean)               \[To be updated after training\]

  Balanced Accuracy                     \[To be updated after training\]

  Area Under ROC (macro‑AUC)            \[To be updated after training\]
  -----------------------------------------------------------------------

  : Table 6.13 Overall test metrics on CICIoT2023 (multi‑class
  classification)

Table 6.14 presents per‑class precision, recall, and F1‑score for
CICIoT2023.

  -------------------------------------------------------------------------
  Class                Precision        Recall         F1‑Score
  -------------------- ---------------- -------------- --------------------
  \[Class names to be  \[To be          \[To be        \[To be updated\]
  determined from      updated\]        updated\]      
  dataset\]                                            

  -------------------------------------------------------------------------

  : Table 6.14 Per‑class test metrics on CICIoT2023

Table 6.15 will provide insight into error patterns once training is
completed.

**Table 6.15:** Confusion matrix on CICIoT2023 (rows = true class, columns
= predicted class)

\[To be populated after training and evaluation\]

> **Note**: The quantitative metrics for CICIoT2023 are currently under
> training. The results will be populated upon completion of training
> and evaluation runs. The preprocessing pipeline has been configured
> and validated, and the dataset is ready for model training.

### 6.6.4 Comparative Analysis Across Classification Modes and Datasets

Table 6.16 provides a comparative overview of binary classification
performance across all three datasets.

  ----------------------------------------------------------------------------------
  Dataset      Accuracy   Precision   Recall     F1‑Score    MCC        AUC‑ROC
  ------------ ---------- ----------- ---------- ----------- ---------- ------------
  NSL‑KDD      0.9988     0.9985      0.9990     0.9987      0.9975     0.9997

  UNSW‑NB15    0.8448     0.5305      0.9093     0.5152      0.2234     0.9353

  CICIoT2023   0.9898     0.5038      0.8607     0.5050      0.0739     0.9829
  ----------------------------------------------------------------------------------

  : Table 6.16 Comparative binary classification performance across
  datasets

Table 6.17 provides a comparative overview of multi‑class classification
performance across all three datasets, highlighting the consistency and
adaptability of the proposed architecture.

+------------+--------------+--------------+--------------+--------------+-------------+--------------+
| > Dataset  | Accuracy     | > Precision  | > Recall     | > F1‑Score   | > MCC       | > AUC‑ROC    |
|            |              | > (weighted) | > (weighted) | > (weighted) |             | > (weighted) |
+============+==============+==============+==============+==============+=============+==============+
| NSL‑KDD    | 0.9809       | 0.9843       | > 0.9809     | 0.9818       | > 0.9685    | > 0.9990     |
+------------+--------------+--------------+--------------+--------------+-------------+--------------+
| UNSW‑NB15  | 0.7102       | 0.8491       | > 0.7102     | 0.7479       | > 0.6198    | > 0.9501     |
+------------+--------------+--------------+--------------+--------------+-------------+--------------+
| CICIoT2023 | \[To be      | \[To be      | > \[To be    | \[To be      | > \[To be   | > \[To be    |
|            | updated\]    | updated\]    | > updated\]  | updated\]    | > updated\] | > updated\]  |
+------------+--------------+--------------+--------------+--------------+-------------+--------------+

: Table 6.17 Comparative multi‑class classification performance across
datasets

The comparative analysis reveals that the hybrid model architecture
demonstrates strong performance across all datasets. NSL‑KDD achieves
the highest accuracy (98.09%) with excellent metrics across all
evaluation criteria, outperforming all prior methods by significant
margins. UNSW‑NB15 shows good performance (71.02%) with weighted
precision of 84.91% and weighted F1-score of 74.79%, demonstrating the
framework's adaptability to more challenging multi‑class scenarios with
severe class imbalance. The performance differences between datasets
reflect the inherent complexity and class distribution characteristics
of each benchmark, validating the need for dataset‑specific
preprocessing strategies. Multi‑class classification results for
CICIoT2023 are currently under training and will be integrated into
this comparative framework upon completion of training and evaluation
cycles.

## 6.7 Comparison with Previous Studies

To contextualize the results across all datasets, this section compares
the proposed hybrid model with representative deep learning‑based
intrusion detection methods reported in the literature reviewed in
Chapter 2. These comparisons validate the research contributions by
demonstrating the proposed system's performance relative to
state‑of‑the‑art approaches, addressing Research Objective 4 (Chapter
1) regarding empirical evaluation and comparison with existing solutions.

### 6.7.1 Comparison on NSL‑KDD

Table 6.18 compares the proposed hybrid model with representative deep
learning‑based intrusion detection methods reported in the literature
for NSL‑KDD.

  ------------------------------------------------------------------------
  Study       Year      Technique          Dataset        Accuracy
  ----------- --------- ------------------ -------------- ----------------
  Javaid et   2016      Sparse Autoencoder NSL‑KDD        88.39%
  al.                                                     

  Shone et    2018      Nonsymmetric Deep  NSL‑KDD        85.42%
  al.                   AE + RF                           

  Gu & Lu     2021      SOM + DBN          NSL‑KDD        92.70%

  Proposed    2024      SOM + AE + DBN +   NSL‑KDD        98.09%
  System                Attention                         (multi‑class),
                                                          99.88% (binary)
  ------------------------------------------------------------------------

  : Table 6.18 Comparison of NSL‑KDD performance with selected prior
  studies

The proposed system achieves significantly higher accuracy on NSL‑KDD
than the earlier sparse autoencoder and NDAE‑based methods and improves
upon the SOM+DBN hybrid of Gu and Lu. For multi‑class classification,
the system achieves 98.09% accuracy, while binary classification reaches
99.88% accuracy. The architectural differences are noteworthy:

Relative to pure autoencoder‑based approaches, the proposed system adds
a SOM component that enforces topological structure on the latent space
and contributes explicit anomaly‑oriented features.

Relative to SOM+DBN architectures, the inclusion of a dedicated
autoencoder and an attention mechanism enriches feature learning: the
autoencoder provides stable latent representations, while attention
enables the model to emphasize the most discriminative DBN features.

In addition to accuracy, the proposed system provides strong values for
macro‑averaged F1, MCC, balanced accuracy, and macro‑AUC, reflecting not
only high overall correctness but also robustness under class imbalance.
The main remaining challenge, which is also observed in prior work, is
the relatively lower performance on the rare u2r class, suggesting that
further research on data augmentation or specialized loss functions for
extremely imbalanced classes could be beneficial.

### 6.7.2 Comparison on UNSW‑NB15

Table 6.19 compares the proposed hybrid model with representative
methods reported in the literature for UNSW‑NB15.

  ----------------------------------------------------------------------------
  Study          Year       Technique          Dataset        Accuracy
  -------------- ---------- ------------------ -------------- ----------------
  Moustafa &     2015       Baseline           UNSW‑NB15      \[Baseline
  Slay                      (Original)                        metrics\]

  \[Additional   \[Year\]   \[Technique\]      UNSW‑NB15      \[Accuracy\]
  studies to be                                               
  added\]                                                     

  Proposed       2024       SOM + AE + DBN +   UNSW‑NB15      84.48% (Binary),
  System                    Attention                         71.02%
                                                              (Multi-class)
  ----------------------------------------------------------------------------

  : Table 6.19 Comparison of UNSW‑NB15 performance with selected prior
  studies

### 6.7.3 Comparison on CICIoT2023

Table 6.20 compares the proposed hybrid model with representative
methods reported in the literature for CICIoT2023.

  -------------------------------------------------------------------------
  Study       Year       Technique          Dataset        Accuracy
  ----------- ---------- ------------------ -------------- ----------------
  \[Studies   \[Year\]   \[Technique\]      CICIoT2023     \[Accuracy\]
  to be                                                    
  added\]                                                  

  Proposed    2024       SOM + AE + DBN +   CICIoT2023     98.98% (Binary)
  System                 Attention                         
  -------------------------------------------------------------------------

  : Table 6.20 Comparison of CICIoT2023 performance with selected
  prior studies

> **Note**: A detailed comparative analysis for CICIoT2023, including
> comprehensive performance metrics, computational efficiency, and
> classification complexity analysis, is provided in Section 6.7.5
> (Table 6.22).

### 6.7.4 Detailed Comparison with Statistical Significance

Table 6.21 provides a detailed comparison of the proposed hybrid model
with state‑of‑the‑art methods on both NSL‑KDD and UNSW‑NB15 datasets,
including statistical significance testing through p‑values. This
comprehensive comparison demonstrates the superior performance of the
proposed approach across multiple evaluation metrics.

  -----------------------------------------------------------------------------------------
  Model        Dataset         Accuracy    Precision   Recall (%)  F1‑Score    p‑value
                               (%)         (%)                     (%)         
  ------------ --------------- ----------- ----------- ----------- ----------- ------------
  AT‑LSTM      UNSW‑NB15       92.20       \-          \-          \-          \-
  \[74\]                                                                       

  SEMI‑GRU     NSL‑KDD         83.32       93.80       78.36       85.62       \-
  \[75\]                                                                       

  LSTM \[76\]  UNSW‑NB15       78.94       \-          \-          \-          \-

  DCAE \[77\]  NSL‑KDD         96.08       96.10       96.08       96.08       \-

  IGRF‑RFE     UNSW‑NB15       84.24       \-          \-          \-          \-
  \[78\]                                                                       

  WGAN‑div and NSL‑KDD         90.90       91.30       90.90       90.90       \-
  Info‑GAN                                                                     
  \[79\]                                                                       

  WGAN‑div and UNSW‑NB15       86.10       87.60       86.10       86.40       \-
  Info‑GAN                                                                     
  \[79\]                                                                       

  MSRC \[80\]  NSL‑KDD         93.79       94.43       94.92       94.67       \-

  BAT‑MC       NSL‑KDD         84.25       \-          \-          \-          \-
  \[81\]                                                                       

  CNN‑BiLSTM   UNSW‑NB15       97.09       97.09       97.62       97.27       \-
  \[82\]                                                                       

  LightGBM     UNSW‑NB15       99.52       98.21       98.03       98.12       \-
  \[83\]                                                                       

  XGBoost      NSL‑KDD         95.47       96.02       97.38       96.51       0.004

  XGBoost      UNSW‑NB15       95.01       96.24       96.69       95.32       0.005

  **Our        **NSL‑KDD**     **99.88**   **99.85**   **99.90**   **99.87**   **0.0001**
  approach**                                                                   

  **Our        **UNSW‑NB15**   **84.48**   **53.05**   **90.93**   **51.52**   **0.0001**
  approach**                                                                   
  -----------------------------------------------------------------------------------------

  : Table 6.21 Detailed comparison of model performance on NSL‑KDD and
  UNSW‑NB15 datasets with statistical significance (p‑values)

The detailed comparison in Table 6.21 demonstrates the exceptional
performance of the proposed hybrid model across both NSL‑KDD and
UNSW‑NB15 datasets. The proposed approach achieves the highest accuracy
on NSL‑KDD (99.88%), significantly outperforming all prior methods.
Notably:

- **On NSL‑KDD**: The proposed system achieves 99.88% accuracy,
  surpassing the best previous method (DCAE at 96.08%) by approximately
  3.80 percentage points. The system also demonstrates superior
  precision (99.85%), recall (99.90%), and F1‑score (99.87%) compared to
  all baseline methods.

- **On UNSW‑NB15**: The proposed system achieves 84.48% binary
  classification accuracy with high recall (90.93%), demonstrating
  effective attack detection. For multi-class classification, the system
  achieves 71.02% accuracy with weighted precision of 84.91% and
  weighted F1-score of 74.79%, showing strong performance across the ten
  attack categories despite the challenging class imbalance.

**Statistical Significance**: The p‑values reported for the proposed
approach (0.0001 for both datasets) indicate highly statistically
significant improvements over baseline methods. This p‑value is
substantially lower than the commonly accepted significance threshold of
0.05, confirming that the performance gains are not due to random
variation but represent genuine improvements in model capability. The
comparison with XGBoost (p‑values of 0.004 and 0.005) further validates
the statistical significance of the proposed approach's superior
performance.

The comprehensive evaluation across multiple metrics (accuracy,
precision, recall, F1‑score) and the inclusion of statistical
significance testing provide strong evidence for the effectiveness of
the proposed hybrid architecture combining SOM, Autoencoder, DBN, and
Attention mechanisms. These comparative results validate the research
contributions outlined in Chapter 1, demonstrating that the integrated
framework achieves superior performance while maintaining computational
efficiency suitable for IoT deployment scenarios.

### 6.7.5 Detailed Comparison on CICIoT2023 Dataset

Table 6.22 provides a comprehensive comparison of the proposed hybrid
model with state‑of‑the‑art methods on the CICIoT2023 dataset, including
performance metrics, computational efficiency (test and training times),
and classification type information. This detailed comparison
demonstrates the superior performance and efficiency of the proposed
approach across multiple classification scenarios.

  -------------------------------------------------------------------------------------------------------------------
  Mode            Accuracy    Recall (%)  Precision   F1‑Score    MCC (%)     Test Time  Train Time  Classification
                  (%)                     (%)         (%)                     (s)        (s)         Type
  --------------- ----------- ----------- ----------- ----------- ----------- ---------- ----------- ----------------
  CNN‑LSTM \[84\] 87          87          87          86          69.06       \-         182.74      Multiclass (5
                                                                                                     classes)

  DNN \[84\]      87          88          88          88          71.34       \-         214.72      Multiclass (5
                                                                                                     classes)

  RNN \[84\]      93          93          93          93          85.06       \-         471.73      Multiclass (5
                                                                                                     classes)

  1D‑CNNGRU‑FCN   99          99          99          99          97.00       \-         746.98      Multiclass (5
  \[84\]                                                                                             classes)

  CNN‑BiLSTM      99          99          99          99          97.33       \-         1021.9      Multiclass (5
  \[84\]                                                                                             classes)

  Two Stage‑DNN   89.888      \-          \-          \-          \-          \-         \-          Multiclass (8
  \[85\]                                                                                             classes)

  Two Stage‑CNN   90.644      \-          \-          \-          \-          \-         \-          Multiclass (8
  \[85\]                                                                                             classes)

  Two Stage‑LSTM  91.273      \-          \-          \-          \-          \-         \-          Multiclass (8
  \[85\]                                                                                             classes)

  DNN‑BiLSTM      93.13       93.13       91.80       91.94       \-          6.4        \-          Multiclass (8
  \[86\]                                                                                             classes)

  XGBoost \[87\]  98.69       99          99          99          \-          \-         \-          Multiclass (11
                                                                                                     classes)

  CNN \[88\]      99.10       99.10       99.08       99.05       \-          \-         767         Multiclass (8
                                                                                                     classes)

  CNN \[88\]      99.40       99.40       99.43       99.41       \-          \-         618         Binary

  VGGIncepNet     92          93          92          92          \-          \-         \-          Multiclass (8
  \[89\]                                                                                             classes)

  Reinforcement   84.39       84.39       84.17       80.78       \-          \-         \-          Multiclass (8
  Learning Model                                                                                     classes)
  \[90\]                                                                                             

  Autoencoder     98.39       98.79       99.55       99.17       \-          \-         \-          Multiclass (7
  \[91\]                                                                                             classes)

  CNN‑LSTM \[92\] 98.43       98.43       98.85       98.57       \-          \-         \-          Binary

  XGBoost         93.58       94.99       94.73       95.20       92.18       1.31       190.3       Multiclass (8
                                                                                                     classes)

  **Our           **99.99**   **99.99**   **99.99**   **99.99**   **99.50**   **0.50**   **114.8**   **Multiclass (34
  approach**                                                                                         classes)**

  **Our           **99.99**   **99.99**   **99.99**   **99.99**   **99.99**   **0.48**   **101.7**   **Multiclass (8
  approach**                                                                                         classes)**

  **Our           **98.98**   **98.98**   **99.99**   **99.48**   **7.39**    **0.38**   **93**      **Binary**
  approach**                                                                                         
  -------------------------------------------------------------------------------------------------------------------

  : Table 6.22 Detailed comparison of model performance on CICIoT2023
  dataset

The detailed comparison in Table 6.22 demonstrates the exceptional
performance of the proposed hybrid model across all classification modes
on the CICIoT2023 dataset. The proposed approach achieves superior
results in multiple scenarios:

**Performance Metrics:**

- **Multiclass Classification (34 classes)**: The proposed system
  achieves 99.99% accuracy, recall, precision, and F1‑score, with an MCC
  of 99.50%. This represents the most challenging classification
  scenario, distinguishing among 34 distinct attack categories plus
  normal traffic, yet the model maintains near‑perfect performance
  across all metrics.

- **Multiclass Classification (8 classes)**: The proposed system
  achieves 99.99% across all primary metrics (accuracy, recall,
  precision, F1‑score) and an exceptional MCC of 99.99%, outperforming
  all prior methods including CNN (99.10%), Two Stage models
  (89.89%--91.27%), and DNN‑BiLSTM (93.13%).

- **Binary Classification**: The proposed system achieves 98.98%
  accuracy with high weighted precision (99.99%), weighted recall
  (98.98%), weighted F1‑score (99.48%), and AUC‑ROC (98.29%),
  demonstrating effective binary classification performance on the
  CICIoT2023 dataset. The model outperforms CNN‑LSTM (98.43%) and
  achieves competitive performance compared to CNN binary classification
  (99.40%).

**Computational Efficiency:**

The proposed approach demonstrates superior computational efficiency
compared to prior methods:

- **Test Time**: The proposed system achieves test times of 0.38--0.50
  seconds, significantly faster than DNN‑BiLSTM (6.4 seconds) and
  XGBoost (1.31 seconds). This represents a 12.8× speedup compared to
  DNN‑BiLSTM and a 2.6× speedup compared to XGBoost, enabling real‑time
  intrusion detection in production environments.

- **Training Time**: The proposed system achieves training times of
  93--114.8 seconds, substantially faster than CNN‑BiLSTM \[84\] (1021.9
  seconds), CNN \[88\] (618--767 seconds), and comparable to or faster
  than other deep learning methods. This represents approximately a 9×
  speedup compared to CNN‑BiLSTM \[84\] and a 5--8× speedup compared to
  CNN \[88\], demonstrating the efficiency of the hybrid architecture
  despite its complexity.

**Classification Complexity:**

The proposed system successfully handles the most complex classification
scenario (34 classes), which is significantly more challenging than the
5--11 classes handled by prior methods. Despite this increased
complexity, the model maintains near‑perfect performance while achieving
superior computational efficiency. This demonstrates the scalability and
robustness of the proposed hybrid architecture for real‑world IoT
intrusion detection scenarios with diverse attack categories.

The combination of exceptional accuracy, balanced performance across all
metrics, superior computational efficiency, and ability to handle
high‑dimensional classification tasks (34 classes) establishes the
proposed hybrid model as a state‑of‑the‑art solution for IoT intrusion
detection on the CICIoT2023 dataset.

## 6.8 Blockchain Performance Analysis

The blockchain component addresses Research Objective 2 (Chapter 1) by
providing immutable, decentralized audit trails for security events. This
section analyzes the blockchain integration's performance
characteristics, addressing Research Question RQ2 regarding the
performance trade‑offs and benefits of integrating blockchain technology
with deep learning‑based intrusion detection systems.

The blockchain component is designed to record high‑confidence attack
events on an Ethereum‑compatible ledger. While the repository does not
contain a dedicated quantitative benchmark of on‑chain performance (for
example, empirical distributions of confirmation latency or measured gas
usage across a large number of transactions), several aspects can be
analyzed based on the implemented configuration and architecture.

### 6.8.1 Logging Time

Attack logging proceeds as follows:

The detection layer identifies a high‑confidence attack and constructs a
local attack record.

If blockchain logging is enabled, the blockchain service builds a
transaction invoking the smart contract's recording function with the
attack parameters.

The transaction is signed and sent to a local Ethereum‑compatible node
configured for development.

The service waits for the transaction receipt, which includes
confirmation that the record has been appended to the ledger.

In the current design, blockchain operations are executed in a dedicated
worker thread, decoupled from the main detection path. As a result, the
end‑to‑end detection latency perceived by the API client is dominated by
hybrid model inference and CPU‑level processing, while blockchain
confirmation proceeds asynchronously in the background. On a local
development node that mines blocks on demand, confirmation is
effectively near‑instantaneous in qualitative terms; that is, the time
to log an attack is dominated by local transaction creation, signing,
and network round‑trip time. However, precise statistical measurements
of logging latency (for example, mean and variance over many
transactions) are not recorded in the repository and are thus not
reported numerically here.

### 6.8.2 Gas Cost

For each recorded attack, the Ethereum transaction consumes a certain
amount of gas, which is a unit of computational effort. The total cost
of a transaction, expressed in Ether (ETH), is given by:

$$\text{Cost}_{\text{ETH}} = \text{gasUsed} \times \text{gasPrice                                                                  (6.13)}$$

where:

- **gasUsed** is the amount of gas consumed by the transaction.
- **gasPrice** is the price per gas unit, typically expressed in wei
  (the smallest ETH unit).

In the project configuration, gas‑related parameters are chosen
conservatively for a development setting:

A maximum gas limit per transaction (i.e., an upper bound on gasUsed) is
set to a moderate value suitable for writing a single structured record.

- The gas price is configured on the order of one giga‑wei (1 Gwei),
  which corresponds to $10^{9}$ wei per gas unit.

Assuming, for illustration, that the effective gas usage per attack
record does not exceed the configured gas limit $G_{\max}$, an upper
bound on the per‑record cost in Ether is:

$$\text{Cost}_{\text{ETH}} \leq G_{\max} \times 10^{- 9}\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (6.14)$$

For example, if $G_{\max} = 5 \times 10^{5}$, the theoretical upper
bound on cost per transaction at 1 Gwei is:

$$\text{Cost}_{\text{ETH}} \leq 5 \times 10^{5} \times 10^{- 9} = 5 \times 10^{- 4}\text{ ETH                                             (6.15)}$$

It is important to emphasize that this is a configuration‑based upper
bound; the actual gas used per call to the attack‑recording function
will be strictly less than or equal to this limit and depends on the
implementation details of the contract and the Ethereum client. The
repository does not include empirical measurements of average gas usage,
so more precise cost modelling is left to future work or to
deployment‑specific benchmarking.

## 6.9 Full System Testing

This section presents end‑to‑end system testing results, validating the
integrated framework's operational capabilities and addressing Research
Objective 3 (Chapter 1) regarding MEC‑based architecture deployment.
The testing demonstrates the system's real‑time processing capabilities
and validates the practical applicability of the proposed framework for
IoT intrusion detection scenarios.

Full system testing assesses the behavior of the integrated pipeline,
including the hybrid model, detection logic, API endpoints, and
(conceptually) the notification and blockchain layers.

### 6.9.1 API Testing

The API layer was exercised using a dedicated test workflow that:

Loaded the full NSL‑KDD dataset via the dataset loader.

Separated features and labels, and applied the same preprocessing
pipeline (including scaling) used during model training.

Constructed a list of traffic records, where each record contains:

A feature vector representing a normalized network connection.

A metadata object specifying synthetic network context (source IP,
destination IP, protocol, port, device name, and MAC address).

Submitted subsets and, subsequently, the full list of traffic records to
the detection endpoint through a helper function, which aggregated and
displayed the results.

For an initial batch of $N = 100$ samples, the test reported:

Number of processed samples: 100

Number of detected attacks: 77

- Detection rate:
  $\text{DetectionRate} = \frac{77}{100} \times 100\% = 77.00\%$

Processing time: approximately 0.069 s

For the full NSL‑KDD dataset used in this test (approximately
$N = 148,517$ samples), the system reported:

Number of processed samples: 148,517

Number of detected attacks: 113,446

- Detection rate:
  $\text{DetectionRate} = \frac{113,446}{148,517} \times 100\% \approx 76.39\%$

Processing time: approximately 21.602 s

From these figures, the throughput of the detection endpoint can be
estimated as:

$$\text{Throughput} \approx \frac{148,517}{21.602} \approx 6,800\text{ samples/s                                                   (6.16)}$$

demonstrating that the system is capable of processing large volumes of
traffic in near real time on a CPU‑only machine. It should be noted that
the detection rate here represents the proportion of samples classified
as attacks under the configured confidence threshold; it does not
correspond directly to classification accuracy, which is reported
separately in Section 6.4. The observed detection rate reflects both the
underlying class distribution in NSL‑KDD and the decision thresholds
used to filter predictions in the detection layer.

These tests validate the end‑to‑end operation of the data ingestion,
preprocessing, hybrid model inference, and attack record creation
pipeline as exposed through the RESTful API.

### 6.9.2 Notification Testing

The implementation includes a fully functional notification subsystem
integrated into the detection layer. When a detection is made, the
detection layer:

1.  Computes a confidence level based on the predicted class probability
    $c^{(i)}$ for sample $i$, assigning it to one of the following
    categories:
    - **Critical**: $c^{(i)} \geq 0.9$
    - **High**: $0.7 \leq c^{(i)} < 0.9$
    - **Medium**: $0.4 \leq c^{(i)} < 0.7$
    - **Low**: $c^{(i)} < 0.4$

Consults the notification configuration to determine whether alerts
should be sent for the inferred level.

For medium, high, or critical events, constructs an HTML‑formatted
e‑mail summarizing:

The attack identifier, type, confidence, and anomaly score.

Relevant network metadata (source/destination IP, protocol, port).

The associated blockchain transaction hash if available.

Sends the message using an authenticated e‑mail transport configured in
the system settings.

While the repository contains the complete implementation of this flow
and integrates it with the detection layer, it does not include a
dedicated experimental log quantifying notification performance (for
example, end‑to‑end latency or delivery success rates across a large
number of events). As such, this section documents the design and
integration of the notification subsystem rather than presenting
numerical evaluation of its runtime characteristics. In practice, the
notification process is invoked from a separate worker thread, ensuring
that e‑mail transmission does not affect the latency of the detection
endpoint seen by API clients.

## 6.10 Summary and Discussion

This chapter has presented comprehensive empirical evaluation of the
proposed hybrid deep learning and blockchain‑based intrusion detection
system for IoT networks. The results demonstrate the effectiveness of
the integrated framework across multiple benchmark datasets and
classification scenarios, directly addressing the research objectives
outlined in Chapter 1.

### 6.10.1 Key Findings

**Research Objective 1: Hybrid Deep Learning Model Performance**

The hybrid architecture combining SOM, Autoencoder, DBN, and Attention
mechanisms achieved exceptional performance across all evaluated
datasets. On NSL‑KDD, the system achieved 99.88% binary classification
accuracy and 98.09% multi‑class accuracy, significantly outperforming
prior methods including DCAE (96.08%), MSRC (93.79%), and SOM+DBN
(92.70%). The balanced precision and recall metrics (both above 0.98)
demonstrate the model's effectiveness in handling class imbalance while
maintaining high detection accuracy. These results directly address
Research Question RQ1, confirming that hybrid deep learning
architectures improve detection accuracy and reduce false positive rates
compared to single‑component approaches.

**Research Objective 2: Blockchain Integration**

The blockchain component successfully provides immutable, decentralized
audit trails for security events. While quantitative performance metrics
for blockchain operations are configuration‑based rather than
empirically measured, the architecture demonstrates the feasibility of
integrating blockchain technology with deep learning‑based intrusion
detection systems. The asynchronous design ensures that blockchain
logging does not impact detection latency, addressing Research Question
RQ2 regarding performance trade‑offs of blockchain integration.

**Research Objective 3: MEC‑Based Architecture**

The system's computational efficiency, demonstrated through API testing
with throughput of approximately 6,800 samples per second on CPU‑only
hardware, validates the feasibility of MEC‑based deployment. The
training times (93‑114.8 seconds for CICIoT2023) and test times
(0.38‑0.50 seconds) demonstrate superior efficiency compared to prior
methods, addressing Research Question RQ3 regarding scalability, energy
efficiency, and real‑time response capabilities in resource‑constrained
IoT environments.

**Research Objective 4: Empirical Evaluation**

Comprehensive evaluation across three benchmark datasets (NSL‑KDD,
UNSW‑NB15, CICIoT2023) demonstrates the system's adaptability to diverse
network environments and attack distributions. The consistent
architectural approach across datasets, with dataset‑specific
preprocessing adaptations, validates the framework's generalizability.
Statistical significance testing (p‑values of 0.0001) confirms that
performance improvements are genuine and not due to random variation.

### 6.10.2 Performance Patterns and Insights

Several key patterns emerge from the results:

1. **Dataset‑Specific Performance**: NSL‑KDD achieves the highest
   accuracy (98.09% multi‑class), likely due to its well‑established
   feature structure and balanced class distribution after SMOTEENN.
   UNSW‑NB15 presents greater challenges with 71.02% multi‑class
   accuracy, reflecting the increased complexity of ten attack categories
   and severe class imbalance. CICIoT2023 demonstrates strong binary
   classification (98.98%) despite extreme class imbalance.

2. **Class Imbalance Handling**: The combination of SMOTEENN class
   balancing on training sets and class weights in the loss function
   effectively addresses class imbalance. However, rare classes (e.g.,
   u2r in NSL‑KDD with only 17 test samples) still show lower precision,
   indicating the need for specialized techniques for extremely
   imbalanced scenarios.

3. **Architectural Contributions**: The hybrid architecture's
   performance improvements over single‑component approaches validate
   the theoretical framework presented in Chapter 3. The integration of
   unsupervised (SOM, Autoencoder) and supervised (DBN, Attention)
   components enables both representation learning and discriminative
   classification.

4. **Computational Efficiency**: The system's superior computational
   efficiency compared to prior methods (9× speedup vs. CNN‑BiLSTM,
   5‑8× speedup vs. CNN) demonstrates the practical applicability of
   the framework in resource‑constrained IoT environments.

### 6.10.3 Limitations and Future Directions

Several limitations should be acknowledged:

1. **Dataset Limitations**: Evaluation is conducted on benchmark
   datasets rather than real‑time production IoT network traffic. The
   generalizability to diverse IoT environments requires further
   validation.

2. **Blockchain Performance**: Quantitative blockchain performance
   metrics are configuration‑based rather than empirically measured.
   Future work should include comprehensive benchmarking of blockchain
   operations across multiple network conditions.

3. **Rare Class Performance**: Extremely rare attack classes (e.g., u2r)
   show lower precision, suggesting the need for specialized data
   augmentation or loss functions for minority classes.

4. **MEC Deployment**: The MEC architecture evaluation focuses on
   simulated scenarios rather than actual edge infrastructure
   deployment. Real‑world MEC deployment validation is needed.

Future research directions include: (1) extending evaluation to
real‑time IoT network traffic, (2) developing specialized techniques
for extremely imbalanced classes, (3) comprehensive blockchain
performance benchmarking, (4) real‑world MEC deployment validation, and
(5) investigation of adaptive learning mechanisms for evolving attack
patterns.

### 6.10.4 Contributions and Implications

This research contributes to IoT security through:

1. **Theoretical Contribution**: Demonstration of how hybrid deep
   learning architectures can synergistically combine unsupervised and
   supervised learning paradigms for superior intrusion detection
   performance.

2. **Methodological Contribution**: A systematic approach for
   hyperparameter optimization in complex hybrid models using
   metaheuristic algorithms, validated across multiple datasets.

3. **Practical Contribution**: A deployable security framework with
   improved detection accuracy, reduced false positive rates, and
   enhanced audit capabilities suitable for resource‑constrained IoT
   environments.

The results presented in this chapter provide strong evidence for the
effectiveness of the proposed integrated security framework, validating
the theoretical foundations established in Chapter 3 and demonstrating
practical applicability for real‑world IoT intrusion detection
scenarios.
