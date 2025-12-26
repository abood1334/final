# Chapter 2: BACKGROUND & LITERATURE REVIEWS

## 2.1 Introduction

The Internet of Things (IoT) is a system that connects various smart devices, a term first introduced by Kevin Ashton in 1999. IoT refers to a network of interconnected smart devices that communicate over the internet [@azam2023]. IoT is driving automation to new levels, enabling devices to communicate and make decisions independently without human intervention [@azam2023]. These devices continuously collect and share data regarding their usage and the surrounding environment through embedded sensors [@azam2023]. Various technologies and protocols are used in IoT to facilitate device communication tailored to specific requirements [@azam2023]. Some of the most commonly-used technologies include Bluetooth, wireless communication, Near Field Communication (NFC), Radio-Frequency Identification (RFID), radio protocols, and Wi-Fi Direct [@azam2023]. Data from multiple sensors is securely transmitted to an IoT platform, where it is integrated and analyzed to extract valuable insights [@azam2023]. Finally, the processed results are shared with other devices to enhance user experience, improve automation, and increase operational efficiency [@azam2023].

## 2.2 Background & Literature Reviews

The number of connected IoT devices is estimated to grow to 40 billion by 2030 [@thakkar2022]. These billions of devices are already transforming society, enabling advancements such as remote medical monitoring and helping oil companies prevent spills. This is where the layers, systems, and components of IoT architecture play a crucial role [@anitha2013]. Figure 2.1 shows the rapid increase in the number of IoT devices worldwide from 2019 to 2030 [@thakkar2022].

### 2.2.1 IoT Layer Architecture

The Internet of Things (IoT) typically follows an entity-based architecture, structured into three main layers from bottom to top: the Perception Layer, the Network Layer, and the Application Layer. The detailed architecture is illustrated in Figure 2.2. This architecture integrates the various entities involved in IoT and highlights their interactive relationships, demonstrating how they communicate and collaborate to ensure seamless functionality [@hdidou2024].

Based on our understanding of IoT architecture, Figure 2.2 illustrates the 3-layer, 4-layer, and 7-layer models, showing their evolution and key characteristics. Below is a concise overview of their progression:

![](media/media/image1.png){width="6.534654418197725in"
height="4.57497375328084in"}

Figure *‎*2:1 IoT Number of devices worldwide from 2019 to 2030 [@thakkar2022]

- **3-Layer Model:** This is the most basic IoT architecture, consisting
  of three primary layers: the Perception Layer, Network Layer, and
  Application Layer.

- **4-Layer Model**: To enhance data processing efficiency, a Middleware Layer was introduced between the Network Layer and the Application Layer. This addition facilitates data processing, storage, management, and analysis, which have become increasingly critical.

- **7-Layer Model**: This extended model adds a Business Layer that oversees decision making in IoT applications. Additionally, the Data Processing Layer is further divided into three sub-layers: Edge/Fog Computing (for localized processing and low-latency responses), Cloud Computing (for large-scale data storage and advanced analytics), and Data Abstraction (to ensure scalability, reduce latency, and maintain data privacy) [@zarpelo2017].

#### 2.2.1.1 The 3-Layer Model

It is explained as follows:

i.  Perception Layer: Also known as the sensor layer, this layer
    functions like human sensory organs to gather data (e.g., location,
    motion) from physical objects. Critically, it is the most vulnerable
    layer, susceptible to attacks that compromise or replace sensors
    [@elrawy2018].

ii. The Network Layer: As the second layer, its primary function is to
    transmit data from the Perception Layer to higher processing
    centers. It connects devices to the cloud or servers using various
    technologies and protocols (such as Wi-Fi and 5G), ensuring secure,
    reliable, and efficient data flow [@kakolu2023].

iii. The Application Layer: This layer is responsible for analyzing and
     processing data from the underlying Perception and Transmission
     layers. It acts as a bridge, managing data to enable applications
     to execute actions, such as controlling actuators, or to deliver it
     for further processing. This layer also hosts the user interface,
     allowing users to interact with the IoT system [@aiot2024].

The layered architecture of IoT systems requires appropriate communication protocols to enable seamless data exchange between devices and layers. These protocols must be carefully selected based on the specific requirements of each IoT application, considering factors such as power consumption, range, data rate, and security needs.

### 2.2.2 Protocols for IoT

Communication protocols are essential for IoT networks, providing the
rules that govern communication between connected objects. Multiple
protocols are used, each designed to meet specific application
requirements [@aiot2024], [@ahmad2021].

- 6LoWPAN (IPv6 over Low-Power Wireless Personal Area Networks): A
  protocol for transmitting IPv6 packets over low-power networks,
  optimizing packet size for resource-constrained devices.

- Zigbee IP: An extension of Zigbee that incorporates IPv6, allowing
  devices to communicate directly with IP-based networks for better
  integration.

- 6TiSCH (IPv6 over TSCH mode of IEEE 802.15.4e): An IPv6 extension for
  industrial IoT that uses scheduled time slots to provide deterministic
  and reliable communication.

- Mobile Generations (3G, 4G, and 5G): Cellular technologies critical
  for wide-area coverage. 5G introduces ultra-low latency and massive
  device connectivity, transforming IoT.

- Wi-Fi: Widely adopted for its high data transfer rates, suitable for
  bandwidth-intensive applications like smart homes. Wi-Fi 6 further
  enhances this with reduced latency.

- LoRaWAN (Long Range Wide Area Network): A long-range protocol for
  devices transmitting small data volumes, suitable for applications
  like agriculture and smart cities [@ahmad2021], [@bensaoud2025].

#### 2.2.2.1 IoT Protocols Comparison

![](media/media/image2.png){width="6.2125in" height="3.925in"}

Choosing the best IoT protocol is challenging, as the optimal choice depends on the specific use case and device requirements. Table 2.1 compares protocols based on key attributes relevant across various IoT projects.

Figure *‎*2:2 IoT Protocols [@almarri2024]

#### 2.2.2.2 Key Considerations When Choosing a Protocol

Resource-Constrained Devices: For devices with limited resources, use
lightweight protocols (CoAP, MQTT). For unreliable networks, select
protocols with built-in retry mechanisms (e.g., MQTT, LoRaWAN).

- Transmission (Data Type and Frequency): Choose based on data needs;
  LoRaWAN is ideal for small, infrequent packets, while MQTT or HTTP is
  better for high-volume streams.

- Security Requirements: For sensitive data, use protocols with robust
  security features, including encryption and authentication.

- Existing Infrastructure: For web integration, HTTP is often the most
  straightforward choice due to its widespread adoption and
  compatibility.

- Range and Coverage: BLE is effective for short-range communication, while LoRaWAN is suited for long-range and wide-area scenarios.

![](media/media/image3.png){width="6.100694444444445in"
height="8.077777777777778in"}

Figure *‎*2:3 IoT-layer architecture [@zarpelo2017]

+-------------+-------------------+------------------------+------------------+--------------+-----------------+----------------+----------------+
| **Feature** | **MQTT**          | > **CoAP**             | **HTTP**         | **AMQP**     | **Bluetooth     | **Zigbee**     | **LoRaWAN**    |
|             |                   |                        |                  |              | LE**            |                |                |
+:===========:+:=================:+:======================:+:================:+:============:+:===============:+:==============:+:==============:+
| Typical Use | Sensor networks,  | > Resource-constrained | Web-connected    | Complex      | Short-range     | Home           | Long-range,    |
| Case        | industrial        | > devices, simple      | devices,         | enterprise   | communication,  | automation,    | low-power wide |
|             | automation,       | > sensor data          | existing web     | systems,     | wearables,      | mesh networks  | area networks  |
|             | mobile apps       |                        | infrastructure   | financial    | beacons         |                | (LPWANs)       |
|             |                   |                        |                  | transactions |                 |                |                |
+-------------+-------------------+------------------------+------------------+--------------+-----------------+----------------+----------------+
| Transport   | TCP               | > UDP (can use DTLS    | TCP              | TCP          | Bluetooth       | IEEE           | LoRaWAN        |
| Protocol    |                   | > for security)        |                  |              | protocol stack  |                |                |
|             |                   |                        |                  |              |                 | 802.15.4       | protocol stack |
+-------------+-------------------+------------------------+------------------+--------------+-----------------+----------------+----------------+
| Messaging   | Publish/Subscribe | Request/Response       | Request/Response | Message      | Point-to-point, | Mesh           | Star-of-stars  |
| Model       |                   |                        |                  | queuing      | broadcast       | networking     |                |
+-------------+-------------------+------------------------+------------------+--------------+-----------------+----------------+----------------+
| Message     | Small to medium   | Small                  | Large            | Large        | Small           | Small          | Very small     |
| Size        |                   |                        |                  |              |                 |                |                |
+-------------+-------------------+------------------------+------------------+--------------+-----------------+----------------+----------------+
| Overhead    | Low               | Very low               | High             | High         | Low             | Low            | Very low       |
+-------------+-------------------+------------------------+------------------+--------------+-----------------+----------------+----------------+
| Power       | Low               | Very low               | High             | High         | Very low        | Low            | Very low       |
|             |                   |                        |                  |              |                 |                |                |
| Consumption |                   |                        |                  |              |                 |                |                |
+-------------+-------------------+------------------------+------------------+--------------+-----------------+----------------+----------------+
| Range       | Depends on the    | > Depends on the       | Depends on the   | Depends on   | Short (up to    | Short to       | Long (up to    |
|             | network           | > network (cellular,   | network          | the network  | 100m)           | medium (up to  | 10km)          |
|             | (cellular, Wi-Fi, | > Wi-Fi, etc.).        | (cellular,       | (cellular,   |                 | 100m)          |                |
|             | etc.).            |                        | Wi-Fi, etc.).    | Wi-Fi,       |                 |                |                |
|             |                   |                        |                  | etc.).       |                 |                |                |
+-------------+-------------------+------------------------+------------------+--------------+-----------------+----------------+----------------+
| Security    | TLS/SSL           | DTLS, Object Security  | TLS/SSL          | TLS/SSL      | Encryption,     | Encryption,    | Encryption,    |
|             |                   |                        |                  |              | authentication  | authentication | authentication |
+-------------+-------------------+------------------------+------------------+--------------+-----------------+----------------+----------------+
| Scalability | High              | High                   | Moderate         | High         | Moderate        | High           | High           |
+-------------+-------------------+------------------------+------------------+--------------+-----------------+----------------+----------------+
| Complexity  | Low               | Very low               | High             | High         | Low             | Medium         | Medium         |
+-------------+-------------------+------------------------+------------------+--------------+-----------------+----------------+----------------+

