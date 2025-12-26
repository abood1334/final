# Chapter 7: Conclusion and Future Work

This chapter concludes the research on the hybrid deep learning and blockchain‑based intrusion detection system for Internet of Things (IoT) networks and outlines promising directions for future work. The discussion synthesizes the main findings, highlights the research contributions, acknowledges limitations, and proposes future research directions.

## 7.1 Conclusion

This research addressed a critical gap in IoT security frameworks: the absence of an integrated solution that synergistically combines hybrid deep learning models for intelligent threat detection, blockchain technology for immutable audit trails, and Multi‑Access Edge Computing (MEC) architectures for efficient resource utilization. As established in Chapter 1, existing solutions predominantly deploy these technologies in isolation, lacking a unified framework capable of simultaneously achieving high detection accuracy, low‑latency response, energy efficiency, and verifiable security logging in resource‑constrained IoT environments.

### 7.1.1 Research Objectives Achievement

The research successfully achieved all four stated objectives:

**Objective 1: Hybrid Deep Learning Model Development**

The proposed hybrid architecture integrating Self‑Organizing Maps (SOM), Autoencoders, Deep Belief Networks (DBN), and Attention Mechanisms demonstrated superior detection performance across multiple benchmark datasets. As detailed in Chapter 6, the system achieved exceptional results on NSL‑KDD (99.88% binary accuracy, 98.09% multi‑class accuracy), significantly outperforming prior methods including sparse autoencoder approaches (88.39%), non‑symmetric deep autoencoder methods (85.42%), and SOM+DBN hybrids (92.70%). The hybrid architecture successfully addressed Research Question RQ1 by demonstrating that combining unsupervised and supervised learning paradigms improves detection accuracy and reduces false positive rates compared to single‑component approaches.

**Objective 2: Blockchain Technology Integration**

The integration of blockchain technology with the hybrid detection model established an immutable, decentralized audit trail for security events. The AttackRegistry smart contract provides tamper‑resistant storage and verifiable provenance for critical security events, addressing Research Question RQ2 regarding the performance trade‑offs and benefits of blockchain integration. The asynchronous design ensures that blockchain logging does not impact detection latency, demonstrating practical viability for operational deployment.

**Objective 3: MEC‑Based Architecture Design**

The system's computational efficiency, demonstrated through API testing with throughput of approximately 6,800 samples per second on CPU‑only hardware, validates the feasibility of MEC‑based deployment architectures. The framework addresses Research Question RQ3 by demonstrating scalability, energy efficiency, and real‑time response capabilities suitable for resource‑constrained IoT environments.

**Objective 4: Empirical Evaluation**

Comprehensive evaluation across three benchmark datasets (NSL‑KDD, UNSW‑NB15, and CICIoT2023) validated the framework's adaptability to diverse network environments and attack distributions. Statistical significance testing (p‑values of 0.0001) confirmed that performance improvements are genuine and represent substantial advances over baseline methods.

### 7.1.2 Key Findings and Implications

The empirical evaluation revealed several important findings:

1. **Hybrid Architecture Effectiveness**: The integration of SOM, Autoencoder, DBN, and Attention mechanisms creates a synergistic effect that exceeds the sum of individual components. The compound loss function successfully balances classification accuracy, reconstruction fidelity, and topological organization, enabling the model to learn both meaningful latent representations and accurate decision boundaries.

2. **Performance Across Datasets**: The framework demonstrated consistent performance across diverse datasets with varying feature spaces and attack taxonomies. NSL‑KDD achieved the highest accuracy (98.09% multi‑class), while UNSW‑NB15 (71.02% multi‑class) and CICIoT2023 (98.98% binary) validated the system's adaptability to different network characteristics and class distributions.

3. **Computational Efficiency**: The system's superior computational efficiency compared to prior methods (9× speedup vs. CNN‑BiLSTM, 5‑8× speedup vs. CNN) demonstrates practical applicability in resource‑constrained environments, validating the MEC deployment approach.

4. **Class Imbalance Handling**: The combination of SMOTEENN class balancing and class weights in the loss function effectively addressed class imbalance, though rare classes (e.g., u2r with only 17 test samples) still present challenges, indicating the need for specialized techniques for extremely imbalanced scenarios.

### 7.1.3 Practical Implications

The end‑to‑end system realization, including real‑time detection capabilities, blockchain‑backed logging, and severity‑aware notifications, demonstrates practical viability for operational deployment. The framework provides security practitioners with a deployable solution that addresses real‑world IoT security challenges through improved detection accuracy, reduced false positive rates, and enhanced audit capabilities. The integration of blockchain technology offers tamper‑proof security logging mechanisms, while the MEC‑based architecture provides a scalable deployment model suitable for diverse IoT environments.

The research establishes a foundation for trustworthy IoT security monitoring by demonstrating that carefully designed hybrid deep learning models, augmented with blockchain‑based logging and automated notifications, can achieve exceptional detection performance while maintaining computational efficiency suitable for resource‑constrained environments. The successful evaluation across multiple datasets validates the framework's generalization capabilities and its potential for deployment in diverse IoT environments.

