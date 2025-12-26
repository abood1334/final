4. Chapter Four - Methodology

This chapter delineates the comprehensive methodological framework employed in the design, development, training, and deployment of the proposed hybrid deep learning and blockchain‑based intrusion detection system for Internet of Things (IoT) networks. Building upon the theoretical foundations established in Chapter Three, this chapter articulates the systematic approach adopted to transform conceptual models into an operational, end‑to‑end security monitoring solution.

The methodology is structured as a sequential, multi‑stage pipeline that encompasses data acquisition and preprocessing, model architecture design and training, hyperparameter optimization, real‑time detection implementation, blockchain integration, and notification system deployment. Each stage is methodically designed to address specific challenges inherent in IoT intrusion detection, including high‑dimensional feature spaces, class imbalance, temporal dynamics of network traffic, and the requirement for tamper‑resistant audit trails.
4.1 The Proposed Model
The proposed system adopts a layered architecture, as illustrated in Figure 4, in which each layer implements a distinct set of functionalities yet contributes to a unified detection pipeline:
:
	Data Layer: Responsible for loading benchmark intrusion detection datasets, applying preprocessing, and producing standardized feature vectors and labels.
	Hybrid Model Layer: Implements the Self‑Organizing Map (SOM) – Autoencoder – Deep Belief Network (DBN) – Attention pipeline, together with a compound loss function and hyperparameter optimization.
	Detection Layer: Wraps the trained hybrid model in a real‑time service that performs batched inference, computes anomaly scores, and constructs structured attack records.
	Blockchain Layer: Records high‑confidence attack events on an Ethereum‑compatible blockchain via a smart contract, thereby ensuring integrity and non‑repudiation.
	Notification Layer: Sends severity‑aware alerts (e.g., via e‑mail) to administrators for high‑risk detections.
	API Layer: Exposes the system functionality through web endpoints for prediction, batch detection, attack history retrieval, and statistics.

	

 
Figure 1 Intrusion Detection System Architecture

The end‑to‑end data flow can be summarized as follows:
	Raw network traffic records are ingested from standardized intrusion detection datasets.
	The data processing pipeline cleans, encodes, normalizes, and splits the data into training, validation, and test sets.
	The hybrid model layer receives the preprocessed feature vectors and is trained to minimize a compound loss that jointly optimizes reconstruction, topological structure, and classification accuracy.
	After training, the resulting model parameters are persisted and loaded by the detection layer.
	At runtime, external clients submit new preprocessed records to the system; the detection layer performs inference, computes anomaly scores, applies decision thresholds, and emits high‑confidence, non‑normal events as attack records.
	Selected attack records are transmitted to the blockchain layer, which stores them via smart contract invocations and returns transaction identifiers.
	For medium‑ to high‑severity detections, the notification layer formats and dispatches alerts to administrators, including both model‑based and blockchain‑based contextual information.
