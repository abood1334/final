# Chapter 2: Background & Literature Reviews

## 2.1 Introduction

The Internet of Things (IoT) refers to a network of interconnected smart
objects equipped with sensors and communication capabilities that
interact with each other and with backend platforms over the Internet.
These devices continuously generate, transmit, and process data to
support a wide range of applications across domains such as healthcare,
smart cities, and industry. However, the large scale, heterogeneity, and
pervasive connectivity of IoT environments also expand the attack
surface and expose critical assets to cyber threats. As a result, IoT
security has become a major research focus, with particular attention to
mechanisms that can detect and mitigate intrusions in
resource-constrained, highly distributed networks [1\].

## 2.2 Background & Literature Reviews

The number of connected IoT devices is projected to reach tens of
billions by 2030, with deployments increasingly integrated into critical
infrastructure [2\] [3\]. These billions of devices are already
transforming society, [4\]enabling advancements such as remote medical
monitoring and helping oil companies prevent spills. This is where the
layers, systems, and components of IoT architecture play a crucial
role[5\]. Figure 2.1 shows the rapid increase in the number of IoT
devices worldwide from 2019 to 2030[3\].

### 2.2.1 IoT Layer Architecture

The Internet of Things (IoT) typically follows an entity-based
architecture, structured into three main layers from bottom to top: the
Perception Layer, the Network Layer, and the Application Layer. The
detailed architecture is illustrated in Figure 2.2. This architecture
integrates the various entities involved in IoT and highlights their
interactive relationships, demonstrating how they communicate and
collaborate to ensure seamless functionality[6\].

Based on our understanding of IoT architecture, Figure 2.2 illustrates
the 3-layer, 4-layer, and 7-layer models, showing their evolution and
key characteristics. Below is a concise overview of their progression:

![Figure 2.1: IoT Number of devices worldwide from 2019 to 2030
[2\]](media/media/image1.png){width="5.833333333333333in"
height="4.083972003499563in"}

- 3-Layer Model: This is the most basic IoT architecture, consisting of
  three primary layers: the Perception Layer, Network Layer, and
  Application Layer.

- 4-Layer Model: To enhance data processing efficiency, a Middleware
  Layer was introduced between the Network Layer and the Application
  Layer. This addition facilitates data processing, storage, management,
  and analysis, which have become increasingly critical.

- 7-Layer Model: This extended model adds a Business Layer that oversees
  decision making in IoT applications. Additionally, the Data Processing
  Layer is further divided into three sub-layers: Edge/Fog Computing
  (for localized processing and low-latency responses), Cloud Computing
  (for large-scale data storage and advanced analytics), and Data
  Abstraction (to ensure scalability, reduce latency, and maintain data
  privacy)[3\].

#### 2.2.1.1 The 3-Layer Model

The three-layer model consists of: (i) **Perception Layer** - gathers data from physical objects through sensors, representing the most vulnerable layer [6\]; (ii) **Network Layer** - transmits data using various protocols (Wi-Fi, 5G) to processing centers [7\]; and (iii) **Application Layer** - processes data and enables user interaction with the IoT system [8\].

The layered architecture of IoT systems requires appropriate
communication protocols to enable seamless data exchange between devices
and layers. These protocols must be carefully selected based on the
specific requirements of each IoT application, considering factors such
as power consumption, range, data rate, and security needs.

### 2.2.2 Protocols for IoT

Communication protocols are essential for IoT networks, providing the
rules that govern communication between connected objects. Multiple
protocols are used, each designed to meet specific application
requirements [8\], [9\]. Key protocols include 6LoWPAN (for
low-power networks), Zigbee IP, 6TiSCH (for industrial IoT), Mobile
Generations (3G/4G/5G), Wi-Fi, and LoRaWAN (for long-range
applications). Table 2.1 provides a comprehensive comparison of these
protocols based on key attributes relevant to IoT deployments [9\],
[10\], [11\].

#### 2.2.2.1 IoT Protocols Comparison

Choosing the best IoT protocol is challenging, as the optimal choice
depends on the specific use case and device requirements. Table 2.1
compares protocols based on key attributes relevant across various IoT
projects. [11\]

![Figure 2.2: IoT Protocols
[11\]](media/media/image2.png){width="5.833333333333333in"
height="3.6854451006124234in"}

#### 2.2.2.2 Key Considerations When Choosing a Protocol

Protocol selection depends on several factors: resource constraints
(favoring lightweight protocols like CoAP and MQTT), data transmission
requirements (LoRaWAN for small infrequent packets, MQTT/HTTP for
high-volume streams), security needs (requiring robust encryption and
authentication), existing infrastructure compatibility, and range
requirements (BLE for short-range, LoRaWAN for long-range scenarios).
The optimal choice is context-specific and may involve hybrid
solutions [9\].

While proper protocol selection is crucial for IoT security, the
inherent vulnerabilities in IoT architectures make these systems
susceptible to various types of attacks. Understanding the taxonomy of
IoT attacks is essential for developing effective security mechanisms
and intrusion detection systems.

| Feature | MQTT | CoAP | HTTP | AMQP | Bluetooth LE | Zigbee | LoRaWAN |
|---------|------|------|------|------|--------------|--------|---------|
| Typical Use Case | Sensor networks, industrial automation, mobile apps | Resource-constrained devices, simple sensor data | Web-connected devices, existing web infrastructure | Complex enterprise systems, financial transactions | Short-range communication, wearables, beacons | Home automation, mesh networks | Long-range, low-power wide area networks (LPWANs) |
| Transport Protocol | TCP | UDP (optionally with DTLS for security) | TCP | TCP | Bluetooth protocol stack | IEEE 802.15.4 | LoRaWAN protocol stack |
| Messaging Model | Publish/Subscribe | Request/Response | Request/Response | Message queuing | Point-to-point / Broadcast | Mesh networking | Star-of-stars |
| Message Size | Small to medium | Small | Large | Large | Small | Small | Very small |
| Overhead | Low | Very low | High | High | Low | Low | Very low |
| Power Consumption | Low | Very low | High | High | Very low | Low | Very low |
| Range | Depends on the network (cellular, Wi-Fi, etc.) | Depends on the network (cellular, Wi-Fi, etc.) | Depends on the network (cellular, Wi-Fi, etc.) | Depends on the network (cellular, Wi-Fi, etc.) | Short (up to 100 m) | Short to medium (up to 100 m) | Long (up to 10 km) |
| Security | TLS/SSL | DTLS, Object Security | TLS/SSL | TLS/SSL | Encryption, authentication | Encryption, authentication | Encryption, authentication |
| Scalability | High | High | Moderate | High | Moderate | High | High |
| Complexity | Low | Very low | High | High | Low | Medium | Medium |


**Table 2.1:** Comparison of IoT Protocols [9\].

![Figure 2.3: IoT-layer architecture
[3\]](media/media/image3.png){width="5.833333333333333in"
height="7.723770778652669in"}

### 2.2.3 IoT Attacks Taxonomy

While IoT technology facilitates data sharing, its extensive
interconnectivity creates significant security concerns, making data
vulnerable to cyber threats and potential breaches that can result in
substantial losses[12\]. The IoT attacks taxonomy provides a systematic
framework for categorizing these attacks and addressing security
challenges.

#### 2.2.3.1 Classification of IoT Attack Domains

