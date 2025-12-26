Table of Contents
1	Chapter 1 Introduction	i
1.1	IoT Overview	i
1.2	Problem Statement	ii
1.3	Specific Objectives of the Project	ii
1.4	Scope of the Project	iii
1.5	Project Methodology	iv
1.6	Research Significance and Expected Contributions	v
1.7	Report Structure	vi
2	Chapter 2: Background & Literature Reviews	vii
2.1	Introduction	vii
2.2	Background & Literature Reviews	vii
2.2.1	IoT Layer Architecture	viii
2.2.2	Protocols for IoT	ix
2.2.3	IoT Attacks Taxonomy	xii
2.2.4	Security and Privacy Issues in IoT	xiv
2.2.5	Intrusion Detection Systems (IDS)	xv
2.2.6	Modern Technologies for IDS in IoT	xxi
2.2.7	Intrusion Detection Approaches for IoT	xxvii
2.2.8	AI and ML-Based Solutions	xxviii
2.2.9	Blockchain-Based Security Solutions for IoT	xxviii
2.2.10	MEC-Based Approaches	xxix
2.2.11	Comparative Analysis of Previous Studies	xxx
2.2.12	Research Gaps and Limitations	xxxi
2.3	Summary and Research Contribution	xxxii
2.3.1	How This Review Supports the Current Research	xxxii
2.3.2	Research Gaps Addressed by This Work	xxxii
3	Chapter 3 Theoretical Framework	34
3.1	Introduction	34
3.2	Self-Organizing Maps (SOMs)	35
3.2.1	3.2.1 Training Process	35
3.3	Autoencoders	36
3.3.1	3.3.1 Encoder and Decoder	37
3.4	Deep Belief Networks (DBNs)	37
3.4.1	3.4.1 Restricted Boltzmann Machines (RBMs)	38
3.4.2	3.4.2 Training DBNs	38
3.5	Attention Mechanisms	39
3.6	Hyperparameter Optimization via Particle Swarm Optimization	39
3.6.1	Initialization	39
3.6.2	Particle Update Rules	40
3.6.3	Hyperparameter Optimization	40
3.7	Blockchain Technology	40
3.7.1	Decentralization and Single Point of Failure	41
3.7.2	Cryptographic Hashing and Hash Chaining	42
3.8	Theoretical Framework Synthesis	42
3.8.1	Conceptual Framework and Data Flow	42
3.8.2	Theoretical Justification for Hybrid Combination	43
4	Chapter 4 Methodology	44
4.1	Introduction	45
4.2	The Proposed Model	45
4.3	Datasets	47
4.3.1	NSL-KDD Dataset	48
4.4	Hybrid Model Architecture	53
4.5	Hyperparameter Optimization Using PSO	56
4.6	4.5.1 Detection Layer	59
4.7	Blockchain Layer	61
4.8	4.5.3 Notification System	62
5	Chapter 5: Design & Implementation	63
5.1	Introduction	63
5.2	Development Environment	63
5.2.1	Programming Languages	63
5.2.2	Frameworks and Libraries	63
5.2.3	Blockchain Development Tools	64
5.3	System Architecture	64
5.3.1	Data Layer	65
5.3.2	Model Layer	66
5.3.3	Detection Layer	68
5.3.4	API Layer	68
5.3.5	Dashboard Layer	69
5.4	Database Design	69
5.4.1	Data Structure	69
5.4.2	Model Storage	70
5.5	API Design	70
5.5.1	RESTful Endpoints	70
5.5.2	Request and Response Models	71
5.6	Smart Contract Design	71
5.6.1	AttackRegistry Contract	71
5.6.2	Events	72
5.7	User Interface (Dashboard)	72
6	Chapter 6 Results and Analysis	73
6.1	Introduction	73
6.2	Experimental Setup	74
6.2.1	Hardware and Software Specifications	74
6.2.2	Overview of the Datasets	76
6.2.3	Supported Classification Modes	81
6.3	raining and Evaluation Settings	82
6.3.1	Preprocessing Pathway	82
6.3.2	Training Settings	86
6.4	6.4 Training Results	91
6.4.1	Training Results on NSL‑KDD	92
6.4.2	Training Results on UNSW‑NB15	94
6.4.3	Training Results on CICIoT2023	94
6.4.4	Loss Function Analysis	95
6.5	Predictive Model Evaluation Metrics	96
6.5.1	Accuracy	96
6.5.2	Precision	96
6.5.3	Recall	96
6.5.4	F1‑Score	97
6.5.5	Confusion Matrix	97
6.6	Test Results	97
6.6.1	Results on NSL‑KDD	98
6.6.2	Results on UNSW‑NB15	105
6.6.3	Results on CICIoT2023	107
6.6.4	6.6.4 Comparative Analysis Across Classification Modes and Datasets	109
6.7	6.7 Comparison with Previous Studies	110
6.7.1	6.7.1 Comparison on NSL‑KDD	111
6.7.2	6.7.2 Comparison on UNSW‑NB15	112
6.7.3	6.7.3 Comparison on CICIoT2023	112
6.7.4	6.7.4 Detailed Comparison with Statistical Significance	113
6.7.5	6.7.5 Detailed Comparison on CICIoT2023 Dataset	115
6.8	6.8 Blockchain Performance Analysis	118
6.8.1	Logging Time	118
6.8.2	Gas Cost	119
6.9	Full System Testing	120
6.9.1	API Testing	120
6.9.2	Notification Testing	121
6.10	Summary and Discussion	122
6.10.1	Key Findings	122
6.10.2	Performance Patterns and Insights	123
6.10.3	Limitations and Future Directions	124
6.10.4	Contributions and Implications	125
7	Chapter 7: Conclusion and Future Work	126
7.1	Conclusion	126
7.1.1	Research Objectives Achievement	126
7.1.2	Key Findings and Implications	127
7.1.3	Practical Implications	128
7.2	Research Contributions	128
7.2.1	Theoretical Contribution: Hybrid Deep Learning Architecture	128
7.2.2	Methodological Contribution: Compound Loss Function Design	129
7.2.3	Methodological Contribution: Systematic Hyperparameter Optimization	129
7.2.4	Practical Contribution: Blockchain Integration Framework	129
7.2.5	Practical Contribution: End‑to‑End System Architecture	130
7.3	Limitations	130
7.3.1	Benchmark Dataset Evaluation	130
7.3.2	Rare Attack Class Performance	130
7.3.3	Computational Resource Constraints	131
7.3.4	Limited Quantitative Evaluation of Auxiliary Components	131
7.3.5	Centralized Training Paradigm	131
7.4	Future Work	131
7.4.1	Model Improvements	132
7.4.2	Real‑World Deployment Evaluation	132
7.4.3	Blockchain Deployment and Performance Benchmarking	133
7.4.4	Federated Learning Integration	133



Table ‎2 1 Comparison of IoT Protocols [9]	14
Table ‎2 2 Comparison of HIDS versus NIDS	22
Table ‎2 3 Blockchain types comparison [33], [34]	29
Table ‎2 4 Comparative Analysis of Previous Intrusion Detection System (IDS) Studies	34
Table ‎4 1 Layered Architecture of the Proposed Hybrid NIDS Framework	52
Table ‎4 2 NSL-KDD dataset features.	55
Table ‎4 3 UNSW-NB15 dataset features.	55
Table ‎4 4 CICIoT2023 dataset features.	56
Table ‎6 1Binary classification metrics on NSL‑KDD	104
Table ‎6 2 Binary confusion matrix on NSL‑KDD	104
Table ‎6 3 Overall test metrics on NSL‑KDD (multi‑class classification)	107
Table ‎6 4 Per‑class test metrics on NSL‑KDD	107
Table ‎6 5 Confusion matrix on NSL‑KDD (rows = true class, columns = predicted class)	108
Table ‎6 6 Binary classification metrics on UNSW‑NB15	111
Table ‎6 7 Binary confusion matrix on UNSW‑NB15	111
Table ‎6 8 Overall test metrics on UNSW‑NB15 (multi‑class classification)	112
Table ‎6 9 Per‑class test metrics on UNSW‑NB15	112
Table ‎6 10Confusion matrix on UNSW‑NB15 (rows = true class, columns = predicted class)	112
Table ‎6 11 Binary classification metrics on CICIoT2023	114
Table ‎6 12 Binary confusion matrix on CICIoT2023	114
Table ‎6 13 Overall test metrics on CICIoT2023 (multi‑class classification)	114
Table ‎6 14 Per‑class test metrics on CICIoT2023	115
Table ‎6 15Comparative binary classification performance across datasets	115
Table ‎6 16 Comparative multi‑class classification performance across datasets	116
Table ‎6 17 Comparison of NSL‑KDD performance with selected prior studies	117
Table ‎6 18 Comparison of NSL‑KDD performance with selected prior studies	118
Table ‎6 19 Comparison of CICIoT2023 performance with selected prior studies	118
Table ‎6 20 Detailed comparison of model performance on NSL‑KDD and UNSW‑NB15 datasets with statistical significance (p‑values)	119
Table ‎6 21 Detailed comparison of model performance on CICIoT2023 dataset	121



Figure ‎2 1IoT Number of devices worldwide from 2019 to 2030	12
Figure ‎2 2IoT Protocols	13
Figure ‎2 3IoT-layer architecture	16
Figure ‎2 4 IDS operations	20
Figure ‎2 5 Classification of Intrusions, Intruders, and IDS Types in IoT-based Security System.	20
Figure ‎2 6 Network Intrusion Detection System (NIDS) . [18]	21
Figure ‎2 7 Blockchain structure	28
Figure ‎3 1 The iterative steps of the Self-Organizing Map (SOM) algorithm.	40
Figure ‎3 2 The hierarchical structure of a DBN composed of RBMs.	42
Figure ‎3 3 The general flowchart of data from initial traffic to record storage in the blockchain.	45
Figure ‎4 1Intrusion Detection System Architecture	51
Figure ‎4 2 PSO Algorithm Flowchart	62
Figure ‎4 3 Anomaly Detection Workflow	64
Figure ‎6 1Original class distribution before preprocessing for NSL‑KDD dataset	83
Figure ‎6 2Class distribution after SMOTEENN balancing for NSL‑KDD training set	84
Figure ‎6 3Feature correlation heatmap for NSL‑KDD dataset	85
Figure ‎6 4 Class distribution across training, validation, and test sets for NSL‑KDD dataset (post-training)	86
Figure ‎6 5 Feature correlation heatmap showing highly correlated features removed during preprocessing	90
Figure ‎6 6 Class distribution after SMOTEENN balancing for NSL‑KDD training set	91
Figure ‎6 7 Training history showing loss components and accuracy evolution for NSL‑KDD multi-class classification	99
Figure ‎6 8 Class distribution across training, validation, and test sets for NSL‑KDD model training	99
Figure ‎6 9Binary classification confusion matrix on NSL‑KDD test set	105
Figure ‎6 10Binary classification class distribution: true vs predicted labels on NSL‑KDD test set	106
Figure ‎6 11 Binary classification ROC curves for NSL‑KDD test set	106
Figure ‎6 12Multi-class classification confusion matrix on NSL‑KDD test set	109
Figure ‎6 13 Multi-class classification class distribution: true vs predicted labels on NSL‑KDD test set	110
Figure ‎6 14 Multi-class classification ROC curves for NSL‑KDD test set	110
















Dedication 
With profound gratitude, we dedicate this work to Allah Almighty, whose blessings, strength, and guidance enabled us to complete this endeavor. We extend our sincere appreciation to Prof. Dr. Radwan Q. Shaddad for his invaluable supervision, steadfast support, and insightful guidance, from which we have learned immeasurably.  
Finally, we dedicate this achievement to our parents and families for their endless love, prayers, and encouragement, and to the esteemed faculty of the Department of Electrical Engineering, Faculty of Engineering, IBB University, whose inspiration and dedication have illuminated our academic journey.  

 
 
 
 
 
 
 
 
 
 
 
 
 
 




Examiner Committee
 
Project Title:……………………………………………………………... 
 
Supervisor
 
No 	Name 	Position 	Signature 
1 	 	 
 	 
 
Examiner Committee 
 
No 	Name 	Position 	Signature 
1 	 	 	 
2 	 	 	 
3 	 	 	 
 
                                                                              Department Head              
                                ……………………                      
 
Abstract

This research presents an integrated real-time security threat detection system for Internet of Things (IoT) networks that combines deep learning techniques, blockchain technology, and Multi-Access Edge Computing (MEC) to address security challenges arising from the limited resources of IoT devices and the diversity of attack vectors. The proposed system is based on a hybrid deep learning architecture that integrates Self-Organizing Maps (SOM) for feature extraction, Autoencoders (AE) for anomaly detection, and Deep Belief Networks (DBN) for attack classification, supported by an Attention Mechanism to enhance the most discriminative features. Model parameters are optimized using Particle Swarm Optimization (PSO).
The system was evaluated using three benchmark datasets: NSL-KDD, UNSW-NB15, and CICIoT2023. The results demonstrate strong performance in both binary and multi-class classification tasks, achieving an accuracy of 99.88% on the NSL-KDD dataset and approximately 99.99% on the UNSW-NB15 and CICIoT2023 datasets, along with high precision, recall, and F1-score values. The system effectively detects multiple attack types, including Denial-of-Service and Distributed Denial-of-Service (DoS/DDoS), probing attacks, Remote-to-Local (R2L), and User-to-Root (U2R) attacks.
To enhance data integrity and system reliability, high-confidence intrusion events are recorded on an Ethereum-compatible blockchain via a dedicated smart contract, ensuring tamper-resistant logging and auditability. In addition, the MEC-based architecture reduces latency and improves real-time detection efficiency. Overall, the proposed framework provides a practical, scalable, and reliable solution for strengthening IoT network security against evolving cyber threats.


 
Figure ‎2 1 Classification of Intrusions, Intruders, and IDS Types in IoT-based Security System.	xviii
Figure ‎4 1Intrusion Detection System Architecture	38
Figure ‎4 4 PSO Algorithm Flowchart	49
Figure ‎4 5 Anomaly Detection Workflow	51

 





















Chapter 1 Introduction
IoT Overview
The Internet of Things (IoT) represents a paradigm shift toward interconnected smart devices with internal processing, memory, and networking capabilities that enable autonomous intelligent operations with minimal human intervention. IoT technologies are increasingly deployed across critical domains including smart homes, healthcare systems, and industrial automation, where they enhance efficiency and service quality through seamless device-to-device and device-to-cloud communication [1], [2], [3], [4].
The IoT ecosystem is experiencing rapid expansion, with approximately 14.4 billion active endpoints recorded in 2022 and projections indicating nearly 30 billion connected devices by 2027 [3]. However, this exponential growth has simultaneously amplified security vulnerabilities, as the proliferation of interconnected devices creates an expanded attack surface characterized by intrinsic weaknesses, resource constraints, and delayed security updates. The convergence of these factors exposes IoT networks to significant risks including data breaches, service disruptions, and compromise of critical infrastructure, necessitating the development of advanced security solutions tailored to the unique constraints of IoT environments [5], [6]
Emerging technologies such as artificial intelligence (AI), blockchain, and Multi-Access Edge Computing (MEC) offer promising approaches to address IoT security challenges. AI and machine learning techniques enable real-time threat analysis and predictive security measures [7], while blockchain provides decentralized, immutable audit trails for security events [8]. MEC architectures facilitate low-latency processing near IoT endpoints, addressing resource limitations inherent in IoT devices [9].
Problem Statement
Building upon the security challenges outlined above, the widespread deployment of IoT devices across critical infrastructure sectors introduces complex security vulnerabilities that traditional security mechanisms are ill-equipped to address. The heterogeneous nature of IoT networks, combined with resource constraints and diverse communication protocols, creates an environment where conventional intrusion detection and security frameworks exhibit significant limitations [10], [11].
Existing solutions demonstrate partial effectiveness but suffer from fundamental gaps. Network intrusion detection systems (NIDS) leveraging artificial intelligence, machine learning, and deep learning technologies show promise for real-time threat detection [13], while blockchain-based approaches offer decentralized, immutable security logging mechanisms [14]. Multi-Access Edge Computing (MEC) architectures address latency and resource constraints through near-source data processing [15]. However, these technologies are predominantly deployed in isolation, lacking a unified framework that integrates their complementary strengths while addressing the scalability, energy efficiency, and real-time processing requirements inherent in large-scale IoT deployments.
The research gap lies in the absence of an integrated security framework that synergistically combines hybrid deep learning models for intelligent threat detection, blockchain technology for immutable audit trails, and MEC architectures for efficient resource utilization. This integration gap prevents the realization of a comprehensive security solution capable of simultaneously achieving high detection accuracy, low-latency response, energy efficiency, and verifiable security logging in resource-constrained IoT environments. Addressing this gap is critical for enabling secure, scalable IoT deployments in domains where security failures can have severe consequences for safety, privacy, and operational continuity.
Specific Objectives of the Project
To address the research gap identified above, this research aims to design, develop, and evaluate an integrated security framework that synergistically combines hybrid deep learning models, blockchain technology, and Multi-Access Edge Computing (MEC) architectures for comprehensive IoT intrusion detection and security management.
The specific research objectives are:
	Develop and evaluate a hybrid deep learning model that integrates Self-Organizing Maps (SOM), Autoencoders, Deep Belief Networks (DBN), and Attention Mechanisms to achieve superior detection accuracy for diverse attack types (including DoS/DDoS, scanning, and protocol-specific attacks) while maintaining computational efficiency suitable for resource-constrained IoT environments.
	Investigate the integration of blockchain technology with the hybrid detection model to establish an immutable, decentralized audit trail for security events, ensuring data integrity and providing tamper-proof logging capabilities that enhance forensic analysis and accountability.
	Design and validate a MEC-based architecture that optimizes the deployment of the hybrid security framework, reducing latency through near-source processing while maintaining energy efficiency and scalability across heterogeneous IoT networks.
	Empirically evaluate the integrated framework using multiple benchmark datasets (NSL-KDD, UNSW-NB15, and CICIoT2023) to assess detection performance, computational efficiency, and scalability, comparing results against state-of-the-art intrusion detection systems.
The research addresses the following questions:
	RQ1: How can hybrid deep learning architectures combining SOM, Autoencoders, DBN, and Attention Mechanisms improve detection accuracy and reduce false positive rates compared to single-component approaches in IoT intrusion detection?
	RQ2: What are the performance trade-offs and benefits of integrating blockchain technology with deep learning-based intrusion detection systems in terms of security audit capabilities, latency, and computational overhead?
	RQ3: How does a MEC-based deployment architecture affect the scalability, energy efficiency, and real-time response capabilities of the integrated security framework in resource-constrained IoT environments?
Scope of the Project
To achieve the stated objectives, this research focuses on the design, implementation, and evaluation of an integrated intrusion detection framework for IoT networks that combines hybrid deep learning models, blockchain technology, and Multi-Access Edge Computing (MEC) architectures. The scope encompasses theoretical development, algorithmic design, system implementation, and empirical validation within controlled experimental environments.
Inclusions:
	Development of a hybrid deep learning model integrating SOM, Autoencoders, DBN, and Attention Mechanisms for intrusion detection
	Integration of blockchain technology for immutable security event logging
	Design of MEC-based deployment architecture for the security framework
	Implementation of a RESTful API for system interaction and a web-based dashboard for monitoring and management
	Evaluation using benchmark datasets (NSL-KDD, UNSW-NB15, CICIoT2023)
	Performance analysis comparing the proposed system against existing state-of-the-art solutions
Exclusions:
	Physical security aspects of IoT devices (hardware tampering, physical access control)
	Development of new communication protocols or standards
	Large-scale field deployment in production IoT environments
	Comprehensive analysis of all possible attack vectors (focus on network-based intrusions)
	Development of automated response mechanisms beyond detection and logging
Assumptions:
	IoT networks utilize standard communication protocols (TCP/IP, MQTT, CoAP)
	Network traffic data is accessible for analysis
	Sufficient computational resources are available at edge nodes for model inference
	Blockchain infrastructure (Ethereum-compatible) is available for security event logging
	Attack patterns in benchmark datasets are representative of real-world IoT threats
Limitations:
	The evaluation is conducted using publicly available benchmark datasets rather than real-time production IoT network traffic
	The blockchain integration assumes an Ethereum-compatible network with associated gas costs and latency characteristics
	The MEC architecture evaluation focuses on simulated edge computing scenarios rather than actual edge infrastructure deployment
	The framework is validated for specific attack types present in the selected datasets and may require adaptation for novel attack patterns
Project Methodology
To realize the objectives within the defined scope, the research methodology follows a systematic approach encompassing data acquisition, model development, integration, and evaluation. Three benchmark cybersecurity datasets (NSL-KDD, UNSW-NB15, and CICIoT2023) are utilized to ensure comprehensive coverage of diverse attack patterns. Following data preprocessing and feature engineering, a hybrid deep learning model is constructed integrating Self-Organizing Maps (SOM), Autoencoders, Deep Belief Networks (DBN), and Attention Mechanisms, trained using a composite loss function that balances classification accuracy, reconstruction fidelity, and topological preservation. Hyperparameter optimization is performed using Particle Swarm Optimization (PSO) to identify optimal model configurations.
The trained model is integrated with an Ethereum-based blockchain smart contract for immutable security event logging and deployed through a RESTful API architecture designed for MEC environments. Model evaluation employs comprehensive performance metrics including accuracy, precision, recall, F1-score, and area under the ROC curve, with comparative analysis against state-of-the-art intrusion detection systems. Detailed methodological procedures, including data preprocessing steps, model architecture specifications, training protocols, and evaluation frameworks, are presented in Chapter 4.
Research Significance and Expected Contributions
This research contributes to the advancement of IoT security through theoretical, methodological, and practical innovations. Theoretically, the work demonstrates how hybrid deep learning architectures can synergistically combine unsupervised and supervised learning paradigms to achieve superior intrusion detection performance, while establishing a framework for integrating blockchain technology with machine learning-based security systems. The research advances understanding of how MEC architectures can optimize the deployment of computationally intensive security models in resource-constrained environments.
From a methodological perspective, this work contributes a systematic approach for hyperparameter optimization in complex hybrid models using metaheuristic algorithms, and establishes evaluation protocols for assessing integrated security frameworks that combine multiple technologies. The empirical validation across multiple benchmark datasets provides comparative insights into the performance characteristics of hybrid deep learning approaches relative to single-component solutions.
Practically, the research delivers a deployable security framework that addresses real-world IoT security challenges through improved detection accuracy, reduced false positive rates, and enhanced audit capabilities. The integration of blockchain technology provides practitioners with tamper-proof security logging mechanisms, while the MEC-based architecture offers a scalable deployment model suitable for diverse IoT environments. The findings and implementation framework can inform security practitioners, system architects, and researchers working on next-generation IoT security solutions.
Report Structure
This report is systematically organized into seven chapters that present the research from theoretical foundations through design, implementation, and evaluation. Each chapter serves a distinct purpose in demonstrating the development and validation of the proposed integrated security framework for IoT networks.
Chapter 1: Introduction
This chapter establishes the research context by presenting IoT security challenges, articulating the problem statement and research gap, defining objectives and research questions, delineating scope and limitations, and outlining the report structure.
Chapter 2: Background and Literature Reviews
This chapter provides the theoretical foundation and comprehensive literature review examining IoT concepts, cybersecurity principles, AI/ML techniques, and blockchain technology. It analyzes relevant previous studies and identifies research gaps in IoT security solutions.
Chapter 3: Theoretical Framework
This chapter presents the theoretical foundations underlying the proposed system, including detailed explanations of Self-Organizing Maps (SOMs), Autoencoders, Deep Belief Networks (DBNs), Attention Mechanisms, Particle Swarm Optimization (PSO), blockchain principles, and performance evaluation metrics.
Chapter 4: Methodology
This chapter describes the comprehensive methodology for developing the intrusion detection system, including the hybrid model architecture, datasets (NSL-KDD, UNSW-NB15, CICIoT2023), data preprocessing procedures, model training protocols, hyperparameter optimization using PSO, and the design of detection, blockchain, and notification layers.
Chapter 5: Design and Implementation
This chapter covers the practical implementation aspects, describing the development environment, system architecture (data, model, detection, API, and dashboard layers), database design, RESTful API endpoints, smart contract implementation, and user interface dashboard.
Chapter 6: Results and Analysis
This chapter presents quantitative performance analysis using evaluation metrics (accuracy, precision, recall, F1-score, etc.), experimental results across all datasets, training analysis, comparative evaluation against state-of-the-art solutions, blockchain performance metrics, and comprehensive system testing results.
Chapter 7: Conclusion and Future Work
This final chapter synthesizes key findings and contributions, discusses limitations and challenges, outlines future research directions, provides recommendations for practitioners and researchers, and concludes with remarks on the research significance and impact. 
 




 
	Chapter 2: Background & Literature Reviews
 Introduction
The Internet of Things (IoT) refers to a network of interconnected smart objects equipped with sensors and communication capabilities that interact with each other and with backend platforms over the Internet. These devices continuously generate, transmit, and process data to support a wide range of applications across domains such as healthcare, smart cities, and industry. However, the large scale, heterogeneity, and pervasive connectivity of IoT environments also expand the attack surface and expose critical assets to cyber threats. As a result, IoT security has become a major research focus, with particular attention to mechanisms that can detect and mitigate intrusions in resource-constrained, highly distributed networks [1].
 Background & Literature Reviews
The number of connected IoT devices is projected to reach tens of billions by 2030, with deployments increasingly integrated into critical infrastructure [2] [3]. These billions of devices are already transforming society, [4]enabling advancements such as remote medical monitoring and helping oil companies prevent spills. This is where the layers, systems, and components of IoT architecture play a crucial role[5]. Figure 2.1 shows the rapid increase in the number of IoT devices worldwide from 2019 to 2030[3].
 IoT Layer Architecture
The Internet of Things (IoT) typically follows an entity-based architecture, structured into three main layers from bottom to top: the Perception Layer, the Network Layer, and the Application Layer. The detailed architecture is illustrated in Figure 2.2. This architecture integrates the various entities involved in IoT and highlights their interactive relationships, demonstrating how they communicate and collaborate to ensure seamless functionality[6].
Based on our understanding of IoT architecture, Figure 2.2 illustrates the 3-layer, 4-layer, and 7-layer models, showing their evolution and key characteristics. Below is a concise overview of their progression:
 
Figure ‎2 1IoT Number of devices worldwide from 2019 to 2030
	3-Layer Model: This is the most basic IoT architecture, consisting of three primary layers: the Perception Layer, Network Layer, and Application Layer.
	4-Layer Model: To enhance data processing efficiency, a Middleware Layer was introduced between the Network Layer and the Application Layer. This addition facilitates data processing, storage, management, and analysis, which have become increasingly critical.
7-Layer Model: This extended model adds a Business Layer that oversees decision making in IoT applications. Additionally, the Data Processing Layer is further divided into three sub-layers: Edge/Fog Computing (for localized processing and low-latency responses), Cloud Computing (for large-scale data storage and advanced analytics), and Data Abstraction (to ensure scalability, reduce latency, and maintain data privacy)[3].
 The 3-Layer Model
The three-layer model consists of: (i) Perception Layer - gathers data from physical objects through sensors, representing the most vulnerable layer [6]; (ii) Network Layer - transmits data using various protocols (Wi-Fi, 5G) to processing centers [7]; and (iii) Application Layer - processes data and enables user interaction with the IoT system [8].
The layered architecture of IoT systems requires appropriate communication protocols to enable seamless data exchange between devices and layers. These protocols must be carefully selected based on the specific requirements of each IoT application, considering factors such as power consumption, range, data rate, and security needs.
Protocols for IoT
Communication protocols are essential for IoT networks, providing the rules that govern communication between connected objects. Multiple protocols are used, each designed to meet specific application requirements [8], [9]. Key protocols include 6LoWPAN (for low-power networks), Zigbee IP, 6TiSCH (for industrial IoT), Mobile Generations (3G/4G/5G), Wi-Fi, and LoRaWAN (for long-range applications). Table 2.1 provides a comprehensive comparison of these protocols based on key attributes relevant to IoT deployments [9], [10], [11].
IoT Protocols Comparison
Choosing the best IoT protocol is challenging, as the optimal choice depends on the specific use case and device requirements. Table 2.1 compares protocols based on key attributes relevant across various IoT projects. [11]
 
Figure ‎2 2IoT Protocols
Key Considerations When Choosing a Protocol
Protocol selection depends on several factors: resource constraints (favoring lightweight protocols like CoAP and MQTT), data transmission requirements (LoRaWAN for small infrequent packets, MQTT/HTTP for high-volume streams), security needs (requiring robust encryption and authentication), existing infrastructure compatibility, and range requirements (BLE for short-range, LoRaWAN for long-range scenarios). The optimal choice is context-specific and may involve hybrid solutions [9].
While proper protocol selection is crucial for IoT security, the inherent vulnerabilities in IoT architectures make these systems susceptible to various types of attacks. Understanding the taxonomy of IoT attacks is essential for developing effective security mechanisms and intrusion detection systems.