For clarity, the main functional components of the system are conceptually summarized in Table 4.1.
Layer	Core Component	Primary Function
Data Layer	Preprocessing pipeline	Cleaning, encoding, normalization, and splitting
Hybrid Model Layer	SOM + Autoencoder + DBN + Attention	Feature extraction, anomaly scoring, classification
Detection Layer	Real‑time detector	Batched inference, filtering, and attack record generation
Blockchain Layer	Smart contract + client	Immutable logging and verification of attack events
Notification Layer	Notification service	Severity‑aware alerting (e.g., via e‑mail)
API Layer	Web service	Exposed endpoints for prediction and monitoring
This layered design ensures a clear separation of concerns while maintaining a coherent flow from raw data to actionable, auditable security outputs.
4.2 Datasets
This section discusses the datasets used in our experiments, including the data preprocessing techniques, feature selection methods, and a detailed breakdown of the features for each dataset. We employ two well-known network intrusion datasets: NSL-KDD and UNSW-NB15, and CICIoT2023, all of which offer a variety of network traffic patterns to evaluate our models’ performance.
4.2.1 NSL-KDD Dataset
The NSL-KDD dataset [1] is a revised version of the KDD99 dataset, designed to eliminate redundancy while preserving the diversity of attack types. It comprises 41 features, as shown in Table 1, and a label indicating whether the traffic is regular or one of four attack types: Denial-of-Service (DoS), Probe, User-to-Root (U2R), or Remote-to-Local (R2L). The dataset is split into training and test sets, with a diverse mix of attacks. In this experiment, we focus primarily on DoS attacks and regular traffic.
4.2.2 UNSW-NB15 Dataset
The UNSW-NB15 dataset [2] Created by the Australian Centre for Cyber Security (ACCS) to simulate real-world attack scenarios. This dataset contains 44 features, as shown in Table 2, divided into 39 numerical and 4 categorical features, with a label indicating whether the traffic is regular or one of 9 attack types: Generic, Reconnaissance, DoS, Exploits, Analysis, Worms, Shellcode, Backdoor, and Fuzzers. For our experiments, we focused on the DoS, Exploits, Generic, and Fuzzers attack types.
4.2.3 CICIoT2023 Dataset
The CICIoT2023 dataset, developed by the Canadian Institute for Cybersecurity [3]. It is designed to support research on secure analysis applications for large-scale IoT (Internet of Things) attacks. It includes both regular traffic and 33 types of attack traffic, organized into seven categories: DDoS, DoS, Reconnaissance, Web-based, Brute Force, Spoofing, and Mirai. Table 3 provides a detailed overview of the dataset. All attack traffic originates from malicious IoT devices targeting other IoT devices, making it an ideal resource for studies on intrusion detection and related IoT security challenges.
4.2.4 Data Preprocessing
Data preprocessing is crucial for improving the model’s accuracy and reducing computational complexity. First, redundant and irrelevant features are removed from the datasets. Categorical features are encoded into numerical values using Label Encoding and One-Hot Encoding. Finally, Min-Max Normalization is applied to scale the feature values between 0 and 1, following the equation:
x^'=(x-min(x))/(max(x)-min(x))
where x is the original value, and min(x) and max(x) are the minimum and maximum values of the feature, respectively. This transformation enhances model performance by normalizing the data.
4.2.5 Feature Selection
Feature selection reduces the dimensionality of the dataset, enhancing model efficiency by removing irrelevant or redundant features. We utilized three feature selection methods:
4.2.5.1 Correlation-Based Filter Method
This method evaluates feature correlations using a correlation matrix. Highly correlated features, determined by a threshold θ, are removed to avoid multicollinearity. The correlation score ρ is computed as:
ρ_ij=("cov" (X_i,X_j))/(σ_(X_i ) σ_(X_j ) )
where "cov"(X_i,X_j) is the covariance between features X_i and X_j, and σ_(X_i ) and σ_(X_j ) are their standard deviations. If ρ_ij>θ, one of the features is discarded.
4.2.5.2 Wrapper Methods
Wrapper methods evaluate feature subsets by iteratively selecting features that improve model performance. We applied both Forward Selection and Backward Elimination. Forward selection starts with an empty feature set, adding features that will enhance performance, while backward elimination starts with all features and removes those that degrade performance.
4.2.5.3 Embedded Methods
Embedded methods integrate feature selection within the model training process. We employed LASSO Regularization for this purpose, which penalizes the magnitude of coefficients to zero for irrelevant features. The LASSO objective function is:
min(1/2n ∑_(i=1)^n▒( y_i-y ̂_i )^2+λ∑_(j=1)^p▒| β_j |)
where λ is the regularization parameter, y_i is the actual label, y ̂_i is the predicted label, and β_j is the coefficient of feature j.
4.2.6 Feature Tables
The features of both datasets are detailed in Tables 1 and 2.
Table 1: NSL-KDD dataset features.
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
Table 2: UNSW-NB15 dataset features.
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
Table 3: CICIoT2023 dataset features.
S.No	Feature name	Description
1	ts	Timestamp
2	flow duration	Duration of the packet’s flow
3	Header Length	Header Length
4	Protocol Type	IP, UDP, TCP, IGMP, ICMP, Unknown (Integers)
5	Duration	Time-to-Live (ttl)
6	Rate	Rate of packet transmission in a flow
7	Srate	Rate of outbound packets transmission in a flow
8	Drate	Rate of inbound packets transmission in a flow
9	fin flag number	Fin flag value
10	syn flag number	Syn flag value
11	rst flag number	Rst flag value
12	psh flag numbe	Psh flag value
13	ack flag number	Ack flag value
14	ece flag numbe	Ece flag value
15	cwr flag number	Cwr flag value
16	ack count	Number of packets with ack flag set in the same flow
17	syn count	Number of packets with syn flag set in the same flow
18	fin count	Number of packets with fin flag set in the same flow
19	urg coun	Number of packets with urg flag set in the same flow
20	rst count	Number of packets with rst flag set in the same flow
21	HTTP	Indicates if the application layer protocol is HTTP
22	HTTPS	Indicates if the application layer protocol is HTTPS
23	DNS	Indicates if the application layer protocol is DNS
24	Telnet	Indicates if the application layer protocol is Telnet
25	SMTP	Indicates if the application layer protocol is SMTP
26	SSH	Indicates if the application layer protocol is SSH
27	IRC	Indicates if the application layer protocol is IRC
28	TCP	Indicates if the transport layer protocol is TCP
29	UDP	Indicates if the transport layer protocol is UDP
30	DHCP	Indicates if the application layer protocol is DHCP
31	ARP	Indicates if the link layer protocol is ARP
32	ICMP	Indicates if the network layer protocol is ICMP
33	IPv	Indicates if the network layer protocol is IP
34	LLC	Indicates if the link layer protocol is LLC
35	Tot sum	Summation of packets lengths in flow
36	Min	Minimum packet length in the flow
37	Max	Maximum packet length in the flow
38	Avg	Average packet length in the flow
39	Std	Standard deviation of packet length in the flow
40	Tot size	Packet’s length
41	IAT	The time difference with the previous packet
42	Number	The number of packets in the flow
43	Magnitude	(Average of the lengths of incoming packets in the flow + average of the lengths of outgoing packets in the flow)^0.5
44	Radius	(Variance of the lengths of incoming packets in the flow + variance of the lengths of outgoing packets in the flow)^0.5
45	Covariance	Covariance of the lengths of incoming and outgoing packets
46	Variance	Variance of the lengths of incoming packets in the flow / variance of the lengths of outgoing packets in the flow
47	Weight	Number of incoming packets × Number of outgoing packets