IoT attacks can be categorized into six main domains: physical attacks,
network attacks, software/application attacks, encryption attacks, data
attacks, and side-channel attacks.

1\. Physical Attacks

Physical attacks target IoT devices at the hardware level, including
tampering, fault injection, RF spoofing/jamming, fake node injection,
social engineering, sleep denial attacks, and permanent denial of
service (PDoS) targeting protocols like BLE, LoRaWAN, and ZigBee.

2\. Network Attacks

IoT network attacks target communication infrastructure by exploiting
vulnerabilities, potentially leading to unauthorized access, data
breaches, or service disruptions. Key network attack types include
traffic analysis, RFID spoofing/unauthorized access, routing attacks
(diversion, loops, RPL exploits), man-in-the-middle (MiTM), replay
attacks, DoS/DDoS, hello flooding, clone/node replication, rushing
attacks, DNS attacks, network eavesdropping/sniffing, and zero-day
attacks.

3\. Software/Application Attacks

These attacks target vulnerabilities in IoT software components
(operating systems, applications, firmware) to compromise security,
steal data, or disrupt operations. Common types include malware attacks
(worms, Trojans, viruses, backdoors), DoS/DDoS attacks, code injection,
buffer overflow, vulnerable firmware exploitation, authentication
attacks, phishing attacks, reverse engineering, logic bombs, and
misconfiguration exploitation.

4\. Encryption Attacks

Encryption attacks target cryptographic implementations and algorithms
through side-channel attacks (exploiting physical implementation leaks
such as power consumption, electromagnetic emissions, and timing data)
and cryptanalysis attacks (identifying vulnerabilities in cryptographic
algorithms).

5\. Data Attacks

Data attacks compromise the confidentiality, integrity, and security of
data within IoT systems. Common types include data
interception/eavesdropping, data tampering, replay attacks, data
falsification, device impersonation/spoofing, firmware/software
exploitation, and insecure APIs/interfaces.

6\. Side-Channel Attacks

Side-channel attacks exploit information leaked from physical
implementations of cryptographic devices, including temporal attacks
(measuring processing time variations), power analysis attacks
(monitoring power consumption), interference analysis attacks,
electromagnetic attacks (analyzing electromagnetic emissions), and
environmental attacks (measuring temperature or voltage
fluctuations)[4\].

### 2.2.4 Security and Privacy Issues in IoT

The widespread adoption of IoT introduces significant security and
privacy challenges. These challenges stem from the large number of
devices, heterogeneous architectures, and resource limitations.
Addressing these concerns is crucial given the sensitive data collected
and the integration of IoT into critical infrastructure.

#### 2.2.4.1 Security Challenges in IoT

The security of IoT is a significant concern due to the lack of
standardized protocols and inherent hardware vulnerabilities. Ensuring
data confidentiality is challenging due to resource constraints, device
diversity, and authentication issues. Key security challenges include:

1.  Resource Constraints and Device Limitations: IoT devices have
    limited computing power and battery life, restricting intensive
    security computations. Security measures must be lightweight and
    tailored to these limitations, as complex infrastructure may not be
    feasible.

2.  Authentication and Access Control: Managing device identities and
    implementing effective access control is challenging in diverse IoT
    ecosystems. Insecure authentication processes and inadequate
    authorization mechanisms expose IoT systems to threats.

3.  Communication and Data Security: IoT devices frequently rely on
    wireless protocols (Wi-Fi, Bluetooth, Zigbee) vulnerable to
    interception and eavesdropping. Without proper encryption, attackers
    can launch man-in-the-middle (MITM) attacks. Protecting data
    confidentiality and integrity throughout its lifecycle is critical.

4.  Firmware and Physical Security: Many IoT devices operate on outdated
    firmware with known vulnerabilities, and lack regular update
    mechanisms. Additionally, devices deployed in remote or unattended
    locations are susceptible to physical tampering, theft, or
    unauthorized access.

5.  Device Heterogeneity and Interoperability: IoT ecosystems comprise
    diverse devices with varying hardware, software, and protocols,
    complicating the development of unified security frameworks. Many
    low-cost sensors are not designed with security in mind.[13\]

#### 2.2.4.2 Privacy Challenges in IoT

Privacy risks in IoT stem from the vast amount of personal data that
connected devices collect, often without users' full knowledge or
control. This can lead to privacy violations, identity theft, or
malicious profiling. Key privacy challenges include:

1.  Data Collection and User Control: IoT devices continuously gather
    large amounts of sensitive personal data (e.g., location, health
    metrics) without users being fully aware of the extent of
    collection. Many IoT systems lack proper mechanisms for user consent
    or control, leaving users unaware of what data is collected or how
    it's used.

2.  Data Ownership and Localization: Data is often stored in multiple
    locations/jurisdictions, creating uncertainty about data ownership
    and legal rights due to varying protection laws. Additionally,
    anonymized data can be re-identified by cross-referencing multiple
    IoT data sources, creating detailed user profiles and undermining
    privacy.

3.  Data Inference and Breaches: Even seemingly harmless data can be
    aggregated to infer detailed user profiles and habits, which can be
    exploited for targeted advertising or discriminatory practices.
    Security breaches from weak authentication or poor encryption can
    expose sensitive personal information (PII), leading to identity
    theft and severe privacy violations.


The limitations and widespread presence of IoT networks make them highly
vulnerable to various attacks. This can result in data breaches and
device hijacking, potentially leading to restrictions and missed
opportunities for enhancing security [14\].

### 2.2.5 Intrusion Detection Systems (IDS)

Intrusion Detection Systems (IDS) are security mechanisms designed to
detect malicious activities by monitoring hosts and networks to identify
actions that violate security policies, threatening the confidentiality,
integrity, and availability of information systems [15\], [16\]. The
rapid adoption of IoT devices across sectors such as smart homes,
healthcare, and industrial control systems has created a pressing need
for robust IDS that can efficiently identify diverse cyberattacks while
minimizing false alarms. IDS operations can be divided into three phases:
monitoring, analysis, and detection/alarm (see Figure 2.4):
  ![](media/media/image4.png){width="5.833333333333333in"
  height="2.826864610673666in"}

**Figure 2.4:** IDS operations [16\].

As illustrated in Figure 2.4, IDS operates through a three-phase model:
monitoring, analysis, and detection/alarm. The monitoring phase involves
continuous observation of network traffic and system activities. The
analysis phase processes collected data to identify patterns and
anomalies. The detection and alarm phase triggers alerts when security
threats are identified. Understanding these operational phases is
crucial for designing effective IDS solutions for IoT environments,
where each phase must be optimized for resource efficiency and real-time
performance.

**Figure 2.5** provides a comprehensive taxonomy of intrusion types,
intruder categories, and IDS classifications relevant to IoT security
systems. This classification helps in understanding the diverse threat
landscape facing IoT deployments and the corresponding detection
approaches. This taxonomy is essential for developing targeted detection
mechanisms that address specific attack categories and intruder
behaviors in IoT contexts.

#### 2.2.5.1 Types of Intrusion Detection Systems (IDS)

IDS are categorized by installation location and the observed data type:

- **Host-Based Intrusion Detection System (HIDS)**: Monitors activities
  on a single host device, examining audit logs from systems,
  applications, firewalls, and routers to detect security policy
  violations. A significant limitation is that every node requiring
  protection needs software installation, adding computational load
  [16\], [17\].

