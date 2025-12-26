# Chapter 3 Theoretical Framework

## 3.1 Introduction

This chapter presents the theoretical foundations underlying the
proposed hybrid deep learning framework for intrusion detection in
Internet of Things (IoT) networks. The framework integrates six core
components—self-organizing maps (SOMs), autoencoders (AEs), deep belief
networks (DBNs), attention mechanisms, particle swarm optimization (PSO),
and blockchain technology—into a unified theoretical architecture. Each
component addresses specific theoretical challenges inherent in IoT
intrusion detection: high-dimensional feature spaces, class imbalance,
temporal dynamics, and the need for tamper-resistant audit trails.

The theoretical selection of these components is justified as follows.
**Autoencoders** provide dimensionality reduction and noise reduction,
theoretically enabling efficient feature extraction from high-dimensional
IoT traffic data. **Self-Organizing Maps** leverage unsupervised
learning to preserve topological relationships in the feature space,
theoretically facilitating anomaly detection through clustering without
requiring labeled attack patterns. **Deep Belief Networks** employ
hierarchical probabilistic learning to capture complex dependencies
across network traffic layers, theoretically enabling robust
classification of attack types. **Attention mechanisms** theoretically
enhance discriminative power by selectively emphasizing features most
indicative of specific attack behaviors. **Particle Swarm Optimization**
theoretically addresses the multi-objective hyperparameter optimization
problem across the hybrid components, handling non-convex search spaces
effectively. **Blockchain technology** provides theoretical guarantees
of immutability and decentralization, addressing the single point of
failure inherent in traditional centralized logging architectures.

The theoretical integration follows a sequential pipeline: raw input
data undergoes dimensionality reduction via autoencoders, producing
compressed latent representations. These representations are then
subjected to topological clustering through SOMs, which preserve spatial
relationships while identifying distinct traffic patterns. The clustered
features are refined by attention mechanisms that emphasize
discriminative dimensions, and subsequently processed by DBNs for
hierarchical classification. This theoretical flow addresses the
fundamental challenge of learning robust representations from
high-dimensional, imbalanced IoT traffic data while maintaining
computational efficiency. The blockchain component operates as a
theoretical audit layer, ensuring cryptographic immutability of
high-confidence detection records.

The following sections detail the theoretical foundations of each
component and their roles within the unified framework.

## 3.2 Self-Organizing Maps (SOMs)

Self-Organizing Maps (SOMs) are unsupervised neural networks
that transform high-dimensional data into lower-dimensional
representations while preserving topological relationships \[58\]. This
theoretical property makes SOMs particularly suitable for IoT intrusion
detection, where preserving spatial relationships in network traffic
patterns enables effective anomaly detection through unsupervised
clustering without requiring labeled attack data.

**Role:** In the hybrid framework, SOMs operate on the compressed latent
representations produced by autoencoders, performing topological
clustering that groups similar traffic patterns while preserving their
spatial relationships. This theoretically facilitates subsequent
attention-based feature selection and hierarchical classification by DBNs.

### 3.2.1 Training Process

For each input vector $x(t)$, identify the Best Matching Unit (BMU) as
follows:

$$BMU = arg\min_{i} \parallel x(t) - w_{i}(t) \parallel \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (3.1)$$

Update the weights of the BMU and its neighbors using:

$$w_{i}(t + 1) = w_{i}(t) + \eta(t) \cdot h_{i,BMU}(t) \cdot \left( x(t) - w_{i}(t) \right)\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (3.2)$$

Where $h_{i,BMU}(t)$ is the neighborhood function:

$$h_{i,BMU}(t) = exp\left( - \frac{\parallel x(t) - w_{i}(t) \parallel^{2}}{2\sigma^{2}(t)} \right)\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (3.3)$$

The learning rate $\eta(t)$ and neighborhood width $\sigma(t)$ decay
over time:

$$\eta(t) = \eta_{0} \cdot exp\left( - \frac{t}{\tau_{\eta}} \right)\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (3.4)$$

$$\sigma(t) = \sigma_{0} \cdot exp\left( - \frac{t}{\tau_{\sigma}} \right)\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (3.5)$$

where $\tau_{\eta}$ and $\tau_{\sigma}$ are decay parameters

![Schematic of the SOM training
process.](media/media/image1.png){width="6.0in"
height="4.652083333333334in"}

**Figure 3.1:** The iterative steps of the Self-Organizing Map (SOM)
algorithm.