: Table *‎*2:1 Comparison IoT Protocols [@ahmad2021]

The comparison reveals that protocol selection for IoT applications depends on multiple factors. MQTT and CoAP are particularly suitable for resource-constrained environments due to their low overhead and power consumption. HTTP, while widely adopted, has higher overhead and power consumption, making it less ideal for battery-powered devices. LoRaWAN stands out for long-range applications with very low power requirements, while Bluetooth LE is optimal for short-range, low-power scenarios. The choice of protocol significantly impacts the security posture of IoT systems, as different protocols offer varying levels of built-in security features. This diversity in protocol characteristics directly influences the design of intrusion detection systems, which must be protocol-aware to effectively monitor and detect anomalies in IoT networks.

The list is not exhaustive, and hybrid solutions may be employed. Ultimately, the optimal protocol selection is highly context-specific and should be based on a comprehensive evaluation of the system's requirements [@ahmad2021].

While proper protocol selection is crucial for IoT security, the inherent vulnerabilities in IoT architectures make these systems susceptible to various types of attacks. Understanding the taxonomy of IoT attacks is essential for developing effective security mechanisms and intrusion detection systems.

### 2.2.3 IoT Attacks Taxonomy

While IoT technology facilitates data sharing, its extensive interconnectivity creates significant security concerns, making data vulnerable to cyber threats and potential breaches that can result in substantial losses [@abdelmaboud2022]. The IoT attacks taxonomy provides a systematic framework for categorizing these attacks and addressing security challenges [@anitha2013].

#### 2.2.3.1 Classification of IoT Attack Domains

IoT attacks can be categorized into six main domains: physical attacks, network attacks, software/application attacks, encryption attacks, data attacks, and side-channel attacks.

**1. Physical Attacks**

Physical attacks target IoT devices at the hardware level, including tampering, fault injection, RF spoofing/jamming, fake node injection, social engineering, sleep denial attacks, and permanent denial of service (PDoS) targeting protocols like BLE, LoRaWAN, and ZigBee.

**2. Network Attacks**

IoT network attacks target communication infrastructure by exploiting vulnerabilities, potentially leading to unauthorized access, data breaches, or service disruptions [@anitha2013]. Key network attack types include traffic analysis, RFID spoofing/unauthorized access, routing attacks (diversion, loops, RPL exploits), man-in-the-middle (MiTM), replay attacks, DoS/DDoS, hello flooding, clone/node replication, rushing attacks, DNS attacks, network eavesdropping/sniffing, and zero-day attacks.

**3. Software/Application Attacks**

These attacks target vulnerabilities in IoT software components (operating systems, applications, firmware) to compromise security, steal data, or disrupt operations. Common types include malware attacks (worms, Trojans, viruses, backdoors), DoS/DDoS attacks, code injection, buffer overflow, vulnerable firmware exploitation, authentication attacks, phishing attacks, reverse engineering, logic bombs, and misconfiguration exploitation.

**4. Encryption Attacks**

Encryption attacks target cryptographic implementations and algorithms through side-channel attacks (exploiting physical implementation leaks such as power consumption, electromagnetic emissions, and timing data) and cryptanalysis attacks (identifying vulnerabilities in cryptographic algorithms).

**5. Data Attacks**

Data attacks compromise the confidentiality, integrity, and security of data within IoT systems. Common types include data interception/eavesdropping, data tampering, replay attacks, data falsification, device impersonation/spoofing, firmware/software exploitation, and insecure APIs/interfaces.

**6. Side-Channel Attacks**

Side-channel attacks exploit information leaked from physical implementations of cryptographic devices, including temporal attacks (measuring processing time variations), power analysis attacks (monitoring power consumption), interference analysis attacks, electromagnetic attacks (analyzing electromagnetic emissions), and environmental attacks (measuring temperature or voltage fluctuations) [@anitha2013].

### 2.2.4 Security and Privacy Issues in IoT

The widespread adoption of IoT introduces significant security and privacy challenges. These challenges stem from the large number of devices, heterogeneous architectures, and resource limitations. Addressing these concerns is crucial given the sensitive data collected and the integration of IoT into critical infrastructure.

#### 2.2.4.1 Security Challenges in IoT

The security of IoT is a significant concern due to the lack of standardized protocols and inherent hardware vulnerabilities. Ensuring data confidentiality is challenging due to resource constraints, device diversity, and authentication issues. Key security challenges include:

1. **Resource Constraints and Device Limitations**: IoT devices have limited computing power and battery life, restricting intensive security computations. Security measures must be lightweight and tailored to these limitations, as complex infrastructure may not be feasible.

2. **Authentication and Access Control**: Managing device identities and implementing effective access control is challenging in diverse IoT ecosystems. Insecure authentication processes and inadequate authorization mechanisms expose IoT systems to threats.

3. **Communication and Data Security**: IoT devices frequently rely on wireless protocols (Wi-Fi, Bluetooth, Zigbee) vulnerable to interception and eavesdropping. Without proper encryption, attackers can launch man-in-the-middle (MITM) attacks. Protecting data confidentiality and integrity throughout its lifecycle is critical.

4. **Firmware and Physical Security**: Many IoT devices operate on outdated firmware with known vulnerabilities, and lack regular update mechanisms. Additionally, devices deployed in remote or unattended locations are susceptible to physical tampering, theft, or unauthorized access.

5. **Device Heterogeneity and Interoperability**: IoT ecosystems comprise diverse devices with varying hardware, software, and protocols, complicating the development of unified security frameworks. Many low-cost sensors are not designed with security in mind [@deepak2024].

#### 2.2.4.2 Privacy Challenges in IoT

Privacy risks in IoT stem from the vast amount of personal data that connected devices collect, often without users' full knowledge or control. This can lead to privacy violations, identity theft, or malicious profiling. Key privacy challenges include:

1. **Data Collection and User Control**: IoT devices continuously gather large amounts of sensitive personal data (e.g., location, health metrics) without users being fully aware of the extent of collection. Many IoT systems lack proper mechanisms for user consent or control, leaving users unaware of what data is collected or how it's used.

2. **Data Ownership and Localization**: Data is often stored in multiple locations/jurisdictions, creating uncertainty about data ownership and legal rights due to varying protection laws. Additionally, anonymized data can be re-identified by cross-referencing multiple IoT data sources, creating detailed user profiles and undermining privacy.

3. **Data Inference and Breaches**: Even seemingly harmless data can be aggregated to infer detailed user profiles and habits, which can be exploited for targeted advertising or discriminatory practices. Security breaches from weak authentication or poor encryption can expose sensitive personal information (PII), leading to identity theft and severe privacy violations.

#### 2.2.4.3 Performance Challenges in IoT

As IoT systems expand, they encounter several performance challenges that affect efficiency and functionality:

1. **Scalability and Resource Management**: Managing device registration and network traffic becomes increasingly complex as the number of devices grows, leading to inefficiencies. Insufficient scalability in data processing can cause bottlenecks and potential loss of information. Poor distribution of resources and inefficient load balancing can lead to system crashes, performance degradation, and increased latency.

2. **Latency and Bandwidth**: High latency affects time-sensitive applications by delaying critical operations and reducing the effectiveness of real-time applications. Limited bandwidth restricts data transmission, while low throughput contributes to network congestion and packet loss, especially in high-traffic environments.

3. **Energy Efficiency**: Inefficient energy use reduces device lifespan and increases maintenance costs. Poor energy management creates trade-offs between power savings and system responsiveness, which is critical for battery-powered IoT devices.

4. **Reliability and Data Management**: A lack of fault tolerance results in system outages and data loss during failures, while security vulnerabilities can degrade performance by exposing the system to disruptions. Limited on-device storage restricts local data processing, requiring efficient offloading strategies, and inefficient data handling slows retrieval, impacting data-driven applications.

5. **Interoperability and Integration**: Incompatibility between protocols disrupts communication and reduces efficiency. Poor integration with legacy systems causes synchronization issues and performance bottlenecks [@kakolu2023].

The limitations and widespread presence of IoT networks make them highly vulnerable to various attacks. This can result in data breaches and device hijacking, potentially leading to restrictions and missed opportunities for enhancing security [@alam2023].

### 2.2.5 Intrusion Detection Systems (IDS)

As the Internet of Things (IoT) grows, securing IoT
networks has become significantly more crucial. Intrusion detection
systems (IDSs) are vital for defending these networks against malicious
activity. The rapid adoption of IoT devices across sectors such as smart
homes, healthcare, and industrial control systems has created a pressing
need for robust intrusion detection systems (IDS) that can efficiently
identify diverse cyberattacks while minimizing false alarms. Varied uses
of IoT, each with distinct data types and particular attack techniques,
necessitate IDS frameworks that are adaptable and capable of delivering
complete defense against a broad spectrum of threats[@ahakonye2024] ,

- **IDS is defined as follows:** An assurance instrument designed to
  detect misconduct. Whichever way, the system monitors hosts and
  networks to determine actions that contravene protection policies that
  threaten the confidentiality, integrity, and availability of
  information systems [@huan2024]. Discriminates any atypical or
  damaging behavior from normal behavior.[@ahakonye2024] IDS operations. IDS
  operations can be divided into the **monitoring phase**, **analysis
  phase**, and **detection** and **alarm phase**. Figure 2.6:
  ![](media/media/image4.png){width="5.930119203849519in"
  height="2.8737685914260718in"}

Figure *‎*2:6 IDS operations. [@huan2024]

As illustrated in Figure 2.6, IDS operates through a three-phase model: monitoring, analysis, and detection/alarm. The monitoring phase involves continuous observation of network traffic and system activities. The analysis phase processes collected data to identify patterns and anomalies. The detection and alarm phase triggers alerts when security threats are identified. Understanding these operational phases is crucial for designing effective IDS solutions for IoT environments, where each phase must be optimized for resource efficiency and real-time performance.

Figure *‎*2:7 Classification of Intrusions, Intruders, and IDS Types in
IoT-based Security System.