- **Network-Based Intrusion Detection System (NIDS)**: Installed at
  strategic network points to monitor all incoming and outgoing traffic
  for attack signs. It analyzes network packets and can deploy sensors
  to improve efficiency. For IoT environments, this architecture is
  particularly relevant as it allows monitoring without requiring
  installation on individual resource-constrained devices (see Figure
  2.8) [17\], [18\].
![](media/media/image5.jpg){width="5.833333333333333in"
height="3.1768963254593174in"}

**Figure 2.8:** Network Intrusion Detection System (NIDS) [18\].

- Comparison of HIDS versus NIDS:

> A comparison of the structural differences between Host-based and
> Network-based IDS architectures. The comparison highlights the
> deployment locations, monitoring scope, and architectural
> characteristics of each approach. This comparison is crucial for
> understanding the trade-offs between HIDS and NIDS when designing
> security solutions for IoT networks, where the choice between these
> approaches significantly impacts resource consumption, scalability,
> and detection coverage.

| Criteria | HIDS (Host-based IDS) | NIDS (Network-based IDS) | References |
|----------|------------------------|---------------------------|------------|
| Monitoring Scope | Monitors a single device (files, processes, system logs) | Monitors the entire network traffic between devices | [15\], [17\] |
| Deployment Location | Installed individually on each host device | Deployed at strategic network points like gateways or switches | [16\], [17\] |
| Detected Threats | Insider threats, privilege abuse, and system file tampering | External threats, DoS attacks, port scanning | [15\], [16\] |
| Visibility | Deep visibility into local system activities | Broad visibility over communication between devices | [16\], [17\] |
| Performance & Resources | Consumes host CPU and memory | Can be affected under high network traffic | [16\], [19\] |
| Encrypted Data Analysis | Can inspect decrypted/processed data locally | Limited in analyzing encrypted traffic | [16\], [19\] |
| Attack Response | Can take direct action, like stopping a process | Typically, only monitors, no active intervention | [16\] |
| Event Logging | Detailed logs: file changes, process start, user access | Logs traffic data: IPs, protocols, packet size | [20\] |
| Maintenance & Updates | Needs manual updates on each device | Centralized updates sufficient | [17\], [19\] |
| Privacy Impact | Access to internal sensitive data | No access to internal data; only traffic visible | [16\], [18\] |
| Scalability | Limited scalability due to per-device installation | Highly scalable across large networks | [15\], [19\] |
| IoT Suitability | Not ideal for low-resource IoT nodes | Better for IoT since it doesn't require installation on endpoints | [15\], [18\] |
| Preferred Environments | Used in systems with internal threat concerns | Effective for large-scale network protection | [16\] |
| Examples | OSSEC, Tripwire | Snort, Suricata, Zeek | [20\] |
| Hybrid Use | Often used together with NIDS in layered defense | Combined with HIDS for full coverage | [30\], [31\] |

**Table 2.2:** Comparison of HIDS versus NIDS

The comparison between HIDS and NIDS reveals complementary strengths
that make them suitable for different IoT security scenarios. HIDS
provides deep visibility into individual device activities, making it
effective for detecting insider threats and system-level attacks.
However, its requirement for installation on each device makes it less
scalable for large IoT deployments. NIDS, on the other hand, offers
broad network visibility without requiring installation on endpoints,
making it more suitable for resource-constrained IoT devices. As shown
in Table 2.2, NIDS is better suited for IoT environments due to its
scalability and ability to monitor network traffic without consuming
device resources. However, NIDS has limitations in analyzing encrypted
traffic and may miss device-specific attacks. The optimal approach for
IoT security often involves a hybrid solution that combines both HIDS
and NIDS capabilities, leveraging their complementary strengths to
provide comprehensive protection across different layers of the IoT
architecture.

#### 2.2.5.2 Intrusion Detection Techniques

1\. Signatures Intrusion Detection Systems SIDS

These systems identify threats by comparing current activity with a
database of known attack signatures and triggering an alarm when a match
is found. Also known as misuse or knowledge-based detection, they can
operate in real time (directly) or by analyzing system logs
(indirectly). A significant challenge is that extracting signatures is a
tedious, labor-intensive task requiring expert knowledge of system
vulnerabilities. Early SIDS were characterized by analyzing individual
packets against a rule database, and improvements have been proposed to
generate malicious traffic signatures for better integration
automatically.

2\. Anomaly-based intrusion detection systems

Anomaly-based systems are used in IDS. A model of typical behavior is
developed in a training phase. The system monitors for deviations from
this model to raise an alarm. This allows it to capture zero-day attacks
since it doesn\'t rely on a signature database. However, compared to
signature-based systems, anomaly-based IDSs often have a higher
false-positive rate [33\] .

3\. Specification-based Intrusion Detection

Proposed by Ko et al. in 1997, this system defines normal behavior based
on security specifications and policies. Any operation outside these is
a security violation. A key challenge is developing a formalism to
capture valid operating sequences, which is costly and hinders
real-world applications. This type of IDS learns root characteristics of
attacks to detect known ones, while retaining the ability to detect
unknown attacks, similar-to anomaly-based systems. Misuse-Based
Intrusion Detection is a related technique that uses a database of known
signatures to identify well-known attacks. Still, it suffers from high
processing costs, many false alarms, and performance degradation in
memory-constrained networks, requiring constant database updates [36\].

4\. Hybrid IDS:

Incorporates two or more approaches towards intrusion detection systems.
In fact, hybrid identifiers comprise a host agent that shares combined
host and network data, thus providing a complete picture of the network
system. Compared to other IDS, hybrid IDs could be surprisingly more
effective. A good example of such is the introduction.

#### 2.2.5.3 Types of IDS Response Mechanisms

IDS response mechanisms can be active or passive. Active responses
include generating reports, initiating alerts, enhanced logging, and
forming Intrusion Prevention Systems for immediate threat mitigation.
Passive responses involve monitoring and logging suspicious activities
without direct intervention, such as account lockouts, process
suspension, or IP blocking [32\].

#### 2.2.5.4 Challenges in Intrusion Detection System Design

With the exponential increase in connected devices, IoT introduces
unique security issues for previously developed IDS, presenting future
research questions with many essential issues remaining unresolved
[30\]. Key challenges include:

1.  Dataset and Data Quality Issues: Most current IDS datasets (e.g.,
    NSL-KDD, KDDCUP99) are obsolete and have class imbalance issues,
    making them poor reflections of modern IoT attacks and reducing
    model generalizability. Access to large, real-world IoT datasets is
    often restricted by copyright and privacy concerns, hindering
    research. Data collection faces challenges where data can be
    modified, lost, or hard to identify in large systems, with cloud
    providers lacking transparency and data format inconsistencies
    occurring during transfer.

2.  Resource Constraints and Computational Complexity: Integrating
    machine learning models into IoT security systems is challenging,
    especially for resource-constrained devices with limited power and
    processing capabilities. Limited memory and battery life on IoT
    devices pose problems for running IDS and storing logs, potentially
    causing essential data to be overwritten. Limited resources can
    prevent real-time detection, creating a window for attackers to
    exploit vulnerabilities before a response is possible [33\] .