4.3 Hybrid Model Architecture
The hybrid model architecture, shown in Figure 4.3, integrates unsupervised representation learning, topological mapping, and supervised classification with attention into a single trainable framework. The primary pipeline mode is Autoencoder‑first (AE‑first), in which the autoencoder operates on the normalized feature vectors, the SOM is trained in the resulting latent space, and the DBN with attention performs classification.
 
Figure 4.3: Hybrid Model Architecture


4.3.1 Feature Extraction Phase: Autoencoder and SOM
The autoencoder consists of an encoder f_"enc"  and a decoder f_"dec" . Given an input feature vector x∈R^d, the encoder produces a latent representation
z=f_"enc"  (x;θ_"enc" )∈R^z,
and the decoder reconstructs the input as
x ̂=f_"dec"  (z;θ_"dec" ).
The reconstruction loss is the mean squared error
L_"rec" =1/N ∑_(n=1)^N▒‖x^((n))-x ̂^((n)) ‖^2 .
To encourage sparse and well‑regularized latent representations, the total autoencoder loss is augmented with an L_1 penalty on latent activations and an L_2 penalty on the parameters,
L_"AE" =L_"rec" +λ_"sparsity"  ‖z‖_1+λ_(L_2 ) ‖θ‖_2^2,
where λ_"sparsity"  and λ_(L_2 ) are non‑negative coefficients and θ collects the trainable weights.
On the latent space R^z, a Self‑Organizing Map is trained to obtain a topological representation. The SOM defines a grid of neurons indexed by i∈{1,…,M}, each with a weight vector w_i∈R^z. For a given latent vector z, the Best Matching Unit (BMU) index c is
c=arg min┬i ‖z-w_i ‖_2.
During training, both the BMU and its neighbors in the grid are updated according to
w_i (t+1)=w_i (t)+α(t) h_ci (t) (z-w_i (t)),
where α(t) is the learning rate and h_ci (t) is a Gaussian neighborhood function that decays with the grid distance between neurons c and i:
h_ci (t)=exp(-(d_"grid"  (c,i)^2)/(2σ(t)^2 )),
with σ(t) a time‑dependent neighborhood radius.
The SOM contributes both quantization information and topological smoothness. For each sample, the SOM returns: (i) the BMU index, (ii) the BMU distance ‖z-w_c ‖_2, and (iii) a U‑matrix‑based statistic, defined as the average distance between w_c and its neighboring weights. These quantities form an SOM feature vector and are used to compute an SOM loss term that penalizes large BMU distances and encourages a well‑structured map.
4.3.2 Classification Phase: DBN and Attention
The Deep Belief Network receives the latent representations z as input. It is composed of multiple layers of Restricted Boltzmann Machines (RBMs), each learning a probabilistic model of the layer below through Contrastive Divergence, followed by a supervised classifier head. After layer‑wise unsupervised pre‑training, the entire network is fine‑tuned for multi‑class intrusion detection using a cross‑entropy loss.
If the model’s final classifier outputs a probability vector p=(p_1,…,p_K) over K classes and the actual class is represented as a one‑hot vector y, the classification loss is
L_"CE" =-∑_(k=1)^K▒y_k  logp_k.
The last hidden layer of the DBN produces a feature vector h∈R^m. A channel‑wise attention mechanism computes a set of importance weights s∈(0,1)^m as follows:
	Compute a global summary of h (e.g., via global average pooling).
	Pass this summary through a small bottleneck network (two fully connected layers with non‑linear activation).
	Apply a sigmoid activation to produce attention weights s=σ(g(h)).