Figure 2.7 provides a comprehensive taxonomy of intrusion types, intruder categories, and IDS classifications relevant to IoT security systems. This classification helps in understanding the diverse threat landscape facing IoT deployments and the corresponding detection approaches. This taxonomy is essential for developing targeted detection mechanisms that address specific attack categories and intruder behaviors in IoT contexts.

#### 2.2.5.1 Types of Intrusion Detection Systems (IDS)

An intrusion detection system (IDS) helps secure IoT systems by
identifying and alerting on harmful behavior. They are categorized by
installation location and the observed data type.

A.  **Host-Based Intrusion Detection System (HIDS):**

A HIDS is a system running on a single host or computer that acts as an
agent to monitor and analyze that device for intrusions [@rai2024]. It
monitors all activities on a single host to detect security policy
violations or suspicious behavior. A significant downside is that every
node requiring protection needs the software installed, which adds a
load and causes significant performance inefficiency [@huan2024]. It examines
audit logs from various sources (systems, applications, firewalls,
routers) to gain insight into system behavior and detect malicious
activity.

B.  **Network-Based Intrusion Detection System (NIDS):**

A NIDS is a device installed at a specific point in a network to monitor
and analyze all incoming and outgoing network traffic for signs of
attacks. It monitors the entire network environment, scanning all
packets, which involves handling a massive amount of data. To manage
this, networked sensors can be deployed to improve efficiency and
effectiveness. It analyzes audit logs from multiple hosts on the
network, as various events can lead to an intrusion, requiring each to
be thoroughly analyzed [@rai2024]. Figure 2.8 illustrates its architecture.
![](media/media/image5.jpg){width="6.134515529308836in"
height="3.3409241032370955in"}

Figure *‎*2:8 Network Intrusion Detection System (NIDS) [@stellarix2025]

As shown in Figure 2.8, a Network-based Intrusion Detection System monitors network traffic at strategic points such as gateways or switches. The architecture demonstrates the placement of sensors and the flow of network data through the detection system. For IoT environments, this architecture is particularly relevant as it allows monitoring without requiring installation on individual resource-constrained devices.

1.  **Comparison of HIDS versus NIDS:**

Figure *‎*2:9 structure comparisons between (HIDS) and (NIDS) [@telecomtrainer2025]

Figure 2.9 provides a visual comparison of the structural differences between Host-based and Network-based IDS architectures. The comparison highlights the deployment locations, monitoring scope, and architectural characteristics of each approach. This visualization is crucial for understanding the trade-offs between HIDS and NIDS when designing security solutions for IoT networks, where the choice between these approaches significantly impacts resource consumption, scalability, and detection coverage.

  -------------------------------------------------------------------------
      Criteria     HIDS (Host-based IDS) NIDS (Network-based   References
                                                IDS)         
  ---------------- --------------------- ------------------- --------------
  Monitoring Scope   Monitors a single   Monitors the entire [@ahakonye2024], [@rai2024]
                      device (files,       network traffic   
                     processes, system     between devices   
                           logs)                             

     Deployment          Installed           Deployed at     [@huan2024], [@rai2024]
      Location     individually on each   strategic network  
                        host device          points like     
                                             gateways or     
                                              switches       

  Detected Threats   Insider threats,     External threats,  [@ahakonye2024], [@huan2024]
                   privilege abuse, and   DoS attacks, port  
                   system file tampering      scanning       

     Visibility    Deep visibility into   Broad visibility   [@huan2024], [@rai2024]
                       local system      over communication  
                        activities         between devices   

   Performance &   Consumes host CPU and   Can be affected   [@huan2024], [@halbouni2022]
     Resources            memory         under high network  
                                               traffic       

   Encrypted Data       Can inspect          Limited in      [@huan2024], [@halbouni2022]
      Analysis      decrypted/processed  analyzing encrypted 
                       data locally            traffic       

  Attack Response     Can take direct      Typically, only       [@huan2024]
                   action, like stopping monitors, no active 
                         a process          intervention     

   Event Logging    Detailed logs: file  Logs traffic data:      [@cao2021]
                     changes, process      IPs, protocols,   
                    start, user access       packet size     

   Maintenance &   Needs manual updates  Centralized updates [@rai2024], [@halbouni2022]
      Updates         on each device         sufficient      

   Privacy Impact   Access to internal      No access to     [@huan2024], [@stellarix2025]
                      sensitive data     internal data; only 
                                           traffic visible   

    Scalability     Limited scalability    Highly scalable   [@ahakonye2024], [@halbouni2022]
                     due to per-device      across large     
                       installation           networks       

  IoT Suitability      Not ideal for       Better for IoT    [@ahakonye2024], [@stellarix2025]
                     low-resource IoT     since it doesn't   
                           nodes               require       
                                           installation on   
                                              endpoints      

     Preferred     Used in systems with     Effective for        [@huan2024]
    Environments      internal threat    large-scale network 
                         concerns            protection      

      Examples        OSSEC, Tripwire     Snort, Suricata,       [@cao2021]
                                                Zeek         

     Hybrid Use     Often used together  Combined with HIDS  [@ahakonye2024], [@huan2024]
                   with NIDS in layered   for full coverage  
                          defense                            
  -------------------------------------------------------------------------

  : Table *‎*2:2 Comparison of HIDS versus NIDS

The comparison between HIDS and NIDS reveals complementary strengths that make them suitable for different IoT security scenarios. HIDS provides deep visibility into individual device activities, making it effective for detecting insider threats and system-level attacks. However, its requirement for installation on each device makes it less scalable for large IoT deployments. NIDS, on the other hand, offers broad network visibility without requiring installation on endpoints, making it more suitable for resource-constrained IoT devices. As shown in Table 2.2, NIDS is better suited for IoT environments due to its scalability and ability to monitor network traffic without consuming device resources. However, NIDS has limitations in analyzing encrypted traffic and may miss device-specific attacks. The optimal approach for IoT security often involves a hybrid solution that combines both HIDS and NIDS capabilities, leveraging their complementary strengths to provide comprehensive protection across different layers of the IoT architecture.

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

Anomaly-based systems are used in IDS. A model of typical
behavior is developed in a training phase. The system monitors for
deviations from this model to raise an alarm. This allows it to capture
zero-day attacks since it doesn\'t rely on a signature database.
However, compared to signature-based systems, anomaly-based IDSs often
have a higher false-positive rate [@stellarix2025].

3\. Specification-based Intrusion Detection

Proposed by Ko et al. in 1997, this system defines normal
behavior based on security specifications and policies. Any operation
outside these is a security violation. A key challenge is developing a
formalism to capture valid operating sequences, which is costly and
hinders real-world applications. This type of IDS learns root
characteristics of attacks to detect known ones, while retaining the
ability to detect unknown attacks, similar-to anomaly-based systems.
Misuse-Based Intrusion Detection is a related technique that uses a
database of known signatures to identify well-known attacks. Still, it
suffers from high processing costs, many false alarms, and performance
degradation in memory-constrained networks, requiring constant database
updates [@tulkinbekov2025].

**4. Hybrid IDS:**

Incorporates two or more approaches towards intrusion detection systems.
In fact, hybrid identifiers comprise a host agent that shares combined
host and network data, thus providing a complete picture of the network
system. Compared to other IDS, hybrid IDs could be surprisingly more
effective. A good example of such is the introduction.

#### 2.2.5.3 Types of IDS Response Mechanisms

a)  Mechanism of response is the way through which any Intrusion
    Detection System (IDS) responds to an intruder. The response may
    either be active or passive. An active response mechanism would be
    an IDS that blocks intrusions or attacks instantly upon detection,
    without involving a security expert. It detects and handles attacks
    in real time. Some responses are mentioned under active response
    mechanisms:

• Generate intrusion detection report

• Initiate alert/alarm

• Have additional logging facilities for the network events

• Have a remote logging facility for events occurring remotely

• Form an Intrusion Prevention System for immediate prevention of any
suspected

attacks

• Have an activity logging backup

b)  The passive response of an intrusion detection system may be defined
    as a mechanism that monitors network traffic by exerting pressure on
    any network operations deemed suspicious or involved in out-of-order
    activity. It neither initiates a response nor enforces against an
    intrusion that has occurred within the network. The responses
    regarded as passive are as follows:

• Abrupt lockout of user accounts

• Suspension of processes on the target system

• Termination of user login and shutdown of the server

• Blocking the IPs of the users while turning off port services

• Creation and use of temporary shadow files

• Remote login to simulate unauthorized access

• Intimidation of the intruder.[@rai2024]

#### 2.2.5.4 Challenges in Intrusion Detection System Design

With the exponential increase in connected devices, IoT introduces unique security issues for previously developed IDS, presenting future research questions with many essential issues remaining unresolved [@ahakonye2024]. Key challenges include:

1. **Dataset and Data Quality Issues**: Most current IDS datasets (e.g., NSL-KDD, KDDCUP99) are obsolete and have class imbalance issues, making them poor reflections of modern IoT attacks and reducing model generalizability. Access to large, real-world IoT datasets is often restricted by copyright and privacy concerns, hindering research. Data collection faces challenges where data can be modified, lost, or hard to identify in large systems, with cloud providers lacking transparency and data format inconsistencies occurring during transfer.

2. **Resource Constraints and Computational Complexity**: Integrating machine learning models into IoT security systems is challenging, especially for resource-constrained devices with limited power and processing capabilities. Limited memory and battery life on IoT devices pose problems for running IDS and storing logs, potentially causing essential data to be overwritten. Limited resources can prevent real-time detection, creating a window for attackers to exploit vulnerabilities before a response is possible [@gyamfi2022].

3. **Detection Accuracy and False Positives**: While anomaly-based IDS can detect new attacks, they produce a high false positive rate, eroding trust in the system [@stellarix2025]. The effectiveness of an IDS largely depends on the quality of features extracted from network traffic, and there is a significant gap between the technical output of an IDS and the actionable intelligence a security supervisor needs.

4. **Device Heterogeneity and Protocol Challenges**: The vast diversity of IoT devices, platforms, and protocols makes developing a unified IDS framework complicated [@kakolu2023]. Many IoT protocols are still new and lack mature security features, complicating IDS integration. Network traffic varies across layers, requiring IDS to monitor both network and application layer data for comprehensive protection. Poorly configured devices, lack of timely firmware updates, and default passwords create significant security vulnerabilities.