3.  Detection Accuracy and False Positives: While anomaly-based IDS can
    detect new attacks, they produce a high false positive rate, eroding
    trust in the system [30\]. The effectiveness of an IDS largely
    depends on the quality of features extracted from network traffic,
    and there is a significant gap between the technical output of an
    IDS and the actionable intelligence a security supervisor needs.

4.  Device Heterogeneity and Protocol Challenges: The vast diversity of
    IoT devices, platforms, and protocols makes developing a unified IDS
    framework complicated [22\]. Many IoT protocols are still new and
    lack mature security features, complicating IDS integration. Network
    traffic varies across layers, requiring IDS to monitor both network
    and application layer data for comprehensive protection. Poorly
    configured devices, lack of timely firmware updates, and default
    passwords create significant security vulnerabilities.

5.  Scalability and Real-World Deployment: High-volume traffic can
    overwhelm traditional IDS, leading to dropped packets and
    compromised security. The massive volume, variety, and velocity of
    data from IoT create scalability, processing, and management
    challenges. Many IDS models are evaluated in controlled environments
    with synthetic datasets, which does not validate their performance
    on real-world IoT networks. Efficient datasets and clear performance
    metrics are essential for evaluating and training effective IDS
    systems. [32\]

Given the numerous challenges facing traditional IDS approaches in IoT
environments, modern technologies such as Artificial Intelligence,
Blockchain, and Multi-access Edge Computing have emerged as promising
solutions to enhance IDS capabilities. These technologies address key
limitations including scalability, real-time processing, and resource
constraints.

### 2.2.6 Modern Technologies for IDS in IoT

Due to the myriad challenges facing intrusion detection systems (IDSs)
in the IoT environment, there is a need for intelligent, sophisticated
solutions that can adapt to the nature of the data and operating
environment while providing real-time protection within
resource-constrained infrastructures.

In this scope, several vital technologies emerge:

1)  Artificial Intelligence (AI): It is considered one of the
    fundamental pillars that contribute to enhancing the capabilities of
    intrusion detection systems, where machine learning (ML) and deep
    learning (DL) techniques are used for detecting abnormal behavioral
    patterns, predicting attacks, and improving detection accuracy.

2)  Blockchain Technology: It provides credibility and security of data
    through decentralized anti-tampering mechanisms, giving it the
    potential to enhance trust in intrusion detection systems.

3)  Multi-access Edge Computing (MEC): It plays a pivotal role in
    providing low-latency local processing of data at its source, which
    contributes to the flexible and scalable deployment of intrusion
    detection systems in the IoT arena.

The following paragraphs will describe the concepts highlighted by these
technologies, their ways of working, types, advantages, disadvantages,
and the challenges involved in their implementation:

#### 2.2.6.1 Artificial Intelligence

AIoT (Artificial Intelligence of Things) integrates machine learning and
deep learning technologies with real-time IoT application requirements
to address Quality of Service issues. These networks interconnect smart
devices, sensors, and data storage with cloud and edge networks, where
AI enhances traditional functions like data analysis and automation
[37\].

##### 2.2.6.1.1 AI-Enabled IDS

The integration of AI into Intrusion Detection Systems (IDS) is highly
beneficial for IoT networks. AI models can learn and adapt to new
threats, improving detection rates of unknown attacks and reducing false
positives. AI algorithms can be designed for resource-constrained
devices, enabling real-time data processing for quick threat mitigation.
Furthermore, AI enables proactive threat prediction, automated
responses, and comprehensive visibility for advanced pattern recognition
[38\].


##### 2.2.6.1.2 Comparison: Traditional vs. AI-powered IDS

Traditional IDSs use signature-based and anomaly-based methods.
Signature-based detection identifies known threats but not new ones,
while anomaly-based detection produces high false-positive rates. These
systems incur high computational costs and require frequent updates,
making them challenging for resource-constrained IoT devices. In
contrast, AI-powered IDS uses advanced algorithms to analyze large
datasets, enabling better adaptation to new attacks and fewer false
positives. They are more efficient in resource-constrained environments
and can learn without manual intervention. Despite challenges like the
need for large datasets and their "black box" nature, AI-powered systems
are foundational to modern cybersecurity, enhancing threat detection and
response .

##### 2.2.6.1.3 Machine Learning and Deep Learning Algorithms

Machine learning algorithms trained on large datasets can identify
patterns indicating vulnerabilities or suspicious activities [28\].
Key ML algorithms for IoT IDS include Decision Trees (DT), Random Forest
(RF), XGBoost, K-Nearest Neighbor (KNN), Support Vector Machines (SVM),
K-Means clustering, and Artificial Neural Networks (ANN). Ensemble
methods combine multiple classifiers to improve overall accuracy.

Deep learning (DL), a subset of machine learning, uses multiple hidden
layers to autonomously extract features from complex data structures,
enabling detection of subtle variations in network traffic and zero-day
vulnerabilities. Key DL algorithms for IoT IDS include Recurrent Neural
Networks (RNN) for sequence modeling, Autoencoders (AE) for feature
learning, Deep Neural Networks (DNN), Deep Belief Networks (DBN),
Convolutional Neural Networks (CNN) for array-organized data, and
Self-Organizing Maps (SOM) for visualization and clustering [20\],
[40\].

##### 2.2.6.1.4 Challenges in AI-Based Security for IoT

The rapid integration of AI into IoT security solutions introduces
several key challenges:

\(1\) Security Threat Detection : detecting threats in multi-domain IoT
is challenging due to complex data structures; DL algorithms efficiently
extract latent features and improve zero-day attack detection rates

\(2\) Computational and Energy Constraints - applying DL to IoT security
faces challenges due to limited device power and CPU resources,
necessitating fast, efficient computations and lightweight models, with
solutions including offloading computation to cloud or edge platforms

\(3\) Real-Time Processing - time complexity is critical for IoT threat
detection involving large volumes of streaming data; DL methods can
overcome this using GPUs and technologies like Apache Spark and Hadoop
for effective real-time processing

\(4\) Edge Security Integration - edge computing platforms enhance IoT
device capabilities by enabling decentralized processing closer to data
sources, supporting real-time threat detection and overcoming resource
limitations by distributing processing across cloud and edge [20\].

#### 2.2.6.2 Blockchain Technology

##### 2.2.6.2.1 Blockchain Overview

Blockchain is a secure, decentralized, and transparent digital ledger
managed by participants without intermediaries, ensuring data integrity
through mutual oversight. Each block contains cryptographic information
that makes data unalterable, and newly added blocks are cryptographically
linked to previous ones, ensuring immutability and preventing
unauthorized modifications. This decentralized architecture eliminates
single points of failure and enhances system security [41\], [42\], [43\]. For IoT IDS applications, the most relevant
developments include lightweight consensus mechanisms, permissioned
blockchains, and integration with edge computing and AI technologies
[37\], [38\].

##### 2.2.6.2.2 Blockchain Architecture and Consensus Mechanisms

Blockchain architecture consists of five layers: Application (smart
contracts and user interfaces), Consensus (block validation), Network
(peer-to-peer communication), Data (immutable transaction records), and
Hardware (execution environments). The consensus layer is particularly
critical for IoT IDS, determining how security events are validated and
recorded.