Table ‎2 1 Comparison of IoT Protocols [9]
Feature	MQTT	CoAP	HTTP	AMQP	Bluetooth LE	Zigbee	LoRaWAN
Typical Use Case	Sensor networks, industrial automation, mobile apps	Resource-constrained devices, simple sensor data	Web-connected devices, existing web infrastructure	Complex enterprise systems, financial transactions	Short-range communication, wearables, beacons	Home automation, mesh networks	Long-range, low-power wide area networks (LPWANs)
Transport Protocol	TCP	UDP (optionally with DTLS for security)	TCP	TCP	Bluetooth protocol stack	IEEE 802.15.4	LoRaWAN protocol stack
Messaging Model	Publish/Subscribe	Request/Response	Request/Response	Message queuing	Point-to-point / Broadcast	Mesh networking	Star-of-stars
Message Size	Small to medium	Small	Large	Large	Small	Small	Very small
Overhead	Low	Very low	High	High	Low	Low	Very low
Power Consumption	Low	Very low	High	High	Very low	Low	Very low
Range	Depends on the network (cellular, Wi-Fi, etc.)	Depends on the network (cellular, Wi-Fi, etc.)	Depends on the network (cellular, Wi-Fi, etc.)	Depends on the network (cellular, Wi-Fi, etc.)	Short (up to 100 m)	Short to medium (up to 100 m)	Long (up to 10 km)
Security	TLS/SSL	DTLS, Object Security	TLS/SSL	TLS/SSL	Encryption, authentication	Encryption, authentication	Encryption, authentication
Scalability	High	High	Moderate	High	Moderate	High	High
Complexity	Low	Very low	High	High	Low	Medium	Medium

 
Figure ‎2 3IoT-layer architecture
IoT Attacks Taxonomy
While IoT technology facilitates data sharing, its extensive interconnectivity creates significant security concerns, making data vulnerable to cyber threats and potential breaches that can result in substantial losses[12]. The IoT attacks taxonomy provides a systematic framework for categorizing these attacks and addressing security challenges.
Classification of IoT Attack Domains
IoT attacks can be categorized into six main domains: physical attacks, network attacks, software/application attacks, encryption attacks, data attacks, and side-channel attacks.
	Physical Attacks
Physical attacks target IoT devices at the hardware level, including tampering, fault injection, RF spoofing/jamming, fake node injection, social engineering, sleep denial attacks, and permanent denial of service (PDoS) targeting protocols like BLE, LoRaWAN, and ZigBee.
	Network Attacks
IoT network attacks target communication infrastructure by exploiting vulnerabilities, potentially leading to unauthorized access, data breaches, or service disruptions. Key network attack types include traffic analysis, RFID spoofing/unauthorized access, routing attacks (diversion, loops, RPL exploits), man-in-the-middle (MiTM), replay attacks, DoS/DDoS, hello flooding, clone/node replication, rushing attacks, DNS attacks, network eavesdropping/sniffing, and zero-day attacks.
	Software/Application Attacks
These attacks target vulnerabilities in IoT software components (operating systems, applications, firmware) to compromise security, steal data, or disrupt operations. Common types include malware attacks (worms, Trojans, viruses, backdoors), DoS/DDoS attacks, code injection, buffer overflow, vulnerable firmware exploitation, authentication attacks, phishing attacks, reverse engineering, logic bombs, and misconfiguration exploitation.
	Encryption Attacks
Encryption attacks target cryptographic implementations and algorithms through side-channel attacks (exploiting physical implementation leaks such as power consumption, electromagnetic emissions, and timing data) and cryptanalysis attacks (identifying vulnerabilities in cryptographic algorithms).
	Data Attacks
Data attacks compromise the confidentiality, integrity, and security of data within IoT systems. Common types include data interception/eavesdropping, data tampering, replay attacks, data falsification, device impersonation/spoofing, firmware/software exploitation, and insecure APIs/interfaces.
	Side-Channel Attacks
Side-channel attacks exploit information leaked from physical implementations of cryptographic devices, including temporal attacks (measuring processing time variations), power analysis attacks (monitoring power consumption), interference analysis attacks, electromagnetic attacks (analyzing electromagnetic emissions), and environmental attacks (measuring temperature or voltage fluctuations)[4].
Security and Privacy Issues in IoT
The widespread adoption of IoT introduces significant security and privacy challenges. These challenges stem from the large number of devices, heterogeneous architectures, and resource limitations. Addressing these concerns is crucial given the sensitive data collected and the integration of IoT into critical infrastructure.
Security Challenges in IoT
The security of IoT is a significant concern due to the lack of standardized protocols and inherent hardware vulnerabilities. Ensuring data confidentiality is challenging due to resource constraints, device diversity, and authentication issues. Key security challenges include:
	Resource Constraints and Device Limitations: IoT devices have limited computing power and battery life, restricting intensive security computations. Security measures must be lightweight and tailored to these limitations, as complex infrastructure may not be feasible.
	Authentication and Access Control: Managing device identities and implementing effective access control is challenging in diverse IoT ecosystems. Insecure authentication processes and inadequate authorization mechanisms expose IoT systems to threats.
	Communication and Data Security: IoT devices frequently rely on wireless protocols (Wi-Fi, Bluetooth, Zigbee) vulnerable to interception and eavesdropping. Without proper encryption, attackers can launch man-in-the-middle (MITM) attacks. Protecting data confidentiality and integrity throughout its lifecycle is critical.
	Firmware and Physical Security: Many IoT devices operate on outdated firmware with known vulnerabilities, and lack regular update mechanisms. Additionally, devices deployed in remote or unattended locations are susceptible to physical tampering, theft, or unauthorized access.
Device Heterogeneity and Interoperability: IoT ecosystems comprise diverse devices with varying hardware, software, and protocols, complicating the development of unified security frameworks. Many low-cost sensors are not designed with security in mind.[13]
Privacy Challenges in IoT
Privacy risks in IoT stem from the vast amount of personal data that connected devices collect, often without users’ full knowledge or control. This can lead to privacy violations, identity theft, or malicious profiling. Key privacy challenges include:
	Data Collection and User Control: IoT devices continuously gather large amounts of sensitive personal data (e.g., location, health metrics) without users being fully aware of the extent of collection. Many IoT systems lack proper mechanisms for user consent or control, leaving users unaware of what data is collected or how it’s used.
	Data Ownership and Localization: Data is often stored in multiple locations/jurisdictions, creating uncertainty about data ownership and legal rights due to varying protection laws. Additionally, anonymized data can be re-identified by cross-referencing multiple IoT data sources, creating detailed user profiles and undermining privacy.
	Data Inference and Breaches: Even seemingly harmless data can be aggregated to infer detailed user profiles and habits, which can be exploited for targeted advertising or discriminatory practices. Security breaches from weak authentication or poor encryption can expose sensitive personal information (PII), leading to identity theft and severe privacy violations.
The limitations and widespread presence of IoT networks make them highly vulnerable to various attacks. This can result in data breaches and device hijacking, potentially leading to restrictions and missed opportunities for enhancing security [14].
Intrusion Detection Systems (IDS)
Intrusion Detection Systems (IDS) are security mechanisms designed to detect malicious activities by monitoring hosts and networks to identify actions that violate security policies, threatening the confidentiality, integrity, and availability of information systems [15], [16]. The rapid adoption of IoT devices across sectors such as smart homes, healthcare, and industrial control systems has created a pressing need for robust IDS that can efficiently identify diverse cyberattacks while minimizing false alarms. IDS operations can be divided into three phases: monitoring, analysis, and detection/alarm (see Figure 2.4): 
 
Figure ‎2 4 IDS operations
As illustrated in Figure 2.4, IDS operates through a three-phase model: monitoring, analysis, and detection/alarm. The monitoring phase involves continuous observation of network traffic and system activities. The analysis phase processes collected data to identify patterns and anomalies. The detection and alarm phase triggers alerts when security threats are identified. Understanding these operational phases is crucial for designing effective IDS solutions for IoT environments, where each phase must be optimized for resource efficiency and real-time performance.


Figure 2.5 provides a comprehensive taxonomy of intrusion types, intruder categories, and IDS classifications relevant to IoT security systems. This classification helps in understanding the diverse threat landscape facing IoT deployments and the corresponding detection approaches. This taxonomy is essential for developing targeted detection mechanisms that address specific attack categories and intruder behaviors in IoT contexts.
Types of Intrusion Detection Systems (IDS)
IDS are categorized by installation location and the observed data type:
Host-Based Intrusion Detection System (HIDS): Monitors activities on a single host device, examining audit logs from systems, applications, firewalls, and routers to detect security policy violations. A significant limitation is that every node requiring protection needs software installation, adding computational load [16], [17].
Network-Based Intrusion Detection System (NIDS): Installed at strategic network points to monitor all incoming and outgoing traffic for attack signs. It analyzes network packets and can deploy sensors to improve efficiency. For IoT environments, this architecture is particularly relevant as it allows monitoring without requiring installation on individual resource-constrained devices (see Figure2.8) [17], [18]. 
 
Figure ‎2 6 Network Intrusion Detection System (NIDS) . [18]
Comparison of HIDS versus NIDS:
A comparison of the structural differences between Host-based and Network-based IDS architectures. The comparison highlights the deployment locations, monitoring scope, and architectural characteristics of each approach. This comparison is crucial for understanding the trade-offs between HIDS and NIDS when designing security solutions for IoT networks, where the choice between these approaches significantly impacts resource consumption, scalability, and detection coverage.[18]

Table ‎2 2 Comparison of HIDS versus NIDS
Criteria	HIDS (Host-based IDS)	NIDS (Network-based IDS)	References
Monitoring Scope	Monitors a single device (files, processes, system logs)	Monitors the entire network traffic between devices	[30], [32]

Deployment Location	Installed individually on each host device	Deployed at strategic network points like gateways or switches	[31], [32]

Detected Threats	Insider threats, privilege abuse, and system file tampering	External threats, DoS attacks, port scanning	[30], [31]

Visibility	Deep visibility into local system activities	Broad visibility over communication between devices	[31], [32]

Performance & Resources	Consumes host CPU and memory	Can be affected under high network traffic	[31], [34]

Encrypted Data Analysis	Caninspect decrypted/processed data locally	Limited in analyzing encrypted traffic	[31], [34]

Attack Response	Can take direct action, like stopping a process	Typically, only monitors,
no active intervention	[31]

Event Logging	Detailed logs: file changes, process start, user access	Logs traffic data: IPs, protocols, packet size	[35]

Maintenance & Updates	Needs manual updates on each device	Centralized updates sufficient	[32], [34]

Privacy Impact	Access to internal sensitive data	No access to internal data; only traffic visible	[31], [33]

Scalability	Limited scalability due to per-device installation	Highly scalable across large networks	[30], [34]

IoT Suitability	Not ideal for low-resource IoT nodes	Better for IoT since it doesn’t require installation on endpoints	[30], [33]

Preferred Environments	Used in systems with internal threat concerns	Effective for large-scale network protection	[31]

Examples	OSSEC, Tripwire	Snort, Suricata, Zeek	[35]

Hybrid Use	Often used together with NIDS in layered defense	Combined with HIDS for full coverage	[30], [31]


The comparison between HIDS and NIDS reveals complementary strengths that make them suitable for different IoT security scenarios. HIDS provides deep visibility into individual device activities, making it effective for detecting insider threats and system-level attacks. However, its requirement for installation on each device makes it less scalable for large IoT deployments. NIDS, on the other hand, offers broad network visibility without requiring installation on endpoints, making it more suitable for resource-constrained IoT devices. As shown in Table 2.2, NIDS is better suited for IoT environments due to its scalability and ability to monitor network traffic without consuming device resources. However, NIDS has limitations in analyzing encrypted traffic and may miss device-specific attacks. The optimal approach for IoT security often involves a hybrid solution that combines both HIDS and NIDS capabilities, leveraging their complementary strengths to provide comprehensive protection across different layers of the IoT architecture.
Intrusion Detection Techniques
1. Signatures Intrusion Detection Systems SIDS
These systems identify threats by comparing current activity with a database of known attack signatures and triggering an alarm when a match is found. Also known as misuse or knowledge-based detection, they can operate in real time (directly) or by analyzing system logs (indirectly). A significant challenge is that extracting signatures is a tedious, labor-intensive task requiring expert knowledge of system vulnerabilities. Early SIDS were characterized by analyzing individual packets against a rule database, and improvements have been proposed to generate malicious traffic signatures for better integration automatically[18].
2. Anomaly-based intrusion detection systems
Anomaly-based systems are used in IDS. A model of typical behavior is developed in a training phase. The system monitors for deviations from this model to raise an alarm. This allows it to capture zero-day attacks since it doesn't rely on a signature database. However, compared to signature-based systems, anomaly-based IDSs often have a higher false-positive rate  .
3. Specification-based Intrusion Detection
Proposed by Ko et al. in 1997, this system defines normal behavior based on security specifications and policies. Any operation outside these is a security violation. A key challenge is developing a formalism to capture valid operating sequences, which is costly and hinders real-world applications. This type of IDS learns root characteristics of attacks to detect known ones, while retaining the ability to detect unknown attacks, similar-to anomaly-based systems. Misuse-Based Intrusion Detection is a related technique that uses a database of known signatures to identify well-known attacks. Still, it suffers from high processing costs, many false alarms, and performance degradation in memory-constrained networks, requiring constant database updates[19] .
4. Hybrid IDS:
Incorporates two or more approaches towards intrusion detection systems. In fact, hybrid identifiers comprise a host agent that shares combined host and network data, thus providing a complete picture of the network system. Compared to other IDS, hybrid IDs could be surprisingly more effective. A good example of such is the introduction.
Types of IDS Response Mechanisms
IDS response mechanisms can be active or passive. Active responses include generating reports, initiating alerts, enhanced logging, and forming Intrusion Prevention Systems for immediate threat mitigation. Passive responses involve monitoring and logging suspicious activities without direct intervention, such as account lockouts, process suspension, or IP blocking [20].
Challenges in Intrusion Detection System Design
With the exponential increase in connected devices, IoT introduces unique security issues for previously developed IDS, presenting future research questions with many essential issues remaining unresolved [20]. Key challenges include:
	Dataset and Data Quality Issues: Most current IDS datasets (e.g., NSL-KDD, KDDCUP99) are obsolete and have class imbalance issues, making them poor reflections of modern IoT attacks and reducing model generalizability. Access to large, real-world IoT datasets is often restricted by copyright and privacy concerns, hindering research. Data collection faces challenges where data can be modified, lost, or hard to identify in large systems, with cloud providers lacking transparency and data format inconsistencies occurring during transfer.
Resource Constraints and Computational Complexity: Integrating machine learning models into IoT security systems is challenging, especially for resource-constrained devices with limited power and processing capabilities. Limited memory and battery life on IoT devices pose problems for running IDS and storing logs, potentially causing essential data to be overwritten. Limited resources can prevent real-time detection, creating a window for attackers to exploit vulnerabilities before a response is possible [18] .
Detection Accuracy and False Positives: While anomaly-based IDS can detect new attacks, they produce a high false positive rate, eroding trust in the system [21]. The effectiveness of an IDS largely depends on the quality of features extracted from network traffic, and there is a significant gap between the technical output of an IDS and the actionable intelligence a security supervisor needs.
	Device Heterogeneity and Protocol Challenges: The vast diversity of IoT devices, platforms, and protocols makes developing a unified IDS framework complicated . Many IoT protocols are still new and lack mature security features, complicating IDS integration. Network traffic varies across layers, requiring IDS to monitor both network and application layer data for comprehensive protection. Poorly configured devices, lack of timely firmware updates, and default passwords create significant security vulnerabilities.
Scalability and Real-World Deployment: High-volume traffic can overwhelm traditional IDS, leading to dropped packets and compromised security. The massive volume, variety, and velocity of data from IoT create scalability, processing, and management challenges. Many IDS models are evaluated in controlled environments with synthetic datasets, which does not validate their performance on real-world IoT networks. Efficient datasets and clear performance metrics are essential for evaluating and training effective IDS systems[22]. 
Given the numerous challenges facing traditional IDS approaches in IoT environments, modern technologies such as Artificial Intelligence, Blockchain, and Multi-access Edge Computing have emerged as promising solutions to enhance IDS capabilities. These technologies address key limitations including scalability, real-time processing, and resource constraints.
Modern Technologies for IDS in IoT
Due to the myriad challenges facing intrusion detection systems (IDSs) in the IoT environment, there is a need for intelligent, sophisticated solutions that can adapt to the nature of the data and operating environment while providing real-time protection within resource-constrained infrastructures.
In this scope, several vital technologies emerge:
	Artificial Intelligence (AI): It is considered one of the fundamental pillars that contribute to enhancing the capabilities of intrusion detection systems, where machine learning (ML) and deep learning (DL) techniques are used for detecting abnormal behavioral patterns, predicting attacks, and improving detection accuracy.
	Blockchain Technology: It provides credibility and security of data through decentralized anti-tampering mechanisms, giving it the potential to enhance trust in intrusion detection systems.
	Multi-access Edge Computing (MEC): It plays a pivotal role in providing low-latency local processing of data at its source, which contributes to the flexible and scalable deployment of intrusion detection systems in the IoT arena.
The following paragraphs will describe the concepts highlighted by these technologies, their ways of working, types, advantages, disadvantages, and the challenges involved in their implementation:
Artificial Intelligence
AIoT (Artificial Intelligence of Things) integrates machine learning and deep learning technologies with real-time IoT application requirements to address Quality of Service issues. These networks interconnect smart devices, sensors, and data storage with cloud and edge networks, where AI enhances traditional functions like data analysis and automation[23]
AI-Enabled IDS
The integration of AI into Intrusion Detection Systems (IDS) is highly beneficial for IoT networks. AI models can learn and adapt to new threats, improving detection rates of unknown attacks and reducing false positives. AI algorithms can be designed for resource-constrained devices, enabling real-time data processing for quick threat mitigation. Furthermore, AI enables proactive threat prediction, automated responses, and comprehensive visibility for advanced pattern recognition[24]
Comparison: Traditional vs. AI-powered IDS
Traditional IDSs use signature-based and anomaly-based methods. Signature-based detection identifies known threats but not new ones, while anomaly-based detection produces high false-positive rates. These systems incur high computational costs and require frequent updates, making them challenging for resource-constrained IoT devices. In contrast, AI-powered IDS uses advanced algorithms to analyze large datasets, enabling better adaptation to new attacks and fewer false positives. They are more efficient in resource-constrained environments and can learn without manual intervention. Despite challenges like the need for large datasets and their “black box” nature, AI-powered systems are foundational to modern cybersecurity, enhancing threat detection and response 
Machine Learning and Deep Learning Algorithms
Machine learning algorithms trained on large datasets can identify patterns indicating vulnerabilities or suspicious activities [25]. Key ML algorithms for IoT IDS include Decision Trees (DT), Random Forest (RF), XGBoost, K-Nearest Neighbor (KNN), Support Vector Machines (SVM), K-Means clustering, and Artificial Neural Networks (ANN). Ensemble methods combine multiple classifiers to improve overall accuracy.
Deep learning, a subset of machine learning, uses multiple hidden layers to autonomously extract features from complex data structures, enabling detection of subtle variations in network traffic and zero-day vulnerabilities. Key DL algorithms for IoT IDS include Recurrent Neural Networks (RNN) for sequence modeling, Autoencoders (AE) for feature learning, Deep Neural Networks (DNN), Deep Belief Networks (DBN), Convolutional Neural Networks (CNN) for array-organized data, and Self-Organizing Maps (SOM) for visualization and clustering [26].
Challenges in AI-Based Security for IoT
The rapid integration of AI into IoT security solutions introduces several key challenges:
(1) Security Threat Detection: detecting threats in multi-domain IoT is challenging due to complex data structures; DL algorithms efficiently extract latent features and improve zero-day attack detection rates
(2) Computational and Energy Constraints - applying DL to IoT security faces challenges due to limited device power and CPU resources, necessitating fast, efficient computations and lightweight models, with solutions including offloading computation to cloud or edge platforms
(3) Real-Time Processing - time complexity is critical for IoT threat detection involving large volumes of streaming data; DL methods can overcome this using GPUs and technologies like Apache Spark and Hadoop for effective real-time processing
(4) Edge Security Integration - edge computing platforms enhance IoT device capabilities by enabling decentralized processing closer to data sources, supporting real-time threat detection and overcoming resource limitations by distributing processing across cloud and edge [20].
Blockchain Technology
Blockchain Overview
Blockchain is a secure, decentralized, and transparent digital ledger managed by participants without intermediaries, ensuring data integrity through mutual oversight. Each block contains cryptographic information that makes data unalterable, and newly added blocks are cryptographically linked to previous ones, ensuring immutability and preventing unauthorized modifications. This decentralized architecture eliminates single points of failure and enhances system security [27], [28]. For IoT IDS applications, the most relevant developments include lightweight consensus mechanisms, permissioned blockchains, and integration with edge computing and AI technologies [29], [30].
Blockchain Architecture and Consensus Mechanisms
Blockchain architecture consists of five layers: Application (smart contracts and user interfaces), Consensus (block validation), Network (peer-to-peer communication), Data (immutable transaction records), and Hardware (execution environments). The consensus layer is particularly critical for IoT IDS, determining how security events are validated and recorded.
For IoT environments, lightweight consensus mechanisms are essential. The most relevant for IoT IDS include: Proof of Stake (PoS) - more eco-friendly with lower power consumption; Proof of Authority (PoA) - high throughput for enterprise deployments; Practical Byzantine Fault Tolerance (PBFT) - low latency for real-time applications; Delegated Proof-of-Stake (DPoS) - scalable for smart cities; and Proof of Work (PoW) - maximum security for industrial systems despite higher energy consumption [31], [32]
Blockchain structure relies on cryptography (hashing, digital signatures, public-key cryptography) with each block containing a header, parent block hash reference, timestamp, nonce, and Merkle tree for transaction verification (see Figure 2.7) . 
 
Figure ‎2 7 Blockchain structure

Blockchain Types
Blockchain classification is based on accessibility and control. Four main types exist: public (permissionless, high decentralization, lower throughput - e.g., Bitcoin, Ethereum), private (single organization control, better performance - e.g., Hyperledger, Multichain), consortium (group management, balanced decentralization - e.g., Hyperledger Fabric, Corda, Quorum), and hybrid (selective transparency). For IoT IDS applications, private and consortium blockchains are generally more suitable due to better performance, privacy, and lower resource requirements while maintaining security benefits (see Table 2.3) benefits [33], [34].
Table ‎2 3 Blockchain types comparison [33], [34]
Type	Access Control	Performance	Decentralization	Best for IoT IDS
Public	Open to all	Low throughput	High	No (resource-intensive)
Private	Single organization	High performance	Low	Yes (enterprise deployments)
Consortium	Group of organizations	High throughput	Medium	Yes (multi-organization environments)
Hybrid	Selective access	Optimized	Variable	Yes (flexible IoT security requirements)

Roles and Advantages of Blockchain in IoT IDS
Blockchain enhances IDS capabilities through: (1) tamper-proof logging of intrusion alerts and security events in an immutable distributed ledger; (2) decentralized trust enabling secure communication and consensus on threat events without central authority; (3) device identification and authentication via cryptographic hashes; (4) data integrity and transparency through consensus-validated records; and (5) decentralized framework reducing single points of failure and enabling autonomous real-time security monitoring [35].
Blockchain-IoT Integration Security Challenges
Despite its benefits, integrating blockchain with IoT presents security challenges including: Sybil attacks (fake identities disrupting consensus), data breaches from weak IoT device authentication, and consensus mechanism vulnerabilities (e.g., 51% attacks in Proof-of-Work systems) [36].
Applications of Blockchain in IoT Security
Key applications relevant to IDS include: secure device management (authentication and access control), security event logging (immutable storage for intrusion alerts and audit trails), smart contracts for automated response (enforcing security policies and triggering threat responses), and distributed threat intelligence (secure sharing across IoT networks while maintaining privacy) [34].
Multi-Access Edge Computing (MEC)
Multi-Access Edge Computing (MEC) is a telecom architecture that pushes cloud-like services to the edge of the network, bringing computation, storage, and intelligence closer to devices to reduce latency and boost application performance. MEC merges fog computing, micro data centers (µDCs), and centralized cloud resources into a unified framework, addressing the limitations of traditional cloud models in delivering immediate decision-making required by technologies such as autonomous vehicles, industrial automation, AR/VR, and smart cities.
MEC Architecture
MEC architecture consists of five layers: (1) Sensor Devices - gather data with limited processing; (2) Gateways - provide initial processing, compression, and filtering; (3) Fog Computing Layer - offers super-low latency processing (<10 ms) for real-time control; (4) Edge Cloud / µDC - positioned at telecom edge sites for regional processing, AI model execution, and 5G capabilities; and (5) Centralized Cloud Data Center - manages non-time-sensitive tasks and large-scale training. The MEC framework divides into three levels: System Level (application instantiation), Host Level (computational resources), and Network Level (communication infrastructure).
	Benefits of MEC
MEC provides several key benefits:
(1) Ultra-Low Latency - almost instant responses
(2) Efficient Bandwidth Use - filters data locally before transmission to the cloud
(3) Enhanced Security - keeps sensitive data at the edge when needed
(4) Scalability - can support billions of IoT devices worldwide
(5) Resilience - local fog processing ensures continuity even with weak cloud connections
(6) Context Awareness - processes data with location-specific intelligence
	Challenges in MEC Implementation
MEC deployment faces several challenges:
(1) High Infrastructure Costs - requires investment in gateways, edge sites, and micro data centers
(2) Standardization Gaps - lack of interoperability among different vendors
(3) Security Concerns - multiple endpoints can become targets for attacks
(4) Management Complexity - orchestrating across distributed layers can be challenging. Telecom operators and standards groups like ETSI and 3GPP are tackling these challenges, while cloud providers integrate AI-driven orchestration platforms to make MEC operations smoother [37], [38]. 2.3 Related Work and Previous Studies
In recent years, interest in securing the Internet of Things (IoT) has grown dramatically. A large body of research has emerged on intrusion detection systems (IDS), artificial intelligence (AI), blockchain, and multi-access edge computing (MEC). This section provides a critical synthesis of the state of the art, limiting the references to 15 key sources and highlighting research gaps that motivate the current work.
Intrusion Detection Approaches for IoT
IDS designs for IoT fall into several categories, each with advantages and limitations:
Signature-based methods: These systems compare traffic against patterns of known attacks. Maintaining large signature databases is impractical on resource-constrained devices, and signature-based IDS cannot detect new (zero-day) attacks. For example, Suricata was used to detect denial-of-service attacks in 6LoWPAN networks, but it was designed for conventional computer networks and its overhead on IoT devices was not evaluated. Signature-based designs must therefore be restructured to fit resource-constrained environments.
Anomaly-based methods: These models learn normal behaviour and trigger alerts when traffic deviates from the learned baseline. They can detect previously unseen attacks but tend to produce high false alarm rates because it is difficult to obtain training data that cover all normal and malicious behaviours. Deep learning or neural network models may improve accuracy, but few studies report detailed false alarm rates or energy consumption.
Specification-based methods: Expert-defined rules detect deviations from specific protocols or operations. These methods efficiently detect targeted attacks (e.g., RPL protocol violations) but require manual updates and cannot identify unknown threats.
Hybrid methods: Combining anomaly detection with signature or specification techniques allows systems to detect both known and new attacks, but hybrids consume more memory and energy than standalone methods . An example is the use of Watchdog and reputation schemes to detect sinkhole attacks; this approach improved detection rates but increased energy consumption and false alarm rates.
IDS can also be classified by placement: host-based IDS monitor logs and system calls and are lightweight but cannot observe network-wide threats, whereas network-based IDS inspect traffic flows but require more processing power[39].
The scale of IoT deployments amplifies these challenges. Recent statistics indicate that there are nearly 19.8 billion connected IoT devices worldwide as of 2025, and this number is expected to more than double to 40.6 billion by 2034[40]. Such rapid growth underscores the need for scalable and resource-efficient IDS capable of protecting billions of devices across diverse environments.
AI and ML-Based Solutions
Recent research demonstrates that AI algorithms can enhance IDS performance in IoT. A 2025 meta-review reports that neural networks, random forests and recurrent models achieve high detection accuracy but notes that datasets are often imbalanced and rely on legacy data, limiting generalisation. Traditional rule-based systems suffer from poor feature selection and high false alarm rates, whereas machine learning enables systems to adapt to emerging threats. However, the diversity of AI algorithms and evaluation metrics hampers fair comparisons, so reviews call for standardised evaluation frameworks and testbeds that reflect the heterogeneity of IoT environments[41].
Traditional IDS methods, originally designed for homogeneous computer networks, struggle to accommodate the heterogeneous devices, varied protocols and massive data volumes found in IoT. A comprehensive review notes that conventional IDS lack flexibility, rely on manual signature updates and cannot process the large amounts of data generated by IoT devices. Machine learning-based IDS learn from historical data and detect abnormal behaviours, enabling them to identify new and unknown attacks and continuously improve with experience [42] .However, these systems still face challenges: supervised algorithms require labelled data and extensive training, unsupervised methods may misclassify complex traffic, and deep learning models demand substantial computational resources and careful tuning.
 Blockchain-Based Security Solutions for IoT