The attention‑refined features are then given by element‑wise multiplication
h ̃=s⊙h.
These refined features are passed to a final linear classifier, which outputs logits and probabilities over the intrusion classes. The attention mechanism thus implements a form of data‑dependent feature selection, emphasizing dimensions most informative for classification.
4.3.3 Compound Loss Function
The hybrid model is trained by minimizing a compound loss function that jointly accounts for classification quality, reconstruction fidelity, and the SOM's topological structure. Let L_"CE" , L_"AE" , and L_"SOM"  denote the classification, autoencoder, and SOM losses, respectively. The total loss is defined as
L_"total" =λ_"CE"  L_"CE" +λ_"AE"  (t) L_"AE" +λ_"SOM"  L_"SOM" ,
where λ_"CE" ,λ_"AE"  (t),λ_"SOM" ≥0 are scalar weights. In replication mode, λ_"AE"  (t) may be exponentially decayed over epochs t,
λ_"AE"  (t)=λ_"AE" ^((0)) exp(-γt),
with decay rate γ>0, allowing the model to initially focus on learning good representations and gradually emphasize classification performance. This formulation enforces a trade‑off between expressive latent features, well‑structured SOM maps, and accurate class predictions.

4.4 Hyperparameter Optimization Using PSO
The hybrid architecture contains numerous hyperparameters (map sizes, latent dimensions, learning rates, regularization coefficients, and loss weights). To systematically explore this space, the project employs Particle Swarm Optimization (PSO). The optimization process is depicted in Figure 4.8.
 
Figure 4.8: PSO Algorithm Flowchart