For IoT environments, lightweight consensus mechanisms are essential.
The most relevant for IoT IDS include: Proof of Stake (PoS) - more
eco-friendly with lower power consumption; Proof of Authority (PoA) -
high throughput for enterprise deployments; Practical Byzantine Fault
Tolerance (PBFT) - low latency for real-time applications; Delegated
Proof-of-Stake (DPoS) - scalable for smart cities; and Proof of Work
(PoW) - maximum security for industrial systems despite higher energy
consumption [44\], [45\].

Blockchain structure relies on cryptography (hashing, digital
signatures, public-key cryptography) with each block containing a header,
parent block hash reference, timestamp, nonce, and Merkle tree for
transaction verification (see Figure 2.7) [30\], [32\].

![Figure 2.7: Blockchain structure
[46\]](media/media/image7.png){width="5.833333333333333in"
height="2.552594050743657in"}

##### 2.2.6.2.3 Blockchain Types

Blockchain classification is based on accessibility and control. Four
main types exist: public (permissionless, high decentralization, lower
throughput - e.g., Bitcoin, Ethereum), private (single organization
control, better performance - e.g., Hyperledger, Multichain), consortium
(group management, balanced decentralization - e.g., Hyperledger Fabric,
Corda, Quorum), and hybrid (selective transparency). For IoT IDS
applications, private and consortium blockchains are generally more
suitable due to better performance, privacy, and lower resource
requirements while maintaining security benefits (see Table 2.3) [46\],
[47\].

| Type | Access Control | Performance | Decentralization | Best For IoT IDS |
|------|----------------|-------------|------------------|------------------|
| Public | Open to all | Low throughput | High | No (resource-intensive) |
| Private | Single organization | High performance | Low | Yes (enterprise deployments) |
| Consortium | Group of organizations | High throughput | Medium | Yes (multi-organization) |
| Hybrid | Selective | Optimized | Variable | Yes (flexible requirements) |

**Table 2.3:** Blockchain types comparison [46\], [47\].


##### 2.2.6.2.4 Roles and Advantages of Blockchain in IoT IDS

Blockchain enhances IDS capabilities through: (1) tamper-proof logging
of intrusion alerts and security events in an immutable distributed
ledger; (2) decentralized trust enabling secure communication and
consensus on threat events without central authority; (3) device
identification and authentication via cryptographic hashes; (4) data
integrity and transparency through consensus-validated records; and (5)
decentralized framework reducing single points of failure and enabling
autonomous real-time security monitoring [36\].

##### 2.2.6.2.5 Blockchain-IoT Integration Security Challenges

Despite its benefits, integrating blockchain with IoT presents security
challenges including: Sybil attacks (fake identities disrupting
consensus), data breaches from weak IoT device authentication, and
consensus mechanism vulnerabilities (e.g., 51% attacks in Proof-of-Work
systems) [30\].

##### 2.2.6.2.6 Applications of Blockchain in IoT Security

Key applications relevant to IDS include: secure device management
(authentication and access control), security event logging (immutable
storage for intrusion alerts and audit trails), smart contracts for
automated response (enforcing security policies and triggering threat
responses), and distributed threat intelligence (secure sharing across
IoT networks while maintaining privacy) [47\].

#### 2.2.6.3 Multi-Access Edge Computing (MEC)

Multi-Access Edge Computing (MEC) is a telecom architecture that pushes
cloud-like services to the edge of the network, bringing computation,
storage, and intelligence closer to devices to reduce latency and boost
application performance. MEC merges fog computing, micro data centers
(µDCs), and centralized cloud resources into a unified framework,
addressing the limitations of traditional cloud models in delivering
immediate decision-making required by technologies such as autonomous
vehicles, industrial automation, AR/VR, and smart cities.


##### 2.2.6.3.1 MEC Architecture

MEC architecture consists of five layers: (1) Sensor Devices - gather
data with limited processing; (2) Gateways - provide initial processing,
compression, and filtering; (3) Fog Computing Layer - offers
super-low latency processing (\<10 ms) for real-time control; (4) Edge
Cloud / µDC - positioned at telecom edge sites for regional processing,
AI model execution, and 5G capabilities; and (5) Centralized Cloud Data
Center - manages non-time-sensitive tasks and large-scale training. The MEC framework divides into three levels: System Level
(application instantiation), Host Level (computational resources), and
Network Level (communication infrastructure).

- Benefits of MEC

MEC provides several key benefits:

\(1\) Ultra-Low Latency - almost instant responses

\(2\) Efficient Bandwidth Use - filters data locally before transmission
to the cloud

\(3\) Enhanced Security - keeps sensitive data at the edge when needed

\(4\) Scalability - can support billions of IoT devices worldwide

\(5\) Resilience - local fog processing ensures continuity even with
weak cloud connections

\(6\) Context Awareness - processes data with location-specific
intelligence


- Challenges in MEC Implementation

MEC deployment faces several challenges:

\(1\) High Infrastructure Costs - requires investment in gateways, edge
sites, and micro data centers

\(2\) Standardization Gaps - lack of interoperability among different
vendors

\(3\) Security Concerns - multiple endpoints can become targets for
attacks

\(4\) Management Complexity - orchestrating across distributed layers
can be challenging. Telecom operators and standards groups like ETSI and
3GPP are tackling these challenges, while cloud providers integrate
AI-driven orchestration platforms to make MEC operations smoother
[48\], [49\].

## 2.3 Related Work and Previous Studies

> In recent years, interest in securing the Internet of Things (IoT) has
> grown dramatically. A large body of research has emerged on intrusion
> detection systems (IDS), artificial intelligence (AI), blockchain, and
> multi-access edge computing (MEC). This section provides a critical
> synthesis of the state of the art, limiting the references to 15 key
> sources and highlighting research gaps that motivate the current work.

### 2.3.1 Intrusion Detection Approaches for IoT

> IDS designs for IoT fall into several categories, each with advantages
> and limitations:

- **Signature-based methods:** These systems compare traffic against
  patterns of known attacks. Maintaining large signature databases is
  impractical on resource-constrained devices, and signature-based IDS
  cannot detect new (zero-day) attacks. For example, Suricata was used
  to detect denial-of-service attacks in 6LoWPAN networks, but it was
  designed for conventional computer networks and its overhead on IoT
  devices was not evaluated. Signature-based designs must therefore be
  restructured to fit resource-constrained environments.

- **Anomaly-based methods:** These models learn normal behaviour and
  trigger alerts when traffic deviates from the learned baseline. They
  can detect previously unseen attacks but tend to produce high false
  alarm rates because it is difficult to obtain training data that cover
  all normal and malicious behaviours. Deep learning or neural network
  models may improve accuracy, but few studies report detailed false
  alarm rates or energy consumption.

- **Specification-based methods:** Expert-defined rules detect
  deviations from specific protocols or operations. These methods
  efficiently detect targeted attacks (e.g., RPL protocol violations)
  but require manual updates and cannot identify unknown threats.

- **Hybrid methods:** Combining anomaly detection with signature or
  specification techniques allows systems to detect both known and new
  attacks, but hybrids consume more memory and energy than standalone
  methods . An example is the use of Watchdog and reputation schemes to
  detect sinkhole attacks; this approach improved detection rates but
  increased energy consumption and false alarm rates.

IDS can also be classified by placement: host-based IDS monitor logs and
system calls and are lightweight but cannot observe network-wide
threats, whereas network-based IDS inspect traffic flows but require
more processing power[50\].