## 7.2 Research Contributions

This research makes several significant contributions to the field of IoT intrusion detection, spanning theoretical, methodological, and practical dimensions:

### 7.2.1 Theoretical Contribution: Hybrid Deep Learning Architecture

The research demonstrates how hybrid deep learning architectures can synergistically combine unsupervised and supervised learning paradigms to achieve superior intrusion detection performance. The integration of SOM, Autoencoder, DBN, and Attention mechanisms establishes a theoretical framework for leveraging complementary learning objectives: unsupervised representation learning (Autoencoder, SOM) and supervised discriminative classification (DBN, Attention). This contribution advances understanding of how topological structure, dimensionality reduction, hierarchical feature learning, and adaptive feature weighting can be unified in a single architecture for IoT security applications.

### 7.2.2 Methodological Contribution: Compound Loss Function Design

A novel compound loss function was developed to jointly optimize multiple objectives: classification accuracy, reconstruction fidelity, and topological organization. The loss function formulation,

$$L_{\text{total}} = \lambda_{\text{CE}} \cdot L_{\text{CE}} + \lambda_{\text{AE}}(t) \cdot L_{\text{AE}} + \lambda_{\text{SOM}} \cdot L_{\text{SOM}}$$

where $\lambda_{\text{AE}}(t)$ may decay over epochs, enables the model to simultaneously learn meaningful latent representations and accurate decision boundaries. This methodological contribution provides a systematic approach for balancing competing objectives in hybrid deep learning models, with implications extending beyond intrusion detection to other domains requiring multi‑objective optimization.

### 7.2.3 Methodological Contribution: Systematic Hyperparameter Optimization

The integration of Particle Swarm Optimization (PSO) for hyperparameter tuning establishes a systematic, reproducible approach to optimizing complex hybrid architectures. This contribution demonstrates how metaheuristic algorithms can efficiently explore high‑dimensional hyperparameter spaces for multi‑component deep learning systems, reducing reliance on manual trial‑and‑error and improving detection performance under fixed computational constraints.

### 7.2.4 Practical Contribution: Blockchain Integration Framework

The research establishes a framework for integrating blockchain technology with deep learning‑based intrusion detection systems, demonstrating how immutable audit trails can be maintained without compromising detection latency. This practical contribution addresses the challenge of providing verifiable, tamper‑resistant security logging in distributed IoT environments, with implications for forensic analysis, compliance, and trust in security systems.

### 7.2.5 Practical Contribution: End‑to‑End System Architecture

The complete system realization demonstrates the practical viability of deploying hybrid deep learning models in operational IoT environments. The integration of real‑time detection, blockchain logging, automated notifications, and interactive visualization provides a reference architecture for practitioners deploying intelligent intrusion detection systems in resource‑constrained environments.

## 7.3 Limitations

While the research demonstrates promising results and practical viability, several limitations should be acknowledged:

### 7.3.1 Benchmark Dataset Evaluation

The evaluation was conducted exclusively on benchmark datasets (NSL‑KDD, UNSW‑NB15, and CICIoT2023) rather than real‑world IoT network traffic. While these datasets provide controlled evaluation environments and enable comparison with prior work, they may not fully capture the complexity, variability, and evolving nature of attacks in operational IoT deployments. The preprocessing pipelines were tailored for each dataset, which may limit direct applicability to novel network environments with different feature structures or attack patterns. Generalization to real‑world IoT traffic requires further validation through deployment in operational environments.

### 7.3.2 Rare Attack Class Performance

Despite achieving high overall accuracy and strong macro‑level metrics, the model demonstrates lower performance on extremely rare attack classes. Specifically, the user‑to‑root (u2r) class in NSL‑KDD, with only 17 test samples, achieved precision of 0.2821, recall of 0.6471, and F1‑score of 0.3929, compared to dominant classes such as dos (F1: 0.9983) and normal (F1: 0.9820), as detailed in Table 6.4 (Section 6.6.1.2). This limitation reflects a fundamental challenge in intrusion detection: when the number of samples per class is extremely small, even sophisticated models struggle to learn sufficient discriminative patterns. While SMOTEENN class balancing and class weights address moderate imbalance, specialized techniques are needed for extremely rare classes.

### 7.3.3 Computational Resource Constraints

All experiments were conducted in a CPU‑only environment using a local Ethereum‑compatible blockchain node. While this configuration demonstrates practical applicability in resource‑constrained environments, it does not capture the full complexity and performance characteristics of large‑scale GPU‑accelerated training or deployment on public or consortium blockchains with heterogeneous latency and throughput. The performance characteristics observed may differ in GPU‑accelerated environments or when deployed on public blockchain networks with varying network conditions and gas costs.

### 7.3.4 Limited Quantitative Evaluation of Auxiliary Components