5. **Scalability and Real-World Deployment**: High-volume traffic can overwhelm traditional IDS, leading to dropped packets and compromised security. The massive volume, variety, and velocity of data from IoT create scalability, processing, and management challenges. Many IDS models are evaluated in controlled environments with synthetic datasets, which does not validate their performance on real-world IoT networks [@ahakonye2024]. Efficient datasets and clear performance metrics are essential for evaluating and training effective IDS systems [@rai2024].

Given the numerous challenges facing traditional IDS approaches in IoT environments, modern technologies such as Artificial Intelligence, Blockchain, and Multi-access Edge Computing have emerged as promising solutions to enhance IDS capabilities. These technologies address key limitations including scalability, real-time processing, and resource constraints.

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

AIoT (Artificial Intelligence of Things) integrates machine learning and deep learning technologies with real-time IoT application requirements to address Quality of Service issues. These networks interconnect smart devices, sensors, and data storage with cloud and edge networks, where AI enhances traditional functions like data analysis and automation [@kasinathan2013].

**AI-Enabled IDS**

The integration of AI into Intrusion Detection Systems (IDS) is highly beneficial for IoT networks. AI models can learn and adapt to new threats, improving detection rates of unknown attacks and reducing false positives. AI algorithms can be designed for resource-constrained devices, enabling real-time data processing for quick threat mitigation. Furthermore, AI enables proactive threat prediction, automated responses, and comprehensive visibility for advanced pattern recognition [@gyamfi2022].

Figure *‎*2:10 The Relationship Between Artificial Intelligence, Machine Learning, and Deep Learning [@telecomtrainer2025]

**AI-based IDS Methodology**

Advanced AI-based IDS systems follow a three-stage methodology: (i) data processing, (ii) training, and (iii) testing. The dataset is processed through coding, normalization, and cleansing to remove missing data or duplicates, then split into an 80% training set and a 20% test set. Deep learning models take longer to train due to their complexity. Finally, the trained model is tested and evaluated on its ability to classify network traffic as either "normal" or "attack" [@kikissagbe2024].

**Comparison: Traditional vs. AI-powered IDS**

Traditional IDSs use signature-based and anomaly-based methods. Signature-based detection identifies known threats but not new ones, while anomaly-based detection produces high false-positive rates. These systems incur high computational costs and require frequent updates, making them challenging for resource-constrained IoT devices. In contrast, AI-powered IDS uses advanced algorithms to analyze large datasets, enabling better adaptation to new attacks and fewer false positives. They are more efficient in resource-constrained environments and can learn without manual intervention. Despite challenges like the need for large datasets and their "black box" nature, AI-powered systems are foundational to modern cybersecurity, enhancing threat detection and response [@gyamfi2022].

**Machine Learning Algorithms**

Machine learning algorithms are trained on large datasets to identify patterns indicating vulnerabilities or suspicious activities [@gyamfi2022]. Key ML algorithms for IoT IDS include: (1) **Decision Tree (DT)** - a supervised algorithm using tree-like decision models for classification, with advanced versions including Random Forest (RF) and XGBoost; (2) **K-Nearest Neighbor (KNN)** - classifies data based on similarity to classified instances, where the parameter 'k' is crucial for performance; (3) **Support Vector Machine (SVM)** - finds an optimal hyperplane to separate data points, using kernel functions for non-linear problems; (4) **K-Means** - an unsupervised clustering algorithm that groups similar data points into 'k' clusters based on distance to a central point (centroid); (5) **Artificial Neural Network (ANN)** - a supervised technique inspired by the human brain, using interconnected nodes (neurons) in layers, effective for non-linear modeling but time-consuming to train. **Ensemble Methods** combine multiple "weak" classifiers into a single, more robust "strong" classifier, often via a voting mechanism, to improve overall accuracy.

**Deep Learning Algorithms**

Deep learning (DL), a subset of machine learning, uses multiple hidden layers to extract features from deep networks. It outperforms traditional machine learning by generating its own model structures and autonomously learning crucial features from datasets. DL algorithms excel at analyzing complex data structures and detecting subtle variations in network traffic and device activity that traditional scanning techniques cannot detect, enabling the tracing of unknown security loopholes and zero-day vulnerabilities in AI-enabled IoT devices. Key DL algorithms for IoT IDS include: (1) **RNN (Recurrent Neural Networks)** - enhance feedforward networks to model sequence data, using current input and previous output for decision-making, applied in speech processing and activity recognition; (2) **Autoencoder (AE)** - an unsupervised DL method that learns optimal features by making output close to input, operating in a symmetric Encoder-Decoder fashion, with variants including Stacked AE, Sparse AE, and Variational AE; (3) **DNN (Deep Neural Network)** - a fundamental DL structure with input, output, and multiple hidden layers, designed to model complex nonlinear functions; (4) **DBN (Deep Belief Network)** - formed by stacking Restricted Boltzmann Machines (RBMs) with a soft-max classification layer, pretrained unsupervised and fine-tuned with supervised learning, suitable for feature extraction and classification in IDS; (5) **CNNs (Convolutional Neural Networks)** - ideal for array-organized data, consisting of convolutional and pooling layers for feature extraction, and fully connected layers for classification, employed in IDS for supervised feature extraction [@zarpelo2017]; (6) **SOMs (Self-Organizing Maps)** - unsupervised neural networks that transform high-dimensional data into lower-dimensional maps while preserving topological relationships, useful for visualization and clustering [@nakamoto2008].

Figure *‎*2:11 AI Techniques

**Challenges in AI-Based Security for IoT**

The rapid integration of AI into IoT security solutions introduces several key challenges: (1) **Security Threat Detection** - detecting threats in multi-domain IoT is challenging due to complex data structures; DL algorithms efficiently extract latent features and improve zero-day attack detection rates; (2) **Computational and Energy Constraints** - applying DL to IoT security faces challenges due to limited device power and CPU resources, necessitating fast, efficient computations and lightweight models, with solutions including offloading computation to cloud or edge platforms; (3) **Real-Time Processing** - time complexity is critical for IoT threat detection involving large volumes of streaming data; DL methods can overcome this using GPUs and technologies like Apache Spark and Hadoop for effective real-time processing; (4) **Edge Security Integration** - edge computing platforms enhance IoT device capabilities by enabling decentralized processing closer to data sources, supporting real-time threat detection and overcoming resource limitations by distributing processing across cloud and edge [@zarpelo2017].

#### 2.2.6.2 Blockchain Technology

**a. Blockchain Overview**

Blockchain is a secure, decentralized, and transparent digital ledger managed by participants without intermediaries, ensuring data integrity through mutual oversight. As shown in Figure 2.12, each block contains cryptographic information that makes data unalterable, fostering credible IoT connectivity [@hussain2025]. Its diverse applications in IoT have attracted significant interest from academia and industry for integration [@kumar2025].

**Blockchain Functionality:**

Blockchain operates through a consensus mechanism where transactions are validated by network participants and recorded in immutable blocks. Each block is cryptographically linked to the previous one, ensuring data integrity and preventing unauthorized modifications. This decentralized architecture, in which nodes collectively manage communication, validation, and consensus, eliminates single points of failure and significantly enhances system security, as illustrated in Figure 2.12.

![](media/media/image9.png){width="6.096527777777778in"
height="3.3555555555555556in"}

Figure *‎*2:12 An overview of blockchain workflow [@meerasha2025].

**Blockchain Evolution:**

Blockchain technology has evolved through five distinct stages: (1) Blockchain 1.0 (2009) introduced cryptocurrencies with PoW consensus; (2) Blockchain 2.0 (2013) added smart contracts enabling automated agreements; (3) Blockchain 3.0 (2015) introduced decentralized applications; (4) Blockchain 4.0 (2018) integrated off-chain computing and Industry 4.0 applications; (5) Blockchain 5.0 (2023) focuses on AI integration with on-chain AI execution and decentralized AI training. For IoT IDS applications, the most relevant developments include lightweight consensus mechanisms, permissioned blockchains, and integration with edge computing and AI technologies [@tulkinbekov2025], [@nakamoto2008].

**b. Blockchain Architecture and Consensus Mechanisms**

Blockchain architecture consists of five main layers: (1) **Application Layer** - handles user interfaces and smart contracts, which are self-executing programs that automate agreements and enable trustless transactions in IoT ecosystems; (2) **Consensus Layer** - manages block validation and network agreement through various consensus mechanisms; (3) **Network Layer** - maintains peer-to-peer communication between nodes; (4) **Data Layer** - stores immutable transaction records using distributed ledger technology and cryptographic hashing; (5) **Hardware Layer** - provides execution environments for smart contracts and blockchain operations. The consensus layer is particularly critical for IoT IDS, as it determines how security events are validated and recorded.

**Consensus Mechanisms for IoT IDS:**

For IoT environments, lightweight and efficient consensus mechanisms are essential due to resource constraints. The most relevant mechanisms for IoT IDS include:

1. **Proof of Stake (PoS)**: More eco-friendly than Proof of Work (PoW), PoS uses less energy by replacing miners with validators who stake their coins to participate in block creation. It offers faster transactions and lower power consumption, making it suitable for resource-constrained IoT deployments [@alam2023], [@ahakonye2024].

2. **Proof of Authority (PoA)**: This algorithm uses pre-selected validators with recognized identities on a permissioned blockchain, leveraging their reputation to validate transactions. It provides high throughput and faster confirmation, which is beneficial for enterprise IoT deployments and IDS applications [@alam2023], [@ahakonye2024].

3. **Practical Byzantine Fault Tolerance (PBFT)**: PBFT is designed to solve Byzantine fault tolerance in decentralized networks. It offers high throughput with low latency, making it appropriate for real-time IoT security applications that require immediate consensus on intrusion events [@ahakonye2024].

4. **Delegated Proof-of-Stake (DPoS)**: Similar to a representative democracy, DPoS allows token holders to vote for delegates who validate transactions. This elected framework is faster and more scalable, making it suitable for real-time IoT applications like smart cities [@ahakonye2024].

5. **Proof of Work (PoW)**: While energy-intensive, PoW is ideal for highly secure IoT systems, such as industrial control systems where maximum security is prioritized over energy efficiency [@alam2023], [@ahakonye2024].


**Blockchain Structure:**