The scale of IoT deployments amplifies these challenges. Recent
statistics indicate that there are nearly 19.8 billion connected IoT
devices worldwide as of 2025, and this number is expected to more than
double to 40.6 billion by 2034[51\]. Such rapid growth underscores the
need for scalable and resource-efficient IDS capable of protecting
billions of devices across diverse environments.

### 2.3.2 AI and ML-Based Solutions

> Recent research demonstrates that AI algorithms can enhance IDS
> performance in IoT. A 2025 meta-review reports that neural networks,
> random forests and recurrent models achieve high detection accuracy
> but notes that datasets are often imbalanced and rely on legacy data,
> limiting generalisation. Traditional rule-based systems suffer from
> poor feature selection and high false alarm rates, whereas machine
> learning enables systems to adapt to emerging threats. However, the
> diversity of AI algorithms and evaluation metrics hampers fair
> comparisons, so reviews call for standardised evaluation frameworks
> and testbeds that reflect the heterogeneity of IoT environments[52\].
>
> Traditional IDS methods, originally designed for homogeneous computer
> networks, struggle to accommodate the heterogeneous devices, varied
> protocols and massive data volumes found in IoT. A comprehensive
> review notes that conventional IDS lack flexibility, rely on manual
> signature updates and cannot process the large amounts of data
> generated by IoT devices. Machine learning-based IDS learn from
> historical data and detect abnormal behaviours, enabling them to
> identify new and unknown attacks and continuously improve with
> experience[53\]. However, these systems still face challenges:
> supervised algorithms require labelled data and extensive training,
> unsupervised methods may misclassify complex traffic, and deep
> learning models demand substantial computational resources and careful
> tuning.

### 2.3.3 Blockchain-Based Security Solutions for IoT

> Blockchain provides a decentralised, tamper-resistant ledger that can
> securely record security alerts and provenance data. A recent review
> notes that blockchain's immutability, transparency and smart contracts
> strengthen data integrity and trust, and that integrating blockchain
> with AI, encryption and identity management enhances IoT security
> frameworks. Despite these advantages, running full blockchain nodes on
> constrained devices introduces latency and energy overhead; the
> transparency of public chains raises privacy concerns, necessitating
> privacy-preserving techniques such as zero-knowledge proofs or private
> blockchains. Researchers recommend energy-efficient consensus
> protocols like proof-of-stake, off-chain techniques and hybrid models
> to reduce computational load. Projections also suggest that IoT
> devices could exceed 41 billion by 2027, making scalable blockchain
> solutions and quantum-resistant cryptography increasingly
> important[44\].
>
> Beyond storing alerts, blockchain can address identity management and
> trust challenges in IoT. A 2025 narrative review explains that
> blockchain-based solutions use physical unclonable functions for
> robust authentication, smart contracts to automate resource allocation
> and access control, and cryptographic tools such as zero-knowledge
> proofs and Merkle trees to preserve privacy and data integrity. The
> same review notes that blockchain mitigates vulnerabilities such as
> single points of failure and Sybil attacks through decentralisation
> and tamper-resistant ledgers. However, it highlights several
> persistent challenges, including scalability, regulatory and
> compliance issues, interoperability, resource constraints and the need
> for standardised protocols and regulatory frameworks. Trust management
> in IoT remains difficult because traditional Public Key Infrastructure
> and certificate-based models cannot scale effectively; heterogeneity,
> privacy leakage and the inability to verify provenance undermine
> trust[54\].

### 2.3.4 MEC-Based Approaches

> MEC shifts computation and storage to edge servers close to IoT
> devices. This reduces latency and energy consumption while improving
> privacy compared with cloud computing. Studies report that developers
> favour MEC because it provides real-time security context, saves
> energy, enhances privacy by keeping sensitive data near its source,
> and optimises resource allocation. MEC-based systems use network
> functions virtualisation and software-defined networking to run IDS on
> virtual machines at edge servers. Resource-intensive tasks can be
> offloaded entirely to the edge, or split between device and edge
> (partial offloading) to reduce delay and energy consumption[55\].
> However, protocol heterogeneity and dynamic edge environments
> complicate resource management, and real-world integration of MEC with
> AI and blockchain remains nascent.
>
> Non-academic sources offer a simplified perspective on edge computing,
> noting that bringing computation closer to the data source reduces
> latency, relieves pressure on the cloud and strengthens data privacy
> through local processing. They highlight benefits such as operational
> resilience, improved efficiency, lower cloud costs, scalability and
> stronger privacy protection[56\]. These advantages make MEC
> attractive for systems requiring low latency and advanced processing.
>
> MEC brings cloud computing capabilities to the network edge, enabling
> data to be processed where it is generated. According to a 2025 guide,
> MEC servers installed at cellular base stations, Wi-Fi access points
> and local data centres allow local processing, reducing reliance on
> centralised clouds and decreasing latency. The guide lists several
> benefits: ultra-low latency with millisecond-level response times,
> bandwidth optimisation through local filtering of nonessential data,
> context-aware services that adapt to user location and network
> conditions, improved reliability and resilience through local
> processing even when cloud connectivity is disrupted, enhanced privacy
> by keeping sensitive data within local environments, and cost
> efficiency and scalability through dynamic deployment of edge
> services. These advantages make MEC well-suited for latency-sensitive
> applications such as autonomous vehicles, telemedicine and smart
> cities. Nevertheless, MEC adoption faces challenges including high
> infrastructure costs, complex deployment and management, limited edge
> resources, lack of standardisation and increased attack surfaces at
> distributed nodes[57\].

### 2.3.5 Comparative Analysis of Previous Studies

> The following table summarises representative studies across IDS
> categories and outlines key findings and limitations. Cells contain
> keywords and phrases only to avoid lengthy sentences. As shown in
> Table 2.4, previous IDS studies differ in terms of detection
> approaches and reported limitations[.]{dir="rtl"}

| Study (Authors & Year) | Methodology | Key Findings | Limitations |
|------------------------|-------------|--------------|-------------|
| Kasinathan et al., 2013 | Signature-based IDS (Suricata) to detect DoS in 6LoWPAN | Successfully detected DoS patterns | Assumed general-purpose hardware, no evaluation of resource overhead, cannot detect new attacks |
| Cervantes et al., 2015 | Hybrid Watchdog/reputation/trust scheme to detect sinkhole | Improved detection of sinkhole attacks | High energy consumption, high false positive rate, limited to sinkhole attacks |
| Gyamfi & Jurcut, 2022 | Review and taxonomy of IoT IDS, discussing MEC | Classified signature, anomaly, specification and hybrid approaches; highlighted MEC's role in reducing latency and resource constraints | Noted high false alarm rates in anomaly-based systems and lack of datasets linking intrusion and workload |
| Tian & Zhu, 2025 | Systematic review and meta-analysis of AI-based IDS | Showed shift toward hybrid models and increased interest in explainability; confirmed deep learning's effectiveness | Found inconsistencies in training data and evaluation metrics; datasets do not reflect real IoT diversity |
| Ahakonye et al., 2024 | Review of blockchain-enabled IDS for IoT | Emphasised decentralisation, transparency and immutability; proposed unified framework combining blockchain and AI | Reported that blockchain introduces latency and energy consumption, raises privacy concerns, and requires lightweight consensus and post-quantum cryptography |

**Table 2.4:** Comparative Analysis of Previous Intrusion Detection System (IDS) Studies

### 2.3.6 Research Gaps and Limitations