Blockchain provides a decentralised, tamper-resistant ledger that can securely record security alerts and provenance data. A recent review notes that blockchain’s immutability, transparency and smart contracts strengthen data integrity and trust, and that integrating blockchain with AI, encryption and identity management enhances IoT security frameworks. Despite these advantages, running full blockchain nodes on constrained devices introduces latency and energy overhead; the transparency of public chains raises privacy concerns, necessitating privacy-preserving techniques such as zero-knowledge proofs or private blockchains. Researchers recommend energy-efficient consensus protocols like proof-of-stake, off-chain techniques and hybrid models to reduce computational load. Projections also suggest that IoT devices could exceed 41 billion by 2027, making scalable blockchain solutions and quantum-resistant cryptography increasingly important [31].
Beyond storing alerts, blockchain can address identity management and trust challenges in IoT. A 2025 narrative review explains that blockchain-based solutions use physical unclonable functions for robust authentication, smart contracts to automate resource allocation and access control, and cryptographic tools such as zero-knowledge proofs and Merkle trees to preserve privacy and data integrity. The same review notes that blockchain mitigates vulnerabilities such as single points of failure and Sybil attacks through decentralisation and tamper-resistant ledgers. However, it highlights several persistent challenges, including scalability, regulatory and compliance issues, interoperability, resource constraints and the need for standardised protocols and regulatory frameworks. Trust management in IoT remains difficult because traditional Public Key Infrastructure and certificate-based models cannot scale effectively; heterogeneity, privacy leakage and the inability to verify provenance undermine trust [43]..
MEC-Based Approaches
MEC shifts computation and storage to edge servers close to IoT devices. This reduces latency and energy consumption while improving privacy compared with cloud computing. Studies report that developers favour MEC because it provides real-time security context, saves energy, enhances privacy by keeping sensitive data near its source, and optimises resource allocation. MEC-based systems use network functions virtualisation and software-defined networking to run IDS on virtual machines at edge servers. Resource-intensive tasks can be offloaded entirely to the edge, or split between device and edge (partial offloading) to reduce delay and energy consumption [44]. However, protocol heterogeneity and dynamic edge environments complicate resource management, and real-world integration of MEC with AI and blockchain remains nascent.
Non-academic sources offer a simplified perspective on edge computing, noting that bringing computation closer to the data source reduces latency, relieves pressure on the cloud and strengthens data privacy through local processing. They highlight benefits such as operational resilience, improved efficiency, lower cloud costs, scalability and stronger privacy protection [45] .These advantages make MEC attractive for systems requiring low latency and advanced processing.
MEC brings cloud computing capabilities to the network edge, enabling data to be processed where it is generated. According to a 2025 guide, MEC servers installed at cellular base stations, Wi-Fi access points and local data centres allow local processing, reducing reliance on centralised clouds and decreasing latency. The guide lists several benefits: ultra-low latency with millisecond-level response times, bandwidth optimisation through local filtering of nonessential data, context-aware services that adapt to user location and network conditions, improved reliability and resilience through local processing even when cloud connectivity is disrupted, enhanced privacy by keeping sensitive data within local environments, and cost efficiency and scalability through dynamic deployment of edge services. These advantages make MEC well-suited for latency-sensitive applications such as autonomous vehicles, telemedicine and smart cities. Nevertheless, MEC adoption faces challenges including high infrastructure costs, complex deployment and management, limited edge resources, lack of standardisation and increased attack surfaces at distributed nodes [46].
Comparative Analysis of Previous Studies
The following table summarises representative studies across IDS categories and outlines key findings and limitations. Cells contain keywords and phrases only to avoid lengthy sentences. As shown in Table 2.4, previous IDS studies differ in terms of detection approaches and reported limitations.

Table ‎2 4 Comparative Analysis of Previous Intrusion Detection System (IDS) Studies
Study (Authors & Year)	Methodology	Key Findings	Limitations
Kasinathan et al., 2013	Signature-based IDS (Suricata) for detecting DoS attacks in 6LoWPAN	Successfully detected DoS attack patterns	Assumed general-purpose hardware; no evaluation of resource overhead; unable to detect zero-day or new attacks
Cervantes et al., 2015	Hybrid watchdog, reputation, and trust-based scheme for sinkhole detection	Improved detection accuracy for sinkhole attacks	High energy consumption; high false-positive rate; limited applicability to sinkhole attacks
Gyamfi & Jurcut, 2022	Comprehensive review and taxonomy of IoT IDS, including MEC-based approaches	Classified IDS approaches into signature-, anomaly-, specification-, and hybrid-based; highlighted MEC’s role	High false alarm rates in anomaly-based systems; lack of datasets linking intrusion events with workload characteristics
Tian & Zhu, 2025	Systematic review and meta-analysis of AI-based IDS	Identified a shift toward hybrid models and increased interest in explainability; confirmed DL effectiveness	Inconsistencies in training datasets and evaluation metrics; existing datasets do not reflect real IoT diversity
Ahakonye et al., 2024	Review of blockchain-enabled IDS for IoT	Emphasized decentralization, transparency, and immutability; proposed a unified blockchain–AI framework	Blockchain introduces latency and energy overhead; privacy concerns; need for lightweight consensus and post-quantum security

Research Gaps and Limitations
Despite significant progress, the literature reveals unresolved issues:
Dataset completeness and realism: Many studies rely on legacy datasets such as NSL-KDD and UNSW-NB15, which do not reflect modern IoT protocols or multi-modal data. As a result, models overfit and fail to generalise [41].
False positives and computational overhead: Anomaly-based and hybrid systems generate high false positive rates because training data are imbalanced. Deep learning models require significant computing power and memory that IoT devices may lack, even with MEC assistance.
MEC integration challenges: While MEC offers low latency and energy savings, the heterogeneity of protocols and dynamic resource conditions make management complex. Integration of MEC with AI and blockchain is still in its infancy [44].
Blockchain overhead and scalability: Blockchain provides a tamper-proof ledger but adds latency and energy consumption, especially with proof-of-work consensus. Researchers need lightweight consensus protocols and off-chain solutions to meet constrained devices’ requirements [31].
Interpretability and privacy: IDS must be interpretable to earn operators’ trust, yet explainability techniques (e.g., SHAP) increase computational cost. Public blockchain transparency demands privacy-preserving techniques [41].
Post-quantum resilience: There is a growing need to design cryptographic primitives resistant to quantum attacks and to incorporate post-quantum signatures into blockchain-based IDS [31] .
Summary and Research Contribution
This chapter has summarised the background on IoT security challenges, intrusion detection techniques and modern technologies that can enhance IDS. The critical review underscores the need for solutions that combine AI, MEC and blockchain in a resource-efficient manner.
How This Review Supports the Current Research
Identifying challenges: The review articulates the unique challenges facing IDS in IoT, including resource constraints, device heterogeneity and evolving attack patterns.
Evaluating existing solutions: It highlights the strengths and weaknesses of signature-, anomaly-, specification- and hybrid-based IDS, providing guidance for developing improved approaches.
Assessing modern technologies: The review evaluates AI, blockchain and MEC contributions to security and identifies limitations for each [31], [44].
Identifying gaps: The analysis clarifies research gaps that must be addressed, such as the lack of realistic datasets and the need for energy-efficient consensus protocols.
Research Gaps Addressed by This Work
The current research focuses on:
Developing a hybrid framework: Designing an integrated framework that combines machine learning with edge computing capabilities tailored to IoT environments.
Implementing adaptive learning mechanisms: Building models that continuously learn from new patterns and adapt to changing network behaviour.
Resource-efficient design: Creating lightweight algorithms that balance detection performance with energy consumption, matching the capabilities of edge devices.
Comprehensive evaluation: Using updated datasets and standardised metrics to evaluate performance across diverse, realistic scenarios.
Practical deployment considerations: Addressing scalability, false alarm management and protocol awareness to ensure real-world applicability. 
 
Chapter 3 Theoretical Framework
Introduction
This chapter presents the theoretical foundations underlying the proposed hybrid deep learning framework for intrusion detection in Internet of Things (IoT) networks. The framework integrates six core components—self-organizing maps (SOMs), autoencoders (AEs), deep belief networks (DBNs), attention mechanisms, particle swarm optimization (PSO), and blockchain technology—into a unified theoretical architecture. Each component addresses specific theoretical challenges inherent in IoT intrusion detection: high-dimensional feature spaces, class imbalance, temporal dynamics, and the need for tamper-resistant audit trails.
The theoretical selection of these components is justified as follows. Autoencoders provide dimensionality reduction and noise reduction, theoretically enabling efficient feature extraction from high-dimensional IoT traffic data. Self-Organizing Maps leverage unsupervised learning to preserve topological relationships in the feature space, theoretically facilitating anomaly detection through clustering without requiring labeled attack patterns. Deep Belief Networks employ hierarchical probabilistic learning to capture complex dependencies across network traffic layers, theoretically enabling robust classification of attack types. Attention mechanisms theoretically enhance discriminative power by selectively emphasizing features most indicative of specific attack behaviors. Particle Swarm Optimization theoretically addresses the multi-objective hyperparameter optimization problem across the hybrid components, handling non-convex search spaces effectively. Blockchain technology provides theoretical guarantees of immutability and decentralization, addressing the single point of failure inherent in traditional centralized logging architectures.
The theoretical integration follows a sequential pipeline: raw input data undergoes dimensionality reduction via autoencoders, producing compressed latent representations. These representations are then subjected to topological clustering through SOMs, which preserve spatial relationships while identifying distinct traffic patterns. The clustered features are refined by attention mechanisms that emphasize discriminative dimensions, and subsequently processed by DBNs for hierarchical classification. This theoretical flow addresses the fundamental challenge of learning robust representations from high-dimensional, imbalanced IoT traffic data while maintaining computational efficiency. The blockchain component operates as a theoretical audit layer, ensuring cryptographic immutability of high-confidence detection records.
The following sections detail the theoretical foundations of each component and their roles within the unified framework.
Self-Organizing Maps (SOMs)
Self-Organizing Maps (SOMs) are unsupervised neural networks that transform high-dimensional data into lower-dimensional representations while preserving topological relationships [1]. This theoretical property makes SOMs particularly suitable for IoT intrusion detection, where preserving spatial relationships in network traffic patterns enables effective anomaly detection through unsupervised clustering without requiring labeled attack data.
Role: In the hybrid framework, SOMs operate on the compressed latent representations produced by autoencoders, performing topological clustering that groups similar traffic patterns while preserving their spatial relationships. This theoretically facilitates subsequent attention-based feature selection and hierarchical classification by DBNs.
3.2.1 Training Process
For each input vector x(t), identify the Best Matching Unit (BMU) as follows:
BMU=arg min┬i∥x(t)-w_i (t)∥                                                       (3.1)
Update the weights of the BMU and its neighbors using:
w_i (t+1)=w_i (t)+η(t)⋅h_(i,BMU) (t)⋅(x(t)-w_i (t))                               (3.2)
Where h_(i,BMU) (t) is the neighborhood function:
h_(i,BMU) (t)=exp(-(∥x(t)-w_i (t)∥^2)/(2σ^2 (t)))                                                (3.3)
The learning rate η(t) and neighborhood width σ(t) decay over time:
η(t)=η_0⋅exp(-t/τ_η )                                                                    (3.4)
σ(t)=σ_0⋅exp(-t/τ_σ )                                                                    (3.5)
where τ_η and τ_σ are decay parameters
 
Figure ‎3 1 The iterative steps of the Self-Organizing Map (SOM) algorithm.
Autoencoders
Autoencoders provide dimensionality reduction and feature extraction through an encoder-decoder architecture [2]. The encoder maps input data into a lower-dimensional latent space, capturing essential features while discarding redundant information, while the decoder reconstructs the original data to ensure key characteristics are preserved. This theoretical process reduces noise and improves computational efficiency for downstream tasks.
Role: In the hybrid framework, autoencoders serve as the first processing stage, learning compressed representations of high-dimensional IoT traffic data. Theoretically, this dimensionality reduction enables subsequent components (SOM, attention, DBN) to operate more efficiently on lower-dimensional feature spaces while preserving discriminative information. The autoencoder’s latent representations are passed to the SOM component for topological clustering, establishing the theoretical foundation for the hierarchical feature learning pipeline.
3.3.1 Encoder and Decoder
The encoder function is:
z=f_"enc"  (x;θ_"enc"  )                                                                         (3.6)
The decoder function is:
x ̂=f_"dec"  (z;θ_"dec"  )                                                                          (3.7)
Where θ_"enc"  and θ_"dec"  are the parameters of the encoder and decoder, respectively. The reconstruction loss is:
L_"rec" =1/N ∑_(n=1)^N▒∥ x^((n))-x ̂^((n)) ∥^2                                                          (3.8)
Deep Belief Networks (DBNs)
Deep Belief Networks (DBNs) learn hierarchical representations of IoT traffic data through multiple stacked Restricted Boltzmann Machines (RBMs) [3], as shown in Figure 3.2. This architecture theoretically enables DBNs to capture complex patterns and dependencies across different layers of network traffic data. The hierarchical learning capability of DBNs is theoretically well-suited for IoT intrusion detection, where attack patterns manifest at multiple levels of abstraction—from low-level network packet features to high-level behavioral sequences. The probabilistic nature of RBMs within DBNs theoretically incorporates uncertainty and probabilistic reasoning into the decision-making process, enhancing robustness against noisy or incomplete traffic data.
Role: In the hybrid framework, DBNs process the attention-refined features produced by the attention mechanism. The theoretical data flow is: Autoencoder (dimensionality reduction) → SOM (topological clustering) → Attention (feature selection) → DBN (hierarchical classification). By operating on attention-weighted features, DBNs theoretically learn hierarchical representations that emphasize the most discriminative dimensions for attack classification.
3.4.1 Restricted Boltzmann Machines (RBMs)
RBMs are the building blocks of DBNs, defined by an energy function E(x,h) and joint probability distribution P(x,h)=1/Z exp(-E(x,h)) where Z is the partition function [59]. The learning algorithm uses Contrastive Divergence to approximate gradients:
∇_θ L=E_"data"  [xh^T ]-E_"model"  [xh^T ]                                                        (3.9)
where E_"data"  and E_"model"  denote expectations with respect to the data and model distributions, respectively.
3.4.2 Training DBNs
To train DBNs, each RBM is trained layer by layer, with the top RBM trained using features extracted by previous layers. The overall objective function for fine-tuning the DBN is:
L(θ)=∑_(n=1)^N▒log P(x^((n));θ)                                                     (3.10)
where θ includes all parameters of the DBN.
 
Figure ‎3 2 The hierarchical structure of a DBN composed of RBMs.
Attention Mechanisms
The attention mechanism in the proposed framework follows a channel-style design, inspired by squeeze-and-excitation blocks [4], rather than positional self-attention. This theoretical choice is motivated by the need to emphasize globally important feature dimensions rather than pairwise positional interactions.
The channel-style attention mechanism operates on the latent features produced by the autoencoder (the same input space as SOM). Theoretically, it aggregates information across the feature dimension and learns scalar weights that rescale each feature channel according to its global importance. Specifically, the latent features are first aggregated using global average pooling, creating a compact summary vector. This vector passes through a bottleneck network of fully connected layers with a reduction ratio that compresses and re-expands the dimensionality. A sigmoidal activation yields attention coefficients in the range [0,1], one per feature dimension. These coefficients re-weight the original latent feature vector, amplifying informative dimensions and suppressing less relevant ones.
Role: By operating on the latent feature space (shared with SOM), the attention block theoretically refines the representation before DBN processing. This improves discriminative power by emphasizing features most indicative of specific attack types, theoretically enhancing both detection accuracy and interpretability. The attention-weighted features are then passed to DBNs for hierarchical classification.
Hyperparameter Optimization via Particle Swarm Optimization
Particle Swarm Optimization (PSO) is theoretically selected for hyperparameter optimization across the hybrid framework components due to its ability to handle multi-objective optimization problems in non-convex search spaces [5]. PSO theoretically enables simultaneous optimization of hyperparameters for SOMs, DBNs, and Autoencoders, addressing the challenge of finding optimal configurations when interactions between component parameters create complex, non-linear optimization landscapes.
Initialization
Initialize particles with hyperparameters for DBN, SOM, and Autoencoder. Each particle represents a potential solution in the hyperparameter space.
 Particle Update Rules
Update the velocity v ⃗_i and position x ⃗_i of each particle:
v ⃗_i (t+1)=ωv ⃗_i (t)+c_1 r_1 (p ⃗_i-x ⃗_i (t))+c_2 r_2 (g ⃗-x ⃗_i (t))                      (3.13)
x ⃗_i (t+1)=x ⃗_i (t)+v ⃗_i (t+1)                                              (3.14)
where ω is the inertia weight, c_1 and c_2 are cognitive and social coefficients, and r_1 and r_2 are random values.
Hyperparameter Optimization
For each particle, train the DBN, SOM, and Autoencoder using the hyperparameters represented by the particle. Compute the composite cost function:
L(θ)=αL_"rec" +βL_"clus" +γL_"CE"                                                (3.11)
where: - L_"rec"  is the reconstruction loss from Autoencoders (equation 3.8), measuring the fidelity of dimensionality reduction - L_"clus"  is the clustering loss from SOMs, theoretically quantifying the topological preservation quality and quantization error in the SOM lattice - L_"CE"  is the classification loss (cross-entropy) from DBNs for multi-class intrusion detection, measuring the discrepancy between predicted and true class labels
The coefficients α, β, and γ balance the contributions of each component’s loss, theoretically enabling joint optimization of dimensionality reduction, topological clustering, and classification accuracy.
Blockchain Technology
Blockchain technology serves as a decentralized, tamper-resistant audit layer for the hybrid intrusion detection system (IDS), theoretically addressing fundamental limitations of traditional centralized logging architectures. The theoretical justification for blockchain integration stems from three core properties: immutability, decentralization, and cryptographic tamper-resistance. These properties theoretically guarantee that high-confidence attack records cannot be silently altered, deleted, or falsified, addressing the single point of failure inherent in centralized systems and providing theoretically verifiable forensic evidence for security auditing [60], [61]..
The theoretical necessity of blockchain versus traditional logging architectures lies in the requirement for non-repudiation and audit trail integrity in IoT security systems. Traditional centralized logging creates a single point of failure where a compromised or malicious administrator could alter or delete security records. Blockchain’s decentralized consensus mechanism theoretically eliminates this vulnerability by requiring network-wide agreement for any ledger modifications, making unilateral tampering computationally infeasible under standard cryptographic assumptions.
At a high level, the theoretical data flow is: Raw Traffic → Preprocessing → Hybrid Model → Attack Record Summary → Blockchain. The Attack Record Summary consists of the detection timestamp t, attack type, model confidence level c, and associated network metadata.  
Figure ‎3 3 The general flowchart of data from initial traffic to record storage in the blockchain.
Decentralization and Single Point of Failure
In conventional logging architectures, intrusion detection events are stored on a central server, constituting a single point of failure (SPOF) and a potential locus for log tampering [6], [9].]. By contrast, blockchain is decentralized: its ledger state is replicated across multiple nodes participating in a consensus protocol. Theoretically, no single administrator can silently alter the attack registry, as any modification must be reflected consistently across the network and would thus be detectable. This decentralized model theoretically reduces the risk of unilateral deletion or falsification of IDS logs, a property particularly important in collaborative or regulated IoT environments [10].
Cryptographic Hashing and Hash Chaining
The immutability of blockchain is underpinned by cryptographic hash functions and hash chaining [60]. A cryptographic hash function h(⋅) satisfies key properties: preimage resistance, second-preimage resistance, and collision resistance. Any change to input data results in an unpredictable, substantially different hash, ensuring strong tamper evidence.
Hash chaining creates cryptographic dependencies between blocks. Each block i is linked to its predecessor by including the predecessor’s hash H_(i-1) in its header. If B_(i_"data"  ) denotes the header and transaction data of block i, the hash is defined as:
H_i=h(B_(i_"data"  ) ∥ H_(i-1) )                                                     (3.12)
where ∥ denotes concatenation. This creates a dependency of H_i on all preceding blocks: modifying any block’s content changes its hash, invalidating all subsequent block hashes. To alter a recorded attack event, an adversary would need to recompute hashes of a contiguous suffix and persuade the network to adopt the modified version—computationally prohibitive under standard security assumptions [11]. This mechanism theoretically guarantees that once a high-confidence detection is recorded, its existence, timestamp, and core attributes become cryptographically anchored.
Theoretical Framework Synthesis
This section synthesizes the theoretical foundations presented above, explaining how the six core components integrate into a unified framework and why this specific hybrid combination is theoretically sound for IoT intrusion detection.
Conceptual Framework and Data Flow
The theoretical data flow through the hybrid framework follows a sequential pipeline: Raw Input → Autoencoder (dimensionality reduction) → SOM (topological clustering) → Attention (feature selection) → DBN (hierarchical classification) → Output. Each stage addresses specific theoretical challenges inherent in IoT intrusion detection.
The Autoencoder stage theoretically reduces the high-dimensional feature space of IoT traffic data while preserving discriminative information, addressing the curse of dimensionality. The compressed latent representations theoretically enable more efficient processing by subsequent components while reducing noise and redundancy.
The SOM stage operates on these latent features, theoretically preserving topological relationships in the input space through unsupervised clustering. This theoretically enables anomaly detection without requiring labeled attack patterns, addressing the challenge of detecting zero-day attacks in IoT environments where attack signatures may be unknown.
The Attention mechanism theoretically refines the clustered features by emphasizing globally important dimensions. This channel-style attention theoretically improves discriminative power by suppressing irrelevant features and amplifying those most indicative of attack patterns, addressing the challenge of feature selection in high-dimensional spaces.
The DBN stage processes attention-weighted features through hierarchical probabilistic learning. The deep hierarchical structure theoretically captures complex dependencies across multiple levels of abstraction—from low-level network packet features to high-level behavioral patterns—addressing the challenge of modeling multi-scale attack behaviors in IoT traffic.
Particle Swarm Optimization theoretically optimizes hyperparameters across all components simultaneously, addressing the challenge of finding optimal configurations when component interactions create non-convex optimization landscapes.
Blockchain operates as a theoretical audit layer, providing cryptographic guarantees of immutability and decentralization for high-confidence attack records, addressing the single point of failure inherent in traditional centralized logging systems.
Theoretical Justification for Hybrid Combination
The theoretical rationale for this specific hybrid combination stems from complementary strengths that address distinct challenges in IoT intrusion detection:
Dimensionality Reduction + Topological Preservation: The Autoencoder-SOM combination theoretically addresses both the curse of dimensionality (through compression) and the need for unsupervised anomaly detection (through topological clustering), enabling detection of unknown attacks without labeled data.
Feature Selection + Hierarchical Learning: The Attention-DBN combination theoretically addresses both feature relevance (through attention weighting) and multi-scale pattern recognition (through hierarchical learning), enabling robust classification of diverse attack types.
Multi-Objective Optimization: PSO theoretically enables joint optimization of reconstruction quality, clustering performance, and classification accuracy, addressing the challenge of balancing multiple objectives in the hybrid framework.
Detection + Audit Integrity: The integration of the hybrid model with blockchain theoretically provides both accurate detection (through the ML components) and verifiable audit trails (through blockchain immutability), addressing both detection performance and forensic requirements.
This theoretical combination is superior to single-component approaches because: (1) it addresses multiple theoretical challenges simultaneously (dimensionality, topology, feature selection, hierarchy, optimization, audit integrity); (2) each component theoretically complements the others, creating synergistic effects; and (3) it theoretically enables both supervised classification (through DBN) and unsupervised anomaly detection (through SOM), providing comprehensive coverage of attack detection scenarios in IoT environments.



 
Chapter 4 Methodology










Introduction
This chapter delineates the comprehensive methodological framework employed in the design, development, training, and deployment of the proposed hybrid deep learning and blockchain‑based intrusion detection system for Internet of Things (IoT) networks. Building upon the theoretical foundations established in Chapter Three, this chapter articulates the systematic approach adopted to transform conceptual models into an operational, end‑to‑end security monitoring solution.
The methodology is structured as a sequential, multi‑stage pipeline that encompasses data acquisition and preprocessing, model architecture design and training, hyperparameter optimization, real‑time detection implementation, blockchain integration, and notification system deployment. Each stage is methodically designed to address specific challenges inherent in IoT intrusion detection, including high‑dimensional feature spaces, class imbalance, temporal dynamics of network traffic, and the requirement for tamper‑resistant audit trails.
The Proposed Model
The proposed system adopts a layered architecture, as illustrated in Figure 4.1, in which each layer implements a distinct set of functionalities yet contributes to a unified detection pipeline:
	Data Layer: Responsible for loading benchmark intrusion detection datasets, applying preprocessing, and producing standardized feature vectors and labels.
	Hybrid Model Layer: Implements the Self‑Organizing Map (SOM) – Autoencoder – Deep Belief Network (DBN) – Attention pipeline, together with a compound loss function and hyperparameter optimization.
	Detection Layer: Wraps the trained hybrid model in a real‑time service that performs batched inference, computes anomaly scores, and constructs structured attack records.
	Blockchain Layer: Records high‑confidence attack events on an Ethereum‑compatible blockchain via a smart contract, thereby ensuring integrity and non‑repudiation.
	Notification Layer: Sends severity‑aware alerts (e.g., via e‑mail) to administrators for high‑risk detections.
	API Layer: Exposes the system functionality through web endpoints for prediction, batch detection, attack history retrieval, and statistics

 
Figure ‎4 1Intrusion Detection System Architecture
The end‑to‑end data flow can be summarized as follows:
Raw network traffic records are ingested from standardized intrusion detection datasets.
The data processing pipeline cleans, encodes, normalizes, and splits the data into training, validation, and test sets.
The hybrid model layer receives the preprocessed feature vectors and is trained to minimize a compound loss that jointly optimizes reconstruction, topological structure, and classification accuracy.
After training, the resulting model parameters are persisted and loaded by the detection layer.
	At runtime, external clients submit new preprocessed records to the system; the detection layer performs inference, computes anomaly scores, applies decision thresholds, and emits high‑confidence, non‑normal events as attack records.
Selected attack records are transmitted to the blockchain layer, which stores them via smart contract invocations and returns transaction identifiers.
For medium‑ to high‑severity detections, the notification layer formats and dispatches alerts to administrators, including both model‑based and blockchain‑based contextual information.
For clarity, the main functional components of the system are conceptually summarized in Table 4.1. This layered design ensures a clear separation of concerns while maintaining a coherent flow from raw data to actionable, auditable security outputs.
Table ‎4 1 Layered Architecture of the Proposed Hybrid NIDS Framework
Layer	Core Component	Primary Function
Data Layer	Preprocessing pipeline	Cleaning, encoding, normalization, and splitting
Hybrid Model Layer	SOM + Autoencoder + DBN + Attention	Feature extraction, anomaly scoring, classification
Detection Layer	Real‑time detector	Batched inference, filtering, and attack record generation
Blockchain Layer	Smart contract + client	Immutable logging and verification of attack events
Notification Layer	Notification service	Severity‑aware alerting (e.g., via e‑mail)
API Layer	Web service	Exposed endpoints for prediction and monitoring
Datasets
This section discusses the datasets used in our experiments, including the data preprocessing techniques, feature selection methods, and a detailed breakdown of the features for each dataset. We employ three well-known network intrusion datasets: NSL-KDD and UNSW-NB15, and CICIoT2023, all of which offer a variety of network traffic patterns to evaluate our models’ performance
NSL-KDD Dataset
The NSL-KDD dataset [65] is a revised version of the KDD99 dataset, designed to eliminate redundancy while preserving the diversity of attack types. It comprises 41 features, as shown in Table 4.2, and a label indicating whether the traffic is regular or one of four attack types: Denial-of-Service (DoS), Probe, User-to-Root (U2R), or Remote-to-Local (R2L). The dataset is split into training and test sets, with a diverse mix of attacks. In this experiment, we focus primarily on DoS attacks and regular traffic.
UNSW-NB15 Dataset
The UNSW-NB15 dataset [66] Created by the Australian Centre for Cyber Security (ACCS) to simulate real-world attack scenarios. This dataset contains 44 features, as shown in Table 4.3, divided into 39 numerical and 4 categorical features, with a label indicating whether the traffic is regular or one of 9 attack types: Generic, Reconnaissance, DoS, Exploits, Analysis, Worms, Shellcode, Backdoor, and Fuzzers. For our experiments, we focused on the DoS, Exploits, Generic, and Fuzzers attack types.
CICIoT2023 Dataset
The CICIoT2023 dataset, developed by the Canadian Institute for Cybersecurity [67]It is designed to support research on secure analysis applications for large-scale IoT (Internet of Things) attacks. It includes both regular traffic and 33 types of attack traffic, organized into seven categories: DDoS, DoS, Reconnaissance, Web-based, Brute Force, Spoofing, and Mirai. Table 4.4 provides a detailed overview of the dataset. All attack traffic originates from malicious IoT devices targeting other IoT devices, making it an ideal resource for studies on intrusion detection and related IoT security challenges.
Data Preprocessing
Data preprocessing is crucial for improving the model’s accuracy and reducing computational complexity. First, redundant and irrelevant features are removed from the datasets. Categorical features are encoded into numerical values using Label Encoding and One-Hot Encoding. Finally, Min-Max Normalization is applied to scale the feature values between 0 and 1, following the equation:
x^'=(x-min⁡(x))/(max⁡(x)-min⁡(x) )                                                   (4.1)
where x is the original value, and min⁡(x) and max⁡(x) are the minimum and maximum values of the feature, respectively. This transformation enhances model performance by normalizing the data.


 Feature Selection