Cryptography is the foundation of trust in blockchain, utilizing hashing, digital signatures, public-key cryptography, and zero-knowledge proofs. Cryptographic transactions are stored in a series of blocks. Every block in a blockchain, except for its first block (genesis block), uses the hash value of its parent block as a reference. The blockchain structure includes: (1) block header with version and validation rules, (2) hash address linking to the parent block, (3) timestamp recording the current time, (4) nonce used in hash calculations, and (5) Merkle tree providing a cryptographic summary of all transactions in the block. The Merkle tree uses SHA-256 to hash transaction data, ensuring data integrity and enabling efficient verification [@alam2023], [@huan2024].

![](media/media/image14.png){width="5.941666666666666in"
height="2.6in"}

Figure *‎*2:20 Blockchain structure [@cervantes2015]

**c. Blockchain Types**

Blockchain classification is based on the degree of accessibility and control. There are four main types: public, private, consortium, and hybrid blockchains. For IoT IDS applications, private and consortium blockchains are generally more suitable than public blockchains due to their better performance, privacy, and lower resource requirements while maintaining security benefits [@hussain2025], [@huan2024].

![Figure *‎*2:21 Types of blockchain
[@huan2024]](media/media/image15.png){width="4.598737970253718in"
height="2.328683289588801in"})

**Key Characteristics:**

- **Public Blockchains**: Permissionless networks open to all participants, offering high decentralization but lower throughput and higher energy consumption. Examples include Bitcoin and Ethereum. Less suitable for IoT IDS due to performance constraints.

- **Private Blockchains**: Permissioned networks controlled by a single organization, offering better performance, privacy, and faster transactions. Examples include Hyperledger and Multichain. More suitable for enterprise IoT IDS deployments.

- **Consortium Blockchains**: Managed by a group of organizations, positioned between public and private blockchains. Offers higher throughput than public chains while maintaining some decentralization. Examples include Hyperledger Fabric, Corda, and Quorum. Ideal for multi-organization IoT security scenarios.

- **Hybrid Blockchains**: Combine characteristics of both private and public blockchains, allowing selective transparency and optimized resource consumption. Suitable for IoT deployments requiring both privacy and auditability.

| Type | Access Control | Performance | Decentralization | Best For IoT IDS |
|:-----|:---------------|:------------|:-----------------|:-----------------|
| **Public** | Open to all | Low throughput | High | No (resource-intensive) |
| **Private** | Single organization | High performance | Low | Yes (enterprise deployments) |
| **Consortium** | Group of organizations | High throughput | Medium | Yes (multi-organization) |
| **Hybrid** | Selective | Optimized | Variable | Yes (flexible requirements) |

: Table *‎*2:5 Blockchain types comparison [@hussain2025], [@huan2024]

**d. Characteristics of Blockchain**

Blockchain provides a secure, decentralized, and open ledger of all transactions. Key characteristics relevant to IoT IDS include: **Immutable** - records cannot be altered once added, ensuring data integrity; **Distributed** - enables peer-to-peer asset transfers without central authority; **Decentralized** - managed by a network of computers with consensus protocols; **Security** - based on cryptography and distributed consensus algorithms; **Trust** - verified and secured by network consensus, making tampering almost impossible; **Privacy** - enabled by cryptographic hashing and zero-knowledge proofs [@cervantes2015].

**e. Roles and Advantages of Blockchain in IoT IDS**

Blockchain provides a framework for securely integrating IoT devices and enhancing IDS capabilities through several key functions and advantages:

- **Tamper-proof Logging**: Blockchain serves as a secure, verified collection of transaction blocks stored in a distributed ledger, ensuring that intrusion alerts and security events cannot be altered post-facto. The immutable ledger captures IoT data in a traceable format, guaranteeing data integrity [@gyamfi2022], [@hussain2025].

- **Decentralized Trust**: Blockchain ledgers enable secure communication and consensus on threat events without requiring a central authority. The consensus mechanism enables agreement among nodes on the ledger's state via protocols such as Proof of Work or Proof of Stake [@gyamfi2022].

- **Device Identification and Authentication**: All IoT devices and blockchain blocks are uniquely identified by cryptographic hashes, enabling secure operations and authentication across a distributed database. This distributed identification manages IoT device identities on a decentralized platform, providing secure authentication and preventing identity theft [@ahakonye2024], [@tulkinbekov2025].

- **Data Integrity and Transparency**: Data collected by blockchain nodes is validated by consensus mechanisms before being recorded, ensuring that only verified blocks are added to the chain. The un-editable ledger allows all activities to be viewed, building trust among stakeholders and preventing data manipulation without consent from all participating parties [@ahakonye2024], [@tulkinbekov2025].

- **Decentralized Framework**: Integrating IoT and blockchain creates a decentralized framework that reduces the risk of a single point of failure, distributes processing tasks, and shows improved performance in latency and resource consumption. IoT devices can interact autonomously within a fully decentralized architecture, enabling real-time security monitoring and response without central coordination [@tulkinbekov2025].

**F. Blockchain-IoT Integration Security Challenges**

Despite its benefits, integrating blockchain with IoT presents serious
security challenges:

Sybil attacks: Malicious entities create numerous fake identities to
overload system resources and disrupt consensus mechanisms, potentially
allowing them to control network activity.

- Data breaches on IoT devices: Weak authentication on IoT devices makes
  them vulnerable to malware, leading to data loss, manipulation, or
  theft, and threatening the entire network\'s integrity.

- Weaknesses in consensus mechanisms: Consensus methods can have
  vulnerabilities. For example, Proof-of-Work systems are susceptible to
  51% attacks, in which a single entity could manipulate the blockchain,
  enabling double-spending and other illicit activities.[@rai2024].

**e. Applications of Blockchain in IoT Security**

Blockchain technology enhances IoT security by providing a secure, tamper-proof ledger for security events and device interactions. Key applications relevant to IDS include:

- **Secure Device Management**: Blockchain can secure access to smart devices and manage device identities, enabling secure authentication and preventing unauthorized access. This is fundamental for IoT IDS as it ensures that only legitimate devices participate in the security monitoring network [@ahakonye2024].

- **Security Event Logging**: Blockchain provides immutable storage for intrusion alerts, security events, and audit trails. This enables forensic analysis and ensures that security logs cannot be tampered with, which is critical for IoT IDS operations [@gyamfi2022], [@hussain2025].

- **Smart Contracts for Automated Response**: Smart contracts can automatically enforce security policies and trigger responses to detected threats, enabling automated incident response without requiring manual intervention. This is particularly valuable for real-time IoT security scenarios [@ahakonye2024].

- **Distributed Threat Intelligence**: Blockchain enables secure sharing of threat intelligence across IoT networks while maintaining privacy and integrity, allowing multiple organizations to benefit from collective security knowledge without compromising sensitive data [@gyamfi2022].

#### 2.2.6.3 Multi-Access Edge Computing (MEC)

Multi-Access Edge Computing (MEC) is a telecom architecture that pushes cloud-like services to the edge of the network, bringing computation, storage, and intelligence closer to devices to reduce latency and boost application performance. MEC merges fog computing, micro data centers (µDCs), and centralized cloud resources into a unified framework, addressing the limitations of traditional cloud models in delivering immediate decision-making required by technologies such as autonomous vehicles, industrial automation, AR/VR, and smart cities.

**Evolution of Multi-Access Edge Computing**

![Figure *‎*2:25 Evolution of Multi-access Edge Computing](media/media/image19.png){alt="Evolution of Multi-access Edge Computing"
width="6.102083333333334in" height="1.4166666666666667in"}

MEC has evolved through three key stages: (1) **2010s** - companies introduced cloud computing and micro data centers during the cloud-based applications boom, renting computing resources and storage via clouds; (2) **Early 2020s** - edge computing emerged due to escalating data volumes from IoT devices and sensors, conducting computation closer to data generation sources; (3) **Present** - multi-access edge computing was introduced, with edge servers installed on the network itself to meet mobile devices' demand for high computation resources and low latency.

**MEC Architecture**

MEC architecture consists of five main layers: (1) **Sensor Devices** - gather data (temperature, motion, video, audio) with limited processing capabilities, depending on gateways for connectivity; (2) **Gateways (Type A)** - serve as links between devices and networks, providing initial processing, compression, and filtering to reduce unnecessary data transfer; (3) **Fog Computing Layer** - sits close to devices, offering super-low latency processing (<10 ms) and supporting real-time control and decision-making; (4) **Edge Cloud / µDC (Micro Data Centers)** - delivers more computing power than fog nodes, positioned at telecom edge sites for regional processing, enabling real-time analytics, AI model execution, and orchestration, vital for 5G capabilities like URLLC and network slicing; (5) **Centralized Cloud Data Center** - manages non-time-sensitive tasks, provides large-scale AI training, big data analytics, and long-term storage, ensuring data synchronization across networks.

**Multi-access Edge Computing Framework**

![Figure *‎*2:26 Multi-access Edge Computing Framework](media/media/image20.png){alt="Multi-access Edge Computing Framework"
width="4.222430008748907in" height="4.114583333333333in"}

The MEC framework divides into three levels: (1) **System Level** - handles MEC Application Instantiation requests and examines application requirements; (2) **Host Level** - provides computational resources and executes edge applications closer to end-users or devices, reducing network congestion; (3) **Network Level** - refers to the underlying infrastructure enabling communication and connectivity between MEC hosts, devices, and the core network.

**Benefits of MEC**

MEC provides several key benefits: (1) **Ultra-Low Latency** - almost instant responses; (2) **Efficient Bandwidth Use** - filters data locally before transmission to the cloud; (3) **Enhanced Security** - keeps sensitive data at the edge when needed; (4) **Scalability** - can support billions of IoT devices worldwide; (5) **Resilience** - local fog processing ensures continuity even with weak cloud connections; (6) **Context Awareness** - processes data with location-specific intelligence.

**Real-World Use Cases**

Key MEC applications include: (1) **Smart Cities** - sensors collect traffic and environmental data, gateways filter and provide immediate traffic adjustments, edge clouds analyze city-wide data for planning and resource allocation; (2) **Autonomous Vehicles** - vehicles generate enormous sensor data, fog computing ensures real-time navigation decisions, edge clouds help with fleet optimization and safety management; (3) **Industrial IoT (IIoT)** - machines with IoT sensors provide health-related data, gateways process metrics like vibration and temperature, edge cloud supports predictive maintenance and automation; (4) **Healthcare** - wearable tech monitors patients' vital signs, fog nodes initiate local alerts for anomalies, edge cloud supports real-time diagnostics while centralized cloud stores medical records.