> Despite significant progress, the literature reveals unresolved
> issues:
>
> **Dataset completeness and realism:** Many studies rely on legacy
> datasets such as NSL-KDD and UNSW-NB15, which do not reflect modern
> IoT protocols or multi-modal data. As a result, models overfit and
> fail to generalise[52\].
>
> **False positives and computational overhead:** Anomaly-based and
> hybrid systems generate high false positive rates because training
> data are imbalanced. Deep learning models require significant
> computing power and memory that IoT devices may lack, even with MEC
> assistance.
>
> **MEC integration challenges:** While MEC offers low latency and
> energy savings, the heterogeneity of protocols and dynamic resource
> conditions make management complex. Integration of MEC with AI and
> blockchain is still in its infancy[55\].
>
> **Blockchain overhead and scalability:** Blockchain provides a
> tamper-proof ledger but adds latency and energy consumption,
> especially with proof-of-work consensus. Researchers need lightweight
> consensus protocols and off-chain solutions to meet constrained
> devices' requirements [44\].
>
> **Interpretability and privacy:** IDS must be interpretable to earn
> operators' trust, yet explainability techniques (e.g., SHAP) increase
> computational cost. Public blockchain transparency demands
> privacy-preserving techniques [52\].
>
> **Post-quantum resilience:** There is a growing need to design
> cryptographic primitives resistant to quantum attacks and to
> incorporate post-quantum signatures into blockchain-based IDS[44\] .

## 2.4 Summary and Research Contribution

> This chapter has summarised the background on IoT security challenges,
> intrusion detection techniques and modern technologies that can
> enhance IDS. The critical review underscores the need for solutions
> that combine AI, MEC and blockchain in a resource-efficient manner.

### 2.4.1 How This Review Supports the Current Research

> **Identifying challenges:** The review articulates the unique
> challenges facing IDS in IoT, including resource constraints, device
> heterogeneity and evolving attack patterns.
>
> **Evaluating existing solutions:** It highlights the strengths and
> weaknesses of signature-, anomaly-, specification- and hybrid-based
> IDS, providing guidance for developing improved approaches.
>
> **Assessing modern technologies:** The review evaluates AI, blockchain
> and MEC contributions to security and identifies limitations for each
> [44\], [55\].
>
> **Identifying gaps:** The analysis clarifies research gaps that must
> be addressed, such as the lack of realistic datasets and the need for
> energy-efficient consensus protocols.

### 2.4.2 Research Gaps Addressed by This Work

The current research focuses on:

**Developing a hybrid framework:** Designing an integrated framework
that combines machine learning with edge computing capabilities tailored
to IoT environments.

**Implementing adaptive learning mechanisms:** Building models that
continuously learn from new patterns and adapt to changing network
behaviour.

**Resource-efficient design:** Creating lightweight algorithms that
balance detection performance with energy consumption, matching the
capabilities of edge devices.

**Comprehensive evaluation:** Using updated datasets and standardised
metrics to evaluate performance across diverse, realistic scenarios.

**Practical deployment considerations:** Addressing scalability, false
alarm management and protocol awareness to ensure real-world
applicability.


[1\] M. Hussain and M. Saqib, "Internet of Things: Architecture,
Applications and Challenges," *Int J Comput Appl*, vol. 174, no. 29, pp.
975--8887, 2021.

[2\] "IoT Devices Surge 13% to 18.8B Globally in 2024." Accessed: Dec.
07, 2025. [Online\]. Available:
https://corgrid.io/news/number-of-connected-iot-devices-growing-13-to-18-8-billion-globally/

[3\] T. Sasi, A. H. Lashkari, R. Lu, P. Xiong, and S. Iqbal, "A
comprehensive survey on IoT attacks: Taxonomy, detection mechanisms and
challenges," *Journal of Information and Intelligence*, vol. 2, no. 6,
pp. 455--513, Nov. 2024, doi: 10.1016/J.JIIXD.2023.12.001.

[4\] H. Wu, H. Han, X. Wang, and S. Sun, "Research on Artificial
Intelligence Enhancing Internet of Things Security: A Survey," *IEEE
Access*, vol. 8, pp. 153826--153848, 2020, doi:
10.1109/ACCESS.2020.3018170.

[5\] O. Enrique, L. Castro, X. Deng, and J. H. Park, "Comprehensive
Survey on AI-Based Technologies for Enhancing IoT Privacy and Security:
Trends, Challenges, and Solutions," *Human-centric Computing and
Information Sciences*, vol. 13, p. 39, 2023, doi:
10.22967/HCIS.2023.13.039.

[6\] M. Burhan, R. Asif Rehman, B. Khan, and B.-S. Kim, "IoT Elements,
Layered Architectures and Security Issues: A Comprehensive Survey", doi:
10.3390/s18092796.

[7\] A. Samson, "Exploring security, performance and privacy in the
internet of things: A comprehensive survey," *GSC Advanced Research and
Reviews*, vol. 21, no. 1, pp. 280--319, Oct. 2024, doi:
10.30574/GSCARR.2024.21.1.0388.

[8\] A. Gerodimos, L. Maglaras, M. A. Ferrag, N. Ayres, and I.
Kantzavelou, "IoT: Communication protocols and security threats,"
*Internet of Things and Cyber-Physical Systems*, vol. 3, pp. 1--13, Jan.
2023, doi: 10.1016/J.IOTCPS.2022.12.003.

[9\] "(PDF) Advanced IoT Technology and Protocols: Review and Future
Perspectives." Accessed: Dec. 07, 2025. [Online\]. Available:
https://www.researchgate.net/publication/380270013_Advanced_IoT_Technology_and_Protocols_Review_and_Future_Perspectives

[10\] "5 things to know about IoT protocols." Accessed: Dec. 07, 2025.
[Online\]. Available: https://iot-analytics.com/iot-protocols/

[11\] B. Miska, "A Brief Study on Evolution of IoT Protocols and
Applications," *Ci-STEM Journal of Digital Technologies and Expert
Systems*, vol. 1, no. 2, pp. 58--66, 2024, doi:
10.55306/CJDTES.2024.1201.

[12\] A. Khraisat and A. Alazab, "A critical review of intrusion
detection systems in the internet of things: techniques, deployment
strategy, validation strategy, attacks, public datasets and challenges,"
*Cybersecurity*, vol. 4, no. 1, Dec. 2021, doi:
10.1186/s42400-021-00077-7.

[13\] T. Daniya, M. Geetha, V. Sarveshwaran, and C. M. Babu, "Learning
Approaches for Security and Privacy in Internet of Things," *Internet of
Things*, vol. Part F1851, pp. 63--74, 2024, doi:
10.1007/978-3-031-09955-7_4.

[14\] Y. Lu, "Security and Privacy of Internet of Things: A Review of
Challenges and Solutions," *Journal of Cyber Security and Mobility*,
vol. 12, no. 6, pp. 813--844, 2023, doi: 10.13052/JCSM2245-1439.1261.

[15\] M. M. Rahman, S. Al Shakil, and M. R. Mustakim, "A survey on
intrusion detection system in IoT networks," Dec. 01, 2025, *KeAi
Communications Co.* doi: 10.1016/j.csa.2024.100082.