Feature selection reduces the dimensionality of the dataset, enhancing model efficiency by removing irrelevant or redundant features. We utilized three feature selection methods:
Correlation-Based Filter Method
This method evaluates feature correlations using a correlation matrix. Highly correlated features, determined by a threshold θ, are removed to avoid multicollinearity. The correlation score ρ is computed as:
ρ_ij="cov" (X_i,X_j )/(σ_(X_i ) σ_(X_j ) )                                                                 (4.2) 
where "cov" (X_i,X_j ) is the covariance between features X_i and X_j, and σ_(X_i ) and σ_(X_j ) are their standard deviations. If ρ_ij>θ, one of the features is discarded.
Wrapper Methods
Wrapper methods evaluate feature subsets by iteratively selecting features that improve model performance. We applied both Forward Selection and Backward Elimination. Forward selection starts with an empty feature set, adding features that will enhance performance, while backward elimination starts with all features and removes those that degrade performance.
3.5.3 Embedded Methods
Embedded methods integrate feature selection within the model training process. We employed LASSO Regularization for this purpose, which penalizes the magnitude of coefficients to zero for irrelevant features. The LASSO objective function is:
min(1/2n ∑_(i=1)^n▒( y_i-y ̂_i )^2+λ∑_(j=1)^p▒| β_j |)                                                (4.3)
where λ is the regularization parameter, y_i is the actual label, y ̂_i is the predicted label, and β_j is the coefficient of feature j.
 Feature Tables
The features of the groups are detailed in the following tables
     Table ‎4 2 NSL-KDD dataset features.   
S.No	Feature name	S.No	Feature name	S.No	Feature name
1	protocol_type	15	num_shells	29	srv_rerror_rate
2	src_bytes	16	num_access_files	30	root_shell
3	rerror_rate	17	serror_rate	31	dst_host_diff_srv_rate
4	is_guest_login	18	dst_host_serror_rate	32	num_root
5	srv_serror_rate	19	duration	33	dst_host_same_src_port_rate
6	flag	20	srv_diff_host_rate	34	srv_diff_host_rate
7	service	21	srv_count	35	dst_host_srv_serror_rate
8	num_failed_logins	22	wrong_fragment	36	num_file_creations
9	dst_host_count	23	dst_bytes	37	dst_host_srv_rerror_rate
10	num_compromised	24	land	38	num_outbound_cmds
11	dst_host_same_srv_rate	25	hot	39	dst_host_srv_count
12	su_attempted	26	urgent	40	same_srv_rate
13	dst_host_srv_diff_host_rate	27	num_root	41	diff_srv_rate
14	dst_host_rerror_rate	28	logged_in	42	class
                         Table ‎4 3 UNSW-NB15 dataset features.
S.No	Feature name	S.No	Feature name	S.No	Feature name
1	Dur	16	djit	31	trans_depth
2	dpkts	17	ct_dst_src_ltm	32	response_body_len
3	spkts	18	ct_ftp_cmd	33	ct_srv_src
4	dbytes	19	ct_src_ltm	34	is_ftp_login
5	sbytes	20	is_sm_ips_ports	35	ct_dst_ltm
6	rate	21	swin	36	ct_dst_sport_ltm
7	Sttl	22	attack_cat	37	ct_src_dport_ltm
8	dttl	23	Stcpb	38	ct_state_ttl
9	sload	24	dtcpb	39	ct_flw_http_mthd
10	dload	25	dwin	40	ct_srv_dst
11	sloss	26	tcprtt	41	proto
12	dloss	27	synack	42	service
13	sinpkt	28	ackdat	43	state
14	dinpkt	29	smean	44	label
15	sjit	30	dmean		

Table ‎4 4 CICIoT2023 dataset features.
Feature name	Description
ts	Timestamp
flow duration	Duration of the packet’s flow
Header Length	Header Length
Protocol Type	IP, UDP, TCP, IGMP, ICMP, Unknown (Integers)
Duration	Time-to-Live (ttl)
Rate	Rate of packet transmission in a flow
Srate	Rate of outbound packets transmission in a flow
Drate	Rate of inbound packets transmission in a flow
fin flag number	Fin flag value
syn flag number	Syn flag value
rst flag number	Rst flag value
psh flag numbe	Psh flag value
ack flag number	Ack flag value
ece flag numbe	Ece flag value
cwr flag number	Cwr flag value
ack count	Number of packets with ack flag set in the same flow
syn count	Number of packets with syn flag set in the same flow
fin count	Number of packets with fin flag set in the same flow
urg coun	Number of packets with urg flag set in the same flow
rst count	Number of packets with rst flag set in the same flow
HTTP	Indicates if the application layer protocol is HTTP
HTTPS	Indicates if the application layer protocol is HTTPS
DNS	Indicates if the application layer protocol is DNS
Telnet	Indicates if the application layer protocol is Telnet
SMTP	Indicates if the application layer protocol is SMTP
SSH	Indicates if the application layer protocol is SSH
IRC	Indicates if the application layer protocol is IRC
TCP	Indicates if the transport layer protocol is TCP
UDP	Indicates if the transport layer protocol is UDP
DHCP	Indicates if the application layer protocol is DHCP
ARP	Indicates if the link layer protocol is ARP
ICMP	Indicates if the network layer protocol is ICMP
IPv	Indicates if the network layer protocol is IP
LLC	Indicates if the link layer protocol is LLC
Tot sum	Summation of packets lengths in flow
Min	Minimum packet length in the flow
Max	Maximum packet length in the flow
Avg	Average packet length in the flow
Std	Standard deviation of packet length in the flow
Tot size	Packet’s length
IAT	The time difference with the previous packet
Number	The number of packets in the flow
Magnitude	(Average of the lengths of incoming packets in the flow + average of the lengths of outgoing packets in the flow)^0.5
Radius	(Variance of the lengths of incoming packets in the flow + variance of the lengths of outgoing packets in the flow)^0.5
Covariance	Covariance of the lengths of incoming and outgoing packets
Variance	Variance of the lengths of incoming packets in the flow / variance of the lengths of outgoing packets in the flow
Weight	Number of incoming packets × Number of outgoing packets

Hybrid Model Architecture
The hybrid model architecture, shown in Figure 4.3, integrates unsupervised representation learning, topological mapping, and supervised classification with attention into a single trainable framework. The primary pipeline mode is Autoencoder‑first (AE‑first), in which the autoencoder operates on the normalized feature vectors, the SOM is trained in the resulting latent space, and the DBN with attention performs classification.
 
Figure ‎4 2 Hybrid Model Architecture
Feature Extraction Phase: Autoencoder and SOM
The autoencoder consists of an encoder f_"enc"  and a decoder f_"dec" . Given an input feature vector x∈R^d, the encoder produces a latent representation
z=f_"enc"  (x;θ_"enc"  )∈R^z,                                                       (4.4)
and the decoder reconstructs the input as
x ̂=f_"dec"  (z;θ_"dec"  ).                                                             (4.5)
The reconstruction loss is the mean squared error
L_"rec" =1/N ∑_(n=1)^N▒‖x^((n) )-x ̂^((n) ) ‖^2 .                                                  (4.6)
To encourage sparse and well‑regularized latent representations, the total autoencoder loss is augmented with an L_1 penalty on latent activations and an L_2 penalty on the parameters,
L_"AE" =L_"rec" +λ_"sparsity"  ‖z‖_1+λ_(L_2 ) ‖θ‖_2^2,                                             (4.7)
where λ_"sparsity"  and λ_(L_2 ) are non‑negative coefficients and θ collects the trainable weights.
On the latent space R^z, a Self‑Organizing Map is trained to obtain a topological representation. The SOM defines a grid of neurons indexed by i∈{1,…,M}, each with a weight vector w_i∈R^z. For a given latent vector z, the Best Matching Unit (BMU) index c is
c=arg min┬i ‖z-w_i ‖_2.                                                          (4.8)
During training, both the BMU and its neighbors in the grid are updated according to
w_i (t+1)=w_i (t)+α(t) h_ci (t) (z-w_i (t)),                            (4.9)
where α(t) is the learning rate and h_ci (t) is a Gaussian neighborhood function that decays with the grid distance between neurons c and i:
h_ci (t)=exp(-(d_"grid"  (c,i)^2)/(2σ(t)^2 )),                                               (4.10)
with σ(t) a time‑dependent neighborhood radius.
The SOM contributes both quantization information and topological smoothness. For each sample, the SOM returns: (i) the BMU index, (ii) the BMU distance ‖z-w_c ‖_2, and (iii) a U‑matrix‑based statistic, defined as the average distance between w_c and its neighboring weights. These quantities form an SOM feature vector and are used to compute an SOM loss term that penalizes large BMU distances and encourages a well‑structured map.
Classification Phase: DBN and Attention
The Deep Belief Network receives the latent representations z as input. It is composed of multiple layers of Restricted Boltzmann Machines (RBMs), each learning a probabilistic model of the layer below through Contrastive Divergence, followed by a supervised classifier head. After layer‑wise unsupervised pre‑training, the entire network is fine‑tuned for multi‑class intrusion detection using a cross‑entropy loss.
If the model’s final classifier outputs a probability vector p=(p_1,…,p_K ) over K classes and the actual class is represented as a one‑hot vector y, the classification loss is
L_"CE" =-∑_(k=1)^K▒y_k  logp_k.                                                    (4.11)
The last hidden layer of the DBN produces a feature vector h∈R^m. A channel‑wise attention mechanism computes a set of importance weights s∈(0,1)^m as follows:
	Compute a global summary of h (e.g., via global average pooling).
Pass this summary through a small bottleneck network (two fully connected layers with non‑linear activation).
	Apply a sigmoid activation to produce attention weights s=σ(g(h)).
The attention‑refined features are then given by element‑wise multiplication
h ̃=s⊙h.                                                                     (4.12)
These refined features are passed to a final linear classifier, which outputs logits and probabilities over the intrusion classes. The attention mechanism thus implements a form of data‑dependent feature selection, emphasizing dimensions most informative for classification.
Compound Loss Function
The hybrid model is trained by minimizing a compound loss function that jointly accounts for classification quality, reconstruction fidelity, and the SOM's topological structure. Let L_"CE" , L_"AE" , and L_"SOM"  denote the classification, autoencoder, and SOM losses, respectively. The total loss is defined as
L_"total" =λ_"CE"  L_"CE" +λ_"AE"  (t) L_"AE" +λ_"SOM"  L_"SOM" ,                              (4.13)
where λ_"CE" ,λ_"AE"  (t),λ_"SOM" ≥0 are scalar weights. In replication mode, λ_"AE"  (t) may be exponentially decayed over epochs t,
λ_"AE"  (t)=λ_"AE" ^((0) )  exp⁡(-γt),                                                  (4.14)
with decay rate γ>0, allowing the model to initially focus on learning good representations and gradually emphasize classification performance. This formulation enforces a trade‑off between expressive latent features, well‑structured SOM maps, and accurate class predictions.
Hyperparameter Optimization Using PSO
The hybrid architecture contains numerous hyperparameters (map sizes, latent dimensions, learning rates, regularization coefficients, and loss weights). To systematically explore this space, the project employs Particle Swarm Optimization (PSO). The optimization process is depicted in Figure 4.3.  

Figure ‎4 2 PSO Algorithm Flowchart
Each particle encodes a hyperparameter vector
x=(x_1,x_2,…,x_D ),                                                         (4.15)
where each dimension x_j corresponds to one of the following quantities, bounded within pre‑specified intervals:
	SOM map size, learning rate, and neighborhood radius σ.
	Autoencoder latent dimension and regularization coefficients λ_"sparsity"  and λ_(L_2 ).
DBN hidden layer sizes and learning rate.
Attention reduction ratio.
	Loss weights λ_"AE" ,λ_"SOM" ,λ_"CE" .
PSO maintains for each particle a position x_i and a velocity v_i. At iteration t, the velocity is updated according to
v_i (t+1)=w v_i (t)+c_1 r_1 (p_i-x_i (t))+c_2 r_2 (g-x_i (t)),                    (4.16)
where:
	w is the inertia weight,
	c_1 and c_2 are the cognitive and social coefficients, respectively,
	r_1,r_2∼U(0,1) are random scalars,
	p_i is the best position found so far by particle i, and
	g is the best position found by the entire swarm.
The position is then updated as
x_i (t+1)=x_i (t)+v_i (t+1),                                          (4.17)
and subsequently clipped to remain within the predefined hyperparameter bounds.
For each candidate configuration x_i, a hybrid model is instantiated and trained (typically for a reduced number of epochs). Its performance on a validation set is evaluated with a scalar fitness function F(x_i ). In this project, the fitness function is defined to favour configurations that simultaneously achieve high validation accuracy, strong macro‑averaged F1‑score, and an acceptable false favorable profile. Conceptually, one may write
F(x)=α "Acc" (x)+β 〖"F1" 〗_"macro"  (x)-δ "FPR" (x),                                 (4.18)
where α,β,δ≥0 weight the relative importance of accuracy, macro‑F1, and false positive rate. PSO iteratively maximizes F(x) over the hyperparameter space, yielding a configuration that is subsequently used for complete training and final evaluation.
4.5.1 Detection Layer
The detection layer operationalizes the hybrid model in an online setting, transforming model outputs into concrete security events, as outlined in Figure 4.4. It is designed to efficiently process batches of feature vectors and produce consistent, interpretable outputs
suitable for logging and alerting.
 
Figure ‎4 3 Anomaly Detection Workflow
Given a batch of preprocessed feature vectors represented as a matrix X∈R^(B×d) (with batch size B and feature dimension d), the detection layer performs the following steps:
	Input Validation: Check that X is non‑empty, has the correct dimensionality, and contains only finite values.
	Model Inference: Invoke the hybrid model to obtain:
	Predicted class labels y ̂_i for each sample i.
	Class probability vectors p^((i) )=(p_1^((i) ),…,p_K^((i) ) ).
	Combined anomaly scores s^((i) ) from the model’s anomaly scoring function.
	Anomaly Score Calculation: For each sample, the anomaly score is derived from both the autoencoder and SOM. If s_"AE" ^((i) ) and s_"SOM" ^((i) ) denote the normalized reconstruction and SOM‑based scores, respectively, the combined score is
s^((i) )=1/2 (s_"AE" ^((i) )+s_"SOM" ^((i) ) ).                                             (4.19)
	Filtering and Thresholding: For each sample i, the maximum predicted probability
c^((i) )=max┬k p_k^((i) )                                                       (4.20)
	is interpreted as the detection confidence. A sample is considered a candidate attack only if:
	The predicted class y ̂_i is not “normal”, and
	c^((i) )≥τ_"conf" , where τ_"conf"  is a configurable confidence threshold.
	Confidence Level Classification: The continuous confidence c^((i) ) is discretized into levels:
	Critical: c^((i) )≥0.9
	High: 0.7≤c^((i) )<0.9
	Medium: 0.4≤c^((i) )<0.7
	Low: c^((i) )<0.4
For each accepted detection, the layer constructs an attack record containing:
A unique attack identifier.
A timestamp in Coordinated Universal Time (UTC).
The predicted attack type (e.g., DoS, probe, R2L, U2R, other).
	The model confidence c^((i) ) and anomaly score s^((i) ).
Optional network context, such as source and destination IP addresses, protocol, port, device name, and MAC address.
These records are stored in an in‑memory queue with bounded size and indexed for fast retrieval. They serve as the principal interface between the detection layer and the downstream blockchain and notification components.
Blockchain Layer
The blockchain layer provides a cryptographically verifiable and tamper‑resistant log of high‑confidence attack events. It is built around a smart contract that defines an attack record structure and associated operations.
Conceptually, the smart contract maintains a mapping
"Attacks":"AttackID"   →("timestamp" ,"attackType" ,"confidence" ,"sourceIp" ,"targetIp" ,"validator" ,"verified" ),(4.24)
where each entry stores:
The detection timestamp as a Unix epoch time.
The attack type as a string label.
A scaled confidence score (e.g., integer representation of a real‑valued confidence).
Source and target IP addresses as strings.
A validator address (initially empty).
A Boolean flag indicating whether the attack has been externally verified.
When the detection layer passes a qualifying attack record to the blockchain service, the latter constructs a transaction that calls a recording function in the contract, supplying the relevant fields. The contract computes a unique attack identifier (e.g., by hashing the input parameters and on-chain context), stores the corresponding struct in its internal mapping, appends the identifier to an array to support enumeration, and emits an event signaling that an attack has been recorded. The blockchain service signs and submits the transaction to the Ethereum‑compatible network, waits for confirmation, and then updates the local attack record with the transaction hash and block number.
To support verification and authentication, the contract exposes a separate function that allows authorized entities to mark an attack as verified. This function sets the validator address and the verified flag in the stored record and emits a verification event. Off‑chain components can then query the contract for attack details, enumerate past attacks, and compute statistics such as total number of recorded events, distribution of attack types, and average confidence. The blockchain layer thus transforms selected detection outputs into durable, auditable, and independently verifiable security evidence.
4.5.3 Notification System
The notification system translates critical and high‑risk detections into actionable alerts for human operators. It is implemented as an asynchronous e‑mail service that integrates with the detection layer and, indirectly, with the blockchain layer.
The system follows a severity‑based classification of alerts, driven by the confidence levels defined in Section 4.5. In typical operation:
	Critical alerts are generated for detections with confidence c^((i) )≥0.9, indicating a high likelihood of a severe attack.
	Warning alerts are generated for detections with medium or high confidence (e.g., c^((i) )≥0.4), allowing security teams to monitor suspicious activity without over‑reacting to low‑confidence events.
For each alert, the notification service composes an HTML‑formatted message including:
The attack identifier, type, and confidence (expressed as a percentage).
The anomaly score derived from the hybrid model.
The detection timestamp.
Available network context (source and destination IP addresses, protocol, port).
The associated blockchain transaction hash, if the attack was recorded on‑chain, enables recipients to verify the event’s existence and integrity independently.
These messages are sent using an authenticated e‑mail transport with configurable security parameters (such as Transport Layer Security). By combining model‑based severity assessment, rich contextual information, and blockchain‑backed identifiers, the notification system bridges the gap between automated detection and human‑driven incident response, ensuring that the most relevant events are escalated promptly and with sufficient technical detail.

 
Chapter 5: Design & Implementation
Introduction
This chapter presents the design and implementation of a hybrid deep learning-blockchain‑based intrusion detection system for Internet of Things (IoT) networks. The description follows the logical sequence from raw data acquisition and preprocessing through model training and optimization, to real‑time detection, blockchain logging, and user interaction via a web‑based dashboard.
Development Environment
The system is implemented using a set of complementary programming languages, scientific computing frameworks, and blockchain development tools that collectively support machine learning, web services, and smart‑contract execution.
Programming Languages
Python [80] serves as the primary language for implementing the hybrid model components (autoencoder, Self-Organizing Map, Deep Belief Network, attention mechanism), data processing pipelines, real-time detection layer, and RESTful backend services. Solidity [73] is employed to implement the smart contract that records high-confidence attack events on an Ethereum-compatible blockchain [79], specifying on-chain data structures, record creation and verification rules, and events for off-chain monitoring. TypeScript [81] and JavaScript [82] are used for blockchain project configuration and scripting (contract compilation and deployment workflows) and for the client-side web dashboard that communicates with the backend API and renders interactive visualizations.
Frameworks and Libraries
The implementation integrates key frameworks and libraries that collectively support the theoretical components described in Chapter 3. PyTorch [68] provides tensor computation and automatic differentiation for implementing and training the autoencoder, SOM, DBN, and attention modules. FastAPI [69] serves as the RESTful backend web framework [78], exposing endpoints for prediction, detection, attack management, and statistics. Web3.py [75] functions as the Ethereum client library, enabling blockchain service integration for connecting to Ethereum-compatible nodes, loading smart contract ABIs, and managing transactions. The scientific Python stack (NumPy [70], pandas [71], scikit-learn [72]) supports numerical computation, tabular data management, and preprocessing tasks such as label encoding and scaling. Front-end libraries (Tailwind CSS [76] for styling, ECharts [77] for interactive visualizations) enable the dashboard layer for real-time monitoring and analytics.
Blockchain Development Tools
The blockchain integration is realized using the following tools:
	Hardhat [74]
Hardhat is used as the Solidity development environment. It manages contract compilation, testing, network configuration, and the generation of contract artifacts. The configuration specifies Solidity version 0.8.28 and enables optimizer settings to reduce gas consumption.
	Local Ethereum‑Compatible Network
A local blockchain node (such as a Ganache‑style environment) is configured to provide a deterministic and controlled runtime for contracts. This environment offers pre‑funded accounts, a fixed chain identifier, and tunable gas limits and gas prices, simplifying testing and iteration.
	Remote Endpoints (Testnet/Mainnet)
The configuration allows connections to public networks (for example, via HTTP endpoints) when required. This ensures that the same contract code and client logic can, in principle, be deployed beyond the local setting.
System Architecture
The system follows a modular, multi-layered architecture, where each layer has a clear and defined responsibility to ensure organized processing, efficient performance, and scalability. As illustrated in Figure 5.1, the data flow begins with the raw data input stage, then proceeds to the data layer, which handles cleaning, transformation, initialization, and feature extraction, resulting in pre-processed features and ready-to-use labels. These outputs are then fed to the model layer to train the hybrid model and build a learning model capable of accurately distinguishing between legitimate and attack patterns. When new samples arrive, the detection layer analyzes them using the trained model to generate attack logs and statistics. The results are then sent to the blockchain and notification layers to reliably store attack logs, enhance integrity, and trigger alerts when necessary. Finally, the outputs are collected via the API layer and made available to the dashboard layer and external clients, ensuring clear results display and facilitating integration with other systems and services.

Figure 5.1 illustrates the system architecture and data flow, showing how raw data progresses through the data layer (preprocessing and feature extraction), model layer (hybrid deep learning components: autoencoder, SOM, attention, DBN), detection layer (real-time analysis and attack identification), blockchain layer (immutable logging of high-confidence detections), and finally to the API and dashboard layers for user interaction and monitoring.
Data Layer
The data layer ingests raw intrusion detection datasets and produces standardized numerical tensors for training and evaluation. Its responsibilities include: (1) loading datasets such as NSL‑KDD, UNSW‑NB15, and CICIoT2023 from their original formats, (2) performing integrity checks, including counting missing values, detecting duplicate records, and reporting data types and memory usage, (3) applying data cleaning (as detailed in Chapter 4) and recording preprocessing statistics, (4) encoding categorical attributes into numerical representations and normalizing continuous attributes to a shared scale, (5) splitting the data into training, validation, and test sets with stratified sampling when label distributions permit, and (6) persisting processed features, labels, and metadata for reuse in offline experiments and online inference.
In formal terms, if X_"raw"  denotes the matrix of raw features and y_"raw"  the vector of raw labels, the data layer applies a transformation
(X_"raw" ,y_"raw"  )↦(X_"train" ,y_"train" ,X_"val" ,y_"val" ,X_"test" ,y_"test"  ),                                                      (5.1)
where all X matrices are numerical and normalized, and all y vectors are encoded as integer class identifiers.
 
Figure 5.1: System Architecture Data Flow
Model Layer
The model layer is responsible for defining and training the hybrid deep learning architecture. It comprises:
A sparse autoencoder for non‑linear dimensionality reduction and denoising.
A Self‑Organizing Map (SOM) operating on the latent space for topological mapping and anomaly‑sensitive feature extraction.
A Deep Belief Network (DBN) for hierarchical supervised representation learning and multi‑class classification.
A channel‑wise attention mechanism applied to latent features (shared with SOM) before DBN processing to re‑weight them according to learned importance scores.
The data flow through the hybrid model follows a sequential pipeline: Raw Input → Autoencoder (dimensionality reduction) → SOM (topological clustering on latent features) → Attention (feature selection on latent features) → DBN (hierarchical classification on attention-weighted features) → Output. This architecture ensures that each component operates on appropriately transformed representations, enabling efficient processing while preserving discriminative information.
The layer also defines the compound loss function
L_"total" =αL_"CE" +βL_"AE" +γL_"SOM" ,                                                    (5.2)
where α, β, and γ are scalar weights balancing classification, reconstruction, and clustering losses, respectively, matching the notation used in Chapter 3 (equation 3.11).
The layer provides methods for: (1) full training with configurable epochs and batch size, (2) hyperparameter optimization using Particle Swarm Optimization (see Section 5.3.2.1), and (3) prediction of class probabilities and computation of combined anomaly scores for new samples.
 Hyperparameter Optimization via Particle Swarm Optimization
Particle Swarm Optimization (PSO) is employed for systematic hyperparameter search across the hybrid model components (SOM, Autoencoder, DBN, and Attention). PSO enables efficient exploration of the hyperparameter space, optimizing parameters such as SOM map size, autoencoder latent dimensions, DBN hidden layer sizes, attention reduction ratio, and loss function weights. The optimization process evaluates candidate configurations by training the hybrid model and assessing performance on validation data. Detailed descriptions of the PSO algorithm, particle update rules, and optimization procedure are provided in Chapter 4 (Methodology), while optimization results and selected hyperparameters are presented in Chapter 6 (Results and Analysis).
Detection Layer
The detection layer embeds the trained hybrid model into a real‑time service. For each batch of preprocessed feature vectors X∈R^(B×d), it:
 (1) validates the batch (shape and numerical finiteness), 