Each particle encodes a hyperparameter vector
x=(x_1,x_2,…,x_D ),
where each dimension x_j corresponds to one of the following quantities, bounded within pre‑specified intervals:
	SOM map size, learning rate, and neighborhood radius σ.
	Autoencoder latent dimension and regularization coefficients λ_"sparsity"  and λ_(L_2 ).
	DBN hidden layer sizes and learning rate.
	Attention reduction ratio.
	Loss weights λ_"AE" ,λ_"SOM" ,λ_"CE" .
PSO maintains for each particle a position x_i and a velocity v_i. At iteration t, the velocity is updated according to
v_i (t+1)=w v_i (t)+c_1 r_1 (p_i-x_i (t))+c_2 r_2 (g-x_i (t)),
where:
	w is the inertia weight,
	c_1 and c_2 are the cognitive and social coefficients, respectively,
	r_1,r_2∼U(0,1) are random scalars,
	p_i is the best position found so far by particle i, and
	g is the best position found by the entire swarm.
The position is then updated as
x_i (t+1)=x_i (t)+v_i (t+1),
and subsequently clipped to remain within the predefined hyperparameter bounds.
For each candidate configuration x_i, a hybrid model is instantiated and trained (typically for a reduced number of epochs). Its performance on a validation set is evaluated with a scalar fitness function F(x_i). In this project, the fitness function is defined to favour configurations that simultaneously achieve high validation accuracy, strong macro‑averaged F1‑score, and an acceptable false favorable profile. Conceptually, one may write
F(x)=α "Acc"(x)+β 〖"F1" 〗_"macro"  (x)-δ "FPR"(x),
where α,β,δ≥0 weight the relative importance of accuracy, macro‑F1, and false positive rate. PSO iteratively maximizes F(x) over the hyperparameter space, yielding a configuration that is subsequently used for complete training and final evaluation.

4.5 Detection Layer
The detection layer operationalizes the hybrid model in an online setting, transforming model outputs into concrete security events, as outlined in Figure 4.9. It is designed to efficiently process batches of feature vectors and produce consistent, interpretable outputs suitable for logging and alerting.  
Figure 4.9: Anomaly Detection Workflow

Given a batch of preprocessed feature vectors represented as a matrix X∈R^(B×d) (with batch size B and feature dimension d), the detection layer performs the following steps:
	Input Validation: Check that X is non‑empty, has the correct dimensionality, and contains only finite values.
	Model Inference: Invoke the hybrid model to obtain:
	Predicted class labels y ̂_i for each sample i.
	Class probability vectors p^((i))=(p_1^((i)),…,p_K^((i))).
	Combined anomaly scores s^((i)) from the model’s anomaly scoring function.
	Anomaly Score Calculation: For each sample, the anomaly score is derived from both the autoencoder and SOM. If s_"AE" ^((i)) and s_"SOM" ^((i)) denote the normalized reconstruction and SOM‑based scores, respectively, the combined score is
s^((i))=1/2 (s_"AE" ^((i))+s_"SOM" ^((i)) ).
	Filtering and Thresholding: For each sample i, the maximum predicted probability
c^((i))=max┬k p_k^((i))
	is interpreted as the detection confidence. A sample is considered a candidate attack only if:
	The predicted class y ̂_i is not “normal”, and
	c^((i))≥τ_"conf" , where τ_"conf"  is a configurable confidence threshold.
	Confidence Level Classification: The continuous confidence c^((i)) is discretized into levels:
	Critical: c^((i))≥0.9
	High: 0.7≤c^((i))<0.9
	Medium: 0.4≤c^((i))<0.7
	Low: c^((i))<0.4
For each accepted detection, the layer constructs an attack record containing:
	A unique attack identifier.
	A timestamp in Coordinated Universal Time (UTC).
	The predicted attack type (e.g., DoS, probe, R2L, U2R, other).
	The model confidence c^((i)) and anomaly score s^((i)).
	Optional network context, such as source and destination IP addresses, protocol, port, device name, and MAC address.