**Challenges in MEC Implementation**

MEC deployment faces several challenges: (1) **High Infrastructure Costs** - requires investment in gateways, edge sites, and micro data centers; (2) **Standardization Gaps** - lack of interoperability among different vendors; (3) **Security Concerns** - multiple endpoints can become targets for attacks; (4) **Management Complexity** - orchestrating across distributed layers can be challenging. Telecom operators and standards groups like ETSI and 3GPP are tackling these challenges, while cloud providers integrate AI-driven orchestration platforms to make MEC operations smoother [@stellarix2025], [@telecomtrainer2025].

## 2.3 Related Work and Previous Studies

Recent years have witnessed a surge in research on securing the Internet of Things (IoT) through intrusion detection systems (IDS), artificial intelligence (AI), blockchain and multi‑access edge computing (MEC). This section synthesizes the state of the art by critically analysing representative contributions, identifying their strengths and shortcomings, and drawing out research gaps relevant to the present project.

### 2.3.1 Previous IDS Approaches for IoT

Early IDS designs for IoT adapted techniques from conventional networks. Signature‑based IDS detect matches against known attack patterns. In resource‑constrained IoT devices, maintaining large signature databases is impractical; these systems require frequent updates and cannot detect zero‑day attacks [@gyamfi2022]. Kasinathan et al. applied an open‑source NIDS (Suricata) to 6LoWPAN networks; while their framework detected denial‑of‑service (DoS) patterns, it assumed general‑purpose hardware and did not quantify overhead on IoT nodes [@kasinathan2013].

Anomaly‑based IDS model normal behaviour and flag deviations. They are more flexible and lightweight but suffer from false positives when training data fail to cover all normal and malicious behaviours [@gyamfi2022]. Hierarchical anomaly‑detection frameworks for smart‑home IoT improve detection but seldom report false‑alarm rates and often depend on powerful gateways [@gyamfi2022]. Specification‑based IDS rely on hand‑crafted protocol rules; they efficiently detect specific attacks such as RPL protocol violations but are labour‑intensive to maintain and blind to unknown threats [@gyamfi2022].

Hybrid IDS combine signature and anomaly techniques. Sequence‑based hybrids apply detectors in series, while parallel hybrids run multiple detectors concurrently [@gyamfi2022]. Such designs detect both known and unknown attacks but require more memory, computation and energy than stand‑alone methods. Studies using Watchdog‑reputation schemes or CoAP‑based hybrids report improved accuracy but note high false‑positive rates, increased energy consumption and latency [@gyamfi2022]. Host‑based IDS monitor system calls and logs on each device, whereas Network‑based IDS inspect traffic flows across a subnet; host‑based systems are lightweight but cannot observe network‑wide threats, while network‑based systems offer broader coverage at the cost of more data and computational requirements [@gyamfi2022].

Overall, conventional IDS categories exhibit trade‑offs: signature‑based approaches achieve low false positives but cannot detect new attacks, anomaly‑based approaches generalise to novel threats but generate high false positives, specification‑based methods cover narrow threat scopes, and hybrid approaches offer balanced detection at the expense of increased resource consumption.

### 2.3.2 AI/ML‑based IDS Solutions

Machine learning has emerged as a key enabler for IoT security. Traditional IDS struggle with heterogeneous traffic patterns and large data volumes [@kikissagbe2024]. Supervised learning algorithms—such as support vector machines (SVMs), decision trees and k‑nearest neighbours (KNN)—deliver high accuracy but require labelled datasets and are sensitive to parameter tuning; SVMs exhibit high computational cost, decision trees are prone to overfitting, and KNN incurs high memory and processing time on large datasets [@kikissagbe2024]. Unsupervised and semi‑supervised techniques, including clustering and one‑class classifiers, alleviate the need for labels but may misclassify complex IoT traffic. Deep learning models, especially convolutional and recurrent neural networks (CNNs/RNNs), can automatically learn hierarchical features; however, they demand large training datasets, long training time and careful regularisation [@kikissagbe2024]. Autoencoders and generative adversarial networks (GANs) are promising for anomaly detection and synthetic data generation but risk losing important information or encountering training instability [@kikissagbe2024]. Attention mechanisms and optimisation techniques such as particle swarm optimisation (PSO) have been used to enhance feature weighting and hyper‑parameter tuning.

Recent reviews emphasise the importance of energy efficiency, processing time, scalability and adaptability to diverse IoT attack types when evaluating AI‑based IDS [@kikissagbe2024]. Edge/real‑time deployment remains a challenge; continuous innovation in model compression, federated learning and explainability is required to address resource constraints and trustworthiness [@kikissagbe2024]. Moreover, widely used IDS datasets (NSL‑KDD, UNSW‑NB15, CIC‑IDS, BoT‑IoT, Edge‑IIoTSet, SWaT) often contain imbalanced classes and do not reflect the heterogeneity of emerging IoT protocols, leading to generalisation issues.

### 2.3.3 Blockchain‑based Security Solutions for IoT

Blockchain provides an immutable, decentralised ledger that can store security alerts and provenance data. Nakamoto's original design records transactions in a chain of proof‑of‑work blocks, making the history tamper‑evident and eliminating the need for a trusted third party [@nakamoto2008]. When applied to IDS, blockchain ensures that intrusion alerts cannot be altered post‑facto and that participating nodes can reach consensus on threat events. Gyamfi and Jurcut note that IoT devices lack the capacity to maintain full ledgers, making lightweight and off‑chain integration essential [@gyamfi2022].

Researchers have begun coupling IDS with blockchain to address trust and integrity issues. Quantum‑Aware Secure Blockchain IDS (QASB‑IDS) introduces a consortium blockchain with post‑quantum signatures and quantum key distribution to store intrusion alerts and model updates. The framework employs a lightweight CNN–LSTM classifier and demonstrates improved detection accuracy, low false alarms and resilience against classical and quantum adversaries [@hussain2025]. Blockchain‑Enabled IDS (BCE‑IoT) integrates blockchain with explainable AI; it uses Shapley additive explanations (SHAP) to interpret machine‑learning decisions and records alerts via a consensus protocol. BCE‑IoT defends against DoS, scanning and injection attacks and achieves high detection precision on the NF‑ToN‑IoT‑V2 dataset [@kumar2025]. Enhanced ECaps‑Net combines an enhanced capsule network with blockchain‑based cryptography for secure data transmission at the edge; after classifying traffic, normal data are stored in blocks hashed via Merkle–Damgård, achieving ~98.9 % accuracy on KDD‑Cup‑99 and UNSW‑NB15 datasets [@meerasha2025]. Other works employ blockchain to anchor workload provenance and anomaly logs; Samriya et al. argue that existing datasets separately address intrusion detection or workload management and do not capture blockchain‑anchored fog‑side signals [@samriya2025]. Although blockchain ensures tamper‑proof recording, it introduces latency and energy overhead; efficient consensus algorithms and lightweight cryptography are critical for IoT settings.

### 2.3.4 MEC‑based IDS Approaches

MEC shifts computation and storage from IoT devices to nearby edge servers, reducing latency and energy consumption. Offloading IDS tasks to MEC addresses the resource limitations of IoT devices [@gyamfi2022]. Gyamfi and Jurcut emphasise that MEC enables real‑time intrusion detection with high quality of service and privacy by localising data processing [@gyamfi2022]. Key advantages include security context awareness (edge servers can disseminate real‑time alerts), energy saving, improved privacy (data remain local) and optimal resource allocation [@gyamfi2022]. MEC‑based IDS implementations leverage network functions virtualisation (NFV), software‑defined networking (SDN) and information‑centric networking to instantiate lightweight IDS on virtual machines [@gyamfi2022].

Despite these benefits, MEC‑based IDS face challenges. The heterogeneity of IoT protocols and dynamic edge environments complicates resource management. Hybrid IDS models are resource intensive and may still overwhelm MEC servers [@gyamfi2022]. Samriya et al. highlight the lack of datasets that jointly capture fog‑side workloads and blockchain‑anchored provenance [@samriya2025]. Recent trends emphasise parallel processing and edge‑cloud collaboration to achieve real‑time detection and responsive mitigation [@kikissagbe2024]. Moreover, there is limited research on integrating MEC‑offloaded IDS with blockchain and AI to provide end‑to‑end secure and auditable IoT monitoring.

### 2.3.5 Comparative Analysis of Previous Studies

The following table summarises representative studies across signature‑based, anomaly‑based, hybrid, AI‑enhanced and blockchain/MEC‑enabled IDS. Key findings and limitations are abstracted from the cited works.