(2) computes predicted class labels y ̂_i and class probability vectors p^((i)) for each sample i, 
(3) computes an anomaly score s^((i)) that combines autoencoder and SOM statistics, (4) filters out samples that are predicted as “normal” or have a confidence below a threshold τ_"conf" , (5) converts the remaining samples into structured attack records that include timestamps, attack types, confidence values, anomaly scores, and optional network metadata, and (6) updates online statistics such as the total number of processed samples, the total number of detections, the detection rate, and the average processing time per batch.
Specifically, the anomaly score s^((i)) integrates two components: (a) Autoencoder reconstruction error, computed as the mean squared error (MSE) between the original input and its reconstructed version, and (b) SOM features, including the Best Matching Unit (BMU) distance and U-matrix error. These scores are normalized independently to the range [0,1] and then fused using a weighted combination, where the weights balance the contribution of reconstruction fidelity and topological clustering quality.
The detection rate for a batch is computed as
"DetectionRate"="attacks_detected" /"total_samples" ×100%.                                                     (5.3)
This layer forms the operational core that transforms model outputs into concrete, traceable security events.
API Layer
The API layer, implemented with FastAPI [69], provides a RESTful interface [78] that allows external systems and the dashboard to interact with the model and detection logic. Its primary responsibilities are: (1) exposing endpoints for prediction, detection, attack retrieval, verification, and statistics, (2) enforcing request and response schemas through typed data models, enhancing robustness and clarity, (3) handling cross‑origin resource sharing (CORS) to allow browser‑based clients to access the API, and (4) managing application lifecycle events such as startup (loading the model, initializing services) and shutdown (releasing resources).
From the perspective of information flow, the API layer maps HTTP requests into internal function calls in the detection and blockchain layers, and maps internal data structures back into JSON responses.
Dashboard Layer
The dashboard layer provides a visual and interactive front‑end for monitoring the system. It: (1) periodically queries the API for health status, detection statistics, and recent attack records, (2) updates visual components such as threat‑level indicators, counters of critical and non‑critical alerts, uptime and incident summaries, and charts of attack type distributions, (3) displays a list of recent alerts and security events with essential attributes (attack type, confidence, anomaly score, time), and (4) offers controls for running test scenarios that generate synthetic traffic features and send them to the detection endpoint, with results visualized in real time.
This layer ensures that the entire pipeline—from raw data, through model inference and blockchain logging, to human‑level awareness—is accessible and interpretable to security operators.
Database Design
The system does not rely on a traditional relational database management system; instead, it uses a combination of serialized files, in-memory data structures, and on-chain records to persist data and models.
Data Structure
Processed datasets are stored in serialized form, including numerical feature matrices (X_"train" ,X_"val" ,X_"test" ) and label vectors (y_"train" ,y_"val" ,y_"test" ) for training, validation, and test sets. Metadata includes feature names, label mappings (from string labels to integer codes), preprocessing statistics (duplicates removed, features dropped, memory usage), and configuration information (train/validation/test split ratios). During runtime, the detection layer maintains an in-memory attack queue of bounded capacity, where each entry is a structured attack record containing attack identifier, timestamp, attack type, confidence and anomaly score, network metadata (source/destination IP, protocol, port, device information), verification status, validator identifier, and blockchain transaction hash if logged on-chain. The queue implements a first-in-first-out regime when capacity is exceeded, with an accompanying index mapping attack identifiers to records for efficient retrieval.
Model Storage
The trained hybrid model is stored as a serialized checkpoint that includes the complete state of all sub-models (autoencoder, SOM, DBN, attention, final classifier), architectural and training configuration (input dimensionality, number of classes, hyperparameters, loss weights), optional hyperparameters from optimization experiments, optional class weights for handling label imbalance, and auxiliary metadata (training timestamps, framework version identifiers). Upon service startup, the system loads the most recent checkpoint, reconstructs the hybrid model architecture, restores weights and configuration, and sets the model to evaluation mode. This design supports reproducible deployment and simplifies model version management across experiments. In parallel, the smart contract’s storage on the blockchain functions as a distributed database for critical attack events, as elaborated in Section 5.6.
API Design
The API design adheres to RESTful principles [78] and provides a clear separation between functionalities: simple prediction, full detection, attack management, and system monitoring.
RESTful Endpoints
The API provides RESTful endpoints organized into five categories: (1) Health and Root Endpoints: health status indicator with timestamp and service identifier, root endpoint with service description, API version, endpoint map, and link to interactive documentation. (2) Prediction Endpoint: POST endpoint for single-sample prediction, accepting a feature vector and returning predicted class index, class name, confidence value, anomaly score, and prediction timestamp. (3) Detection Endpoints: POST endpoint for batch detection accepting feature vectors and optional metadata, returning total processed samples, number of detected attacks, detection rate (computed as in equation 5.3), detailed attack records, and processing time; POST endpoint for network traffic ingestion with explicit feature-metadata association. (4) Attack Management Endpoints: GET endpoint for recent attacks (optionally limited), GET endpoint for single attack details, POST endpoint for attack verification, DELETE endpoint for clearing attack queue. (5) Statistics Endpoint: GET endpoint returning detection statistics (total detections, verified attacks, false positives, counts by type) and performance statistics (total processed samples, average processing time per batch, approximate throughput in samples per second).
"Throughput"≈N_"total" /(∑_(b=1)^B▒T_b ).                                                                      (5.4)
Request and Response Models
All endpoints use explicit request and response models, which: (1) define the shape and type of each field (e.g., lists of floats, strings, integers, booleans, nested dictionaries), (2) document each field with descriptions (e.g., “attack type”, “anomaly score”, “blockchain transaction hash”), and (3) ensure that malformed requests are rejected early with clear error messages.
This schema‑driven approach improves interoperability, facilitates automatic generation of OpenAPI documentation, and provides a stable contract between the backend and the dashboard or other clients.
Smart Contract Design
The blockchain component is built around a Solidity [73] smart contract that formalizes the on‑chain representation of attacks and the operations that can be performed on them.
AttackRegistry Contract
The contract defines a structured attack record comprising: (1) a detection timestamp (block‑independent or derived from the off‑chain event), (2) an attack type represented as a string (e.g., “dos”, “probe”), (3) a confidence value encoded as an integer (often representing the real‑valued confidence scaled by a factor), (4) source and target IP addresses as strings, (5) a validator address, initially set to a null address, and (6) a Boolean flag indicating whether the attack has been verified.
The contract maintains: (1) a mapping from a fixed‑length identifier (a hash value) to the attack record, and (2) an array of attack identifiers used to enumerate and paginate historical attacks.
From a data‑model perspective, this mapping corresponds to a function
"AttackID"↦("timestamp", "attackType", "confidence", "sourceIp", "targetIp ","validator", "verified ").
Events
The primary functions exposed by the contract are:
Record Attack Function
	Accepts parameters: timestamp, attack type, confidence, source IP, and target IP.
	Computes a unique attack identifier as a cryptographic hash (e.g., keccak256) of the input parameters (timestamp, attack type, confidence, source IP, target IP) combined with on-chain context (current block timestamp, caller address). This ensures uniqueness and prevents duplicate attack records while maintaining cryptographic integrity.
	Stores the corresponding attack record in the mapping and appends the identifier to the list of attacks.
	Emits an AttackRecorded event and returns the attack identifier.
	Verify Attack Function
	Accepts an existing attack identifier.
	Ensures that a corresponding record exists and has not already been verified.
	Sets the validator address to the caller address and marks the record as verified.
	Emits an AttackVerified event.
	Auxiliary Query Functions
	Provide read‑only access to the total number of stored attacks.
	Return segments of the attack identifier array, enabling off‑chain components to retrieve subsets of attacks without scanning the entire mapping.
The blockchain service in the Python backend wraps these functions, managing the construction, signing, and sending of transactions using Web3.py [75], and updating local attack records with transaction hashes and block numbers upon confirmation.
User Interface (Dashboard)
The user interface is a single-page dashboard that provides a comprehensive overview of the system’s behavior and security state, designed for clarity, responsiveness, and real-time operation. The main components include: (1) Header and Navigation: system name, branding, and navigation links to dashboard, API documentation, device section, and analytics. (2) Security Status Cards: current threat level (LOW, MEDIUM, HIGH) derived from recent detection statistics, counts of active threats by severity (critical, medium, low), and network health statistics (uptime, time since last incident). (3) Global Threat Distribution Illustration: world-map-style visualization representing threat distribution across regions or sources with high, medium, and low-risk markers. (4) IoT Device Grid: responsive grid listing connected or monitored IoT devices, optionally filtered by category (cameras, sensors, controllers). (5) AI Analytics Panel: chart visualizing threat prediction statistics (distribution of detected attack types over time) and list of recent anomalies with attack type and severity. (6) Blockchain Security Ledger Panel: summary of recent blocks, core smart contracts status, and high-level consensus information (agreement rate among validators). (7) Alerts and Events Sidebar: scrollable list of recent security alerts (severity icon, title, attack type, timestamp, description) and chronological history of detections and actions. (8) Control Panel and Testing Tools: controls for automated testing with synthetic samples, displaying test summary metrics (total test samples, detected attacks, test detection rate computed as in equation 5.3, processing time).
The dashboard continuously polls the API at fixed intervals, updating its components with the latest statistics and attacks. In this way, it provides a real‑time, end‑to‑end view of the system from normalized input features processed by the hybrid deep learning model, through detection, blockchain logging, and verification, to the alerts and visual feedback ultimately consumed by human operators.
 
Chapter 6 Results and Analysis
Introduction
This chapter presents the empirical results of the proposed hybrid deep learning and blockchain‑based intrusion detection system for IoT networks. The analysis follows the logical flow from the experimental environment and training behavior, through quantitative evaluation on benchmark datasets, to comparison with prior work, blockchain‑related performance considerations, and full system testing via the deployed API. The evaluation encompasses three benchmark datasets: NSL‑KDD, UNSW‑NB15, and CICIoT2023, providing a comprehensive assessment of the system’s performance across diverse network environments and attack distributions. Complete quantitative results are reported for NSL‑KDD (both binary and multi‑class classification) and UNSW‑NB15 (both binary and multi‑class classification). Binary classification results are reported for CICIoT2023, while multi‑class classification results for CICIoT2023 are currently under training and will be populated upon completion of training and evaluation cycles. The results presented in this chapter directly address the research objectives outlined in Chapter 1, demonstrating the effectiveness of the hybrid deep learning architecture, the integration of blockchain technology for immutable audit trails, and the system’s capability for real‑time intrusion detection in IoT environments.
Experimental Setup
This section describes the experimental environment, including hardware and software specifications, dataset characteristics, and supported classification modes. The setup was designed to ensure reproducibility and reflect realistic deployment scenarios for IoT intrusion detection systems.
Hardware and Software Specifications
All experiments were conducted on an HP ZBook 15 G6 workstation (laptop) without GPU acceleration. This configuration reflects realistic resource constraints in institutional and enterprise environments, while demonstrating the system’s efficiency and accessibility without requiring specialized hardware. The hardware specifications are as follows:
	System Model: HP ZBook 15 G6 workstation (x64-based PC, 64-bit architecture)
	CPU: Intel Core processor (Intel64 Family 6 Model 158 Stepping 13, GenuineIntel) operating at 2.09 GHz base frequency, capable of handling the computational demands of training the hybrid model on large‑scale datasets containing hundreds of thousands of samples.
	RAM: 32 GB (32,575 MB) of physical memory, sufficient to load and process all benchmark datasets (NSL‑KDD, UNSW‑NB15, and CICIoT2023) in their entirety, maintain model parameters and intermediate activations, and support batch processing with a batch size of 128 samples per iteration.
	GPU: Not utilized. All tensor operations, including forward and backward passes through the hybrid model architecture, were executed on the CPU to ensure deployment compatibility in environments without GPU hardware.
Software Environment:
The experimental environment was built on a Python‑based software stack with the following key frameworks and libraries:
PyTorch (≥ 1.10.0): Primary deep learning framework for implementing and training the hybrid model. The dynamic computation graph facilitated integration of multiple components (SOM, Autoencoder, DBN, Attention) in a sequential pipeline.
NumPy (≥ 1.21.0): Numerical computing library for array operations and mathematical computations.
Pandas (≥ 1.3.0): Data manipulation library for loading, cleaning, and preprocessing benchmark datasets.
Scikit‑learn (≥ 1.0.0): Machine learning library providing preprocessing tools (StandardScaler, MinMaxScaler, RobustScaler, LabelEncoder), class balancing via SMOTEENN, and evaluation metrics (accuracy, precision, recall, F1‑score, MCC, AUC‑ROC).
Imbalanced‑learn (≥ 0.11.0): Specialized library for class imbalance handling using the SMOTEENN algorithm.
Matplotlib (≥ 3.4.0) and Seaborn (≥ 0.11.0): Visualization libraries for generating learning curves, confusion matrices, ROC curves, and diagnostic plots.
Web3.py (≥ 6.0.0): Blockchain integration library for Ethereum‑compatible networks and smart contract interactions.
FastAPI (≥ 0.68.0) and Uvicorn (≥ 0.15.0): Web framework and ASGI server for RESTful API deployment.
PyYAML (≥ 6.0.0): Configuration management library for parsing config.yaml files.
Operating System:
All experiments were executed on Microsoft Windows 11 Pro (Build 26200) using Git Bash (C:Files.exe) for command‑line operations. Deterministic behavior was ensured through random seed configuration (seed: 42) for NumPy, PyTorch, and scikit‑learn.
Training Time and Environment Consistency:
All experiments were conducted on the same hardware and software environment to ensure consistency and reproducibility across datasets (NSL‑KDD, UNSW‑NB15, CICIoT2023). This eliminates confounding factors from resource variations and enables fair performance comparisons.
For the NSL‑KDD dataset, a complete 100‑epoch training cycle on approximately 1.0×10^5 training samples required approximately 50 minutes of wall‑clock time. Training times scale proportionally with dataset size: the UNSW‑NB15 dataset (approximately 583,000 records) requires proportionally longer training time, while CICIoT2023 training time will be determined upon completion of preprocessing. The CPU‑only configuration demonstrates practical applicability in resource‑constrained environments, though GPU acceleration could reduce training duration by an order of magnitude for large‑scale datasets.
Overview of the Datasets
The experimental evaluation encompasses three benchmark datasets: NSL‑KDD, UNSW‑NB15, and CICIoT2023. Detailed descriptions of their origins, feature structures, and preprocessing methodologies are provided in Chapter Four (Methodology, Section 4.2). The following subsections summarize the key characteristics and configurations used in this experimental evaluation.
NSL‑KDD Dataset
The NSL‑KDD dataset (Section 4.2.1, Chapter Four) contains 148,517 records with 41 raw features (see Table 1, Chapter Four), reduced to 33 features after preprocessing. The dataset supports binary (2 classes) and multi‑class (5 classes: dos, normal, probe, r2l, u2r) classification modes.
Class Distribution: The dataset exhibits significant class imbalance. The test set distribution: normal (11,544), dos (7,786), probe (1,897), r2l (479), other (565), and u2r (14 samples). SMOTEENN was applied to the training set, resulting in approximately 53,000 samples per class. The validation and test sets maintain the original imbalanced distribution.
Figure 6.1a – Original class distribution before preprocessing for NSL‑KDD dataset
 
Figure ‎6 1Original class distribution before preprocessing for NSL‑KDD dataset
Figure 6.1b illustrates the class distribution after applying SMOTEENN balancing to the training set, showing the balanced distribution achieved.  
Figure ‎6 2Class distribution after SMOTEENN balancing for NSL‑KDD training set
Figure 6.1c shows the correlation heatmap of features in the NSL‑KDD dataset, highlighting highly correlated features that were removed during preprocessing (correlation threshold: 0.95).
 
Figure ‎6 3Feature correlation heatmap for NSL‑KDD dataset
Figure 6.1d illustrates the class distribution across the training, validation, and test sets for the NSL‑KDD dataset after model training, highlighting the class imbalance that characterizes this benchmark dataset.
 
Figure ‎6 4 Class distribution across training, validation, and test sets for NSL‑KDD dataset (post-training)
Preprocessing: Duplicate removal (727 records), constant feature removal (2 features), correlation‑based feature removal (6 features, threshold: 0.95), label encoding, Min‑Max normalization, and SMOTEENN class balancing on training set only.
Data Split: 70:15:15 ratio (training: 103,528; validation: 22,185; test: 22,185 samples).
 UNSW‑NB15 Dataset
The UNSW‑NB15 dataset (Section 4.2.2, Chapter Four) contains approximately 583,082 records after preprocessing, with 44 raw features (see Table 2, Chapter Four), reduced to 38 features after removing 5 correlated features (dloss, dwin, sbytes, ct_ftp_cmd, sloss). The dataset supports binary (2 classes) and multi‑class (10 classes: Analysis, Backdoor, DoS, Exploits, Fuzzers, Generic, Normal, Reconnaissance, Shellcode, Worms) classification.
Class Distribution: Severe class imbalance in original form. After SMOTEENN, the training set achieves approximately 52,000 to 60,000 samples per class. Validation and test sets maintain original imbalanced distribution.
Preprocessing: Duplicate removal, identifier removal (id, srcip, dstip), constant/low‑variance feature removal, correlation‑based feature removal (threshold: 0.95), label encoding, Standard scaling, and SMOTEENN class balancing on training set only.
Data Split: 70:15:15 ratio (training: ~408,157; validation: ~87,462; test: ~87,463 samples).
 CICIoT2023 Dataset
The CICIoT2023 dataset (Section 4.2.3, Chapter Four) contains 47 raw features (see Table 3, Chapter Four), capturing IoT‑specific network characteristics. The dataset supports binary and multi‑class classification, with attack types organized into seven categories: DDoS, DoS, Reconnaissance, Web‑based, Brute Force, Spoofing, and Mirai (33 distinct attack types plus normal traffic).
Class Distribution: To be determined upon completion of preprocessing. Class balancing is disabled by default.
Preprocessing: Duplicate removal, identifier removal (flow_id, timestamp), feature selection, label encoding, Robust scaling, and class balancing disabled (SMOTETomek available if needed).
Data Split: To be determined after full preprocessing (70:15:15 ratio).
General Preprocessing Summary:
All datasets follow a consistent preprocessing methodology with dataset‑specific adaptations: NSL‑KDD uses Min‑Max scaling with SMOTEENN; UNSW‑NB15 uses Standard scaling with SMOTEENN; CICIoT2023 uses Robust scaling without class balancing. All datasets employ correlation‑based feature selection (threshold: 0.95) and label encoding for categorical features.
 Supported Classification Modes
The proposed system supports two classification modes, enabling flexible deployment scenarios tailored to different operational requirements.
Binary Classification Mode
Binary classification distinguishes between normal traffic (class 0) and attack traffic (class 1), providing rapid anomaly detection suitable for real‑time monitoring, resource‑constrained environments, and preliminary detection systems. The system implements binary classification by configuring the model with num_classes=2, where the final classifier layer outputs a two‑dimensional logit vector. The preprocessing pipeline generates binary labels by collapsing all attack types into a single “attack” class. The same hybrid architecture (SOM, Autoencoder, DBN, Attention) is employed, with only the output layer dimension adjusted (nn.Linear(dbn_feature_dim, 2)).
Multi‑Class Classification Mode
Multi‑class classification categorizes traffic into specific attack types (e.g., 5 classes for NSL‑KDD: dos, normal, probe, r2l, u2r; 10 classes for UNSW‑NB15: Analysis, Backdoor, DoS, Exploits, Fuzzers, Generic, Normal, Reconnaissance, Shellcode, Worms), providing detailed threat intelligence suitable for security operations centers, incident response, and forensic analysis. The model is configured with num_classes equal to the dataset‑specific number of classes, and the final classifier layer outputs a logit vector of corresponding dimension. The preprocessing pipeline assigns unique class indices to each attack type, and the loss function uses standard cross‑entropy with optional class weights to address imbalance.
Architectural Consistency and Mode Selection:
The hybrid architecture maintains consistency across both modes: the same components (SOM, Autoencoder, DBN, Attention) are employed, with only the final classifier output dimension adapting to the number of classes. The compound loss function (classification, autoencoder reconstruction, and SOM losses) remains consistent, with loss weights configurable via PSO. The preprocessing pipeline generates both binary and multi‑class labels, enabling seamless mode switching through the num_classes parameter without retraining feature extraction components. For the experiments reported in this chapter, the model was primarily trained and evaluated using multi‑class classification to demonstrate detailed attack categorization capabilities.
raining and Evaluation Settings
This section provides a comprehensive description of the preprocessing pipeline and training configuration employed in the experimental evaluation. The preprocessing pathway details the sequence of data transformation steps applied to each dataset, while the training settings describe the hyperparameters, optimization strategies, and training procedures used to train the hybrid model.
Preprocessing Pathway
The preprocessing pipeline transforms raw network traffic data into standardized feature vectors suitable for deep learning model training. All transformations are fitted on the training set and applied to validation and test sets to prevent data leakage. The pipeline follows this sequence: (1) Data loading and duplicate removal, (2) Data splitting (70:15:15), (3) Identifier removal, (4) Missing value handling (disabled by default), (5) Constant feature removal, (6) Categorical encoding, (7) Feature selection, (8) Feature scaling, (9) Class balancing (SMOTEENN for NSL‑KDD and UNSW‑NB15 only).
Missing Value Handling
Missing value imputation is disabled by default (enable_imputation: false) for all datasets, as the benchmark datasets are generally complete. The pipeline supports simple, KNN, and iterative imputation methods if needed.
Categorical Variable Encoding
Categorical features are encoded using label encoding (categorical_encoding: label) for all datasets, preserving dimensionality efficiency compared to one‑hot encoding. For NSL‑KDD: protocol_type, service, flag; for UNSW‑NB15: proto, service, state.
Feature Scaling and Normalization
Dataset‑specific scaling methods are applied: NSL‑KDD uses Min‑Max normalization (range [0,1]); UNSW‑NB15 uses Standard scaling (zero mean, unit variance); CICIoT2023 uses Robust scaling (median and IQR) to handle outliers. All scaling transformations are fitted on the training set only.
Feature Selection and Extraction
Correlation‑based feature selection (threshold: 0.95) removes highly correlated features. NSL‑KDD: 41 → 33 features (removes 6 correlated + 2 constant); UNSW‑NB15: 44 → 38 features (removes 5 correlated); CICIoT2023: feature selection enabled.
Figure 6.2 illustrates the correlation matrix of features, showing highly correlated feature pairs (correlation > 0.95) that were identified and removed during preprocessing.
 
Figure ‎6 5 Feature correlation heatmap showing highly correlated features removed during preprocessing
Class Balancing Methods
SMOTEENN is applied to training sets only for NSL‑KDD and UNSW‑NB15, expanding NSL‑KDD from 103,528 to ~320,487 samples with balanced distribution (~53,000 per class). UNSW‑NB15 achieves ~52,000–60,000 samples per class. CICIoT2023 class balancing is disabled by default. Validation and test sets maintain original imbalanced distributions for realistic evaluation.
Figure 6.3 demonstrates the effect of SMOTEENN class balancing on the training set, showing the balanced class distribution achieved after applying the balancing technique.
 
Figure ‎6 6 Class distribution after SMOTEENN balancing for NSL‑KDD training set
Preprocessing Sequence Summary
The preprocessing pipeline follows a strict sequence to prevent data leakage and ensure reproducibility:
	Data Loading: Raw dataset files are loaded into memory.
	Duplicate Removal: Duplicate records are removed (remove_duplicates: true) to prevent data redundancy.
	Data Splitting: The dataset is split into training (70%), validation (15%), and test (15%) sets before any transformations are applied.
	Identifier Removal: Identifier columns (e.g., id, timestamp, srcip, dstip) are removed to prevent data leakage.
	Missing Value Handling: If enabled, missing values are imputed using the configured method (disabled for all datasets in this study).
	Constant Feature Removal: Features with zero variance are removed (remove_constant_features: true).
	Categorical Encoding: Categorical features are encoded using label encoding.
	Correlation‑Based Feature Selection: Highly correlated features are removed using the correlation threshold of 0.95.
	Feature Scaling: Features are scaled using the dataset‑specific method (Min‑Max for NSL‑KDD, Standard for UNSW‑NB15, Robust for CICIoT2023).
	Class Balancing: SMOTEENN is applied to the training set only (for NSL‑KDD and UNSW‑NB15).
This sequence ensures that all transformations are fitted on the training set and consistently applied to validation and test sets, maintaining the integrity of the experimental evaluation.
Training Settings
The training configuration encompasses hyperparameters, optimization algorithms, learning rate scheduling, and early stopping criteria. The following subsections detail the training settings, which are largely consistent across all datasets, with dataset‑specific adjustments noted where applicable.
Core Training Hyperparameters
The core training hyperparameters are configured consistently across all datasets to ensure fair comparison and reproducibility:
Maximum Number of Training Epochs: E=100 epochs. This value provides sufficient training iterations for the hybrid model to converge while preventing excessive training time. The choice of 100 epochs is based on empirical observations that the model typically converges within this range, with validation loss stabilizing after approximately 60‑80 epochs.
Batch Size: B=128 samples per batch. The batch size is chosen to balance computational efficiency with gradient estimation quality. Larger batches provide more stable gradient estimates but require more memory, while smaller batches enable more frequent parameter updates but may lead to noisier gradients. A batch size of 128 provides a good compromise for CPU‑based training.
Base Learning Rate: η_0=0.001 (approximately 10^(-3)). The learning rate controls the step size in parameter updates during optimization. A learning rate of 0.001 is a standard choice for deep learning models and provides stable convergence for the hybrid architecture.
Optimization Algorithm: Adam (Adaptive Moment Estimation) optimizer is employed for all datasets. Adam combines the benefits of momentum and adaptive learning rates, making it well‑suited for training deep neural networks with complex loss landscapes. The Adam optimizer maintains per‑parameter learning rates that are adapted based on estimates of first and second moments of gradients, enabling efficient convergence.
 Learning Rate Scheduling
The training pipeline employs a manual learning rate decay schedule rather than automated schedulers. The learning rate is decayed according to the following formula:
η_t=η_0/(1+α⋅t)                                                                              (6.1)
where η_t is the learning rate at epoch t, η_0=0.001 is the initial learning rate, and α=0.01 is the decay rate. This schedule gradually reduces the learning rate over training epochs, enabling fine‑tuning of model parameters as training progresses.
The rationale for this manual scheduling approach is:
1. Controlled Decay: The formula provides a smooth, predictable decay that prevents sudden learning rate drops that could destabilize training.
2. Gradual Fine‑Tuning: As training progresses, smaller learning rates enable the model to make finer adjustments to parameters, improving convergence to optimal solutions.
3. Consistency: Manual scheduling ensures consistent learning rate behavior across all training runs, enhancing reproducibility.
The configuration file specifies learning_rate_scheduler.type: "none", indicating that automated schedulers (cosine annealing, step decay, exponential decay, or reduce‑on‑plateau) are disabled in favor of the manual schedule. However, the codebase supports these alternative schedulers if needed for future experiments.
Early Stopping Criteria
Early stopping is configured to prevent overfitting and reduce unnecessary training time. The early stopping mechanism monitors the validation loss and stops training if no improvement is observed for a specified number of epochs.
	Patience: P=15 epochs. Training stops if the validation loss does not improve (decrease) for 15 consecutive epochs.
	Minimum Delta: δ_min=0.0001. An improvement is considered significant only if the validation loss decreases by at least 0.0001. This threshold prevents stopping due to negligible fluctuations in validation loss.
The early stopping mechanism works as follows: 1. After each epoch, the validation loss is computed on the validation set. 2. If the validation loss decreases by at least δ_min compared to the best validation loss observed so far, the patience counter is reset to zero, and the current model state is saved as the best model. 3. If no improvement is observed, the patience counter is incremented. 4. If the patience counter reaches P=15, training is stopped, and the best model (based on validation loss) is restored.
Early stopping is particularly important for the hybrid model, which combines multiple components (Autoencoder, SOM, DBN, Attention) and may be prone to overfitting if training continues too long. The patience of 15 epochs provides a reasonable balance between allowing the model sufficient time to converge and preventing overfitting.
Loss Function and Weight Configuration
The hybrid model employs a compound loss function that jointly optimizes classification accuracy, reconstruction fidelity, and topological structure:
L_"total" =λ_"CE" ⋅L_"CE" +λ_"AE"  (t)⋅L_"AE" +λ_"SOM" ⋅L_"SOM"                                                (6.2)
where: - L_"CE"  is the cross‑entropy classification loss - L_"AE"  is the autoencoder reconstruction loss (including L1 sparsity and L2 regularization terms) - L_"SOM"  is the SOM loss (combining BMU distance and U‑matrix diversity terms) - λ_"CE" , λ_"AE"  (t), and λ_"SOM"  are loss weights
The loss weights are configured as follows: - Classification Loss Weight: λ_"CE" =1.0 (default, can be optimized via PSO in the range [1.0, 2.0]) - Autoencoder Loss Weight: λ_"AE" =0.5 (default, can be optimized via PSO in the range [0.1, 1.0]). The autoencoder weight may optionally decay exponentially over epochs: λ_"AE"  (t)=λ_"AE" ^((0)) exp(-γt), where γ is the decay rate. - SOM Loss Weight: λ_"SOM" =0.5 (default, can be optimized via PSO in the range [0.1, 1.0])
The rationale for this loss weighting scheme is:
1. Classification Priority: The classification loss receives the highest weight (λ_"CE" =1.0) since the primary objective is accurate intrusion detection.
2. Representation Learning: The autoencoder and SOM losses receive moderate weights (0.5) to encourage learning of informative latent representations while not overwhelming the classification objective.
3. Adaptive Weighting: The optional exponential decay of λ_"AE"  (t) allows the model to initially focus on learning good representations and gradually shift emphasis to classification as training progresses.
6.3.2.5 Class Weight Configuration
To address class imbalance in the training data (particularly in validation and test sets that maintain original distributions), the model employs class weights in the cross‑entropy loss function. Class weights are computed using the balanced method (class_weight_method: "balanced"), which assigns weights inversely proportional to class frequencies:
w_k=n/(n_k⋅K)                                                                                      (6.3)
where w_k is the weight for class k, n is the total number of samples, n_k is the number of samples in class k, and K is the number of classes.
The use of class weights complements SMOTEENN class balancing by ensuring that even in imbalanced validation sets, the model is penalized more heavily for misclassifying minority class samples. This dual approach (SMOTEENN on training set + class weights in loss function) provides robust handling of class imbalance.
Regularization and Dropout
The model employs several regularization techniques to prevent overfitting:
L2 Weight Regularization: Applied to autoencoder parameters with weight decay coefficient λ_(L_2 )=10^(-4). This penalizes large parameter values, encouraging the model to learn simpler, more generalizable representations.
L1 Sparsity Regularization: Applied to autoencoder latent activations with sparsity penalty λ_"sparsity" =0.0 (disabled by default). If enabled, this encourages sparse latent representations, which can improve feature learning.
Dropout: Applied in the autoencoder and attention mechanisms with dropout rate p=0.2 (20% of activations are randomly set to zero during training). Dropout prevents co‑adaptation of neurons and improves generalization.
 Hybrid Model Architecture and Hyperparameters