## 3.3 Autoencoders {#autoencoders-1}

Autoencoders provide dimensionality reduction and feature
extraction through an encoder-decoder architecture \[65\]. The encoder maps
input data into a lower-dimensional latent space, capturing essential
features while discarding redundant information, while the decoder
reconstructs the original data to ensure key characteristics are
preserved. This theoretical process reduces noise and improves
computational efficiency for downstream tasks.

**Role:** In the hybrid framework, autoencoders serve as the first
processing stage, learning compressed representations of high-dimensional
IoT traffic data. Theoretically, this dimensionality reduction enables
subsequent components (SOM, attention, DBN) to operate more efficiently
on lower-dimensional feature spaces while preserving discriminative
information. The autoencoder's latent representations are passed to the
SOM component for topological clustering, establishing the theoretical
foundation for the hierarchical feature learning pipeline.

### 3.3.1 Encoder and Decoder

The encoder function is:

$$z = f_{\text{enc}}\left( x;\theta_{\text{enc}} \right)\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (3.6)$$

The decoder function is:

$$\widehat{x} = f_{\text{dec}}\left( z;\theta_{\text{dec}} \right)\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (3.7)$$

Where $\theta_{\text{enc}}$ and $\theta_{\text{dec}}$ are the parameters
of the encoder and decoder, respectively. The reconstruction loss is:

$$\mathcal{L}_{\text{rec}} = \frac{1}{N}\sum_{n = 1}^{N} \parallel x^{(n)} - {\widehat{x}}^{(n)} \parallel^{2}\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (3.8)$$


## 3.4 Deep Belief Networks (DBNs)

Deep Belief Networks (DBNs) learn hierarchical representations
of IoT traffic data through multiple stacked Restricted Boltzmann
Machines (RBMs) \[59\], as shown in Figure 3.2. This architecture
theoretically enables DBNs to capture complex patterns and dependencies
across different layers of network traffic data. The hierarchical
learning capability of DBNs is theoretically well-suited for IoT
intrusion detection, where attack patterns manifest at multiple levels
of abstraction—from low-level network packet features to high-level
behavioral sequences. The probabilistic nature of RBMs within DBNs
theoretically incorporates uncertainty and probabilistic reasoning into
the decision-making process, enhancing robustness against noisy or
incomplete traffic data.

**Role:** In the hybrid framework, DBNs process the attention-refined
features produced by the attention mechanism. The theoretical data flow
is: Autoencoder (dimensionality reduction) → SOM (topological
clustering) → Attention (feature selection) → DBN (hierarchical
classification). By operating on attention-weighted features, DBNs
theoretically learn hierarchical representations that emphasize the most
discriminative dimensions for attack classification.

### 3.4.1 Restricted Boltzmann Machines (RBMs)

RBMs are the building blocks of DBNs, defined by an energy
function $E(\mathbf{x},\mathbf{h})$ and joint probability distribution
$P(\mathbf{x},\mathbf{h}) = \frac{1}{Z}\exp(-E(\mathbf{x},\mathbf{h}))$
where $Z$ is the partition function \[59\]. The learning algorithm uses
Contrastive Divergence to approximate gradients:

$$\nabla_{\theta}\mathcal{L =}\mathbb{E}_{\text{data}}\left\lbrack \mathbf{x}\mathbf{h}^{T} \right\rbrack - \mathbb{E}_{\text{model}}\left\lbrack \mathbf{x}\mathbf{h}^{T} \right\rbrack\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (3.9)$$

where $\mathbb{E}_{\text{data}}$ and $\mathbb{E}_{\text{model}}$ denote
expectations with respect to the data and model distributions,
respectively.

### 3.4.2 Training DBNs

To train DBNs, each RBM is trained layer by layer, with the top RBM
trained using features extracted by previous layers. The overall
objective function for fine-tuning the DBN is:

$$\mathcal{L}(\theta) = \sum_{n = 1}^{N}\log P\left( \mathbf{x}^{(n)};\theta \right)\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (3.10)$$

where $\theta$ includes all parameters of the DBN.

![Topology diagram of the DBN
network](media/media/image2.png){width="6.0in"
height="2.9506944444444443in"}

**Figure 3.2:** The hierarchical structure of a DBN composed of RBMs.

## 3.5 Attention Mechanisms {#attention-mechanisms-1}

The attention mechanism in the proposed framework follows a
**channel-style design**, inspired by squeeze-and-excitation blocks
\[66\], rather than positional self-attention. This theoretical choice is
motivated by the need to emphasize globally important feature dimensions
rather than pairwise positional interactions.