| Study (Authors & Year) | Approach & Methodology | Datasets/Platforms | Key Findings | Limitations |
|:----------------------|:----------------------|:------------------|:-------------|:------------|
| Kasinathan et al., 2013 [@kasinathan2013] | Signature‑based IDS using Suricata to detect DoS in 6LoWPAN networks; classical pattern matching. | Simulated 6LoWPAN; unspecified dataset. | Successfully identified DoS patterns; highlighted feasibility of adapting existing NIDS to IoT. | Assumed general‑purpose hardware; no evaluation of resource overhead; cannot detect new attacks. |
| Gyamfi & Jurcut, 2022 [@gyamfi2022] | Comprehensive review and taxonomy of NIDS for IoT; categorised signature, anomaly, specification and hybrid approaches; discussed MEC offloading. | Survey; analysed NSL‑KDD, UNSW‑NB15, CIC‑IDS and other datasets. | Provided taxonomy and comparative analysis; argued that MEC can relieve IoT resource constraints and enable distributed IDS. | Highlighted high false positives in anomaly‑based systems; noted lack of datasets integrating workload and blockchain signals; no implementation or new algorithm. |
| Cervantes et al., 2015 [@cervantes2015] | Hybrid IDS combining Watchdog, reputation and trust mechanisms to detect sinkhole attacks; sequence‑based hybrid detection. | Simulations of wireless sensor networks (6LoWPAN). | Detected sinkhole attacks with higher detection rate than standalone methods. | Increased energy consumption; high false‑positive rate; limited to sinkhole attacks; not tested on real IoT devices. |
| Samriya et al., 2025 [@samriya2025] | Blockchain‑enabled workload analysis in fog computing; uses AI‑based IDS for IIoT and logs security events on blockchain. | Combined UNSW‑NB15 and Edge‑IIoTSet for intrusion detection; used Google/Alibaba trace data for workload; fog simulator. | Highlighted that existing datasets treat intrusion and workload separately; proposed integration of blockchain anchoring; emphasised need for privacy and workload provenance. | Did not provide end‑to‑end dataset capturing both intrusion and workload features; evaluation limited to simulation; no public dataset released. |
| Kumar et al., 2025 [@kumar2025] | Blockchain‑enabled IDS (BCE‑IoT) using explainable AI; leverages SHAP values for interpretability; integrates blockchain consensus and federated training. | NF‑ToN‑IoT‑V2 dataset; uses local training and Shapley explanations. | Achieved high detection accuracy against DDoS, scanning and injection attacks; provided transparency via SHAP; improved trust in IDS decisions. | Blockchain integration introduces latency; reliance on a single dataset; evaluation in simulated environment; computational overhead not quantified. |
| Meerasha et al., 2025 [@meerasha2025] | Enhanced Capsule Network (ECaps‑Net) combined with blockchain cryptographic framework; uses squeeze‑and‑excitation blocks to improve feature learning; hashes normal data into Merkle–Damgård blocks. | KDD‑Cup‑99 and UNSW‑NB15 datasets. | Reported accuracies of 98.90 % (KDD‑Cup‑99) and 98.78 % (UNSW‑NB15); ensured data integrity via blockchain; protected cloud and edge devices from tampering. | Focused on offline classification; did not analyse blockchain latency; training cost of capsule networks high; limited to two legacy datasets. |
| Hussain et al., 2025 [@hussain2025] | Quantum‑aware secure blockchain IDS (QASB‑IDS) with a hierarchical consortium blockchain; uses CNN–LSTM classifier and lattice‑based post‑quantum signatures; integrates quantum key distribution (QKD). | Edge‑IIoTSet, SWaT, XIIoTID datasets. | Achieved improved detection accuracy and low false alarms; provided resilience against quantum and classical adversaries; anchored model updates on blockchain. | Complexity of post‑quantum cryptography; overhead of QKD; early research—no large‑scale deployment results. |

### 2.3.6 Research Gaps and Limitations

The literature demonstrates significant progress, yet several unresolved issues motivate the present work:

**Dataset completeness and realism.** Most studies train models on legacy datasets (NSL‑KDD, KDD‑Cup‑99, UNSW‑NB15) that lack modern IoT protocols and multi‑modal data. Samriya et al. note that available datasets separately address intrusion detection or workload management and do not jointly capture fog‑side execution and blockchain‑anchored provenance [@samriya2025]. Real‑world, heterogeneous IoT traffic with updated attack vectors (e.g., lateral movement, AI‑generated malware) is needed to avoid overfitting and to evaluate generalisation.

**False positives and computational overhead.** Anomaly‑based and hybrid IDS generate high false‑positive and false‑negative rates due to insufficient training data and imbalance [@gyamfi2022]. AI models such as SVMs, DNNs and GANs require significant computing power and memory [@kikissagbe2024]; even MEC servers may struggle to host complex models. Hybrid systems often consume more energy than IoT devices can supply [@gyamfi2022].

**Edge/MEC integration challenges.** While MEC offers low latency and energy savings [@gyamfi2022], heterogeneous network conditions and dynamic resource allocation complicate deployment. MEC‑based IDS must adapt to varying workloads and support scalable virtual network functions. There is limited work on combining MEC offloading with blockchain and AI to provide end‑to‑end secure and auditable IoT monitoring.

**Blockchain overhead and scalability.** Blockchain ensures tamper‑proof logging but introduces transaction latency and energy consumption. Lightweight consensus protocols and off‑chain storage are required. Many works evaluate blockchain integration in simulation; few measure the impact on response time and throughput in real deployments.

**Interpretability and privacy.** Explainability is crucial for operators to trust IDS decisions. Solutions like SHAP and attention mechanisms have been introduced [@kumar2025], but they increase computational cost. Protecting sensitive IoT data while sharing threat intelligence via blockchain remains an open problem.

**Post‑quantum resilience.** Future quantum computers threaten conventional cryptographic primitives. QASB‑IDS demonstrates the potential of post‑quantum signatures and QKD [@hussain2025], but such mechanisms are complex and not yet widely adopted. Research must explore lightweight, quantum‑resilient security for IoT.

In summary, existing IDS solutions for IoT either sacrifice detection coverage for resource efficiency, rely on outdated datasets or lack mechanisms for trusted event logging and explainability. The integration of AI, MEC and blockchain remains fragmented. These gaps motivate a unified approach that leverages hybrid deep learning, optimised edge deployment and tamper‑resistant logging to provide real‑time, interpretable and scalable intrusion detection for the IoT.

## 2.4 Summary and Research Contribution

This chapter has provided a comprehensive background on IoT security challenges, intrusion detection systems, and modern technologies that can enhance IDS capabilities. The literature review has identified critical research gaps and limitations in existing approaches.

### 2.4.1 How This Literature Review Supports the Current Research

The literature review establishes the foundation for the current research by:

- **Identifying Key Challenges:** The review clearly articulates the unique challenges facing IDS in IoT environments, including resource constraints, device heterogeneity, and evolving attack patterns.

- **Evaluating Existing Solutions:** Critical analysis of previous approaches reveals their strengths and limitations, providing guidance for developing improved solutions.

- **Technology Assessment:** Comprehensive review of AI/ML, blockchain, and MEC technologies identifies their potential contributions and limitations when applied to IoT IDS.

- **Gap Identification:** The systematic identification of research gaps provides clear motivation and direction for the current work.

### 2.4.2 Research Gaps Addressed by This Work

This research addresses the identified gaps through:

- **Hybrid Framework Development:** Development of an integrated framework that effectively combines AI/ML techniques with edge computing capabilities, optimized for IoT environments.

- **Adaptive Learning Mechanisms:** Implementation of adaptive learning approaches that can continuously improve detection capabilities based on new attack patterns and network behaviors.

- **Resource-Efficient Design:** Focus on developing lightweight yet effective detection mechanisms suitable for resource-constrained IoT devices.

- **Comprehensive Evaluation:** Rigorous evaluation using standardized datasets and metrics, with testing across diverse IoT scenarios and attack types.

- **Practical Deployment Considerations:** Design considerations that address real-world deployment challenges including scalability, false positive management, and protocol awareness.

### 2.4.3 Methodology Overview

The following chapters will present the detailed methodology for developing and evaluating the proposed IDS solution. The methodology encompasses:

- **System Architecture:** Design of a hybrid IDS architecture that integrates AI/ML capabilities with edge computing infrastructure.

- **Detection Algorithms:** Development and optimization of machine learning and deep learning models specifically tailored for IoT intrusion detection.

- **Implementation Framework:** Practical implementation approach considering resource constraints, scalability requirements, and real-world deployment scenarios.

- **Evaluation Methodology:** Comprehensive evaluation framework including dataset selection, performance metrics, and experimental design.

- **Results and Analysis:** Detailed presentation and analysis of experimental results, demonstrating the effectiveness of the proposed approach compared to existing solutions.

The methodology builds upon the foundations established in this literature review, addressing the identified research gaps while leveraging the strengths of existing approaches.

[@hussain2021] M. Hussain and M. Saqib, "Internet of Things: Architecture,
Applications and Challenges," *Int J Comput Appl*, vol. 174, no. 29, pp.
975--8887, 2021.

[@iotdevices2024] "IoT Devices Surge 13% to 18.8B Globally in 2024." Accessed: Dec.
07, 2025. \[Online\]. Available:
https://corgrid.io/news/number-of-connected-iot-devices-growing-13-to-18-8-billion-globally/

[@sasi2024] T. Sasi, A. H. Lashkari, R. Lu, P. Xiong, and S. Iqbal, "A
comprehensive survey on IoT attacks: Taxonomy, detection mechanisms and
challenges," *Journal of Information and Intelligence*, vol. 2, no. 6,
pp. 455--513, Nov. 2024, doi: 10.1016/J.JIIXD.2023.12.001.

[@wu2020] H. Wu, H. Han, X. Wang, and S. Sun, "Research on Artificial
Intelligence Enhancing Internet of Things Security: A Survey," *IEEE
Access*, vol. 8, pp. 153826--153848, 2020, doi:
10.1109/ACCESS.2020.3018170.

[@enrique2023] O. Enrique, L. Castro, X. Deng, and J. H. Park, "Comprehensive
Survey on AI-Based Technologies for Enhancing IoT Privacy and Security:
Trends, Challenges, and Solutions," *Human-centric Computing and
Information Sciences*, vol. 13, p. 39, 2023, doi:
10.22967/HCIS.2023.13.039.

[@burhan2018] M. Burhan, R. Asif Rehman, B. Khan, and B.-S. Kim, "IoT Elements,
Layered Architectures and Security Issues: A Comprehensive Survey", doi:
10.3390/s18092796.

[@samson2024] A. Samson, "Exploring security, performance and privacy in the
internet of things: A comprehensive survey," *GSC Advanced Research and
Reviews*, vol. 21, no. 1, pp. 280--319, Oct. 2024, doi:
10.30574/GSCARR.2024.21.1.0388.

[@gerodimos2023] A. Gerodimos, L. Maglaras, M. A. Ferrag, N. Ayres, and I.
Kantzavelou, "IoT: Communication protocols and security threats,"
*Internet of Things and Cyber-Physical Systems*, vol. 3, pp. 1--13, Jan.
2023, doi: 10.1016/J.IOTCPS.2022.12.003.

[@technology2025] "(PDF) Advanced IoT Technology and Protocols: Review and Future
Perspectives." Accessed: Dec. 07, 2025. \[Online\]. Available:
https://www.researchgate.net/publication/380270013_Advanced_IoT_Technology_and_Protocols_Review_and_Future_Perspectives

[@protocols2025] "5 things to know about IoT protocols." Accessed: Dec. 07, 2025.
\[Online\]. Available: https://iot-analytics.com/iot-protocols/

[@miska2024] B. Miska, "A Brief Study on Evolution of IoT Protocols and
Applications," *Ci-STEM Journal of Digital Technologies and Expert
Systems*, vol. 1, no. 2, pp. 58--66, 2024, doi:
10.55306/CJDTES.2024.1201.