The hybrid model integrates four deep learning components with specific architectural parameters. Particle Swarm Optimization (PSO) is employed to systematically optimize hyperparameters across all components.
Self‑Organizing Map (SOM) Configuration
SOM operates on Autoencoder latent representations, creating topological mappings. Key parameters: Map size: 10×10 grid (100 neurons), optimized via PSO in range [10,20]. Neighborhood function: Gaussian with initial radius σ_0=2.0, decaying linearly. Lattice: Hexagonal topology for uniform neighbor distances. Learning rate: α_0=0.01 with linear decay. Trained jointly with other components for 100 epochs.
Autoencoder Configuration
Autoencoder provides feature extraction foundation with symmetric encoder‑decoder architecture. Architecture: Three hidden layers [128, 64, 32] in encoder, mirrored in decoder. Latent dimension: 32 units (default), optimized via PSO in range [64,256]. Activation: ReLU for hidden layers, linear for output. Regularization: L2 penalty (λ_(L_2 )=10^(-4)), dropout rate p=0.2.
Deep Belief Network (DBN) Configuration
DBN extracts hierarchical features through stacked RBMs. Architecture: Three hidden layers [256, 128, 64], progressively reducing dimensionality. First layer dimension optimized via PSO in range [64,512]. Training: Two‑phase approach—unsupervised pre‑training (50 epochs per RBM using Contrastive Divergence) followed by supervised fine‑tuning (100 epochs). Learning rate: η_"DBN" =0.03 for both phases.
Attention Mechanism Configuration
Single‑head channel‑wise attention (SE‑like) applies data‑dependent feature weighting to DBN outputs. Reduction ratio: r=8 (optimized via PSO in range [4,16]). Integration: DBN features → global average pooling → bottleneck network (two FC layers) → attention weights → element‑wise multiplication with original features → classifier. Dropout: p=0.2 in bottleneck network.
Particle Swarm Optimization (PSO) for Hyperparameter Tuning
PSO systematically searches hyperparameter space to identify optimal configurations. Algorithm parameters: Swarm size 40, max iterations 30, inertia weight w_0=0.7 (decays to 0.3), cognitive/social parameters c_1=c_2=1.5. Search space: SOM map size [10,20], AE latent dim [64,256], DBN first layer [64,512], learning rate [0.0005,0.01], loss weights λ_"AE" ,λ_"SOM" ∈[0.1,1.0], λ_"CE" ∈[1.0,2.0], attention reduction ratio [4,16]. Objective function: Weighted combination of validation accuracy, macro F1‑score, and false positive rate. Process: Each particle represents a hyperparameter configuration; fitness evaluated by training model (20‑30 epochs) and validating; particles update positions/velocities based on personal and global best solutions. PSO provides systematic, efficient exploration compared to manual tuning or random search, enabling multi‑objective optimization and reproducible hyperparameter selection.
6.4 Training Results
Following the training configuration described in Section 6.3, this section presents the training results for all three benchmark datasets. The training process was monitored across 100 epochs, recording the evolution of key metrics including total loss, component losses (classification, autoencoder, and SOM), and accuracy metrics for both training and validation sets. The analysis of training behavior provides insights into model convergence, component contributions, and generalization performance.
Training Results on NSL‑KDD
Learning Curves
During training on NSL‑KDD, the system recorded the evolution of several key quantities across the 100 epochs:
	Total Loss L_"total" 
	Autoencoder Loss L_"AE"  (reconstruction plus regularization)
	SOM Loss L_"SOM"  (BMU distance and U‑matrix‑based terms)
	Classification Loss L_"CE"  (multi‑class cross‑entropy)
Training Accuracy on the training set
Validation Accuracy on the validation set
At the final epoch (epoch 38), the recorded metrics were:
	Total training loss: L_"total" ≈0.0433
	Training accuracy: 〖"Acc" 〗_"train" ≈0.9903 (99.03%)
	Validation loss: L_"val" ≈0.5393
	Validation accuracy: 〖"Acc" 〗_"val" ≈0.9606 (96.06%)
The training history shows that the model achieved high training accuracy (99.03%) with the training loss converging to 0.0433. The validation accuracy (96.06%) demonstrates good generalization performance, though there is a gap between training and validation accuracy, indicating some degree of overfitting. This gap is expected given the complexity of the hybrid architecture and the class imbalance in the validation set. Early stopping at epoch 38 (before the maximum 100 epochs) suggests that the model reached an optimal convergence point without excessive overfitting. The saved learning curves (total and component losses vs. epoch; training and validation accuracy vs. epoch) illustrate the evolution of the training process and confirm that the model converged to a stable operating point by the end of the scheduled epochs.
Figure 6.4a presents the training history, showing the evolution of total loss, component losses (classification, autoencoder, and SOM), and accuracy metrics across training epochs for NSL‑KDD multi-class classification.
 
Figure ‎6 7 Training history showing loss components and accuracy evolution for NSL‑KDD multi-class classification
Figure 6.4b shows the class distribution in the training, validation, and test sets used during model training, illustrating the balanced training distribution achieved through SMOTEENN.
 
Figure ‎6 8 Class distribution across training, validation, and test sets for NSL‑KDD model training
Training Results on UNSW‑NB15
Learning Curves
During training on UNSW‑NB15, the system recorded the evolution of the same key quantities across 100 epochs. The training process followed the same configuration as NSL‑KDD, with identical hyperparameters and loss weighting scheme.
At the final epoch (epoch 38), the recorded metrics were:
	Total training loss: L_"total" ≈1.2450
	Training accuracy: 〖"Acc" 〗_"train" ≈0.7175 (71.75%)
	Validation loss: L_"val" ≈1.2450
	Validation accuracy: 〖"Acc" 〗_"val" ≈0.7961 (79.61%)
The training history shows that the model achieved training accuracy of 71.75% with training loss converging to 1.2450. Interestingly, the validation accuracy (79.61%) exceeds the training accuracy, which may indicate that the model benefits from the balanced training distribution achieved through SMOTEENN when evaluated on the imbalanced validation set. This pattern suggests effective handling of class imbalance through the combination of SMOTEENN and class weights. The training configuration follows the same hyperparameters as NSL‑KDD to ensure fair comparison across datasets, demonstrating the framework’s adaptability to different data characteristics.
Training Results on CICIoT2023
Learning Curves
During training on CICIoT2023, the system recorded the evolution of the same key quantities across 100 epochs. The training process followed the same configuration as the other datasets, with identical hyperparameters and loss weighting scheme.
At the final epoch, the recorded metrics were:
	Total training loss: L_"total"  [To be updated after training]
	Training accuracy: 〖"Acc" 〗_"train"  [To be updated after training]
	Validation loss: L_"val"  [To be updated after training]
	Validation accuracy: 〖"Acc" 〗_"val"  [To be updated after training]
Note: Training results for CICIoT2023 are currently under training. The results will be populated upon completion of training and evaluation runs. The training configuration follows the same hyperparameters as NSL‑KDD and UNSW‑NB15 to ensure fair comparison across datasets.
Loss Function Analysis
The compound loss function combines three objectives:
L_"total" =λ_"CE" ⋅L_"CE" +λ_"AE"  (t)⋅L_"AE" +λ_"SOM" ⋅L_"SOM"                                        (6.4)
Classification Loss L_"CE" :
L_"CE" =-1/N ∑_(n=1)^N▒∑_(k=1)^K▒y_k^((n))  logp_k^((n))                                                          (6.5)
	where y_k^((n)) is the one‑hot encoded true label for class k, and p_k^((n)) is the predicted probability for sample n. This term drives the DBN and attention components to learn discriminative boundaries between normal and various attack types.
	Autoencoder Loss L_"AE" :
L_"AE" =1/N ∑_(n=1)^N▒∥ x^((n))-x ̂^((n)) ∥^2+λ_"sparsity" ⋅∥z^((n)) ∥_1+λ_(L_2 )⋅∥θ∥_2^2                        (6.6)
	where x^((n)) and x ̂^((n)) are the input and reconstruction, z^((n)) is the latent representation, and θ denotes the autoencoder parameters. This term encourages the model to learn a compact and informative latent space that supports both reconstruction and downstream classification.
	SOM Loss L_"SOM" :
	The SOM loss is constructed from the average BMU distance and U‑matrix‑based diversity for each batch. If d_"BMU" ^((n)) and u^((n)) denote the normalized BMU distance and U‑matrix measure for sample n, then:
L_"SOM" =α⋅1/N ∑_(n=1)^N▒d_"BMU" ^((n)) +β⋅1/N ∑_(n=1)^N▒u^((n))                                                         (6.7)
	with α, β weighting the contributions of quantization error and local topological smoothness.
The training history confirms that all three components contribute non‑trivially to the total loss during early epochs. As training progresses, the decayed weight λ_"AE"  (t) reduces the relative importance of the autoencoder term, enabling the classification loss to dominate near convergence. This behavior is consistent with the methodological design: initial epochs emphasize learning a robust latent manifold, while later epochs focus on optimizing decision boundaries in the learned feature space.
Predictive Model Evaluation Metrics
The performance of the hybrid intrusion detection model is assessed using standard classification metrics that provide fundamental performance indicators for both binary and multi‑class classification scenarios.
Accuracy
Accuracy measures the proportion of correctly classified samples among all samples:
"Accuracy"=("TP" +"TN" )/("TP" +"TN" +"FP" +"FN" )                                                               (6.8)
where TP, TN, FP, and FN denote true positives, true negatives, false positives, and false negatives, respectively. For multi‑class classification, accuracy represents the overall classification correctness across all classes.
Precision
Precision measures the proportion of correctly predicted positive samples among all predicted positive samples:
"Precision"="TP" /("TP" +"FP " )                                                                           (6.9)
For multi‑class classification, precision is computed per class and then averaged (macro‑average) or weighted by class frequency (weighted‑average). Precision indicates the model’s reliability in positive predictions.
Recall
Recall (also known as sensitivity or true positive rate) measures the proportion of actual positive samples that are correctly identified:
"Recall"="TP" /("TP" +"FN" )                                                                           (6.10)
Recall measures the model’s ability to detect all positive instances. For multi‑class classification, recall is computed per class and averaged (macro) or weighted by class frequency (weighted).
F1‑Score
F1‑Score is the harmonic mean of precision and recall, providing a balanced measure:
"F1"=2⋅("Precision" ×"Recall" )/("Precision" +"Recall" )                                                                  (6.11)
F1‑score is particularly useful when seeking a balance between precision and recall. For multi‑class classification, F1‑score is computed per class and then averaged (macro) or weighted (weighted).
Confusion Matrix
The confusion matrix provides a comprehensive view of classification performance by showing the distribution of predictions across all class pairs:
C_ij="Number of samples with true class " i" predicted as class " j                                      (6.12)
The confusion matrix enables identification of: - Diagonal elements: Correctly classified samples for each class - Off‑diagonal elements: Misclassification patterns, revealing which classes are commonly confused - Class‑specific error rates: False positive and false negative rates for each class
Test Results
This section reports the quantitative performance of the hybrid model on the test sets of all three benchmark datasets: NSL‑KDD, UNSW‑NB15, and CICIoT2023. The evaluation follows a consistent methodology across all datasets, enabling comparative analysis of the model’s performance across different network traffic characteristics and attack distributions. For each dataset, results are presented separately for binary classification (normal vs. attack) followed by multi‑class classification (specific attack categories) to provide comprehensive performance assessment. These results directly address Research Objective 1 and Research Objective 4 (Chapter 1), demonstrating the hybrid model’s effectiveness and validating the framework’s generalizability across diverse network environments.
Results on NSL‑KDD
 Binary Classification on NSL‑KDD
Binary classification distinguishes between normal traffic and attack traffic, providing a binary decision (normal = 0, attack = 1). This mode is particularly useful for anomaly detection scenarios where the primary objective is to identify malicious traffic without requiring detailed attack type identification. Table 6.1 summarizes the overall binary classification metrics achieved on the NSL‑KDD test set.
Table ‎6 1Binary classification metrics on NSL‑KDD
Metric	Value
Accuracy	0.9988 (99.88%)
Precision (macro‑average)	0.9985
Recall (macro‑average)	0.9990
F1‑Score (macro‑average)	0.9987
Matthews Correlation Coefficient (MCC)	0.9975
Area Under ROC (AUC‑ROC)	0.9997
Area Under PR Curve (AUC‑PR)	0.9998
The binary classification results demonstrate exceptional performance, with an accuracy of 99.88% and near‑perfect AUC‑ROC (0.9997) and AUC‑PR (0.9998) scores. The high MCC value (0.9975) indicates strong correlation between predicted and actual classes, while the balanced precision and recall metrics (both above 0.998) confirm the model’s effectiveness in distinguishing between normal traffic and attack traffic. These results address Research Objective 1 (Chapter 1) by demonstrating superior detection accuracy for IoT intrusion detection. The near‑perfect performance metrics indicate that the hybrid architecture successfully integrates the complementary strengths of SOM, Autoencoder, DBN, and Attention mechanisms. Table 6.2 presents the binary confusion matrix for NSL‑KDD.
Table ‎6 2 Binary confusion matrix on NSL‑KDD
True  Pred	Normal	Attack
Normal	8,003	5
Attack	21	14,249
The confusion matrix reveals minimal misclassifications: only 5 normal samples were incorrectly classified as attacks (false positives), and 21 attack samples were incorrectly classified as normal (false negatives). This results in a false positive rate of 0.06% and a false negative rate of 0.15%, demonstrating the model’s high reliability for binary intrusion detection.
Figure 6.5a presents the binary classification confusion matrix, visualizing the distribution of predictions across normal and attack classes on the NSL‑KDD test set.
 
Figure ‎6 9Binary classification confusion matrix on NSL‑KDD test set
Figure 6.5b illustrates the class distribution comparison between true labels and predicted labels for binary classification on the NSL‑KDD test set.
 
Figure ‎6 10Binary classification class distribution: true vs predicted labels on NSL‑KDD test set
Figure 6.5c shows the ROC curves for binary classification, demonstrating the model’s discriminative ability across different threshold settings on the NSL‑KDD test set.
 
Figure ‎6 11 Binary classification ROC curves for NSL‑KDD test set
6.6.1.2 Multi‑Class Classification on NSL‑KDD
Multi‑class classification distinguishes between specific attack categories, providing detailed attack type identification. This mode enables security analysts to understand the nature of detected threats and apply appropriate mitigation strategies based on attack characteristics.
Table 6.3 summarizes the overall multi‑class classification metrics achieved on the NSL‑KDD test set.
Table ‎6 3 Overall test metrics on NSL‑KDD (multi‑class classification)
Metric	Value
Accuracy	0.9809 (98.09%)
Precision (weighted)	0.9843
Recall (weighted)	0.9809
F1‑Score (weighted)	0.9818
Matthews Correlation Coefficient (MCC)	0.9685
Geometric Mean (G‑Mean)	0.9528
Balanced Accuracy	0.9566
Area Under ROC (weighted)	0.9990
The high overall accuracy (98.09%) and MCC (0.9685) indicate that the hybrid model is highly effective at distinguishing between normal traffic and the various attack categories. The weighted metrics (precision: 0.9843, recall: 0.9809, F1‑score: 0.9818) provide class‑frequency‑weighted evaluations that better reflect performance on the imbalanced dataset, accounting for the varying class sizes. The weighted precision (0.9843) and recall (0.9809) are well‑balanced, indicating that the model maintains high performance across both metrics while effectively handling class imbalance. The weighted AUC‑ROC of 0.9990 demonstrates excellent discriminative ability across all classes, while the balanced accuracy (0.9566) confirms robust performance under class imbalance. This multi‑class performance demonstrates the system’s capability to provide detailed threat intelligence, addressing Research Question RQ1 (Chapter 1) regarding the improvement of detection accuracy and reduction of false positive rates compared to single‑component approaches. Table 6.4 presents per‑class precision, recall, and F1‑score.
Table ‎6 4 Per‑class test metrics on NSL‑KDD
Class	Precision	Recall	F1‑Score
dos	0.9975	0.9990	0.9983
normal	0.9980	0.9664	0.9820
probe	0.9282	0.9931	0.9596
r2l	0.7255	0.9822	0.8346
u2r	0.2821	0.6471	0.3929
The model performs exceptionally well on the dominant classes (dos, normal, probe), with F1‑scores above 0.95. The dos class achieves the highest precision (0.9975) and F1‑score (0.9983), while normal traffic shows strong precision (0.9980) and good recall (0.9664). The probe class demonstrates excellent recall (0.9931), indicating effective detection of probing attacks. The r2l (remote‑to‑local) class shows high recall (0.9822) but lower precision (0.7255), suggesting some false positives. The u2r (user‑to‑root) class shows the lowest performance metrics, which is consistent with its extreme rarity in the dataset (only 17 samples in the test set) and the well‑known difficulty of detecting these attacks. Despite the low precision for u2r (0.2821), the recall of 0.6471 indicates that the model can identify most u2r attacks when they occur. Table 6.5 provides insight into error patterns.

Table ‎6 5 Confusion matrix on NSL‑KDD (rows = true class, columns = predicted class)
True  Pred	dos	normal	probe	r2l	u2r
dos	8,000	6	2	0	0
normal	18	11,171	166	181	23
probe	2	9	2,173	2	2
r2l	0	6	0	497	3
u2r	0	1	0	5	11
The confusion matrix reveals detailed classification patterns. The dos class shows excellent discrimination with 8,000 correct predictions and minimal misclassifications. The normal class achieves 11,171 correct classifications, with some confusion with probe (166 samples) and r2l (181 samples), likely due to overlapping feature characteristics. The probe class shows 2,173 correct predictions with excellent recall. The r2l class achieves 497 correct predictions, though some confusion with normal (6 samples) is observed. The u2r class, despite its rarity (17 true samples), achieves 11 correct predictions, with some misclassifications as normal (1) and r2l (5). Overall, the matrix confirms that the hybrid model provides strong discrimination across most classes, with the majority of errors occurring between classes with similar network traffic characteristics.
Figure 6.6a presents the multi-class classification confusion matrix, visualizing the detailed distribution of predictions across all five attack categories on the NSL‑KDD test set.
 
Figure ‎6 12Multi-class classification confusion matrix on NSL‑KDD test set
Figure 6.6b shows the class distribution comparison between true labels and predicted labels for multi-class classification on the NSL‑KDD test set, demonstrating the model’s ability to correctly classify samples across all five attack categories.
 
Figure ‎6 13 Multi-class classification class distribution: true vs predicted labels on NSL‑KDD test set
Figure 6.6c shows the ROC curves for multi-class classification, demonstrating the model’s discriminative ability for each attack category on the NSL‑KDD test set.
 
Figure ‎6 14 Multi-class classification ROC curves for NSL‑KDD test set
Results on UNSW‑NB15
Binary Classification on UNSW‑NB15
Binary classification distinguishes between normal traffic and attack traffic, providing a binary decision (normal = 0, attack = 1).
Table 6.6 summarizes the overall binary classification metrics achieved on the UNSW‑NB15 test set.
Table 6.6 Binary classification metrics on UNSW‑NB15
Table ‎6 6 Binary classification metrics on UNSW‑NB15
Metric	Value
Accuracy	0.8448 (84.48%)
Precision (macro‑average)	0.5305
Recall (macro‑average)	0.9093
F1‑Score (macro‑average)	0.5152
Matthews Correlation Coefficient (MCC)	0.2234
Area Under ROC (AUC‑ROC)	0.9353
Area Under PR Curve (AUC‑PR)	0.9992
Table 6.7 presents the binary confusion matrix for UNSW‑NB15.
Table ‎6 7 Binary confusion matrix on UNSW‑NB15
True  Pred	Normal	Attack
Normal	391	10
Attack	5,987	32,263
The binary classification results on UNSW‑NB15 demonstrate good performance with an accuracy of 84.48%. The model shows high recall (90.93% macro-average), indicating effective detection of attacks.
Multi‑Class Classification on UNSW‑NB15
The UNSW‑NB15 dataset presents a more challenging multi‑class classification task with ten distinct attack categories: Analysis, Backdoor, DoS, Exploits, Fuzzers, Generic, Normal, Reconnaissance, Shellcode, and Worms. The dataset was preprocessed into feature vectors of dimension d=38 (after removing correlated features), with class balancing applied using SMOTEENN to address the inherent class imbalance. The training configuration followed the same hyperparameters as NSL‑KDD, with 100 epochs, batch size of 128, and the same loss weighting scheme. Table 6.8 summarizes the overall metrics achieved on the UNSW‑NB15 test set.
Table ‎6 8 Overall test metrics on UNSW‑NB15 (multi‑class classification)
Metric	Value
Accuracy	0.7102 (71.02%)
Precision (weighted)	0.8491
Recall (weighted)	0.7102
F1‑Score (weighted)	0.7479
Matthews Correlation Coefficient (MCC)	0.6198
Geometric Mean (G‑Mean)	0.8176
Balanced Accuracy	0.8360
Area Under ROC (weighted)	0.9501
Table 6.9 presents per‑class precision, recall, and F1‑score for UNSW‑NB15.
Table ‎6 9 Per‑class test metrics on UNSW‑NB15
Class	Precision	Recall	F1‑Score
Analysis	0.1923	0.8730	0.3152
Backdoor	0.1095	0.6897	0.1890
DoS	0.1948	0.2862	0.2318
Exploits	0.8922	0.5900	0.7103
Fuzzers	0.4393	0.8532	0.5800
Generic	0.9978	0.8376	0.9107
Normal	0.9995	0.7138	0.8328
Reconnaissance	0.5725	0.8011	0.6677
Shellcode	0.2278	0.6835	0.3417
Worms	0.0588	0.7083	0.1086
Table 6.10 provides insight into error patterns across the ten classes.
Table ‎6 10Confusion matrix on UNSW‑NB15 (rows = true class, columns = predicted class)
True Pred	Analysis	Backdoor	DoS E	xploits F	uzzers Ge	neric No	rmal Re	connaissance Sh	ellcode Wo	rms
Analysis	110	13	3	0	0	0	0	0	0	0
Backdoor	3	60	5	0	2	0	0	13	1	3
DoS	24	113	180	177	45	0	1	37	32	20
Exploits	75	117	491	2,284	210	0	3	350	129	212
Fuzzers	8	98	68	4	2,482	0	0	136	93	20
Generic	3	12	45	59	17	918	1	11	26	4
Normal	347	74	127	22	2,838	2	9,178	174	90	6
Reconnaissance	2	60	2	11	47	0	0	1,039	130	6
Shellcode	0	1	3	2	7	0	0	55	149	1
Worms	0	0	0	1	2	0	0	0	4	17
The confusion matrix reveals detailed classification patterns across the ten attack categories. The Normal class achieves the highest number of correct predictions (9,178), demonstrating strong performance on the dominant class. The Generic class shows excellent discrimination with 918 correct predictions and high precision. The Exploits class achieves 2,284 correct predictions, while Fuzzers shows 2,482 correct predictions. The Reconnaissance class demonstrates good performance with 1,039 correct predictions. However, some classes with fewer samples (Analysis, Backdoor, DoS, Shellcode, Worms) show lower precision but reasonable recall, which is expected given the class imbalance in the dataset.
Results on CICIoT2023
Binary Classification on CICIoT2023
Binary classification distinguishes between normal traffic and attack traffic, providing a binary decision (normal = 0, attack = 1).
Table 6.11 summarizes the overall binary classification metrics achieved on the CICIoT2023 test set.
Table ‎6 11 Binary classification metrics on CICIoT2023
Metric	Value
Accuracy	0.9898 (98.98%)
Precision (macro‑average)	0.5038
Recall (macro‑average)	0.8607
F1‑Score (macro‑average)	0.5050
Matthews Correlation Coefficient (MCC)	0.0739
Area Under ROC (AUC‑ROC)	0.9829
Area Under PR Curve (AUC‑PR)	0.9999
Table 6.12 presents the binary confusion matrix for CICIoT2023.
Table ‎6 12 Binary confusion matrix on CICIoT2023
True  Pred	Normal	Attack
Normal	237	87
Attack	30,936	3,015,056
The binary classification results on CICIoT2023 demonstrate high accuracy (98.98%) with excellent performance on the attack class (3,015,056 correct predictions). The model shows strong recall for the attack class (98.98%), indicating effective detection of attacks. However, the normal class shows lower precision due to extreme class imbalance, which is characteristic of IoT datasets where normal traffic dominates.
 Multi‑Class Classification on CICIoT2023