The channel-style attention mechanism operates on the **latent features**
produced by the autoencoder (the same input space as SOM). Theoretically,
it aggregates information across the feature dimension and learns scalar
weights that rescale each feature channel according to its global
importance. Specifically, the latent features are first aggregated using
global average pooling, creating a compact summary vector. This vector
passes through a bottleneck network of fully connected layers with a
reduction ratio that compresses and re-expands the dimensionality. A
sigmoidal activation yields attention coefficients in the range $[0,1]$,
one per feature dimension. These coefficients re-weight the original
latent feature vector, amplifying informative dimensions and suppressing
less relevant ones.

**Role:** By operating on the latent feature space (shared with SOM), the
attention block theoretically refines the representation before DBN
processing. This improves discriminative power by emphasizing features
most indicative of specific attack types, theoretically enhancing both
detection accuracy and interpretability. The attention-weighted features
are then passed to DBNs for hierarchical classification.

## 3.6 Hyperparameter Optimization via Particle Swarm Optimization

Particle Swarm Optimization (PSO) is theoretically selected
for hyperparameter optimization across the hybrid framework components
due to its ability to handle multi-objective optimization problems in
non-convex search spaces \[67\]. PSO theoretically enables simultaneous
optimization of hyperparameters for SOMs, DBNs, and Autoencoders,
addressing the challenge of finding optimal configurations when
interactions between component parameters create complex, non-linear
optimization landscapes.

### 3.6.1 Initialization

Initialize particles with hyperparameters for DBN, SOM, and Autoencoder.
Each particle represents a potential solution in the hyperparameter
space.

### 3.6.2 Particle Update Rules

Update the velocity ${\overrightarrow{v}}_{i}$ and position
${\overrightarrow{x}}_{i}$ of each particle:

$${\overrightarrow{v}}_{i}(t + 1) = \omega{\overrightarrow{v}}_{i}(t) + c_{1}r_{1}\left( {\overrightarrow{p}}_{i} - {\overrightarrow{x}}_{i}(t) \right) + c_{2}r_{2}\left( \overrightarrow{g} - {\overrightarrow{x}}_{i}(t) \right)\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (3.13)$$

$${\overrightarrow{x}}_{i}(t + 1) = {\overrightarrow{x}}_{i}(t) + {\overrightarrow{v}}_{i}(t + 1)\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (3.14)$$

where $\omega$ is the inertia weight, $c_{1}$ and $c_{2}$ are cognitive
and social coefficients, and $r_{1}$ and $r_{2}$ are random values.

### 3.6.3 Hyperparameter Optimization

For each particle, train the DBN, SOM, and Autoencoder using the
hyperparameters represented by the particle. Compute the composite cost function:

$$\mathcal{L}(\theta) = \alpha\mathcal{L}_{\text{rec}} + \beta\mathcal{L}_{\text{clus}} + \gamma\mathcal{L}_{\text{CE}}\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (3.11)$$

where:
- $\mathcal{L}_{\text{rec}}$ is the reconstruction loss from Autoencoders (equation 3.8), measuring the fidelity of dimensionality reduction
- $\mathcal{L}_{\text{clus}}$ is the clustering loss from SOMs, theoretically quantifying the topological preservation quality and quantization error in the SOM lattice
- $\mathcal{L}_{\text{CE}}$ is the classification loss (cross-entropy) from DBNs for multi-class intrusion detection, measuring the discrepancy between predicted and true class labels

The coefficients $\alpha$, $\beta$, and $\gamma$ balance the contributions of each component's loss, theoretically enabling joint optimization of dimensionality reduction, topological clustering, and classification accuracy.


## 3.7 Blockchain Technology

Blockchain technology serves as a **decentralized,
tamper-resistant audit layer** for the hybrid intrusion detection system
(IDS), theoretically addressing fundamental limitations of traditional
centralized logging architectures. The theoretical justification for
blockchain integration stems from three core properties: **immutability**,
**decentralization**, and **cryptographic tamper-resistance**. These
properties theoretically guarantee that high-confidence attack records
cannot be silently altered, deleted, or falsified, addressing the single
point of failure inherent in centralized systems and providing
theoretically verifiable forensic evidence for security auditing.