[@khraisat2021] A. Khraisat and A. Alazab, "A critical review of intrusion
detection systems in the internet of things: techniques, deployment
strategy, validation strategy, attacks, public datasets and challenges,"
*Cybersecurity*, vol. 4, no. 1, Dec. 2021, doi:
10.1186/s42400-021-00077-7.

[@daniya2024] T. Daniya, M. Geetha, V. Sarveshwaran, and C. M. Babu, "Learning
Approaches for Security and Privacy in Internet of Things," *Internet of
Things*, vol. Part F1851, pp. 63--74, 2024, doi:
10.1007/978-3-031-09955-7_4.

[@lu2023] Y. Lu, "Security and Privacy of Internet of Things: A Review of
Challenges and Solutions," *Journal of Cyber Security and Mobility*,
vol. 12, no. 6, pp. 813--844, 2023, doi: 10.13052/JCSM2245-1439.1261.

[@rahman2025] M. M. Rahman, S. Al Shakil, and M. R. Mustakim, "A survey on
intrusion detection system in IoT networks," Dec. 01, 2025, *KeAi
Communications Co.* doi: 10.1016/j.csa.2024.100082.

[@azam2023] Z. Azam, M. M. Islam, and M. N. Huda, "Comparative Analysis of
Intrusion Detection Systems and Machine Learning-Based Model Analysis
Through Decision Tree," *IEEE Access*, vol. 11, pp. 80348--80391, 2023,
doi: 10.1109/ACCESS.2023.3296444.

[@thakkar2022] A. Thakkar and R. Lohiya, "A survey on intrusion detection
system: feature selection, model, performance measures, application
perspective, challenges, and future research directions," *Artif Intell
Rev*, vol. 55, no. 1, pp. 453--563, Jan. 2022, doi:
10.1007/s10462-021-10037-9.

[@anitha2013] M. Anitha and M. Anusha, "INVESTIGATION ON INTRUSION DETECTION
SYSTEMS IN IOT," *EPRA International Journal of Multidisciplinary
Research (IJMR)-Peer Reviewed Journal*, doi: 10.36713/epra2013.

[@hdidou2024] R. Hdidou and M. El Alami, "INTRUSION DETECTION SYSTEMS IN
INTERNET OF THINGS: A RECENT STATE OF THE ART," *J Theor Appl Inf
Technol*, vol. 15, no. 1, 2024, \[Online\]. Available: www.jatit.org

[@zarpelo2017] B. B. Zarpelão, R. S. Miani, C. T. Kawakani, and S. C. de
Alvarenga, "A survey of intrusion detection in Internet of Things," Apr.
15, 2017, *Academic Press*. doi: 10.1016/j.jnca.2017.02.009.

[@elrawy2018] M. F. Elrawy, A. I. Awad, and H. F. A. Hamed, "Intrusion
detection systems for IoT-based smart environments: a survey," Dec. 01,
2018, *Springer Verlag*. doi: 10.1186/s13677-018-0123-6.

[@kakolu2023] Sridevi Kakolu, Muhammad Ashraf Faheem, and Muhammad Aslam,
"AI-enabled intrusion detection systems in IoT networks: Advancing
defense mechanisms for resource-constrained devices," *International
Journal of Science and Research Archive*, vol. 9, no. 1, pp. 752--769,
Jun. 2023, doi: 10.30574/ijsra.2023.9.1.0316.

[@aiot2024] "Artificial Intelligence of Things (AIoT)."

[@ahmad2021] Z. Ahmad, A. Shahid Khan, C. Wai Shiang, J. Abdullah, and F.
Ahmad, "Network intrusion detection system: A systematic study of
machine learning and deep learning approaches," *Transactions on
Emerging Telecommunications Technologies*, vol. 32, no. 1, Jan. 2021,
doi: 10.1002/ett.4150.

[@bensaoud2025] A. Bensaoud and J. Kalita, "Optimized detection of cyber-attacks
on IoT networks via hybrid deep learning models," Feb. 2025, doi:
10.1016/j.adhoc.2025.103770.

[@almarri2024] S. Almarri and A. Aljughaiman, "Blockchain Technology for IoT
Security and Trust: A Comprehensive SLR," Dec. 01, 2024,
*Multidisciplinary Digital Publishing Institute (MDPI)*. doi:
10.3390/su162310177.

[@abdelmaboud2022] A. Abdelmaboud *et al.*, "Blockchain for IoT Applications:
Taxonomy, Platforms, Recent Advances, Challenges and Future Research
Directions," Feb. 01, 2022, *MDPI*. doi: 10.3390/electronics11040630.

[@deepak2024] Deepak *et al.*, "Exploring the Potential of Blockchain
Technology in an IoT-Enabled Environment: A Review," *IEEE Access*, vol.
12, pp. 31197--31227, 2024, doi: 10.1109/ACCESS.2024.3366656.

[@alam2023] T. Alam, "Blockchain-Based Internet of Things: Review, Current
Trends, Applications, and Future Challenges," Jan. 01, 2023, *MDPI*.
doi: 10.3390/computers12010006.

[@ahakonye2024] L. A. C. Ahakonye, C. I. Nwakanma, and D. S. Kim, "Tides of
Blockchain in IoT Cybersecurity," *Sensors*, vol. 24, no. 10, May 2024,
doi: 10.3390/s24103111.

[@huan2024] N. T. Y. Huan and Z. A. Zukarnain, "A Survey on Addressing IoT
Security Issues by Embedding Blockchain Technology Solutions: Review,
Attacks, Current Trends, and Applications," *IEEE Access*, vol. 12, pp.
69765--69782, 2024, doi: 10.1109/ACCESS.2024.3378592.

[@rai2024] H. M. Rai, K. K. Shukla, L. Tightiz, and S. Padmanaban,
"Enhancing data security and privacy in energy applications: Integrating
IoT and blockchain technologies," Oct. 15, 2024, *Elsevier Ltd*. doi:
10.1016/j.heliyon.2024.e38917.

[@stellarix2025] "The Rise of Multi-Access Edge Computing (MEC) \| stellarix."
Accessed: Dec. 09, 2025. \[Online\]. Available:
https://stellarix.com/insights/articles/the-rise-of-multi-access-edge-computing-mec/

[@telecomtrainer2025] "Multi-Access Edge Computing (MEC): How Fog and Cloud Converge for Next-Gen IoT."
Accessed: Dec. 09, 2025. \[Online\]. Available:
https://www.telecomtrainer.com/multi-access-edge-computing-mec-how-fog-and-cloud-converge-for-next-gen-iot/

[@halbouni2022] A. Halbouni, T. S. Gunawan, M. H. Habaebi, M. Halbouni, M.
Kartiwi, and R. Ahmad, "Machine Learning and Deep Learning Approaches
for CyberSecurity: A Review," 2022, *Institute of Electrical and
Electronics Engineers Inc.* doi: 10.1109/ACCESS.2022.3151248.

[@cao2021] B. Cao, Z. Wang, L. Zhang, D. Feng, M. Peng, and L. Zhang,
"Blockchain Systems, Technologies and Applications: A Methodology
Perspective," May 2021, \[Online\]. Available:
http://arxiv.org/abs/2105.03572

[@tulkinbekov2025] K. Tulkinbekov and D. H. Kim, "Doctrina: Blockchain 5.0 for
Artificial Intelligence," *Applied Sciences (Switzerland)*, vol. 15, no.
10, May 2025, doi: 10.3390/app15105602.

[@gyamfi2022] E. Gyamfi and A. Jurcut, "Intrusion Detection in Internet of Things Systems: A Review on Design Approaches Leveraging Multi‑Access Edge Computing, Machine Learning, and Datasets," *Sensors*, vol. 22, no. 10, p. 3744, May 2022, doi: 10.3390/s22103744.

[@kasinathan2013] P. Kasinathan, C. Pastrone, M. Spirito, and M. Vinkovits, "Denial‑of‑Service Detection in 6LoWPAN Based Internet of Things," in *Proceedings of the IEEE International Conference on Wireless and Mobile Computing, Networking and Communications (WiMob)*, Lyon, France, Oct. 2013, pp. –, doi: 10.1109/WiMOB.2013.6673419.

[@kikissagbe2024] B. R. Kikissagbe and M. Adda, "Machine Learning‑Based Intrusion Detection Methods in IoT Systems: A Comprehensive Review," *Electronics*, vol. 13, no. 18, p. 3601, Sep. 2024, doi: 10.3390/electronics13183601.

[@nakamoto2008] S. Nakamoto, "Bitcoin: A Peer‑to‑Peer Electronic Cash System," 2008.

[@hussain2025] N. Hussain, S. Li, A. Hussain, Z. Ullah, and M. Jamjoom, "Quantum‑Aware Secure Blockchain Intrusion Detection System for Industrial IoT Networks," *Scientific Reports*, 2025, doi: 10.1038/s41598‑025‑31985‑0.

[@kumar2025] A. Kumar, B. Sharma, and A. Noonia, "Secure Blockchain‑Based Intrusion Detection for IoT Networks," *Discover Computing*, vol. 28, p. 226, Oct. 2025, doi: 10.1007/s10791‑025‑09754‑4.

[@meerasha2025] I. M. Meerasha, J. A. I. S. Masood, P. Thanapal, and R. A. Arun, "Blockchain‑Based Cryptographic Framework for Secure Data Transmission in IoT Edge Environments Using ECaps‑Net," *Scientific Reports*, 2025, doi: 10.1038/s41598‑025‑30906‑5.

[@samriya2025] J. K. Samriya, A. Kumar, A. Bhansali, M. Malik, et al., "Enhancing IIoT Security through Blockchain‑Enabled Workload Analysis in Fog Computing Environments," *Scientific Reports*, vol. 15, p. 42898, Nov. 2025, doi: 10.1038/s41598‑025‑27694‑3.

[@cervantes2015] C. Cervantes, B. Shao, D. Hernandez, and A. F. Zorrilla, "Detection of Sinkhole Attacks on 6LoWPAN for Internet of Things," in *Proceedings of the IFIP/IEEE International Symposium on Integrated Network Management (IM)*, Ottawa, ON, Canada, May 2015, pp. 606–611, doi: 10.1109/INM.2015.7140344.

## References