Although the notification subsystem and blockchain logging were fully implemented and integrated, the project did not include extensive quantitative benchmarking of their runtime behaviors. Statistical distributions of notification latency, blockchain confirmation times, and gas usage were not empirically measured across large numbers of transactions. While the system demonstrates practical throughput of approximately 6,800 samples per second on CPU‑only hardware (Section 6.9.1), conclusions about auxiliary components are primarily architectural and qualitative, with quantitative performance evaluation left for future work.

### 7.3.5 Centralized Training Paradigm

The current system assumes centralized access to complete training datasets. In realistic IoT deployments, traffic data may be distributed across multiple sites, organizations, or geographic regions, and subject to privacy or regulatory constraints that prevent centralizing raw logs. This limitation motivates future work on decentralized or federated learning approaches that can train models without sharing sensitive network data.

## 7.4 Future Work

Based on the limitations identified and emerging research directions, several promising avenues for future work are proposed:

### 7.4.1 Model Improvements

#### 7.4.1.1 Enhanced Treatment of Rare Attack Classes

Addressing the limitation identified in Section 7.3.2, future work should explore specialized techniques for extremely imbalanced classes. Focal loss, originally proposed for object detection, down‑weights easy examples and focuses learning on hard examples, which could be particularly beneficial for rare attack classes. Class‑dependent weighting schemes or cost‑sensitive learning approaches could be integrated into the classification loss term $L_{\text{CE}}$ to emphasize rare but critical attack categories. Additionally, advanced data augmentation techniques or meta‑learning approaches could help the model learn from limited examples of rare classes.

#### 7.4.1.2 Alternative and Complementary Architectures

While the current hybrid architecture demonstrates strong performance, future research could investigate alternative or complementary architectures. Convolutional neural networks (CNNs) or recurrent neural networks (RNNs) applied to sequence‑encoded network flows could better capture temporal or structural relationships in network traffic. Hybrid ensembles combining multiple architectures may further enhance robustness and generalization. Additionally, transformer‑based architectures, which have shown promise in other domains, could be explored for capturing long‑range dependencies in network traffic sequences.

#### 7.4.1.3 Adaptive Thresholding and Dynamic Decision Policies

The current detection thresholds for anomaly scores and confidence levels are static and configured a priori. Future work could investigate adaptive thresholding strategies that optimize trade‑offs between detection rate and false positives based on operational requirements or that dynamically adjust in response to observed changes in traffic distributions. Reinforcement learning approaches could be explored to learn optimal threshold policies that adapt to evolving attack patterns and operational contexts.

### 7.4.2 Real‑World Deployment Evaluation

Addressing the limitation in Section 7.3.1, future research should extend evaluation to real‑world IoT network traffic. This would involve:

- Deploying the system in operational IoT environments to validate performance on live network traffic with evolving attack patterns.
- Conducting cross‑dataset generalization studies by training on one dataset and testing on another to approximate scenarios where attack patterns differ from training data.
- Evaluating the system's adaptability to novel network environments with different feature structures, protocols, or device types.

Such evaluation would provide stronger evidence of the framework's practical applicability and identify deployment‑specific challenges not captured in benchmark datasets.

### 7.4.3 Blockchain Deployment and Performance Benchmarking

Addressing limitations in Sections 7.3.3 and 7.3.4, future work should extend blockchain integration to production environments:

- Deploy the AttackRegistry contract on public test networks (e.g., Sepolia, Goerli) and, where appropriate, on production‑grade networks to evaluate performance under realistic network conditions.
- Conduct comprehensive benchmarking of transaction confirmation latency, gas consumption, and throughput across varying network conditions and transaction volumes.
- Evaluate trade‑offs between on‑chain data granularity and cost by systematically varying the amount and type of information recorded per attack, enabling informed decisions about what data requires on‑chain storage versus off‑chain storage.

These steps would enable precise assessment of the viability and scalability of blockchain‑backed intrusion logging in real deployments and provide quantitative performance metrics for auxiliary components.

### 7.4.4 Federated Learning Integration

Addressing the limitation in Section 7.3.5, future research should extend the hybrid model to federated learning settings. Federated Learning enables multiple clients to collaboratively train a global model without sharing raw data, addressing privacy and regulatory constraints in distributed IoT deployments. In a federated setting, local models $w_i$ are trained on client datasets and periodically aggregated (e.g., via Federated Averaging) into a global model:

$$w_{\text{global}} = \sum_{i=1}^{M} \frac{n_i}{\sum_{j=1}^{M} n_j} \cdot w_i$$

where $n_i$ is the number of samples at client $i$ and $M$ is the total number of clients.

Extending the hybrid model to federated learning would involve:

- Developing aggregation strategies for the hybrid architecture's heterogeneous components (SOM weights, Autoencoder parameters, DBN layers, Attention weights).
- Addressing challenges specific to federated learning in intrusion detection, including non‑IID data distributions across sites, communication efficiency, and security of the aggregation process.
- Evaluating the trade‑offs between model performance and privacy preservation in federated settings.

This direction would better align the system with realistic IoT deployment scenarios where data is distributed across multiple sites and subject to privacy constraints.