[16\] Z. Azam, M. M. Islam, and M. N. Huda, "Comparative Analysis of
Intrusion Detection Systems and Machine Learning-Based Model Analysis
Through Decision Tree," *IEEE Access*, vol. 11, pp. 80348--80391, 2023,
doi: 10.1109/ACCESS.2023.3296444.

[17\] A. Thakkar and R. Lohiya, "A survey on intrusion detection
system: feature selection, model, performance measures, application
perspective, challenges, and future research directions," *Artif Intell
Rev*, vol. 55, no. 1, pp. 453--563, Jan. 2022, doi:
10.1007/s10462-021-10037-9.

[18\] M. Anitha and M. Anusha, "INVESTIGATION ON INTRUSION DETECTION
SYSTEMS IN IOT," *EPRA International Journal of Multidisciplinary
Research (IJMR)-Peer Reviewed Journal*, doi: 10.36713/epra2013.

[19\] R. Hdidou and M. El Alami, "INTRUSION DETECTION SYSTEMS IN
INTERNET OF THINGS: A RECENT STATE OF THE ART," *J Theor Appl Inf
Technol*, vol. 15, no. 1, 2024, [Online\]. Available: www.jatit.org

[20\] B. B. Zarpelão, R. S. Miani, C. T. Kawakani, and S. C. de
Alvarenga, "A survey of intrusion detection in Internet of Things," Apr.
15, 2017, *Academic Press*. doi: 10.1016/j.jnca.2017.02.009.

[21\] M. F. Elrawy, A. I. Awad, and H. F. A. Hamed, "Intrusion
detection systems for IoT-based smart environments: a survey," Dec. 01,
2018, *Springer Verlag*. doi: 10.1186/s13677-018-0123-6.

[22\] "Artificial Intelligence of Things (AIoT)."

[23\] Sridevi Kakolu, Muhammad Ashraf Faheem, and Muhammad Aslam,
"AI-enabled intrusion detection systems in IoT networks: Advancing
defense mechanisms for resource-constrained devices," *International
Journal of Science and Research Archive*, vol. 9, no. 1, pp. 752--769,
Jun. 2023, doi: 10.30574/ijsra.2023.9.1.0316.

[24\] Z. Ahmad, A. Shahid Khan, C. Wai Shiang, J. Abdullah, and F.
Ahmad, "Network intrusion detection system: A systematic study of
machine learning and deep learning approaches," *Transactions on
Emerging Telecommunications Technologies*, vol. 32, no. 1, Jan. 2021,
doi: 10.1002/ett.4150.

[25\] A. Bensaoud and J. Kalita, "Optimized detection of cyber-attacks
on IoT networks via hybrid deep learning models," Feb. 2025, doi:
10.1016/j.adhoc.2025.103770.

[26\] S. Almarri and A. Aljughaiman, "Blockchain Technology for IoT
Security and Trust: A Comprehensive SLR," Dec. 01, 2024,
*Multidisciplinary Digital Publishing Institute (MDPI)*. doi:
10.3390/su162310177.

[27\] A. Abdelmaboud *et al.*, "Blockchain for IoT Applications:
Taxonomy, Platforms, Recent Advances, Challenges and Future Research
Directions," Feb. 01, 2022, *MDPI*. doi: 10.3390/electronics11040630.

[28\] B. Cao, Z. Wang, L. Zhang, D. Feng, M. Peng, and L. Zhang,
"Blockchain Systems, Technologies and Applications: A Methodology
Perspective," May 2021, [Online\]. Available:
http://arxiv.org/abs/2105.03572

[29\] L. A. C. Ahakonye, C. I. Nwakanma, and D. S. Kim, "Tides of
Blockchain in IoT Cybersecurity," *Sensors*, vol. 24, no. 10, May 2024,
doi: 10.3390/s24103111.

[30\] T. Alam, "Blockchain-Based Internet of Things: Review, Current
Trends, Applications, and Future Challenges," Jan. 01, 2023, *MDPI*.
doi: 10.3390/computers12010006.

[31\] Deepak *et al.*, "Exploring the Potential of Blockchain
Technology in an IoT-Enabled Environment: A Review," *IEEE Access*, vol.
12, pp. 31197--31227, 2024, doi: 10.1109/ACCESS.2024.3366656.

[32\] N. T. Y. Huan and Z. A. Zukarnain, "A Survey on Addressing IoT
Security Issues by Embedding Blockchain Technology Solutions: Review,
Attacks, Current Trends, and Applications," *IEEE Access*, vol. 12, pp.
69765--69782, 2024, doi: 10.1109/ACCESS.2024.3378592.

[33\] "The Rise of Multi-Access Edge Computing (MEC) \| stellarix."
Accessed: Dec. 09, 2025. [Online\]. Available:
https://stellarix.com/insights/articles/the-rise-of-multi-access-edge-computing-mec/

[34\] "[الحوسبة الطرفية متعددة الوصول]{dir="rtl"} (MEC): [كيف يلتقي
الضباب والسحابة لتوليد إنترنت الأشياء من الجيل القادم]{dir="rtl"}."
Accessed: Dec. 09, 2025. [Online\]. Available:
https://www.telecomtrainer.com/multi-access-edge-computing-mec-how-fog-and-cloud-converge-for-next-gen-iot/

[35\] E. Gyamfi and A. Jurcut, "Intrusion Detection in Internet of
Things Systems: A Review on Design Approaches Leveraging Multi-Access
Edge Computing, Machine Learning, and Datasets," *Sensors*, vol. 22, no.
10, p. 3744, May 2022, doi: 10.3390/S22103744.

[36\] "How Many IoT Devices Are There [2025 Statistics\]." Accessed:
Dec. 22, 2025. [Online\]. Available:
https://www.demandsage.com/number-of-iot-devices/

[37\] J. Tian and H. Zhu, "Evaluating the efficacy of AI-driven
intrusion detection systems in IoT: a review of performance metrics and
cybersecurity threats," *PeerJ Comput Sci*, vol. 11, p. e3352, Nov.
2025, doi: 10.7717/PEERJ-CS.3352/SUPP-2.

[38\] B. R. Kikissagbe and M. Adda, "Machine Learning-Based Intrusion
Detection Methods in IoT Systems: A Comprehensive Review," *Electronics
(Basel)*, vol. 13, no. 18, p. 3601, Sep. 2024, doi:
10.3390/electronics13183601.

[39\] B. Khayer *et al.*, "Blockchain for Secure IoT: A Review of
Identity Management, Access Control, and Trust Mechanisms," *IoT 2025,
Vol. 6,* vol. 6, no. 4, p. 65, Oct. 2025, doi: 10.3390/IOT6040065.

[40\] E. Gyamfi and A. Jurcut, "Intrusion Detection in Internet of
Things Systems: A Review on Design Approaches Leveraging Multi-Access
Edge Computing, Machine Learning, and Datasets," May 01, 2022, *MDPI*.
doi: 10.3390/s22103744.

[41\] "Edge Computing: The Backbone of Scalable, Low-Latency IoT \| IoT
For All." Accessed: Dec. 22, 2025. [Online\]. Available:
https://www.iotforall.com/edge-computing-low-latency-iot

[42\] "What is Multi-Access Edge Computing? Benefits and Use Cases \|
TechTarget." Accessed: Dec. 22, 2025. [Online\]. Available:
https://www.techtarget.com/searchNetworking/definition/What-is-multi-access-edge-computing-Benefits-and-use-cases

 