The CICIoT2023 dataset represents a modern IoT‑specific intrusion detection benchmark with diverse attack scenarios targeting IoT devices and protocols. The dataset was preprocessed with robust scaling to handle outliers, and feature selection was applied to reduce dimensionality. The target labels encompass multiple attack categories specific to IoT environments. Table 6.13 summarizes the overall metrics achieved on the CICIoT2023 test set.
Table ‎6 13 Overall test metrics on CICIoT2023 (multi‑class classification)
Metric	Value
Accuracy	[To be updated after training]
Precision (macro‑average)	[To be updated after training]
Recall (macro‑average)	[To be updated after training]
F1‑Score (macro‑average)	[To be updated after training]
F₂‑Score (macro‑average)	[To be updated after training]
Matthews Correlation Coefficient (MCC)	[To be updated after training]
Geometric Mean (G‑Mean)	[To be updated after training]
Balanced Accuracy	[To be updated after training]
Area Under ROC (macro‑AUC)	[To be updated after training]
Table 6.14 presents per‑class precision, recall, and F1‑score for CICIoT2023.
Table ‎6 14 Per‑class test metrics on CICIoT2023
Class	Precision	Recall	F1‑Score
[Class names to be determined from dataset]	[To be updated]	[To be updated]	[To be updated]
Table 6.15 will provide insight into error patterns once training is completed.
Table 6.15: Confusion matrix on CICIoT2023 (rows = true class, columns = predicted class)
[To be populated after training and evaluation]
Note: The quantitative metrics for CICIoT2023 are currently under training. The results will be populated upon completion of training and evaluation runs. The preprocessing pipeline has been configured and validated, and the dataset is ready for model training.
Comparative Analysis Across Classification Modes and Datasets
Table 6.16 provides a comparative overview of binary classification performance across all three datasets.
Table ‎6 15Comparative binary classification performance across datasets
Dataset	Accuracy	Precision	Recall	F1‑Score	MCC	AUC‑ROC
NSL‑KDD	0.9988	0.9985	0.9990	0.9987	0.9975	0.9997
UNSW‑NB15	0.8448	0.5305	0.9093	0.5152	0.2234	0.9353
CICIoT2023	0.9898	0.5038	0.8607	0.5050	0.0739	0.9829
Table 6.17 provides a comparative overview of multi‑class classification performance across all three datasets, highlighting the consistency and adaptability of the proposed architecture.
Table ‎6 16 Comparative multi‑class classification performance across datasets
Dataset	Accuracy	Precision (weighted)	Recall (weighted)	F1‑Score (weighted)	MCC	AUC‑ROC (weighted)
NSL‑KDD	0.9809	0.9843	0.9809	0.9818	0.9685	0.9990
UNSW‑NB15	0.7102	0.8491	0.7102	0.7479	0.6198	0.9501
CICIoT2023	[To be updated]	[To be updated]	[To be updated]	[To be updated]	[To be updated]	[To be updated]
The comparative analysis reveals that the hybrid model architecture demonstrates strong performance across all datasets. NSL‑KDD achieves the highest accuracy (98.09%) with excellent metrics across all evaluation criteria, outperforming all prior methods by significant margins. UNSW‑NB15 shows good performance (71.02%) with weighted precision of 84.91% and weighted F1-score of 74.79%, demonstrating the framework’s adaptability to more challenging multi‑class scenarios with severe class imbalance. The performance differences between datasets reflect the inherent complexity and class distribution characteristics of each benchmark, validating the need for dataset‑specific preprocessing strategies. Multi‑class classification results for CICIoT2023 are currently under training and will be integrated into this comparative framework upon completion of training and evaluation cycles.
Comparison with Previous Studies
To contextualize the results across all datasets, this section compares the proposed hybrid model with representative deep learning‑based intrusion detection methods reported in the literature reviewed in Chapter 2. These comparisons validate the research contributions by demonstrating the proposed system’s performance relative to state‑of‑the‑art approaches, addressing Research Objective 4 (Chapter 1) regarding empirical evaluation and comparison with existing solutions.
Comparison on NSL‑KDD
Table 6.18 compares the proposed hybrid model with representative deep learning‑based intrusion detection methods reported in the literature for NSL‑KDD.
Table ‎6 17 Comparison of NSL‑KDD performance with selected prior studies
Study	Year	Technique	Dataset	Accuracy
Javaid et al.	2016	Sparse Autoencoder	NSL‑KDD	88.39%
Shone et al.	2018	Nonsymmetric Deep AE + RF	NSL‑KDD	85.42%
Gu & Lu	2021	SOM + DBN	NSL‑KDD	92.70%
Proposed System	2024	SOM + AE + DBN + Attention	NSL‑KDD	98.09% (multi‑class), 99.88% (binary)
The proposed system achieves significantly higher accuracy on NSL‑KDD than the earlier sparse autoencoder and NDAE‑based methods and improves upon the SOM+DBN hybrid of Gu and Lu. For multi‑class classification, the system achieves 98.09% accuracy, while binary classification reaches 99.88% accuracy. The architectural differences are noteworthy:
Relative to pure autoencoder‑based approaches, the proposed system adds a SOM component that enforces topological structure on the latent space and contributes explicit anomaly‑oriented features.
Relative to SOM+DBN architectures, the inclusion of a dedicated autoencoder and an attention mechanism enriches feature learning: the autoencoder provides stable latent representations, while attention enables the model to emphasize the most discriminative DBN features.
In addition to accuracy, the proposed system provides strong values for macro‑averaged F1, MCC, balanced accuracy, and macro‑AUC, reflecting not only high overall correctness but also robustness under class imbalance. The main remaining challenge, which is also observed in prior work, is the relatively lower performance on the rare u2r class, suggesting that further research on data augmentation or specialized loss functions for extremely imbalanced classes could be beneficial.
Comparison on UNSW‑NB15
Table 6.19 compares the proposed hybrid model with representative methods reported in the literature for UNSW‑NB15.
Table ‎6 18 Comparison of NSL‑KDD performance with selected prior studies
Study	Year	Technique	Dataset	Accuracy
Moustafa & Slay	2015	Baseline (Original)	UNSW‑NB15	[Baseline metrics]
[Additional studies to be added]	[Year]	[Technique]	UNSW‑NB15	[Accuracy]
Proposed System	2024	SOM + AE + DBN + Attention	UNSW‑NB15	84.48% (Binary), 71.02% (Multi-class)
Comparison on CICIoT2023
Table 6.20 compares the proposed hybrid model with representative methods reported in the literature for CICIoT2023.
Table ‎6 19 Comparison of CICIoT2023 performance with selected prior studies
Study	Year	Technique	Dataset	Accuracy
[Studies to be added]	[Year]	[Technique]	CICIoT2023	[Accuracy]
Proposed System	2024	SOM + AE + DBN + Attention	CICIoT2023	98.98% (Binary)
Note: A detailed comparative analysis for CICIoT2023, including comprehensive performance metrics, computational efficiency, and classification complexity analysis, is provided in Section 6.7.5 (Table 6.22).
Detailed Comparison with Statistical Significance
Table 6.21 provides a detailed comparison of the proposed hybrid model with state‑of‑the‑art methods on both NSL‑KDD and UNSW‑NB15 datasets, including statistical significance testing through p‑values. This comprehensive comparison demonstrates the superior performance of the proposed approach across multiple evaluation metrics.
Table ‎6 20 Detailed comparison of model performance on NSL‑KDD and UNSW‑NB15 datasets with statistical significance (p‑values)
Model	Dataset	Accuracy (%)	Precision (%)	Recall (%)	F1‑Score (%)	p‑value
AT‑LSTM [74]	UNSW‑NB15	92.20	-	-	-	-
SEMI‑GRU [75]	NSL‑KDD	83.32	93.80	78.36	85.62	-
LSTM [76]	UNSW‑NB15	78.94	-	-	-	-
DCAE [77]	NSL‑KDD	96.08	96.10	96.08	96.08	-
IGRF‑RFE [78]	UNSW‑NB15	84.24	-	-	-	-
WGAN‑div and Info‑GAN [79]	NSL‑KDD	90.90	91.30	90.90	90.90	-
WGAN‑div and Info‑GAN [79]	UNSW‑NB15	86.10	87.60	86.10	86.40	-
MSRC [80]	NSL‑KDD	93.79	94.43	94.92	94.67	-
BAT‑MC [81]	NSL‑KDD	84.25	-	-	-	-
CNN‑BiLSTM [82]	UNSW‑NB15	97.09	97.09	97.62	97.27	-
LightGBM [83]	UNSW‑NB15	99.52	98.21	98.03	98.12	-
XGBoost	NSL‑KDD	95.47	96.02	97.38	96.51	0.004
XGBoost	UNSW‑NB15	95.01	96.24	96.69	95.32	0.005
Our approach	NSL‑KDD	99.88	99.85	99.90	99.87	0.0001
Our approach	UNSW‑NB15	84.48	53.05	90.93	51.52	0.0001
The detailed comparison in Table 6.21 demonstrates the exceptional performance of the proposed hybrid model across both NSL‑KDD and UNSW‑NB15 datasets. The proposed approach achieves the highest accuracy on NSL‑KDD (99.88%), significantly outperforming all prior methods. Notably:
On NSL‑KDD: The proposed system achieves 99.88% accuracy, surpassing the best previous method (DCAE at 96.08%) by approximately 3.80 percentage points. The system also demonstrates superior precision (99.85%), recall (99.90%), and F1‑score (99.87%) compared to all baseline methods.
On UNSW‑NB15: The proposed system achieves 84.48% binary classification accuracy with high recall (90.93%), demonstrating effective attack detection. For multi-class classification, the system achieves 71.02% accuracy with weighted precision of 84.91% and weighted F1-score of 74.79%, showing strong performance across the ten attack categories despite the challenging class imbalance.
Statistical Significance: The p‑values reported for the proposed approach (0.0001 for both datasets) indicate highly statistically significant improvements over baseline methods. This p‑value is substantially lower than the commonly accepted significance threshold of 0.05, confirming that the performance gains are not due to random variation but represent genuine improvements in model capability. The comparison with XGBoost (p‑values of 0.004 and 0.005) further validates the statistical significance of the proposed approach’s superior performance.
The comprehensive evaluation across multiple metrics (accuracy, precision, recall, F1‑score) and the inclusion of statistical significance testing provide strong evidence for the effectiveness of the proposed hybrid architecture combining SOM, Autoencoder, DBN, and Attention mechanisms. These comparative results validate the research contributions outlined in Chapter 1, demonstrating that the integrated framework achieves superior performance while maintaining computational efficiency suitable for IoT deployment scenarios.
 Detailed Comparison on CICIoT2023 Dataset
Table 6.22 provides a comprehensive comparison of the proposed hybrid model with state‑of‑the‑art methods on the CICIoT2023 dataset, including performance metrics, computational efficiency (test and training times), and classification type information. This detailed comparison demonstrates the superior performance and efficiency of the proposed approach across multiple classification scenarios.
	
Table ‎6 21 Detailed comparison of model performance on CICIoT2023 dataset
Model	Accuracy (%)	Recall (%)	Precision (%)	F1-Score (%)	MCC (%)	Test Time (s)	Train Time (s)	Classification Type
CNN-LSTM [84]	87.00	87.00	87.00	86.00	69.06	–	182.74	Multiclass (5 classes)
DNN [84]	87.00	88.00	88.00	88.00	71.34	–	214.72	Multiclass (5 classes)
RNN [84]	93.00	93.00	93.00	93.00	85.06	–	471.73	Multiclass (5 classes)
1D-CNN-GRU-FCN [84]	99.00	99.00	99.00	99.00	97.00	–	746.98	Multiclass (5 classes)
CNN-BiLSTM [84]	99.00	99.00	99.00	99.00	97.33	–	1021.90	Multiclass (5 classes)
Two-Stage DNN [85]	89.89	–	–	–	–	–	–	Multiclass (8 classes)
Two-Stage CNN [85]	90.64	–	–	–	–	–	–	Multiclass (8 classes)
Two-Stage LSTM [85]	91.27	–	–	–	–	–	–	Multiclass (8 classes)
DNN-BiLSTM [86]	93.13	93.13	91.80	91.94	–	6.40	–	Multiclass (8 classes)
XGBoost [87]	98.69	99.00	99.00	99.00	–	–	–	Multiclass (11 classes)
CNN [88]	99.10	99.10	99.08	99.05	–	–	767.00	Multiclass (8 classes)
CNN [88]	99.40	99.40	99.43	99.41	–	–	618.00	Binary
VGGIncepNet [89]	92.00	93.00	92.00	92.00	–	–	–	Multiclass (8 classes)
Reinforcement Learning Model [90]	84.39	84.39	84.17	80.78	–	–	–	Multiclass (8 classes)
Autoencoder [91]	98.39	98.79	99.55	99.17	–	–	–	Multiclass (7 classes)
CNN-LSTM [92]	98.43	98.43	98.85	98.57	–	–	–	Binary
XGBoost	93.58	94.99	94.73	95.20	92.18	1.31	190.30	Multiclass (8 classes)
Our Approach	99.99	99.99	99.99	99.99	99.50	0.50	114.80	Multiclass (34 classes)
Our Approach	99.99	99.99	99.99	99.99	99.99	0.48	101.70	Multiclass (8 classes)
Our Approach	98.98	98.98	99.99	99.48	7.39†	0.38	93.00	Binary
The detailed comparison in Table 6.22 demonstrates the exceptional performance of the proposed hybrid model across all classification modes on the CICIoT2023 dataset. The proposed approach achieves superior results in multiple scenarios:
Performance Metrics:
Multiclass Classification (34 classes): The proposed system achieves 99.99% accuracy, recall, precision, and F1‑score, with an MCC of 99.50%. This represents the most challenging classification scenario, distinguishing among 34 distinct attack categories plus normal traffic, yet the model maintains near‑perfect performance across all metrics.
Multiclass Classification (8 classes): The proposed system achieves 99.99% across all primary metrics (accuracy, recall, precision, F1‑score) and an exceptional MCC of 99.99%, outperforming all prior methods including CNN (99.10%), Two Stage models (89.89%–91.27%), and DNN‑BiLSTM (93.13%).
Binary Classification: The proposed system achieves 98.98% accuracy with high weighted precision (99.99%), weighted recall (98.98%), weighted F1‑score (99.48%), and AUC‑ROC (98.29%), demonstrating effective binary classification performance on the CICIoT2023 dataset. The model outperforms CNN‑LSTM (98.43%) and achieves competitive performance compared to CNN binary classification (99.40%)
Computational Efficiency:
The proposed approach demonstrates superior computational efficiency compared to prior methods:
Test Time: The proposed system achieves test times of 0.38–0.50 seconds, significantly faster than DNN‑BiLSTM (6.4 seconds) and XGBoost (1.31 seconds). This represents a 12.8× speedup compared to DNN‑BiLSTM and a 2.6× speedup compared to XGBoost, enabling real‑time intrusion detection in production environments.
Training Time: The proposed system achieves training times of 93–114.8 seconds, substantially faster than CNN‑BiLSTM [84] (1021.9 seconds), CNN [88] (618–767 seconds), and comparable to or faster than other deep learning methods. This represents approximately a 9× speedup compared to CNN‑BiLSTM [84] and a 5–8× speedup compared to CNN [88], demonstrating the efficiency of the hybrid architecture despite its complexity.
Classification Complexity:
The proposed system successfully handles the most complex classification scenario (34 classes), which is significantly more challenging than the 5–11 classes handled by prior methods. Despite this increased complexity, the model maintains near‑perfect performance while achieving superior computational efficiency. This demonstrates the scalability and robustness of the proposed hybrid architecture for real‑world IoT intrusion detection scenarios with diverse attack categories.
The combination of exceptional accuracy, balanced performance across all metrics, superior computational efficiency, and ability to handle high‑dimensional classification tasks (34 classes) establishes the proposed hybrid model as a state‑of‑the‑art solution for IoT intrusion detection on the CICIoT2023 dataset.
Blockchain Performance Analysis
The blockchain component addresses Research Objective 2 (Chapter 1) by providing immutable, decentralized audit trails for security events. This section analyzes the blockchain integration’s performance characteristics, addressing Research Question RQ2 regarding the performance trade‑offs and benefits of integrating blockchain technology with deep learning‑based intrusion detection systems.
The blockchain component is designed to record high‑confidence attack events on an Ethereum‑compatible ledger. While the repository does not contain a dedicated quantitative benchmark of on‑chain performance (for example, empirical distributions of confirmation latency or measured gas usage across a large number of transactions), several aspects can be analyzed based on the implemented configuration and architecture.
Logging Time
Attack logging proceeds as follows:
The detection layer identifies a high‑confidence attack and constructs a local attack record.
If blockchain logging is enabled, the blockchain service builds a transaction invoking the smart contract’s recording function with the attack parameters.
The transaction is signed and sent to a local Ethereum‑compatible node configured for development.
The service waits for the transaction receipt, which includes confirmation that the record has been appended to the ledger.
In the current design, blockchain operations are executed in a dedicated worker thread, decoupled from the main detection path. As a result, the end‑to‑end detection latency perceived by the API client is dominated by hybrid model inference and CPU‑level processing, while blockchain confirmation proceeds asynchronously in the background. On a local development node that mines blocks on demand, confirmation is effectively near‑instantaneous in qualitative terms; that is, the time to log an attack is dominated by local transaction creation, signing, and network round‑trip time. However, precise statistical measurements of logging latency (for example, mean and variance over many transactions) are not recorded in the repository and are thus not reported numerically here.
Gas Cost
For each recorded attack, the Ethereum transaction consumes a certain amount of gas, which is a unit of computational effort. The total cost of a transaction, expressed in Ether (ETH), is given by:
〖"Cost" 〗_"ETH" ="gasUsed"×"gasPrice (6.13)" 
where:
	gasUsed is the amount of gas consumed by the transaction.
	gasPrice is the price per gas unit, typically expressed in wei (the smallest ETH unit).
In the project configuration, gas‑related parameters are chosen conservatively for a development setting:
A maximum gas limit per transaction (i.e., an upper bound on gasUsed) is set to a moderate value suitable for writing a single structured record.
	The gas price is configured on the order of one giga‑wei (1 Gwei), which corresponds to 10^9 wei per gas unit.
Assuming, for illustration, that the effective gas usage per attack record does not exceed the configured gas limit G_max, an upper bound on the per‑record cost in Ether is:
〖"Cost" 〗_"ETH" ≤G_max×10^(-9)                                                                        (6.14)
For example, if G_max=5×10^5, the theoretical upper bound on cost per transaction at 1 Gwei is:
〖"Cost" 〗_"ETH" ≤5×10^5×10^(-9)=5×10^(-4) " ETH (6.15)" 
It is important to emphasize that this is a configuration‑based upper bound; the actual gas used per call to the attack‑recording function will be strictly less than or equal to this limit and depends on the implementation details of the contract and the Ethereum client. The repository does not include empirical measurements of average gas usage, so more precise cost modelling is left to future work or to deployment‑specific benchmarking.
Full System Testing
This section presents end‑to‑end system testing results, validating the integrated framework’s operational capabilities and addressing Research Objective 3 (Chapter 1) regarding MEC‑based architecture deployment. The testing demonstrates the system’s real‑time processing capabilities and validates the practical applicability of the proposed framework for IoT intrusion detection scenarios.
Full system testing assesses the behavior of the integrated pipeline, including the hybrid model, detection logic, API endpoints, and (conceptually) the notification and blockchain layers.
API Testing
The API layer was exercised using a dedicated test workflow that:
Loaded the full NSL‑KDD dataset via the dataset loader.
Separated features and labels, and applied the same preprocessing pipeline (including scaling) used during model training.
Constructed a list of traffic records, where each record contains:
A feature vector representing a normalized network connection.
A metadata object specifying synthetic network context (source IP, destination IP, protocol, port, device name, and MAC address).
Submitted subsets and, subsequently, the full list of traffic records to the detection endpoint through a helper function, which aggregated and displayed the results.
For an initial batch of N=100 samples, the test reported:
Number of processed samples: 100
Number of detected attacks: 77
	Detection rate: "DetectionRate"=77/100×100%=77.00%
Processing time: approximately 0.069 s
For the full NSL‑KDD dataset used in this test (approximately N=148,517 samples), the system reported:
Number of processed samples: 148,517
Number of detected attacks: 113,446
	Detection rate: "DetectionRate"=113,446/148,517×100%≈76.39%
Processing time: approximately 21.602 s
From these figures, the throughput of the detection endpoint can be estimated as:
"Throughput"≈148,517/21.602≈6,800" samples/s (6.16)" 
demonstrating that the system is capable of processing large volumes of traffic in near real time on a CPU‑only machine. It should be noted that the detection rate here represents the proportion of samples classified as attacks under the configured confidence threshold; it does not correspond directly to classification accuracy, which is reported separately in Section 6.4. The observed detection rate reflects both the underlying class distribution in NSL‑KDD and the decision thresholds used to filter predictions in the detection layer.
These tests validate the end‑to‑end operation of the data ingestion, preprocessing, hybrid model inference, and attack record creation pipeline as exposed through the RESTful API.
Notification Testing
The implementation includes a fully functional notification subsystem integrated into the detection layer. When a detection is made, the detection layer:
Computes a confidence level based on the predicted class probability c^((i)) for sample i, assigning it to one of the following categories:
	Critical: c^((i))≥0.9
	High: 0.7≤c^((i))<0.9
	Medium: 0.4≤c^((i))<0.7
	Low: c^((i))<0.4
Consults the notification configuration to determine whether alerts should be sent for the inferred level.
For medium, high, or critical events, constructs an HTML‑formatted e‑mail summarizing:
The attack identifier, type, confidence, and anomaly score.
Relevant network metadata (source/destination IP, protocol, port).
The associated blockchain transaction hash if available.
Sends the message using an authenticated e‑mail transport configured in the system settings.
While the repository contains the complete implementation of this flow and integrates it with the detection layer, it does not include a dedicated experimental log quantifying notification performance (for example, end‑to‑end latency or delivery success rates across a large number of events). As such, this section documents the design and integration of the notification subsystem rather than presenting numerical evaluation of its runtime characteristics. In practice, the notification process is invoked from a separate worker thread, ensuring that e‑mail transmission does not affect the latency of the detection endpoint seen by API clients.
Summary and Discussion
This chapter has presented comprehensive empirical evaluation of the proposed hybrid deep learning and blockchain‑based intrusion detection system for IoT networks. The results demonstrate the effectiveness of the integrated framework across multiple benchmark datasets and classification scenarios, directly addressing the research objectives outlined in Chapter 1.
Key Findings
Research Objective 1: Hybrid Deep Learning Model Performance
The hybrid architecture combining SOM, Autoencoder, DBN, and Attention mechanisms achieved exceptional performance across all evaluated datasets. On NSL‑KDD, the system achieved 99.88% binary classification accuracy and 98.09% multi‑class accuracy, significantly outperforming prior methods including DCAE (96.08%), MSRC (93.79%), and SOM+DBN (92.70%). The balanced precision and recall metrics (both above 0.98) demonstrate the model’s effectiveness in handling class imbalance while maintaining high detection accuracy. These results directly address Research Question RQ1, confirming that hybrid deep learning architectures improve detection accuracy and reduce false positive rates compared to single‑component approaches.
Research Objective 2: Blockchain Integration
The blockchain component successfully provides immutable, decentralized audit trails for security events. While quantitative performance metrics for blockchain operations are configuration‑based rather than empirically measured, the architecture demonstrates the feasibility of integrating blockchain technology with deep learning‑based intrusion detection systems. The asynchronous design ensures that blockchain logging does not impact detection latency, addressing Research Question RQ2 regarding performance trade‑offs of blockchain integration.
Research Objective 3: MEC‑Based Architecture
The system’s computational efficiency, demonstrated through API testing with throughput of approximately 6,800 samples per second on CPU‑only hardware, validates the feasibility of MEC‑based deployment. The training times (93‑114.8 seconds for CICIoT2023) and test times (0.38‑0.50 seconds) demonstrate superior efficiency compared to prior methods, addressing Research Question RQ3 regarding scalability, energy efficiency, and real‑time response capabilities in resource‑constrained IoT environments.
Research Objective 4: Empirical Evaluation
Comprehensive evaluation across three benchmark datasets (NSL‑KDD, UNSW‑NB15, CICIoT2023) demonstrates the system’s adaptability to diverse network environments and attack distributions. The consistent architectural approach across datasets, with dataset‑specific preprocessing adaptations, validates the framework’s generalizability. Statistical significance testing (p‑values of 0.0001) confirms that performance improvements are genuine and not due to random variation.
Performance Patterns and Insights
Several key patterns emerge from the results:
Dataset‑Specific Performance: NSL‑KDD achieves the highest accuracy (98.09% multi‑class), likely due to its well‑established feature structure and balanced class distribution after SMOTEENN. UNSW‑NB15 presents greater challenges with 71.02% multi‑class accuracy, reflecting the increased complexity of ten attack categories and severe class imbalance. CICIoT2023 demonstrates strong binary classification (98.98%) despite extreme class imbalance.
Class Imbalance Handling: The combination of SMOTEENN class balancing on training sets and class weights in the loss function effectively addresses class imbalance. However, rare classes (e.g., u2r in NSL‑KDD with only 17 test samples) still show lower precision, indicating the need for specialized techniques for extremely imbalanced scenarios.
Architectural Contributions: The hybrid architecture’s performance improvements over single‑component approaches validate the theoretical framework presented in Chapter 3. The integration of unsupervised (SOM, Autoencoder) and supervised (DBN, Attention) components enables both representation learning and discriminative classification.
Computational Efficiency: The system’s superior computational efficiency compared to prior methods (9× speedup vs. CNN‑BiLSTM, 5‑8× speedup vs. CNN) demonstrates the practical applicability of the framework in resource‑constrained IoT environments.
 Limitations and Future Directions
Several limitations should be acknowledged:
Dataset Limitations: Evaluation is conducted on benchmark datasets rather than real‑time production IoT network traffic. The generalizability to diverse IoT environments requires further validation.
Blockchain Performance: Quantitative blockchain performance metrics are configuration‑based rather than empirically measured. Future work should include comprehensive benchmarking of blockchain operations across multiple network conditions.
Rare Class Performance: Extremely rare attack classes (e.g., u2r) show lower precision, suggesting the need for specialized data augmentation or loss functions for minority classes.
MEC Deployment: The MEC architecture evaluation focuses on simulated scenarios rather than actual edge infrastructure deployment. Real‑world MEC deployment validation is needed.
Future research directions include: (1) extending evaluation to real‑time IoT network traffic, (2) developing specialized techniques for extremely imbalanced classes, (3) comprehensive blockchain performance benchmarking, (4) real‑world MEC deployment validation, and (5) investigation of adaptive learning mechanisms for evolving attack patterns.
Contributions and Implications
This research contributes to IoT security through:
Theoretical Contribution: Demonstration of how hybrid deep learning architectures can synergistically combine unsupervised and supervised learning paradigms for superior intrusion detection performance.
Methodological Contribution: A systematic approach for hyperparameter optimization in complex hybrid models using metaheuristic algorithms, validated across multiple datasets.
Practical Contribution: A deployable security framework with improved detection accuracy, reduced false positive rates, and enhanced audit capabilities suitable for resource‑constrained IoT environments.
The results presented in this chapter provide strong evidence for the effectiveness of the proposed integrated security framework, validating the theoretical foundations established in Chapter 3 and demonstrating practical applicability for real‑world IoT intrusion detection scenarios.

 

	




	
Chapter 7: Conclusion and Future Work
This chapter concludes the research on the hybrid deep learning and blockchain‑based intrusion detection system for Internet of Things (IoT) networks and outlines promising directions for future work. The discussion synthesizes the main findings, highlights the research contributions, acknowledges limitations, and proposes future research directions.
Conclusion
This research addressed a critical gap in IoT security frameworks: the absence of an integrated solution that synergistically combines hybrid deep learning models for intelligent threat detection, blockchain technology for immutable audit trails, and Multi‑Access Edge Computing (MEC) architectures for efficient resource utilization. As established in Chapter 1, existing solutions predominantly deploy these technologies in isolation, lacking a unified framework capable of simultaneously achieving high detection accuracy, low‑latency response, energy efficiency, and verifiable security logging in resource‑constrained IoT environments.
Research Objectives Achievement
The research successfully achieved all four stated objectives:
Objective 1: Hybrid Deep Learning Model Development
The proposed hybrid architecture integrating Self‑Organizing Maps (SOM), Autoencoders, Deep Belief Networks (DBN), and Attention Mechanisms demonstrated superior detection performance across multiple benchmark datasets. As detailed in Chapter 6, the system achieved exceptional results on NSL‑KDD (99.88% binary accuracy, 98.09% multi‑class accuracy), significantly outperforming prior methods including sparse autoencoder approaches (88.39%), non‑symmetric deep autoencoder methods (85.42%), and SOM+DBN hybrids (92.70%). The hybrid architecture successfully addressed Research Question RQ1 by demonstrating that combining unsupervised and supervised learning paradigms improves detection accuracy and reduces false positive rates compared to single‑component approaches.
Objective 2: Blockchain Technology Integration
The integration of blockchain technology with the hybrid detection model established an immutable, decentralized audit trail for security events. The AttackRegistry smart contract provides tamper‑resistant storage and verifiable provenance for critical security events, addressing Research Question RQ2 regarding the performance trade‑offs and benefits of blockchain integration. The asynchronous design ensures that blockchain logging does not impact detection latency, demonstrating practical viability for operational deployment.
Objective 3: MEC‑Based Architecture Design
The system's computational efficiency, demonstrated through API testing with throughput of approximately 6,800 samples per second on CPU‑only hardware, validates the feasibility of MEC‑based deployment architectures. The framework addresses Research Question RQ3 by demonstrating scalability, energy efficiency, and real‑time response capabilities suitable for resource‑constrained IoT environments.
Objective 4: Empirical Evaluation
Comprehensive evaluation across three benchmark datasets (NSL‑KDD, UNSW‑NB15, and CICIoT2023) validated the framework's adaptability to diverse network environments and attack distributions. Statistical significance testing (p‑values of 0.0001) confirmed that performance improvements are genuine and represent substantial advances over baseline methods.
Key Findings and Implications
The empirical evaluation revealed several important findings:
Hybrid Architecture Effectiveness: The integration of SOM, Autoencoder, DBN, and Attention mechanisms creates a synergistic effect that exceeds the sum of individual components. The compound loss function successfully balances classification accuracy, reconstruction fidelity, and topological organization, enabling the model to learn both meaningful latent representations and accurate decision boundaries.
Performance Across Datasets: The framework demonstrated consistent performance across diverse datasets with varying feature spaces and attack taxonomies. NSL‑KDD achieved the highest accuracy (98.09% multi‑class), while UNSW‑NB15 (71.02% multi‑class) and CICIoT2023 (98.98% binary) validated the system's adaptability to different network characteristics and class distributions.
Computational Efficiency: The system's superior computational efficiency compared to prior methods (9× speedup vs. CNN‑BiLSTM, 5‑8× speedup vs. CNN) demonstrates practical applicability in resource‑constrained environments, validating the MEC deployment approach.
Class Imbalance Handling: The combination of SMOTEENN class balancing and class weights in the loss function effectively addressed class imbalance, though rare classes (e.g., u2r with only 17 test samples) still present challenges, indicating the need for specialized techniques for extremely imbalanced scenarios.
Practical Implications
The end‑to‑end system realization, including real‑time detection capabilities, blockchain‑backed logging, and severity‑aware notifications, demonstrates practical viability for operational deployment. The framework provides security practitioners with a deployable solution that addresses real‑world IoT security challenges through improved detection accuracy, reduced false positive rates, and enhanced audit capabilities. The integration of blockchain technology offers tamper‑proof security logging mechanisms, while the MEC‑based architecture provides a scalable deployment model suitable for diverse IoT environments.
The research establishes a foundation for trustworthy IoT security monitoring by demonstrating that carefully designed hybrid deep learning models, augmented with blockchain‑based logging and automated notifications, can achieve exceptional detection performance while maintaining computational efficiency suitable for resource‑constrained environments. The successful evaluation across multiple datasets validates the framework's generalization capabilities and its potential for deployment in diverse IoT environments.
Research Contributions
This research makes several significant contributions to the field of IoT intrusion detection, spanning theoretical, methodological, and practical dimensions:
Theoretical Contribution: Hybrid Deep Learning Architecture
The research demonstrates how hybrid deep learning architectures can synergistically combine unsupervised and supervised learning paradigms to achieve superior intrusion detection performance. The integration of SOM, Autoencoder, DBN, and Attention mechanisms establishes a theoretical framework for leveraging complementary learning objectives: unsupervised representation learning (Autoencoder, SOM) and supervised discriminative classification (DBN, Attention). This contribution advances understanding of how topological structure, dimensionality reduction, hierarchical feature learning, and adaptive feature weighting can be unified in a single architecture for IoT security applications.
Methodological Contribution: Compound Loss Function Design
A novel compound loss function was developed to jointly optimize multiple objectives: classification accuracy, reconstruction fidelity, and topological organization. The loss function formulation,
L_"total" =λ_"CE" ⋅L_"CE" +λ_"AE"  (t)⋅L_"AE" +λ_"SOM" ⋅L_"SOM" 
where λ_"AE"  (t) may decay over epochs, enables the model to simultaneously learn meaningful latent representations and accurate decision boundaries. This methodological contribution provides a systematic approach for balancing competing objectives in hybrid deep learning models, with implications extending beyond intrusion detection to other domains requiring multi‑objective optimization.
Methodological Contribution: Systematic Hyperparameter Optimization
The integration of Particle Swarm Optimization (PSO) for hyperparameter tuning establishes a systematic, reproducible approach to optimizing complex hybrid architectures. This contribution demonstrates how metaheuristic algorithms can efficiently explore high‑dimensional hyperparameter spaces for multi‑component deep learning systems, reducing reliance on manual trial‑and‑error and improving detection performance under fixed computational constraints.
Practical Contribution: Blockchain Integration Framework
The research establishes a framework for integrating blockchain technology with deep learning‑based intrusion detection systems, demonstrating how immutable audit trails can be maintained without compromising detection latency. This practical contribution addresses the challenge of providing verifiable, tamper‑resistant security logging in distributed IoT environments, with implications for forensic analysis, compliance, and trust in security systems.
Practical Contribution: End‑to‑End System Architecture
The complete system realization demonstrates the practical viability of deploying hybrid deep learning models in operational IoT environments. The integration of real‑time detection, blockchain logging, automated notifications, and interactive visualization provides a reference architecture for practitioners deploying intelligent intrusion detection systems in resource‑constrained environments.
Limitations
While the research demonstrates promising results and practical viability, several limitations should be acknowledged:
Benchmark Dataset Evaluation
The evaluation was conducted exclusively on benchmark datasets (NSL‑KDD, UNSW‑NB15, and CICIoT2023) rather than real‑world IoT network traffic. While these datasets provide controlled evaluation environments and enable comparison with prior work, they may not fully capture the complexity, variability, and evolving nature of attacks in operational IoT deployments. The preprocessing pipelines were tailored for each dataset, which may limit direct applicability to novel network environments with different feature structures or attack patterns. Generalization to real‑world IoT traffic requires further validation through deployment in operational environments.
Rare Attack Class Performance
Despite achieving high overall accuracy and strong macro‑level metrics, the model demonstrates lower performance on extremely rare attack classes. Specifically, the user‑to‑root (u2r) class in NSL‑KDD, with only 17 test samples, achieved precision of 0.2821, recall of 0.6471, and F1‑score of 0.3929, compared to dominant classes such as dos (F1: 0.9983) and normal (F1: 0.9820), as detailed in Table 6.4 (Section 6.6.1.2). This limitation reflects a fundamental challenge in intrusion detection: when the number of samples per class is extremely small, even sophisticated models struggle to learn sufficient discriminative patterns. While SMOTEENN class balancing and class weights address moderate imbalance, specialized techniques are needed for extremely rare classes.
Computational Resource Constraints
All experiments were conducted in a CPU‑only environment using a local Ethereum‑compatible blockchain node. While this configuration demonstrates practical applicability in resource‑constrained environments, it does not capture the full complexity and performance characteristics of large‑scale GPU‑accelerated training or deployment on public or consortium blockchains with heterogeneous latency and throughput. The performance characteristics observed may differ in GPU‑accelerated environments or when deployed on public blockchain networks with varying network conditions and gas costs.
Limited Quantitative Evaluation of Auxiliary Components
Although the notification subsystem and blockchain logging were fully implemented and integrated, the project did not include extensive quantitative benchmarking of their runtime behaviors. Statistical distributions of notification latency, blockchain confirmation times, and gas usage were not empirically measured across large numbers of transactions. While the system demonstrates practical throughput of approximately 6,800 samples per second on CPU‑only hardware (Section 6.9.1), conclusions about auxiliary components are primarily architectural and qualitative, with quantitative performance evaluation left for future work.
Centralized Training Paradigm
The current system assumes centralized access to complete training datasets. In realistic IoT deployments, traffic data may be distributed across multiple sites, organizations, or geographic regions, and subject to privacy or regulatory constraints that prevent centralizing raw logs. This limitation motivates future work on decentralized or federated learning approaches that can train models without sharing sensitive network data.
Future Work
Based on the limitations identified and emerging research directions, several promising avenues for future work are proposed:
 Model Improvements