The theoretical necessity of blockchain versus traditional logging
architectures lies in the requirement for **non-repudiation** and
**audit trail integrity** in IoT security systems. Traditional
centralized logging creates a single point of failure where a
compromised or malicious administrator could alter or delete security
records. Blockchain's decentralized consensus mechanism theoretically
eliminates this vulnerability by requiring network-wide agreement for
any ledger modifications, making unilateral tampering computationally
infeasible under standard cryptographic assumptions.

At a high level, the theoretical data flow is: Raw Traffic →
Preprocessing → Hybrid Model → Attack Record Summary → Blockchain. The
Attack Record Summary consists of the detection timestamp $t$, attack
type, model confidence level $c$, and associated network metadata.
![](media/media/image3.png){width="5.973912948381452in"
height="3.7826082677165354in"}

**Figure 3.3:** The general flowchart of data from initial traffic to
record storage in the blockchain.

### 3.7.1 Decentralization and Single Point of Failure

In conventional logging architectures, intrusion detection
events are stored on a central server, constituting a **single point of
failure (SPOF)** and a potential locus for log tampering \[60\], \[63\].
By contrast, blockchain is **decentralized**: its ledger state is
replicated across multiple nodes participating in a consensus protocol.
Theoretically, no single administrator can silently alter the attack
registry, as any modification must be reflected consistently across the
network and would thus be detectable. This decentralized model
theoretically reduces the risk of unilateral deletion or falsification
of IDS logs, a property particularly important in collaborative or
regulated IoT environments \[64\].

### 3.7.2 Cryptographic Hashing and Hash Chaining

The immutability of blockchain is underpinned by
**cryptographic hash functions** and **hash chaining** \[60\]. A
cryptographic hash function $h( \cdot )$ satisfies key properties:
preimage resistance, second-preimage resistance, and collision
resistance. Any change to input data results in an unpredictable,
substantially different hash, ensuring strong tamper evidence.

Hash chaining creates cryptographic dependencies between blocks. Each
block $i$ is linked to its predecessor by including the predecessor's
hash $H_{i - 1}$ in its header. If $B_{i_{\text{data}}}$ denotes the
header and transaction data of block $i$, the hash is defined as:

$$H_{i} = h\left( B_{i_{\text{data}}}\, \parallel \, H_{i - 1} \right)\ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ \ (3.12)$$

where $\parallel$ denotes concatenation. This creates a dependency of
$H_{i}$ on all preceding blocks: modifying any block's content changes
its hash, invalidating all subsequent block hashes. To alter a recorded
attack event, an adversary would need to recompute hashes of a
contiguous suffix and persuade the network to adopt the modified
version—computationally prohibitive under standard security assumptions
\[3\], \[4\]. This mechanism theoretically guarantees that once a
high-confidence detection is recorded, its **existence, timestamp, and
core attributes** become cryptographically anchored.


## 3.8 Theoretical Framework Synthesis

This section synthesizes the theoretical foundations presented
above, explaining how the six core components integrate into a unified
framework and why this specific hybrid combination is theoretically
sound for IoT intrusion detection.

### 3.8.1 Conceptual Framework and Data Flow

The theoretical data flow through the hybrid framework follows a
sequential pipeline: **Raw Input → Autoencoder (dimensionality
reduction) → SOM (topological clustering) → Attention (feature
selection) → DBN (hierarchical classification) → Output**. Each stage
addresses specific theoretical challenges inherent in IoT intrusion
detection.

The **Autoencoder** stage theoretically reduces the high-dimensional
feature space of IoT traffic data while preserving discriminative
information, addressing the curse of dimensionality. The compressed
latent representations theoretically enable more efficient processing by
subsequent components while reducing noise and redundancy.

The **SOM** stage operates on these latent features, theoretically
preserving topological relationships in the input space through
unsupervised clustering. This theoretically enables anomaly detection
without requiring labeled attack patterns, addressing the challenge of
detecting zero-day attacks in IoT environments where attack signatures
may be unknown.

The **Attention** mechanism theoretically refines the clustered features
by emphasizing globally important dimensions. This channel-style
attention theoretically improves discriminative power by suppressing
irrelevant features and amplifying those most indicative of attack
patterns, addressing the challenge of feature selection in
high-dimensional spaces.

The **DBN** stage processes attention-weighted features through
hierarchical probabilistic learning. The deep hierarchical structure
theoretically captures complex dependencies across multiple levels of
abstraction—from low-level network packet features to high-level
behavioral patterns—addressing the challenge of modeling multi-scale
attack behaviors in IoT traffic.