These records are stored in an in‑memory queue with bounded size and indexed for fast retrieval. They serve as the principal interface between the detection layer and the downstream blockchain and notification components.



4.6 Blockchain Layer
The blockchain layer provides a cryptographically verifiable and tamper‑resistant log of high‑confidence attack events. It is built around a smart contract that defines an attack record structure and associated operations.
Conceptually, the smart contract maintains a mapping
"Attacks":"AttackID"→("timestamp" ,"attackType" ,"confidence" ,"sourceIp" ,"targetIp" ,"validator" ,"verified" ),
where each entry stores:
	The detection timestamp as a Unix epoch time.
	The attack type as a string label.
	A scaled confidence score (e.g., integer representation of a real‑valued confidence).
	Source and target IP addresses as strings.
	A validator address (initially empty).
	A Boolean flag indicating whether the attack has been externally verified.
When the detection layer passes a qualifying attack record to the blockchain service, the latter constructs a transaction that calls a recording function in the contract, supplying the relevant fields. The contract computes a unique attack identifier (e.g., by hashing the input parameters and on-chain context), stores the corresponding struct in its internal mapping, appends the identifier to an array to support enumeration, and emits an event signaling that an attack has been recorded. The blockchain service signs and submits the transaction to the Ethereum‑compatible network, waits for confirmation, and then updates the local attack record with the transaction hash and block number.
To support verification and authentication, the contract exposes a separate function that allows authorized entities to mark an attack as verified. This function sets the validator address and the verified flag in the stored record and emits a verification event. Off‑chain components can then query the contract for attack details, enumerate past attacks, and compute statistics such as total number of recorded events, distribution of attack types, and average confidence. The blockchain layer thus transforms selected detection outputs into durable, auditable, and independently verifiable security evidence.

4.7 Notification System
The notification system translates critical and high‑risk detections into actionable alerts for human operators. It is implemented as an asynchronous e‑mail service that integrates with the detection layer and, indirectly, with the blockchain layer.
The system follows a severity‑based classification of alerts, driven by the confidence levels defined in Section 4.5. In typical operation:
	Critical alerts are generated for detections with confidence c^((i))≥0.9, indicating a high likelihood of a severe attack.
	Warning alerts are generated for detections with medium or high confidence (e.g., c^((i))≥0.4), allowing security teams to monitor suspicious activity without over‑reacting to low‑confidence events.
For each alert, the notification service composes an HTML‑formatted message including:
	The attack identifier, type, and confidence (expressed as a percentage).
	The anomaly score derived from the hybrid model.
	The detection timestamp.
	Available network context (source and destination IP addresses, protocol, port).
	The associated blockchain transaction hash, if the attack was recorded on‑chain, enables recipients to verify the event’s existence and integrity independently.
These messages are sent using an authenticated e‑mail transport with configurable security parameters (such as Transport Layer Security). By combining model‑based severity assessment, rich contextual information, and blockchain‑backed identifiers, the notification system bridges the gap between automated detection and human‑driven incident response, ensuring that the most relevant events are escalated promptly and with sufficient technical detail.

[1]	L.Dhanabal and Dr. S. P. Shantharajah, “A Study on NSL-KDD Dataset for Intrusion Detection System Based on Classification Algorithms,” 2015.
[2]	N. Moustafa and J. Slay, “UNSW-NB15: A comprehensive data set for network intrusion detection systems (UNSW-NB15 network data set),” 2015 Military Communications and Information Systems Conference, MilCIS 2015 - Proceedings, Dec. 2015, doi: 10.1109/MILCIS.2015.7348942.
[3]	E. C. P. Neto, S. Dadkhah, R. Ferreira, A. Zohourian, R. Lu, and A. A. Ghorbani, “CICIoT2023: A Real-Time Dataset and Benchmark for Large-Scale Attacks in IoT Environment,” Sensors (Basel), vol. 23, no. 13, Jul. 2023, doi: 10.3390/S23135941.
 