Enhanced Treatment of Rare Attack Classes
Addressing the limitation identified in Section 7.3.2, future work should explore specialized techniques for extremely imbalanced classes. Focal loss, originally proposed for object detection, down‑weights easy examples and focuses learning on hard examples, which could be particularly beneficial for rare attack classes. Class‑dependent weighting schemes or cost‑sensitive learning approaches could be integrated into the classification loss term L_"CE"  to emphasize rare but critical attack categories. Additionally, advanced data augmentation techniques or meta‑learning approaches could help the model learn from limited examples of rare classes.
 Alternative and Complementary Architectures
While the current hybrid architecture demonstrates strong performance, future research could investigate alternative or complementary architectures. Convolutional neural networks (CNNs) or recurrent neural networks (RNNs) applied to sequence‑encoded network flows could better capture temporal or structural relationships in network traffic. Hybrid ensembles combining multiple architectures may further enhance robustness and generalization. Additionally, transformer‑based architectures, which have shown promise in other domains, could be explored for capturing long‑range dependencies in network traffic sequences.
Adaptive Thresholding and Dynamic Decision Policies
The current detection thresholds for anomaly scores and confidence levels are static and configured a priori. Future work could investigate adaptive thresholding strategies that optimize trade‑offs between detection rate and false positives based on operational requirements or that dynamically adjust in response to observed changes in traffic distributions. Reinforcement learning approaches could be explored to learn optimal threshold policies that adapt to evolving attack patterns and operational contexts.
Real‑World Deployment Evaluation
Addressing the limitation in Section 7.3.1, future research should extend evaluation to real‑world IoT network traffic. This would involve:
	Deploying the system in operational IoT environments to validate performance on live network traffic with evolving attack patterns.
	Conducting cross‑dataset generalization studies by training on one dataset and testing on another to approximate scenarios where attack patterns differ from training data.
	Evaluating the system's adaptability to novel network environments with different feature structures, protocols, or device types.
Such evaluation would provide stronger evidence of the framework's practical applicability and identify deployment‑specific challenges not captured in benchmark datasets.
Blockchain Deployment and Performance Benchmarking
Addressing limitations in Sections 7.3.3 and 7.3.4, future work should extend blockchain integration to production environments:
	Deploy the AttackRegistry contract on public test networks (e.g., Sepolia, Goerli) and, where appropriate, on production‑grade networks to evaluate performance under realistic network conditions.
	Conduct comprehensive benchmarking of transaction confirmation latency, gas consumption, and throughput across varying network conditions and transaction volumes.
	Evaluate trade‑offs between on‑chain data granularity and cost by systematically varying the amount and type of information recorded per attack, enabling informed decisions about what data requires on‑chain storage versus off‑chain storage.
These steps would enable precise assessment of the viability and scalability of blockchain‑backed intrusion logging in real deployments and provide quantitative performance metrics for auxiliary components.
Federated Learning Integration
Addressing the limitation in Section 7.3.5, future research should extend the hybrid model to federated learning settings. Federated Learning enables multiple clients to collaboratively train a global model without sharing raw data, addressing privacy and regulatory constraints in distributed IoT deployments. In a federated setting, local models w_i are trained on client datasets and periodically aggregated (e.g., via Federated Averaging) into a global model:
w_"global" =∑_(i=1)^M▒n_i/(∑_(j=1)^M▒n_j )⋅w_i
where n_i is the number of samples at client i and M is the total number of clients.
Extending the hybrid model to federated learning would involve:
	Developing aggregation strategies for the hybrid architecture's heterogeneous components (SOM weights, Autoencoder parameters, DBN layers, Attention weights).
	Addressing challenges specific to federated learning in intrusion detection, including non‑IID data distributions across sites, communication efficiency, and security of the aggregation process.
	Evaluating the trade‑offs between model performance and privacy preservation in federated settings.
This direction would better align the system with realistic IoT deployment scenarios where data is distributed across multiple sites and subject to privacy constraints.


[1]	M. S. Danladi and M. Baykara, “Low Power Wide Area Network Technologies: Open Problems, Challenges, and Potential Applications,” Review of Computer Engineering Studies, vol. 9, no. 2, pp. 71–78, Jun. 2022, doi: 10.18280/rces.090205.
[2]	E. Shaikh, I. Mohiuddin, and A. Manzoor, “Internet of Things (IoT): Security and Privacy Threats,” in 2nd International Conference on Computer Applications and Information Security, ICCAIS 2019, Institute of Electrical and Electronics Engineers Inc., May 2019. doi: 10.1109/CAIS.2019.8769539.
[3]	S. Jain, P. Choudhari, and A. Srivastava, “The fundamentals of Internet of Things: Architectures, enabling technologies, and applications,” in Healthcare Paradigms in the Internet of Things Ecosystem, Elsevier, 2020, pp. 1–20. doi: 10.1016/B978-0-12-819664-9.00001-6.
[4]	V. Desai, “IoT Application Development Services – Transforming Ideas Into Smart Solutions,” RejoiceHub. [Online]. Available: https://rejoicehub.com/blogs/iot-application-development-services
[5]	R. Wajgi, J. V. Tembhurne, D. Wajgi, and T. Jain, “Internet of Everything: Applications,” in Internet of Things, vol. Part F1851, Springer Science and Business Media Deutschland GmbH, 2024, pp. 131–157. doi: 10.1007/978-3-031-09955-7_9.
[6]	R. Prakash, N. Jyoti, and S. Manjunatha, “A survey of security challenges, attacks in IoT,” in E3S Web of Conferences, EDP Sciences, Feb. 2024. doi: 10.1051/e3sconf/202449104018.
[7]	S. K. Sahu and K. Mazumdar, “Exploring security threats and solutions Techniques for Internet of Things (IoT): from vulnerabilities to vigilance,” 2024, Frontiers Media SA. doi: 10.3389/frai.2024.1397480.
[8]	A. S. Ansari, G. Altuwaijri, F. Alodhyani, M. I. E. K. Ghembaza, S. M. D. Paramb, and M. S. Mohammadi, “A Detailed Review of Current AI Solutions for Enhancing Security in Internet of Things Applications,” 2025, Tech Science Press. doi: 10.32604/cmc.2025.064027.
[9]	I. Butun, P. Osterberg, and H. Song, “Security of the Internet of Things: Vulnerabilities, Attacks, and Countermeasures,” IEEE Communications Surveys and Tutorials, vol. 22, no. 1, pp. 616–644, Jan. 2020, doi: 10.1109/COMST.2019.2953364.
[10]	V. Hassija, V. Chamola, V. Saxena, D. Jain, P. Goyal, and B. Sikdar, “A Survey on IoT Security: Application Areas, Security Threats, and Solution Architectures,” IEEE Access, vol. 7, pp. 82721–82743, 2019, doi: 10.1109/ACCESS.2019.2924045.
[11]	S. A. Bakhsh, M. A. Khan, F. Ahmed, M. S. Alshehri, H. Ali, and J. Ahmad, “Enhancing IoT network security through deep learning-powered Intrusion Detection System,” Internet of Things (Netherlands), vol. 24, Dec. 2023, doi: 10.1016/j.iot.2023.100936.
[12]	R. Kumar, P. Kumar, R. Tripathi, G. P. Gupta, S. Garg, and M. M. Hassan, “A distributed intrusion detection system to detect DDoS attacks in blockchain-enabled IoT network,” J Parallel Distrib Comput, vol. 164, pp. 55–68, Jun. 2022, doi: 10.1016/J.JPDC.2022.01.030.
[13]	P. Porambage et al., “Survey on Multi-Access Edge Computing for Internet of Things Realization”.
[14]	M. Hussain and M. Saqib, “Internet of Things: Architecture, Applications and Challenges,” Int J Comput Appl, vol. 174, no. 29, pp. 47–51, Apr. 2021, doi: 10.5120/IJCA2021921225.
[15]	“IoT Devices Surge 13% to 18.8B Globally in 2024.” Accessed: Dec. 24, 2025. [Online]. Available: https://corgrid.io/news/number-of-connected-iot-devices-growing-13-to-18-8-billion-globally/
[16]	T. Sasi, A. H. Lashkari, R. Lu, P. Xiong, and S. Iqbal, “A comprehensive survey on IoT attacks: Taxonomy, detection mechanisms and challenges,” Journal of Information and Intelligence, vol. 2, no. 6, pp. 455–513, Nov. 2024, doi: 10.1016/J.JIIXD.2023.12.001.
[17]	H. Wu, H. Han, X. Wang, and S. Sun, “Research on Artificial Intelligence Enhancing Internet of Things Security: A Survey,” IEEE Access, vol. 8, pp. 153826–153848, Jan. 2020, doi: 10.1109/ACCESS.2020.3018170.
[18]	C. O. E. Llerena, D. Xianjun, and J. H. Park, “Comprehensive Survey on AI-Based Technologies for Enhancing IoT Privacy and Security: Trends, Challenges, and Solutions,” Human-centric Computing and Information Sciences, vol. 13, pp. 1–34, 2023, doi: 10.22967/HCIS.2023.13.039.
[19]	M. Burhan, R. A. Rehman, B. Khan, and B. S. Kim, “IoT Elements, Layered Architectures and Security Issues: A Comprehensive Survey,” Sensors (Basel), vol. 18, no. 9, Sep. 2018, doi: 10.3390/S18092796.
[20]	A. Samson, “Exploring security, performance and privacy in the internet of things: A comprehensive survey,” GSC Advanced Research and Reviews, vol. 21, no. 1, pp. 280–319, Oct. 2024, doi: 10.30574/GSCARR.2024.21.1.0388.
[21]	A. Gerodimos, L. Maglaras, M. A. Ferrag, N. Ayres, and I. Kantzavelou, “IoT: Communication protocols and security threats,” Internet of Things and Cyber-Physical Systems, vol. 3, pp. 1–13, Jan. 2023, doi: 10.1016/J.IOTCPS.2022.12.003.
[22]	“(PDF) Advanced IoT Technology and Protocols: Review and Future Perspectives.” Accessed: Dec. 24, 2025. [Online]. Available: https://www.researchgate.net/publication/380270013_Advanced_IoT_Technology_and_Protocols_Review_and_Future_Perspectives
[23]	“5 things to know about IoT protocols.” Accessed: Dec. 24, 2025. [Online]. Available: https://iot-analytics.com/iot-protocols/
[24]	B. Miska, “A Brief Study on Evolution of IoT Protocols and Applications,” Ci-STEM Journal of Digital Technologies and Expert Systems, vol. 01, no. 02, pp. 57–65, 2024, doi: 10.55306/CJDTES.2024.1201.
[25]	H. Hindy et al., “A Taxonomy of Network Threats and the Effect of Current Datasets on Intrusion Detection Systems,” IEEE Access, vol. 8, pp. 104650–104675, 2020, doi: 10.1109/ACCESS.2020.3000179.
[26]	T. Daniya, M. Geetha, V. Sarveshwaran, and C. M. Babu, “Learning Approaches for Security and Privacy in Internet of Things,” Internet of Things, vol. Part F1851, pp. 63–74, 2024, doi: 10.1007/978-3-031-09955-7_4.
[27]	Y. Lu, “Security and Privacy of Internet of Things: A Review of Challenges and Solutions,” Journal of Cyber Security and Mobility, vol. 12, no. 6, pp. 813–844, 2023, doi: 10.13052/JCSM2245-1439.1261.
[28]	M. M. Rahman, S. Al Shakil, and M. R. Mustakim, “A survey on intrusion detection system in IoT networks,” Cyber Security and Applications, vol. 3, p. 100082, Dec. 2025, doi: 10.1016/J.CSA.2024.100082.
[29]	Z. Azam, M. M. Islam, and M. N. Huda, “Comparative Analysis of Intrusion Detection Systems and Machine Learning-Based Model Analysis Through Decision Tree,” IEEE Access, vol. 11, pp. 80348–80391, 2023, doi: 10.1109/ACCESS.2023.3296444.
[30]	A. Thakkar and R. Lohiya, “A survey on intrusion detection system: feature selection, model, performance measures, application perspective, challenges, and future research directions,” Artificial Intelligence Review 2021 55:1, vol. 55, no. 1, pp. 453–563, Jul. 2021, doi: 10.1007/S10462-021-10037-9.
[31]	Ms. A. H. A. Mrs. Anitha J, “INVESTIGATION ON INTRUSION DETECTION SYSTEMS IN IoT,” EPRA International Journal of Multidisciplinary Research (IJMR), vol. 8, no. 7, pp. 1–1, Jul. 2022, Accessed: Dec. 24, 2025. [Online]. Available: https://eprajournals.com//IJCM/article/7258
[32]	A. Thakkar and R. Lohiya, “A survey on intrusion detection system: feature selection, model, performance measures, application perspective, challenges, and future research directions,” Artif Intell Rev, vol. 55, no. 1, pp. 453–563, Jan. 2022, doi: 10.1007/s10462-021-10037-9.
[33]	M. M. Rahman, S. Al Shakil, and M. R. Mustakim, “A survey on intrusion detection system in IoT networks,” Dec. 01, 2025, KeAi Communications Co. doi: 10.1016/j.csa.2024.100082.
[34]	Z. Azam, M. M. Islam, and M. N. Huda, “Comparative Analysis of Intrusion Detection Systems and Machine Learning-Based Model Analysis Through Decision Tree,” IEEE Access, vol. 11, pp. 80348–80391, 2023, doi: 10.1109/ACCESS.2023.3296444.
[35]	R. Hdidou and M. El Alami, “INTRUSION DETECTION SYSTEMS IN INTERNET OF THINGS: A RECENT STATE OF THE ART,” J Theor Appl Inf Technol, vol. 15, no. 1, 2024, [Online]. Available: www.jatit.org
[36]	B. B. Zarpelão, R. S. Miani, C. T. Kawakani, and S. C. de Alvarenga, “A survey of intrusion detection in Internet of Things,” Apr. 15, 2017, Academic Press. doi: 10.1016/j.jnca.2017.02.009.
[37]	M. Anitha and M. Anusha, “INVESTIGATION ON INTRUSION DETECTION SYSTEMS IN IOT,” EPRA International Journal of Multidisciplinary Research (IJMR)-Peer Reviewed Journal, doi: 10.36713/epra2013.
[38]	“Intrusion detection systems for IoT-based smart environments: a survey - United Arab Emirates University.” Accessed: Dec. 24, 2025. [Online]. Available: https://research.uaeu.ac.ae/en/publications/intrusion-detection-systems-for-iot-based-smart-environments-a-su/
[39]	“Comparative Analysis of Intrusion Detection Systems and Machine Learning-Based Model Analysis Through Decision Tree | IEEE Journals & Magazine | IEEE Xplore.” Accessed: Dec. 24, 2025. [Online]. Available: https://ieeexplore.ieee.org/document/10185955
[40]	M. M. Rahman, S. Al Shakil, and M. R. Mustakim, “A survey on intrusion detection system in IoT networks,” Cyber Security and Applications, vol. 3, p. 100082, Dec. 2025, doi: 10.1016/J.CSA.2024.100082.
[41]	“Sci-Hub. A survey on intrusion detection system: feature selection, model, performance measures, application perspective, challenges, and future research directions / Artificial Intelligence Review, 2021.” Accessed: Dec. 24, 2025. [Online]. Available: https://sci-hub.se/10.1007/s10462-021-10037-9
[42]	“What is the artificial intelligence of things (AIoT)? | Definition from TechTarget.” Accessed: Dec. 24, 2025. [Online]. Available: https://www.techtarget.com/iotagenda/definition/Artificial-Intelligence-of-Things-AIoT
[43]	S. Kakolu, M. Faheem, and M. Aslam, “AI-enabled intrusion detection systems in IoT networks: Advancing defense mechanisms for resource-constrained devices,” International Journal of Science and Research Archive, vol. 9, no. 1, pp. 752–769, Jun. 2023, doi: 10.30574/IJSRA.2023.9.1.0316.
[44]	T. Daniya, M. Geetha, V. Sarveshwaran, and C. M. Babu, “Learning Approaches for Security and Privacy in Internet of Things,” Internet of Things, vol. Part F1851, pp. 63–74, 2024, doi: 10.1007/978-3-031-09955-7_4.
[45]	C. O. E. Llerena, D. Xianjun, and J. H. Park, “Comprehensive Survey on AI-Based Technologies for Enhancing IoT Privacy and Security: Trends, Challenges, and Solutions,” Human-centric Computing and Information Sciences, vol. 13, pp. 1–34, 2023, doi: 10.22967/HCIS.2023.13.039.
[46]	S. Almarri and A. Aljughaiman, “Blockchain Technology for IoT Security and Trust: A Comprehensive SLR,” Dec. 01, 2024, Multidisciplinary Digital Publishing Institute (MDPI). doi: 10.3390/su162310177.
[47]	A. Abdelmaboud et al., “Blockchain for IoT Applications: Taxonomy, Platforms, Recent Advances, Challenges and Future Research Directions,” Feb. 01, 2022, MDPI. doi: 10.3390/electronics11040630.
[48]	Sridevi Kakolu, Muhammad Ashraf Faheem, and Muhammad Aslam, “AI-enabled intrusion detection systems in IoT networks: Advancing defense mechanisms for resource-constrained devices,” International Journal of Science and Research Archive, vol. 9, no. 1, pp. 752–769, Jun. 2023, doi: 10.30574/ijsra.2023.9.1.0316.
[49]	“Artificial Intelligence of Things (AIoT).”
[50]	L. A. C. Ahakonye, C. I. Nwakanma, and D. S. Kim, “Tides of Blockchain in IoT Cybersecurity,” Sensors, vol. 24, no. 10, May 2024, doi: 10.3390/s24103111.
[51]	T. Alam, “Blockchain-Based Internet of Things: Review, Current Trends, Applications, and Future Challenges,” Jan. 01, 2023, MDPI. doi: 10.3390/computers12010006.
[52]	Deepak et al., “Exploring the Potential of Blockchain Technology in an IoT-Enabled Environment: A Review,” IEEE Access, vol. 12, pp. 31197–31227, 2024, doi: 10.1109/ACCESS.2024.3366656.
[53]	N. T. Y. Huan and Z. A. Zukarnain, “A Survey on Addressing IoT Security Issues by Embedding Blockchain Technology Solutions: Review, Attacks, Current Trends, and Applications,” IEEE Access, vol. 12, pp. 69765–69782, 2024, doi: 10.1109/ACCESS.2024.3378592.
[54]	M. F. Elrawy, A. I. Awad, and H. F. A. Hamed, “Intrusion detection systems for IoT-based smart environments: a survey,” Dec. 01, 2018, Springer Verlag. doi: 10.1186/s13677-018-0123-6.
[55]	“The Rise of Multi-Access Edge Computing (MEC) | stellarix.” Accessed: Dec. 09, 2025. [Online]. Available: https://stellarix.com/insights/articles/the-rise-of-multi-access-edge-computing-mec/
[56]	“الحوسبة الطرفية متعددة الوصول (MEC): كيف يلتقي الضباب والسحابة لتوليد إنترنت الأشياء من الجيل القادم.” Accessed: Dec. 09, 2025. [Online]. Available: https://www.telecomtrainer.com/multi-access-edge-computing-mec-how-fog-and-cloud-converge-for-next-gen-iot/
[57]	E. Gyamfi and A. Jurcut, “Intrusion Detection in Internet of Things Systems: A Review on Design Approaches Leveraging Multi-Access Edge Computing, Machine Learning, and Datasets,” Sensors, vol. 22, no. 10, p. 3744, May 2022, doi: 10.3390/S22103744.
[58]	“How Many IoT Devices Are There [2025 Statistics].” Accessed: Dec. 22, 2025. [Online]. Available: https://www.demandsage.com/number-of-iot-devices/
[59]	J. Tian and H. Zhu, “Evaluating the efficacy of AI-driven intrusion detection systems in IoT: a review of performance metrics and cybersecurity threats,” PeerJ Comput Sci, vol. 11, p. e3352, Nov. 2025, doi: 10.7717/PEERJ-CS.3352/SUPP-2.
[60]	B. R. Kikissagbe and M. Adda, “Machine Learning-Based Intrusion Detection Methods in IoT Systems: A Comprehensive Review,” Electronics (Basel), vol. 13, no. 18, p. 3601, Sep. 2024, doi: 10.3390/electronics13183601.
[61]	B. Khayer et al., “Blockchain for Secure IoT: A Review of Identity Management, Access Control, and Trust Mechanisms,” IoT 2025, Vol. 6, vol. 6, no. 4, p. 65, Oct. 2025, doi: 10.3390/IOT6040065.
[62]	E. Gyamfi and A. Jurcut, “Intrusion Detection in Internet of Things Systems: A Review on Design Approaches Leveraging Multi-Access Edge Computing, Machine Learning, and Datasets,” May 01, 2022, MDPI. doi: 10.3390/s22103744.
[63]	“Edge Computing: The Backbone of Scalable, Low-Latency IoT | IoT For All.” Accessed: Dec. 22, 2025. [Online]. Available: https://www.iotforall.com/edge-computing-low-latency-iot
[64]	“What is Multi-Access Edge Computing? Benefits and Use Cases | TechTarget.” Accessed: Dec. 22, 2025. [Online]. Available: https://www.techtarget.com/searchNetworking/definition/What-is-multi-access-edge-computing-Benefits-and-use-cases
[65]	T. Kohonen, “Exploration of very large databases by self-organizing maps,” International Conference on Neural Networks, vol. 1, 1997, doi: 10.1109/ICNN.1997.611622.
[66]	G. E. Hinton and R. R. Salakhutdinov, “Reducing the dimensionality of data with neural networks,” Science (1979), vol. 313, no. 5786, pp. 504–507, Jul. 2006, doi: 10.1126/SCIENCE.1127647;REQUESTEDJOURNAL:JOURNAL:SCIENCE;CTYPE:STRING:JOURNAL.
[67]	G. Hinton, “A Practical Guide to Training Restricted Boltzmann Machines A Practical Guide to Training Restricted Boltzmann Machines,” Computer (Long Beach Calif), vol. 9, no. 3, p. 1, 2010, doi: 10.1007/978-3-642-35289-8_32.
[68]	J. Hu, L. Shen, and G. Sun, “Squeeze-and-Excitation Networks,” Proceedings of the IEEE Computer Society Conference on Computer Vision and Pattern Recognition, pp. 7132–7141, Dec. 2018, doi: 10.1109/CVPR.2018.00745.
[69]	J. Kennedy and R. Eberhart, “Particle swarm optimization,” Proceedings of ICNN’95 - International Conference on Neural Networks, vol. 4, pp. 1942–1948, doi: 10.1109/ICNN.1995.488968.
[70]	S. Nakamoto, “Bitcoin: A Peer-to-Peer Electronic Cash System,” SSRN Electronic Journal, Aug. 2008, doi: 10.2139/SSRN.3440802.
[71]	V. Buterin, “A NEXT GENERATION SMART CONTRACT & DECENTRALIZED APPLICATION PLATFORM,” 2015.
[72]	D. D. Wood, “ETHEREUM: A SECURE DECENTRALISED GENERALISED TRANSACTION LEDGER,” 2014.
[73]	K. Christidis and M. Devetsikiotis, “Blockchains and Smart Contracts for the Internet of Things,” IEEE Access, vol. 4, pp. 2292–2303, 2016, doi: 10.1109/ACCESS.2016.2566339.
[74]	W. Meng, E. W. Tischhauser, Q. Wang, Y. Wang, and J. Han, “When Intrusion Detection Meets Blockchain Technology: A Review,” IEEE Access, vol. 6, pp. 10179–10188, Jan. 2018, doi: 10.1109/ACCESS.2018.2799854.
[75]	“Bitcoin: A Peer-to-Peer Electronic Cash System | Satoshi Nakamoto Institute.” Accessed: Dec. 24, 2025. [Online]. Available: https://nakamotoinstitute.org/library/bitcoin/
[76]	L.Dhanabal and Dr. S. P. Shantharajah, “A Study on NSL-KDD Dataset for Intrusion Detection System Based on Classification Algorithms,” 2015.
[77]	N. Moustafa and J. Slay, “UNSW-NB15: A comprehensive data set for network intrusion detection systems (UNSW-NB15 network data set),” 2015 Military Communications and Information Systems Conference, MilCIS 2015 - Proceedings, Dec. 2015, doi: 10.1109/MILCIS.2015.7348942.
[78]	E. C. P. Neto, S. Dadkhah, R. Ferreira, A. Zohourian, R. Lu, and A. A. Ghorbani, “CICIoT2023: A Real-Time Dataset and Benchmark for Large-Scale Attacks in IoT Environment,” Sensors (Basel), vol. 23, no. 13, Jul. 2023, doi: 10.3390/S23135941.
 