**Particle Swarm Optimization** theoretically optimizes hyperparameters
across all components simultaneously, addressing the challenge of
finding optimal configurations when component interactions create
non-convex optimization landscapes.

**Blockchain** operates as a theoretical audit layer, providing
cryptographic guarantees of immutability and decentralization for
high-confidence attack records, addressing the single point of failure
inherent in traditional centralized logging systems.

### 3.8.2 Theoretical Justification for Hybrid Combination

The theoretical rationale for this specific hybrid combination stems
from complementary strengths that address distinct challenges in IoT
intrusion detection:

1. **Dimensionality Reduction + Topological Preservation**: The
   Autoencoder-SOM combination theoretically addresses both the curse of
   dimensionality (through compression) and the need for unsupervised
   anomaly detection (through topological clustering), enabling detection
   of unknown attacks without labeled data.

2. **Feature Selection + Hierarchical Learning**: The Attention-DBN
   combination theoretically addresses both feature relevance (through
   attention weighting) and multi-scale pattern recognition (through
   hierarchical learning), enabling robust classification of diverse
   attack types.

3. **Multi-Objective Optimization**: PSO theoretically enables joint
   optimization of reconstruction quality, clustering performance, and
   classification accuracy, addressing the challenge of balancing
   multiple objectives in the hybrid framework.

4. **Detection + Audit Integrity**: The integration of the hybrid model
   with blockchain theoretically provides both accurate detection
   (through the ML components) and verifiable audit trails (through
   blockchain immutability), addressing both detection performance and
   forensic requirements.

This theoretical combination is superior to single-component approaches
because: (1) it addresses multiple theoretical challenges simultaneously
(dimensionality, topology, feature selection, hierarchy, optimization,
audit integrity); (2) each component theoretically complements the
others, creating synergistic effects; and (3) it theoretically enables
both supervised classification (through DBN) and unsupervised anomaly
detection (through SOM), providing comprehensive coverage of attack
detection scenarios in IoT environments.

## References

\[3\] S. Nakamoto, "Bitcoin: A Peer-to-Peer Electronic Cash System," 2008. [Online]. Available: https://bitcoin.org/bitcoin.pdf

\[4\] A. Narayanan, J. Bonneau, E. Felten, A. Miller, and S. Goldfeder, *Bitcoin and Cryptocurrency Technologies: A Comprehensive Introduction*. Princeton, NJ, USA: Princeton University Press, 2016.

\[58\] T. Kohonen, "Self-Organizing Maps," *Proceedings of the IEEE*, vol. 78, no. 9, pp. 1464--1480, Sep. 1990, doi: 10.1109/5.58325.

\[59\] G. E. Hinton, S. Osindero, and Y. W. Teh, "A Fast Learning Algorithm for Deep Belief Nets," *Neural Computation*, vol. 18, no. 7, pp. 1527--1554, Jul. 2006, doi: 10.1162/neco.2006.18.7.1527.

\[60\] S. Almarri and A. Aljughaiman, "Blockchain Technology for IoT Security and Trust: A Comprehensive SLR," *Sustainability*, vol. 16, no. 23, p. 10177, Dec. 2024, doi: 10.3390/su162310177.

\[63\] A. Abdelmaboud et al., "Blockchain for IoT Applications: Taxonomy, Platforms, Recent Advances, Challenges and Future Research Directions," *Electronics*, vol. 11, no. 4, p. 630, Feb. 2022, doi: 10.3390/electronics11040630.

\[64\] L. A. C. Ahakonye, C. I. Nwakanma, and D. S. Kim, "Tides of Blockchain in IoT Cybersecurity," *Sensors*, vol. 24, no. 10, p. 3111, May 2024, doi: 10.3390/s24103111.

\[65\] G. E. Hinton and R. R. Salakhutdinov, "Reducing the Dimensionality of Data with Neural Networks," *Science*, vol. 313, no. 5786, pp. 504--507, Jul. 2006, doi: 10.1126/science.1127647.

\[66\] J. Hu, L. Shen, and G. Sun, "Squeeze-and-Excitation Networks," in *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, Salt Lake City, UT, USA, 2018, pp. 7132--7141, doi: 10.1109/CVPR.2018.00745.

\[67\] J. Kennedy and R. Eberhart, "Particle Swarm Optimization," in *Proceedings of the IEEE International Conference on Neural Networks*, Perth, WA, Australia, 1995, vol. 4, pp. 1942--1948, doi: 10.1109/ICNN.1995.488968.
