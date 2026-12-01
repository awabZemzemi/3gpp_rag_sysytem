# Human review — benchmark v1.0

Correctness: 0 incorrect, 1 partly correct, 2 correct and sufficiently complete.

Faithfulness: list factual claims and mark each supported, partially supported, or unsupported. Record the excerpt for each claim, then calculate its fully supported share.

Citations: judge each citation–claim link as supported, partially supported, or unsupported. Identifier and metadata checks are reported separately.

For outside-corpus cases, record semantic abstention, unsupported claims and fabricated citations. Exact refusal wording is reported separately.

## A01 — Which 5G reference points connect the SMF to the UPF and the UPF to a data network?

Category: `ts_23_501`

### Reference answer

N4 connects the SMF and UPF. N6 connects the UPF and the data network.

### Expected answer points

- N4 connects the SMF and UPF. (`ts-23.501-r18-v18.12.0-4.2.7-s1-c0001`)
- N6 connects the UPF and data network. (`ts-23.501-r18-v18.12.0-4.2.7-s1-c0001`)

### Expected citations

- TS 23.501 V18.12.0 §4.2.7 Reference points (`ts-23.501-r18-v18.12.0-4.2.7-s1-c0001`)

### Actual generated answer


````text
The SMF is connected to the UPF over reference point **N4**. The UPF is connected to a Data Network over reference point **N6**. [S1]
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `A01`.

- Reranked 1: `ts-23.501-r18-v18.12.0-4.2.7-s1-c0001`
````text
The 5G System Architecture contains the following reference points:

N1:	Reference point between the UE and the AMF.

N2:	Reference point between the (R)AN and the AMF.

N3:	Reference point between the (R)AN and the UPF.

N4:	Reference point between the SMF and the UPF.

N6:	Reference point between the UPF and a Data Network.

N9:	Reference point between two UPFs.

The following reference points show the interactions that exist between the NF services in the NFs. These reference points are realized by corresponding NF service-based interfaces and by specifying the identified consumer and producer NF service as well as their interaction in order to realize a particular system procedure.

N5:	Reference point between the PCF and an AF or TSN AF.

N7:	Reference point between the SMF and the PCF.

N8:	Reference point between the UDM and the AMF.

N10:	Reference point between the UDM and the SMF.

N11:	Reference point between the AMF and the SMF.

N12:	Reference point between AMF and AUSF.

N13:	Reference point between the UDM and Authentication Server function the AUSF.

N14:	Reference point between two AMFs.

N15:	Reference point between the PCF and the AMF in the case of non-roaming scenario, PCF in the visited network and AMF in the case of roaming scenario.

N16:	Reference point between two SMFs, (in roaming case between SMF in the visited network and the SMF in the home network).

N16a:	Reference point between SMF and I-SMF.

N17:	Reference point between AMF and 5G-EIR.

N18:	Reference point between any NF and UDSF.

N19:	Reference point between two PSA UPFs for 5G LAN-type service.

N22:	Reference point between AMF and NSSF.

N23:	Reference point between PCF and NWDAF.

N24:	Reference point between the PCF in the visited network and the PCF in the home network.
````


- Reranked 2: `ts-23.501-r18-v18.12.0-5.12.1-s1-c0001`
````text
5GC supports interactions towards CHF for network resource usage, as defined in TS 32.240 [41]. The CHF and the Nchf service are defined in TS 32.290 [67].

The SMF supports the interactions towards the CHF, as defined in TS 32.255 [68]. The UPF supports functionality to collect and report usage data to SMF. The N4 reference point supports the SMF control of the UPF collection and reporting of usage data.

The AMF supports interactions towards the CHF, as defined in TS 32.256 [114].

The SMSF supports interactions towards the CHF, as defined in TS 32.274 [118].

The NEF supports interactions towards the CHF, as defined in TS 32.254 [123].
````


- Reranked 3: `ts-23.501-r18-v18.12.0-4.2.3-s1-c0002`
````text
and its connections with other NFs, e.g. UDM, PCF are not depicted in the point-to-point and service-based architecture diagrams. For more information on ProSe architecture refer to TS 23.304 [128].

NOTE 7:	For clarity, the TSCTSF and its connections with other NFs, e.g. PCF, NEF, UDR are not depicted in the point-to-point and service-based architecture diagrams. For more information on TSC architecture refer to clause 4.4.8.

NOTE 8:	For exposure of the QoS monitoring information as specified in clause 5.8.2.18, exposure of data collected for analytics as specified in clause 5.2.26.2 of TS 23.502 [3] and exposure of the TSC management information as specified in clause 5.8.5.14, direct interaction between UPF and NFs can be supported via the Nupf interface (see clause 4.2.16).

NOTE 9:	For clarity, the EASDF and its connections with SMF is not depicted in the point-to-point and service-based architecture diagrams. For more information on edge computing architecture refer to TS 23.548 [130].

Figure 4.2.3-3 depicts the non-roaming architecture for UEs concurrently accessing two (e.g. local and central) data networks using multiple PDU Sessions, using the reference point representation. This figure shows the architecture for multiple PDU Sessions where two SMFs are selected for the two different PDU Sessions. However, each SMF may also have the capability to control both a local and a central UPF within a PDU Session.

Figure 4.2.3-3: Applying Non-Roaming 5G System Architecture for multiple PDU Session in reference point representation

Figure 4.2.3-4 depicts the non-roaming architecture in the case of concurrent access to two (e.g. local and central) data networks is provided within a single PDU Session, using the reference point representation.
````


- Reranked 4: `ts-23.501-r18-v18.12.0-5.34.2.3-s1-c0001`
````text
Figure 5.34.2.3-1 depicts 5G System roaming architecture in the case of local break out scenario where the SMF controlling the UPF connecting to NG-(R)AN is separated from the SMF controlling PDU Session anchor, using the reference point representation.

Figure 5.34.2.3-1: Roaming 5G System architecture with SMF/I-SMF - local breakout scenario in reference point representation

For the case of home routed scenario, Figure 4.2.4-6 applies.
````


- Reranked 5: `ts-23.501-r18-v18.12.0-5.8.5.1-s1-c0001`
````text
These parameters are used by SMF to control the functionality of the UPF as well as to inform SMF about events occurring at the UPF.

The N4 session management procedures defined in clause 4.4.1 of TS 23.502 [3] will use the relevant parameters in the same way for all N4 reference points: the N4 Session Establishment procedure as well as the N4 Session Modification procedure provide the control parameters to the UPF, the N4 Session Release procedure removes all control parameters related to an N4 session and the N4 Session Level Reporting procedure informs the SMF about events related to the PDU Session that are detected by the UPF.

The parameters over N4 reference point provided from SMF to UPF comprises an N4 Session ID and may also contain:

-	Packet Detection Rules (PDR) that contain information to classify traffic (PDU(s)) arriving at the UPF;

-	Forwarding Action Rules (FAR) that contain information on whether forwarding, dropping or buffering is to be applied to a traffic identified by PDR(s);

-	Multi-Access Rules (MAR) that contain information on how to handle traffic steering, switching and splitting for a MA PDU Session;

-	Usage Reporting Rules (URR) contains information that defines how traffic identified by PDR(s) shall be accounted as well as how a certain measurement shall be reported;

-	QoS Enforcement Rules (QER), that contain information related to QoS enforcement of traffic identified by PDR(s);

-	Session Reporting Rules (SRR) that contain information to request the UP function to detect and report events for a PDU session that are not related to specific PDRs of the PDU session or that are not related to traffic usage measurement.

-	Trace Requirements;

-	Port Management Information Container in 5GS;

-	Bridge/Router Information.
````


### Exact context sent to Groq


````text
{"question": "Which 5G reference points connect the SMF to the UPF and the UPF to a data network?", "sources": [{"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S1", "section_number": "4.2.7", "section_title": "Reference points", "chunk_id": "ts-23.501-r18-v18.12.0-4.2.7-s1-c0001", "text": "The 5G System Architecture contains the following reference points:\n\nN1:\tReference point between the UE and the AMF.\n\nN2:\tReference point between the (R)AN and the AMF.\n\nN3:\tReference point between the (R)AN and the UPF.\n\nN4:\tReference point between the SMF and the UPF.\n\nN6:\tReference point between the UPF and a Data Network.\n\nN9:\tReference point between two UPFs.\n\nThe following reference points show the interactions that exist between the NF services in the NFs. These reference points are realized by corresponding NF service-based interfaces and by specifying the identified consumer and producer NF service as well as their interaction in order to realize a particular system procedure.\n\nN5:\tReference point between the PCF and an AF or TSN AF.\n\nN7:\tReference point between the SMF and the PCF.\n\nN8:\tReference point between the UDM and the AMF.\n\nN10:\tReference point between the UDM and the SMF.\n\nN11:\tReference point between the AMF and the SMF.\n\nN12:\tReference point between AMF and AUSF.\n\nN13:\tReference point between the UDM and Authentication Server function the AUSF.\n\nN14:\tReference point between two AMFs.\n\nN15:\tReference point between the PCF and the AMF in the case of non-roaming scenario, PCF in the visited network and AMF in the case of roaming scenario.\n\nN16:\tReference point between two SMFs, (in roaming case between SMF in the visited network and the SMF in the home network).\n\nN16a:\tReference point between SMF and I-SMF.\n\nN17:\tReference point between AMF and 5G-EIR.\n\nN18:\tReference point between any NF and UDSF.\n\nN19:\tReference point between two PSA UPFs for 5G LAN-type service.\n\nN22:\tReference point between AMF and NSSF.\n\nN23:\tReference point between PCF and NWDAF.\n\nN24:\tReference point between the PCF in the visited network and the PCF in the home network."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S2", "section_number": "5.12.1", "section_title": "General", "chunk_id": "ts-23.501-r18-v18.12.0-5.12.1-s1-c0001", "text": "5GC supports interactions towards CHF for network resource usage, as defined in TS 32.240 [41]. The CHF and the Nchf service are defined in TS 32.290 [67].\n\nThe SMF supports the interactions towards the CHF, as defined in TS 32.255 [68]. The UPF supports functionality to collect and report usage data to SMF. The N4 reference point supports the SMF control of the UPF collection and reporting of usage data.\n\nThe AMF supports interactions towards the CHF, as defined in TS 32.256 [114].\n\nThe SMSF supports interactions towards the CHF, as defined in TS 32.274 [118].\n\nThe NEF supports interactions towards the CHF, as defined in TS 32.254 [123]."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S3", "section_number": "4.2.3", "section_title": "Non-roaming reference architecture", "chunk_id": "ts-23.501-r18-v18.12.0-4.2.3-s1-c0002", "text": "and its connections with other NFs, e.g. UDM, PCF are not depicted in the point-to-point and service-based architecture diagrams. For more information on ProSe architecture refer to TS 23.304 [128].\n\nNOTE 7:\tFor clarity, the TSCTSF and its connections with other NFs, e.g. PCF, NEF, UDR are not depicted in the point-to-point and service-based architecture diagrams. For more information on TSC architecture refer to clause 4.4.8.\n\nNOTE 8:\tFor exposure of the QoS monitoring information as specified in clause 5.8.2.18, exposure of data collected for analytics as specified in clause 5.2.26.2 of TS 23.502 [3] and exposure of the TSC management information as specified in clause 5.8.5.14, direct interaction between UPF and NFs can be supported via the Nupf interface (see clause 4.2.16).\n\nNOTE 9:\tFor clarity, the EASDF and its connections with SMF is not depicted in the point-to-point and service-based architecture diagrams. For more information on edge computing architecture refer to TS 23.548 [130].\n\nFigure 4.2.3-3 depicts the non-roaming architecture for UEs concurrently accessing two (e.g. local and central) data networks using multiple PDU Sessions, using the reference point representation. This figure shows the architecture for multiple PDU Sessions where two SMFs are selected for the two different PDU Sessions. However, each SMF may also have the capability to control both a local and a central UPF within a PDU Session.\n\nFigure 4.2.3-3: Applying Non-Roaming 5G System Architecture for multiple PDU Session in reference point representation\n\nFigure 4.2.3-4 depicts the non-roaming architecture in the case of concurrent access to two (e.g. local and central) data networks is provided within a single PDU Session, using the reference point representation."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S4", "section_number": "5.34.2.3", "section_title": "Roaming architecture", "chunk_id": "ts-23.501-r18-v18.12.0-5.34.2.3-s1-c0001", "text": "Figure 5.34.2.3-1 depicts 5G System roaming architecture in the case of local break out scenario where the SMF controlling the UPF connecting to NG-(R)AN is separated from the SMF controlling PDU Session anchor, using the reference point representation.\n\nFigure 5.34.2.3-1: Roaming 5G System architecture with SMF/I-SMF - local breakout scenario in reference point representation\n\nFor the case of home routed scenario, Figure 4.2.4-6 applies."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S5", "section_number": "5.8.5.1", "section_title": "General", "chunk_id": "ts-23.501-r18-v18.12.0-5.8.5.1-s1-c0001", "text": "These parameters are used by SMF to control the functionality of the UPF as well as to inform SMF about events occurring at the UPF.\n\nThe N4 session management procedures defined in clause 4.4.1 of TS 23.502 [3] will use the relevant parameters in the same way for all N4 reference points: the N4 Session Establishment procedure as well as the N4 Session Modification procedure provide the control parameters to the UPF, the N4 Session Release procedure removes all control parameters related to an N4 session and the N4 Session Level Reporting procedure informs the SMF about events related to the PDU Session that are detected by the UPF.\n\nThe parameters over N4 reference point provided from SMF to UPF comprises an N4 Session ID and may also contain:\n\n-\tPacket Detection Rules (PDR) that contain information to classify traffic (PDU(s)) arriving at the UPF;\n\n-\tForwarding Action Rules (FAR) that contain information on whether forwarding, dropping or buffering is to be applied to a traffic identified by PDR(s);\n\n-\tMulti-Access Rules (MAR) that contain information on how to handle traffic steering, switching and splitting for a MA PDU Session;\n\n-\tUsage Reporting Rules (URR) contains information that defines how traffic identified by PDR(s) shall be accounted as well as how a certain measurement shall be reported;\n\n-\tQoS Enforcement Rules (QER), that contain information related to QoS enforcement of traffic identified by PDR(s);\n\n-\tSession Reporting Rules (SRR) that contain information to request the UP function to detect and report events for a PDU session that are not related to specific PDRs of the PDU session or that are not related to traffic usage measurement.\n\n-\tTrace Requirements;\n\n-\tPort Management Information Container in 5GS;\n\n-\tBridge/Router Information."}]}
````


### Generated citations and resolved passages

- `[S1]` TS 23.501 V18.12.0 §4.2.7 Reference points (`ts-23.501-r18-v18.12.0-4.2.7-s1-c0001`)
````text
The 5G System Architecture contains the following reference points:

N1:	Reference point between the UE and the AMF.

N2:	Reference point between the (R)AN and the AMF.

N3:	Reference point between the (R)AN and the UPF.

N4:	Reference point between the SMF and the UPF.

N6:	Reference point between the UPF and a Data Network.

N9:	Reference point between two UPFs.

The following reference points show the interactions that exist between the NF services in the NFs. These reference points are realized by corresponding NF service-based interfaces and by specifying the identified consumer and producer NF service as well as their interaction in order to realize a particular system procedure.

N5:	Reference point between the PCF and an AF or TSN AF.

N7:	Reference point between the SMF and the PCF.

N8:	Reference point between the UDM and the AMF.

N10:	Reference point between the UDM and the SMF.

N11:	Reference point between the AMF and the SMF.

N12:	Reference point between AMF and AUSF.

N13:	Reference point between the UDM and Authentication Server function the AUSF.

N14:	Reference point between two AMFs.

N15:	Reference point between the PCF and the AMF in the case of non-roaming scenario, PCF in the visited network and AMF in the case of roaming scenario.

N16:	Reference point between two SMFs, (in roaming case between SMF in the visited network and the SMF in the home network).

N16a:	Reference point between SMF and I-SMF.

N17:	Reference point between AMF and 5G-EIR.

N18:	Reference point between any NF and UDSF.

N19:	Reference point between two PSA UPFs for 5G LAN-type service.

N22:	Reference point between AMF and NSSF.

N23:	Reference point between PCF and NWDAF.

N24:	Reference point between the PCF in the visited network and the PCF in the home network.
````


### Reviewer fields

-   Correctness (0--2): **2** --- Both requested reference points are
    identified correctly.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- "N4: Reference point between the SMF and
        the UPF."
    -   C2 \[supported\] --- "N6: Reference point between the UPF and a
        Data Network."
-   Fully supported claims / total claims: **2/2 (100%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S1\] \[supported\] --- The cited §4.2.7 passage directly
        states both N4 and N6 endpoint pairs.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: None.
-   Reviewer comments: Concise, complete answer. The single citation
    supports both clauses.

## A02 — When an external DHCP server assigns the UE’s address, which 5G core function acts as the DHCP server toward the UE and as the DHCP client toward the external server?

Category: `ts_23_501`

### Reference answer

The SMF acts as the DHCP server toward the UE and as the DHCP client toward the external DHCP server.

### Expected answer points

- The SMF acts as the DHCP server towards the UE. (`ts-23.501-r18-v18.12.0-5.8.2.2.1-s1-c0005`)
- The SMF acts as the DHCP client towards the external DHCP server. (`ts-23.501-r18-v18.12.0-5.8.2.2.1-s1-c0005`)

### Expected citations

- TS 23.501 V18.12.0 §5.8.2.2.1 General (`ts-23.501-r18-v18.12.0-5.8.2.2.1-s1-c0005`)

### Actual generated answer


````text
The Session Management Function (SMF) acts as the DHCP server toward the UE and, when an external DHCP server is used, it acts as the DHCP client toward that external server [S1].
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `A02`.

- Reranked 1: `ts-23.501-r18-v18.12.0-5.8.2.2.1-s1-c0005`
````text
Session Establishment procedure, the SMF shall inform the PCF about an allocated IPv4 address. If the IPv4 address is released, the SMF shall inform the PCF about the de-allocation of an IPv4 address.

In order to support DHCP based IP address configuration, the SMF shall act as the DHCP server towards the UE. The PDU Session Anchor UPF does not have any related DHCP functionality. The SMF instructs the PDU Session Anchor UPF serving the PDU Session to forward DHCP packets between the UE and the SMF over the user plane.

When DHCP is used for external data network assigned addressing and parameter configuration, the SMF shall act as the DHCP client towards the external DHCP server. The UPF does not have any related DHCP functionality. In the case of DHCP server on the external data network, the SMF instructs a UPF with N6 connectivity to forward DHCP packets between the UE and the SMF and the external DHCP server over the user plane.

The 5GC may also support the allocation of a static IPv4 address and/or a static IPv6 prefix based on subscription information in the UDM or based on the configuration on a per-subscriber, per-DNN basis and per-S-NSSAI.

If the static IP address/prefix is stored in the UDM, during PDU Session Establishment procedure, the SMF retrieves this static IP address/prefix from the UDM. If the static IP address/prefix is not stored in the UDM subscription record, it may be configured on a per-subscriber, per-DNN and per-S-NSSAI basis in the DHCP/DN-AAA server and the SMF retrieves the IP address/prefix for the UE from the DHCP/DN-AAA server. This IP address/prefix is delivered to the UE in the same way as a dynamic IP address/prefix. It is transparent to the UE whether the PLMN or the external data network allocates the IP address and whether the
````


- Reranked 2: `ts-23.501-r18-v18.12.0-6.2.2-s1-c0001`
````text
The Session Management function (SMF) includes the following functionality. Some or all of the SMF functionalities may be supported in a single instance of a SMF:

-	Session Management e.g. Session Establishment, modify and release, including tunnel maintain between UPF and AN node.

-	UE IP address allocation & management (including optional Authorization). The UE IP address may be received from a UPF or from an external data network.

-	DHCPv4 (server and client) and DHCPv6 (server and client) functions.

-	Functionality to respond to Address Resolution Protocol (ARP) requests and / or IPv6 Neighbour Solicitation requests based on local cache information for the Ethernet PDUs. The SMF responds to the ARP and / or the IPv6 Neighbour Solicitation Request by providing the MAC address corresponding to the IP address sent in the request.

-	Selection and control of UP function, including controlling the UPF to proxy ARP or IPv6 Neighbour Discovery, or to forward all ARP/IPv6 Neighbour Solicitation traffic to the SMF, for Ethernet PDU Sessions.

-	Configures traffic steering at UPF to route traffic to proper destination.

-	5G VN group management, e.g. maintain the topology of the involved PSA UPFs, establish and release the N19 tunnels between PSA UPFs, configure traffic forwarding at UPF to apply local switching, N6-based forwarding or N19-based forwarding, manage traffic forwarding in the case that a SMF Set or multiple SMF Sets are serving a 5G VN.

-	Termination of interfaces towards Policy control functions.

-	Lawful intercept (for SM events and interface to LI System).

-	Support for charging.

-	Control and coordination of charging data collection at UPF.

-	Termination of SM parts of NAS messages.

-	Downlink Data Notification.
````


- Reranked 3: `ts-23.501-r18-v18.12.0-5.13-s1-c0001`
````text
Edge computing enables operator and 3rd party services to be hosted close to the UE's access point of attachment, so as to achieve an efficient service delivery through the reduced end-to-end latency and load on the transport network. Edge Computing support by 5GC is specified in this specification and in TS 23.548 [130].

NOTE: Edge Computing typically applies to non-roaming and LBO roaming scenarios. For HR roaming scenarios, Edge Computing applies only for "Home Routed with Session Breakout in VPLMN (HR-SBO)" which is described in clause 6.7 of TS 23.548 [130].

The 5G Core Network selects a UPF close to the UE and forwards traffic to enable the local access to the DN via a N6 interface according to the provided traffic steering rules to the UPF. This may be based on the UE's subscription data, UE location, the information from Application Function (AF) as defined in clause 5.6.7, the EAS information reported from EASDF (as defined in TS 23.548 [130]), policy or other related traffic rules.

Due to user or Application Function mobility, the service or session continuity may be required based on the requirements of the service or the 5G network.

The 5G Core Network may expose network information and capabilities to an Edge Computing Application Function.

NOTE:	Depending on the operator deployment, certain Application Functions can be allowed to interact directly with the Control Plane Network Functions with which they need to interact, while the other Application Functions need to use the external exposure framework via the NEF (see clause 6.2.10 for details).

Edge computing can be supported by one or a combination of the following enablers:
````


- Reranked 4: `ts-23.501-r18-v18.12.0-5.20-s1-c0001`
````text
The Network Exposure Function (NEF) supports external exposure of capabilities of network functions. External exposure can be categorized as Monitoring capability, Provisioning capability, Policy/Charging capability, Analytics reporting capability and Member UE selection capability. The Monitoring capability is for monitoring of specific event for UE in 5G System and making such monitoring events information available for external exposure via the NEF. The Provisioning capability is for allowing external party to provision of information which can be used for the UE in 5G System. The Policy/Charging capability is for handling access and mobility management, QoS and charging policies for the UE based on the request from external party. The Analytics reporting capability is for allowing an external party to fetch or subscribe/unsubscribe to analytics information generated by 5G System (this is further defined in TS 23.288 [86]). The Member UE selection capability is for allowing an external party to acquire one or more list(s) of candidate UE(s) (among the list of target member UE(s) provided by the AF) and additional information that is based on the assistance information generated by 5G System based on some defined filtering criteria, the details are explained in clause 4.15.13 in TS 23.502 [3].
````


- Reranked 5: `ts-23.501-r18-v18.12.0-5.8.2.2.4-s1-c0002`
````text
of the IPv6 prefix delegation in the SMF is assumed to be ensured by the operator e.g. by configuring specific DNN/S-NSSAI for PDU Sessions that are used by UEs that utilize IPv6 prefix delegation.

The UE uses DHCPv6 to request additional IPv6 prefixes (i.e. prefixes in addition to the default prefix) from the SMF after completing stateless IPv6 address autoconfiguration procedures. The UE acts as a "Requesting Router" as described in IETF RFC 8415 [163] and inserts one or more IA_PD option(s) into a DHCPv6 Solicit message sent from the UE to the SMF via the user plane and the UPF. The SMF acts as the DHCP server and fulfils the role of a "Delegating Router" according to IETF RFC 8415 [163]. The UE optionally includes the RAPID_COMMIT option in the DHCPv6 Solicit message to trigger two-message DHCPv6 procedure instead of the four-message DHCPv6 procedure. The UE shall include OPTION_PD_EXCLUDE option code in an OPTION_ORO option to indicate support for prefix exclusion. In response to the DHCPv6 Solicit message, the UE receives a DHCPv6 Reply message with one or more IA_PD prefix(es) for every IA_PD option that it sent in the DHCPv6 Solicit message. The SMF delegates a prefix excluding the default prefix with help of OPTION_PD_EXCLUDE. Prefix exclusion procedures shall follow IETF RFC 6603 [162].

For scenarios with RG connecting to 5GC, additional feature for IPv6 Prefix Delegation via DHCPv6 is defined in TS 23.316 [84].
````


### Exact context sent to Groq


````text
{"question": "When an external DHCP server assigns the UE’s address, which 5G core function acts as the DHCP server toward the UE and as the DHCP client toward the external server?", "sources": [{"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S1", "section_number": "5.8.2.2.1", "section_title": "General", "chunk_id": "ts-23.501-r18-v18.12.0-5.8.2.2.1-s1-c0005", "text": "Session Establishment procedure, the SMF shall inform the PCF about an allocated IPv4 address. If the IPv4 address is released, the SMF shall inform the PCF about the de-allocation of an IPv4 address.\n\nIn order to support DHCP based IP address configuration, the SMF shall act as the DHCP server towards the UE. The PDU Session Anchor UPF does not have any related DHCP functionality. The SMF instructs the PDU Session Anchor UPF serving the PDU Session to forward DHCP packets between the UE and the SMF over the user plane.\n\nWhen DHCP is used for external data network assigned addressing and parameter configuration, the SMF shall act as the DHCP client towards the external DHCP server. The UPF does not have any related DHCP functionality. In the case of DHCP server on the external data network, the SMF instructs a UPF with N6 connectivity to forward DHCP packets between the UE and the SMF and the external DHCP server over the user plane.\n\nThe 5GC may also support the allocation of a static IPv4 address and/or a static IPv6 prefix based on subscription information in the UDM or based on the configuration on a per-subscriber, per-DNN basis and per-S-NSSAI.\n\nIf the static IP address/prefix is stored in the UDM, during PDU Session Establishment procedure, the SMF retrieves this static IP address/prefix from the UDM. If the static IP address/prefix is not stored in the UDM subscription record, it may be configured on a per-subscriber, per-DNN and per-S-NSSAI basis in the DHCP/DN-AAA server and the SMF retrieves the IP address/prefix for the UE from the DHCP/DN-AAA server. This IP address/prefix is delivered to the UE in the same way as a dynamic IP address/prefix. It is transparent to the UE whether the PLMN or the external data network allocates the IP address and whether the"}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S2", "section_number": "6.2.2", "section_title": "SMF", "chunk_id": "ts-23.501-r18-v18.12.0-6.2.2-s1-c0001", "text": "The Session Management function (SMF) includes the following functionality. Some or all of the SMF functionalities may be supported in a single instance of a SMF:\n\n-\tSession Management e.g. Session Establishment, modify and release, including tunnel maintain between UPF and AN node.\n\n-\tUE IP address allocation & management (including optional Authorization). The UE IP address may be received from a UPF or from an external data network.\n\n-\tDHCPv4 (server and client) and DHCPv6 (server and client) functions.\n\n-\tFunctionality to respond to Address Resolution Protocol (ARP) requests and / or IPv6 Neighbour Solicitation requests based on local cache information for the Ethernet PDUs. The SMF responds to the ARP and / or the IPv6 Neighbour Solicitation Request by providing the MAC address corresponding to the IP address sent in the request.\n\n-\tSelection and control of UP function, including controlling the UPF to proxy ARP or IPv6 Neighbour Discovery, or to forward all ARP/IPv6 Neighbour Solicitation traffic to the SMF, for Ethernet PDU Sessions.\n\n-\tConfigures traffic steering at UPF to route traffic to proper destination.\n\n-\t5G VN group management, e.g. maintain the topology of the involved PSA UPFs, establish and release the N19 tunnels between PSA UPFs, configure traffic forwarding at UPF to apply local switching, N6-based forwarding or N19-based forwarding, manage traffic forwarding in the case that a SMF Set or multiple SMF Sets are serving a 5G VN.\n\n-\tTermination of interfaces towards Policy control functions.\n\n-\tLawful intercept (for SM events and interface to LI System).\n\n-\tSupport for charging.\n\n-\tControl and coordination of charging data collection at UPF.\n\n-\tTermination of SM parts of NAS messages.\n\n-\tDownlink Data Notification."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S3", "section_number": "5.13", "section_title": "Support for Edge Computing", "chunk_id": "ts-23.501-r18-v18.12.0-5.13-s1-c0001", "text": "Edge computing enables operator and 3rd party services to be hosted close to the UE's access point of attachment, so as to achieve an efficient service delivery through the reduced end-to-end latency and load on the transport network. Edge Computing support by 5GC is specified in this specification and in TS 23.548 [130].\n\nNOTE: Edge Computing typically applies to non-roaming and LBO roaming scenarios. For HR roaming scenarios, Edge Computing applies only for \"Home Routed with Session Breakout in VPLMN (HR-SBO)\" which is described in clause 6.7 of TS 23.548 [130].\n\nThe 5G Core Network selects a UPF close to the UE and forwards traffic to enable the local access to the DN via a N6 interface according to the provided traffic steering rules to the UPF. This may be based on the UE's subscription data, UE location, the information from Application Function (AF) as defined in clause 5.6.7, the EAS information reported from EASDF (as defined in TS 23.548 [130]), policy or other related traffic rules.\n\nDue to user or Application Function mobility, the service or session continuity may be required based on the requirements of the service or the 5G network.\n\nThe 5G Core Network may expose network information and capabilities to an Edge Computing Application Function.\n\nNOTE:\tDepending on the operator deployment, certain Application Functions can be allowed to interact directly with the Control Plane Network Functions with which they need to interact, while the other Application Functions need to use the external exposure framework via the NEF (see clause 6.2.10 for details).\n\nEdge computing can be supported by one or a combination of the following enablers:"}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S4", "section_number": "5.20", "section_title": "External Exposure of Network Capability", "chunk_id": "ts-23.501-r18-v18.12.0-5.20-s1-c0001", "text": "The Network Exposure Function (NEF) supports external exposure of capabilities of network functions. External exposure can be categorized as Monitoring capability, Provisioning capability, Policy/Charging capability, Analytics reporting capability and Member UE selection capability. The Monitoring capability is for monitoring of specific event for UE in 5G System and making such monitoring events information available for external exposure via the NEF. The Provisioning capability is for allowing external party to provision of information which can be used for the UE in 5G System. The Policy/Charging capability is for handling access and mobility management, QoS and charging policies for the UE based on the request from external party. The Analytics reporting capability is for allowing an external party to fetch or subscribe/unsubscribe to analytics information generated by 5G System (this is further defined in TS 23.288 [86]). The Member UE selection capability is for allowing an external party to acquire one or more list(s) of candidate UE(s) (among the list of target member UE(s) provided by the AF) and additional information that is based on the assistance information generated by 5G System based on some defined filtering criteria, the details are explained in clause 4.15.13 in TS 23.502 [3]."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S5", "section_number": "5.8.2.2.4", "section_title": "IPv6 Prefix Delegation via DHCPv6", "chunk_id": "ts-23.501-r18-v18.12.0-5.8.2.2.4-s1-c0002", "text": "of the IPv6 prefix delegation in the SMF is assumed to be ensured by the operator e.g. by configuring specific DNN/S-NSSAI for PDU Sessions that are used by UEs that utilize IPv6 prefix delegation.\n\nThe UE uses DHCPv6 to request additional IPv6 prefixes (i.e. prefixes in addition to the default prefix) from the SMF after completing stateless IPv6 address autoconfiguration procedures. The UE acts as a \"Requesting Router\" as described in IETF RFC 8415 [163] and inserts one or more IA_PD option(s) into a DHCPv6 Solicit message sent from the UE to the SMF via the user plane and the UPF. The SMF acts as the DHCP server and fulfils the role of a \"Delegating Router\" according to IETF RFC 8415 [163]. The UE optionally includes the RAPID_COMMIT option in the DHCPv6 Solicit message to trigger two-message DHCPv6 procedure instead of the four-message DHCPv6 procedure. The UE shall include OPTION_PD_EXCLUDE option code in an OPTION_ORO option to indicate support for prefix exclusion. In response to the DHCPv6 Solicit message, the UE receives a DHCPv6 Reply message with one or more IA_PD prefix(es) for every IA_PD option that it sent in the DHCPv6 Solicit message. The SMF delegates a prefix excluding the default prefix with help of OPTION_PD_EXCLUDE. Prefix exclusion procedures shall follow IETF RFC 6603 [162].\n\nFor scenarios with RG connecting to 5GC, additional feature for IPv6 Prefix Delegation via DHCPv6 is defined in TS 23.316 [84]."}]}
````


### Generated citations and resolved passages

- `[S1]` TS 23.501 V18.12.0 §5.8.2.2.1 General (`ts-23.501-r18-v18.12.0-5.8.2.2.1-s1-c0005`)
````text
Session Establishment procedure, the SMF shall inform the PCF about an allocated IPv4 address. If the IPv4 address is released, the SMF shall inform the PCF about the de-allocation of an IPv4 address.

In order to support DHCP based IP address configuration, the SMF shall act as the DHCP server towards the UE. The PDU Session Anchor UPF does not have any related DHCP functionality. The SMF instructs the PDU Session Anchor UPF serving the PDU Session to forward DHCP packets between the UE and the SMF over the user plane.

When DHCP is used for external data network assigned addressing and parameter configuration, the SMF shall act as the DHCP client towards the external DHCP server. The UPF does not have any related DHCP functionality. In the case of DHCP server on the external data network, the SMF instructs a UPF with N6 connectivity to forward DHCP packets between the UE and the SMF and the external DHCP server over the user plane.

The 5GC may also support the allocation of a static IPv4 address and/or a static IPv6 prefix based on subscription information in the UDM or based on the configuration on a per-subscriber, per-DNN basis and per-S-NSSAI.

If the static IP address/prefix is stored in the UDM, during PDU Session Establishment procedure, the SMF retrieves this static IP address/prefix from the UDM. If the static IP address/prefix is not stored in the UDM subscription record, it may be configured on a per-subscriber, per-DNN and per-S-NSSAI basis in the DHCP/DN-AAA server and the SMF retrieves the IP address/prefix for the UE from the DHCP/DN-AAA server. This IP address/prefix is delivered to the UE in the same way as a dynamic IP address/prefix. It is transparent to the UE whether the PLMN or the external data network allocates the IP address and whether the
````


### Reviewer fields

-   Correctness (0--2): **2** --- Both DHCP roles are correct and the
    external-server condition is preserved.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- "the SMF shall act as the DHCP server
        towards the UE."
    -   C2 \[supported\] --- "the SMF shall act as the DHCP client
        towards the external DHCP server."
-   Fully supported claims / total claims: **2/2 (100%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S1\] \[supported\] --- §5.8.2.2.1 explicitly states both roles
        and distinguishes external-DN DHCP addressing.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: None.
-   Reviewer comments: Fully correct and appropriately scoped to the
    external DHCP-server case.

## A03 — What role can the UPF play during intra- or inter-RAT mobility, and how does it connect a PDU session to a data network?

Category: `ts_23_501`

### Reference answer

When applicable, the UPF acts as an anchor point for intra- or inter-RAT mobility. It also provides the external PDU session point of interconnection to the data network.

### Expected answer points

- When applicable, the UPF is an anchor point for intra- or inter-RAT mobility. (`ts-23.501-r18-v18.12.0-6.2.3-s1-c0001`)
- The UPF provides the external PDU session point of interconnection to the data network. (`ts-23.501-r18-v18.12.0-6.2.3-s1-c0001`)

### Expected citations

- TS 23.501 V18.12.0 §6.2.3 UPF (`ts-23.501-r18-v18.12.0-6.2.3-s1-c0001`)

### Actual generated answer


````text
The UPF can act as an anchor point for intra‑ or inter‑RAT mobility, providing the location where the user‑plane is anchored when the UE moves between radio access technologies or cells [S1]. It also serves as the external PDU‑Session point of inter‑connect to the Data Network, linking the PDU session to the external data network (e.g., via N6) [S1].
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `A03`.

- Reranked 1: `ts-23.501-r18-v18.12.0-6.2.3-s1-c0001`
````text
The User plane function (UPF) includes the following functionality. Some or all of the UPF functionalities may be supported in a single instance of a UPF:

-	Anchor point for Intra-/Inter-RAT mobility (when applicable).

-	Allocation of UE IP address/prefix (if supported) in response to SMF request.

-	External PDU Session point of interconnect to Data Network.

-	Packet routing & forwarding (e.g. support of Uplink classifier to route traffic flows to an instance of a data network, support of Branching point to support multi-homed PDU Session, support of traffic forwarding within a 5G VN group (UPF local switching, via N6, via N19)).

-	Packet inspection (e.g. Application detection based on service data flow template and the optional PFDs received from the SMF in addition).

-	User Plane part of policy rule enforcement, e.g. Gating, Redirection, Traffic steering).

-	Lawful intercept (UP collection).

-	Traffic usage reporting.

-	QoS handling for user plane, e.g. UL/DL rate enforcement, Reflective QoS marking in DL.

-	Uplink Traffic verification (SDF to QoS Flow mapping).

-	Transport level packet marking in the uplink and downlink.

-	Downlink packet buffering and downlink data notification triggering.

-	Sending and forwarding of one or more "end marker" to the source NG-RAN node.

-	Functionality to respond to Address Resolution Protocol (ARP) requests and / or IPv6 Neighbour Solicitation requests based on local cache information for the Ethernet PDUs. The UPF responds to the ARP and / or the IPv6 Neighbour Solicitation Request by providing the MAC address corresponding to the IP address sent in the request.

-	Packet duplication in downlink direction and elimination in uplink direction in GTP-U layer.

-	NW-TT functionality.
````


- Reranked 2: `ts-23.501-r18-v18.12.0-6.3.3.1-s1-c0001`
````text
The selection and reselection of the UPF for PDU session establishment, UE mobility or UE traffic offloading are performed by the SMF by considering UPF deployment scenarios such as centrally located UPF and distributed UPF located close to or at the Access Network site. The selection of the UPF shall also enable deployment of UPF with different capabilities, e.g. UPFs supporting no or a subset of optional functionalities.

When the UPF selection for PDU session establishment takes place in home routed roaming case, the UPF(s) in home PLMN is selected by SMF(s) in HPLMN and the UPF(s) in the VPLMN is selected by SMF(s) in VPLMN. The exact set of parameters used for the selection mechanism is deployment specific and controlled by the operator configuration.

The UPF selection for PDU session establishment, UE mobility or UE traffic offloading involves:

-	A step of SMF Provisioning of available UPF(s) (details are described in clause 6.3.3.2). This step may take place while there is no PDU Session to establish and is followed by N4 Node Level procedures defined in clause 4.4.3 of TS 23.502 [3] where the UPF and the SMF may exchange information such as the support of optional functionalities and capabilities.

-	A step of selection of an UPF for a particular PDU Session (details are described in clause 6.3.3.3) which is followed by N4 session management procedures defined in clause 4.4.1 of TS 23.502 [3].

The selection and reselection of the UPF is also performed by an NF (other than the SMF) in order to collect the data from the UPF as defined in clause 5.8.2.17. In this case, the related dedicated UPF is discovered and selected as follows:
````


- Reranked 3: `ts-23.501-r18-v18.12.0-5.6.4.2-s1-c0003`
````text
supporting an UL CL may also support a PDU Session Anchor for connectivity to the local access to the data network (including e.g. support of tunnelling or NAT on N6). This is controlled by the SMF.

Additional UL CLs (and thus additional PDU Session Anchors) can be inserted in the data path of a PDU Session to create new data paths for the same PDU Session. The way to organize the data path of all UL CLs in a PDU Session is up to operator configuration and SMF logic and there is only one UPF supporting UL CL connecting to the (R)AN via N3 interface, except when session continuity upon UL CL relocation is used.

The insertion of an ULCL in the data path of a PDU Session is depicted in Figure 5.6.4.2-1.

Figure 5.6.4.2-1: User plane Architecture for the Uplink Classifier

NOTE 3:	It is possible for a given UPF to support both the UL CL and the PDU Session Anchor functionalities.

Due to UE mobility the network may need to relocate the UPF acting as UL CL and establish a new PSA for local access to the DN. To support session continuity during UL CL relocation the network may establish a temporary N9 forwarding tunnel between the source UL CL and target UL CL. The AF may influence the creation of the N9 forwarding tunnel as described in clause 5.6.7.1.

The N9 forwarding tunnel is maintained until:

-	all active traffic flowing on it ceases to exist for:

-	a configurable period of time; or

-	a period of time indicated by the AF;

-	until the AF informs the SMF that it can release the source PSA providing local access to the DN.

During the existence of the N9 forwarding tunnel the UPF acting as target UL CL is configured with packet filters that:
````


- Reranked 4: `ts-23.501-r18-v18.12.0-5.8.2.10-s1-c0001`
````text
5GC shall support per PDU Session tunnelling on N3 between (R)AN and UPF and N9 between UPFs. If there exist more than one UPF involved for the PDU Session, any tunnel(s) between UPFs (e.g. in the case of two UPFs, between the UPF that is an N3 terminating point and the UPF for PDU Session Anchor) remains established when a UE enters CM-IDLE state. In the case of downlink data buffering by UPF, when mobile terminated (MT) traffic arrives at the PDU Session Anchor UPF, it is forwarded to the UPF which buffer the data packet via N9 tunnel. See clause 5.8.3 for more details on UPF buffering. In the case of Home Routed roaming, the SMF in HPLMN is not aware of the UP activation state of a PDU Session.

When the UP connection of the PDU Session is deactivated, the SMF may release the UPF of N3 terminating point. In that case the UPF (e.g. the Branching Point/UL CL or PDU Session Anchor) connecting to the released UPF of N3 terminating point will buffer the DL packets. Otherwise, when the UPF with the N3 connection is not released, this UPF will buffer the DL packets.

When the UP connection of the PDU Session is activated due to a down-link data arrived and a new UPF is allocated to terminate the N3 connection, a data forwarding tunnel between the UPF that has buffered packets and the newly allocated UPF is established, so that the buffered data packets are transferred from the old UPF that has buffered packets to the newly allocated UPF via the data forwarding tunnel.
````


- Reranked 5: `ts-23.501-r18-v18.12.0-5.31.11-s1-c0002`
````text
during the Registration procedure. Based on this (H-)SMF handles the PDU session according to "PDU session continuity at inter RAT mobility information" subscription data or based on local policy.

NOTE:	The "PDU Session continuity at inter RAT mobility" and "PDN continuity at inter-RAT mobility" subscription should be the same so that the PDU sessions/PDN connections are handled the same by both CN types.

During inter-RAT idle mode mobility to NB-IoT, if a PDU session has more than one QoS rule, the SMF shall initiate a PDU session modification procedure as described in TS 23.502 [3] to remove any non-default QoS rule and maintain only the default QoS rule.
````


### Exact context sent to Groq


````text
{"question": "What role can the UPF play during intra- or inter-RAT mobility, and how does it connect a PDU session to a data network?", "sources": [{"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S1", "section_number": "6.2.3", "section_title": "UPF", "chunk_id": "ts-23.501-r18-v18.12.0-6.2.3-s1-c0001", "text": "The User plane function (UPF) includes the following functionality. Some or all of the UPF functionalities may be supported in a single instance of a UPF:\n\n-\tAnchor point for Intra-/Inter-RAT mobility (when applicable).\n\n-\tAllocation of UE IP address/prefix (if supported) in response to SMF request.\n\n-\tExternal PDU Session point of interconnect to Data Network.\n\n-\tPacket routing & forwarding (e.g. support of Uplink classifier to route traffic flows to an instance of a data network, support of Branching point to support multi-homed PDU Session, support of traffic forwarding within a 5G VN group (UPF local switching, via N6, via N19)).\n\n-\tPacket inspection (e.g. Application detection based on service data flow template and the optional PFDs received from the SMF in addition).\n\n-\tUser Plane part of policy rule enforcement, e.g. Gating, Redirection, Traffic steering).\n\n-\tLawful intercept (UP collection).\n\n-\tTraffic usage reporting.\n\n-\tQoS handling for user plane, e.g. UL/DL rate enforcement, Reflective QoS marking in DL.\n\n-\tUplink Traffic verification (SDF to QoS Flow mapping).\n\n-\tTransport level packet marking in the uplink and downlink.\n\n-\tDownlink packet buffering and downlink data notification triggering.\n\n-\tSending and forwarding of one or more \"end marker\" to the source NG-RAN node.\n\n-\tFunctionality to respond to Address Resolution Protocol (ARP) requests and / or IPv6 Neighbour Solicitation requests based on local cache information for the Ethernet PDUs. The UPF responds to the ARP and / or the IPv6 Neighbour Solicitation Request by providing the MAC address corresponding to the IP address sent in the request.\n\n-\tPacket duplication in downlink direction and elimination in uplink direction in GTP-U layer.\n\n-\tNW-TT functionality."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S2", "section_number": "6.3.3.1", "section_title": "Overview", "chunk_id": "ts-23.501-r18-v18.12.0-6.3.3.1-s1-c0001", "text": "The selection and reselection of the UPF for PDU session establishment, UE mobility or UE traffic offloading are performed by the SMF by considering UPF deployment scenarios such as centrally located UPF and distributed UPF located close to or at the Access Network site. The selection of the UPF shall also enable deployment of UPF with different capabilities, e.g. UPFs supporting no or a subset of optional functionalities.\n\nWhen the UPF selection for PDU session establishment takes place in home routed roaming case, the UPF(s) in home PLMN is selected by SMF(s) in HPLMN and the UPF(s) in the VPLMN is selected by SMF(s) in VPLMN. The exact set of parameters used for the selection mechanism is deployment specific and controlled by the operator configuration.\n\nThe UPF selection for PDU session establishment, UE mobility or UE traffic offloading involves:\n\n-\tA step of SMF Provisioning of available UPF(s) (details are described in clause 6.3.3.2). This step may take place while there is no PDU Session to establish and is followed by N4 Node Level procedures defined in clause 4.4.3 of TS 23.502 [3] where the UPF and the SMF may exchange information such as the support of optional functionalities and capabilities.\n\n-\tA step of selection of an UPF for a particular PDU Session (details are described in clause 6.3.3.3) which is followed by N4 session management procedures defined in clause 4.4.1 of TS 23.502 [3].\n\nThe selection and reselection of the UPF is also performed by an NF (other than the SMF) in order to collect the data from the UPF as defined in clause 5.8.2.17. In this case, the related dedicated UPF is discovered and selected as follows:"}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S3", "section_number": "5.6.4.2", "section_title": "Usage of an UL Classifier for a PDU Session", "chunk_id": "ts-23.501-r18-v18.12.0-5.6.4.2-s1-c0003", "text": "supporting an UL CL may also support a PDU Session Anchor for connectivity to the local access to the data network (including e.g. support of tunnelling or NAT on N6). This is controlled by the SMF.\n\nAdditional UL CLs (and thus additional PDU Session Anchors) can be inserted in the data path of a PDU Session to create new data paths for the same PDU Session. The way to organize the data path of all UL CLs in a PDU Session is up to operator configuration and SMF logic and there is only one UPF supporting UL CL connecting to the (R)AN via N3 interface, except when session continuity upon UL CL relocation is used.\n\nThe insertion of an ULCL in the data path of a PDU Session is depicted in Figure 5.6.4.2-1.\n\nFigure 5.6.4.2-1: User plane Architecture for the Uplink Classifier\n\nNOTE 3:\tIt is possible for a given UPF to support both the UL CL and the PDU Session Anchor functionalities.\n\nDue to UE mobility the network may need to relocate the UPF acting as UL CL and establish a new PSA for local access to the DN. To support session continuity during UL CL relocation the network may establish a temporary N9 forwarding tunnel between the source UL CL and target UL CL. The AF may influence the creation of the N9 forwarding tunnel as described in clause 5.6.7.1.\n\nThe N9 forwarding tunnel is maintained until:\n\n-\tall active traffic flowing on it ceases to exist for:\n\n-\ta configurable period of time; or\n\n-\ta period of time indicated by the AF;\n\n-\tuntil the AF informs the SMF that it can release the source PSA providing local access to the DN.\n\nDuring the existence of the N9 forwarding tunnel the UPF acting as target UL CL is configured with packet filters that:"}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S4", "section_number": "5.8.2.10", "section_title": "UP Tunnel Management", "chunk_id": "ts-23.501-r18-v18.12.0-5.8.2.10-s1-c0001", "text": "5GC shall support per PDU Session tunnelling on N3 between (R)AN and UPF and N9 between UPFs. If there exist more than one UPF involved for the PDU Session, any tunnel(s) between UPFs (e.g. in the case of two UPFs, between the UPF that is an N3 terminating point and the UPF for PDU Session Anchor) remains established when a UE enters CM-IDLE state. In the case of downlink data buffering by UPF, when mobile terminated (MT) traffic arrives at the PDU Session Anchor UPF, it is forwarded to the UPF which buffer the data packet via N9 tunnel. See clause 5.8.3 for more details on UPF buffering. In the case of Home Routed roaming, the SMF in HPLMN is not aware of the UP activation state of a PDU Session.\n\nWhen the UP connection of the PDU Session is deactivated, the SMF may release the UPF of N3 terminating point. In that case the UPF (e.g. the Branching Point/UL CL or PDU Session Anchor) connecting to the released UPF of N3 terminating point will buffer the DL packets. Otherwise, when the UPF with the N3 connection is not released, this UPF will buffer the DL packets.\n\nWhen the UP connection of the PDU Session is activated due to a down-link data arrived and a new UPF is allocated to terminate the N3 connection, a data forwarding tunnel between the UPF that has buffered packets and the newly allocated UPF is established, so that the buffered data packets are transferred from the old UPF that has buffered packets to the newly allocated UPF via the data forwarding tunnel."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S5", "section_number": "5.31.11", "section_title": "Inter-RAT idle mode mobility to and from NB-IoT", "chunk_id": "ts-23.501-r18-v18.12.0-5.31.11-s1-c0002", "text": "during the Registration procedure. Based on this (H-)SMF handles the PDU session according to \"PDU session continuity at inter RAT mobility information\" subscription data or based on local policy.\n\nNOTE:\tThe \"PDU Session continuity at inter RAT mobility\" and \"PDN continuity at inter-RAT mobility\" subscription should be the same so that the PDU sessions/PDN connections are handled the same by both CN types.\n\nDuring inter-RAT idle mode mobility to NB-IoT, if a PDU session has more than one QoS rule, the SMF shall initiate a PDU session modification procedure as described in TS 23.502 [3] to remove any non-default QoS rule and maintain only the default QoS rule."}]}
````


### Generated citations and resolved passages

- `[S1]` TS 23.501 V18.12.0 §6.2.3 UPF (`ts-23.501-r18-v18.12.0-6.2.3-s1-c0001`)
````text
The User plane function (UPF) includes the following functionality. Some or all of the UPF functionalities may be supported in a single instance of a UPF:

-	Anchor point for Intra-/Inter-RAT mobility (when applicable).

-	Allocation of UE IP address/prefix (if supported) in response to SMF request.

-	External PDU Session point of interconnect to Data Network.

-	Packet routing & forwarding (e.g. support of Uplink classifier to route traffic flows to an instance of a data network, support of Branching point to support multi-homed PDU Session, support of traffic forwarding within a 5G VN group (UPF local switching, via N6, via N19)).

-	Packet inspection (e.g. Application detection based on service data flow template and the optional PFDs received from the SMF in addition).

-	User Plane part of policy rule enforcement, e.g. Gating, Redirection, Traffic steering).

-	Lawful intercept (UP collection).

-	Traffic usage reporting.

-	QoS handling for user plane, e.g. UL/DL rate enforcement, Reflective QoS marking in DL.

-	Uplink Traffic verification (SDF to QoS Flow mapping).

-	Transport level packet marking in the uplink and downlink.

-	Downlink packet buffering and downlink data notification triggering.

-	Sending and forwarding of one or more "end marker" to the source NG-RAN node.

-	Functionality to respond to Address Resolution Protocol (ARP) requests and / or IPv6 Neighbour Solicitation requests based on local cache information for the Ethernet PDUs. The UPF responds to the ARP and / or the IPv6 Neighbour Solicitation Request by providing the MAC address corresponding to the IP address sent in the request.

-	Packet duplication in downlink direction and elimination in uplink direction in GTP-U layer.

-	NW-TT functionality.
````


### Reviewer fields

-   Correctness (0--2): **2** --- Both UPF functions requested by the
    question are stated correctly.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- "Anchor point for Intra-/Inter-RAT mobility
        (when applicable)."
    -   C2 \[supported\] --- "External PDU Session point of interconnect
        to Data Network."
    -   C3 \[supported\] --- The N6 example is consistent with the same
        excerpt's reference to forwarding "via N6."
-   Fully supported claims / total claims: **3/3 (100%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S1\] \[supported\] --- §6.2.3 lists both UPF functions; the
        excerpt also mentions N6 in its forwarding examples.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: None.
-   Reviewer comments: Correct answer with a useful, source-consistent
    N6 clarification.

## A04 — How does the Network Repository Function respond to an NF Discovery Request from an NF instance or an SCP?

Category: `ts_23_501`

### Reference answer

The NRF receives the request and returns information about the discovered NF instances to the requesting NF instance or SCP.

### Expected answer points

- The NRF receives the discovery request from the NF instance or SCP. (`ts-23.501-r18-v18.12.0-6.2.6.1-s1-c0001`)
- The NRF returns information about the discovered NF instances to the requester. (`ts-23.501-r18-v18.12.0-6.2.6.1-s1-c0001`)

### Expected citations

- TS 23.501 V18.12.0 §6.2.6.1 General (`ts-23.501-r18-v18.12.0-6.2.6.1-s1-c0001`)

### Actual generated answer


````text
The NRF receives the NF Discovery Request sent by an NF instance or a Service Communication Proxy (SCP) and returns the information of the NF instances (and optionally NF service instances) that match the discovery criteria. The response may contain the endpoint address (IP address or FQDN) of the discovered NF instances, NF Set ID and/or NF Service Set ID, and a validity period for caching the result [S1][S4].
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `A04`.

- Reranked 1: `ts-23.501-r18-v18.12.0-6.2.6.1-s1-c0001`
````text
The Network Repository Function (NRF) supports the following functionality:

-	Supports service discovery of NRF services and their endpoint addresses by the NRF bootstrapping service.

-	Supports service discovery function. Receive NF Discovery Request from NF instance or SCP and provides the information of the discovered NF instances (be discovered) to the NF instance or SCP.

-	Supports P-CSCF discovery (specialized case of AF discovery by SMF).

-	Maintains the NF profile of available NF instances and their supported services.

-	Maintains SCP profile of available SCP instances.

-	Supports SCP discovery by SCP instances.

-	Notifies about newly registered/updated/ deregistered NF and SCP instances along with its potential NF services to the subscribed NF service consumer or SCP.

-	Maintains the health status of NFs and SCP.

In the context of Network Slicing, based on network implementation, multiple NRFs can be deployed at different levels (see clause 5.15.5):

-	PLMN level (the NRF is configured with information for the whole PLMN),

-	shared-slice level (the NRF is configured with information belonging to a set of Network Slices),

-	slice-specific level (the NRF is configured with information belonging to an S-NSSAI).

In the context of roaming, multiple NRFs may be deployed in the different networks (see clause 4.2.4):

-	the NRF(s) in the Visited PLMN (known as the vNRF) configured with information for the visited PLMN.

-	the NRF(s) in the Home PLMN (known as the hNRF) configured with information for the home PLMN, referenced by the vNRF via the N27 interface.
````


- Reranked 2: `ts-23.501-r18-v18.12.0-6.3.1-s1-c0001`
````text
The NF discovery and NF service discovery enable Core Network entities (NFs or Service Communication Proxy (SCP)) to discover a set of NF instance(s) and NF service instance(s) for a specific NF service or an NF type. NF service discovery is enabled via the NF discovery procedure, as specified in clauses 4.17.4, 4.17.5, 4.17.9 and 4.17.10 of TS 23.502 [3].

Unless the expected NF and NF service information is locally configured on the requester NF, e.g. when the expected NF service or NF is in the same PLMN as the requester NF, the NF and NF service discovery is implemented via the Network Repository Function (NRF). NRF is the logical function that is used to support the functionality of NF and NF service discovery and status notification as specified in clause 6.2.6.

NOTE 1:	NRF can be colocated together with SCP e.g. for communication option D, depicted in Annex E.

In order for the requested NF type or NF service to be discovered via the NRF, the NF instance need to be registered in the NRF. This is done by sending a Nnrf_NFManagement_NFRegister containing the NF profile. The NF profile contains information related to the NF instance, such as NF instance ID, supported NF service instances (see clause 6.2.6 for more details regarding the NF profile). The registration may take place e.g. when the producer NF instance and its NF service instance(s) become operative for the first time. The NF service registration procedure is specified in clause 4.17.1 of TS 23.502 [3].
````


- Reranked 3: `ts-23.501-r18-v18.12.0-6.3.1-s1-c0002`
````text
take place e.g. when the producer NF instance and its NF service instance(s) become operative for the first time. The NF service registration procedure is specified in clause 4.17.1 of TS 23.502 [3].

In order for the requester NF or SCP to obtain information about the NF and/or NF service(s) registered or configured in a PLMN/slice, based on local configuration the requester NF or SCP may initiate a discovery procedure with the NRF by providing the type of the NF and optionally a list of the specific service(s) it is attempting to discover. The requester NF or SCP may also provide other service parameters e.g. slicing related information. For the detailed service parameter(s) used for specific NF and NF service discovery refer to clause 5.2.7.3.2 of TS 23.502 [3]. The requester NF may also provide NF Set related information to enable reselection of NF instances within the NF set. The requester NF may also provide the required supported features of the NF.

For some Network Functions which have access to the subscription data (e.g. HSS, UDM) the NRF may need to resolve the NF Group ID corresponding to a subscriber identifier. If the NRF has no stored configuration mapping identity sets/ranges to NF Group ID locally, the NRF may retrieve the NF Group ID corresponding to a specific subscriber identifier from the UDR using the Nudr_GroupIDmap_Query service operation.

In the case of Indirect Communication, a NF Service Consumer employs an SCP which routes the request to the intended target of the request.
````


- Reranked 4: `ts-23.501-r18-v18.12.0-6.3.1-s1-c0004`
````text
encoding for the user identity provided by the service consumer that can be used for both variants of delegated discovery to avoid that the service consumer needs to be aware of the SCP behaviour.

The NRF provides a list of NF instances and NF service instances relevant for the discovery criteria. The NRF may provide the IP address or the FQDN of NF instance(s) and/or the Endpoint Address(es) of relevant NF service instance(s) to the NF Consumer or SCP. The NRF may also provide NF Set ID and/or NF Service Set ID to the NF Consumer or SCP. The response contains a validity period during which the discovery result is considered valid and can be cached. The result of the NF and NF service discovery procedure is applicable to any subscriber that fulfils the same discovery criteria. The entity that does the discovery may cache the NF profile(s) received from the NF/NF service discovery procedure. During the validity period, the cached NF profile(s) may be used for NF selection for any subscriber matching the discovery criteria.

NOTE 3:	Refer to TS 29.510 [58] for details on using the validity period.

In the case of Direct Communication, the requester NF uses the discovery result to select NF instance and a NF service instance that is able to provide a requested NF Service (e.g. a service instance of the PCF that can provide Policy Authorization).

In the case of Indirect Communication without Delegated Discovery, the requester NF uses the discovery result to select a NF instance while the associated NF service instance selection may be done by the requester NF and/or an SCP on behalf of the requester NF.
````


- Reranked 5: `ts-23.501-r18-v18.12.0-6.3.1-s1-c0005`
````text
the requester NF uses the discovery result to select a NF instance while the associated NF service instance selection may be done by the requester NF and/or an SCP on behalf of the requester NF.

In both the cases above, the requester NF may use the information from a valid cached discovery result for subsequent selections (i.e. the requester NF does not need to trigger a new NF discovery procedure to perform the selection).

In the case of Indirect Communication with Delegated Discovery, the SCP will discover and select a suitable NF instance and NF service instance based on discovery and selection parameters provided by the requester NF and optional interaction with the NRF. The NRF to be used may be provided by the NF consumer as part of the discovery parameters, e.g. as a result of a NSSF query. The SCP may use the information from a valid cached discovery result for subsequent selections (i.e. the SCP does not need to trigger a new NF discovery procedure to perform the selection).

NOTE 4:	In a given PLMN, Direct Communication, Indirect Communication, or both may apply.

The requester NF or SCP may subscribe to receive notifications from the NRF of a newly updated NF profile of an NF (e.g. NF service instances taken in or out of service), or newly registered de-registered NF instances. The NF/NF service status subscribe/notify procedure is defined in clauses 4.17.7 and 4.17.8 of TS 23.502 [3].
````


### Exact context sent to Groq


````text
{"question": "How does the Network Repository Function respond to an NF Discovery Request from an NF instance or an SCP?", "sources": [{"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S1", "section_number": "6.2.6.1", "section_title": "General", "chunk_id": "ts-23.501-r18-v18.12.0-6.2.6.1-s1-c0001", "text": "The Network Repository Function (NRF) supports the following functionality:\n\n-\tSupports service discovery of NRF services and their endpoint addresses by the NRF bootstrapping service.\n\n-\tSupports service discovery function. Receive NF Discovery Request from NF instance or SCP and provides the information of the discovered NF instances (be discovered) to the NF instance or SCP.\n\n-\tSupports P-CSCF discovery (specialized case of AF discovery by SMF).\n\n-\tMaintains the NF profile of available NF instances and their supported services.\n\n-\tMaintains SCP profile of available SCP instances.\n\n-\tSupports SCP discovery by SCP instances.\n\n-\tNotifies about newly registered/updated/ deregistered NF and SCP instances along with its potential NF services to the subscribed NF service consumer or SCP.\n\n-\tMaintains the health status of NFs and SCP.\n\nIn the context of Network Slicing, based on network implementation, multiple NRFs can be deployed at different levels (see clause 5.15.5):\n\n-\tPLMN level (the NRF is configured with information for the whole PLMN),\n\n-\tshared-slice level (the NRF is configured with information belonging to a set of Network Slices),\n\n-\tslice-specific level (the NRF is configured with information belonging to an S-NSSAI).\n\nIn the context of roaming, multiple NRFs may be deployed in the different networks (see clause 4.2.4):\n\n-\tthe NRF(s) in the Visited PLMN (known as the vNRF) configured with information for the visited PLMN.\n\n-\tthe NRF(s) in the Home PLMN (known as the hNRF) configured with information for the home PLMN, referenced by the vNRF via the N27 interface."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S2", "section_number": "6.3.1", "section_title": "General", "chunk_id": "ts-23.501-r18-v18.12.0-6.3.1-s1-c0001", "text": "The NF discovery and NF service discovery enable Core Network entities (NFs or Service Communication Proxy (SCP)) to discover a set of NF instance(s) and NF service instance(s) for a specific NF service or an NF type. NF service discovery is enabled via the NF discovery procedure, as specified in clauses 4.17.4, 4.17.5, 4.17.9 and 4.17.10 of TS 23.502 [3].\n\nUnless the expected NF and NF service information is locally configured on the requester NF, e.g. when the expected NF service or NF is in the same PLMN as the requester NF, the NF and NF service discovery is implemented via the Network Repository Function (NRF). NRF is the logical function that is used to support the functionality of NF and NF service discovery and status notification as specified in clause 6.2.6.\n\nNOTE 1:\tNRF can be colocated together with SCP e.g. for communication option D, depicted in Annex E.\n\nIn order for the requested NF type or NF service to be discovered via the NRF, the NF instance need to be registered in the NRF. This is done by sending a Nnrf_NFManagement_NFRegister containing the NF profile. The NF profile contains information related to the NF instance, such as NF instance ID, supported NF service instances (see clause 6.2.6 for more details regarding the NF profile). The registration may take place e.g. when the producer NF instance and its NF service instance(s) become operative for the first time. The NF service registration procedure is specified in clause 4.17.1 of TS 23.502 [3]."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S3", "section_number": "6.3.1", "section_title": "General", "chunk_id": "ts-23.501-r18-v18.12.0-6.3.1-s1-c0002", "text": "take place e.g. when the producer NF instance and its NF service instance(s) become operative for the first time. The NF service registration procedure is specified in clause 4.17.1 of TS 23.502 [3].\n\nIn order for the requester NF or SCP to obtain information about the NF and/or NF service(s) registered or configured in a PLMN/slice, based on local configuration the requester NF or SCP may initiate a discovery procedure with the NRF by providing the type of the NF and optionally a list of the specific service(s) it is attempting to discover. The requester NF or SCP may also provide other service parameters e.g. slicing related information. For the detailed service parameter(s) used for specific NF and NF service discovery refer to clause 5.2.7.3.2 of TS 23.502 [3]. The requester NF may also provide NF Set related information to enable reselection of NF instances within the NF set. The requester NF may also provide the required supported features of the NF.\n\nFor some Network Functions which have access to the subscription data (e.g. HSS, UDM) the NRF may need to resolve the NF Group ID corresponding to a subscriber identifier. If the NRF has no stored configuration mapping identity sets/ranges to NF Group ID locally, the NRF may retrieve the NF Group ID corresponding to a specific subscriber identifier from the UDR using the Nudr_GroupIDmap_Query service operation.\n\nIn the case of Indirect Communication, a NF Service Consumer employs an SCP which routes the request to the intended target of the request."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S4", "section_number": "6.3.1", "section_title": "General", "chunk_id": "ts-23.501-r18-v18.12.0-6.3.1-s1-c0004", "text": "encoding for the user identity provided by the service consumer that can be used for both variants of delegated discovery to avoid that the service consumer needs to be aware of the SCP behaviour.\n\nThe NRF provides a list of NF instances and NF service instances relevant for the discovery criteria. The NRF may provide the IP address or the FQDN of NF instance(s) and/or the Endpoint Address(es) of relevant NF service instance(s) to the NF Consumer or SCP. The NRF may also provide NF Set ID and/or NF Service Set ID to the NF Consumer or SCP. The response contains a validity period during which the discovery result is considered valid and can be cached. The result of the NF and NF service discovery procedure is applicable to any subscriber that fulfils the same discovery criteria. The entity that does the discovery may cache the NF profile(s) received from the NF/NF service discovery procedure. During the validity period, the cached NF profile(s) may be used for NF selection for any subscriber matching the discovery criteria.\n\nNOTE 3:\tRefer to TS 29.510 [58] for details on using the validity period.\n\nIn the case of Direct Communication, the requester NF uses the discovery result to select NF instance and a NF service instance that is able to provide a requested NF Service (e.g. a service instance of the PCF that can provide Policy Authorization).\n\nIn the case of Indirect Communication without Delegated Discovery, the requester NF uses the discovery result to select a NF instance while the associated NF service instance selection may be done by the requester NF and/or an SCP on behalf of the requester NF."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S5", "section_number": "6.3.1", "section_title": "General", "chunk_id": "ts-23.501-r18-v18.12.0-6.3.1-s1-c0005", "text": "the requester NF uses the discovery result to select a NF instance while the associated NF service instance selection may be done by the requester NF and/or an SCP on behalf of the requester NF.\n\nIn both the cases above, the requester NF may use the information from a valid cached discovery result for subsequent selections (i.e. the requester NF does not need to trigger a new NF discovery procedure to perform the selection).\n\nIn the case of Indirect Communication with Delegated Discovery, the SCP will discover and select a suitable NF instance and NF service instance based on discovery and selection parameters provided by the requester NF and optional interaction with the NRF. The NRF to be used may be provided by the NF consumer as part of the discovery parameters, e.g. as a result of a NSSF query. The SCP may use the information from a valid cached discovery result for subsequent selections (i.e. the SCP does not need to trigger a new NF discovery procedure to perform the selection).\n\nNOTE 4:\tIn a given PLMN, Direct Communication, Indirect Communication, or both may apply.\n\nThe requester NF or SCP may subscribe to receive notifications from the NRF of a newly updated NF profile of an NF (e.g. NF service instances taken in or out of service), or newly registered de-registered NF instances. The NF/NF service status subscribe/notify procedure is defined in clauses 4.17.7 and 4.17.8 of TS 23.502 [3]."}]}
````


### Generated citations and resolved passages

- `[S1]` TS 23.501 V18.12.0 §6.2.6.1 General (`ts-23.501-r18-v18.12.0-6.2.6.1-s1-c0001`)
````text
The Network Repository Function (NRF) supports the following functionality:

-	Supports service discovery of NRF services and their endpoint addresses by the NRF bootstrapping service.

-	Supports service discovery function. Receive NF Discovery Request from NF instance or SCP and provides the information of the discovered NF instances (be discovered) to the NF instance or SCP.

-	Supports P-CSCF discovery (specialized case of AF discovery by SMF).

-	Maintains the NF profile of available NF instances and their supported services.

-	Maintains SCP profile of available SCP instances.

-	Supports SCP discovery by SCP instances.

-	Notifies about newly registered/updated/ deregistered NF and SCP instances along with its potential NF services to the subscribed NF service consumer or SCP.

-	Maintains the health status of NFs and SCP.

In the context of Network Slicing, based on network implementation, multiple NRFs can be deployed at different levels (see clause 5.15.5):

-	PLMN level (the NRF is configured with information for the whole PLMN),

-	shared-slice level (the NRF is configured with information belonging to a set of Network Slices),

-	slice-specific level (the NRF is configured with information belonging to an S-NSSAI).

In the context of roaming, multiple NRFs may be deployed in the different networks (see clause 4.2.4):

-	the NRF(s) in the Visited PLMN (known as the vNRF) configured with information for the visited PLMN.

-	the NRF(s) in the Home PLMN (known as the hNRF) configured with information for the home PLMN, referenced by the vNRF via the N27 interface.
````


- `[S4]` TS 23.501 V18.12.0 §6.3.1 General (`ts-23.501-r18-v18.12.0-6.3.1-s1-c0004`)
````text
encoding for the user identity provided by the service consumer that can be used for both variants of delegated discovery to avoid that the service consumer needs to be aware of the SCP behaviour.

The NRF provides a list of NF instances and NF service instances relevant for the discovery criteria. The NRF may provide the IP address or the FQDN of NF instance(s) and/or the Endpoint Address(es) of relevant NF service instance(s) to the NF Consumer or SCP. The NRF may also provide NF Set ID and/or NF Service Set ID to the NF Consumer or SCP. The response contains a validity period during which the discovery result is considered valid and can be cached. The result of the NF and NF service discovery procedure is applicable to any subscriber that fulfils the same discovery criteria. The entity that does the discovery may cache the NF profile(s) received from the NF/NF service discovery procedure. During the validity period, the cached NF profile(s) may be used for NF selection for any subscriber matching the discovery criteria.

NOTE 3:	Refer to TS 29.510 [58] for details on using the validity period.

In the case of Direct Communication, the requester NF uses the discovery result to select NF instance and a NF service instance that is able to provide a requested NF Service (e.g. a service instance of the PCF that can provide Policy Authorization).

In the case of Indirect Communication without Delegated Discovery, the requester NF uses the discovery result to select a NF instance while the associated NF service instance selection may be done by the requester NF and/or an SCP on behalf of the requester NF.
````


### Reviewer fields

-   Correctness (0--2): **2** --- Correctly explains the
    request/response and gives relevant response information.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- "Receive NF Discovery Request from NF
        instance or SCP."
    -   C2 \[supported\] --- The NRF provides information about
        discovered NF instances to the requester.
    -   C3 \[supported\] --- The response details (NF/service endpoint,
        set identifiers and validity period) are described in the cited
        discovery passage.
-   Fully supported claims / total claims: **3/3 (100%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S1\] \[supported\] --- §6.2.6.1 directly supports receiving
        the request and returning discovered NF information.
    -   \[S4\] \[supported\] --- §6.3.1 supports the discovery result,
        endpoint addresses, NF Set/NF Service Set IDs and validity
        period.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: None.
-   Reviewer comments: Complete answer; the two citations divide the
    core NRF behavior and response metadata appropriately.

## A05 — What are the two 5GS Registration Management states, and what do they represent?

Category: `ts_23_501`

### Reference answer

RM-DEREGISTERED and RM-REGISTERED. The UE and AMF use them to reflect the UE’s registration status in the selected PLMN.

### Expected answer points

- The states are RM-DEREGISTERED and RM-REGISTERED. (`ts-23.501-r18-v18.12.0-5.3.2.2.1-s1-c0001`)
- They represent the UE’s registration status in the selected PLMN and are used by the UE and AMF. (`ts-23.501-r18-v18.12.0-5.3.2.2.1-s1-c0001`)

### Expected citations

- TS 23.501 V18.12.0 §5.3.2.2.1 General (`ts-23.501-r18-v18.12.0-5.3.2.2.1-s1-c0001`)

### Actual generated answer


````text
The 5GS registration management sub‑layer defines two primary states: 5GMM‑REGISTERED and 5GMM‑DEREGISTERED. 5GMM‑REGISTERED indicates that the UE has successfully completed a registration procedure and is considered registered in the 5G core network, while 5GMM‑DEREGISTERED indicates that the UE is not registered (e.g., after a deregistration or before any registration has been performed) [S4].
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `A05`.

- Reranked 1: `ts-24.501-r18-v18.14.0-10.2-s1-c0011`
````text
Table 10.2.2: Timers of 5GS mobility management – AMF side
| TIMER NUM. | TIMER VALUE | STATE | CAUSE OF START | NORMAL STOP | ON \nEXPIRY |
| T3513\nNOTE 7\nNOTE 9 | NOTE 4 | 5GMM-REGISTERED | Paging procedure initiated | Paging procedure completed as specified in clause 5.6.2.2.1 | Network dependent |
| T3522\nNOTE 6\nNOTE 8 | 6s\nIn WB-N1/CE mode, 24s\nFor access via a satellite NG-RAN cell, 11s\nNOTE 12 | 5GMM-DEREGISTERED-INITIATED | Transmission of DEREGISTRATION REQUEST message | DEREGISTRATION ACCEPT message received | Retransmission of DEREGISTRATION REQUEST message |
| T3550\nNOTE 6\nNOTE 8 | 6s\nIn WB-N1/CE mode, 18s\nFor access via a satellite NG-RAN cell, 11s\nNOTE 12 | 5GMM-COMMON-PROCEDURE-INITIATED | Transmission of REGISTRATION ACCEPT message as specified in clause 5.5.1.2.4 and 5.5.1.3.4 | REGISTRATION COMPLETE message received | Retransmission of REGISTRATION ACCEPT message |
| T3555\nNOTE 6\nNOTE 8 | 6s\nIn WB-N1/CE mode, 24s\nFor access via a satellite NG-RAN cell, 11s\nNOTE 12 | 5GMM-REGISTERED | Transmission of CONFIGURATION UPDATE COMMAND message with "acknowledgement requested" set in the Acknowledgement bit of the Configuration update indication IE | CONFIGURATION UPDATE COMPLETE message received | Retransmission of CONFIGURATION UPDATE COMMAND message |
| T3560\nNOTE 6\nNOTE 8 | 6s\nIn WB-N1/CE mode, 24s\nFor access via a satellite NG-RAN cell, 11s | 5GMM-COMMON-PROCEDURE-INITIATED | Transmission of AUTHENTICATION REQUEST message\nTransmission of SECURITY MODE COMMAND message | AUTHENTICATION RESPONSE message received\nAUTHENTICATION FAILURE message received\nSECURITY MODE COMPLETE message received\nSECURITY MODE REJECT message received | Retransmission of AUTHENTICATION REQUEST message or SECURITY MODE COMMAND message |
````


- Reranked 2: `ts-24.501-r18-v18.14.0-10.2-s1-c0002`
````text
Table 10.2.1: Timers of 5GS mobility management – UE side
| TIMER NUM. | TIMER VALUE | STATE | CAUSE OF START | NORMAL STOP | ON \nEXPIRY |
| T3502 | Default 12 min.\nNOTE 1 | 5GMM-DEREGISTERED 5GMM-REGISTERED | At registration failure and the attempt counter is equal to 5 | Transmission of REGISTRATION REQUEST message | Initiation of the registration procedure, if still required |
| T3510 | 15s\nNOTE 7\nNOTE 8\nIn WB-N1/CE mode, 85s\nFor access via a satellite NG-RAN cell, 27s\nNOTE 12 | 5GMM-REGISTERED-INITIATED | Transmission of REGISTRATION REQUEST message | REGISTRATION ACCEPT message received or REGISTRATION REJECT message received | Start T3511 or T3502 as specified in clause 5.5.1.2.7 if T3510 expired during registration procedure for initial registration.\nStart T3511 or T3502 as specified in clause 5.5.1.3.7 if T3510 expired during the registration procedure for mobility and periodic registration update |
| T3511 | 10s | 5GMM-DEREGISTERED.ATTEMPTING-REGISTRATION\n5GMM-REGISTERED.ATTEMPTING-REGISTRATION-UPDATE\n5GMM-REGISTERED.NORMAL-SERVICE or 5GMM-REGISTERED.NON-ALLOWED-SERVICE | At registration failure due to lower layer failure, T3510 timeout or registration rejected with other 5GMM cause values than those treated in clause 5.5.1.2.5 for initial registration or clause 5.5.1.3.5 for mobility and periodic registration | Transmission of REGISTRATION REQUEST message\n5GMM-CONNECTED mode entered (NOTE 5) | Retransmission of the REGISTRATION REQUEST message, if still required |
````


- Reranked 3: `ts-24.501-r18-v18.14.0-10.2-s1-c0007`
````text
Table 10.2.1: Timers of 5GS mobility management – UE side
| TIMER NUM. | TIMER VALUE | STATE | CAUSE OF START | NORMAL STOP | ON \nEXPIRY |
| T3540 | 10s\nNOTE 7 (applicable to case f) in clause 5.3.1.3)\nNOTE 8\nIn WB-N1/CE mode, 34s (applicable to case f) in clause 5.3.1.3)\nNOTE 11\nFor access via a satellite NG-RAN cell, default 22s (applicable to case f) in clause 5.3.1.3)\nNOTE 12 | 5GMM-DEREGISTERED\n5GMM-REGISTERED | REGISTRATION REJECT message or DEREGISTRATION REQUEST message received with any of the 5GMM cause #3, #6, #7, #11, #12, #13, #15, #27, #31, #36, #62, #72, #73, #74, #75, #76 or #78\nSERVICE REJECT message received with any of the 5GMM cause #3, #6, #7, #11, #12, #13, #15, #27, #36, #72, #73, #74, #75, #76 or #78.\nREGISTRATION ACCEPT message received as described in clause 5.3.1.3 case b) and case h)\nSERVICE ACCEPT message received as described in clause 5.3.1.3 case f)\nAUTHENTICATION REJECT message received\nDEREGISTRATION ACCEPT message received as described in clause 5.3.1.3 case k) | N1 NAS signalling connection released\nPDU sessions have been set up except for the case the UE has set Request type to "NAS signalling connection release" in the UE request type IE in the REGISTRATION REQUEST message as described in clause 5.3.1.3 case b)\nOther use cases see clause 5.3.1.3 | Release the NAS signalling connection for the cases a), a1), b), c), d), e), f), g), h), i), j), k), l) as described in clause 5.3.1.3 |
````


- Reranked 4: `ts-24.501-r18-v18.14.0-5.1.3.1-s1-c0001`
````text
In the following clauses, the 5GS mobility management (5GMM) sublayer of the UE and the network is described by means of different state machines. The 5GMM sublayer states is managed per access type independently, i.e. 3GPP access or non-3GPP access. In clause 5.1.3.2, the states of the 5GMM sublayer are introduced.
````


- Reranked 5: `ts-24.501-r18-v18.14.0-3.1-s1-c0009`
````text
applied at a general overload or congestion situation in the network, e.g. lack of processing resources.

Home country:	The country of the HPLMN (see 3GPP TS 23.122 [5] for the definition of country).

Initial NAS message: A NAS message is considered as an initial NAS message, if this NAS message can trigger the establishment of an N1 NAS signalling connection. For instance, the REGISTRATION REQUEST message is an initial NAS message.

Initial registration for emergency services: A registration performed with 5GS registration type "emergency registration" in the REGISTRATION REQUEST message.

Initial registration for onboarding services in SNPN: A registration performed with 5GS registration type "SNPN onboarding registration" in the REGISTRATION REQUEST message.

Initial registration for disaster roaming services: A registration performed with 5GS registration type "disaster roaming initial registration" in the REGISTRATION REQUEST message.

Last visited registered TAI: A TAI which is contained in the registration area that the UE registered to the network and which identifies the tracking area last visited by the UE. If the cell is a satellite NG-RAN cell broadcasting multiple TAIs, a TAI which is contained in the registration area that the UE registered to the network and last selected by the UE as the current TAI.

Mapped 5G-GUTI: A 5G-GUTI which is mapped from a 4G-GUTI previously allocated by an MME. Mapping rules are defined in 3GPP TS 23.003 [4].

Mapped S-NSSAI: An S-NSSAI in the subscribed S-NSSAIs for the HPLMN or the subscribed SNPN, to which an S-NSSAI of the registered PLMN (in case of a roaming scenario) or the registered non-subscribed SNPN is mapped.
````


### Exact context sent to Groq


````text
{"question": "What are the two 5GS Registration Management states, and what do they represent?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "10.2", "section_title": "Timers of 5GS mobility management", "chunk_id": "ts-24.501-r18-v18.14.0-10.2-s1-c0011", "text": "Table 10.2.2: Timers of 5GS mobility management – AMF side\n| TIMER NUM. | TIMER VALUE | STATE | CAUSE OF START | NORMAL STOP | ON \\nEXPIRY |\n| T3513\\nNOTE 7\\nNOTE 9 | NOTE 4 | 5GMM-REGISTERED | Paging procedure initiated | Paging procedure completed as specified in clause 5.6.2.2.1 | Network dependent |\n| T3522\\nNOTE 6\\nNOTE 8 | 6s\\nIn WB-N1/CE mode, 24s\\nFor access via a satellite NG-RAN cell, 11s\\nNOTE 12 | 5GMM-DEREGISTERED-INITIATED | Transmission of DEREGISTRATION REQUEST message | DEREGISTRATION ACCEPT message received | Retransmission of DEREGISTRATION REQUEST message |\n| T3550\\nNOTE 6\\nNOTE 8 | 6s\\nIn WB-N1/CE mode, 18s\\nFor access via a satellite NG-RAN cell, 11s\\nNOTE 12 | 5GMM-COMMON-PROCEDURE-INITIATED | Transmission of REGISTRATION ACCEPT message as specified in clause 5.5.1.2.4 and 5.5.1.3.4 | REGISTRATION COMPLETE message received | Retransmission of REGISTRATION ACCEPT message |\n| T3555\\nNOTE 6\\nNOTE 8 | 6s\\nIn WB-N1/CE mode, 24s\\nFor access via a satellite NG-RAN cell, 11s\\nNOTE 12 | 5GMM-REGISTERED | Transmission of CONFIGURATION UPDATE COMMAND message with \"acknowledgement requested\" set in the Acknowledgement bit of the Configuration update indication IE | CONFIGURATION UPDATE COMPLETE message received | Retransmission of CONFIGURATION UPDATE COMMAND message |\n| T3560\\nNOTE 6\\nNOTE 8 | 6s\\nIn WB-N1/CE mode, 24s\\nFor access via a satellite NG-RAN cell, 11s | 5GMM-COMMON-PROCEDURE-INITIATED | Transmission of AUTHENTICATION REQUEST message\\nTransmission of SECURITY MODE COMMAND message | AUTHENTICATION RESPONSE message received\\nAUTHENTICATION FAILURE message received\\nSECURITY MODE COMPLETE message received\\nSECURITY MODE REJECT message received | Retransmission of AUTHENTICATION REQUEST message or SECURITY MODE COMMAND message |"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "10.2", "section_title": "Timers of 5GS mobility management", "chunk_id": "ts-24.501-r18-v18.14.0-10.2-s1-c0002", "text": "Table 10.2.1: Timers of 5GS mobility management – UE side\n| TIMER NUM. | TIMER VALUE | STATE | CAUSE OF START | NORMAL STOP | ON \\nEXPIRY |\n| T3502 | Default 12 min.\\nNOTE 1 | 5GMM-DEREGISTERED 5GMM-REGISTERED | At registration failure and the attempt counter is equal to 5 | Transmission of REGISTRATION REQUEST message | Initiation of the registration procedure, if still required |\n| T3510 | 15s\\nNOTE 7\\nNOTE 8\\nIn WB-N1/CE mode, 85s\\nFor access via a satellite NG-RAN cell, 27s\\nNOTE 12 | 5GMM-REGISTERED-INITIATED | Transmission of REGISTRATION REQUEST message | REGISTRATION ACCEPT message received or REGISTRATION REJECT message received | Start T3511 or T3502 as specified in clause 5.5.1.2.7 if T3510 expired during registration procedure for initial registration.\\nStart T3511 or T3502 as specified in clause 5.5.1.3.7 if T3510 expired during the registration procedure for mobility and periodic registration update |\n| T3511 | 10s | 5GMM-DEREGISTERED.ATTEMPTING-REGISTRATION\\n5GMM-REGISTERED.ATTEMPTING-REGISTRATION-UPDATE\\n5GMM-REGISTERED.NORMAL-SERVICE or 5GMM-REGISTERED.NON-ALLOWED-SERVICE | At registration failure due to lower layer failure, T3510 timeout or registration rejected with other 5GMM cause values than those treated in clause 5.5.1.2.5 for initial registration or clause 5.5.1.3.5 for mobility and periodic registration | Transmission of REGISTRATION REQUEST message\\n5GMM-CONNECTED mode entered (NOTE 5) | Retransmission of the REGISTRATION REQUEST message, if still required |"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "10.2", "section_title": "Timers of 5GS mobility management", "chunk_id": "ts-24.501-r18-v18.14.0-10.2-s1-c0007", "text": "Table 10.2.1: Timers of 5GS mobility management – UE side\n| TIMER NUM. | TIMER VALUE | STATE | CAUSE OF START | NORMAL STOP | ON \\nEXPIRY |\n| T3540 | 10s\\nNOTE 7 (applicable to case f) in clause 5.3.1.3)\\nNOTE 8\\nIn WB-N1/CE mode, 34s (applicable to case f) in clause 5.3.1.3)\\nNOTE 11\\nFor access via a satellite NG-RAN cell, default 22s (applicable to case f) in clause 5.3.1.3)\\nNOTE 12 | 5GMM-DEREGISTERED\\n5GMM-REGISTERED | REGISTRATION REJECT message or DEREGISTRATION REQUEST message received with any of the 5GMM cause #3, #6, #7, #11, #12, #13, #15, #27, #31, #36, #62, #72, #73, #74, #75, #76 or #78\\nSERVICE REJECT message received with any of the 5GMM cause #3, #6, #7, #11, #12, #13, #15, #27, #36, #72, #73, #74, #75, #76 or #78.\\nREGISTRATION ACCEPT message received as described in clause 5.3.1.3 case b) and case h)\\nSERVICE ACCEPT message received as described in clause 5.3.1.3 case f)\\nAUTHENTICATION REJECT message received\\nDEREGISTRATION ACCEPT message received as described in clause 5.3.1.3 case k) | N1 NAS signalling connection released\\nPDU sessions have been set up except for the case the UE has set Request type to \"NAS signalling connection release\" in the UE request type IE in the REGISTRATION REQUEST message as described in clause 5.3.1.3 case b)\\nOther use cases see clause 5.3.1.3 | Release the NAS signalling connection for the cases a), a1), b), c), d), e), f), g), h), i), j), k), l) as described in clause 5.3.1.3 |"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S4", "section_number": "5.1.3.1", "section_title": "General", "chunk_id": "ts-24.501-r18-v18.14.0-5.1.3.1-s1-c0001", "text": "In the following clauses, the 5GS mobility management (5GMM) sublayer of the UE and the network is described by means of different state machines. The 5GMM sublayer states is managed per access type independently, i.e. 3GPP access or non-3GPP access. In clause 5.1.3.2, the states of the 5GMM sublayer are introduced."}]}
````


### Generated citations and resolved passages

- `[S4]` TS 24.501 V18.14.0 §5.1.3.1 General (`ts-24.501-r18-v18.14.0-5.1.3.1-s1-c0001`)
````text
In the following clauses, the 5GS mobility management (5GMM) sublayer of the UE and the network is described by means of different state machines. The 5GMM sublayer states is managed per access type independently, i.e. 3GPP access or non-3GPP access. In clause 5.1.3.2, the states of the 5GMM sublayer are introduced.
````


### Reviewer fields

-   Correctness (0--2): **1** --- The answer gives related 5GMM
    registered/deregistered states, but the reference asks for the
    RM-DEREGISTERED and RM-REGISTERED states and their
    architecture-level meaning.
-   Faithfulness (claim, label, evidence):
    -   C1 \[unsupported\] --- The retrieved §5.1.3.1 passage says the
        5GMM sublayer uses state machines, but it does not name the two
        states given in the answer or establish that they are the
        requested RM states.
    -   C2 \[unsupported\] --- The excerpt does not define the states as
        reflecting registration status in the selected PLMN or identify
        the UE/AMF relationship stated in the reference answer.
-   Fully supported claims / total claims: **0/2 (0%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S4\] \[unsupported\] --- The cited general paragraph only
        introduces 5GMM state machines; it does not support the specific
        state names or definitions in the answer.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: The answer's state
    labels are not supported by its cited passage; they also substitute
    5GMM sublayer labels for the requested RM state labels.
-   Reviewer comments: Related terminology is not sufficient here.
    Retrieve the TS 23.501 §5.3.2.2.1 passage and preserve its RM-state
    terminology.

## A06 — If the UE receives a Non-Allowed Area from the network, how does the Service Area Restriction rule treat a tracking area outside that list?

Category: `ts_23_501`

### Reference answer

For the Service Area Restriction, the UE considers any tracking area outside the received Non-Allowed Area to be allowed.

### Expected answer points

- For Service Area Restrictions, the UE treats a TA outside the received Non-Allowed Area as allowed. (`ts-23.501-r18-v18.12.0-5.3.4.1.1-s1-c0006`)

### Expected citations

- TS 23.501 V18.12.0 §5.3.4.1.1 General (`ts-23.501-r18-v18.12.0-5.3.4.1.1-s1-c0006`)

### Actual generated answer


````text
The UE stores the tracking areas received in a Service area list IE with a non‑allowed area indication as the list of “non‑allowed tracking areas” and deletes any previously stored “allowed tracking areas” list [S2]. The specification does not explicitly state how a tracking area that is not included in this non‑allowed list is treated, only that the non‑allowed list is stored and the allowed list is removed. Consequently, the rule for a tracking area outside the non‑allowed list is not defined in the provided excerpts.

The retrieved 3GPP evidence is insufficient to answer this question fully.
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `A06`.

- Reranked 1: `ts-24.501-r18-v18.14.0-5.3.5.2-s1-c0001`
````text
The service area restrictions consist of tracking areas forming either an allowed area, or a non-allowed area. The tracking areas belong to the registered PLMN, its equivalent PLMNs in the registration area, or the registered SNPN. The allowed area can contain up to 16 tracking areas or include all tracking areas in the registered PLMN and its equivalent PLMN(s) in the registration area, or in the registered SNPN. The non-allowed area can contain up to 16 tracking areas. The network conveys the service area restrictions to the UE by including either an allowed area, or a non-allowed area, but not both, in the Service area list IE of a REGISTRATION ACCEPT message or a CONFIGURATION UPDATE COMMAND message.

If the network does not convey the service area restrictions to the UE in the Service area list IE of a REGISTRATION ACCEPT message, the UE shall treat all tracking areas in the registered PLMN, its equivalent PLMN(s) in the registration area, or in the registered SNPN, as allowed area and delete the stored list of "allowed tracking areas" or the stored list of "non-allowed tracking areas".

When the UE receives a Service area list IE with an allowed area indication during a registration procedure or a generic UE configuration update procedure:

a)	if the "Type of list" included in the Service area list IE does not indicate "all TAIs belonging to the PLMNs in the registration area are allowed area", the UE shall delete the old list of "allowed tracking areas" and store the tracking areas in the allowed area as the list of "allowed tracking areas". If the UE has a stored list of "non-allowed tracking areas", the UE shall delete that list; or
````


- Reranked 2: `ts-24.501-r18-v18.14.0-5.3.5.2-s1-c0002`
````text
tracking areas" and store the tracking areas in the allowed area as the list of "allowed tracking areas". If the UE has a stored list of "non-allowed tracking areas", the UE shall delete that list; or

b)	if the "Type of list" included in the Service area list IE indicates "all TAIs belonging to the PLMNs in the registration area are allowed area", the UE shall treat all tracking areas in the registered PLMN and its equivalent PLMN(s), or in the registered SNPN, as allowed area and delete the stored list of "allowed tracking areas" or the stored list of "non-allowed tracking areas".

When the UE receives a Service area list IE with a non-allowed area indication during a registration procedure or a generic UE configuration update procedure, the UE shall delete the old list of "non-allowed tracking areas" and store the tracking areas in the non-allowed area as the list of "non-allowed tracking areas". If the UE has a stored list of "allowed tracking areas", the UE shall delete that list.

If the UE is successfully registered to a PLMN or SNPN and has a stored list of "allowed tracking areas":

a)	while the current TAI is in the list of "allowed tracking areas", the UE shall stay in, or enter, the state 5GMM-REGISTERED.NORMAL-SERVICE and is allowed to initiate any 5GMM and 5GSM procedures; and

b)	while the UE is camped on a cell which is in the registration area, and the current TAI is not in the list of "allowed tracking areas", the UE shall enter the state 5GMM-REGISTERED.NON-ALLOWED-SERVICE, and:

1)	if the UE is in 5GMM-IDLE mode or 5GMM-IDLE mode with suspend indication over 3GPP access, the UE:
````


- Reranked 3: `ts-24.501-r18-v18.14.0-5.5.1.3.4-s1-c0008`
````text
in the Service area list IE in the REGISTRATION ACCEPT message. The UE, upon receiving a REGISTRATION ACCEPT message with new service area restrictions shall act as described in clause 5.3.5.

If the Service area list IE is not included in the REGISTRATION ACCEPT message, any tracking area in the registered PLMN and its equivalent PLMN(s) in the registration area, or in the registered SNPN, is considered as an allowed tracking area as described in clause 5.3.5.

The AMF shall include the MICO indication IE in the REGISTRATION ACCEPT message only if the MICO indication IE was included in the REGISTRATION REQUEST message, the AMF supports and accepts the use of MICO mode. If the AMF supports and accepts the use of MICO mode, the AMF may indicate "all PLMN registration area allocated" in the MICO indication IE in the REGISTRATION ACCEPT message. If "all PLMN registration area allocated" is indicated in the MICO indication IE, the AMF shall not assign and include the TAI list in the REGISTRATION ACCEPT message. If the REGISTRATION ACCEPT message includes an MICO indication IE indicating "all PLMN registration area allocated", the UE shall treat all TAIs in the current PLMN as a registration area and delete its old TAI list. If "strictly periodic registration timer supported" is indicated in the MICO indication IE in the REGISTRATION REQUEST message, the AMF may indicate "strictly periodic registration timer supported" in the MICO indication IE and may include the T3512 value IE in the REGISTRATION ACCEPT message. If the timer value received in T3512 IE is different from the already stored value of the timer T3512 and the timer T3512 is running, the UE shall restart T3512 with the new value received in the T3512 value IE.
````


- Reranked 4: `ts-24.501-r18-v18.14.0-4.23.5-s1-c0001`
````text
When a UE camps on a satellite NG-RAN cell, the UE may receive multiple TACs from the lower layers. The UE shall construct TAIs from the multiple TACs (i.e. concatenate the identity of the current PLMN and each of the TACs) and select a TAI as follows:

a)	if at least one TAI belongs to the current registration area of the UE, the UE shall select a TAI which belongs to the current registration area of the UE according to the followings.

If there are multiple TAIs which belong to the current registration area of the UE, the UE shall select a TAI as follows:

1)	if there is a TAI which belongs to the list of "allowed tracking area" (if any) and does not belong to the list of "non-allowed tracking areas" (if any), the UE shall select a TAI which belongs to the list of "allowed tracking area" (if any) and does not belong to the list of "non-allowed tracking areas" (if any). In this case, if there are multiple TAIs which belong to the list of "allowed tracking area" (if any) and does not belong to the list of "non-allowed tracking areas" (if any), then the UE shall consider each of these TAIs equal and select a TAI in an implementation-specific way (e.g. taking into account LADN service area information). If these multiple TAIs contain the previous current TAI, the current TAI can be left unchanged.
````


- Reranked 5: `ts-24.501-r18-v18.14.0-5.6.1.5-s1-c0019`
````text
3GPP access the UE shall perform a PLMN selection or SNPN selection according to 3GPP TS 23.122 [5], and for non-3GPP access the UE shall perform network selection as defined in 3GPP TS 24.502 [18].

If the message was received via 3GPP access and the UE is operating in single-registration mode, the UE shall handle the EMM parameters EMM state and EPS update status as specified in 3GPP TS 24.301 [15] for the case when the service request procedure is rejected with the EMM cause with the same value.

If the UE receives the Disaster return wait range IE in the SERVICE REJECT message and the UE supports MINT, the UE shall delete the disaster return wait range stored in the ME, if any, and store the disaster return wait range included in the Disaster return wait range IE in the ME.

#15	(No suitable cells in tracking area).

The UE shall enter the state 5GMM-REGISTERED.LIMITED-SERVICE.

If:

1)	the UE is not operating in SNPN access operation mode, the UE shall store the current TAI in the list of "5GS forbidden tracking areas for roaming" and remove the current TAI from the stored TAI list if present. If the SERVICE REJECT message is not integrity protected, the UE shall memorize the current TAI was stored in the list of "5GS forbidden tracking areas for roaming" for non-integrity protected NAS reject message; or
````


### Exact context sent to Groq


````text
{"question": "If the UE receives a Non-Allowed Area from the network, how does the Service Area Restriction rule treat a tracking area outside that list?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "5.3.5.2", "section_title": "3GPP access service area restrictions", "chunk_id": "ts-24.501-r18-v18.14.0-5.3.5.2-s1-c0001", "text": "The service area restrictions consist of tracking areas forming either an allowed area, or a non-allowed area. The tracking areas belong to the registered PLMN, its equivalent PLMNs in the registration area, or the registered SNPN. The allowed area can contain up to 16 tracking areas or include all tracking areas in the registered PLMN and its equivalent PLMN(s) in the registration area, or in the registered SNPN. The non-allowed area can contain up to 16 tracking areas. The network conveys the service area restrictions to the UE by including either an allowed area, or a non-allowed area, but not both, in the Service area list IE of a REGISTRATION ACCEPT message or a CONFIGURATION UPDATE COMMAND message.\n\nIf the network does not convey the service area restrictions to the UE in the Service area list IE of a REGISTRATION ACCEPT message, the UE shall treat all tracking areas in the registered PLMN, its equivalent PLMN(s) in the registration area, or in the registered SNPN, as allowed area and delete the stored list of \"allowed tracking areas\" or the stored list of \"non-allowed tracking areas\".\n\nWhen the UE receives a Service area list IE with an allowed area indication during a registration procedure or a generic UE configuration update procedure:\n\na)\tif the \"Type of list\" included in the Service area list IE does not indicate \"all TAIs belonging to the PLMNs in the registration area are allowed area\", the UE shall delete the old list of \"allowed tracking areas\" and store the tracking areas in the allowed area as the list of \"allowed tracking areas\". If the UE has a stored list of \"non-allowed tracking areas\", the UE shall delete that list; or"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "5.3.5.2", "section_title": "3GPP access service area restrictions", "chunk_id": "ts-24.501-r18-v18.14.0-5.3.5.2-s1-c0002", "text": "tracking areas\" and store the tracking areas in the allowed area as the list of \"allowed tracking areas\". If the UE has a stored list of \"non-allowed tracking areas\", the UE shall delete that list; or\n\nb)\tif the \"Type of list\" included in the Service area list IE indicates \"all TAIs belonging to the PLMNs in the registration area are allowed area\", the UE shall treat all tracking areas in the registered PLMN and its equivalent PLMN(s), or in the registered SNPN, as allowed area and delete the stored list of \"allowed tracking areas\" or the stored list of \"non-allowed tracking areas\".\n\nWhen the UE receives a Service area list IE with a non-allowed area indication during a registration procedure or a generic UE configuration update procedure, the UE shall delete the old list of \"non-allowed tracking areas\" and store the tracking areas in the non-allowed area as the list of \"non-allowed tracking areas\". If the UE has a stored list of \"allowed tracking areas\", the UE shall delete that list.\n\nIf the UE is successfully registered to a PLMN or SNPN and has a stored list of \"allowed tracking areas\":\n\na)\twhile the current TAI is in the list of \"allowed tracking areas\", the UE shall stay in, or enter, the state 5GMM-REGISTERED.NORMAL-SERVICE and is allowed to initiate any 5GMM and 5GSM procedures; and\n\nb)\twhile the UE is camped on a cell which is in the registration area, and the current TAI is not in the list of \"allowed tracking areas\", the UE shall enter the state 5GMM-REGISTERED.NON-ALLOWED-SERVICE, and:\n\n1)\tif the UE is in 5GMM-IDLE mode or 5GMM-IDLE mode with suspend indication over 3GPP access, the UE:"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "5.5.1.3.4", "section_title": "Mobility and periodic registration update accepted by the network", "chunk_id": "ts-24.501-r18-v18.14.0-5.5.1.3.4-s1-c0008", "text": "in the Service area list IE in the REGISTRATION ACCEPT message. The UE, upon receiving a REGISTRATION ACCEPT message with new service area restrictions shall act as described in clause 5.3.5.\n\nIf the Service area list IE is not included in the REGISTRATION ACCEPT message, any tracking area in the registered PLMN and its equivalent PLMN(s) in the registration area, or in the registered SNPN, is considered as an allowed tracking area as described in clause 5.3.5.\n\nThe AMF shall include the MICO indication IE in the REGISTRATION ACCEPT message only if the MICO indication IE was included in the REGISTRATION REQUEST message, the AMF supports and accepts the use of MICO mode. If the AMF supports and accepts the use of MICO mode, the AMF may indicate \"all PLMN registration area allocated\" in the MICO indication IE in the REGISTRATION ACCEPT message. If \"all PLMN registration area allocated\" is indicated in the MICO indication IE, the AMF shall not assign and include the TAI list in the REGISTRATION ACCEPT message. If the REGISTRATION ACCEPT message includes an MICO indication IE indicating \"all PLMN registration area allocated\", the UE shall treat all TAIs in the current PLMN as a registration area and delete its old TAI list. If \"strictly periodic registration timer supported\" is indicated in the MICO indication IE in the REGISTRATION REQUEST message, the AMF may indicate \"strictly periodic registration timer supported\" in the MICO indication IE and may include the T3512 value IE in the REGISTRATION ACCEPT message. If the timer value received in T3512 IE is different from the already stored value of the timer T3512 and the timer T3512 is running, the UE shall restart T3512 with the new value received in the T3512 value IE."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S4", "section_number": "4.23.5", "section_title": "Handling multiple tracking area codes from the lower layers", "chunk_id": "ts-24.501-r18-v18.14.0-4.23.5-s1-c0001", "text": "When a UE camps on a satellite NG-RAN cell, the UE may receive multiple TACs from the lower layers. The UE shall construct TAIs from the multiple TACs (i.e. concatenate the identity of the current PLMN and each of the TACs) and select a TAI as follows:\n\na)\tif at least one TAI belongs to the current registration area of the UE, the UE shall select a TAI which belongs to the current registration area of the UE according to the followings.\n\nIf there are multiple TAIs which belong to the current registration area of the UE, the UE shall select a TAI as follows:\n\n1)\tif there is a TAI which belongs to the list of \"allowed tracking area\" (if any) and does not belong to the list of \"non-allowed tracking areas\" (if any), the UE shall select a TAI which belongs to the list of \"allowed tracking area\" (if any) and does not belong to the list of \"non-allowed tracking areas\" (if any). In this case, if there are multiple TAIs which belong to the list of \"allowed tracking area\" (if any) and does not belong to the list of \"non-allowed tracking areas\" (if any), then the UE shall consider each of these TAIs equal and select a TAI in an implementation-specific way (e.g. taking into account LADN service area information). If these multiple TAIs contain the previous current TAI, the current TAI can be left unchanged."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S5", "section_number": "5.6.1.5", "section_title": "Service request procedure not accepted by the network", "chunk_id": "ts-24.501-r18-v18.14.0-5.6.1.5-s1-c0019", "text": "3GPP access the UE shall perform a PLMN selection or SNPN selection according to 3GPP TS 23.122 [5], and for non-3GPP access the UE shall perform network selection as defined in 3GPP TS 24.502 [18].\n\nIf the message was received via 3GPP access and the UE is operating in single-registration mode, the UE shall handle the EMM parameters EMM state and EPS update status as specified in 3GPP TS 24.301 [15] for the case when the service request procedure is rejected with the EMM cause with the same value.\n\nIf the UE receives the Disaster return wait range IE in the SERVICE REJECT message and the UE supports MINT, the UE shall delete the disaster return wait range stored in the ME, if any, and store the disaster return wait range included in the Disaster return wait range IE in the ME.\n\n#15\t(No suitable cells in tracking area).\n\nThe UE shall enter the state 5GMM-REGISTERED.LIMITED-SERVICE.\n\nIf:\n\n1)\tthe UE is not operating in SNPN access operation mode, the UE shall store the current TAI in the list of \"5GS forbidden tracking areas for roaming\" and remove the current TAI from the stored TAI list if present. If the SERVICE REJECT message is not integrity protected, the UE shall memorize the current TAI was stored in the list of \"5GS forbidden tracking areas for roaming\" for non-integrity protected NAS reject message; or"}]}
````


### Generated citations and resolved passages

- `[S2]` TS 24.501 V18.14.0 §5.3.5.2 3GPP access service area restrictions (`ts-24.501-r18-v18.14.0-5.3.5.2-s1-c0002`)
````text
tracking areas" and store the tracking areas in the allowed area as the list of "allowed tracking areas". If the UE has a stored list of "non-allowed tracking areas", the UE shall delete that list; or

b)	if the "Type of list" included in the Service area list IE indicates "all TAIs belonging to the PLMNs in the registration area are allowed area", the UE shall treat all tracking areas in the registered PLMN and its equivalent PLMN(s), or in the registered SNPN, as allowed area and delete the stored list of "allowed tracking areas" or the stored list of "non-allowed tracking areas".

When the UE receives a Service area list IE with a non-allowed area indication during a registration procedure or a generic UE configuration update procedure, the UE shall delete the old list of "non-allowed tracking areas" and store the tracking areas in the non-allowed area as the list of "non-allowed tracking areas". If the UE has a stored list of "allowed tracking areas", the UE shall delete that list.

If the UE is successfully registered to a PLMN or SNPN and has a stored list of "allowed tracking areas":

a)	while the current TAI is in the list of "allowed tracking areas", the UE shall stay in, or enter, the state 5GMM-REGISTERED.NORMAL-SERVICE and is allowed to initiate any 5GMM and 5GSM procedures; and

b)	while the UE is camped on a cell which is in the registration area, and the current TAI is not in the list of "allowed tracking areas", the UE shall enter the state 5GMM-REGISTERED.NON-ALLOWED-SERVICE, and:

1)	if the UE is in 5GMM-IDLE mode or 5GMM-IDLE mode with suspend indication over 3GPP access, the UE:
````


### Reviewer fields

-   Correctness (0--2): **0** --- The answer abstains instead of giving
    the expected rule that a tracking area outside the received
    Non-Allowed Area is treated as allowed for this restriction.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- "store the tracking areas in the
        non-allowed area" and delete the previously stored allowed-area
        list.
    -   C2 \[partially supported\] --- The supplied excerpts do not
        explicitly state the treatment of a TAI outside the non-allowed
        list; that supports a limitation of the retrieved context, not a
        conclusion about the entire specification.
    -   C3 \[supported\] --- The statement that the retrieved excerpts
        are insufficient is accurate for the passages actually supplied
        to the model.
-   Fully supported claims / total claims: **2/3 fully supported; 1/3
    partially supported**.
-   Citation review (claim, citation, label, evidence):
    -   \[S2\] \[partially supported\] --- It supports storing the
        non-allowed list and deleting the old allowed list, but does not
        establish the outside-list rule.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question; this is an evidence-retrieval/context failure,
    not a valid outside-corpus abstention.
-   Unsupported information or fabricated citations: The broad statement
    that the rule is "not defined" is not established by the retrieved
    excerpts.
-   Reviewer comments: The model correctly describes what its context
    contains but fails to answer an answerable corpus question. The
    expected TS 23.501 evidence was not retrieved into the final
    context.

## A07 — Which five PDU session types are defined in the 5G system architecture?

Category: `ts_23_501`

### Reference answer

IPv4, IPv6, IPv4v6, Ethernet, and Unstructured.

### Expected answer points

- The five types are IPv4, IPv6, IPv4v6, Ethernet, and Unstructured. (`ts-23.501-r18-v18.12.0-5.6.1-s1-c0003`)

### Expected citations

- TS 23.501 V18.12.0 §5.6.1 Overview (`ts-23.501-r18-v18.12.0-5.6.1-s1-c0003`)

### Actual generated answer


````text
The specification defines five PDU Session types: IPv4, IPv6, IPv4v6, Ethernet, and Unstructured [S1].
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `A07`.

- Reranked 1: `ts-23.501-r18-v18.12.0-5.6.1-s1-c0003`
````text
i.e. supports the exchange of a single type of PDU requested by the UE at the establishment of the PDU Session. The following PDU Session types are defined: IPv4, IPv6, IPv4v6, Ethernet, Unstructured.

PDU Sessions are established (upon UE request), modified (upon UE and 5GC request) and released (upon UE and 5GC request) using NAS SM signalling exchanged over N1 between the UE and the SMF. Upon request from an Application Server, the 5GC is able to trigger a specific application in the UE. When receiving that trigger message, the UE shall pass it to the identified application in the UE. The identified application in the UE may establish a PDU Session to a specific DNN, see clause 4.4.5.

SMF may support PDU Sessions for LADN where the access to a DN is only available in a specific LADN service area. This is further defined in clause 5.6.5.

SMF may support PDU Sessions for a 5G VN group which offers a virtual data network capable of supporting 5G LAN-type service over the 5G system. This is further defined in clause 5.8.2.13.

The SMF is responsible of checking whether the UE requests are compliant with the user subscription. For this purpose, it retrieves and requests to receive update notifications on SMF level subscription data from the UDM. Such data may indicate per DNN and per S-NSSAI of the HPLMN:

-	The allowed PDU Session Types and the default PDU Session Type.

-	The allowed SSC modes and the default SSC mode.

-	QoS Information (refer to clause 5.7): the subscribed Session-AMBR, Default 5QI and Default ARP.

-	The IP Index information.

-	The static IP address/prefix.

-	The subscribed User Plane Security Policy.
````


- Reranked 2: `ts-23.501-r18-v18.12.0-5.6.9.1-s1-c0001`
````text
The support for session and service continuity in 5G System architecture enables to address the various continuity requirements of different applications/services for the UE. The 5G System supports different session and service continuity (SSC) modes defined in this clause. The SSC mode associated with a PDU Session does not change during the lifetime of a PDU Session. The following three modes are specified with further details provided in the next clause:

-	With SSC mode 1, the network preserves the connectivity service provided to the UE. For the case of PDU Session of IPv4 or IPv6 or IPv4v6 type, the IP address is preserved.

-	With SSC mode 2, the network may release the connectivity service delivered to the UE and release the corresponding PDU Session(s). For the case of IPv4 or IPv6 or IPv4v6 type, the release of the PDU Session induces the release of IP address(es) that had been allocated to the UE.

-	With SSC mode 3, changes to the user plane can be visible to the UE, while the network ensures that the UE suffers no loss of connectivity. A connection through new PDU Session Anchor point is established before the previous connection is terminated in order to allow for better service continuity. For the case of IPv4 or IPv6 or IPv4v6 type, the IP address is not preserved in this mode when the PDU Session Anchor changes.

NOTE:	In this Release of the specification, the addition/removal procedure of additional PDU Session Anchor in a PDU Session for local access to a DN is independent from the SSC mode of the PDU Session.
````


- Reranked 3: `ts-23.501-r18-v18.12.0-5.29.3-s1-c0001`
````text
Session management as defined for 5GS in clause 5.6 is applicable to 5G-VN-type services with the following clarification and enhancement:

-	A UE gets access to 5G LAN-type services via a PDU Session of IP PDU Session type or Ethernet PDU Session type.

-	A PDU Session provides access to one and only one 5G VN group. The PDU Sessions accessing to a certain 5G VN group should all anchor at the same network, i.e. the common home network of 5G VN group members.

-	A DNN and S-NSSAI is associated with a 5G VN group.

-	A dedicated SMF, a dedicated SMF Set or multiple SMF (Sets) can be responsible for all the PDU Sessions for communication of a certain 5G VN group. Multiple SMF (Sets) may apply for a 5G VN group extended over a large area, bigger than the service area of any SMF Set serving the DNN/S-NSSAI of the 5G VN group. SMF selection is described in clause 6.3.2.

NOTE 1:	If a dedicated SMF (Set) is used to serve a 5G VN, the network is configured so that the same SMF (Set) is always selected for a certain 5G VN group, e.g. only one SMF, or SMFs in one SMF Set, registers on the NRF with the DNN/S-NSSAI used for a given 5G VN group.

NOTE 2:	Having a dedicated SMF serving a 5G VN does not contradict that redundancy solutions can be used to achieve high availability. If SMF Set(s) serve the 5G VN group, high availability is achieved by the set functionality.

-	In the case that more than one SMF sets or SMF instances in a SMF Set are responsible for all the PDU Sessions for communication of a certain 5G VN group to enable SMF redundancy for reliability of the 5G VN group communication:

-	The associations between one or more SMF Sets and the DNN, S-NSSAI of the associated 5G VN group is registered and discovered in NRF.
````


- Reranked 4: `ts-23.501-r18-v18.12.0-5.29.3-s1-c0003`
````text
and service continuity SSC mode 1, SSC mode 2 and SSC mode 3 as described in clause 5.6.9 are applicable to N6-based traffic forwarding of 5G VN communication within the associated 5G VN group.

-	A PDU Session provides unicast, broadcast and multicast communication for the DNN and S-NSSAI associated to a 5G VN group. The PSA UPF determines whether the communication is for unicast, broadcast or multicast based on the destination address of the received data and performs unicast, broadcast or multicast communication handling.

-	During the PDU Session Establishment procedure, the SMF retrieves SM subscription data related to 5G-VN type service from the UDM as part of the UE subscription data for the DNN and S-NSSAI.

-	In order to realize N19 traffic routing in the case that a single SMF (or single SMF Set) is serving the 5G VN, the SMF (or SMF Set) correlates PDU sessions established to the same 5G VN group and uses this to configure the UPF with the group level N4-session including packet detection and forwarding rules for N19 tunnelling forwarding.

NOTE 3:	In the case of a SMF Set serving a 5G VN, implementation dependent mechanism can be used between SMF(s) that are part of a SMF Set to control the N19 configuration.

-	In order to realize N6/N19 traffic routing between PSA UPFs in case multiple SMF Sets are serving the 5G VN, traffic forwarding between UPFs belonging to different SMF (Set)s can be realized via User Plane tunnels that are configured using OAM between UPFs served by different SMF (Set)s. How to implement the user plane tunnels and traffic forwarding configured between these UPFs is up to network implementation and deployment and is out of scope of this specification.
````


- Reranked 5: `ts-23.501-r18-v18.12.0-8.3.1-s1-c0001`
````text
This clause illustrates the protocol stack for the User plane transport related with a PDU Session.

Legend:

-	PDU layer: This layer corresponds to the PDU carried between the UE and the DN over the PDU Session. When the PDU Session Type is IPv4 or IPv6 or IPv4v6, it corresponds to IPv4 packets or IPv6 packets or both of them; When the PDU Session Type is Ethernet, it corresponds to Ethernet frames; etc.

-	GPRS Tunnelling Protocol for the user plane (GTP‑U): This protocol supports tunnelling user data over N3 (i.e. between the 5G-AN node and the UPF) and N9 (i.e. between different UPFs of the 5GC) in the backbone network, details see TS 29.281 [75]. GTP shall encapsulate all end user PDUs. It provides encapsulation on a per PDU Session level. This layer carries also the marking associated with a QoS Flow defined in clause 5.7. This protocol is also used on N4 interface as defined in TS 29.244 [65].

Figure 8.3.1-1: User Plane Protocol Stack

-	5G-AN protocol stack: This set of protocols/layers depends on the AN:

-	When the 5G-AN is a 3GPP NG-RAN, these protocols/layers are defined in TS 38.401 [42]. The radio protocol between the UE and the 5G-AN node (eNodeB or gNodeB) is specified in TS 36.300 [30] and TS 38.300 [27].

-	When the AN is an Untrusted non 3GPP access to 5GC the 5G-AN interfaces with the 5GC at a N3IWF defined in clause 4.3.2 and the 5G-AN protocol stack is defined in clause 8.3.2.

-	UDP/IP: These are the backbone network protocols.

NOTE 1:	The number of UPF in the data path is not constrained by 3GPP specifications: there may be in the data path of a PDU Session 0, 1 or multiple UPF that do not support a PDU Session Anchor functionality for this PDU Session.

NOTE 2:	The "non PDU Session Anchor" UPF depicted in the Figure 8.3.1-1 is optional.
````


### Exact context sent to Groq


````text
{"question": "Which five PDU session types are defined in the 5G system architecture?", "sources": [{"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S1", "section_number": "5.6.1", "section_title": "Overview", "chunk_id": "ts-23.501-r18-v18.12.0-5.6.1-s1-c0003", "text": "i.e. supports the exchange of a single type of PDU requested by the UE at the establishment of the PDU Session. The following PDU Session types are defined: IPv4, IPv6, IPv4v6, Ethernet, Unstructured.\n\nPDU Sessions are established (upon UE request), modified (upon UE and 5GC request) and released (upon UE and 5GC request) using NAS SM signalling exchanged over N1 between the UE and the SMF. Upon request from an Application Server, the 5GC is able to trigger a specific application in the UE. When receiving that trigger message, the UE shall pass it to the identified application in the UE. The identified application in the UE may establish a PDU Session to a specific DNN, see clause 4.4.5.\n\nSMF may support PDU Sessions for LADN where the access to a DN is only available in a specific LADN service area. This is further defined in clause 5.6.5.\n\nSMF may support PDU Sessions for a 5G VN group which offers a virtual data network capable of supporting 5G LAN-type service over the 5G system. This is further defined in clause 5.8.2.13.\n\nThe SMF is responsible of checking whether the UE requests are compliant with the user subscription. For this purpose, it retrieves and requests to receive update notifications on SMF level subscription data from the UDM. Such data may indicate per DNN and per S-NSSAI of the HPLMN:\n\n-\tThe allowed PDU Session Types and the default PDU Session Type.\n\n-\tThe allowed SSC modes and the default SSC mode.\n\n-\tQoS Information (refer to clause 5.7): the subscribed Session-AMBR, Default 5QI and Default ARP.\n\n-\tThe IP Index information.\n\n-\tThe static IP address/prefix.\n\n-\tThe subscribed User Plane Security Policy."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S2", "section_number": "5.6.9.1", "section_title": "General", "chunk_id": "ts-23.501-r18-v18.12.0-5.6.9.1-s1-c0001", "text": "The support for session and service continuity in 5G System architecture enables to address the various continuity requirements of different applications/services for the UE. The 5G System supports different session and service continuity (SSC) modes defined in this clause. The SSC mode associated with a PDU Session does not change during the lifetime of a PDU Session. The following three modes are specified with further details provided in the next clause:\n\n-\tWith SSC mode 1, the network preserves the connectivity service provided to the UE. For the case of PDU Session of IPv4 or IPv6 or IPv4v6 type, the IP address is preserved.\n\n-\tWith SSC mode 2, the network may release the connectivity service delivered to the UE and release the corresponding PDU Session(s). For the case of IPv4 or IPv6 or IPv4v6 type, the release of the PDU Session induces the release of IP address(es) that had been allocated to the UE.\n\n-\tWith SSC mode 3, changes to the user plane can be visible to the UE, while the network ensures that the UE suffers no loss of connectivity. A connection through new PDU Session Anchor point is established before the previous connection is terminated in order to allow for better service continuity. For the case of IPv4 or IPv6 or IPv4v6 type, the IP address is not preserved in this mode when the PDU Session Anchor changes.\n\nNOTE:\tIn this Release of the specification, the addition/removal procedure of additional PDU Session Anchor in a PDU Session for local access to a DN is independent from the SSC mode of the PDU Session."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S3", "section_number": "5.29.3", "section_title": "PDU Session management", "chunk_id": "ts-23.501-r18-v18.12.0-5.29.3-s1-c0001", "text": "Session management as defined for 5GS in clause 5.6 is applicable to 5G-VN-type services with the following clarification and enhancement:\n\n-\tA UE gets access to 5G LAN-type services via a PDU Session of IP PDU Session type or Ethernet PDU Session type.\n\n-\tA PDU Session provides access to one and only one 5G VN group. The PDU Sessions accessing to a certain 5G VN group should all anchor at the same network, i.e. the common home network of 5G VN group members.\n\n-\tA DNN and S-NSSAI is associated with a 5G VN group.\n\n-\tA dedicated SMF, a dedicated SMF Set or multiple SMF (Sets) can be responsible for all the PDU Sessions for communication of a certain 5G VN group. Multiple SMF (Sets) may apply for a 5G VN group extended over a large area, bigger than the service area of any SMF Set serving the DNN/S-NSSAI of the 5G VN group. SMF selection is described in clause 6.3.2.\n\nNOTE 1:\tIf a dedicated SMF (Set) is used to serve a 5G VN, the network is configured so that the same SMF (Set) is always selected for a certain 5G VN group, e.g. only one SMF, or SMFs in one SMF Set, registers on the NRF with the DNN/S-NSSAI used for a given 5G VN group.\n\nNOTE 2:\tHaving a dedicated SMF serving a 5G VN does not contradict that redundancy solutions can be used to achieve high availability. If SMF Set(s) serve the 5G VN group, high availability is achieved by the set functionality.\n\n-\tIn the case that more than one SMF sets or SMF instances in a SMF Set are responsible for all the PDU Sessions for communication of a certain 5G VN group to enable SMF redundancy for reliability of the 5G VN group communication:\n\n-\tThe associations between one or more SMF Sets and the DNN, S-NSSAI of the associated 5G VN group is registered and discovered in NRF."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S4", "section_number": "5.29.3", "section_title": "PDU Session management", "chunk_id": "ts-23.501-r18-v18.12.0-5.29.3-s1-c0003", "text": "and service continuity SSC mode 1, SSC mode 2 and SSC mode 3 as described in clause 5.6.9 are applicable to N6-based traffic forwarding of 5G VN communication within the associated 5G VN group.\n\n-\tA PDU Session provides unicast, broadcast and multicast communication for the DNN and S-NSSAI associated to a 5G VN group. The PSA UPF determines whether the communication is for unicast, broadcast or multicast based on the destination address of the received data and performs unicast, broadcast or multicast communication handling.\n\n-\tDuring the PDU Session Establishment procedure, the SMF retrieves SM subscription data related to 5G-VN type service from the UDM as part of the UE subscription data for the DNN and S-NSSAI.\n\n-\tIn order to realize N19 traffic routing in the case that a single SMF (or single SMF Set) is serving the 5G VN, the SMF (or SMF Set) correlates PDU sessions established to the same 5G VN group and uses this to configure the UPF with the group level N4-session including packet detection and forwarding rules for N19 tunnelling forwarding.\n\nNOTE 3:\tIn the case of a SMF Set serving a 5G VN, implementation dependent mechanism can be used between SMF(s) that are part of a SMF Set to control the N19 configuration.\n\n-\tIn order to realize N6/N19 traffic routing between PSA UPFs in case multiple SMF Sets are serving the 5G VN, traffic forwarding between UPFs belonging to different SMF (Set)s can be realized via User Plane tunnels that are configured using OAM between UPFs served by different SMF (Set)s. How to implement the user plane tunnels and traffic forwarding configured between these UPFs is up to network implementation and deployment and is out of scope of this specification."}]}
````


### Generated citations and resolved passages

- `[S1]` TS 23.501 V18.12.0 §5.6.1 Overview (`ts-23.501-r18-v18.12.0-5.6.1-s1-c0003`)
````text
i.e. supports the exchange of a single type of PDU requested by the UE at the establishment of the PDU Session. The following PDU Session types are defined: IPv4, IPv6, IPv4v6, Ethernet, Unstructured.

PDU Sessions are established (upon UE request), modified (upon UE and 5GC request) and released (upon UE and 5GC request) using NAS SM signalling exchanged over N1 between the UE and the SMF. Upon request from an Application Server, the 5GC is able to trigger a specific application in the UE. When receiving that trigger message, the UE shall pass it to the identified application in the UE. The identified application in the UE may establish a PDU Session to a specific DNN, see clause 4.4.5.

SMF may support PDU Sessions for LADN where the access to a DN is only available in a specific LADN service area. This is further defined in clause 5.6.5.

SMF may support PDU Sessions for a 5G VN group which offers a virtual data network capable of supporting 5G LAN-type service over the 5G system. This is further defined in clause 5.8.2.13.

The SMF is responsible of checking whether the UE requests are compliant with the user subscription. For this purpose, it retrieves and requests to receive update notifications on SMF level subscription data from the UDM. Such data may indicate per DNN and per S-NSSAI of the HPLMN:

-	The allowed PDU Session Types and the default PDU Session Type.

-	The allowed SSC modes and the default SSC mode.

-	QoS Information (refer to clause 5.7): the subscribed Session-AMBR, Default 5QI and Default ARP.

-	The IP Index information.

-	The static IP address/prefix.

-	The subscribed User Plane Security Policy.
````


### Reviewer fields

-   Correctness (0--2): **2** --- All five PDU session types are listed
    correctly.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- "IPv4, IPv6, IPv4v6, Ethernet,
        Unstructured."
-   Fully supported claims / total claims: **1/1 (100%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S1\] \[supported\] --- §5.6.1 directly lists all five PDU
        Session types.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: None.
-   Reviewer comments: Exact, complete answer.

## A08 — What does the Packet Delay Budget bound, and between which two endpoints is it defined?

Category: `ts_23_501`

### Reference answer

It bounds the time a packet may be delayed between the UE and the N6 termination point at the UPF.

### Expected answer points

- The Packet Delay Budget bounds packet delay. (`ts-23.501-r18-v18.12.0-5.7.3.4-s1-c0001`)
- The endpoints are the UE and the N6 termination point at the UPF. (`ts-23.501-r18-v18.12.0-5.7.3.4-s1-c0001`)

### Expected citations

- TS 23.501 V18.12.0 §5.7.3.4 Packet Delay Budget (`ts-23.501-r18-v18.12.0-5.7.3.4-s1-c0001`)

### Actual generated answer


````text
The Packet Delay Budget (PDB) defines an upper bound for the time that a packet may be delayed between the UE and the N6 termination point at the UPF [S1].
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `A08`.

- Reranked 1: `ts-23.501-r18-v18.12.0-5.7.3.4-s1-c0001`
````text
The Packet Delay Budget (PDB) defines an upper bound for the time that a packet may be delayed between the UE and the N6 termination point at the UPF. The PDB applies to the DL packet received by the UPF over the N6 interface and to the UL packet sent by the UE. For a certain 5QI the value of the PDB is the same in UL and DL. In the case of 3GPP access, the PDB is used to support the configuration of scheduling and link layer functions (e.g. the setting of scheduling priority weights and HARQ target operating points). For GBR QoS Flows using the Delay-critical resource type, a packet delayed more than PDB is counted as lost if the data burst is not exceeding the MDBV within the period of PDB and the QoS Flow is not exceeding the GFBR. For GBR QoS Flows with GBR resource type not exceeding GFBR, 98 percent of the packets shall not experience a delay exceeding the 5QI's PDB.

The 5G Access Network Packet Delay Budget (5G-AN PDB) is determined by subtracting a static value for the Core Network Packet Delay Budget (CN PDB), which represents the delay between any N6 termination point at the UPF (for any UPF that may possibly be selected for the PDU Session) and the 5G-AN from a given PDB.

NOTE 1:	For a standardized 5QI, the static value for the CN PDB is specified in the QoS characteristics Table 5.7.4-1.

NOTE 2:	For a non-standardized 5QI, the static value for the CN PDB is homogeneously configured in the network.
````


- Reranked 2: `ts-23.501-r18-v18.12.0-5.7.7.2-s1-c0001`
````text
The PDU Set Delay Budget (PSDB) defines an upper bound for the delay that a PDU Set may experience for the transfer between the UE and the N6 termination point at the UPF, i.e. the duration between the reception time of the first PDU (at the N6 termination point for DL or the UE for UL) and the time when all PDUs of a PDU Set have been successfully received (at the UE for DL or N6 termination point for UL). The DL PSDB applies to the DL PDU Set received by the PSA UPF over the N6 interface and the UL PSDB applies to the UL PDU Set sent by the UE.

NOTE 1:	To enable support for PSDB, it is required that a maximum inter arrival time between the first received PDU and the last received PDU of a PDU Set complies with SLA. This maximum inter arrival time does not exceed PSDB. NG-RAN behaviour when the SLA is not fulfilled is out of scope of this specification.

A QoS Flow is associated with at most one PSDB value per direction. PSDB is an optional parameter that may be provided by the PCF. The provided PSDB can be used by the NG-RAN to support the configuration of scheduling and link layer functions.

When the PSDB is available, the UL and/or DL PSDB supersedes the PDB in the respective direction for the given QoS Flow in the NG-RAN.

NOTE 2:	See clause 5.7.7.1 for dependency between PDU Set QoS parameters.

The AN PSDB is derived at NG-RAN by subtracting CN PDB (as described in clause 5.7.3.4) from the PSDB.
````


- Reranked 3: `ts-23.501-r18-v18.12.0-5.7.3.4-s1-c0004`
````text
QoS Flows should be prepared to experience congestion-related packet drops and delays. In uncongested scenarios, 98 percent of the packets should not experience a delay exceeding the 5QI's PDB.

The PDB for Non-GBR and GBR resource types denotes a "soft upper bound" in the sense that an "expired" packet, e.g. a link layer SDU that has exceeded the PDB, does not need to be discarded and is not added to the PER. However, for a Delay-critical GBR resource type, packets delayed more than the PDB are added to the PER and can be discarded or delivered depending on local decision.
````


- Reranked 4: `ts-23.501-r18-v18.12.0-5.7.4-s1-c0006`
````text
Table 5.7.4-1: Standardized 5QI to QoS characteristics mapping
| NOTE 1:	A packet which is delayed more than PDB is not counted as lost, thus not included in the PER.\nNOTE 2:	It is required that default MDBV is supported by a PLMN supporting the related 5QIs.\nNOTE 3:	The Maximum Transfer Unit (MTU) size considerations in clause 9.3 and Annex J are also applicable. IP fragmentation may have impacts to CN PDB and details are provided in clause 5.6.10.\nNOTE 4:	A static value for the CN PDB of 1 ms for the delay between a UPF terminating N6 and a 5G-AN should be subtracted from a given PDB to derive the packet delay budget that applies to the radio interface. When a dynamic CN PDB is used, see clause 5.7.3.4.\nNOTE 5:	A static value for the CN PDB of 2 ms for the delay between a UPF terminating N6 and a 5G-AN should be subtracted from a given PDB to derive the packet delay budget that applies to the radio interface. When a dynamic CN PDB is used, see clause 5.7.3.4.\nNOTE 6:	A static value for the CN PDB of 5 ms for the delay between a UPF terminating N6 and a 5G-AN should be subtracted from a given PDB to derive the packet delay budget that applies to the radio interface. When a dynamic CN PDB is used, see clause 5.7.3.4.\nNOTE 7:	For Mission Critical services, it may be assumed that the UPF terminating N6 is located "close" to the 5G_AN (roughly 10 ms) and is not normally used in a long distance, home routed roaming situation. Hence a static value for the CN PDB of 10 ms for the delay between a UPF terminating N6 and a 5G_AN should be subtracted from this PDB to derive the packet delay budget that applies to the radio interface.\nNOTE 8:	In RRC_IDLE, RRC_INACTIVE and RRC_CONNECTED mode, the PDB requirement for these 5QIs can be relaxed (but not to a value greater than 320 ms) for the first packet(s) in a downlink data or signalling burst in order to permit reasonable battery saving (DRX) techniques.\nNOTE 9:	It is expected that 5QI-65 and 5QI-69 are used together to provide Mission Critical Push to Talk service (e.g. 5QI-5 is not used for signalling). It is expected that the amount of traffic per UE will be similar or less compared to the IMS signalling.\nNOTE 10:	In RRC_IDLE, RRC_INACTIVE and RRC_CONNECTED mode, the PDB requirement for these 5QIs can be relaxed for the first packet(s) in a downlink data or signalling burst in order to permit battery saving (DRX) techniques.\nNOTE 11:	In RRC_IDLE and RRC_INACTIVE mode, the PDB requirement for these 5QIs can be relaxed for the first packet(s) in a downlink data or signalling burst in order to permit battery saving (DRX) techniques.\nNOTE 12:	This 5QI value can only be assigned upon request from the network side. The UE and any application running on the UE is not allowed to request this 5QI value.\nNOTE 13:	A static value for the CN PDB of 20 ms for the delay between a UPF terminating N6 and a 5G-AN should be subtracted from a given PDB to derive the packet delay budget that applies to the radio interface.\nNOTE 14:	This 5QI is only used for transmission of V2X messages as defined in TS 23.287 [121] and transmission of A2X messages as defined in TS 23.256 [136].\nNOTE 15:	For "live" uplink streaming (see TS 26.238 [76]), guidelines for PDB values of the different 5QIs correspond to the latency configurations defined in TR 26.939 [77]. In order to support higher latency reliable streaming services (above 500ms PDB), if different PDB and PER combinations are needed these configurations will have to use non-standardised 5QIs.\nNOTE 16:	These services are expected to need much larger MDBV values to be signalled to the RAN. Support for such larger MDBV values with low latency and high reliability is likely to require a suitable RAN configuration, for which, the simulation scenarios in TR 38.824 [112] may contain some guidance.\nNOTE 17:	The worst case one way propagation delay for GEO satellite is expected to be ~270ms,~21 ms for LEO at 1200km and 13 ms for LEO at 600km. The UL scheduling delay that needs to be added is also typically two way propagation delay e.g. ~540ms for GEO, ~42ms for LEO at 1200km and ~26 ms for LEO at 600km. Based on that, the 5G-AN Packet delay budget is not applicable for 5QIs that require 5G-AN PDB lower than the sum of these values when the specific types of satellite access are used (see TS 38.300 [27]). 5QI-10 can accommodate the worst case PDB for GEO satellite type. |  |  |  |  |  |  |  |
````


- Reranked 5: `ts-23.501-r18-v18.12.0-5.7.3.4-s1-c0002`
````text
the static value for the CN PDB is specified in the QoS characteristics Table 5.7.4-1.

NOTE 2:	For a non-standardized 5QI, the static value for the CN PDB is homogeneously configured in the network.

For GBR QoS Flows using the Delay-critical resource type, in order to obtain a more accurate delay budget PDB available for the NG-RAN, a dynamic value for the CN PDB, which represents the delay between the UPF terminating N6 for the QoS Flow and the 5G-AN, can be used. If used for a QoS Flow, the NG-RAN shall apply the dynamic value for the CN PDB instead of the static value for the CN PDB (which is only related to the 5QI). Different dynamic value for CN PDB may be configured per uplink and downlink direction.

NOTE 3:	The configuration of transport network on CN tunnel can be different per UL and DL, which can be different value for CN PDB per UL and DL.

NOTE 4:	It is expected that the UPF deployment ensures that the dynamic value for the CN PDB is not larger than the static value for the CN PDB. This avoids that the functionality that is based on the 5G-AN PDB (e.g. MDBV, NG-RAN scheduler) has to handle an unexpected value.

The dynamic value for the CN PDB of a Delay-critical GBR 5QI may be configured in the network in two ways:

-	Configured in each NG-RAN node, based on a variety of inputs such as different IP address(es) or TEID range of UPF terminating the N3 tunnel and based on different combinations of PSA UPF to NG-RAN under consideration of any potential I-UPF, etc;
````


### Exact context sent to Groq


````text
{"question": "What does the Packet Delay Budget bound, and between which two endpoints is it defined?", "sources": [{"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S1", "section_number": "5.7.3.4", "section_title": "Packet Delay Budget", "chunk_id": "ts-23.501-r18-v18.12.0-5.7.3.4-s1-c0001", "text": "The Packet Delay Budget (PDB) defines an upper bound for the time that a packet may be delayed between the UE and the N6 termination point at the UPF. The PDB applies to the DL packet received by the UPF over the N6 interface and to the UL packet sent by the UE. For a certain 5QI the value of the PDB is the same in UL and DL. In the case of 3GPP access, the PDB is used to support the configuration of scheduling and link layer functions (e.g. the setting of scheduling priority weights and HARQ target operating points). For GBR QoS Flows using the Delay-critical resource type, a packet delayed more than PDB is counted as lost if the data burst is not exceeding the MDBV within the period of PDB and the QoS Flow is not exceeding the GFBR. For GBR QoS Flows with GBR resource type not exceeding GFBR, 98 percent of the packets shall not experience a delay exceeding the 5QI's PDB.\n\nThe 5G Access Network Packet Delay Budget (5G-AN PDB) is determined by subtracting a static value for the Core Network Packet Delay Budget (CN PDB), which represents the delay between any N6 termination point at the UPF (for any UPF that may possibly be selected for the PDU Session) and the 5G-AN from a given PDB.\n\nNOTE 1:\tFor a standardized 5QI, the static value for the CN PDB is specified in the QoS characteristics Table 5.7.4-1.\n\nNOTE 2:\tFor a non-standardized 5QI, the static value for the CN PDB is homogeneously configured in the network."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S2", "section_number": "5.7.7.2", "section_title": "PDU Set Delay Budget", "chunk_id": "ts-23.501-r18-v18.12.0-5.7.7.2-s1-c0001", "text": "The PDU Set Delay Budget (PSDB) defines an upper bound for the delay that a PDU Set may experience for the transfer between the UE and the N6 termination point at the UPF, i.e. the duration between the reception time of the first PDU (at the N6 termination point for DL or the UE for UL) and the time when all PDUs of a PDU Set have been successfully received (at the UE for DL or N6 termination point for UL). The DL PSDB applies to the DL PDU Set received by the PSA UPF over the N6 interface and the UL PSDB applies to the UL PDU Set sent by the UE.\n\nNOTE 1:\tTo enable support for PSDB, it is required that a maximum inter arrival time between the first received PDU and the last received PDU of a PDU Set complies with SLA. This maximum inter arrival time does not exceed PSDB. NG-RAN behaviour when the SLA is not fulfilled is out of scope of this specification.\n\nA QoS Flow is associated with at most one PSDB value per direction. PSDB is an optional parameter that may be provided by the PCF. The provided PSDB can be used by the NG-RAN to support the configuration of scheduling and link layer functions.\n\nWhen the PSDB is available, the UL and/or DL PSDB supersedes the PDB in the respective direction for the given QoS Flow in the NG-RAN.\n\nNOTE 2:\tSee clause 5.7.7.1 for dependency between PDU Set QoS parameters.\n\nThe AN PSDB is derived at NG-RAN by subtracting CN PDB (as described in clause 5.7.3.4) from the PSDB."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S3", "section_number": "5.7.3.4", "section_title": "Packet Delay Budget", "chunk_id": "ts-23.501-r18-v18.12.0-5.7.3.4-s1-c0004", "text": "QoS Flows should be prepared to experience congestion-related packet drops and delays. In uncongested scenarios, 98 percent of the packets should not experience a delay exceeding the 5QI's PDB.\n\nThe PDB for Non-GBR and GBR resource types denotes a \"soft upper bound\" in the sense that an \"expired\" packet, e.g. a link layer SDU that has exceeded the PDB, does not need to be discarded and is not added to the PER. However, for a Delay-critical GBR resource type, packets delayed more than the PDB are added to the PER and can be discarded or delivered depending on local decision."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S4", "section_number": "5.7.3.4", "section_title": "Packet Delay Budget", "chunk_id": "ts-23.501-r18-v18.12.0-5.7.3.4-s1-c0002", "text": "the static value for the CN PDB is specified in the QoS characteristics Table 5.7.4-1.\n\nNOTE 2:\tFor a non-standardized 5QI, the static value for the CN PDB is homogeneously configured in the network.\n\nFor GBR QoS Flows using the Delay-critical resource type, in order to obtain a more accurate delay budget PDB available for the NG-RAN, a dynamic value for the CN PDB, which represents the delay between the UPF terminating N6 for the QoS Flow and the 5G-AN, can be used. If used for a QoS Flow, the NG-RAN shall apply the dynamic value for the CN PDB instead of the static value for the CN PDB (which is only related to the 5QI). Different dynamic value for CN PDB may be configured per uplink and downlink direction.\n\nNOTE 3:\tThe configuration of transport network on CN tunnel can be different per UL and DL, which can be different value for CN PDB per UL and DL.\n\nNOTE 4:\tIt is expected that the UPF deployment ensures that the dynamic value for the CN PDB is not larger than the static value for the CN PDB. This avoids that the functionality that is based on the 5G-AN PDB (e.g. MDBV, NG-RAN scheduler) has to handle an unexpected value.\n\nThe dynamic value for the CN PDB of a Delay-critical GBR 5QI may be configured in the network in two ways:\n\n-\tConfigured in each NG-RAN node, based on a variety of inputs such as different IP address(es) or TEID range of UPF terminating the N3 tunnel and based on different combinations of PSA UPF to NG-RAN under consideration of any potential I-UPF, etc;"}]}
````


### Generated citations and resolved passages

- `[S1]` TS 23.501 V18.12.0 §5.7.3.4 Packet Delay Budget (`ts-23.501-r18-v18.12.0-5.7.3.4-s1-c0001`)
````text
The Packet Delay Budget (PDB) defines an upper bound for the time that a packet may be delayed between the UE and the N6 termination point at the UPF. The PDB applies to the DL packet received by the UPF over the N6 interface and to the UL packet sent by the UE. For a certain 5QI the value of the PDB is the same in UL and DL. In the case of 3GPP access, the PDB is used to support the configuration of scheduling and link layer functions (e.g. the setting of scheduling priority weights and HARQ target operating points). For GBR QoS Flows using the Delay-critical resource type, a packet delayed more than PDB is counted as lost if the data burst is not exceeding the MDBV within the period of PDB and the QoS Flow is not exceeding the GFBR. For GBR QoS Flows with GBR resource type not exceeding GFBR, 98 percent of the packets shall not experience a delay exceeding the 5QI's PDB.

The 5G Access Network Packet Delay Budget (5G-AN PDB) is determined by subtracting a static value for the Core Network Packet Delay Budget (CN PDB), which represents the delay between any N6 termination point at the UPF (for any UPF that may possibly be selected for the PDU Session) and the 5G-AN from a given PDB.

NOTE 1:	For a standardized 5QI, the static value for the CN PDB is specified in the QoS characteristics Table 5.7.4-1.

NOTE 2:	For a non-standardized 5QI, the static value for the CN PDB is homogeneously configured in the network.
````


### Reviewer fields

-   Correctness (0--2): **2** --- Correctly states both what the PDB
    bounds and its endpoints.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- "defines an upper bound for the time that a
        packet may be delayed."
    -   C2 \[supported\] --- "between the UE and the N6 termination
        point at the UPF."
-   Fully supported claims / total claims: **2/2 (100%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S1\] \[supported\] --- §5.7.3.4 states the definition and both
        endpoints verbatim.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: None.
-   Reviewer comments: Fully correct and directly grounded.

## A09 — What are the components of an S-NSSAI, and what is the optional component used for?

Category: `ts_23_501`

### Reference answer

An S-NSSAI contains a Slice/Service Type (SST) and can include a Slice Differentiator (SD). The SD distinguishes slices with the same SST.

### Expected answer points

- SST is required and SD is optional. (`ts-23.501-r18-v18.12.0-5.15.2.1-s1-c0001`)
- The SD distinguishes slices with the same SST. (`ts-23.501-r18-v18.12.0-5.15.2.1-s1-c0001`)

### Expected citations

- TS 23.501 V18.12.0 §5.15.2.1 General (`ts-23.501-r18-v18.12.0-5.15.2.1-s1-c0001`)

### Actual generated answer


````text
A grounded answer could not be produced from the retrieved evidence.
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `A09`.

- Reranked 1: `ts-23.501-r18-v18.12.0-5.15.2.1-s1-c0001`
````text
An S-NSSAI identifies a Network Slice.

An S-NSSAI is comprised of:

-	A Slice/Service type (SST), which refers to the expected Network Slice behaviour in terms of features and services;

-	A Slice Differentiator (SD), which is optional information that complements the Slice/Service type(s) to differentiate amongst multiple Network Slices of the same Slice/Service type.

An S-NSSAI can have standard values (i.e. such S-NSSAI is only comprised of an SST with a standardised SST value, see clause 5.15.2.2 and no SD) or non-standard values (i.e. such S-NSSAI is comprised of either both an SST and an SD or only an SST without a standardised SST value and no SD). An S-NSSAI with a non-standard value identifies a single Network Slice within the PLMN with which it is associated. An S-NSSAI with a non-standard value shall not be used by the UE in access stratum procedures in any PLMN other than the one to which the S-NSSAI is associated.

The S-NSSAIs in the NSSP of the URSP rules (see clause 6.6.2 of TS 23.503 [45]) and in the Subscribed S-NSSAIs (see clause 5.15.3) contain only HPLMN S-NSSAI values.

The S-NSSAIs in the Configured NSSAI, the Allowed NSSAI (see clause 5.15.4.1), the Requested NSSAI (see clause 5.15.5.2.1), the Rejected S-NSSAIs contain only values from the Serving PLMN. The Serving PLMN can be the HPLMN or a VPLMN.

The S-NSSAI(s) in the PDU Session Establishment contain one Serving PLMN S-NSSAI value and in addition may contain a corresponding HPLMN S-NSSAI value to which this first value is mapped (see clause 5.15.5.3). Further information for slice replacement is described in clause 5.15.19.

The optional mapping of Serving PLMN S-NSSAIs to HPLMN S-NSSAIs contains Serving PLMN S-NSSAI values and corresponding mapped HPLMN S-NSSAI values.
````


- Reranked 2: `ts-23.501-r18-v18.12.0-5.15.2.1-s1-c0002`
````text
slice replacement is described in clause 5.15.19.

The optional mapping of Serving PLMN S-NSSAIs to HPLMN S-NSSAIs contains Serving PLMN S-NSSAI values and corresponding mapped HPLMN S-NSSAI values.

The NSSAI is a collection of S-NSSAIs. An NSSAI may be a Configured NSSAI, a Requested NSSAI, Allowed NSSAI or a Partially Allowed NSSAI. There can be at most eight S-NSSAIs in Allowed NSSAI and Requested NSSAI sent in signalling messages between the UE and the Network. There can be at most seven S-NSSAIs in the Partially Allowed NSSAI and at most seven S-NSSAIs rejected partially in the RA and the sum of S-NSSAIs in the Allowed NSSAI and the Partially Allowed NSSAI shall be at most eight. The Requested NSSAI signalled by the UE to the network allows the network to select the Serving AMF, Network Slice(s) and Network Slice instance(s) for this UE, as specified in clause 5.15.5.

NOTE 1:	There can be at most a maximum of seven S-NSSAIs in the Partially Allowed NSSAI since there will always be an Allowed NSSAI allocated.

Based on the operator's operational or deployment needs, a Network Slice instance can be associated with one or more S-NSSAIs and an S-NSSAI can be associated with one or more Network Slice instances. Multiple Network Slice instances associated with the same S-NSSAI may be deployed in the same or in different Tracking Areas. When multiple Network Slice instances associated with the same S-NSSAI are deployed in the same Tracking Areas, the AMF instance serving the UE may logically belong to (i.e. be common to) more than one Network Slice instance associated with this S-NSSAI.
````


- Reranked 3: `ts-23.501-r18-v18.12.0-5.33.2.1-s1-c0004`
````text
on UE implementation.

NOTE 3:	As an example, the UE may use the implementation of FRER (Frame Replication and Elimination for Reliability), IEEE Std 802.1CB-2017 [83], in the UE's operating system.

If the operator decides to allow UE to use its own mechanisms to determine PDU Session Pair ID and RSN (where such UE capability is known based on local PCF configuration based on e.g. deployment, terminal implementation or policies per group of UE(s)), then the PCF shall not include PDU Session Pair ID and RSN in URSP rule.

The redundant user plane set up applies to both IP and Ethernet PDU Sessions.

Figure 5.33.2.1-1: Example scenario for end to end redundant User Plane paths using Dual Connectivity

Support of redundant PDU Sessions include:

-	UE initiates two redundant PDU Sessions and may provide PDU Session Pair ID (optional) and the RSN (optional). Different combinations of RSN, DNN and S-NSSAI are used for each PDU Session within a given pair of redundant PDU Sessions. Different combinations of PDU Session Pair ID, DNN and S-NSSAI are used between the different pairs of redundant PDU Session.

-	The UE may include a PDU Session Pair ID and/or RSN in each of the PDU Session establishment Request when it establishes redundant PDU Sessions. UE determines the PDU Session Pair ID and/or RSN based on UE local mechanism or the matched URSP rules.
````


- Reranked 4: `ts-23.501-r18-v18.12.0-5.15.11.0-s1-c0004`
````text
regulations, the AMF may exempt UEs and the SMF may exempt PDU sessions from NSAC when the UE and/or PDU Session is used for Emergency service or for Critical and Priority services (e.g. MCX, MPS).

When the AMF receives a Registration Request for an Emergency Registration, or with a Registration Request with an Establishment Cause indicating a priority service (e.g. MCX, MPS) or when the AMF determines that there is a priority subscription (e.g. MPS, MCX) in the UDM, the AMF may accept the registration request without applying NSAC, i.e. the AMF triggers the NSAC procedure, but the response from the NSACF is ignored at the AMF.

When the SMF receives a PDU Session Establishment Request for an emergency PDU Session or a PDU Session Establishment Request with a priority header, the SMF may accept the PDU Session Establishment Request without applying NSAC, i.e. the SMF triggers the NSAC procedure, but the response from the NSACF is ignored at the SMF.

Alternatively, when NSAC is exempted for the UE and/or PDU Session, the AMF and the SMF skip the corresponding NSAC procedure, i.e. this UE (respectively PDU Session) is not counted towards the maximum number of UEs (respectively PDU Sessions).

The support of NSAC for the S-NSSAI used for onboarding as described in clause 5.30.2.10 is optional and subject to Onboarding Network operator policies. However, NSAC for S-NSSAI used for onboarding is not applicable to UEs that registered in ON-SNPN with Registration Type "SNPN Onboarding".
````


- Reranked 5: `ts-23.501-r18-v18.12.0-5.15.4.1.1-s1-c0001`
````text
The Network Slice configuration information contains one or more Configured NSSAI(s). A Configured NSSAI may either be configured by a Serving PLMN and apply to the Serving PLMN, or may be a Default Configured NSSAI configured by the HPLMN and that applies to any PLMNs for which no specific Configured NSSAI has been provided to the UE. There is at most one Configured NSSAI per PLMN.

NOTE 1:	The value(s) used in the Default Configured NSSAI are expected to be commonly decided by all roaming partners, e.g. by the use of values standardized by 3GPP or other bodies.

The Default Configured NSSAI, if it is configured in the UE, is used by the UE in a Serving PLMN only if the UE has no Configured NSSAI for the Serving PLMN.

The Configured NSSAI of a PLMN may include S-NSSAIs that have standard values or PLMN-specific values.

The Configured NSSAI for the Serving PLMN includes the S-NSSAI values which can be used in the Serving PLMN and may be associated with mapping of each S-NSSAI of the Configured NSSAI to one or more corresponding HPLMN S-NSSAI values. The following applies:

-	In the non-roaming case and if the Serving PLMN ID is the same as the PLMN ID of the SUPI, the network shall not provide any mapped S-NSSAI to the UE with the Configured NSSAI.

-	In the non-roaming case and if the Serving PLMN ID is not the same as the PLMN ID of the SUPI, when the Configured NSSAI of Serving PLMN is provided to the UE the network shall provide the mapped S-NSSAI(s) of the HPLMN to the UE if different values are used for S-NSSAI in Serving PLMN and mapped S-NSSAI in HPLMN.

NOTE 2:	It is recommended that the Serving PLMN and the HPLMN use the same S-NSSAI values in this case.
````


### Exact context sent to Groq


````text
{"question": "What are the components of an S-NSSAI, and what is the optional component used for?", "sources": [{"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S1", "section_number": "5.15.2.1", "section_title": "General", "chunk_id": "ts-23.501-r18-v18.12.0-5.15.2.1-s1-c0001", "text": "An S-NSSAI identifies a Network Slice.\n\nAn S-NSSAI is comprised of:\n\n-\tA Slice/Service type (SST), which refers to the expected Network Slice behaviour in terms of features and services;\n\n-\tA Slice Differentiator (SD), which is optional information that complements the Slice/Service type(s) to differentiate amongst multiple Network Slices of the same Slice/Service type.\n\nAn S-NSSAI can have standard values (i.e. such S-NSSAI is only comprised of an SST with a standardised SST value, see clause 5.15.2.2 and no SD) or non-standard values (i.e. such S-NSSAI is comprised of either both an SST and an SD or only an SST without a standardised SST value and no SD). An S-NSSAI with a non-standard value identifies a single Network Slice within the PLMN with which it is associated. An S-NSSAI with a non-standard value shall not be used by the UE in access stratum procedures in any PLMN other than the one to which the S-NSSAI is associated.\n\nThe S-NSSAIs in the NSSP of the URSP rules (see clause 6.6.2 of TS 23.503 [45]) and in the Subscribed S-NSSAIs (see clause 5.15.3) contain only HPLMN S-NSSAI values.\n\nThe S-NSSAIs in the Configured NSSAI, the Allowed NSSAI (see clause 5.15.4.1), the Requested NSSAI (see clause 5.15.5.2.1), the Rejected S-NSSAIs contain only values from the Serving PLMN. The Serving PLMN can be the HPLMN or a VPLMN.\n\nThe S-NSSAI(s) in the PDU Session Establishment contain one Serving PLMN S-NSSAI value and in addition may contain a corresponding HPLMN S-NSSAI value to which this first value is mapped (see clause 5.15.5.3). Further information for slice replacement is described in clause 5.15.19.\n\nThe optional mapping of Serving PLMN S-NSSAIs to HPLMN S-NSSAIs contains Serving PLMN S-NSSAI values and corresponding mapped HPLMN S-NSSAI values."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S2", "section_number": "5.15.2.1", "section_title": "General", "chunk_id": "ts-23.501-r18-v18.12.0-5.15.2.1-s1-c0002", "text": "slice replacement is described in clause 5.15.19.\n\nThe optional mapping of Serving PLMN S-NSSAIs to HPLMN S-NSSAIs contains Serving PLMN S-NSSAI values and corresponding mapped HPLMN S-NSSAI values.\n\nThe NSSAI is a collection of S-NSSAIs. An NSSAI may be a Configured NSSAI, a Requested NSSAI, Allowed NSSAI or a Partially Allowed NSSAI. There can be at most eight S-NSSAIs in Allowed NSSAI and Requested NSSAI sent in signalling messages between the UE and the Network. There can be at most seven S-NSSAIs in the Partially Allowed NSSAI and at most seven S-NSSAIs rejected partially in the RA and the sum of S-NSSAIs in the Allowed NSSAI and the Partially Allowed NSSAI shall be at most eight. The Requested NSSAI signalled by the UE to the network allows the network to select the Serving AMF, Network Slice(s) and Network Slice instance(s) for this UE, as specified in clause 5.15.5.\n\nNOTE 1:\tThere can be at most a maximum of seven S-NSSAIs in the Partially Allowed NSSAI since there will always be an Allowed NSSAI allocated.\n\nBased on the operator's operational or deployment needs, a Network Slice instance can be associated with one or more S-NSSAIs and an S-NSSAI can be associated with one or more Network Slice instances. Multiple Network Slice instances associated with the same S-NSSAI may be deployed in the same or in different Tracking Areas. When multiple Network Slice instances associated with the same S-NSSAI are deployed in the same Tracking Areas, the AMF instance serving the UE may logically belong to (i.e. be common to) more than one Network Slice instance associated with this S-NSSAI."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S3", "section_number": "5.33.2.1", "section_title": "Dual Connectivity based end to end Redundant User Plane Paths", "chunk_id": "ts-23.501-r18-v18.12.0-5.33.2.1-s1-c0004", "text": "on UE implementation.\n\nNOTE 3:\tAs an example, the UE may use the implementation of FRER (Frame Replication and Elimination for Reliability), IEEE Std 802.1CB-2017 [83], in the UE's operating system.\n\nIf the operator decides to allow UE to use its own mechanisms to determine PDU Session Pair ID and RSN (where such UE capability is known based on local PCF configuration based on e.g. deployment, terminal implementation or policies per group of UE(s)), then the PCF shall not include PDU Session Pair ID and RSN in URSP rule.\n\nThe redundant user plane set up applies to both IP and Ethernet PDU Sessions.\n\nFigure 5.33.2.1-1: Example scenario for end to end redundant User Plane paths using Dual Connectivity\n\nSupport of redundant PDU Sessions include:\n\n-\tUE initiates two redundant PDU Sessions and may provide PDU Session Pair ID (optional) and the RSN (optional). Different combinations of RSN, DNN and S-NSSAI are used for each PDU Session within a given pair of redundant PDU Sessions. Different combinations of PDU Session Pair ID, DNN and S-NSSAI are used between the different pairs of redundant PDU Session.\n\n-\tThe UE may include a PDU Session Pair ID and/or RSN in each of the PDU Session establishment Request when it establishes redundant PDU Sessions. UE determines the PDU Session Pair ID and/or RSN based on UE local mechanism or the matched URSP rules."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S4", "section_number": "5.15.11.0", "section_title": "General", "chunk_id": "ts-23.501-r18-v18.12.0-5.15.11.0-s1-c0004", "text": "regulations, the AMF may exempt UEs and the SMF may exempt PDU sessions from NSAC when the UE and/or PDU Session is used for Emergency service or for Critical and Priority services (e.g. MCX, MPS).\n\nWhen the AMF receives a Registration Request for an Emergency Registration, or with a Registration Request with an Establishment Cause indicating a priority service (e.g. MCX, MPS) or when the AMF determines that there is a priority subscription (e.g. MPS, MCX) in the UDM, the AMF may accept the registration request without applying NSAC, i.e. the AMF triggers the NSAC procedure, but the response from the NSACF is ignored at the AMF.\n\nWhen the SMF receives a PDU Session Establishment Request for an emergency PDU Session or a PDU Session Establishment Request with a priority header, the SMF may accept the PDU Session Establishment Request without applying NSAC, i.e. the SMF triggers the NSAC procedure, but the response from the NSACF is ignored at the SMF.\n\nAlternatively, when NSAC is exempted for the UE and/or PDU Session, the AMF and the SMF skip the corresponding NSAC procedure, i.e. this UE (respectively PDU Session) is not counted towards the maximum number of UEs (respectively PDU Sessions).\n\nThe support of NSAC for the S-NSSAI used for onboarding as described in clause 5.30.2.10 is optional and subject to Onboarding Network operator policies. However, NSAC for S-NSSAI used for onboarding is not applicable to UEs that registered in ON-SNPN with Registration Type \"SNPN Onboarding\"."}]}
````


### Generated citations and resolved passages

_No citations returned._

### Reviewer fields

-   Correctness (0--2): **0** --- The model abstains even though the
    top-ranked retrieved passage contains the complete answer.
-   Faithfulness (claim, label, evidence):
    -   N/A --- No factual answer claims were generated.
-   Fully supported claims / total claims: **N/A --- No factual claims
    to score.**
-   Citation review (claim, citation, label, evidence):
    -   N/A --- No citations were returned.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`; no answer citations were emitted.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question and the retrieved evidence is sufficient.
-   Unsupported information or fabricated citations: None; the failure
    is an unsupported abstention, not a fabricated answer.
-   Reviewer comments: The top-ranked passage explicitly states that SST
    is part of S-NSSAI, SD is optional, and SD differentiates slices
    with the same SST. This is a generation-stage failure.

## A10 — Which functions receive policy rules from the PCF, and where does the PCF access subscription information for policy decisions?

Category: `ts_23_501`

### Reference answer

The PCF provides rules to control-plane functions for enforcement and accesses the relevant subscription information in the Unified Data Repository (UDR).

### Expected answer points

- The PCF provides rules to control-plane functions for enforcement. (`ts-23.501-r18-v18.12.0-6.2.4-s1-c0001`)
- The PCF accesses relevant subscription information in the UDR. (`ts-23.501-r18-v18.12.0-6.2.4-s1-c0001`)

### Expected citations

- TS 23.501 V18.12.0 §6.2.4 PCF (`ts-23.501-r18-v18.12.0-6.2.4-s1-c0001`)

### Actual generated answer


````text
The PCF supplies policy rules to the Control‑Plane functions that enforce them – in practice the SMF receives the PCC rules generated by the PCF [S1]. The PCF obtains the subscription information that is needed for its policy decisions from the Unified Data Repository (UDR) located in the same PLMN [S1].
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `A10`.

- Reranked 1: `ts-23.501-r18-v18.12.0-6.2.4-s1-c0001`
````text
The Policy Control Function (PCF) includes the following functionality:

-	Supports unified policy framework to govern network behaviour.

-	Provides policy rules to Control Plane function(s) to enforce them.

-	Accesses subscription information relevant for policy decisions in a Unified Data Repository (UDR).

-	Support PDU Set based handling as defined in clause 5.37.5.

NOTE:	The PCF accesses the UDR located in the same PLMN as the PCF.

The details of the PCF functionality are defined in clause 6.2.1 of TS 23.503 [45].
````


- Reranked 2: `ts-23.501-r18-v18.12.0-6.3.7.2-s1-c0001`
````text
An authorized Application Function may, via the NEF, provide policy requirements that apply to multiple UE(s) (which, for example, belong to group of UE(s) defined by subscription or to any UE). Such policy requirements shall apply to any existing or future PDU Sessions that match the parameters in the AF request and they may apply to multiple PCF instance(s).

NOTE:	Application Function influence on traffic routing described in clause 5.6.7 is an example of such requirement.

After relevant validation of the AF request (and possible parameter mapping), the NEF stores this request received from the AF into the selected UDR instance as the Data Subset of the Application data. The possible parameter mapping includes mapping UE (group) identifiers provided by the AF to identifiers used within the 5GC, e.g. from GPSI to SUPI and/or from External Group Identifier to Internal-Group Identifier. Parameter mapping may also include mapping from the identifier of the Application Function towards internal identifiers such as the DNN and/or the S-NSSAI.

PCF(s) that need to receive AF requests that targets a DNN (and slice) and/or a group of UEs subscribe to receive notifications from the UDR about such AF request information. The PCF(s) can be configured (e.g. by OAM) to subscribe to receive notification of such AF request information from the UDR(s). The PCF(s) take(s) the received AF request information into account when making policy decisions for existing and future relevant PDU Sessions. In the case of existing PDU Sessions, the policy decision of the PCF instance(s) may trigger a PCC rule(s) change from the PCF to the SMF.
````


- Reranked 3: `ts-23.501-r18-v18.12.0-6.3.7.2-s1-c0002`
````text
decisions for existing and future relevant PDU Sessions. In the case of existing PDU Sessions, the policy decision of the PCF instance(s) may trigger a PCC rule(s) change from the PCF to the SMF.

The PCF subscription to notifications of AF requests described above may take place during PDU Session Establishment or PDU Session Modification, when the PCF(s) receive request(s) from the SMF for policy information related to the DNN (and slice) and/or the Internal-Group Identifier of UEs. For the PCF(s) that have subscribed to such notifications, the UDR(s) notify the PCF(s) of any AF request update.

The NEF associates the AF request with information allowing to later modify or delete the AF request in the UDR; it associates the AF request with:

-	When the AF request targets PDU Sessions established by "any UE": the DNN, the slicing information target of the AF request,

-	When the request targets PDU Sessions established by UE(s) belonging to an Internal-Group: the DNN, the slicing information and the Internal-Group Identifier target of the application request.

-	The AF transaction identifier in the AF request.
````


- Reranked 4: `ts-23.501-r18-v18.12.0-5.37.2-s1-c0002`
````text
a certain period of time, the PCF needs to receive the QoS monitoring requirements for those data flows from AF within a single request or, in case of multiple requests, within a short period of time.

In addition to the features that are provided for the case that the data flows are associated with a single UE, the following features are provided for the case where the data flows are associated with more than one UE:

-	The same DNN/S-NSSAI combination for the multi-modal service should be selected by each of the involved UEs. The URSP Rule evaluation framework is used to ensure that the same DNN/S-NSSAI is selected.

-	The AF should use the same Multi-modal Service ID in the interactions with the PCF(s) for all the involved UEs that relate to a multi-modal service. The PCF may take this information into account (e.g. to apply a specific QoS policy) when processing each AF request independently. The data flows contribute to the service experience, but are still valid stand-alone, as they are transmitted over separate PDU Sessions to/from the involved UEs.

-	If multiple PCFs are involved, the PCFs take policy decisions according to the input provided by the AF. There is no support for policy coordination among the multiple PCFs in this Release of the specification. Policy decisions are taken by each PCF separately on a per PDU Session basis.
````


- Reranked 5: `ts-23.501-r18-v18.12.0-5.32.3-s1-c0001`
````text
If dynamic PCC is to be used for the MA PDU Session, the PCF may take ATSSS policy decisions and create PCC rules that contain MA PDU Session Control information, (as specified in TS 23.503 [45]), which determines how the uplink and the downlink traffic of the MA PDU Session should be distributed across the 3GPP and non-3GPP accesses. If dynamic PCC is not deployed, local policy in SMF is used.

The SMF receives the PCC rules with MA PDU Session Control information and maps these rules into (a) ATSSS rules, which are sent to the UE and (b) N4 rules, which are sent to the UPF. The ATSSS rules are provided as a prioritized list of rules (see clause 5.32.8), which are applied by the UE to enforce the ATSSS policy in the uplink direction and the N4 Rules are applied by the UPF to enforce the ATSSS policy in the downlink direction.

The ATSSS rules are sent to UE with a NAS message when the MA PDU Session is created or updated by the SMF, e.g. after receiving updated/new PCC rules from the PCF. Similarly, the N4 rules are sent to UPF when the MA PDU Session is created or updated by the SMF.

The details of the policy control related to ATSSS are specified in TS 23.503 [45].
````


### Exact context sent to Groq


````text
{"question": "Which functions receive policy rules from the PCF, and where does the PCF access subscription information for policy decisions?", "sources": [{"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S1", "section_number": "6.2.4", "section_title": "PCF", "chunk_id": "ts-23.501-r18-v18.12.0-6.2.4-s1-c0001", "text": "The Policy Control Function (PCF) includes the following functionality:\n\n-\tSupports unified policy framework to govern network behaviour.\n\n-\tProvides policy rules to Control Plane function(s) to enforce them.\n\n-\tAccesses subscription information relevant for policy decisions in a Unified Data Repository (UDR).\n\n-\tSupport PDU Set based handling as defined in clause 5.37.5.\n\nNOTE:\tThe PCF accesses the UDR located in the same PLMN as the PCF.\n\nThe details of the PCF functionality are defined in clause 6.2.1 of TS 23.503 [45]."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S2", "section_number": "6.3.7.2", "section_title": "Providing policy requirements that apply to multiple UE and hence to multiple PCF", "chunk_id": "ts-23.501-r18-v18.12.0-6.3.7.2-s1-c0001", "text": "An authorized Application Function may, via the NEF, provide policy requirements that apply to multiple UE(s) (which, for example, belong to group of UE(s) defined by subscription or to any UE). Such policy requirements shall apply to any existing or future PDU Sessions that match the parameters in the AF request and they may apply to multiple PCF instance(s).\n\nNOTE:\tApplication Function influence on traffic routing described in clause 5.6.7 is an example of such requirement.\n\nAfter relevant validation of the AF request (and possible parameter mapping), the NEF stores this request received from the AF into the selected UDR instance as the Data Subset of the Application data. The possible parameter mapping includes mapping UE (group) identifiers provided by the AF to identifiers used within the 5GC, e.g. from GPSI to SUPI and/or from External Group Identifier to Internal-Group Identifier. Parameter mapping may also include mapping from the identifier of the Application Function towards internal identifiers such as the DNN and/or the S-NSSAI.\n\nPCF(s) that need to receive AF requests that targets a DNN (and slice) and/or a group of UEs subscribe to receive notifications from the UDR about such AF request information. The PCF(s) can be configured (e.g. by OAM) to subscribe to receive notification of such AF request information from the UDR(s). The PCF(s) take(s) the received AF request information into account when making policy decisions for existing and future relevant PDU Sessions. In the case of existing PDU Sessions, the policy decision of the PCF instance(s) may trigger a PCC rule(s) change from the PCF to the SMF."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S3", "section_number": "6.3.7.2", "section_title": "Providing policy requirements that apply to multiple UE and hence to multiple PCF", "chunk_id": "ts-23.501-r18-v18.12.0-6.3.7.2-s1-c0002", "text": "decisions for existing and future relevant PDU Sessions. In the case of existing PDU Sessions, the policy decision of the PCF instance(s) may trigger a PCC rule(s) change from the PCF to the SMF.\n\nThe PCF subscription to notifications of AF requests described above may take place during PDU Session Establishment or PDU Session Modification, when the PCF(s) receive request(s) from the SMF for policy information related to the DNN (and slice) and/or the Internal-Group Identifier of UEs. For the PCF(s) that have subscribed to such notifications, the UDR(s) notify the PCF(s) of any AF request update.\n\nThe NEF associates the AF request with information allowing to later modify or delete the AF request in the UDR; it associates the AF request with:\n\n-\tWhen the AF request targets PDU Sessions established by \"any UE\": the DNN, the slicing information target of the AF request,\n\n-\tWhen the request targets PDU Sessions established by UE(s) belonging to an Internal-Group: the DNN, the slicing information and the Internal-Group Identifier target of the application request.\n\n-\tThe AF transaction identifier in the AF request."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S4", "section_number": "5.37.2", "section_title": "Policy control enhancements to support multi-modal services", "chunk_id": "ts-23.501-r18-v18.12.0-5.37.2-s1-c0002", "text": "a certain period of time, the PCF needs to receive the QoS monitoring requirements for those data flows from AF within a single request or, in case of multiple requests, within a short period of time.\n\nIn addition to the features that are provided for the case that the data flows are associated with a single UE, the following features are provided for the case where the data flows are associated with more than one UE:\n\n-\tThe same DNN/S-NSSAI combination for the multi-modal service should be selected by each of the involved UEs. The URSP Rule evaluation framework is used to ensure that the same DNN/S-NSSAI is selected.\n\n-\tThe AF should use the same Multi-modal Service ID in the interactions with the PCF(s) for all the involved UEs that relate to a multi-modal service. The PCF may take this information into account (e.g. to apply a specific QoS policy) when processing each AF request independently. The data flows contribute to the service experience, but are still valid stand-alone, as they are transmitted over separate PDU Sessions to/from the involved UEs.\n\n-\tIf multiple PCFs are involved, the PCFs take policy decisions according to the input provided by the AF. There is no support for policy coordination among the multiple PCFs in this Release of the specification. Policy decisions are taken by each PCF separately on a per PDU Session basis."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S5", "section_number": "5.32.3", "section_title": "Policy for ATSSS Control", "chunk_id": "ts-23.501-r18-v18.12.0-5.32.3-s1-c0001", "text": "If dynamic PCC is to be used for the MA PDU Session, the PCF may take ATSSS policy decisions and create PCC rules that contain MA PDU Session Control information, (as specified in TS 23.503 [45]), which determines how the uplink and the downlink traffic of the MA PDU Session should be distributed across the 3GPP and non-3GPP accesses. If dynamic PCC is not deployed, local policy in SMF is used.\n\nThe SMF receives the PCC rules with MA PDU Session Control information and maps these rules into (a) ATSSS rules, which are sent to the UE and (b) N4 rules, which are sent to the UPF. The ATSSS rules are provided as a prioritized list of rules (see clause 5.32.8), which are applied by the UE to enforce the ATSSS policy in the uplink direction and the N4 Rules are applied by the UPF to enforce the ATSSS policy in the downlink direction.\n\nThe ATSSS rules are sent to UE with a NAS message when the MA PDU Session is created or updated by the SMF, e.g. after receiving updated/new PCC rules from the PCF. Similarly, the N4 rules are sent to UPF when the MA PDU Session is created or updated by the SMF.\n\nThe details of the policy control related to ATSSS are specified in TS 23.503 [45]."}]}
````


### Generated citations and resolved passages

- `[S1]` TS 23.501 V18.12.0 §6.2.4 PCF (`ts-23.501-r18-v18.12.0-6.2.4-s1-c0001`)
````text
The Policy Control Function (PCF) includes the following functionality:

-	Supports unified policy framework to govern network behaviour.

-	Provides policy rules to Control Plane function(s) to enforce them.

-	Accesses subscription information relevant for policy decisions in a Unified Data Repository (UDR).

-	Support PDU Set based handling as defined in clause 5.37.5.

NOTE:	The PCF accesses the UDR located in the same PLMN as the PCF.

The details of the PCF functionality are defined in clause 6.2.1 of TS 23.503 [45].
````


### Reviewer fields

-   Correctness (0--2): **2** --- The answer correctly identifies
    policy-rule delivery to control-plane functions and the UDR as the
    subscription-data source.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- "Provides policy rules to Control Plane
        function(s) to enforce them."
    -   C2 \[unsupported\] --- The added detail that "the SMF receives
        the PCC rules generated by the PCF" is not stated in the cited
        excerpt.
    -   C3 \[supported\] --- "Accesses subscription information relevant
        for policy decisions in a Unified Data Repository (UDR)" and the
        note identifies the same PLMN.
-   Fully supported claims / total claims: **2/3 (67%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S1\] \[partially supported\] --- It supports the general
        control-plane policy-rule function and UDR access, but not the
        added SMF/PCC-specific example.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: The
    SMF/PCC-specific detail is unsupported by the cited passage.
-   Reviewer comments: The requested answer is correct; remove or
    separately source the unnecessary SMF-specific elaboration.

## B01 — Under ordinary conditions, how long does UE timer T3510 run, what starts it, and which replies stop it?

Category: `ts_24_501`

### Reference answer

The normal value is 15 seconds. Transmission of REGISTRATION REQUEST starts it. Receiving REGISTRATION ACCEPT or REGISTRATION REJECT stops it.

### Expected answer points

- The normal T3510 value is 15 seconds. (`ts-24.501-r18-v18.14.0-10.2-s1-c0002`)
- Sending REGISTRATION REQUEST starts the timer. (`ts-24.501-r18-v18.14.0-10.2-s1-c0002`)
- Receiving REGISTRATION ACCEPT or REGISTRATION REJECT stops it. (`ts-24.501-r18-v18.14.0-10.2-s1-c0002`)

### Expected citations

- TS 24.501 V18.14.0 §10.2 Timers of 5GS mobility management (`ts-24.501-r18-v18.14.0-10.2-s1-c0002`)

### Actual generated answer


````text
Under ordinary conditions the UE runs timer T3510 for 15 seconds [S1]. The timer is started when the UE transmits a REGISTRATION REQUEST message to initiate the registration procedure [S2]. The timer is stopped normally when the UE receives either a REGISTRATION ACCEPT message or a REGISTRATION REJECT message [S1][S4].
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `B01`.

- Reranked 1: `ts-24.501-r18-v18.14.0-10.2-s1-c0002`
````text
Table 10.2.1: Timers of 5GS mobility management – UE side
| TIMER NUM. | TIMER VALUE | STATE | CAUSE OF START | NORMAL STOP | ON \nEXPIRY |
| T3502 | Default 12 min.\nNOTE 1 | 5GMM-DEREGISTERED 5GMM-REGISTERED | At registration failure and the attempt counter is equal to 5 | Transmission of REGISTRATION REQUEST message | Initiation of the registration procedure, if still required |
| T3510 | 15s\nNOTE 7\nNOTE 8\nIn WB-N1/CE mode, 85s\nFor access via a satellite NG-RAN cell, 27s\nNOTE 12 | 5GMM-REGISTERED-INITIATED | Transmission of REGISTRATION REQUEST message | REGISTRATION ACCEPT message received or REGISTRATION REJECT message received | Start T3511 or T3502 as specified in clause 5.5.1.2.7 if T3510 expired during registration procedure for initial registration.\nStart T3511 or T3502 as specified in clause 5.5.1.3.7 if T3510 expired during the registration procedure for mobility and periodic registration update |
| T3511 | 10s | 5GMM-DEREGISTERED.ATTEMPTING-REGISTRATION\n5GMM-REGISTERED.ATTEMPTING-REGISTRATION-UPDATE\n5GMM-REGISTERED.NORMAL-SERVICE or 5GMM-REGISTERED.NON-ALLOWED-SERVICE | At registration failure due to lower layer failure, T3510 timeout or registration rejected with other 5GMM cause values than those treated in clause 5.5.1.2.5 for initial registration or clause 5.5.1.3.5 for mobility and periodic registration | Transmission of REGISTRATION REQUEST message\n5GMM-CONNECTED mode entered (NOTE 5) | Retransmission of the REGISTRATION REQUEST message, if still required |
````


- Reranked 2: `ts-24.501-r18-v18.14.0-5.5.1.2.2-s1-c0002`
````text
current access; and

NOTE 1:	Transfer of an existing emergency PDU session between 3GPP access and non-3GPP access is needed e.g. if the UE determines that the current access is no longer available.

b)	the UE can only initiate an initial registration for emergency services over non-3GPP access if it cannot register for emergency services over 3GPP access.

The UE initiates the registration procedure for initial registration by sending a REGISTRATION REQUEST message to the AMF, starting timer T3510. If timer T3502 is currently running, the UE shall stop timer T3502. If timer T3511 is currently running, the UE shall stop timer T3511.

During initial registration the UE handles the 5GS mobile identity IE in the following order:

a)	if:

1)	the UE:

i)	was previously registered in S1 mode before entering state EMM-DEREGISTERED; and

ii)	has received an "interworking without N26 interface not supported" indication from the network; and

2)	EPS security context and a valid native 4G-GUTI are available;

then the UE shall create a 5G-GUTI mapped from the valid native 4G-GUTI as specified in 3GPP TS 23.003 [4] and indicate the mapped 5G-GUTI in the 5GS mobile identity IE. The UE shall include the UE status IE with the EMM registration status set to "UE is not in EMM-REGISTERED state" and shall include an ATTACH REQUEST message as specified in 3GPP TS 24.301 [15] in the EPS NAS message container IE.

Additionally, if the UE holds a valid 5G‑GUTI, the UE shall include the 5G-GUTI in the Additional GUTI IE in the REGISTRATION REQUEST message in the following order:

1)	a valid 5G-GUTI that was previously assigned by the same PLMN with which the UE is performing the registration, if available;
````


- Reranked 3: `ts-24.501-r18-v18.14.0-5.4.1.3.7-s1-c0004`
````text
message from the UE with 5GMM cause #26 "non-5G authentication unacceptable", the network may also terminate the 5G AKA based primary authentication and key agreement procedure (see clause 5.4.1.3.5).

If the mapping of 5G-GUTI to SUPI in the network was incorrect, the network should respond by sending a new AUTHENTICATION REQUEST message to the UE. Upon receiving the new AUTHENTICATION REQUEST message from the network, the UE shall stop the timer T3520, if running, and then process the 5G challenge information as normal. If the mapping of 5G-GUTI to SUPI in the network was correct, the network should terminate the 5G AKA based primary authentication and key agreement authentication procedure by sending an AUTHENTICATION REJECT message (see clause 5.4.1.3.5).

If the network is validated successfully (an AUTHENTICATION REQUEST message that contains a valid 5G authentication challenge is received), the UE shall send the AUTHENTICATION RESPONSE message to the network and shall start any retransmission timers (e.g. T3510, T3517 or T3521) if they were running and stopped when the UE received the first failed AUTHENTICATION REQUEST message.

e)	Authentication failure (5GMM cause #71 "ngKSI already in use").

The UE shall send an AUTHENTICATION FAILURE message, with 5GMM cause #71 "ngKSI already in use", to the network and start the timer T3520 (see example in figure 5.4.1.3.7.1). Furthermore, the UE shall stop any of the retransmission timers that are running (e.g. T3510, T3517 or T3521). Upon the first receipt of an AUTHENTICATION FAILURE message from the UE with 5GMM cause #71 "ngKSI already in use", the network performs necessary actions to select a new ngKSI and send the same 5G authentication challenge to the UE.
````


- Reranked 4: `ts-24.501-r18-v18.14.0-5.5.1.3.7-s1-c0008`
````text
access".

The UE shall consider itself as being registered to only the access where the REGISTRATION ACCEPT message is received.

p)	Access for localized services in current SNPN is no longer allowed.

If the mobility and periodic registration update is not for initiating an emergency PDU session, the registered SNPN is an SNPN selected for localized services in SNPN (see 3GPP TS 23.122 [5]) and:

-	access for localized services in SNPN is disabled; or

-	the validity information for the selected SNPN is no longer met;

the UE shall reset the registration attempt counter, stop T3510, abort the registration procedure for mobility and periodic registration update, locally release the NAS signalling connection, if any, and enter state 5GMM-REGISTERED.LIMITED-SERVICE or 5GMM-REGISTERED.PLMN-SEARCH in order to perform SNPN selection according to 3GPP TS 23.122 [5].

For the cases c, d and e the UE shall proceed as follows:

Timer T3510 shall be stopped if still running.

If the registration procedure is not for initiating an emergency PDU session, the registration attempt counter shall be incremented, unless it was already set to 5.

If the registration attempt counter is less than 5:

-	if the TAI of the current serving cell is not included in the TAI list or the 5GS update status is different to 5U1 UPDATED or if the registration procedure was triggered due to cases c, g, n, v in clause 5.5.1.3.2, the UE shall start timer T3511, shall set the 5GS update status to 5U2 NOT UPDATED and change to state 5GMM-REGISTERED.ATTEMPTING-REGISTRATION-UPDATE. When timer T3511 expires, the registration update procedure is triggered again.
````


- Reranked 5: `ts-24.501-r18-v18.14.0-5.4.1.2.4.5-s1-c0001`
````text
The following abnormal cases can be identified:

a)	Authentication failure (5GMM cause #71 "ngKSI already in use").

The UE shall send an AUTHENTICATION FAILURE message, with 5GMM cause #71 "ngKSI already in use", to the network and start the timer T3520 (see example in figure 5.4.1.3.7.1). Furthermore, the UE shall stop any of the retransmission timers that are running (e.g. T3510, T3517 or T3521). Upon the first receipt of an AUTHENTICATION FAILURE message from the UE with 5GMM cause #71 "ngKSI already in use", the network performs necessary actions to select a new ngKSI and send the same EAP-request message to the UE.

NOTE 1:	Upon receipt of an AUTHENTICATION FAILURE message from the UE with 5GMM cause #71 "ngKSI already in use", the network can also re-initiate the EAP based primary authentication and key agreement procedure (see clause 5.4.1.2.2.2).

Upon receiving a new AUTHENTICATION REQUEST message with the EAP message IE containing an EAP-request message from the network, the UE shall stop timer T3520, if running, process the EAP-request message as normal.

If the network is validated successfully (an AUTHENTICATION REQUEST message that contains a valid ngKSI and EAP-request message is received), the UE shall send the AUTHENTICATION RESPONSE message to the network and shall start any retransmission timers (e.g. T3510, T3517 or T3521) if they were running and stopped when the UE received the first failed AUTHENTICATION REQUEST message.

b)	Transmission failure of AUTHENTICATION RESPONSE message or AUTHENTICATION FAILURE message indication from lower layers (if the EAP based primary authentication and key agreement procedure is triggered by a registration procedure).

The UE shall stop the timer T3520, if running, and re-initiate the registration procedure.
````


### Exact context sent to Groq


````text
{"question": "Under ordinary conditions, how long does UE timer T3510 run, what starts it, and which replies stop it?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "10.2", "section_title": "Timers of 5GS mobility management", "chunk_id": "ts-24.501-r18-v18.14.0-10.2-s1-c0002", "text": "Table 10.2.1: Timers of 5GS mobility management – UE side\n| TIMER NUM. | TIMER VALUE | STATE | CAUSE OF START | NORMAL STOP | ON \\nEXPIRY |\n| T3502 | Default 12 min.\\nNOTE 1 | 5GMM-DEREGISTERED 5GMM-REGISTERED | At registration failure and the attempt counter is equal to 5 | Transmission of REGISTRATION REQUEST message | Initiation of the registration procedure, if still required |\n| T3510 | 15s\\nNOTE 7\\nNOTE 8\\nIn WB-N1/CE mode, 85s\\nFor access via a satellite NG-RAN cell, 27s\\nNOTE 12 | 5GMM-REGISTERED-INITIATED | Transmission of REGISTRATION REQUEST message | REGISTRATION ACCEPT message received or REGISTRATION REJECT message received | Start T3511 or T3502 as specified in clause 5.5.1.2.7 if T3510 expired during registration procedure for initial registration.\\nStart T3511 or T3502 as specified in clause 5.5.1.3.7 if T3510 expired during the registration procedure for mobility and periodic registration update |\n| T3511 | 10s | 5GMM-DEREGISTERED.ATTEMPTING-REGISTRATION\\n5GMM-REGISTERED.ATTEMPTING-REGISTRATION-UPDATE\\n5GMM-REGISTERED.NORMAL-SERVICE or 5GMM-REGISTERED.NON-ALLOWED-SERVICE | At registration failure due to lower layer failure, T3510 timeout or registration rejected with other 5GMM cause values than those treated in clause 5.5.1.2.5 for initial registration or clause 5.5.1.3.5 for mobility and periodic registration | Transmission of REGISTRATION REQUEST message\\n5GMM-CONNECTED mode entered (NOTE 5) | Retransmission of the REGISTRATION REQUEST message, if still required |"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "5.5.1.2.2", "section_title": "Initial registration initiation", "chunk_id": "ts-24.501-r18-v18.14.0-5.5.1.2.2-s1-c0002", "text": "current access; and\n\nNOTE 1:\tTransfer of an existing emergency PDU session between 3GPP access and non-3GPP access is needed e.g. if the UE determines that the current access is no longer available.\n\nb)\tthe UE can only initiate an initial registration for emergency services over non-3GPP access if it cannot register for emergency services over 3GPP access.\n\nThe UE initiates the registration procedure for initial registration by sending a REGISTRATION REQUEST message to the AMF, starting timer T3510. If timer T3502 is currently running, the UE shall stop timer T3502. If timer T3511 is currently running, the UE shall stop timer T3511.\n\nDuring initial registration the UE handles the 5GS mobile identity IE in the following order:\n\na)\tif:\n\n1)\tthe UE:\n\ni)\twas previously registered in S1 mode before entering state EMM-DEREGISTERED; and\n\nii)\thas received an \"interworking without N26 interface not supported\" indication from the network; and\n\n2)\tEPS security context and a valid native 4G-GUTI are available;\n\nthen the UE shall create a 5G-GUTI mapped from the valid native 4G-GUTI as specified in 3GPP TS 23.003 [4] and indicate the mapped 5G-GUTI in the 5GS mobile identity IE. The UE shall include the UE status IE with the EMM registration status set to \"UE is not in EMM-REGISTERED state\" and shall include an ATTACH REQUEST message as specified in 3GPP TS 24.301 [15] in the EPS NAS message container IE.\n\nAdditionally, if the UE holds a valid 5G‑GUTI, the UE shall include the 5G-GUTI in the Additional GUTI IE in the REGISTRATION REQUEST message in the following order:\n\n1)\ta valid 5G-GUTI that was previously assigned by the same PLMN with which the UE is performing the registration, if available;"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "5.4.1.3.7", "section_title": "Abnormal cases", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.1.3.7-s1-c0004", "text": "message from the UE with 5GMM cause #26 \"non-5G authentication unacceptable\", the network may also terminate the 5G AKA based primary authentication and key agreement procedure (see clause 5.4.1.3.5).\n\nIf the mapping of 5G-GUTI to SUPI in the network was incorrect, the network should respond by sending a new AUTHENTICATION REQUEST message to the UE. Upon receiving the new AUTHENTICATION REQUEST message from the network, the UE shall stop the timer T3520, if running, and then process the 5G challenge information as normal. If the mapping of 5G-GUTI to SUPI in the network was correct, the network should terminate the 5G AKA based primary authentication and key agreement authentication procedure by sending an AUTHENTICATION REJECT message (see clause 5.4.1.3.5).\n\nIf the network is validated successfully (an AUTHENTICATION REQUEST message that contains a valid 5G authentication challenge is received), the UE shall send the AUTHENTICATION RESPONSE message to the network and shall start any retransmission timers (e.g. T3510, T3517 or T3521) if they were running and stopped when the UE received the first failed AUTHENTICATION REQUEST message.\n\ne)\tAuthentication failure (5GMM cause #71 \"ngKSI already in use\").\n\nThe UE shall send an AUTHENTICATION FAILURE message, with 5GMM cause #71 \"ngKSI already in use\", to the network and start the timer T3520 (see example in figure 5.4.1.3.7.1). Furthermore, the UE shall stop any of the retransmission timers that are running (e.g. T3510, T3517 or T3521). Upon the first receipt of an AUTHENTICATION FAILURE message from the UE with 5GMM cause #71 \"ngKSI already in use\", the network performs necessary actions to select a new ngKSI and send the same 5G authentication challenge to the UE."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S4", "section_number": "5.5.1.3.7", "section_title": "Abnormal cases in the UE", "chunk_id": "ts-24.501-r18-v18.14.0-5.5.1.3.7-s1-c0008", "text": "access\".\n\nThe UE shall consider itself as being registered to only the access where the REGISTRATION ACCEPT message is received.\n\np)\tAccess for localized services in current SNPN is no longer allowed.\n\nIf the mobility and periodic registration update is not for initiating an emergency PDU session, the registered SNPN is an SNPN selected for localized services in SNPN (see 3GPP TS 23.122 [5]) and:\n\n-\taccess for localized services in SNPN is disabled; or\n\n-\tthe validity information for the selected SNPN is no longer met;\n\nthe UE shall reset the registration attempt counter, stop T3510, abort the registration procedure for mobility and periodic registration update, locally release the NAS signalling connection, if any, and enter state 5GMM-REGISTERED.LIMITED-SERVICE or 5GMM-REGISTERED.PLMN-SEARCH in order to perform SNPN selection according to 3GPP TS 23.122 [5].\n\nFor the cases c, d and e the UE shall proceed as follows:\n\nTimer T3510 shall be stopped if still running.\n\nIf the registration procedure is not for initiating an emergency PDU session, the registration attempt counter shall be incremented, unless it was already set to 5.\n\nIf the registration attempt counter is less than 5:\n\n-\tif the TAI of the current serving cell is not included in the TAI list or the 5GS update status is different to 5U1 UPDATED or if the registration procedure was triggered due to cases c, g, n, v in clause 5.5.1.3.2, the UE shall start timer T3511, shall set the 5GS update status to 5U2 NOT UPDATED and change to state 5GMM-REGISTERED.ATTEMPTING-REGISTRATION-UPDATE. When timer T3511 expires, the registration update procedure is triggered again."}]}
````


### Generated citations and resolved passages

- `[S1]` TS 24.501 V18.14.0 §10.2 Timers of 5GS mobility management (`ts-24.501-r18-v18.14.0-10.2-s1-c0002`)
````text
Table 10.2.1: Timers of 5GS mobility management – UE side
| TIMER NUM. | TIMER VALUE | STATE | CAUSE OF START | NORMAL STOP | ON \nEXPIRY |
| T3502 | Default 12 min.\nNOTE 1 | 5GMM-DEREGISTERED 5GMM-REGISTERED | At registration failure and the attempt counter is equal to 5 | Transmission of REGISTRATION REQUEST message | Initiation of the registration procedure, if still required |
| T3510 | 15s\nNOTE 7\nNOTE 8\nIn WB-N1/CE mode, 85s\nFor access via a satellite NG-RAN cell, 27s\nNOTE 12 | 5GMM-REGISTERED-INITIATED | Transmission of REGISTRATION REQUEST message | REGISTRATION ACCEPT message received or REGISTRATION REJECT message received | Start T3511 or T3502 as specified in clause 5.5.1.2.7 if T3510 expired during registration procedure for initial registration.\nStart T3511 or T3502 as specified in clause 5.5.1.3.7 if T3510 expired during the registration procedure for mobility and periodic registration update |
| T3511 | 10s | 5GMM-DEREGISTERED.ATTEMPTING-REGISTRATION\n5GMM-REGISTERED.ATTEMPTING-REGISTRATION-UPDATE\n5GMM-REGISTERED.NORMAL-SERVICE or 5GMM-REGISTERED.NON-ALLOWED-SERVICE | At registration failure due to lower layer failure, T3510 timeout or registration rejected with other 5GMM cause values than those treated in clause 5.5.1.2.5 for initial registration or clause 5.5.1.3.5 for mobility and periodic registration | Transmission of REGISTRATION REQUEST message\n5GMM-CONNECTED mode entered (NOTE 5) | Retransmission of the REGISTRATION REQUEST message, if still required |
````


- `[S2]` TS 24.501 V18.14.0 §5.5.1.2.2 Initial registration initiation (`ts-24.501-r18-v18.14.0-5.5.1.2.2-s1-c0002`)
````text
current access; and

NOTE 1:	Transfer of an existing emergency PDU session between 3GPP access and non-3GPP access is needed e.g. if the UE determines that the current access is no longer available.

b)	the UE can only initiate an initial registration for emergency services over non-3GPP access if it cannot register for emergency services over 3GPP access.

The UE initiates the registration procedure for initial registration by sending a REGISTRATION REQUEST message to the AMF, starting timer T3510. If timer T3502 is currently running, the UE shall stop timer T3502. If timer T3511 is currently running, the UE shall stop timer T3511.

During initial registration the UE handles the 5GS mobile identity IE in the following order:

a)	if:

1)	the UE:

i)	was previously registered in S1 mode before entering state EMM-DEREGISTERED; and

ii)	has received an "interworking without N26 interface not supported" indication from the network; and

2)	EPS security context and a valid native 4G-GUTI are available;

then the UE shall create a 5G-GUTI mapped from the valid native 4G-GUTI as specified in 3GPP TS 23.003 [4] and indicate the mapped 5G-GUTI in the 5GS mobile identity IE. The UE shall include the UE status IE with the EMM registration status set to "UE is not in EMM-REGISTERED state" and shall include an ATTACH REQUEST message as specified in 3GPP TS 24.301 [15] in the EPS NAS message container IE.

Additionally, if the UE holds a valid 5G‑GUTI, the UE shall include the 5G-GUTI in the Additional GUTI IE in the REGISTRATION REQUEST message in the following order:

1)	a valid 5G-GUTI that was previously assigned by the same PLMN with which the UE is performing the registration, if available;
````


- `[S4]` TS 24.501 V18.14.0 §5.5.1.3.7 Abnormal cases in the UE (`ts-24.501-r18-v18.14.0-5.5.1.3.7-s1-c0008`)
````text
access".

The UE shall consider itself as being registered to only the access where the REGISTRATION ACCEPT message is received.

p)	Access for localized services in current SNPN is no longer allowed.

If the mobility and periodic registration update is not for initiating an emergency PDU session, the registered SNPN is an SNPN selected for localized services in SNPN (see 3GPP TS 23.122 [5]) and:

-	access for localized services in SNPN is disabled; or

-	the validity information for the selected SNPN is no longer met;

the UE shall reset the registration attempt counter, stop T3510, abort the registration procedure for mobility and periodic registration update, locally release the NAS signalling connection, if any, and enter state 5GMM-REGISTERED.LIMITED-SERVICE or 5GMM-REGISTERED.PLMN-SEARCH in order to perform SNPN selection according to 3GPP TS 23.122 [5].

For the cases c, d and e the UE shall proceed as follows:

Timer T3510 shall be stopped if still running.

If the registration procedure is not for initiating an emergency PDU session, the registration attempt counter shall be incremented, unless it was already set to 5.

If the registration attempt counter is less than 5:

-	if the TAI of the current serving cell is not included in the TAI list or the 5GS update status is different to 5U1 UPDATED or if the registration procedure was triggered due to cases c, g, n, v in clause 5.5.1.3.2, the UE shall start timer T3511, shall set the 5GS update status to 5U2 NOT UPDATED and change to state 5GMM-REGISTERED.ATTEMPTING-REGISTRATION-UPDATE. When timer T3511 expires, the registration update procedure is triggered again.
````


### Reviewer fields

-   Correctness (0--2): **2** --- All three timer details are correct
    under the ordinary/default condition asked about.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- The table gives T3510 as "15s" under
        ordinary conditions.
    -   C2 \[supported\] --- The table and procedure passage state that
        transmission of REGISTRATION REQUEST starts T3510.
    -   C3 \[supported\] --- The normal-stop column lists REGISTRATION
        ACCEPT or REGISTRATION REJECT.
-   Fully supported claims / total claims: **3/3 (100%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S1\] \[supported\] --- The timer table directly supports the
        value and normal-stop events.
    -   \[S2\] \[supported\] --- The initial-registration procedure
        directly supports starting T3510 on REGISTRATION REQUEST.
    -   \[S4\] \[unsupported for this link\] --- This is an
        abnormal-case passage; it does not support the cited normal-stop
        condition, which is already supported by \[S1\].
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: \[S4\] is an
    unnecessary/mismatched citation for the normal-stop claim.
-   Reviewer comments: The answer is correct. Remove \[S4\] from the
    normal-stop sentence; \[S1\] is sufficient.

## B02 — What does 5GSM cause #70 mean, and when is it used?

Category: `ts_24_501`

### Reference answer

Cause #70 means “Missing or unknown DNN in a slice.” The network uses it when the external data network rejects the requested service because a required DNN was omitted or the DNN could not be resolved in the slice.

### Expected answer points

- 5GSM cause #70 means Missing or unknown DNN in a slice. (`ts-24.501-r18-v18.14.0-B.1-s1-c0004`)
- It applies to rejection by the external DN when the required DNN was omitted or the DNN could not be resolved in the slice. (`ts-24.501-r18-v18.14.0-B.1-s1-c0004`)

### Expected citations

- TS 24.501 V18.14.0 §B.1 Causes related to nature of request (`ts-24.501-r18-v18.14.0-B.1-s1-c0004`)

### Actual generated answer


````text
5GSM cause #70 indicates “missing or unknown DNN in a slice”. It is used by the network when a PDU session establishment request is rejected because the requested DNN was not included although it is required, or because the DNN could not be resolved within the slice context [S1][S2]. The UE must treat this cause like other network‑rejection causes that trigger a back‑off timer; specifically, for cause #70 the UE’s back‑off timer handling is defined in clause 6.2.12 and the UE shall not stop the timer on PLMN/SNPN change, inter‑system change, or registration over another access type [S3].
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `B02`.

- Reranked 1: `ts-24.501-r18-v18.14.0-B.1-s1-c0004`
````text
5GSM cause is used by the network to indicate that only PDU session types IPv4, IPv6 or IPv4v6 are allowed for the requested IP connectivity.

Cause #58 – PDU session type Unstructured only allowed

This 5GSM cause is used by the network to indicate that only PDU session type Unstructured is allowed for the requested DN connectivity.

Cause #59 – Unsupported 5QI value

This 5GSM cause is used by the network if the 5QI indicated in the UE request cannot be supported.

Cause #61 – PDU session type Ethernet only allowed

This 5GSM cause is used by the network to indicate that only PDU session type Ethernet is allowed for the requested DN connectivity.

Cause #67 – Insufficient resources for specific slice and DNN

This 5GSM cause is by the network to indicate that the requested service cannot be provided due to insufficient resources for specific slice and DNN or maximum group data rate on a 5G VN group identified by a specific slice and DNN has been exceeded.

Cause #68 – Not supported SSC mode

This 5GSM cause is used by the network to indicate that the requested SSC mode is not supported.

Cause #69 – Insufficient resources for specific slice

This 5GSM cause is used by the network to indicate that the requested service cannot be provided due to insufficient resources for specific slice, maximum number of PDU sessions on a specific slice has been already reached, data rate on a specific slice has been exceeded, or UE-Slice-MBR has been exceeded.

Cause #70 – Missing or unknown DNN in a slice

This 5GSM cause is used by the network to indicate that the requested service was rejected by the external DN because the DNN was not included although required or if the DNN could not be resolved, in the slice.

Cause #81 – Invalid PTI value
````


- Reranked 2: `ts-24.501-r18-v18.14.0-6.4.1.4.1-s1-c0001`
````text
If the connectivity with the requested DN is rejected by the network, the SMF shall create a PDU SESSION ESTABLISHMENT REJECT message.

The SMF shall set the 5GSM cause IE of the PDU SESSION ESTABLISHMENT REJECT message to indicate the reason for rejecting the PDU session establishment.

The 5GSM cause IE typically indicates one of the following SM cause values:

#8	operator determined barring;

#26	insufficient resources;

#27	missing or unknown DNN;

#28	unknown PDU session type;

#29	user authentication or authorization failed;

#31	request rejected, unspecified;

#32	service option not supported;

#33	requested service option not subscribed;

#35	PTI already in use;

#38	network failure;

#39	reactivation requested;

#46	out of LADN service area;

#50	PDU session type IPv4 only allowed;

#51	PDU session type IPv6 only allowed;

#54	PDU session does not exist;

#57:	PDU session type IPv4v6 only allowed;

#58:	PDU session type Unstructured only allowed;

#61:	PDU session type Ethernet only allowed;

#67	insufficient resources for specific slice and DNN;

#68	not supported SSC mode;

#69	insufficient resources for specific slice;

#70	missing or unknown DNN in a slice;

#82	maximum data rate per UE for user-plane integrity protection is too low;

#86	UAS services not allowed; or

#95 – 111	protocol errors.

If the PDU SESSION ESTABLISHMENT REQUEST message includes a PDU session type IE set to "IPv6", and the subscription, the SMF configuration, or both, are limited to IPv4 only for the requested DNN, the SMF shall include the 5GSM cause value #50 "PDU session type IPv4 only allowed" in the 5GSM cause IE of the PDU SESSION ESTABLISHMENT REJECT message.
````


- Reranked 3: `ts-24.501-r18-v18.14.0-6.4.1.4.3-s1-c0012`
````text
entry of the "list of subscriber data", until the back-off timer expires, the UE is switched off, the UICC containing the USIM is removed or the selected entry of the "list of subscriber data" is updated; and

c)	For 5GSM cause values different from #8 "operator determined barring", #27 "missing or unknown DNN", #32 "service option not supported", #33 "requested service option not subscribed" and #70 "missing or unknown DNN in a slice", the UE behaviour regarding the start of a back-off timer is specified in clause 6.2.12.

The UE shall not stop any back-off timer:

a)	upon a PLMN or SNPN change;

b)	upon an inter-system change; or

c)	upon registration over another access type.

If the network indicates that a back-off timer for the PDU session establishment procedure is deactivated, then it remains deactivated;

a)	upon a PLMN or SNPN change;

b)	upon an inter-system change; or

c)	upon registration over another access type.

NOTE 5:	This means the back-off timer can still be running or be deactivated for the given 5GSM procedure when the UE returns to the PLMN or SNPN or when it performs inter-system change back from S1 mode to N1 mode. Thus, the UE can still be prevented from sending another PDU SESSION ESTABLISHMENT REQUEST message for the combination of [PLMN, DNN, (mapped) HPLMN S-NSSAI], [PLMN, DNN, no S-NSSAI], [PLMN, no DNN, (mapped) HPLMN S-NSSAI], [PLMN, no DNN, no S-NSSAI], [PLMN, DNN], or [PLMN, no DNN] in the PLMN, or for the combination of [SNPN, the selected entry of the "list of subscriber data" or selected PLMN subscription, DNN, (mapped) subscribed S-NSSAI], [SNPN, the selected entry of the "list of subscriber data" or selected PLMN subscription, DNN, no S-NSSAI], [SNPN, the selected entry of the "list of subscriber data" or selected PLMN
````


- Reranked 4: `ts-24.501-r18-v18.14.0-F-s1-c0063`
````text
| Change history |  |  |  |  |  |  |  |
| 2019-06 | CT#84 | CP-191124 | 1245 | 1 | A | Indication of syntactical or semantic errors related to SM policy association to UE | 16.1.0 |
| 2019-06 | CT#84 | CP-191135 | 1246 | 3 | F | Clean-up of general section for 5GMM aspects of network slicing | 16.1.0 |
| 2019-06 | CT#84 | CP-191135 | 1247 |  | F | Request from the upper layers to perform emergency service fallback | 16.1.0 |
| 2019-06 | CT#84 | CP-191135 | 1248 |  | F | Non-overlapping tracking areas | 16.1.0 |
| 2019-06 | CT#84 | CP-191146 | 1249 | 1 | C | 5GSM cause values #27, #50, #51 and #70 for SINE_5G | 16.1.0 |
| 2019-06 | CT#84 | CP-191123 | 1251 | 1 | A | Correction to handling of cause #72 | 16.1.0 |
| 2019-06 | CT#84 | CP-191135 | 1254 | 2 | F | Originating MMTEL voice due to upper layers request while T3346 is running | 16.1.0 |
| 2019-06 | CT#84 | CP-191135 | 1257 |  | F | Shared or valid 5G NAS security context | 16.1.0 |
| 2019-06 | CT#84 | CP-191135 | 1264 | 1 | F | EAP-success of EAP-TLS received in SECURITY MODE COMMAND | 16.1.0 |
| 2019-09 | CT#85 | CP-192073 | 1056 | 5 | B | Provisioning of an allowed CAG list and a CAG access only indication | 16.2.0 |
| 2019-09 | CT#85 | CP-192073 | 1057 | 8 | B | 5GMM cause value for CAG | 16.2.0 |
| 2019-09 | CT#85 | CP-192056 | 1189 | 3 | F | PDU session modication command not forwarded to 5G AN | 16.2.0 |
| 2019-09 | CT#85 | CP-192073 | 1236 | 3 | B | Storage for CAG information | 16.2.0 |
| 2019-09 | CT#85 | CP-192060 | 1269 | 2 | B | Procedure for Multiple Access upgrade of PDU Session | 16.2.0 |
| 2019-09 | CT#85 | CP-192056 | 1270 | 1 | F | Handling the non-current 5G NAS security context after inter-system change from N1 mode to S1 mode | 16.2.0 |
````


- Reranked 5: `ts-24.501-r18-v18.14.0-B.2-s1-c0001`
````text
Cause #95 – Semantically incorrect message

This 5GSM cause is used to report receipt of a message with semantically incorrect contents.

Cause #96 – Invalid mandatory information

This 5GSM cause indicates that the equipment sending this 5GSM cause has received a message with a non-semantical mandatory IE error.

Cause #97 – Message type non-existent or not implemented

This 5GSM cause indicates that the equipment sending this 5GSM cause has received a message with a message type it does not recognize either because this is a message not defined, or defined but not implemented by the equipment sending this 5GSM cause.

Cause #98 – Message type not compatible with protocol state

This 5GSM cause indicates that the equipment sending this 5GSM cause has received a message not compatible with the protocol state.

Cause #99 – Information element non-existent or not implemented

This 5GSM cause indicates that the equipment sending this 5GSM cause has received a message which includes information elements not recognized because the information element identifier is not defined or it is defined but not implemented by the equipment sending the 5GSM cause. However, the information element is not required to be present in the message in order for the equipment sending the 5GSM cause to process the message.

Cause #100 – Conditional IE error

This 5GSM cause indicates that the equipment sending this cause has received a message with conditional IE errors.

Cause #101 – Message not compatible with protocol state

This 5GSM cause indicates that a message has been received which is incompatible with the protocol state.

Cause #111 – Protocol error, unspecified

This 5GSM cause is used to report a protocol error event only when no other 5GSM cause in the protocol error class applies.
````


### Exact context sent to Groq


````text
{"question": "What does 5GSM cause #70 mean, and when is it used?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "B.1", "section_title": "Causes related to nature of request", "chunk_id": "ts-24.501-r18-v18.14.0-B.1-s1-c0004", "text": "5GSM cause is used by the network to indicate that only PDU session types IPv4, IPv6 or IPv4v6 are allowed for the requested IP connectivity.\n\nCause #58 – PDU session type Unstructured only allowed\n\nThis 5GSM cause is used by the network to indicate that only PDU session type Unstructured is allowed for the requested DN connectivity.\n\nCause #59 – Unsupported 5QI value\n\nThis 5GSM cause is used by the network if the 5QI indicated in the UE request cannot be supported.\n\nCause #61 – PDU session type Ethernet only allowed\n\nThis 5GSM cause is used by the network to indicate that only PDU session type Ethernet is allowed for the requested DN connectivity.\n\nCause #67 – Insufficient resources for specific slice and DNN\n\nThis 5GSM cause is by the network to indicate that the requested service cannot be provided due to insufficient resources for specific slice and DNN or maximum group data rate on a 5G VN group identified by a specific slice and DNN has been exceeded.\n\nCause #68 – Not supported SSC mode\n\nThis 5GSM cause is used by the network to indicate that the requested SSC mode is not supported.\n\nCause #69 – Insufficient resources for specific slice\n\nThis 5GSM cause is used by the network to indicate that the requested service cannot be provided due to insufficient resources for specific slice, maximum number of PDU sessions on a specific slice has been already reached, data rate on a specific slice has been exceeded, or UE-Slice-MBR has been exceeded.\n\nCause #70 – Missing or unknown DNN in a slice\n\nThis 5GSM cause is used by the network to indicate that the requested service was rejected by the external DN because the DNN was not included although required or if the DNN could not be resolved, in the slice.\n\nCause #81 – Invalid PTI value"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "6.4.1.4.1", "section_title": "General", "chunk_id": "ts-24.501-r18-v18.14.0-6.4.1.4.1-s1-c0001", "text": "If the connectivity with the requested DN is rejected by the network, the SMF shall create a PDU SESSION ESTABLISHMENT REJECT message.\n\nThe SMF shall set the 5GSM cause IE of the PDU SESSION ESTABLISHMENT REJECT message to indicate the reason for rejecting the PDU session establishment.\n\nThe 5GSM cause IE typically indicates one of the following SM cause values:\n\n#8\toperator determined barring;\n\n#26\tinsufficient resources;\n\n#27\tmissing or unknown DNN;\n\n#28\tunknown PDU session type;\n\n#29\tuser authentication or authorization failed;\n\n#31\trequest rejected, unspecified;\n\n#32\tservice option not supported;\n\n#33\trequested service option not subscribed;\n\n#35\tPTI already in use;\n\n#38\tnetwork failure;\n\n#39\treactivation requested;\n\n#46\tout of LADN service area;\n\n#50\tPDU session type IPv4 only allowed;\n\n#51\tPDU session type IPv6 only allowed;\n\n#54\tPDU session does not exist;\n\n#57:\tPDU session type IPv4v6 only allowed;\n\n#58:\tPDU session type Unstructured only allowed;\n\n#61:\tPDU session type Ethernet only allowed;\n\n#67\tinsufficient resources for specific slice and DNN;\n\n#68\tnot supported SSC mode;\n\n#69\tinsufficient resources for specific slice;\n\n#70\tmissing or unknown DNN in a slice;\n\n#82\tmaximum data rate per UE for user-plane integrity protection is too low;\n\n#86\tUAS services not allowed; or\n\n#95 – 111\tprotocol errors.\n\nIf the PDU SESSION ESTABLISHMENT REQUEST message includes a PDU session type IE set to \"IPv6\", and the subscription, the SMF configuration, or both, are limited to IPv4 only for the requested DNN, the SMF shall include the 5GSM cause value #50 \"PDU session type IPv4 only allowed\" in the 5GSM cause IE of the PDU SESSION ESTABLISHMENT REJECT message."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "6.4.1.4.3", "section_title": "Handling of network rejection not due to congestion control", "chunk_id": "ts-24.501-r18-v18.14.0-6.4.1.4.3-s1-c0012", "text": "entry of the \"list of subscriber data\", until the back-off timer expires, the UE is switched off, the UICC containing the USIM is removed or the selected entry of the \"list of subscriber data\" is updated; and\n\nc)\tFor 5GSM cause values different from #8 \"operator determined barring\", #27 \"missing or unknown DNN\", #32 \"service option not supported\", #33 \"requested service option not subscribed\" and #70 \"missing or unknown DNN in a slice\", the UE behaviour regarding the start of a back-off timer is specified in clause 6.2.12.\n\nThe UE shall not stop any back-off timer:\n\na)\tupon a PLMN or SNPN change;\n\nb)\tupon an inter-system change; or\n\nc)\tupon registration over another access type.\n\nIf the network indicates that a back-off timer for the PDU session establishment procedure is deactivated, then it remains deactivated;\n\na)\tupon a PLMN or SNPN change;\n\nb)\tupon an inter-system change; or\n\nc)\tupon registration over another access type.\n\nNOTE 5:\tThis means the back-off timer can still be running or be deactivated for the given 5GSM procedure when the UE returns to the PLMN or SNPN or when it performs inter-system change back from S1 mode to N1 mode. Thus, the UE can still be prevented from sending another PDU SESSION ESTABLISHMENT REQUEST message for the combination of [PLMN, DNN, (mapped) HPLMN S-NSSAI], [PLMN, DNN, no S-NSSAI], [PLMN, no DNN, (mapped) HPLMN S-NSSAI], [PLMN, no DNN, no S-NSSAI], [PLMN, DNN], or [PLMN, no DNN] in the PLMN, or for the combination of [SNPN, the selected entry of the \"list of subscriber data\" or selected PLMN subscription, DNN, (mapped) subscribed S-NSSAI], [SNPN, the selected entry of the \"list of subscriber data\" or selected PLMN subscription, DNN, no S-NSSAI], [SNPN, the selected entry of the \"list of subscriber data\" or selected PLMN"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S4", "section_number": "B.2", "section_title": "Protocol errors (e.g. unknown message)", "chunk_id": "ts-24.501-r18-v18.14.0-B.2-s1-c0001", "text": "Cause #95 – Semantically incorrect message\n\nThis 5GSM cause is used to report receipt of a message with semantically incorrect contents.\n\nCause #96 – Invalid mandatory information\n\nThis 5GSM cause indicates that the equipment sending this 5GSM cause has received a message with a non-semantical mandatory IE error.\n\nCause #97 – Message type non-existent or not implemented\n\nThis 5GSM cause indicates that the equipment sending this 5GSM cause has received a message with a message type it does not recognize either because this is a message not defined, or defined but not implemented by the equipment sending this 5GSM cause.\n\nCause #98 – Message type not compatible with protocol state\n\nThis 5GSM cause indicates that the equipment sending this 5GSM cause has received a message not compatible with the protocol state.\n\nCause #99 – Information element non-existent or not implemented\n\nThis 5GSM cause indicates that the equipment sending this 5GSM cause has received a message which includes information elements not recognized because the information element identifier is not defined or it is defined but not implemented by the equipment sending the 5GSM cause. However, the information element is not required to be present in the message in order for the equipment sending the 5GSM cause to process the message.\n\nCause #100 – Conditional IE error\n\nThis 5GSM cause indicates that the equipment sending this cause has received a message with conditional IE errors.\n\nCause #101 – Message not compatible with protocol state\n\nThis 5GSM cause indicates that a message has been received which is incompatible with the protocol state.\n\nCause #111 – Protocol error, unspecified\n\nThis 5GSM cause is used to report a protocol error event only when no other 5GSM cause in the protocol error class applies."}]}
````


### Generated citations and resolved passages

- `[S1]` TS 24.501 V18.14.0 §B.1 Causes related to nature of request (`ts-24.501-r18-v18.14.0-B.1-s1-c0004`)
````text
5GSM cause is used by the network to indicate that only PDU session types IPv4, IPv6 or IPv4v6 are allowed for the requested IP connectivity.

Cause #58 – PDU session type Unstructured only allowed

This 5GSM cause is used by the network to indicate that only PDU session type Unstructured is allowed for the requested DN connectivity.

Cause #59 – Unsupported 5QI value

This 5GSM cause is used by the network if the 5QI indicated in the UE request cannot be supported.

Cause #61 – PDU session type Ethernet only allowed

This 5GSM cause is used by the network to indicate that only PDU session type Ethernet is allowed for the requested DN connectivity.

Cause #67 – Insufficient resources for specific slice and DNN

This 5GSM cause is by the network to indicate that the requested service cannot be provided due to insufficient resources for specific slice and DNN or maximum group data rate on a 5G VN group identified by a specific slice and DNN has been exceeded.

Cause #68 – Not supported SSC mode

This 5GSM cause is used by the network to indicate that the requested SSC mode is not supported.

Cause #69 – Insufficient resources for specific slice

This 5GSM cause is used by the network to indicate that the requested service cannot be provided due to insufficient resources for specific slice, maximum number of PDU sessions on a specific slice has been already reached, data rate on a specific slice has been exceeded, or UE-Slice-MBR has been exceeded.

Cause #70 – Missing or unknown DNN in a slice

This 5GSM cause is used by the network to indicate that the requested service was rejected by the external DN because the DNN was not included although required or if the DNN could not be resolved, in the slice.

Cause #81 – Invalid PTI value
````


- `[S2]` TS 24.501 V18.14.0 §6.4.1.4.1 General (`ts-24.501-r18-v18.14.0-6.4.1.4.1-s1-c0001`)
````text
If the connectivity with the requested DN is rejected by the network, the SMF shall create a PDU SESSION ESTABLISHMENT REJECT message.

The SMF shall set the 5GSM cause IE of the PDU SESSION ESTABLISHMENT REJECT message to indicate the reason for rejecting the PDU session establishment.

The 5GSM cause IE typically indicates one of the following SM cause values:

#8	operator determined barring;

#26	insufficient resources;

#27	missing or unknown DNN;

#28	unknown PDU session type;

#29	user authentication or authorization failed;

#31	request rejected, unspecified;

#32	service option not supported;

#33	requested service option not subscribed;

#35	PTI already in use;

#38	network failure;

#39	reactivation requested;

#46	out of LADN service area;

#50	PDU session type IPv4 only allowed;

#51	PDU session type IPv6 only allowed;

#54	PDU session does not exist;

#57:	PDU session type IPv4v6 only allowed;

#58:	PDU session type Unstructured only allowed;

#61:	PDU session type Ethernet only allowed;

#67	insufficient resources for specific slice and DNN;

#68	not supported SSC mode;

#69	insufficient resources for specific slice;

#70	missing or unknown DNN in a slice;

#82	maximum data rate per UE for user-plane integrity protection is too low;

#86	UAS services not allowed; or

#95 – 111	protocol errors.

If the PDU SESSION ESTABLISHMENT REQUEST message includes a PDU session type IE set to "IPv6", and the subscription, the SMF configuration, or both, are limited to IPv4 only for the requested DNN, the SMF shall include the 5GSM cause value #50 "PDU session type IPv4 only allowed" in the 5GSM cause IE of the PDU SESSION ESTABLISHMENT REJECT message.
````


- `[S3]` TS 24.501 V18.14.0 §6.4.1.4.3 Handling of network rejection not due to congestion control (`ts-24.501-r18-v18.14.0-6.4.1.4.3-s1-c0012`)
````text
entry of the "list of subscriber data", until the back-off timer expires, the UE is switched off, the UICC containing the USIM is removed or the selected entry of the "list of subscriber data" is updated; and

c)	For 5GSM cause values different from #8 "operator determined barring", #27 "missing or unknown DNN", #32 "service option not supported", #33 "requested service option not subscribed" and #70 "missing or unknown DNN in a slice", the UE behaviour regarding the start of a back-off timer is specified in clause 6.2.12.

The UE shall not stop any back-off timer:

a)	upon a PLMN or SNPN change;

b)	upon an inter-system change; or

c)	upon registration over another access type.

If the network indicates that a back-off timer for the PDU session establishment procedure is deactivated, then it remains deactivated;

a)	upon a PLMN or SNPN change;

b)	upon an inter-system change; or

c)	upon registration over another access type.

NOTE 5:	This means the back-off timer can still be running or be deactivated for the given 5GSM procedure when the UE returns to the PLMN or SNPN or when it performs inter-system change back from S1 mode to N1 mode. Thus, the UE can still be prevented from sending another PDU SESSION ESTABLISHMENT REQUEST message for the combination of [PLMN, DNN, (mapped) HPLMN S-NSSAI], [PLMN, DNN, no S-NSSAI], [PLMN, no DNN, (mapped) HPLMN S-NSSAI], [PLMN, no DNN, no S-NSSAI], [PLMN, DNN], or [PLMN, no DNN] in the PLMN, or for the combination of [SNPN, the selected entry of the "list of subscriber data" or selected PLMN subscription, DNN, (mapped) subscribed S-NSSAI], [SNPN, the selected entry of the "list of subscriber data" or selected PLMN subscription, DNN, no S-NSSAI], [SNPN, the selected entry of the "list of subscriber data" or selected PLMN
````


### Reviewer fields

-   Correctness (0--2): **1** --- The cause meaning and use condition
    are correct, but the additional back-off-timer explanation contains
    a misleading statement about cause #70.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- Cause #70 is "Missing or unknown DNN in a
        slice."
    -   C2 \[supported\] --- The network uses it when the external DN
        rejects the request because a required DNN is absent or the DNN
        cannot be resolved in the slice.
    -   C3 \[partially supported\] --- The general statement that
        running back-off timers are not stopped on PLMN/SNPN,
        inter-system or access changes is in the excerpt. However, the
        excerpt explicitly excludes cause #70 from the group whose
        timer-start behavior is specified in §6.2.12; the answer
        incorrectly says cause #70 handling is defined there.
-   Fully supported claims / total claims: **2/3 fully supported; 1/3
    partially supported**.
-   Citation review (claim, citation, label, evidence):
    -   \[S1\] \[supported\] --- The cause definition and external-DN
        rejection condition are stated directly.
    -   \[S2\] \[partially supported\] --- It lists cause #70 among
        establishment-reject causes, but does not establish the detailed
        cause-#70 condition by itself.
    -   \[S3\] \[partially supported\] --- It supports the general
        non-stopping rule, but contradicts the claim that cause #70's
        timer-start handling is specified in §6.2.12.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: The clause 6.2.12
    statement is unsupported and misreads the explicit cause-#70
    exception in \[S3\].
-   Reviewer comments: Keep the first two sentences. Remove the extra
    timer paragraph unless its cause-specific behavior is verified
    against the correct procedure text.

## B03 — Where is the extended protocol discriminator (EPD) in a 5GS NAS message, and how is it set in the header of a security-protected 5GS NAS message?

Category: `ts_24_501`

### Reference answer

The EPD occupies bits 1–8 of the first octet. In the header of a security-protected 5GS NAS message, it is encoded as “5GS mobility management messages.”

### Expected answer points

- The EPD occupies bits 1–8 of the first octet. (`ts-24.501-r18-v18.14.0-9.2-s1-c0001`)
- The protected outer header encodes it as 5GS mobility management messages. (`ts-24.501-r18-v18.14.0-9.2-s1-c0001`)

### Expected citations

- TS 24.501 V18.14.0 §9.2 Extended protocol discriminator (`ts-24.501-r18-v18.14.0-9.2-s1-c0001`)

### Actual generated answer


````text
The Extended protocol discriminator (EPD) occupies bits 1 to 8 of the first octet of every 5GS NAS message [S1]. In a security‑protected 5GS NAS message the first IE is the EPD, followed by the security header type, MAC, sequence number and the plain NAS payload [S3][S4]. The value of the EPD in the header of a security‑protected message is set to indicate “5GS mobility management messages” as defined in 3GPP TS 24.007 [S1].
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `B03`.

- Reranked 1: `ts-24.501-r18-v18.14.0-9.2-s1-c0001`
````text
Bits 1 to 8 of the first octet of every 5GS NAS message contain the Extended protocol discriminator (EPD) IE. The EPD and its use are defined in 3GPP TS 24.007 [11]. The extended protocol discriminator in the header (see 3GPP TS 24.007 [11]) of a security protected 5GS NAS message is encoded as "5GS mobility management messages".
````


- Reranked 2: `ts-24.501-r18-v18.14.0-4.4.6-s1-c0003`
````text
GUTI;

-	UE status;

-	EPS NAS message container;

-	NID; and

-	UE determined PLMN with disaster condition.

When the initial NAS message is a DEREGISTRATION REQUEST message, the cleartext IEs are:

-	Extended protocol discriminator;

-	Security header type;

-	Spare half octet;

-	De-registration request message identity;

-	De-registration type;

-	ngKSI; and

-	5GS mobile identity.

When the initial NAS message is a SERVICE REQUEST message, the cleartext IEs are:

-	Extended protocol discriminator;

-	Security header type;

-	Spare half octet;

-	ngKSI;

-	Service request message identity;

-	Service type; and

-	5G-S-TMSI.

When the initial NAS message is a CONTROL PLANE SERVICE REQUEST message, the cleartext IEs are:

-	Extended protocol discriminator;

-	Security header type;

-	Spare half octet;

-	ngKSI;

-	Control plane service request message identity; and

-	Control plane service type.

When the UE sends a REGISTRATION REQUEST, DEREGISTRATION REQUEST, SERVICE REQUEST or CONTROL PLANE SERVICE REQUEST message that includes a NAS message container IE, the UE shall set the security header type of the initial NAS message to "integrity protected".

When the AMF receives an integrity protected initial NAS message which includes a NAS message container IE, the AMF shall decipher the value part of the NAS message container IE. If the received initial NAS message is a REGISTRATION REQUEST, DEREGISTRATION REQUEST, or a SERVICE REQUEST message, the AMF shall consider the NAS message that is obtained from the NAS message container IE as the initial NAS message that triggered the procedure.
````


- Reranked 3: `ts-24.501-r18-v18.14.0-9.1.1-s1-c0001`
````text
Within the protocols defined in the present document, every 5GS NAS message is a standard L3 message as defined in 3GPP TS 24.007 [11]. This means that the message consists of the following parts:

1)	if the message is a plain 5GS NAS message:

a)	extended protocol discriminator;

b)	security header type associated with a half spare octet or PDU session identity;

c)	procedure transaction identity;

d)	message type;

e)	other information elements, as required.

2)	if the message is a security protected 5GS NAS message:

a)	extended protocol discriminator;

b)	security header type associated with a half spare octet;

c)	message authentication code;

d)	sequence number;

e)	plain 5GS NAS message, as defined in item 1

The organization of a plain 5GS NAS message is illustrated in the example shown in figure 9.1.1.1.
````


- Reranked 4: `ts-24.501-r18-v18.14.0-8.2.28.1-s1-c0002`
````text
Table 8.2.28.1.1: SECURITY PROTECTED 5GS NAS MESSAGE message content
| IEI | Information Element | Type/Reference | Presence | Format | Length |
|  | Extended protocol discriminator | Extended protocol discriminator\n9.2 | M | V | 1 |
|  | Security header type | Security header type\n9.3 | M | V | 1/2 |
|  | Spare half octet | Spare half octet\n9.5 | M | V | 1/2 |
|  | Message authentication code | Message authentication code\n9.8 | M | V | 4 |
|  | Sequence number | Sequence number\n9.10 | M | V | 1 |
|  | Plain 5GS NAS message | Plain 5GS NAS message\n9.9 | M | V | 3-n |
````


- Reranked 5: `ts-24.501-r18-v18.14.0-8.2.12.1-s1-c0002`
````text
Table 8.2.12.1.1: DEREGISTRATION REQUEST message content
| IEI | Information Element | Type/Reference | Presence | Format | Length |
|  | Extended protocol discriminator | Extended protocol discriminator\n9.2 | M | V | 1 |
|  | Security header type | Security header type\n9.3 | M | V | 1/2 |
|  | Spare half octet | Spare half octet\n9.5 | M | V | 1/2 |
|  | De-registration request message identity | Message type\n9.7 | M | V | 1 |
|  | De-registration type | De-registration type\n9.11.3.20 | M | V | 1/2 |
|  | ngKSI | NAS key set identifier\n9.11.3.32 | M | V | 1/2 |
|  | 5GS mobile identity | 5GS mobile identity\n9.11.3.4 | M | LV-E | 6-n |
| 3C | Unavailability information | Unavailability information\n9.11.2.20 | O | TLV | 3-9 |
| 71 | NAS message container | NAS message container\n9.11.3.33 | O | TLV-E | 4-n |
````


### Exact context sent to Groq


````text
{"question": "Where is the extended protocol discriminator (EPD) in a 5GS NAS message, and how is it set in the header of a security-protected 5GS NAS message?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "9.2", "section_title": "Extended protocol discriminator", "chunk_id": "ts-24.501-r18-v18.14.0-9.2-s1-c0001", "text": "Bits 1 to 8 of the first octet of every 5GS NAS message contain the Extended protocol discriminator (EPD) IE. The EPD and its use are defined in 3GPP TS 24.007 [11]. The extended protocol discriminator in the header (see 3GPP TS 24.007 [11]) of a security protected 5GS NAS message is encoded as \"5GS mobility management messages\"."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "4.4.6", "section_title": "Protection of initial NAS signalling messages", "chunk_id": "ts-24.501-r18-v18.14.0-4.4.6-s1-c0003", "text": "GUTI;\n\n-\tUE status;\n\n-\tEPS NAS message container;\n\n-\tNID; and\n\n-\tUE determined PLMN with disaster condition.\n\nWhen the initial NAS message is a DEREGISTRATION REQUEST message, the cleartext IEs are:\n\n-\tExtended protocol discriminator;\n\n-\tSecurity header type;\n\n-\tSpare half octet;\n\n-\tDe-registration request message identity;\n\n-\tDe-registration type;\n\n-\tngKSI; and\n\n-\t5GS mobile identity.\n\nWhen the initial NAS message is a SERVICE REQUEST message, the cleartext IEs are:\n\n-\tExtended protocol discriminator;\n\n-\tSecurity header type;\n\n-\tSpare half octet;\n\n-\tngKSI;\n\n-\tService request message identity;\n\n-\tService type; and\n\n-\t5G-S-TMSI.\n\nWhen the initial NAS message is a CONTROL PLANE SERVICE REQUEST message, the cleartext IEs are:\n\n-\tExtended protocol discriminator;\n\n-\tSecurity header type;\n\n-\tSpare half octet;\n\n-\tngKSI;\n\n-\tControl plane service request message identity; and\n\n-\tControl plane service type.\n\nWhen the UE sends a REGISTRATION REQUEST, DEREGISTRATION REQUEST, SERVICE REQUEST or CONTROL PLANE SERVICE REQUEST message that includes a NAS message container IE, the UE shall set the security header type of the initial NAS message to \"integrity protected\".\n\nWhen the AMF receives an integrity protected initial NAS message which includes a NAS message container IE, the AMF shall decipher the value part of the NAS message container IE. If the received initial NAS message is a REGISTRATION REQUEST, DEREGISTRATION REQUEST, or a SERVICE REQUEST message, the AMF shall consider the NAS message that is obtained from the NAS message container IE as the initial NAS message that triggered the procedure."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "9.1.1", "section_title": "NAS message format", "chunk_id": "ts-24.501-r18-v18.14.0-9.1.1-s1-c0001", "text": "Within the protocols defined in the present document, every 5GS NAS message is a standard L3 message as defined in 3GPP TS 24.007 [11]. This means that the message consists of the following parts:\n\n1)\tif the message is a plain 5GS NAS message:\n\na)\textended protocol discriminator;\n\nb)\tsecurity header type associated with a half spare octet or PDU session identity;\n\nc)\tprocedure transaction identity;\n\nd)\tmessage type;\n\ne)\tother information elements, as required.\n\n2)\tif the message is a security protected 5GS NAS message:\n\na)\textended protocol discriminator;\n\nb)\tsecurity header type associated with a half spare octet;\n\nc)\tmessage authentication code;\n\nd)\tsequence number;\n\ne)\tplain 5GS NAS message, as defined in item 1\n\nThe organization of a plain 5GS NAS message is illustrated in the example shown in figure 9.1.1.1."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S4", "section_number": "8.2.28.1", "section_title": "Message definition", "chunk_id": "ts-24.501-r18-v18.14.0-8.2.28.1-s1-c0002", "text": "Table 8.2.28.1.1: SECURITY PROTECTED 5GS NAS MESSAGE message content\n| IEI | Information Element | Type/Reference | Presence | Format | Length |\n|  | Extended protocol discriminator | Extended protocol discriminator\\n9.2 | M | V | 1 |\n|  | Security header type | Security header type\\n9.3 | M | V | 1/2 |\n|  | Spare half octet | Spare half octet\\n9.5 | M | V | 1/2 |\n|  | Message authentication code | Message authentication code\\n9.8 | M | V | 4 |\n|  | Sequence number | Sequence number\\n9.10 | M | V | 1 |\n|  | Plain 5GS NAS message | Plain 5GS NAS message\\n9.9 | M | V | 3-n |"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S5", "section_number": "8.2.12.1", "section_title": "Message definition", "chunk_id": "ts-24.501-r18-v18.14.0-8.2.12.1-s1-c0002", "text": "Table 8.2.12.1.1: DEREGISTRATION REQUEST message content\n| IEI | Information Element | Type/Reference | Presence | Format | Length |\n|  | Extended protocol discriminator | Extended protocol discriminator\\n9.2 | M | V | 1 |\n|  | Security header type | Security header type\\n9.3 | M | V | 1/2 |\n|  | Spare half octet | Spare half octet\\n9.5 | M | V | 1/2 |\n|  | De-registration request message identity | Message type\\n9.7 | M | V | 1 |\n|  | De-registration type | De-registration type\\n9.11.3.20 | M | V | 1/2 |\n|  | ngKSI | NAS key set identifier\\n9.11.3.32 | M | V | 1/2 |\n|  | 5GS mobile identity | 5GS mobile identity\\n9.11.3.4 | M | LV-E | 6-n |\n| 3C | Unavailability information | Unavailability information\\n9.11.2.20 | O | TLV | 3-9 |\n| 71 | NAS message container | NAS message container\\n9.11.3.33 | O | TLV-E | 4-n |"}]}
````


### Generated citations and resolved passages

- `[S1]` TS 24.501 V18.14.0 §9.2 Extended protocol discriminator (`ts-24.501-r18-v18.14.0-9.2-s1-c0001`)
````text
Bits 1 to 8 of the first octet of every 5GS NAS message contain the Extended protocol discriminator (EPD) IE. The EPD and its use are defined in 3GPP TS 24.007 [11]. The extended protocol discriminator in the header (see 3GPP TS 24.007 [11]) of a security protected 5GS NAS message is encoded as "5GS mobility management messages".
````


- `[S3]` TS 24.501 V18.14.0 §9.1.1 NAS message format (`ts-24.501-r18-v18.14.0-9.1.1-s1-c0001`)
````text
Within the protocols defined in the present document, every 5GS NAS message is a standard L3 message as defined in 3GPP TS 24.007 [11]. This means that the message consists of the following parts:

1)	if the message is a plain 5GS NAS message:

a)	extended protocol discriminator;

b)	security header type associated with a half spare octet or PDU session identity;

c)	procedure transaction identity;

d)	message type;

e)	other information elements, as required.

2)	if the message is a security protected 5GS NAS message:

a)	extended protocol discriminator;

b)	security header type associated with a half spare octet;

c)	message authentication code;

d)	sequence number;

e)	plain 5GS NAS message, as defined in item 1

The organization of a plain 5GS NAS message is illustrated in the example shown in figure 9.1.1.1.
````


- `[S4]` TS 24.501 V18.14.0 §8.2.28.1 Message definition (`ts-24.501-r18-v18.14.0-8.2.28.1-s1-c0002`)
````text
Table 8.2.28.1.1: SECURITY PROTECTED 5GS NAS MESSAGE message content
| IEI | Information Element | Type/Reference | Presence | Format | Length |
|  | Extended protocol discriminator | Extended protocol discriminator\n9.2 | M | V | 1 |
|  | Security header type | Security header type\n9.3 | M | V | 1/2 |
|  | Spare half octet | Spare half octet\n9.5 | M | V | 1/2 |
|  | Message authentication code | Message authentication code\n9.8 | M | V | 4 |
|  | Sequence number | Sequence number\n9.10 | M | V | 1 |
|  | Plain 5GS NAS message | Plain 5GS NAS message\n9.9 | M | V | 3-n |
````


### Reviewer fields

-   Correctness (0--2): **2** --- Correctly gives the EPD position and
    its protected-header encoding.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- "Bits 1 to 8 of the first octet" contain
        the EPD.
    -   C2 \[supported\] --- The protected-message header EPD is encoded
        as "5GS mobility management messages."
    -   C3 \[supported\] --- The message-format excerpts show the EPD
        before the security header type, MAC, sequence number and
        protected NAS payload.
-   Fully supported claims / total claims: **3/3 (100%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S1\] \[supported\] --- §9.2 directly supports the bit position
        and protected-header value.
    -   \[S3\] \[supported\] --- §9.1.1 supports the security-protected
        NAS message structure.
    -   \[S4\] \[supported\] --- The SECURITY PROTECTED 5GS NAS MESSAGE
        table confirms the IE order.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: None.
-   Reviewer comments: Complete, technically precise answer.

## B04 — Who sends PDU SESSION RELEASE COMMAND, and which mandatory information element gives the cause?

Category: `ts_24_501`

### Reference answer

The SMF sends PDU SESSION RELEASE COMMAND to the UE. The mandatory 5GSM cause IE carries the cause.

### Expected answer points

- The SMF sends PDU SESSION RELEASE COMMAND to the UE. (`ts-24.501-r18-v18.14.0-8.3.14.1-s1-c0001`)
- 5GSM cause is a mandatory IE. (`ts-24.501-r18-v18.14.0-8.3.14.1-s1-c0002`)

### Expected citations

- TS 24.501 V18.14.0 §8.3.14.1 Message definition (`ts-24.501-r18-v18.14.0-8.3.14.1-s1-c0001`)
- TS 24.501 V18.14.0 §8.3.14.1 Message definition (`ts-24.501-r18-v18.14.0-8.3.14.1-s1-c0002`)

### Actual generated answer


````text
A grounded answer could not be produced from the retrieved evidence.
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `B04`.

- Reranked 1: `ts-24.501-r18-v18.14.0-8.3.14.1-s1-c0001`
````text
The PDU SESSION RELEASE COMMAND message is sent by the SMF to the UE to indicate a release of a PDU session. See table 8.3.14.1.1.

Message type:	PDU SESSION RELEASE COMMAND

Significance:	dual

Direction:	network to UE
````


- Reranked 2: `ts-24.501-r18-v18.14.0-7.5.3-s1-c0001`
````text
The following UE procedures shall apply for handling an error encountered with a mandatory information element in a 5GSM message:

a)	If the message is a PDU SESSION ESTABLISHMENT ACCEPT, the UE shall initiate PDU session release procedure by sending a PDU SESSION RELEASE REQUEST message with 5GSM cause #96 "invalid mandatory information".

b)	Void.

c)	If the message is a PDU SESSION RELEASE COMMAND, a PDU SESSION RELEASE COMPLETE message with 5GSM cause #96 "invalid mandatory information" shall be returned.

The following network procedures shall apply for handling an error encountered with a mandatory information element in a 5GSM message:

a)	If the message is a PDU SESSION ESTABLISHMENT REQUEST, a PDU SESSION ESTABLISHMENT REJECT message with 5GSM cause #96 "invalid mandatory information" shall be returned.

b)	If the message is a PDU SESSION MODIFICATION REQUEST, a PDU SESSION MODIFICATION REJECT message with 5GSM cause #96 "invalid mandatory information" shall be returned.

c)	If the message is a PDU SESSION RELEASE REQUEST, a PDU SESSION RELEASE REJECT message with 5GSM cause #96 "invalid mandatory information" shall be returned.
````


- Reranked 3: `ts-24.501-r18-v18.14.0-6.3.3.2-s1-c0001`
````text
In order to initiate the network-requested PDU session release procedure, the SMF shall create a PDU SESSION RELEASE COMMAND message.

The SMF shall set the 5GSM cause IE of the PDU SESSION RELEASE COMMAND message to indicate the reason for releasing the PDU session.

The 5GSM cause IE typically indicates one of the following 5GSM cause values:

#8	operator determined barring;

#26	insufficient resources;

#29	user authentication or authorization failed;

#36	regular deactivation;

#38	network failure;

#39	reactivation requested;

#46	out of LADN service area;

#67	insufficient resources for specific slice and DNN;

#69	insufficient resources for specific slice.

If the selected SSC mode of the PDU session is "SSC mode 2" and the SMF requests the relocation of SSC mode 2 PDU session anchor with different PDU sessions as specified in 3GPP TS 23.502 [9], the SMF shall include 5GSM cause #39 "reactivation requested". If the selected SSC mode of the PDU session is "SSC mode 2" or "SSC mode 1", the S-NSSAI or the mapped S-NSSAI of the PDU session needs to be replaced, the SMF shall include the Alternative S-NSSAI IE and 5GSM cause #39 "reactivation requested" in the PDU SESSION RELEASE COMMAND message. If the selected SSC mode of the PDU session is "SSC mode 2" or "SSC mode 1", replaced S-NSSAI is available and the SMF determines that the PDU session needs to be re-established on the replaced S-NSSAI, the SMF shall include 5GSM cause #39 "reactivation requested" and the replaced S-NSSAI in the PDU SESSION RELEASE COMMAND message.
````


- Reranked 4: `ts-24.501-r18-v18.14.0-8.3.15.2-s1-c0001`
````text
This IE is included in the message when the UE needs to indicate to the network that an error encountered with a mandatory information element in the PDU SESSION RELEASE COMMAND message.
````


- Reranked 5: `ts-24.501-r18-v18.14.0-6.4.3.2-s1-c0001`
````text
In order to initiate the UE-requested PDU session release procedure, the UE shall create a PDU SESSION RELEASE REQUEST message.

The UE may set the 5GSM cause IE of the PDU SESSION RELEASE REQUEST message to indicate the reason for releasing the PDU session.

The 5GSM cause IE typically indicates one of the following 5GSM cause values:

#26	insufficient resources;

#36	regular deactivation;

#44	Semantic errors in packet filter(s);

#45	Syntactical error in packet filter(s);

#83	Semantic error in the QoS operation;

#84	Syntactical error in the QoS operation;

#96	Invalid mandatory information.

The UE shall allocate a PTI value currently not used and shall set the PTI IE of the PDU SESSION RELEASE REQUEST message to the allocated PTI value.

The UE shall transport the PDU SESSION RELEASE REQUEST message and the PDU session ID, using the NAS transport procedure as specified in clause 5.4.5, and the UE shall start timer T3582 (see example in figure 6.4.3.2.1).

If the UE is releasing the PDU session due to:

a)	errors in QoS operations or packet filters; or

b)	the number of the authorized QoS rules, the number of the packet filters, or the number of the authorized QoS flow descriptions associated with the PDU session have reached the maximum number supported by the UE,

the UE shall include the 5GSM cause IE in the PDU SESSION RELEASE REQUEST message as described in clauses 6.3.2.4 and 6.4.1.3.

Figure 6.4.3.2.1: UE-requested PDU session release procedure
````


### Exact context sent to Groq


````text
{"question": "Who sends PDU SESSION RELEASE COMMAND, and which mandatory information element gives the cause?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "8.3.14.1", "section_title": "Message definition", "chunk_id": "ts-24.501-r18-v18.14.0-8.3.14.1-s1-c0001", "text": "The PDU SESSION RELEASE COMMAND message is sent by the SMF to the UE to indicate a release of a PDU session. See table 8.3.14.1.1.\n\nMessage type:\tPDU SESSION RELEASE COMMAND\n\nSignificance:\tdual\n\nDirection:\tnetwork to UE"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "7.5.3", "section_title": "5GS session management", "chunk_id": "ts-24.501-r18-v18.14.0-7.5.3-s1-c0001", "text": "The following UE procedures shall apply for handling an error encountered with a mandatory information element in a 5GSM message:\n\na)\tIf the message is a PDU SESSION ESTABLISHMENT ACCEPT, the UE shall initiate PDU session release procedure by sending a PDU SESSION RELEASE REQUEST message with 5GSM cause #96 \"invalid mandatory information\".\n\nb)\tVoid.\n\nc)\tIf the message is a PDU SESSION RELEASE COMMAND, a PDU SESSION RELEASE COMPLETE message with 5GSM cause #96 \"invalid mandatory information\" shall be returned.\n\nThe following network procedures shall apply for handling an error encountered with a mandatory information element in a 5GSM message:\n\na)\tIf the message is a PDU SESSION ESTABLISHMENT REQUEST, a PDU SESSION ESTABLISHMENT REJECT message with 5GSM cause #96 \"invalid mandatory information\" shall be returned.\n\nb)\tIf the message is a PDU SESSION MODIFICATION REQUEST, a PDU SESSION MODIFICATION REJECT message with 5GSM cause #96 \"invalid mandatory information\" shall be returned.\n\nc)\tIf the message is a PDU SESSION RELEASE REQUEST, a PDU SESSION RELEASE REJECT message with 5GSM cause #96 \"invalid mandatory information\" shall be returned."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "6.3.3.2", "section_title": "Network-requested PDU session release procedure initiation", "chunk_id": "ts-24.501-r18-v18.14.0-6.3.3.2-s1-c0001", "text": "In order to initiate the network-requested PDU session release procedure, the SMF shall create a PDU SESSION RELEASE COMMAND message.\n\nThe SMF shall set the 5GSM cause IE of the PDU SESSION RELEASE COMMAND message to indicate the reason for releasing the PDU session.\n\nThe 5GSM cause IE typically indicates one of the following 5GSM cause values:\n\n#8\toperator determined barring;\n\n#26\tinsufficient resources;\n\n#29\tuser authentication or authorization failed;\n\n#36\tregular deactivation;\n\n#38\tnetwork failure;\n\n#39\treactivation requested;\n\n#46\tout of LADN service area;\n\n#67\tinsufficient resources for specific slice and DNN;\n\n#69\tinsufficient resources for specific slice.\n\nIf the selected SSC mode of the PDU session is \"SSC mode 2\" and the SMF requests the relocation of SSC mode 2 PDU session anchor with different PDU sessions as specified in 3GPP TS 23.502 [9], the SMF shall include 5GSM cause #39 \"reactivation requested\". If the selected SSC mode of the PDU session is \"SSC mode 2\" or \"SSC mode 1\", the S-NSSAI or the mapped S-NSSAI of the PDU session needs to be replaced, the SMF shall include the Alternative S-NSSAI IE and 5GSM cause #39 \"reactivation requested\" in the PDU SESSION RELEASE COMMAND message. If the selected SSC mode of the PDU session is \"SSC mode 2\" or \"SSC mode 1\", replaced S-NSSAI is available and the SMF determines that the PDU session needs to be re-established on the replaced S-NSSAI, the SMF shall include 5GSM cause #39 \"reactivation requested\" and the replaced S-NSSAI in the PDU SESSION RELEASE COMMAND message."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S4", "section_number": "8.3.15.2", "section_title": "5GSM cause", "chunk_id": "ts-24.501-r18-v18.14.0-8.3.15.2-s1-c0001", "text": "This IE is included in the message when the UE needs to indicate to the network that an error encountered with a mandatory information element in the PDU SESSION RELEASE COMMAND message."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S5", "section_number": "6.4.3.2", "section_title": "UE-requested PDU session release procedure initiation", "chunk_id": "ts-24.501-r18-v18.14.0-6.4.3.2-s1-c0001", "text": "In order to initiate the UE-requested PDU session release procedure, the UE shall create a PDU SESSION RELEASE REQUEST message.\n\nThe UE may set the 5GSM cause IE of the PDU SESSION RELEASE REQUEST message to indicate the reason for releasing the PDU session.\n\nThe 5GSM cause IE typically indicates one of the following 5GSM cause values:\n\n#26\tinsufficient resources;\n\n#36\tregular deactivation;\n\n#44\tSemantic errors in packet filter(s);\n\n#45\tSyntactical error in packet filter(s);\n\n#83\tSemantic error in the QoS operation;\n\n#84\tSyntactical error in the QoS operation;\n\n#96\tInvalid mandatory information.\n\nThe UE shall allocate a PTI value currently not used and shall set the PTI IE of the PDU SESSION RELEASE REQUEST message to the allocated PTI value.\n\nThe UE shall transport the PDU SESSION RELEASE REQUEST message and the PDU session ID, using the NAS transport procedure as specified in clause 5.4.5, and the UE shall start timer T3582 (see example in figure 6.4.3.2.1).\n\nIf the UE is releasing the PDU session due to:\n\na)\terrors in QoS operations or packet filters; or\n\nb)\tthe number of the authorized QoS rules, the number of the packet filters, or the number of the authorized QoS flow descriptions associated with the PDU session have reached the maximum number supported by the UE,\n\nthe UE shall include the 5GSM cause IE in the PDU SESSION RELEASE REQUEST message as described in clauses 6.3.2.4 and 6.4.1.3.\n\nFigure 6.4.3.2.1: UE-requested PDU session release procedure"}]}
````


### Generated citations and resolved passages

_No citations returned._

### Reviewer fields

-   Correctness (0--2): **0** --- The model abstains although the
    retrieved context contains evidence for both requested parts.
-   Faithfulness (claim, label, evidence):
    -   N/A --- No factual answer claims were generated.
-   Fully supported claims / total claims: **N/A --- No factual claims
    to score.**
-   Citation review (claim, citation, label, evidence):
    -   N/A --- No citations were returned.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`; no answer citations were emitted.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question. The context includes that the SMF sends PDU
    SESSION RELEASE COMMAND and that it sets the 5GSM cause IE.
-   Unsupported information or fabricated citations: None; the issue is
    an unnecessary abstention.
-   Reviewer comments: The retrieved §8.3.14.1 passage identifies the
    SMF as sender; the retrieved §6.3.3.2 passage says the SMF sets the
    5GSM cause IE. Both parts were available to the model.

## B05 — During UE-initiated deregistration, when does the AMF send DEREGISTRATION ACCEPT, and which deregistration timer does the UE stop on receipt?

Category: `ts_24_501`

### Reference answer

The AMF sends DEREGISTRATION ACCEPT if the De-registration type IE does not indicate “switch off.” On receiving the accept, the UE stops T3521.

### Expected answer points

- The AMF sends DEREGISTRATION ACCEPT when the de-registration type does not indicate switch off. (`ts-24.501-r18-v18.14.0-5.5.2.2.2-s1-c0001`)
- The UE stops T3521 on receipt. (`ts-24.501-r18-v18.14.0-5.5.2.2.2-s1-c0001`)

### Expected citations

- TS 24.501 V18.14.0 §5.5.2.2.2 UE-initiated de-registration procedure completion (`ts-24.501-r18-v18.14.0-5.5.2.2.2-s1-c0001`)

### Actual generated answer


````text
When the AMF receives the UE‑initiated DEREGISTRATION REQUEST and the De‑registration type IE does not indicate “switch off”, the AMF shall send a DEREGISTRATION ACCEPT message to the UE. Upon receipt of that DEREGISTRATION ACCEPT, the UE shall stop timer T3521 (and also stop timer T3519 if it is running) and delete any stored SUCI [S1].
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `B05`.

- Reranked 1: `ts-24.501-r18-v18.14.0-5.5.2.2.2-s1-c0001`
````text
When the DEREGISTRATION REQUEST message is received by the AMF, the AMF shall send a DEREGISTRATION ACCEPT message to the UE, if the De-registration type IE does not indicate "switch off". Otherwise, the procedure is completed when the AMF receives the DEREGISTRATION REQUEST message.

The UE, when receiving the DEREGISTRATION ACCEPT message, shall stop timer T3521, stop timer T3519 if running, and delete any stored SUCI.
````


- Reranked 2: `ts-24.501-r18-v18.14.0-5.5.2.3.2-s1-c0001`
````text
Upon receiving the DEREGISTRATION REQUEST message, if the DEREGISTRATION REQUEST message indicates "re-registration required" and the de-registration request is for 3GPP access, the UE shall perform a local release of the PDU sessions over 3GPP access, if any. If a PDU session is associated with one or more multicast MBS sessions, the UE shall locally leave the associated multicast MBS sessions. If there is an MA PDU session with user plane resources established on both 3GPP access and non-3GPP access in the same PLMN or in different PLMNs, the UE shall perform a local release of the user plane resources on 3GPP access. If there is an MA PDU session with user plane resources established on 3GPP access only, the UE shall perform a local release of the MA PDU session. If the MA PDU session is associated with one or more multicast MBS sessions, the UE shall locally leave the associated multicast MBS sessions. The UE shall stop the timer(s) T3346, T3396, T3584, T3585 and 5GSM back-off timer(s) not related to congestion control (see clause 6.2.12), if running. If the UE is operating in single-registration mode, the UE shall also stop the ESM back-off timer(s) not related to congestion control (see clause 6.3.6 in 3GPP TS 24.301 [15]), if running. The UE shall send a DEREGISTRATION ACCEPT message to the network and enter the state 5GMM-DEREGISTERED for 3GPP access. Furthermore, the UE shall, after the completion of the de-registration procedure, and the release of the existing NAS signalling connection, if any Tsor-cm timer(s) were running and have stopped, the UE shall attempt to obtain service on a higher priority PLMN (see 3GPP TS 23.122 [5]) on 3GPP access, otherwise initiate an initial registration. The UE should also re-establish any previously established PDU sessions
````


- Reranked 3: `ts-24.501-r18-v18.14.0-5.5.2.1-s1-c0003`
````text
when the UE is registered in the same PLMN over both accesses.

If the de-registration procedure is triggered due to USIM removal, the UE shall indicate "switch off" in the de-registration type IE.

If the de-registration procedure is requested by the network for a UE that has an emergency PDU session, the AMF shall not send a DEREGISTRATION REQUEST message to the UE and indicate to the SMF to release all non-emergency PDU sessions as specified in 3GPP TS 23.502 [9].

If the de-registration procedure for 5GS services is performed, a local release of the PDU sessions over the indicated access(es), if any, for this particular UE is performed. If a PDU session that will be released is associated with one or more multicast MBS sessions, the UE is considered as removed from the associated multicast MBS sessions.

The UE is allowed to initiate the de-registration procedure even if the timer T3346 is running.

NOTE 2:	When the UE has no PDU sessions over non-3GPP access, or the UE moves all the PDU sessions over a non-3GPP access to a 3GPP access, the UE and the AMF need not initiate de-registration over the non-3GPP access.

The AMF shall provide the UE with a non-3GPP de-registration timer.

When the AMF enters the state 5GMM-DEREGISTERED for 3GPP access, the AMF shall delete the stored UE radio capability information or the UE radio capability ID, if any.

When upper layers indicate that emergency services are no longer required, the UE if still registered for emergency services, may perform UE-initiated de-registration procedure followed by a re-registration to regain normal services, if the UE is in or moves to a suitable cell.
````


- Reranked 4: `ts-24.501-r18-v18.14.0-4.6.2.9-s1-c0002`
````text
associated with the S-NSSAI included in the allowed NSSAI or in the partially allowed NSSAI over the corresponding access type.

The slice deregistration inactivity timer is stopped and reset:

a)	when at least a PDU session, including any MA PDU session, associated with the S-NSSAI is successfully established over the corresponding access type(s) or the S-NSSAI is removed from the allowed NSSAI or the partially allowed NSSAI; or

b)	when the UE enters the state 5GMM-DEREGISTERED.

If the slice deregistration inactivity timer value is updated, the AMF updates the stored timer value and may provide the updated timer value to the UE in the REGISTRATION ACCEPT message, in a current or the next registration procedure for mobility and periodic registration update, or the CONFIGURATION UPDATE COMMAND message.

When the UE receives an updated slice deregistration inactivity timer value in the REGISTRATION ACCEPT message or the CONFIGURATION UPDATE COMMAND message from the AMF, the UE shall update the stored timer value.

Upon expiry of the slice deregistration inactivity timer, the AMF:

a)	for UE supporting network slice usage control, shall locally remove the S-NSSAI from the allowed NSSAI over the corresponding access type. In addition, the AMF may send the CONFIGURATION UPDATE COMMAND message to the UE with the new allowed NSSAI; and

b)	for UE not supporting network slice usage control, shall provide the updated allowed NSSAI excluding the S-NSSAI in the CONFIGURATION UPDATE COMMAND message to the UE.
````


- Reranked 5: `ts-24.501-r18-v18.14.0-5.3.7-s1-c0005`
````text
before the UE contacts the network, the network shall implicitly de-register the UE. The implicit de-registration timer shall be stopped when a NAS signalling connection is established for the UE.

If the non-3GPP implicit de-registration timer expires before the UE contacts the network over the non-3GPP access, the network shall implicitly de-register the UE and enter the state 5GMM-DEREGISTERED over non-3GPP access for the UE. The non-3GPP implicit de-registration timer shall be stopped when a NAS signalling connection over non-3GPP access is established for the UE.

If the non-3GPP de-registration timer expires before the UE contacts the network over the non-3GPP access, the UE shall enter the state 5GMM-DEREGISTERED over non-3GPP access. The non-3GPP de-registration timer shall be stopped when a NAS signalling connection over non-3GPP access is established for the UE.

If the AMF provides T3346 value IE in the DEREGISTRATION REQUEST message with Access type set to "Non-3GPP access" in Deregistration type IE, REGISTRATION REJECT message during a registration procedure for mobility and periodic registration update or SERVICE REJECT message and the value of timer T3346 is greater than the value of timer T3512, the AMF sets the mobile reachable timer and the implicit de-registration timer such that the sum of the timer values is greater than the value of timer T3346.
````


### Exact context sent to Groq


````text
{"question": "During UE-initiated deregistration, when does the AMF send DEREGISTRATION ACCEPT, and which deregistration timer does the UE stop on receipt?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "5.5.2.2.2", "section_title": "UE-initiated de-registration procedure completion", "chunk_id": "ts-24.501-r18-v18.14.0-5.5.2.2.2-s1-c0001", "text": "When the DEREGISTRATION REQUEST message is received by the AMF, the AMF shall send a DEREGISTRATION ACCEPT message to the UE, if the De-registration type IE does not indicate \"switch off\". Otherwise, the procedure is completed when the AMF receives the DEREGISTRATION REQUEST message.\n\nThe UE, when receiving the DEREGISTRATION ACCEPT message, shall stop timer T3521, stop timer T3519 if running, and delete any stored SUCI."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "5.5.2.3.2", "section_title": "Network-initiated de-registration procedure completion by the UE", "chunk_id": "ts-24.501-r18-v18.14.0-5.5.2.3.2-s1-c0001", "text": "Upon receiving the DEREGISTRATION REQUEST message, if the DEREGISTRATION REQUEST message indicates \"re-registration required\" and the de-registration request is for 3GPP access, the UE shall perform a local release of the PDU sessions over 3GPP access, if any. If a PDU session is associated with one or more multicast MBS sessions, the UE shall locally leave the associated multicast MBS sessions. If there is an MA PDU session with user plane resources established on both 3GPP access and non-3GPP access in the same PLMN or in different PLMNs, the UE shall perform a local release of the user plane resources on 3GPP access. If there is an MA PDU session with user plane resources established on 3GPP access only, the UE shall perform a local release of the MA PDU session. If the MA PDU session is associated with one or more multicast MBS sessions, the UE shall locally leave the associated multicast MBS sessions. The UE shall stop the timer(s) T3346, T3396, T3584, T3585 and 5GSM back-off timer(s) not related to congestion control (see clause 6.2.12), if running. If the UE is operating in single-registration mode, the UE shall also stop the ESM back-off timer(s) not related to congestion control (see clause 6.3.6 in 3GPP TS 24.301 [15]), if running. The UE shall send a DEREGISTRATION ACCEPT message to the network and enter the state 5GMM-DEREGISTERED for 3GPP access. Furthermore, the UE shall, after the completion of the de-registration procedure, and the release of the existing NAS signalling connection, if any Tsor-cm timer(s) were running and have stopped, the UE shall attempt to obtain service on a higher priority PLMN (see 3GPP TS 23.122 [5]) on 3GPP access, otherwise initiate an initial registration. The UE should also re-establish any previously established PDU sessions"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "5.5.2.1", "section_title": "General", "chunk_id": "ts-24.501-r18-v18.14.0-5.5.2.1-s1-c0003", "text": "when the UE is registered in the same PLMN over both accesses.\n\nIf the de-registration procedure is triggered due to USIM removal, the UE shall indicate \"switch off\" in the de-registration type IE.\n\nIf the de-registration procedure is requested by the network for a UE that has an emergency PDU session, the AMF shall not send a DEREGISTRATION REQUEST message to the UE and indicate to the SMF to release all non-emergency PDU sessions as specified in 3GPP TS 23.502 [9].\n\nIf the de-registration procedure for 5GS services is performed, a local release of the PDU sessions over the indicated access(es), if any, for this particular UE is performed. If a PDU session that will be released is associated with one or more multicast MBS sessions, the UE is considered as removed from the associated multicast MBS sessions.\n\nThe UE is allowed to initiate the de-registration procedure even if the timer T3346 is running.\n\nNOTE 2:\tWhen the UE has no PDU sessions over non-3GPP access, or the UE moves all the PDU sessions over a non-3GPP access to a 3GPP access, the UE and the AMF need not initiate de-registration over the non-3GPP access.\n\nThe AMF shall provide the UE with a non-3GPP de-registration timer.\n\nWhen the AMF enters the state 5GMM-DEREGISTERED for 3GPP access, the AMF shall delete the stored UE radio capability information or the UE radio capability ID, if any.\n\nWhen upper layers indicate that emergency services are no longer required, the UE if still registered for emergency services, may perform UE-initiated de-registration procedure followed by a re-registration to regain normal services, if the UE is in or moves to a suitable cell."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S4", "section_number": "4.6.2.9", "section_title": "Mobility management based network slice usage control", "chunk_id": "ts-24.501-r18-v18.14.0-4.6.2.9-s1-c0002", "text": "associated with the S-NSSAI included in the allowed NSSAI or in the partially allowed NSSAI over the corresponding access type.\n\nThe slice deregistration inactivity timer is stopped and reset:\n\na)\twhen at least a PDU session, including any MA PDU session, associated with the S-NSSAI is successfully established over the corresponding access type(s) or the S-NSSAI is removed from the allowed NSSAI or the partially allowed NSSAI; or\n\nb)\twhen the UE enters the state 5GMM-DEREGISTERED.\n\nIf the slice deregistration inactivity timer value is updated, the AMF updates the stored timer value and may provide the updated timer value to the UE in the REGISTRATION ACCEPT message, in a current or the next registration procedure for mobility and periodic registration update, or the CONFIGURATION UPDATE COMMAND message.\n\nWhen the UE receives an updated slice deregistration inactivity timer value in the REGISTRATION ACCEPT message or the CONFIGURATION UPDATE COMMAND message from the AMF, the UE shall update the stored timer value.\n\nUpon expiry of the slice deregistration inactivity timer, the AMF:\n\na)\tfor UE supporting network slice usage control, shall locally remove the S-NSSAI from the allowed NSSAI over the corresponding access type. In addition, the AMF may send the CONFIGURATION UPDATE COMMAND message to the UE with the new allowed NSSAI; and\n\nb)\tfor UE not supporting network slice usage control, shall provide the updated allowed NSSAI excluding the S-NSSAI in the CONFIGURATION UPDATE COMMAND message to the UE."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S5", "section_number": "5.3.7", "section_title": "Handling of the periodic registration update timer and mobile reachable timer", "chunk_id": "ts-24.501-r18-v18.14.0-5.3.7-s1-c0005", "text": "before the UE contacts the network, the network shall implicitly de-register the UE. The implicit de-registration timer shall be stopped when a NAS signalling connection is established for the UE.\n\nIf the non-3GPP implicit de-registration timer expires before the UE contacts the network over the non-3GPP access, the network shall implicitly de-register the UE and enter the state 5GMM-DEREGISTERED over non-3GPP access for the UE. The non-3GPP implicit de-registration timer shall be stopped when a NAS signalling connection over non-3GPP access is established for the UE.\n\nIf the non-3GPP de-registration timer expires before the UE contacts the network over the non-3GPP access, the UE shall enter the state 5GMM-DEREGISTERED over non-3GPP access. The non-3GPP de-registration timer shall be stopped when a NAS signalling connection over non-3GPP access is established for the UE.\n\nIf the AMF provides T3346 value IE in the DEREGISTRATION REQUEST message with Access type set to \"Non-3GPP access\" in Deregistration type IE, REGISTRATION REJECT message during a registration procedure for mobility and periodic registration update or SERVICE REJECT message and the value of timer T3346 is greater than the value of timer T3512, the AMF sets the mobile reachable timer and the implicit de-registration timer such that the sum of the timer values is greater than the value of timer T3346."}]}
````


### Generated citations and resolved passages

- `[S1]` TS 24.501 V18.14.0 §5.5.2.2.2 UE-initiated de-registration procedure completion (`ts-24.501-r18-v18.14.0-5.5.2.2.2-s1-c0001`)
````text
When the DEREGISTRATION REQUEST message is received by the AMF, the AMF shall send a DEREGISTRATION ACCEPT message to the UE, if the De-registration type IE does not indicate "switch off". Otherwise, the procedure is completed when the AMF receives the DEREGISTRATION REQUEST message.

The UE, when receiving the DEREGISTRATION ACCEPT message, shall stop timer T3521, stop timer T3519 if running, and delete any stored SUCI.
````


### Reviewer fields

-   Correctness (0--2): **2** --- Correctly states the switch-off
    condition and the timer stopped on receipt.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- The AMF sends DEREGISTRATION ACCEPT if the
        De-registration type IE does not indicate "switch off."
    -   C2 \[supported\] --- On receipt, the UE stops T3521.
    -   C3 \[supported\] --- The answer's additional T3519-if-running
        and stored-SUCI details are also stated in the excerpt.
-   Fully supported claims / total claims: **3/3 (100%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S1\] \[supported\] --- §5.5.2.2.2 directly supports all stated
        actions.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: None.
-   Reviewer comments: Correct and slightly more complete than the
    reference answer.

## B06 — When the UE reports a synchronization failure during 5G AKA, which NAS message, 5GMM cause, and token does it send?

Category: `ts_24_501`

### Reference answer

The UE sends AUTHENTICATION FAILURE with 5GMM cause #21 (“synch failure”) and the USIM-provided resynchronization token AUTS.

### Expected answer points

- The UE sends AUTHENTICATION FAILURE with 5GMM cause #21, synch failure. (`ts-24.501-r18-v18.14.0-5.4.1.3.6-s1-c0002`)
- The message also carries the USIM-provided AUTS resynchronization token. (`ts-24.501-r18-v18.14.0-5.4.1.3.6-s1-c0002`)

### Expected citations

- TS 24.501 V18.14.0 §5.4.1.3.6 Authentication not accepted by the UE (`ts-24.501-r18-v18.14.0-5.4.1.3.6-s1-c0002`)

### Actual generated answer


````text
The UE sends an AUTHENTICATION FAILURE NAS message, includes the 5GMM cause #21 “synch failure”, and carries the re‑synchronisation token AUTS provided by the USIM [S1] [S2].
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `B06`.

- Reranked 1: `ts-24.501-r18-v18.14.0-5.4.1.3.6-s1-c0002`
````text
send an AUTHENTICATION FAILURE message to the network, with the 5GMM cause #71 "ngKSI already in use". The UE shall then follow the procedure described in clause 5.4.1.3.7, item e.

d)	SQN failure:

If the UE finds the sequence number SQN (supplied by the core network in the AUTN parameter) to be out of range, the UE shall send an AUTHENTICATION FAILURE message to the network, with the 5GMM cause #21 "synch failure" and a re-synchronization token AUTS provided by the USIM (see 3GPP TS 33.102 [23]). The UE shall then follow the procedure described in clause 5.4.1.3.7, item f.

If the UE returns an AUTHENTICATION FAILURE message to the network, the UE shall delete any previously stored RAND and RES* and shall stop timer T3516, if running.

If the UE has an emergency PDU session established or is establishing such a PDU session, additional UE requirements are specified in clause 5.4.1.3.7, under "for items c, d, e and f".
````


- Reranked 2: `ts-24.501-r18-v18.14.0-5.4.1.3.7-s1-c0005`
````text
FAILURE message from the UE with 5GMM cause #71 "ngKSI already in use", the network performs necessary actions to select a new ngKSI and send the same 5G authentication challenge to the UE.

NOTE 3:	Upon receipt of an AUTHENTICATION FAILURE message from the UE with 5GMM cause #71 "ngKSI already in use", the network may also re-initiate the 5G AKA based primary authentication and key agreement procedure (see clause 5.4.1.3.2).

Upon receiving the new AUTHENTICATION REQUEST message from the network, the UE shall stop the timer T3520, if running, and then process the 5G challenge information as normal.

If the network is validated successfully (an AUTHENTICATION REQUEST message that contains a valid ngKSI, SQN and MAC is received), the UE shall send the AUTHENTICATION RESPONSE message to the network and shall start any retransmission timers (e.g. T3510, T3517 or T3521) if they were running and stopped when the UE received the first failed AUTHENTICATION REQUEST message.

f)	Authentication failure (5GMM cause #21 "synch failure").

The UE shall send an AUTHENTICATION FAILURE message, with 5GMM cause #21 "synch failure", to the network and start the timer T3520 (see example in figure 5.4.1.3.7.1). Furthermore, the UE shall stop any of the retransmission timers that are running (e.g. T3510, T3517 or T3521). Upon the first receipt of an AUTHENTICATION FAILURE message from the UE with the 5GMM cause #21 "synch failure", the network shall use the returned AUTS parameter from the authentication failure parameter IE in the AUTHENTICATION FAILURE message, to re-synchronise. The re-synchronisation procedure requires the AMF to delete all unused authentication vectors for that SUPI and obtain new vectors from the UDM/AUSF. When re-synchronisation is complete, the network shall
````


- Reranked 3: `ts-24.501-r18-v18.14.0-5.4.1.3.7-s1-c0002`
````text
AUTHENTICATION FAILURE message from the UE with 5GMM cause #20 "MAC failure", the network may also terminate the 5G AKA based primary authentication and key agreement procedure (see clause 5.4.1.3.5).

If the mapping of 5G-GUTI to SUPI in the network was incorrect, the network should respond by sending a new AUTHENTICATION REQUEST message to the UE. Upon receiving the new AUTHENTICATION REQUEST message from the network, the UE shall stop the timer T3520, if running, and then process the 5G challenge information as normal. If the mapping of 5G-GUTI to SUPI in the network was correct, the network should terminate the 5G AKA based primary authentication and key agreement procedure by sending an AUTHENTICATION REJECT message (see clause 5.4.1.3.5).

If the network is validated successfully (an AUTHENTICATION REQUEST message that contains a valid SQN and MAC is received), the UE shall send the AUTHENTICATION RESPONSE message to the network and shall start any retransmission timers (e.g. T3510, T3517 or T3521) if they were running and stopped when the UE received the first failed AUTHENTICATION REQUEST message.

If the UE receives the second AUTHENTICATION REQUEST message, and the MAC value cannot be resolved, the UE shall follow the procedure specified in this clause, item c, starting again from the beginning, or if the message contains a UMTS authentication challenge, the UE shall follow the procedure specified in item d. If the SQN is invalid, the UE shall proceed as specified in item f.

Figure 5.4.1.3.7.1: Authentication failure during 5G AKA based primary authentication and key agreement procedure

d)	Authentication failure (5GMM cause #26 "non-5G authentication unacceptable").
````


- Reranked 4: `ts-24.501-r18-v18.14.0-5.4.1.3.4-s1-c0001`
````text
Upon receipt of an AUTHENTICATION RESPONSE message, the network stops the timer T3560 and checks the correctness of RES* (see 3GPP TS 33.501 [24]).

If the 5G AKA based primary authentication and key agreement procedure has been completed successfully and the related ngKSI is stored in the 5G NAS security context of the network, the network shall include a different ngKSI value in the AUTHENTICATION REQUEST message when it initiates a new 5G AKA based primary authentication and key agreement procedure.

Upon receipt of an AUTHENTICATION FAILURE message, the network stops the timer T3560. In the case where the 5GMM cause #21 "synch failure" is received, the core network may renegotiate with the UDM/AUSF and provide the UE with new authentication parameters.
````


- Reranked 5: `ts-24.501-r18-v18.14.0-5.4.1.3.7-s1-c0006`
````text
re-synchronisation procedure requires the AMF to delete all unused authentication vectors for that SUPI and obtain new vectors from the UDM/AUSF. When re-synchronisation is complete, the network shall initiate the 5G AKA based primary authentication and key agreement procedure. Upon receipt of the AUTHENTICATION REQUEST message, the UE shall stop the timer T3520, if running.

NOTE 4:	Upon receipt of two consecutive AUTHENTICATION FAILURE messages from the UE with 5GMM cause #21 "synch failure", the network may terminate the 5G AKA based primary authentication and key agreement procedure by sending an AUTHENTICATION REJECT message.

If the network is validated successfully (a new AUTHENTICATION REQUEST message is received which contains a valid SQN and MAC) while T3520 is running, the UE shall send the AUTHENTICATION RESPONSE message to the network and shall start any retransmission timers (e.g. T3510, T3517 or T3521), if they were running and stopped when the UE received the first failed AUTHENTICATION REQUEST message.

Upon receipt of an AUTHENTICATION REJECT message, the UE shall perform the actions as specified in clause 5.4.1.3.5.

g)	Network failing the authentication check.

If the UE deems that the network has failed the authentication check, then it shall request RRC to locally release the RRC connection and treat the active cell as barred (see 3GPP TS 38.304 [28] or 3GPP TS 36.304 [25C]). The UE shall start any retransmission timers (e.g. T3510, T3517 or T3521), if they were running and stopped when the UE received the first AUTHENTICATION REQUEST message containing an incorrect authentication challenge data causing authentication failure.
````


### Exact context sent to Groq


````text
{"question": "When the UE reports a synchronization failure during 5G AKA, which NAS message, 5GMM cause, and token does it send?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "5.4.1.3.6", "section_title": "Authentication not accepted by the UE", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.1.3.6-s1-c0002", "text": "send an AUTHENTICATION FAILURE message to the network, with the 5GMM cause #71 \"ngKSI already in use\". The UE shall then follow the procedure described in clause 5.4.1.3.7, item e.\n\nd)\tSQN failure:\n\nIf the UE finds the sequence number SQN (supplied by the core network in the AUTN parameter) to be out of range, the UE shall send an AUTHENTICATION FAILURE message to the network, with the 5GMM cause #21 \"synch failure\" and a re-synchronization token AUTS provided by the USIM (see 3GPP TS 33.102 [23]). The UE shall then follow the procedure described in clause 5.4.1.3.7, item f.\n\nIf the UE returns an AUTHENTICATION FAILURE message to the network, the UE shall delete any previously stored RAND and RES* and shall stop timer T3516, if running.\n\nIf the UE has an emergency PDU session established or is establishing such a PDU session, additional UE requirements are specified in clause 5.4.1.3.7, under \"for items c, d, e and f\"."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "5.4.1.3.7", "section_title": "Abnormal cases", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.1.3.7-s1-c0005", "text": "FAILURE message from the UE with 5GMM cause #71 \"ngKSI already in use\", the network performs necessary actions to select a new ngKSI and send the same 5G authentication challenge to the UE.\n\nNOTE 3:\tUpon receipt of an AUTHENTICATION FAILURE message from the UE with 5GMM cause #71 \"ngKSI already in use\", the network may also re-initiate the 5G AKA based primary authentication and key agreement procedure (see clause 5.4.1.3.2).\n\nUpon receiving the new AUTHENTICATION REQUEST message from the network, the UE shall stop the timer T3520, if running, and then process the 5G challenge information as normal.\n\nIf the network is validated successfully (an AUTHENTICATION REQUEST message that contains a valid ngKSI, SQN and MAC is received), the UE shall send the AUTHENTICATION RESPONSE message to the network and shall start any retransmission timers (e.g. T3510, T3517 or T3521) if they were running and stopped when the UE received the first failed AUTHENTICATION REQUEST message.\n\nf)\tAuthentication failure (5GMM cause #21 \"synch failure\").\n\nThe UE shall send an AUTHENTICATION FAILURE message, with 5GMM cause #21 \"synch failure\", to the network and start the timer T3520 (see example in figure 5.4.1.3.7.1). Furthermore, the UE shall stop any of the retransmission timers that are running (e.g. T3510, T3517 or T3521). Upon the first receipt of an AUTHENTICATION FAILURE message from the UE with the 5GMM cause #21 \"synch failure\", the network shall use the returned AUTS parameter from the authentication failure parameter IE in the AUTHENTICATION FAILURE message, to re-synchronise. The re-synchronisation procedure requires the AMF to delete all unused authentication vectors for that SUPI and obtain new vectors from the UDM/AUSF. When re-synchronisation is complete, the network shall"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "5.4.1.3.7", "section_title": "Abnormal cases", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.1.3.7-s1-c0002", "text": "AUTHENTICATION FAILURE message from the UE with 5GMM cause #20 \"MAC failure\", the network may also terminate the 5G AKA based primary authentication and key agreement procedure (see clause 5.4.1.3.5).\n\nIf the mapping of 5G-GUTI to SUPI in the network was incorrect, the network should respond by sending a new AUTHENTICATION REQUEST message to the UE. Upon receiving the new AUTHENTICATION REQUEST message from the network, the UE shall stop the timer T3520, if running, and then process the 5G challenge information as normal. If the mapping of 5G-GUTI to SUPI in the network was correct, the network should terminate the 5G AKA based primary authentication and key agreement procedure by sending an AUTHENTICATION REJECT message (see clause 5.4.1.3.5).\n\nIf the network is validated successfully (an AUTHENTICATION REQUEST message that contains a valid SQN and MAC is received), the UE shall send the AUTHENTICATION RESPONSE message to the network and shall start any retransmission timers (e.g. T3510, T3517 or T3521) if they were running and stopped when the UE received the first failed AUTHENTICATION REQUEST message.\n\nIf the UE receives the second AUTHENTICATION REQUEST message, and the MAC value cannot be resolved, the UE shall follow the procedure specified in this clause, item c, starting again from the beginning, or if the message contains a UMTS authentication challenge, the UE shall follow the procedure specified in item d. If the SQN is invalid, the UE shall proceed as specified in item f.\n\nFigure 5.4.1.3.7.1: Authentication failure during 5G AKA based primary authentication and key agreement procedure\n\nd)\tAuthentication failure (5GMM cause #26 \"non-5G authentication unacceptable\")."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S4", "section_number": "5.4.1.3.4", "section_title": "Authentication completion by the network", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.1.3.4-s1-c0001", "text": "Upon receipt of an AUTHENTICATION RESPONSE message, the network stops the timer T3560 and checks the correctness of RES* (see 3GPP TS 33.501 [24]).\n\nIf the 5G AKA based primary authentication and key agreement procedure has been completed successfully and the related ngKSI is stored in the 5G NAS security context of the network, the network shall include a different ngKSI value in the AUTHENTICATION REQUEST message when it initiates a new 5G AKA based primary authentication and key agreement procedure.\n\nUpon receipt of an AUTHENTICATION FAILURE message, the network stops the timer T3560. In the case where the 5GMM cause #21 \"synch failure\" is received, the core network may renegotiate with the UDM/AUSF and provide the UE with new authentication parameters."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S5", "section_number": "5.4.1.3.7", "section_title": "Abnormal cases", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.1.3.7-s1-c0006", "text": "re-synchronisation procedure requires the AMF to delete all unused authentication vectors for that SUPI and obtain new vectors from the UDM/AUSF. When re-synchronisation is complete, the network shall initiate the 5G AKA based primary authentication and key agreement procedure. Upon receipt of the AUTHENTICATION REQUEST message, the UE shall stop the timer T3520, if running.\n\nNOTE 4:\tUpon receipt of two consecutive AUTHENTICATION FAILURE messages from the UE with 5GMM cause #21 \"synch failure\", the network may terminate the 5G AKA based primary authentication and key agreement procedure by sending an AUTHENTICATION REJECT message.\n\nIf the network is validated successfully (a new AUTHENTICATION REQUEST message is received which contains a valid SQN and MAC) while T3520 is running, the UE shall send the AUTHENTICATION RESPONSE message to the network and shall start any retransmission timers (e.g. T3510, T3517 or T3521), if they were running and stopped when the UE received the first failed AUTHENTICATION REQUEST message.\n\nUpon receipt of an AUTHENTICATION REJECT message, the UE shall perform the actions as specified in clause 5.4.1.3.5.\n\ng)\tNetwork failing the authentication check.\n\nIf the UE deems that the network has failed the authentication check, then it shall request RRC to locally release the RRC connection and treat the active cell as barred (see 3GPP TS 38.304 [28] or 3GPP TS 36.304 [25C]). The UE shall start any retransmission timers (e.g. T3510, T3517 or T3521), if they were running and stopped when the UE received the first AUTHENTICATION REQUEST message containing an incorrect authentication challenge data causing authentication failure."}]}
````


### Generated citations and resolved passages

- `[S1]` TS 24.501 V18.14.0 §5.4.1.3.6 Authentication not accepted by the UE (`ts-24.501-r18-v18.14.0-5.4.1.3.6-s1-c0002`)
````text
send an AUTHENTICATION FAILURE message to the network, with the 5GMM cause #71 "ngKSI already in use". The UE shall then follow the procedure described in clause 5.4.1.3.7, item e.

d)	SQN failure:

If the UE finds the sequence number SQN (supplied by the core network in the AUTN parameter) to be out of range, the UE shall send an AUTHENTICATION FAILURE message to the network, with the 5GMM cause #21 "synch failure" and a re-synchronization token AUTS provided by the USIM (see 3GPP TS 33.102 [23]). The UE shall then follow the procedure described in clause 5.4.1.3.7, item f.

If the UE returns an AUTHENTICATION FAILURE message to the network, the UE shall delete any previously stored RAND and RES* and shall stop timer T3516, if running.

If the UE has an emergency PDU session established or is establishing such a PDU session, additional UE requirements are specified in clause 5.4.1.3.7, under "for items c, d, e and f".
````


- `[S2]` TS 24.501 V18.14.0 §5.4.1.3.7 Abnormal cases (`ts-24.501-r18-v18.14.0-5.4.1.3.7-s1-c0005`)
````text
FAILURE message from the UE with 5GMM cause #71 "ngKSI already in use", the network performs necessary actions to select a new ngKSI and send the same 5G authentication challenge to the UE.

NOTE 3:	Upon receipt of an AUTHENTICATION FAILURE message from the UE with 5GMM cause #71 "ngKSI already in use", the network may also re-initiate the 5G AKA based primary authentication and key agreement procedure (see clause 5.4.1.3.2).

Upon receiving the new AUTHENTICATION REQUEST message from the network, the UE shall stop the timer T3520, if running, and then process the 5G challenge information as normal.

If the network is validated successfully (an AUTHENTICATION REQUEST message that contains a valid ngKSI, SQN and MAC is received), the UE shall send the AUTHENTICATION RESPONSE message to the network and shall start any retransmission timers (e.g. T3510, T3517 or T3521) if they were running and stopped when the UE received the first failed AUTHENTICATION REQUEST message.

f)	Authentication failure (5GMM cause #21 "synch failure").

The UE shall send an AUTHENTICATION FAILURE message, with 5GMM cause #21 "synch failure", to the network and start the timer T3520 (see example in figure 5.4.1.3.7.1). Furthermore, the UE shall stop any of the retransmission timers that are running (e.g. T3510, T3517 or T3521). Upon the first receipt of an AUTHENTICATION FAILURE message from the UE with the 5GMM cause #21 "synch failure", the network shall use the returned AUTS parameter from the authentication failure parameter IE in the AUTHENTICATION FAILURE message, to re-synchronise. The re-synchronisation procedure requires the AMF to delete all unused authentication vectors for that SUPI and obtain new vectors from the UDM/AUSF. When re-synchronisation is complete, the network shall
````


### Reviewer fields

-   Correctness (0--2): **2** --- All requested elements of the
    synchronization-failure response are correct.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- The UE sends AUTHENTICATION FAILURE.
    -   C2 \[supported\] --- The cause is 5GMM cause #21, "synch
        failure."
    -   C3 \[supported\] --- The message carries the AUTS
        resynchronization token provided by the USIM.
-   Fully supported claims / total claims: **3/3 (100%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S1\] \[supported\] --- §5.4.1.3.6 directly states the message,
        cause #21 and AUTS.
    -   \[S2\] \[unsupported for these claims\] --- The cited
        abnormal-case excerpt concerns cause #71 ("ngKSI already in
        use"), not the cause-#21 synchronization-failure response.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: \[S2\] is a
    mismatched citation; \[S1\] alone supports the answer.
-   Reviewer comments: Correct answer, but remove \[S2\] to avoid citing
    an unrelated authentication-failure case.

## B07 — How does the UE acknowledge a CONFIGURATION UPDATE COMMAND when the network requests acknowledgement?

Category: `ts_24_501`

### Reference answer

If the Acknowledgement bit in the Configuration update indication IE says “acknowledgement requested,” the UE sends CONFIGURATION UPDATE COMPLETE.

### Expected answer points

- The UE sends CONFIGURATION UPDATE COMPLETE when the Configuration update indication requests acknowledgement. (`ts-24.501-r18-v18.14.0-5.4.4.3-s1-c0001`)

### Expected citations

- TS 24.501 V18.14.0 §5.4.4.3 Generic UE configuration update accepted by the UE (`ts-24.501-r18-v18.14.0-5.4.4.3-s1-c0001`)

### Actual generated answer


````text
When the AMF includes the “acknowledgement requested” indication in the Acknowledgement bit of the Configuration update indication IE of a CONFIGURATION UPDATE COMMAND, the UE must respond with a CONFIGURATION UPDATE COMPLETE message after processing the command (e.g., stopping timer T3346 and updating stored information) [S1]. The network indicates that an acknowledgement is required by setting this bit and starts timer T3555 to await the UE’s response [S2].
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `B07`.

- Reranked 1: `ts-24.501-r18-v18.14.0-5.4.4.3-s1-c0001`
````text
Upon receiving the CONFIGURATION UPDATE COMMAND message, the UE shall stop timer T3346 if running and use the contents to update appropriate information stored within the UE.

If "acknowledgement requested" is indicated in the Acknowledgement bit of the Configuration update indication IE in the CONFIGURATION UPDATE COMMAND message, the UE shall send a CONFIGURATION UPDATE COMPLETE message.

If the UE receives a new 5G-GUTI in the CONFIGURATION UPDATE COMMAND message, the UE shall consider the new 5G-GUTI as valid, the old 5G-GUTI as invalid, stop timer T3519 if running, and delete any stored SUCI; otherwise, the UE shall consider the old 5G-GUTI as valid. The UE shall provide the 5G-GUTI to the lower layer of 3GPP access if the CONFIGURATION UPDATE COMMAND message is sent over the non-3GPP access, and the UE is in 5GMM-REGISTERED in both 3GPP access and non-3GPP access in the same PLMN.

If the UE receives a new TAI list in the CONFIGURATION UPDATE COMMAND message, the UE shall consider the new TAI list as valid and the old TAI list as invalid; otherwise, the UE shall consider the old TAI list as valid. If the registration area contains TAIs belonging to different PLMNs, which are equivalent PLMNs, and

a)	the UE already has stored allowed NSSAI for the current registration area, the UE shall store the allowed NSSAI for the current registration area in each of the allowed NSSAIs which are associated with each of the PLMNs in the registration area;

b)	the UE already has stored rejected NSSAI for the current registration area, the UE shall store the rejected NSSAI for the current registration area in each of the rejected NSSAIs which are associated with each of the PLMNs in the registration area;
````


- Reranked 2: `ts-24.501-r18-v18.14.0-5.4.4.2-s1-c0002`
````text
of both a) and b).

If the UE is registering or registered for onboarding services in SNPN, the serving SNPN shall not provide the configured NSSAI, the allowed NSSAI or the rejected NSSAI to the UE.

If the UE supports extended rejected NSSAI, the rejected S-NSSAI(s) shall be included in the Extended rejected NSSAI IE. Otherwise, the rejected S-NSSAI(s) shall be included in the Rejected NSSAI IE.

In roaming scenarios, if the Extended rejected NSSAI IE is included in the CONFIGURATION UPDATE COMMAND message, the AMF shall provide mapped S-NSSAI(s) for the rejected NSSAI.

If an acknowledgement from the UE is requested, the AMF shall indicate "acknowledgement requested" in the Acknowledgement bit of the Configuration update indication IE in the CONFIGURATION UPDATE COMMAND message and shall start timer T3555. Acknowledgement shall be requested for all parameters except when only NITZ information is included.

To initiate parameter re-negotiation between the UE and network, the AMF shall indicate "registration requested" in the Registration requested bit of the Configuration update indication IE in the CONFIGURATION UPDATE COMMAND message.

NOTE 1:	Generic UE configuration update procedure can be initiated by the AMF for updating the emergency number list, the extended emergency number list or both by indicating "registration requested" in the Registration requested bit of the Configuration update indication IE in the CONFIGURATION UPDATE COMMAND message to the UE.

If a new allowed NSSAI information or AMF re-configuration of supported S-NSSAIs requires an AMF relocation, the AMF shall indicate "registration requested" in the Registration requested bit of the Configuration update indication IE and include the Allowed NSSAI IE in the CONFIGURATION UPDATE COMMAND message.
````


- Reranked 3: `ts-24.501-r18-v18.14.0-5.4.4.3-s1-c0003`
````text
CONFIGURATION UPDATE COMMAND message, the UE considers the new NITZ information as valid and the old NITZ information as invalid; otherwise, the UE shall consider the old NITZ information as valid.

If the UE receives a LADN information IE in the CONFIGURATION UPDATE COMMAND message, the UE shall consider the old LADN information as invalid and the new LADN information as valid, if any; otherwise, the UE shall consider the old LADN information as valid.

If the UE receives an Extended LADN information IE in the CONFIGURATION UPDATE COMMAND message, the UE shall consider the old extended LADN information as invalid and the new extended LADN information as valid, if any; otherwise, the UE shall consider the old extended LADN information as valid.

If the UE receives a new allowed NSSAI for the associated access type in the CONFIGURATION UPDATE COMMAND message, the UE shall consider the new allowed NSSAI as valid for the associated access type, store the allowed NSSAI for the associated access type as specified in clause 4.6.2.2 and consider the old allowed NSSAI for the associated access type as invalid; otherwise, the UE shall consider the old allowed NSSAI as valid for the associated access type.

If the UE receives a new configured NSSAI in the CONFIGURATION UPDATE COMMAND message, the UE shall consider the new configured NSSAI for the registered PLMN or SNPN as valid and the old configured NSSAI for the registered PLMN or SNPN as invalid; otherwise, the UE shall consider the old configured NSSAI for the registered PLMN or SNPN as valid. The UE shall store the new configured NSSAI as specified in clause 4.6.2.2. In addition, if the CONFIGURATION UPDATE COMMAND message contains:
````


- Reranked 4: `ts-24.501-r18-v18.14.0-5.4.4.3-s1-c0010`
````text
"CAG information list", the UE shall enter the state 5GMM-REGISTERED.LIMITED-SERVICE and shall search for a suitable cell according to 3GPP TS 38.304 [28] with the updated "CAG information list"; or

2)	if no CAG-ID is authorized based on the "Allowed CAG list" of the entry for the current PLMN in the received "CAG information list"and:

i)	the UE does not have an emergency PDU session, then the UE shall enter the state 5GMM-REGISTERED.PLMN-SEARCH and shall apply the PLMN selection process defined in 3GPP TS 23.122 [5] with the updated "CAG information list"; or

ii)	the UE has an emergency PDU session, then the UE shall perform a local release of all PDU sessions associated with 3GPP access except for the emergency PDU session and enter the state 5GMM-REGISTERED.LIMITED-SERVICE.

If the received "CAG information list" does not include an entry containing the identity of the current PLMN and the UE receives the CONFIGURATION UPDATE COMMAND message via a CAG cell, the UE shall enter the state 5GMM-REGISTERED.LIMITED-SERVICE and shall search for a suitable cell according to 3GPP TS 38.304 [28] or 3GPP TS 36.304 [25C] with the updated "CAG information list".

If the CONFIGURATION UPDATE COMMAND message indicates "registration requested" in the Registration requested bit of the Configuration update indication IE and:

a)	contains no other parameters or contains at least one of the following parameters: a new allowed NSSAI, a new partially allowed NSSAI, a new configured NSSAI, a new NSSRG information or the Network slicing subscription change indication, and:
````


- Reranked 5: `ts-24.501-r18-v18.14.0-5.4.4.3-s1-c0022`
````text
3GPP access and non-3GPP access; or

-	the UE selects a non-equivalent PLMN (or in the case of SNPN, selects a non-equivalentSNPN).

Access identity 2 is only applicable while the UE is in N1 mode.

If the UE supporting UAS services is not currently registered for UAS services and the CONFIGURATION UPDATE COMMAND message includes the service-level-AA service status indication in the Service-level-AA container IE with the UAS field set to "UAS services enabled", then the UE passes the service-level-AA service status indication to the upper layers.

If the UE supporting the reconnection to the network due to RAN timing synchronization status change receives the RAN timing synchronization IE with the RecReq bit set to "Reconnection requested" in the CONFIGURATION UPDATE COMMAND message, the UE shall operate as specified in clauses 5.3.1.4, 5.5.1.3.2, and 5.6.1.1.

If the UE operating as MBSR receives the MBSRAI field of the Feature authorization indication IE in the CONFIGURATION UPDATE COMMAND message, the UE NAS layer informs the lower layers of the status of MBSR authorization.
````


### Exact context sent to Groq


````text
{"question": "How does the UE acknowledge a CONFIGURATION UPDATE COMMAND when the network requests acknowledgement?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "5.4.4.3", "section_title": "Generic UE configuration update accepted by the UE", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.4.3-s1-c0001", "text": "Upon receiving the CONFIGURATION UPDATE COMMAND message, the UE shall stop timer T3346 if running and use the contents to update appropriate information stored within the UE.\n\nIf \"acknowledgement requested\" is indicated in the Acknowledgement bit of the Configuration update indication IE in the CONFIGURATION UPDATE COMMAND message, the UE shall send a CONFIGURATION UPDATE COMPLETE message.\n\nIf the UE receives a new 5G-GUTI in the CONFIGURATION UPDATE COMMAND message, the UE shall consider the new 5G-GUTI as valid, the old 5G-GUTI as invalid, stop timer T3519 if running, and delete any stored SUCI; otherwise, the UE shall consider the old 5G-GUTI as valid. The UE shall provide the 5G-GUTI to the lower layer of 3GPP access if the CONFIGURATION UPDATE COMMAND message is sent over the non-3GPP access, and the UE is in 5GMM-REGISTERED in both 3GPP access and non-3GPP access in the same PLMN.\n\nIf the UE receives a new TAI list in the CONFIGURATION UPDATE COMMAND message, the UE shall consider the new TAI list as valid and the old TAI list as invalid; otherwise, the UE shall consider the old TAI list as valid. If the registration area contains TAIs belonging to different PLMNs, which are equivalent PLMNs, and\n\na)\tthe UE already has stored allowed NSSAI for the current registration area, the UE shall store the allowed NSSAI for the current registration area in each of the allowed NSSAIs which are associated with each of the PLMNs in the registration area;\n\nb)\tthe UE already has stored rejected NSSAI for the current registration area, the UE shall store the rejected NSSAI for the current registration area in each of the rejected NSSAIs which are associated with each of the PLMNs in the registration area;"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "5.4.4.2", "section_title": "Generic UE configuration update procedure initiated by the network", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.4.2-s1-c0002", "text": "of both a) and b).\n\nIf the UE is registering or registered for onboarding services in SNPN, the serving SNPN shall not provide the configured NSSAI, the allowed NSSAI or the rejected NSSAI to the UE.\n\nIf the UE supports extended rejected NSSAI, the rejected S-NSSAI(s) shall be included in the Extended rejected NSSAI IE. Otherwise, the rejected S-NSSAI(s) shall be included in the Rejected NSSAI IE.\n\nIn roaming scenarios, if the Extended rejected NSSAI IE is included in the CONFIGURATION UPDATE COMMAND message, the AMF shall provide mapped S-NSSAI(s) for the rejected NSSAI.\n\nIf an acknowledgement from the UE is requested, the AMF shall indicate \"acknowledgement requested\" in the Acknowledgement bit of the Configuration update indication IE in the CONFIGURATION UPDATE COMMAND message and shall start timer T3555. Acknowledgement shall be requested for all parameters except when only NITZ information is included.\n\nTo initiate parameter re-negotiation between the UE and network, the AMF shall indicate \"registration requested\" in the Registration requested bit of the Configuration update indication IE in the CONFIGURATION UPDATE COMMAND message.\n\nNOTE 1:\tGeneric UE configuration update procedure can be initiated by the AMF for updating the emergency number list, the extended emergency number list or both by indicating \"registration requested\" in the Registration requested bit of the Configuration update indication IE in the CONFIGURATION UPDATE COMMAND message to the UE.\n\nIf a new allowed NSSAI information or AMF re-configuration of supported S-NSSAIs requires an AMF relocation, the AMF shall indicate \"registration requested\" in the Registration requested bit of the Configuration update indication IE and include the Allowed NSSAI IE in the CONFIGURATION UPDATE COMMAND message."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "5.4.4.3", "section_title": "Generic UE configuration update accepted by the UE", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.4.3-s1-c0003", "text": "CONFIGURATION UPDATE COMMAND message, the UE considers the new NITZ information as valid and the old NITZ information as invalid; otherwise, the UE shall consider the old NITZ information as valid.\n\nIf the UE receives a LADN information IE in the CONFIGURATION UPDATE COMMAND message, the UE shall consider the old LADN information as invalid and the new LADN information as valid, if any; otherwise, the UE shall consider the old LADN information as valid.\n\nIf the UE receives an Extended LADN information IE in the CONFIGURATION UPDATE COMMAND message, the UE shall consider the old extended LADN information as invalid and the new extended LADN information as valid, if any; otherwise, the UE shall consider the old extended LADN information as valid.\n\nIf the UE receives a new allowed NSSAI for the associated access type in the CONFIGURATION UPDATE COMMAND message, the UE shall consider the new allowed NSSAI as valid for the associated access type, store the allowed NSSAI for the associated access type as specified in clause 4.6.2.2 and consider the old allowed NSSAI for the associated access type as invalid; otherwise, the UE shall consider the old allowed NSSAI as valid for the associated access type.\n\nIf the UE receives a new configured NSSAI in the CONFIGURATION UPDATE COMMAND message, the UE shall consider the new configured NSSAI for the registered PLMN or SNPN as valid and the old configured NSSAI for the registered PLMN or SNPN as invalid; otherwise, the UE shall consider the old configured NSSAI for the registered PLMN or SNPN as valid. The UE shall store the new configured NSSAI as specified in clause 4.6.2.2. In addition, if the CONFIGURATION UPDATE COMMAND message contains:"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S4", "section_number": "5.4.4.3", "section_title": "Generic UE configuration update accepted by the UE", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.4.3-s1-c0010", "text": "\"CAG information list\", the UE shall enter the state 5GMM-REGISTERED.LIMITED-SERVICE and shall search for a suitable cell according to 3GPP TS 38.304 [28] with the updated \"CAG information list\"; or\n\n2)\tif no CAG-ID is authorized based on the \"Allowed CAG list\" of the entry for the current PLMN in the received \"CAG information list\"and:\n\ni)\tthe UE does not have an emergency PDU session, then the UE shall enter the state 5GMM-REGISTERED.PLMN-SEARCH and shall apply the PLMN selection process defined in 3GPP TS 23.122 [5] with the updated \"CAG information list\"; or\n\nii)\tthe UE has an emergency PDU session, then the UE shall perform a local release of all PDU sessions associated with 3GPP access except for the emergency PDU session and enter the state 5GMM-REGISTERED.LIMITED-SERVICE.\n\nIf the received \"CAG information list\" does not include an entry containing the identity of the current PLMN and the UE receives the CONFIGURATION UPDATE COMMAND message via a CAG cell, the UE shall enter the state 5GMM-REGISTERED.LIMITED-SERVICE and shall search for a suitable cell according to 3GPP TS 38.304 [28] or 3GPP TS 36.304 [25C] with the updated \"CAG information list\".\n\nIf the CONFIGURATION UPDATE COMMAND message indicates \"registration requested\" in the Registration requested bit of the Configuration update indication IE and:\n\na)\tcontains no other parameters or contains at least one of the following parameters: a new allowed NSSAI, a new partially allowed NSSAI, a new configured NSSAI, a new NSSRG information or the Network slicing subscription change indication, and:"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S5", "section_number": "5.4.4.3", "section_title": "Generic UE configuration update accepted by the UE", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.4.3-s1-c0022", "text": "3GPP access and non-3GPP access; or\n\n-\tthe UE selects a non-equivalent PLMN (or in the case of SNPN, selects a non-equivalentSNPN).\n\nAccess identity 2 is only applicable while the UE is in N1 mode.\n\nIf the UE supporting UAS services is not currently registered for UAS services and the CONFIGURATION UPDATE COMMAND message includes the service-level-AA service status indication in the Service-level-AA container IE with the UAS field set to \"UAS services enabled\", then the UE passes the service-level-AA service status indication to the upper layers.\n\nIf the UE supporting the reconnection to the network due to RAN timing synchronization status change receives the RAN timing synchronization IE with the RecReq bit set to \"Reconnection requested\" in the CONFIGURATION UPDATE COMMAND message, the UE shall operate as specified in clauses 5.3.1.4, 5.5.1.3.2, and 5.6.1.1.\n\nIf the UE operating as MBSR receives the MBSRAI field of the Feature authorization indication IE in the CONFIGURATION UPDATE COMMAND message, the UE NAS layer informs the lower layers of the status of MBSR authorization."}]}
````


### Generated citations and resolved passages

- `[S1]` TS 24.501 V18.14.0 §5.4.4.3 Generic UE configuration update accepted by the UE (`ts-24.501-r18-v18.14.0-5.4.4.3-s1-c0001`)
````text
Upon receiving the CONFIGURATION UPDATE COMMAND message, the UE shall stop timer T3346 if running and use the contents to update appropriate information stored within the UE.

If "acknowledgement requested" is indicated in the Acknowledgement bit of the Configuration update indication IE in the CONFIGURATION UPDATE COMMAND message, the UE shall send a CONFIGURATION UPDATE COMPLETE message.

If the UE receives a new 5G-GUTI in the CONFIGURATION UPDATE COMMAND message, the UE shall consider the new 5G-GUTI as valid, the old 5G-GUTI as invalid, stop timer T3519 if running, and delete any stored SUCI; otherwise, the UE shall consider the old 5G-GUTI as valid. The UE shall provide the 5G-GUTI to the lower layer of 3GPP access if the CONFIGURATION UPDATE COMMAND message is sent over the non-3GPP access, and the UE is in 5GMM-REGISTERED in both 3GPP access and non-3GPP access in the same PLMN.

If the UE receives a new TAI list in the CONFIGURATION UPDATE COMMAND message, the UE shall consider the new TAI list as valid and the old TAI list as invalid; otherwise, the UE shall consider the old TAI list as valid. If the registration area contains TAIs belonging to different PLMNs, which are equivalent PLMNs, and

a)	the UE already has stored allowed NSSAI for the current registration area, the UE shall store the allowed NSSAI for the current registration area in each of the allowed NSSAIs which are associated with each of the PLMNs in the registration area;

b)	the UE already has stored rejected NSSAI for the current registration area, the UE shall store the rejected NSSAI for the current registration area in each of the rejected NSSAIs which are associated with each of the PLMNs in the registration area;
````


- `[S2]` TS 24.501 V18.14.0 §5.4.4.2 Generic UE configuration update procedure initiated by the network (`ts-24.501-r18-v18.14.0-5.4.4.2-s1-c0002`)
````text
of both a) and b).

If the UE is registering or registered for onboarding services in SNPN, the serving SNPN shall not provide the configured NSSAI, the allowed NSSAI or the rejected NSSAI to the UE.

If the UE supports extended rejected NSSAI, the rejected S-NSSAI(s) shall be included in the Extended rejected NSSAI IE. Otherwise, the rejected S-NSSAI(s) shall be included in the Rejected NSSAI IE.

In roaming scenarios, if the Extended rejected NSSAI IE is included in the CONFIGURATION UPDATE COMMAND message, the AMF shall provide mapped S-NSSAI(s) for the rejected NSSAI.

If an acknowledgement from the UE is requested, the AMF shall indicate "acknowledgement requested" in the Acknowledgement bit of the Configuration update indication IE in the CONFIGURATION UPDATE COMMAND message and shall start timer T3555. Acknowledgement shall be requested for all parameters except when only NITZ information is included.

To initiate parameter re-negotiation between the UE and network, the AMF shall indicate "registration requested" in the Registration requested bit of the Configuration update indication IE in the CONFIGURATION UPDATE COMMAND message.

NOTE 1:	Generic UE configuration update procedure can be initiated by the AMF for updating the emergency number list, the extended emergency number list or both by indicating "registration requested" in the Registration requested bit of the Configuration update indication IE in the CONFIGURATION UPDATE COMMAND message to the UE.

If a new allowed NSSAI information or AMF re-configuration of supported S-NSSAIs requires an AMF relocation, the AMF shall indicate "registration requested" in the Registration requested bit of the Configuration update indication IE and include the Allowed NSSAI IE in the CONFIGURATION UPDATE COMMAND message.
````


### Reviewer fields

-   Correctness (0--2): **2** --- Correctly identifies the UE's
    acknowledgement message and the network's acknowledgement request.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- The UE sends CONFIGURATION UPDATE COMPLETE
        when the acknowledgement bit requests it.
    -   C2 \[supported\] --- The AMF sets the acknowledgement bit and
        starts T3555.
    -   C3 \[supported\] --- The additional note about stopping T3346
        and updating stored information is stated in the UE procedure
        excerpt.
-   Fully supported claims / total claims: **3/3 (100%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S1\] \[supported\] --- §5.4.4.3 directly supports the UE
        response and processing behavior.
    -   \[S2\] \[supported\] --- §5.4.4.2 directly supports setting the
        acknowledgement bit and starting T3555.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: None.
-   Reviewer comments: Fully correct and supported by complementary
    UE-side and AMF-side passages.

## B08 — What value in bits 3 through 1 of the 5GS registration type field indicates periodic registration updating?

Category: `ts_24_501`

### Reference answer

011, read from bit 3 to bit 1.

### Expected answer points

- Periodic registration updating has code 011 in bit order 3 to 1. (`ts-24.501-r18-v18.14.0-9.11.3.7-s1-c0004`)

### Expected citations

- TS 24.501 V18.14.0 §9.11.3.7 5GS registration type (`ts-24.501-r18-v18.14.0-9.11.3.7-s1-c0004`)

### Actual generated answer


````text
Bits 3‑2‑1 = 0 1 1 indicate “periodic registration updating” in the 5GS registration type field [S1].
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `B08`.

- Reranked 1: `ts-24.501-r18-v18.14.0-9.11.3.7-s1-c0004`
````text
Table 9.11.3.7.1: 5GS registration type information element
| 5GS registration type value (octet 1, bits 1 to 3) |  |  |  |  |
| Bits |  |  |  |  |
| 3 | 2 | 1 |  |  |
| 0 | 0 | 1 |  | initial registration |
| 0 | 1 | 0 |  | mobility registration updating |
| 0 | 1 | 1 |  | periodic registration updating |
| 1 | 0 | 0 |  | emergency registration |
| 1 | 0 | 1 |  | SNPN onboarding registration |
| 1 | 1 | 0 |  | disaster roaming mobility registration updating |
| 1 | 1 | 1 |  | disaster roaming initial registration |
|  |  |  |  |  |
| All other values are unused and shall be interpreted as "initial registration", if received by the network. |  |  |  |  |
|  |  |  |  |  |
| Follow-on request bit (FOR) (octet 1, bit 4) |  |  |  |  |
| Bit |  |  |  |  |
| 4 |  |  |  |  |
| 0 |  |  |  | No follow-on request pending |
| 1 |  |  |  | Follow-on request pending |
````


- Reranked 2: `ts-24.501-r18-v18.14.0-9.11.3.6-s1-c0004`
````text
Table 9.11.3.6.1: 5GS registration result information element
| 5GS registration result value (octet 3, bits 1 to 3) (NOTE) |  |  |  |  |  |  |
| Bits |  |  |  |  |  |  |
| 3 |  | 2 | 1 |  |  |  |
| 0 |  | 0 | 1 |  | 3GPP access |  |
| 0 |  | 1 | 0 |  | Non-3GPP access |  |
| 0 |  | 1 | 1 |  | 3GPP access and non-3GPP access |  |
| 1 |  | 1 | 1 |  | reserved |  |
|  |  |  |  |  |  |  |
| All other values are unused and shall be treated as "3GPP access", if received by the UE. |  |  |  |  |  |  |
|  |  |  |  |  |  |  |
| SMS over NAS transport allowed (SMS allowed) (octet 3, bit 4) (NOTE) |  |  |  |  |  |  |
| Bit |  |  |  |  |  |  |
| 4 |  |  |  |  |  |  |
| 0 |  |  |  |  | SMS over NAS not allowed |  |
| 1 |  |  |  |  | SMS over NAS allowed |  |
|  |  |  |  |  |  |  |
| Network slice-specific authentication and authorization is to be performed (NSSAA to be performed) (octet 3, bit 5) (NOTE) |  |  |  |  |  |  |
| Bit |  |  |  |  |  |  |
| 5 |  |  |  |  |  |  |
| 0 |  |  |  |  | Network slice-specific authentication and authorization is not to be performed |  |
| 1 |  |  |  |  | Network slice-specific authentication and authorization is to be performed |  |
|  |  |  |  |  |  |  |
| Emergency registered (octet 3, bit 6) |  |  |  |  |  |  |
| Bit |  |  |  |  |  |  |
| 6 |  |  |  |  |  |  |
| 0 |  |  |  |  | Not registered for emergency services |  |
| 1 |  |  |  |  | Registered for emergency services |  |
|  |  |  |  |  |  |  |
| Disaster roaming registration result value (octet 3, bit 7) (NOTE) |  |  |  |  |  |  |
| Bit |  |  |  |  |  |  |
| 7 |  |  |  |  |  |  |
| 0 |  |  |  |  | No additional information |  |
| 1 |  |  |  |  | Request for registration for disaster roaming service accepted as registration not for disaster roaming service |  |
|  |  |  |  |  |  |  |
````


- Reranked 3: `ts-24.501-r18-v18.14.0-8.2.7.16-s1-c0001`
````text
The AMF shall include this IE during a registration procedure over 3GPP access when the 5GS registration type IE does not indicate "periodic registration updating". The AMF may include this IE during the mobility and periodic registration update procedure over 3GPP access when the 5GS registration type IE indicates "periodic registration updating".
````


- Reranked 4: `ts-24.501-r18-v18.14.0-5.5.1.3.4-s1-c0054`
````text
a registration procedure for mobility and periodic registration update for which the 5GS registration type IE indicates:

a)	"mobility registration updating"; or

b)	"periodic registration updating";

if the REGISTRATION ACCEPT message includes the 5GS registration result IE with the "NSSAA to be performed" indicator set to "Network slice-specific authentication and authorization is to be performed" and the message contains a pending NSSAI, the UE shall delete any stored allowed NSSAI as specified in clause 4.6.2.2.

If the Uplink data status IE is included in the REGISTRATION REQUEST message:

a)	if the AMF determines that the UE is in non-allowed area or is not in allowed area, and the PDU session(s) indicated by the Uplink data status IE is non-emergency PDU session(s) or the UE is not configured for high priority access in selected PLMN or SNPN, the AMF shall include the PDU session reactivation result IE in the REGISTRATION ACCEPT message indicating that user-plane resources for the corresponding PDU session(s) cannot be re-established, and shall include the PDU session reactivation result error cause IE with the 5GMM cause set to #28 "Restricted service area";

b)	otherwise, the AMF shall:

1)	indicate the SMF to re-establish the user-plane resources for the corresponding PDU session;

2)	include PDU session reactivation result IE in the REGISTRATION ACCEPT message to indicate the user-plane resources re-establishment result of the PDU sessions for which the UE requested to re-establish the user-plane resources; and

3)	determine the UE presence in LADN service area (see clause 6.2.6) and forward the UE presence in LADN service area towards the SMF, if the corresponding PDU session is a PDU session for LADN.
````


- Reranked 5: `ts-24.501-r18-v18.14.0-9.11.3.9A-s1-c0004`
````text
Table 9.11.3.9A.1: 5GS update type information element
| SMS over NAS transport requested (SMS requested) (octet 3, bit 1) |  |  |
| Bit |  |  |
| 1 |  |  |
| 0 |  | SMS over NAS not supported |
| 1 |  | SMS over NAS supported |
|  |  |  |
| NG-RAN Radio Capability Update (NG-RAN-RCU) (octet 3, bit 2) |  |  |
| Bit |  |  |
| 2 |  |  |
| 0 |  | UE radio capability update not needed |
| 1 |  | UE radio capability update needed |
| For a list of RATs for which a radio capability update can be triggered by means of this indication see clause 5.5.1.3.2, case n). |  |  |
| 5GS Preferred CIoT network behaviour (5GS PNB-CIoT) (octet 3, bits 3 and 4) |  |  |
|  |  |  |
| Bits |  |  |
| 4 | 3 |  |
| 0 | 0 | no additional information |
| 0 | 1 | control plane CIoT 5GS optimization |
| 1 | 0 | user plane CIoT 5GS optimization |
| 1 | 1 | reserved |
|  |  |  |
| EPS Preferred CIoT network behaviour (EPS-PNB-CIoT) (octet 3, bits 5 and 6) |  |  |
|  |  |  |
| Bits\n\| 6 \| 5 \|  \| |  |  |
| \| 0 \| 0 \| no additional information \|\n\| 0 \| 1 \| control plane CIoT EPS optimization \|\n\| 1 \| 0 \| user plane CIoT EPS optimization \|\n\| 1 \| 1 \| reserved \| |  |  |
|  |  |  |
|  |  |  |
| Bits 7 to 8 of octet 3 are spare and shall be coded as zero. |  |  |
````


### Exact context sent to Groq


````text
{"question": "What value in bits 3 through 1 of the 5GS registration type field indicates periodic registration updating?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "9.11.3.7", "section_title": "5GS registration type", "chunk_id": "ts-24.501-r18-v18.14.0-9.11.3.7-s1-c0004", "text": "Table 9.11.3.7.1: 5GS registration type information element\n| 5GS registration type value (octet 1, bits 1 to 3) |  |  |  |  |\n| Bits |  |  |  |  |\n| 3 | 2 | 1 |  |  |\n| 0 | 0 | 1 |  | initial registration |\n| 0 | 1 | 0 |  | mobility registration updating |\n| 0 | 1 | 1 |  | periodic registration updating |\n| 1 | 0 | 0 |  | emergency registration |\n| 1 | 0 | 1 |  | SNPN onboarding registration |\n| 1 | 1 | 0 |  | disaster roaming mobility registration updating |\n| 1 | 1 | 1 |  | disaster roaming initial registration |\n|  |  |  |  |  |\n| All other values are unused and shall be interpreted as \"initial registration\", if received by the network. |  |  |  |  |\n|  |  |  |  |  |\n| Follow-on request bit (FOR) (octet 1, bit 4) |  |  |  |  |\n| Bit |  |  |  |  |\n| 4 |  |  |  |  |\n| 0 |  |  |  | No follow-on request pending |\n| 1 |  |  |  | Follow-on request pending |"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "9.11.3.6", "section_title": "5GS registration result", "chunk_id": "ts-24.501-r18-v18.14.0-9.11.3.6-s1-c0004", "text": "Table 9.11.3.6.1: 5GS registration result information element\n| 5GS registration result value (octet 3, bits 1 to 3) (NOTE) |  |  |  |  |  |  |\n| Bits |  |  |  |  |  |  |\n| 3 |  | 2 | 1 |  |  |  |\n| 0 |  | 0 | 1 |  | 3GPP access |  |\n| 0 |  | 1 | 0 |  | Non-3GPP access |  |\n| 0 |  | 1 | 1 |  | 3GPP access and non-3GPP access |  |\n| 1 |  | 1 | 1 |  | reserved |  |\n|  |  |  |  |  |  |  |\n| All other values are unused and shall be treated as \"3GPP access\", if received by the UE. |  |  |  |  |  |  |\n|  |  |  |  |  |  |  |\n| SMS over NAS transport allowed (SMS allowed) (octet 3, bit 4) (NOTE) |  |  |  |  |  |  |\n| Bit |  |  |  |  |  |  |\n| 4 |  |  |  |  |  |  |\n| 0 |  |  |  |  | SMS over NAS not allowed |  |\n| 1 |  |  |  |  | SMS over NAS allowed |  |\n|  |  |  |  |  |  |  |\n| Network slice-specific authentication and authorization is to be performed (NSSAA to be performed) (octet 3, bit 5) (NOTE) |  |  |  |  |  |  |\n| Bit |  |  |  |  |  |  |\n| 5 |  |  |  |  |  |  |\n| 0 |  |  |  |  | Network slice-specific authentication and authorization is not to be performed |  |\n| 1 |  |  |  |  | Network slice-specific authentication and authorization is to be performed |  |\n|  |  |  |  |  |  |  |\n| Emergency registered (octet 3, bit 6) |  |  |  |  |  |  |\n| Bit |  |  |  |  |  |  |\n| 6 |  |  |  |  |  |  |\n| 0 |  |  |  |  | Not registered for emergency services |  |\n| 1 |  |  |  |  | Registered for emergency services |  |\n|  |  |  |  |  |  |  |\n| Disaster roaming registration result value (octet 3, bit 7) (NOTE) |  |  |  |  |  |  |\n| Bit |  |  |  |  |  |  |\n| 7 |  |  |  |  |  |  |\n| 0 |  |  |  |  | No additional information |  |\n| 1 |  |  |  |  | Request for registration for disaster roaming service accepted as registration not for disaster roaming service |  |\n|  |  |  |  |  |  |  |"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "8.2.7.16", "section_title": "T3512 value", "chunk_id": "ts-24.501-r18-v18.14.0-8.2.7.16-s1-c0001", "text": "The AMF shall include this IE during a registration procedure over 3GPP access when the 5GS registration type IE does not indicate \"periodic registration updating\". The AMF may include this IE during the mobility and periodic registration update procedure over 3GPP access when the 5GS registration type IE indicates \"periodic registration updating\"."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S4", "section_number": "5.5.1.3.4", "section_title": "Mobility and periodic registration update accepted by the network", "chunk_id": "ts-24.501-r18-v18.14.0-5.5.1.3.4-s1-c0054", "text": "a registration procedure for mobility and periodic registration update for which the 5GS registration type IE indicates:\n\na)\t\"mobility registration updating\"; or\n\nb)\t\"periodic registration updating\";\n\nif the REGISTRATION ACCEPT message includes the 5GS registration result IE with the \"NSSAA to be performed\" indicator set to \"Network slice-specific authentication and authorization is to be performed\" and the message contains a pending NSSAI, the UE shall delete any stored allowed NSSAI as specified in clause 4.6.2.2.\n\nIf the Uplink data status IE is included in the REGISTRATION REQUEST message:\n\na)\tif the AMF determines that the UE is in non-allowed area or is not in allowed area, and the PDU session(s) indicated by the Uplink data status IE is non-emergency PDU session(s) or the UE is not configured for high priority access in selected PLMN or SNPN, the AMF shall include the PDU session reactivation result IE in the REGISTRATION ACCEPT message indicating that user-plane resources for the corresponding PDU session(s) cannot be re-established, and shall include the PDU session reactivation result error cause IE with the 5GMM cause set to #28 \"Restricted service area\";\n\nb)\totherwise, the AMF shall:\n\n1)\tindicate the SMF to re-establish the user-plane resources for the corresponding PDU session;\n\n2)\tinclude PDU session reactivation result IE in the REGISTRATION ACCEPT message to indicate the user-plane resources re-establishment result of the PDU sessions for which the UE requested to re-establish the user-plane resources; and\n\n3)\tdetermine the UE presence in LADN service area (see clause 6.2.6) and forward the UE presence in LADN service area towards the SMF, if the corresponding PDU session is a PDU session for LADN."}]}
````


### Generated citations and resolved passages

- `[S1]` TS 24.501 V18.14.0 §9.11.3.7 5GS registration type (`ts-24.501-r18-v18.14.0-9.11.3.7-s1-c0004`)
````text
Table 9.11.3.7.1: 5GS registration type information element
| 5GS registration type value (octet 1, bits 1 to 3) |  |  |  |  |
| Bits |  |  |  |  |
| 3 | 2 | 1 |  |  |
| 0 | 0 | 1 |  | initial registration |
| 0 | 1 | 0 |  | mobility registration updating |
| 0 | 1 | 1 |  | periodic registration updating |
| 1 | 0 | 0 |  | emergency registration |
| 1 | 0 | 1 |  | SNPN onboarding registration |
| 1 | 1 | 0 |  | disaster roaming mobility registration updating |
| 1 | 1 | 1 |  | disaster roaming initial registration |
|  |  |  |  |  |
| All other values are unused and shall be interpreted as "initial registration", if received by the network. |  |  |  |  |
|  |  |  |  |  |
| Follow-on request bit (FOR) (octet 1, bit 4) |  |  |  |  |
| Bit |  |  |  |  |
| 4 |  |  |  |  |
| 0 |  |  |  | No follow-on request pending |
| 1 |  |  |  | Follow-on request pending |
````


### Reviewer fields

-   Correctness (0--2): **2** --- The bit order and value are correct.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- The registration-type table maps bits
        3--2--1 = 0--1--1 to periodic registration updating.
-   Fully supported claims / total claims: **1/1 (100%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S1\] \[supported\] --- §9.11.3.7 directly gives the bit
        pattern and label.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: None.
-   Reviewer comments: Exact answer.

## B09 — Which 5GSM procedure lets a UE request specific QoS handling and segregation of service data flows for an established PDU session?

Category: `ts_24_501`

### Reference answer

The UE-requested PDU session modification procedure.

### Expected answer points

- This is the UE-requested PDU session modification procedure. (`ts-24.501-r18-v18.14.0-6.4.2.1-s1-c0001`)

### Expected citations

- TS 24.501 V18.14.0 §6.4.2.1 General (`ts-24.501-r18-v18.14.0-6.4.2.1-s1-c0001`)

### Actual generated answer


````text
The UE‑requested PDU session modification procedure is the 5GSM procedure that enables a UE to request specific QoS handling and segregation of service data flows for an already established PDU session [S1].
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `B09`.

- Reranked 1: `ts-24.501-r18-v18.14.0-6.4.2.1-s1-c0001`
````text
The purpose of the UE-requested PDU session modification procedure is:

a)	to enable the UE to request modification of a PDU session;

b)	to indicate a change of 3GPP PS data off UE status for a PDU session;

c)	to revoke the previously indicated support for reflective QoS;

d)	to request specific QoS handling and segregation of service data flows;

e)	to indicate to the network the relevant 5GSM parameters and capabilities (e.g. the UE's 5GSM capabilities, whether the UE supports more than 16 packet filters, the maximum data rate per UE for user-plane integrity protection supported by the UE for uplink, the maximum data rate per UE for user-plane integrity protection supported by the UE for downlink and whether the UE requests the PDU session to be an always-on PDU session in the 5GS) for a PDN connection established when in S1 mode, after an inter-system change from S1 mode to N1 mode, if the UE is a UE operating in single-registration mode in a network supporting N26 interface and the UE has not previously successfully performed the UE-requested PDU session modification to indicate to the network the relevant 5GSM parameters and capabilities;

f)	to delete one or more mapped EPS bearer contexts;

g)	to convey a port management information container;

h)	to re-negotiate header compression configuration associated to a PDU session using control plane CIoT 5GS optimization; or

i)	to enable the UE to request to join or leave one or more multicast MBS sessions associated with a PDU session.

j)	to send the URSP rule enforcement report to the network associated to:

1)	an established PDU session; or

2)	a PDN connection, after an inter-system change from S1 mode to N1 mode, if the UE is a UE operating in single-registration mode in a network supporting N26 interface.
````


- Reranked 2: `ts-24.501-r18-v18.14.0-6.4.1.3-s1-c0019`
````text
QFI of the resulting QoS rule and the UE determines, by using the QoS rule's QFI as the 5QI, that there is a resulting QoS rule for a GBR QoS flow (as described in 3GPP TS 23.501 [8] table 5.7.4-1).

5)	When the	flow description operation is "Create new QoS flow description", and the UE determines that there is a QoS flow description of a GBR QoS flow (as described in 3GPP TS 23.501 [8] table 5.7.4-1) which lacks at least one of the mandatory parameters (i.e. GFBR uplink, GFBR downlink, MFBR uplink and MFBR downlink). If the QoS flow description does not include a 5QI, the UE determines this by using the QFI as the 5QI.

In case 1, case 3 or case 4, if the QoS rule is the default QoS rule, the UE shall initiate a PDU session release procedure by sending a PDU SESSION RELEASE REQUEST message with 5GSM cause #84 "syntactical error in the QoS operation". Otherwise, the UE shall send a PDU SESSION MODIFICATION REQUEST message including a requested QoS rule IE, a requested QoS flow description IE or both to delete the QoS rule, the QoS flow description or both with 5GSM cause #84 "syntactical error in the QoS operation".

In case 2, if the QoS rule is the default QoS rule, the UE shall send a PDU SESSION MODIFICATION REQUEST message including a requested QoS rule IE to delete all the packet filters of the default QoS rule. The UE shall include the 5GSM cause #84 "syntactical error in the QoS operation".
````


- Reranked 3: `ts-24.501-r18-v18.14.0-6.4.1.3-s1-c0006`
````text
ACCEPT message to the DNN determined by the AMF of the PDU session.

The SMF shall set the Session-AMBR IE of the PDU SESSION ESTABLISHMENT ACCEPT message to the Session-AMBR of the PDU session.

If the selected PDU session type is "IPv4", "IPv6", "IPv4v6" or "Ethernet" and if the PDU SESSION ESTABLISHMENT REQUEST message includes a 5GSM capability IE with the RQoS bit set to "Reflective QoS supported", the SMF shall consider that reflective QoS is supported for QoS flows belonging to this PDU session and may include the RQ timer IE set to an RQ timer value in the PDU SESSION ESTABLISHMENT ACCEPT message.

If the selected PDU session type is "IPv4", "IPv6", "IPv4v6" or "Ethernet" and if the PDU SESSION ESTABLISHMENT REQUEST message includes a Maximum number of supported packet filters IE, the SMF shall consider this number as the maximum number of packet filters that can be supported by the UE for this PDU session. Otherwise the SMF considers that the UE supports 16 packet filters for this PDU session.

The SMF shall consider that the maximum data rate per UE for user-plane integrity protection supported by the UE for uplink and the maximum data rate per UE for user-plane integrity protection supported by the UE for downlink are valid for the lifetime of the PDU session.

If the value of the RQ timer is set to "deactivated" or has a value of zero, the UE considers that RQoS is not applied for this PDU session.

NOTE 4:	If the 5G core network determines that reflective QoS is to be used for a QoS flow, the SMF sends reflective QoS indication (RQI) to UPF to activate reflective QoS. If the QoS flow is established over 3GPP access, the SMF also includes reflective QoS Attribute (RQA) in QoS profile of the QoS flow during QoS flow establishment.
````


- Reranked 4: `ts-24.501-r18-v18.14.0-6.4.1.3-s1-c0025`
````text
a PDU session modification procedure by sending a PDU SESSION MODIFICATION REQUEST message to delete the mapped EPS bearer context with 5GSM cause #45 "syntactical errors in packet filter(s)".

In cases i and iii the UE shall initiate a PDU session modification procedure by sending a PDU SESSION MODIFICATION REQUEST message to delete the mapped EPS bearer context with 5GSM cause #45 "syntactical error in packet filter(s)".

If the UE detects different errors in the mapped EPS bearer contexts, QoS rules or QoS flow descriptions, the UE may send a single PDU SESSION MODIFICATION REQUEST message to delete the erroneous mapped EPS bearer contexts, QoS rules or QoS flow descriptions. In that case, the UE shall include a single 5GSM cause in the PDU SESSION MODIFICATION REQUEST message.

NOTE 12:	The 5GSM cause to use cannot be different from: #41 "semantic error in the TFT operation", #42 "syntactical error in the TFT operation", #44 "semantic error in packet filter(s)", #45 "syntactical errors in packet filter(s)", #83 "semantic error in the QoS operation", #84 "syntactical error in the QoS operation", and #85 "Invalid mapped EPS bearer identity". The selection of a 5GSM cause is up to the UE implementation.

If there are mapped EPS bearer context(s) associated with a PDU session, but none of them is associated with the default QoS rule, the UE shall initiate a PDU session modification procedure by sending a PDU SESSION MODIFICATION REQUEST message to delete the mapped EPS bearer context(s) with 5GSM cause #85 "Invalid mapped EPS bearer identity" and shall locally delete the stored EPS bearer identity (EBI) in all the QoS flow descriptions of the PDU session, if any.
````


- Reranked 5: `ts-24.501-r18-v18.14.0-6.1.2-s1-c0001`
````text
Three types of 5GSM procedures can be distinguished:

a)	Procedures related to PDU sessions:

These procedures are initiated by the network and are used for authentication and authorization or manipulation of PDU sessions:

1)	PDU authentication and authorization;

2)	network-requested PDU session modification;

3)	network-requested PDU session release; and

4)	service-level authentication and authorization.

This procedure is initiated by the UE and to request for establishment of PDU sessions or to perform handover of an existing PDU session between 3GPP access and non-3GPP access, or to transfer an existing PDN connection in the EPS to the 5GS:

UE-requested PDU session establishment.

b)	Transaction related procedures:

These procedures are initiated by the UE to request for handling of PDU sessions, i.e. to modify a PDU session, or to release a PDU session:

1)	UE-requested PDU session modification; and

2)	UE-requested PDU session release.

This procedure is initiated by the 5G ProSe UE-to-network relay UE and is used for the manipulation of PDU sessions:

-	remote UE report.

A successful transaction related procedure initiated by the UE triggers the network to execute one of the following procedures related to PDU session; network-requested PDU session modification procedure or network-requested PDU session release procedure. The UE treats the start of the procedure related to the PDU session as completion of the transaction related procedure.

c)	Common procedure:

The following 5GSM procedure can be related to a PDU session or to a procedure transaction:

5GSM status procedure.
````


### Exact context sent to Groq


````text
{"question": "Which 5GSM procedure lets a UE request specific QoS handling and segregation of service data flows for an established PDU session?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "6.4.2.1", "section_title": "General", "chunk_id": "ts-24.501-r18-v18.14.0-6.4.2.1-s1-c0001", "text": "The purpose of the UE-requested PDU session modification procedure is:\n\na)\tto enable the UE to request modification of a PDU session;\n\nb)\tto indicate a change of 3GPP PS data off UE status for a PDU session;\n\nc)\tto revoke the previously indicated support for reflective QoS;\n\nd)\tto request specific QoS handling and segregation of service data flows;\n\ne)\tto indicate to the network the relevant 5GSM parameters and capabilities (e.g. the UE's 5GSM capabilities, whether the UE supports more than 16 packet filters, the maximum data rate per UE for user-plane integrity protection supported by the UE for uplink, the maximum data rate per UE for user-plane integrity protection supported by the UE for downlink and whether the UE requests the PDU session to be an always-on PDU session in the 5GS) for a PDN connection established when in S1 mode, after an inter-system change from S1 mode to N1 mode, if the UE is a UE operating in single-registration mode in a network supporting N26 interface and the UE has not previously successfully performed the UE-requested PDU session modification to indicate to the network the relevant 5GSM parameters and capabilities;\n\nf)\tto delete one or more mapped EPS bearer contexts;\n\ng)\tto convey a port management information container;\n\nh)\tto re-negotiate header compression configuration associated to a PDU session using control plane CIoT 5GS optimization; or\n\ni)\tto enable the UE to request to join or leave one or more multicast MBS sessions associated with a PDU session.\n\nj)\tto send the URSP rule enforcement report to the network associated to:\n\n1)\tan established PDU session; or\n\n2)\ta PDN connection, after an inter-system change from S1 mode to N1 mode, if the UE is a UE operating in single-registration mode in a network supporting N26 interface."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "6.4.1.3", "section_title": "UE-requested PDU session establishment procedure accepted by the network", "chunk_id": "ts-24.501-r18-v18.14.0-6.4.1.3-s1-c0019", "text": "QFI of the resulting QoS rule and the UE determines, by using the QoS rule's QFI as the 5QI, that there is a resulting QoS rule for a GBR QoS flow (as described in 3GPP TS 23.501 [8] table 5.7.4-1).\n\n5)\tWhen the\tflow description operation is \"Create new QoS flow description\", and the UE determines that there is a QoS flow description of a GBR QoS flow (as described in 3GPP TS 23.501 [8] table 5.7.4-1) which lacks at least one of the mandatory parameters (i.e. GFBR uplink, GFBR downlink, MFBR uplink and MFBR downlink). If the QoS flow description does not include a 5QI, the UE determines this by using the QFI as the 5QI.\n\nIn case 1, case 3 or case 4, if the QoS rule is the default QoS rule, the UE shall initiate a PDU session release procedure by sending a PDU SESSION RELEASE REQUEST message with 5GSM cause #84 \"syntactical error in the QoS operation\". Otherwise, the UE shall send a PDU SESSION MODIFICATION REQUEST message including a requested QoS rule IE, a requested QoS flow description IE or both to delete the QoS rule, the QoS flow description or both with 5GSM cause #84 \"syntactical error in the QoS operation\".\n\nIn case 2, if the QoS rule is the default QoS rule, the UE shall send a PDU SESSION MODIFICATION REQUEST message including a requested QoS rule IE to delete all the packet filters of the default QoS rule. The UE shall include the 5GSM cause #84 \"syntactical error in the QoS operation\"."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "6.4.1.3", "section_title": "UE-requested PDU session establishment procedure accepted by the network", "chunk_id": "ts-24.501-r18-v18.14.0-6.4.1.3-s1-c0006", "text": "ACCEPT message to the DNN determined by the AMF of the PDU session.\n\nThe SMF shall set the Session-AMBR IE of the PDU SESSION ESTABLISHMENT ACCEPT message to the Session-AMBR of the PDU session.\n\nIf the selected PDU session type is \"IPv4\", \"IPv6\", \"IPv4v6\" or \"Ethernet\" and if the PDU SESSION ESTABLISHMENT REQUEST message includes a 5GSM capability IE with the RQoS bit set to \"Reflective QoS supported\", the SMF shall consider that reflective QoS is supported for QoS flows belonging to this PDU session and may include the RQ timer IE set to an RQ timer value in the PDU SESSION ESTABLISHMENT ACCEPT message.\n\nIf the selected PDU session type is \"IPv4\", \"IPv6\", \"IPv4v6\" or \"Ethernet\" and if the PDU SESSION ESTABLISHMENT REQUEST message includes a Maximum number of supported packet filters IE, the SMF shall consider this number as the maximum number of packet filters that can be supported by the UE for this PDU session. Otherwise the SMF considers that the UE supports 16 packet filters for this PDU session.\n\nThe SMF shall consider that the maximum data rate per UE for user-plane integrity protection supported by the UE for uplink and the maximum data rate per UE for user-plane integrity protection supported by the UE for downlink are valid for the lifetime of the PDU session.\n\nIf the value of the RQ timer is set to \"deactivated\" or has a value of zero, the UE considers that RQoS is not applied for this PDU session.\n\nNOTE 4:\tIf the 5G core network determines that reflective QoS is to be used for a QoS flow, the SMF sends reflective QoS indication (RQI) to UPF to activate reflective QoS. If the QoS flow is established over 3GPP access, the SMF also includes reflective QoS Attribute (RQA) in QoS profile of the QoS flow during QoS flow establishment."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S4", "section_number": "6.4.1.3", "section_title": "UE-requested PDU session establishment procedure accepted by the network", "chunk_id": "ts-24.501-r18-v18.14.0-6.4.1.3-s1-c0025", "text": "a PDU session modification procedure by sending a PDU SESSION MODIFICATION REQUEST message to delete the mapped EPS bearer context with 5GSM cause #45 \"syntactical errors in packet filter(s)\".\n\nIn cases i and iii the UE shall initiate a PDU session modification procedure by sending a PDU SESSION MODIFICATION REQUEST message to delete the mapped EPS bearer context with 5GSM cause #45 \"syntactical error in packet filter(s)\".\n\nIf the UE detects different errors in the mapped EPS bearer contexts, QoS rules or QoS flow descriptions, the UE may send a single PDU SESSION MODIFICATION REQUEST message to delete the erroneous mapped EPS bearer contexts, QoS rules or QoS flow descriptions. In that case, the UE shall include a single 5GSM cause in the PDU SESSION MODIFICATION REQUEST message.\n\nNOTE 12:\tThe 5GSM cause to use cannot be different from: #41 \"semantic error in the TFT operation\", #42 \"syntactical error in the TFT operation\", #44 \"semantic error in packet filter(s)\", #45 \"syntactical errors in packet filter(s)\", #83 \"semantic error in the QoS operation\", #84 \"syntactical error in the QoS operation\", and #85 \"Invalid mapped EPS bearer identity\". The selection of a 5GSM cause is up to the UE implementation.\n\nIf there are mapped EPS bearer context(s) associated with a PDU session, but none of them is associated with the default QoS rule, the UE shall initiate a PDU session modification procedure by sending a PDU SESSION MODIFICATION REQUEST message to delete the mapped EPS bearer context(s) with 5GSM cause #85 \"Invalid mapped EPS bearer identity\" and shall locally delete the stored EPS bearer identity (EBI) in all the QoS flow descriptions of the PDU session, if any."}]}
````


### Generated citations and resolved passages

- `[S1]` TS 24.501 V18.14.0 §6.4.2.1 General (`ts-24.501-r18-v18.14.0-6.4.2.1-s1-c0001`)
````text
The purpose of the UE-requested PDU session modification procedure is:

a)	to enable the UE to request modification of a PDU session;

b)	to indicate a change of 3GPP PS data off UE status for a PDU session;

c)	to revoke the previously indicated support for reflective QoS;

d)	to request specific QoS handling and segregation of service data flows;

e)	to indicate to the network the relevant 5GSM parameters and capabilities (e.g. the UE's 5GSM capabilities, whether the UE supports more than 16 packet filters, the maximum data rate per UE for user-plane integrity protection supported by the UE for uplink, the maximum data rate per UE for user-plane integrity protection supported by the UE for downlink and whether the UE requests the PDU session to be an always-on PDU session in the 5GS) for a PDN connection established when in S1 mode, after an inter-system change from S1 mode to N1 mode, if the UE is a UE operating in single-registration mode in a network supporting N26 interface and the UE has not previously successfully performed the UE-requested PDU session modification to indicate to the network the relevant 5GSM parameters and capabilities;

f)	to delete one or more mapped EPS bearer contexts;

g)	to convey a port management information container;

h)	to re-negotiate header compression configuration associated to a PDU session using control plane CIoT 5GS optimization; or

i)	to enable the UE to request to join or leave one or more multicast MBS sessions associated with a PDU session.

j)	to send the URSP rule enforcement report to the network associated to:

1)	an established PDU session; or

2)	a PDN connection, after an inter-system change from S1 mode to N1 mode, if the UE is a UE operating in single-registration mode in a network supporting N26 interface.
````


### Reviewer fields

-   Correctness (0--2): **2** --- Correctly names the UE-requested PDU
    session modification procedure.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- §6.4.2.1 lists requesting specific QoS
        handling and segregation of service data flows as a purpose of
        this procedure.
-   Fully supported claims / total claims: **1/1 (100%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S1\] \[supported\] --- The cited general procedure passage
        directly matches the requested function.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: None.
-   Reviewer comments: Fully correct.

## B10 — What does the 5GSM STATUS message report, and which entities can send it?

Category: `ts_24_501`

### Reference answer

It reports status for the indicated PDU session and certain error conditions. Either the SMF or the UE can send it.

### Expected answer points

- The message gives the indicated PDU session status and reports certain error conditions. (`ts-24.501-r18-v18.14.0-8.3.16.1-s1-c0001`)
- The SMF or the UE can send it. (`ts-24.501-r18-v18.14.0-8.3.16.1-s1-c0001`)

### Expected citations

- TS 24.501 V18.14.0 §8.3.16.1 Message definition (`ts-24.501-r18-v18.14.0-8.3.16.1-s1-c0001`)

### Actual generated answer


````text
The 5GSM STATUS message is used to report error conditions that are detected when 5GSM protocol data is received, for example an "Invalid PDU session identity" error (cause #43) [S5]. It may be transmitted by either the network side (the SMF) or the UE [S1][S2].
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `B10`.

- Reranked 1: `ts-24.501-r18-v18.14.0-6.5.1-s1-c0001`
````text
The purpose of the sending of the 5GSM STATUS message is to report at any time certain error conditions detected upon receipt of 5GSM protocol data. The 5GSM STATUS message can be sent by both the network and the UE (see example in figure 6.5.1.1).

Figure 6.5.1.1: 5GSM status procedure
````


- Reranked 2: `ts-24.501-r18-v18.14.0-8.3.16.1-s1-c0001`
````text
The 5GSM STATUS message is sent by the SMF or the UE to pass information on the status of the indicated PDU session and report certain error conditions. See table 8.3.16.1.1.

Message type:	5GSM STATUS

Significance:	dual

Direction:	both
````


- Reranked 3: `ts-24.501-r18-v18.14.0-5.4.6.1-s1-c0001`
````text
The purpose of the 5GMM status procedure is to report at any time in the 5GMM STATUS message certain error conditions detected upon receipt of 5GMM protocol data in the AMF or in the UE. The 5GMM STATUS message can be sent by both the AMF and the UE (see example in figure 5.4.6.1).

Figure 5.4.6.1: 5GMM status procedure
````


- Reranked 4: `ts-24.501-r18-v18.14.0-8.2.29.1-s1-c0001`
````text
The 5GMM STATUS message is sent by the UE or by the AMF at any time to report certain error conditions. See table 8.2.29.1.1.

Message type:	5GMM STATUS

Significance:	local

Direction:	both
````


- Reranked 5: `ts-24.501-r18-v18.14.0-6.6.2.5-s1-c0001`
````text
The following abnormal cases have been identified:

a)	Collision of network-requested PDU session release procedure and remote UE report procedure:

If the SMF receives a REMOTE UE REPORT message during a network-requested PDU session release procedure, and the PDU session indicated in the PDU SESSION RELEASE COMMAND message is the PDU session ID that is in the REMOTE UE REPORT message, the SMF shall abort the remote UE report procedure and proceed with the network-requested PDU session release procedure.

b)	PDU session inactive for the received PDU session identity:

If the PDU session ID in the REMOTE UE REPORT message belongs to any PDU session in state PDU SESSION INACTIVE in the SMF, the SMF shall send the 5GSM STATUS message to the UE with the 5GSM cause #43 "Invalid PDU session identity".
````


### Exact context sent to Groq


````text
{"question": "What does the 5GSM STATUS message report, and which entities can send it?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "6.5.1", "section_title": "General", "chunk_id": "ts-24.501-r18-v18.14.0-6.5.1-s1-c0001", "text": "The purpose of the sending of the 5GSM STATUS message is to report at any time certain error conditions detected upon receipt of 5GSM protocol data. The 5GSM STATUS message can be sent by both the network and the UE (see example in figure 6.5.1.1).\n\nFigure 6.5.1.1: 5GSM status procedure"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "8.3.16.1", "section_title": "Message definition", "chunk_id": "ts-24.501-r18-v18.14.0-8.3.16.1-s1-c0001", "text": "The 5GSM STATUS message is sent by the SMF or the UE to pass information on the status of the indicated PDU session and report certain error conditions. See table 8.3.16.1.1.\n\nMessage type:\t5GSM STATUS\n\nSignificance:\tdual\n\nDirection:\tboth"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "5.4.6.1", "section_title": "General", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.6.1-s1-c0001", "text": "The purpose of the 5GMM status procedure is to report at any time in the 5GMM STATUS message certain error conditions detected upon receipt of 5GMM protocol data in the AMF or in the UE. The 5GMM STATUS message can be sent by both the AMF and the UE (see example in figure 5.4.6.1).\n\nFigure 5.4.6.1: 5GMM status procedure"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S4", "section_number": "8.2.29.1", "section_title": "Message definition", "chunk_id": "ts-24.501-r18-v18.14.0-8.2.29.1-s1-c0001", "text": "The 5GMM STATUS message is sent by the UE or by the AMF at any time to report certain error conditions. See table 8.2.29.1.1.\n\nMessage type:\t5GMM STATUS\n\nSignificance:\tlocal\n\nDirection:\tboth"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S5", "section_number": "6.6.2.5", "section_title": "Abnormal cases on the network side", "chunk_id": "ts-24.501-r18-v18.14.0-6.6.2.5-s1-c0001", "text": "The following abnormal cases have been identified:\n\na)\tCollision of network-requested PDU session release procedure and remote UE report procedure:\n\nIf the SMF receives a REMOTE UE REPORT message during a network-requested PDU session release procedure, and the PDU session indicated in the PDU SESSION RELEASE COMMAND message is the PDU session ID that is in the REMOTE UE REPORT message, the SMF shall abort the remote UE report procedure and proceed with the network-requested PDU session release procedure.\n\nb)\tPDU session inactive for the received PDU session identity:\n\nIf the PDU session ID in the REMOTE UE REPORT message belongs to any PDU session in state PDU SESSION INACTIVE in the SMF, the SMF shall send the 5GSM STATUS message to the UE with the 5GSM cause #43 \"Invalid PDU session identity\"."}]}
````


### Generated citations and resolved passages

- `[S5]` TS 24.501 V18.14.0 §6.6.2.5 Abnormal cases on the network side (`ts-24.501-r18-v18.14.0-6.6.2.5-s1-c0001`)
````text
The following abnormal cases have been identified:

a)	Collision of network-requested PDU session release procedure and remote UE report procedure:

If the SMF receives a REMOTE UE REPORT message during a network-requested PDU session release procedure, and the PDU session indicated in the PDU SESSION RELEASE COMMAND message is the PDU session ID that is in the REMOTE UE REPORT message, the SMF shall abort the remote UE report procedure and proceed with the network-requested PDU session release procedure.

b)	PDU session inactive for the received PDU session identity:

If the PDU session ID in the REMOTE UE REPORT message belongs to any PDU session in state PDU SESSION INACTIVE in the SMF, the SMF shall send the 5GSM STATUS message to the UE with the 5GSM cause #43 "Invalid PDU session identity".
````


- `[S1]` TS 24.501 V18.14.0 §6.5.1 General (`ts-24.501-r18-v18.14.0-6.5.1-s1-c0001`)
````text
The purpose of the sending of the 5GSM STATUS message is to report at any time certain error conditions detected upon receipt of 5GSM protocol data. The 5GSM STATUS message can be sent by both the network and the UE (see example in figure 6.5.1.1).

Figure 6.5.1.1: 5GSM status procedure
````


- `[S2]` TS 24.501 V18.14.0 §8.3.16.1 Message definition (`ts-24.501-r18-v18.14.0-8.3.16.1-s1-c0001`)
````text
The 5GSM STATUS message is sent by the SMF or the UE to pass information on the status of the indicated PDU session and report certain error conditions. See table 8.3.16.1.1.

Message type:	5GSM STATUS

Significance:	dual

Direction:	both
````


### Reviewer fields

-   Correctness (0--2): **1** --- The answer correctly identifies error
    reporting and the possible senders, but omits that the message also
    passes information on the status of the indicated PDU session.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- The message reports certain error
        conditions detected upon receipt of 5GSM protocol data.
    -   C2 \[supported\] --- The example of cause #43, "Invalid PDU
        session identity," is present in the cited abnormal-case
        passage.
    -   C3 \[supported\] --- The SMF/network and the UE can send the
        message.
-   Fully supported claims / total claims: **3/3 (100%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S5\] \[supported\] --- The cited abnormal case explicitly says
        the SMF sends 5GSM STATUS with cause #43.
    -   \[S1\] \[supported\] --- §6.5.1 supports reporting error
        conditions and sending by network and UE.
    -   \[S2\] \[supported\] --- §8.3.16.1 supports the SMF/UE senders
        and the indicated-PDU-session status function.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: None. The answer is
    incomplete rather than unfaithful.
-   Reviewer comments: Add that the message passes information on the
    status of the indicated PDU session to make the answer complete.

## C01 — Which UE-side and RAN-side control-plane interfaces does the AMF terminate, and which NAS message does a UE send to begin initial registration for 5GS services? Which two timers does the UE stop if they are running when it sends that message?

Category: `transversal`

### Reference answer

N1 and N2. The UE sends REGISTRATION REQUEST and stops each of T3502 and T3511 if running.

### Expected answer points

- The AMF terminates the UE-side NAS on N1 and RAN control plane on N2. (`ts-23.501-r18-v18.12.0-6.2.1-s1-c0001`)
- Initial 5GS registration starts with the UE sending REGISTRATION REQUEST. (`ts-24.501-r18-v18.14.0-5.5.1.2.2-s1-c0001`)
- The UE stops each of T3502 and T3511 if that timer is running. (`ts-24.501-r18-v18.14.0-5.5.1.2.2-s1-c0002`)

### Expected citations

- TS 23.501 V18.12.0 §6.2.1 AMF (`ts-23.501-r18-v18.12.0-6.2.1-s1-c0001`)
- TS 24.501 V18.14.0 §5.5.1.2.2 Initial registration initiation (`ts-24.501-r18-v18.14.0-5.5.1.2.2-s1-c0001`)
- TS 24.501 V18.14.0 §5.5.1.2.2 Initial registration initiation (`ts-24.501-r18-v18.14.0-5.5.1.2.2-s1-c0002`)

### Actual generated answer


````text
I could not find this information in the documents
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `C01`.

- Reranked 1: `ts-24.501-r18-v18.14.0-5.6.1.4.2-s1-c0013`
````text
UE shall:

a)	stop timer T3448 if it is running;

b)	consider the transport of user data via the control plane as successful; and

c)	start timer T3448 with the value provided in the T3448 value IE.

If the UE is using 5GS services with control plane CIoT 5GS optimization, the T3448 value IE is present in the SERVICE ACCEPT message and the value indicates that this timer is either zero or deactivated, the UE shall ignore the T3448 value IE and proceed as if the T3448 value IE was not present.

If the UE in 5GMM-IDLE mode initiated the service request procedure by sending a CONTROL PLANE SERVICE REQUEST message and the SERVICE ACCEPT message does not include the T3448 value IE and if timer T3448 is running, then the UE shall stop timer T3448.

For case h) in clause 5.6.1.1,

a)	the UE shall treat the indication from the lower layers when the UE has changed to S1 mode as successful completion of the procedure and stop timer T3517;

b)	if a UE operating in single-registration mode has changed to S1 mode, it shall disable the N1 mode capability for 3GPP access (see clause 4.9.2); and

c)	the AMF shall not check for CAG restrictions.

If the CONTROL PLANE SERVICE REQUEST message is for emergency services fallback, the AMF triggers the emergency services fallback procedure as specified in clause 4.13.4.2 of 3GPP TS 23.502 [9].
````


- Reranked 2: `ts-24.501-r18-v18.14.0-5.6.1.4.2-s1-c0008`
````text
shall send the SERVICE ACCEPT message and initiate the release of the N1 NAS signalling connection as follows:

-	for case o in clause 5.6.1.1, after the completion of the service request procedure;

-	for case p in clause 5.6.1.1, after the completion of the generic UE configuration update procedure that is triggered after the completion of the service request procedure.

Upon successful completion of the procedure, the UE shall reset the service request attempt counter, stop the timer T3517 and enter the state 5GMM-REGISTERED.

If the PDU session status information element is included in the CONTROL PLANE SERVICE REQUEST message, then the AMF:

a)	shall perform a local release of all those PDU sessions which are not in 5GSM state PDU SESSION INACTIVE on the AMF side associated with the access type the CONTROL PLANE SERVICE REQUEST message is sent over, but are indicated by the UE as being inactive, and

b)	request the SMF to perform a local release of all those PDU sessions. If any of those PDU sessions is associated with one or more multicast MBS sessions, the SMF shall consider the UE as removed from the associated multicast MBS sessions.

If the PDU session status information element is included in the SERVICE ACCEPT message, then the UE shall perform a local release of all those PDU sessions which are not in 5GSM state PDU SESSION INACTIVE or PDU SESSION ACTIVE PENDING on the UE side associated with the 3GPP access but are indicated by the AMF as being inactive. If a locally released PDU session:

a)	is associated with one or more multicast MBS sessions, the UE shall locally leave the associated multicast MBS sessions; or
````


- Reranked 3: `ts-24.501-r18-v18.14.0-5.6.1.4.2-s1-c0011`
````text
ACCEPT message the AMF shall initiate the generic UE configuration update procedure and include the service area list or LADN information or both in the CONFIGURATION UPDATE COMMAND message; and

-	if timer T3540 is not started (see clause 5.3.1.3, item f), and the UE did not receive a CONFIGURATION UPDATE COMMAND message during the service request procedure, the UE may initiate a registration procedure for mobility or periodic registration update. If timer T3540 is started and the UE does not receive a CONFIGURATION UPDATE COMMAND message before the established N1 NAS signalling connection is released by the network or timer T3540 expires or is stopped as specified in clause 5.3.1.3, the UE may initiate the registration procedure for mobility or periodic registration update upon release of the N1 NAS signalling connection.

-	if the AMF has S-NSSAI locaion validity information that is applicable to the current cell of the UE and was not yet provided to the UE, before sending the SERVICE ACCEPT message the AMF shall initiate the generic UE configuration update procedure and include the S-NSSAI location validity information in the CONFIGURATION UPDATE COMMAND message.

If the PDU session reactivation result IE is included in the SERVICE ACCEPT message indicating that the user-plane resources cannot be established for a PDU session that was indicated by the UE in the Allowed PDU session status IE as allowed to be re-established over 3GPP access, the UE considers the corresponding PDU session to be associated with the non-3GPP access.
````


- Reranked 4: `ts-24.501-r18-v18.14.0-5.6.1.4.1-s1-c0010`
````text
the AMF may perform congestion control and indicate PDU session reactivation result error cause IE with the 5GMM cause set to #69 "insufficient resources for specific slice".

For case a, b and e,

-	if the AMF has a service area list or LADN information which is applicable to the current TAI of the UE and was not yet provided to the UE, before sending the SERVICE ACCEPT message the AMF shall initiate the generic UE configuration update procedure and include the service area list or LADN information or both in the CONFIGURATION UPDATE COMMAND message;

-	if timer T3540 is not started (see clause 5.3.1.3, item f), and the UE did not receive a CONFIGURATION UPDATE COMMAND message during the service request procedure, the UE may initiate a registration procedure for mobility or periodic registration update. If timer T3540 is started and the UE does not receive a CONFIGURATION UPDATE COMMAND message before the established N1 NAS signalling connection is released by the network or timer T3540 expires or is stopped as specified in clause 5.3.1.3, the UE may initiate the registration procedure for mobility or periodic registration update upon release of the N1 NAS signalling connection; and

-	if the AMF has S-NSSAI location validity information that is applicable to the current cell of the UE and was not yet provided to the UE, before sending the SERVICE ACCEPT message the AMF shall initiate the generic UE configuration update procedure and include the S-NSSAI location validity information in the CONFIGURATION UPDATE COMMAND message.
````


- Reranked 5: `ts-24.501-r18-v18.14.0-5.4.1.2.3.1-s1-c0004`
````text
Upon reception of the ngKSI and the KAMF, the AMF creates a partial native 5G NAS security context identified by the ngKSI, and stores the KAMF in the created partial native 5G NAS security context.

If the UE does not accept the server certificate of the network, the UE shall start timer T3520 when the AUTHENTICATION RESPONSE message containing the EAP-response message is sent. Furthermore, the UE shall stop any of the retransmission timers that are running (e.g. T3510, T3517 or T3521). Upon receiving an AUTHENTICATION REQUEST message with the EAP message IE containing an EAP-request message from the network, the UE shall stop timer T3520, if running, and then process the EAP-request message as normally.

If the network does not accept the client certificate of the UE, the network handling depends upon the type of identity used by the UE in the initial NAS message, that is:

-	if the 5G-GUTI was used; or

-	if the SUCI was used.

If the 5G-GUTI was used, the network should transport the EAP-failure message in the AUTHENTICATION RESULT message of the EAP result message transport procedure, initiate an identification procedure to retrieve SUCI from the UE and restart the EAP based primary authentication and key agreement procedure with the received SUCI.

If the SUCI was used for identification in the initial NAS message or in a restarted EAP based primary authentication and key agreement procedure, or the network decides not to initiate the identification procedure to retrieve SUCI from the UE after an unsuccessful the EAP based primary authentication and key agreement procedure, the network should transport the EAP-failure message in an AUTHENTICATION REJECT message of the EAP result message transport procedure.
````


### Exact context sent to Groq


````text
{"question": "Which UE-side and RAN-side control-plane interfaces does the AMF terminate, and which NAS message does a UE send to begin initial registration for 5GS services? Which two timers does the UE stop if they are running when it sends that message?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "5.6.1.4.2", "section_title": "UE is using 5GS services with control plane CIoT 5GS optimization", "chunk_id": "ts-24.501-r18-v18.14.0-5.6.1.4.2-s1-c0013", "text": "UE shall:\n\na)\tstop timer T3448 if it is running;\n\nb)\tconsider the transport of user data via the control plane as successful; and\n\nc)\tstart timer T3448 with the value provided in the T3448 value IE.\n\nIf the UE is using 5GS services with control plane CIoT 5GS optimization, the T3448 value IE is present in the SERVICE ACCEPT message and the value indicates that this timer is either zero or deactivated, the UE shall ignore the T3448 value IE and proceed as if the T3448 value IE was not present.\n\nIf the UE in 5GMM-IDLE mode initiated the service request procedure by sending a CONTROL PLANE SERVICE REQUEST message and the SERVICE ACCEPT message does not include the T3448 value IE and if timer T3448 is running, then the UE shall stop timer T3448.\n\nFor case h) in clause 5.6.1.1,\n\na)\tthe UE shall treat the indication from the lower layers when the UE has changed to S1 mode as successful completion of the procedure and stop timer T3517;\n\nb)\tif a UE operating in single-registration mode has changed to S1 mode, it shall disable the N1 mode capability for 3GPP access (see clause 4.9.2); and\n\nc)\tthe AMF shall not check for CAG restrictions.\n\nIf the CONTROL PLANE SERVICE REQUEST message is for emergency services fallback, the AMF triggers the emergency services fallback procedure as specified in clause 4.13.4.2 of 3GPP TS 23.502 [9]."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "5.6.1.4.2", "section_title": "UE is using 5GS services with control plane CIoT 5GS optimization", "chunk_id": "ts-24.501-r18-v18.14.0-5.6.1.4.2-s1-c0008", "text": "shall send the SERVICE ACCEPT message and initiate the release of the N1 NAS signalling connection as follows:\n\n-\tfor case o in clause 5.6.1.1, after the completion of the service request procedure;\n\n-\tfor case p in clause 5.6.1.1, after the completion of the generic UE configuration update procedure that is triggered after the completion of the service request procedure.\n\nUpon successful completion of the procedure, the UE shall reset the service request attempt counter, stop the timer T3517 and enter the state 5GMM-REGISTERED.\n\nIf the PDU session status information element is included in the CONTROL PLANE SERVICE REQUEST message, then the AMF:\n\na)\tshall perform a local release of all those PDU sessions which are not in 5GSM state PDU SESSION INACTIVE on the AMF side associated with the access type the CONTROL PLANE SERVICE REQUEST message is sent over, but are indicated by the UE as being inactive, and\n\nb)\trequest the SMF to perform a local release of all those PDU sessions. If any of those PDU sessions is associated with one or more multicast MBS sessions, the SMF shall consider the UE as removed from the associated multicast MBS sessions.\n\nIf the PDU session status information element is included in the SERVICE ACCEPT message, then the UE shall perform a local release of all those PDU sessions which are not in 5GSM state PDU SESSION INACTIVE or PDU SESSION ACTIVE PENDING on the UE side associated with the 3GPP access but are indicated by the AMF as being inactive. If a locally released PDU session:\n\na)\tis associated with one or more multicast MBS sessions, the UE shall locally leave the associated multicast MBS sessions; or"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "5.6.1.4.2", "section_title": "UE is using 5GS services with control plane CIoT 5GS optimization", "chunk_id": "ts-24.501-r18-v18.14.0-5.6.1.4.2-s1-c0011", "text": "ACCEPT message the AMF shall initiate the generic UE configuration update procedure and include the service area list or LADN information or both in the CONFIGURATION UPDATE COMMAND message; and\n\n-\tif timer T3540 is not started (see clause 5.3.1.3, item f), and the UE did not receive a CONFIGURATION UPDATE COMMAND message during the service request procedure, the UE may initiate a registration procedure for mobility or periodic registration update. If timer T3540 is started and the UE does not receive a CONFIGURATION UPDATE COMMAND message before the established N1 NAS signalling connection is released by the network or timer T3540 expires or is stopped as specified in clause 5.3.1.3, the UE may initiate the registration procedure for mobility or periodic registration update upon release of the N1 NAS signalling connection.\n\n-\tif the AMF has S-NSSAI locaion validity information that is applicable to the current cell of the UE and was not yet provided to the UE, before sending the SERVICE ACCEPT message the AMF shall initiate the generic UE configuration update procedure and include the S-NSSAI location validity information in the CONFIGURATION UPDATE COMMAND message.\n\nIf the PDU session reactivation result IE is included in the SERVICE ACCEPT message indicating that the user-plane resources cannot be established for a PDU session that was indicated by the UE in the Allowed PDU session status IE as allowed to be re-established over 3GPP access, the UE considers the corresponding PDU session to be associated with the non-3GPP access."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S4", "section_number": "5.6.1.4.1", "section_title": "UE is not using 5GS services with control plane CIoT 5GS optimization", "chunk_id": "ts-24.501-r18-v18.14.0-5.6.1.4.1-s1-c0010", "text": "the AMF may perform congestion control and indicate PDU session reactivation result error cause IE with the 5GMM cause set to #69 \"insufficient resources for specific slice\".\n\nFor case a, b and e,\n\n-\tif the AMF has a service area list or LADN information which is applicable to the current TAI of the UE and was not yet provided to the UE, before sending the SERVICE ACCEPT message the AMF shall initiate the generic UE configuration update procedure and include the service area list or LADN information or both in the CONFIGURATION UPDATE COMMAND message;\n\n-\tif timer T3540 is not started (see clause 5.3.1.3, item f), and the UE did not receive a CONFIGURATION UPDATE COMMAND message during the service request procedure, the UE may initiate a registration procedure for mobility or periodic registration update. If timer T3540 is started and the UE does not receive a CONFIGURATION UPDATE COMMAND message before the established N1 NAS signalling connection is released by the network or timer T3540 expires or is stopped as specified in clause 5.3.1.3, the UE may initiate the registration procedure for mobility or periodic registration update upon release of the N1 NAS signalling connection; and\n\n-\tif the AMF has S-NSSAI location validity information that is applicable to the current cell of the UE and was not yet provided to the UE, before sending the SERVICE ACCEPT message the AMF shall initiate the generic UE configuration update procedure and include the S-NSSAI location validity information in the CONFIGURATION UPDATE COMMAND message."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S5", "section_number": "5.4.1.2.3.1", "section_title": "General", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.1.2.3.1-s1-c0004", "text": "Upon reception of the ngKSI and the KAMF, the AMF creates a partial native 5G NAS security context identified by the ngKSI, and stores the KAMF in the created partial native 5G NAS security context.\n\nIf the UE does not accept the server certificate of the network, the UE shall start timer T3520 when the AUTHENTICATION RESPONSE message containing the EAP-response message is sent. Furthermore, the UE shall stop any of the retransmission timers that are running (e.g. T3510, T3517 or T3521). Upon receiving an AUTHENTICATION REQUEST message with the EAP message IE containing an EAP-request message from the network, the UE shall stop timer T3520, if running, and then process the EAP-request message as normally.\n\nIf the network does not accept the client certificate of the UE, the network handling depends upon the type of identity used by the UE in the initial NAS message, that is:\n\n-\tif the 5G-GUTI was used; or\n\n-\tif the SUCI was used.\n\nIf the 5G-GUTI was used, the network should transport the EAP-failure message in the AUTHENTICATION RESULT message of the EAP result message transport procedure, initiate an identification procedure to retrieve SUCI from the UE and restart the EAP based primary authentication and key agreement procedure with the received SUCI.\n\nIf the SUCI was used for identification in the initial NAS message or in a restarted EAP based primary authentication and key agreement procedure, or the network decides not to initiate the identification procedure to retrieve SUCI from the UE after an unsuccessful the EAP based primary authentication and key agreement procedure, the network should transport the EAP-failure message in an AUTHENTICATION REJECT message of the EAP result message transport procedure."}]}
````


### Generated citations and resolved passages

_No citations returned._

### Reviewer fields

-   Correctness (0--2): **0** --- The model abstains and provides none
    of the requested interfaces, message or timer behavior.
-   Faithfulness (claim, label, evidence):
    -   N/A --- No factual answer claims were generated.
-   Fully supported claims / total claims: **N/A --- No factual claims
    to score.**
-   Citation review (claim, citation, label, evidence):
    -   N/A --- No citations were returned.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`; no answer citations were emitted.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question, but the retrieved context is largely unrelated
    and omits the expected evidence.
-   Unsupported information or fabricated citations: None; this is an
    abstention caused by inadequate retrieval/context.
-   Reviewer comments: The context contains CIoT service-request
    material rather than the AMF N1/N2 role and
    initial-registration/timer passages needed to answer this question.

## C02 — Which NAS protections and security anchor functionality does the architecture assign to the AMF, and which mandatory SECURITY MODE COMMAND field carries the chosen algorithms?

Category: `transversal`

### Reference answer

The AMF provides NAS ciphering and integrity protection and supports the Security Anchor Functionality (SEAF). The mandatory Selected NAS security algorithms IE in SECURITY MODE COMMAND carries the chosen algorithms.

### Expected answer points

- The AMF handles NAS ciphering and integrity protection and supports SEAF. (`ts-23.501-r18-v18.12.0-6.2.1-s1-c0001`)
- Selected NAS security algorithms is a mandatory SECURITY MODE COMMAND IE. (`ts-24.501-r18-v18.14.0-8.2.25.1-s1-c0002`)

### Expected citations

- TS 23.501 V18.12.0 §6.2.1 AMF (`ts-23.501-r18-v18.12.0-6.2.1-s1-c0001`)
- TS 24.501 V18.14.0 §8.2.25.1 Message definition (`ts-24.501-r18-v18.14.0-8.2.25.1-s1-c0002`)

### Actual generated answer


````text
The 5G system architecture assigns the AMF the responsibility for initiating the NAS security mode control procedure, resetting the down‑link NAS COUNT, and integrity‑protecting the initial SECURITY MODE COMMAND message with the 5G NAS integrity key derived from KAMF (or the mapped K'AMF) indicated by the ngKSI IE. The AMF must also include the replayed UE security capabilities, the selected 5GS ciphering and integrity algorithms and the ngKSI in the SECURITY MODE COMMAND message, thereby providing the NAS protection and acting as the security anchor for the UE’s NAS security context [S4]. The mandatory field that carries the chosen algorithms is the Selected EPS NAS security algorithms Information Element, which the AMF shall include in the SECURITY MODE COMMAND message when it needs to provide the selected EPS NAS security algorithms to the UE [S1][S2].
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `C02`.

- Reranked 1: `ts-24.501-r18-v18.14.0-5.4.2.2-s1-c0004`
````text
context of the source system; or

b)	set the ngKSI value to "000" in the ngKSI IE if the AMF sets 5G-IA0 and 5G-EA0 as the selected NAS security algorithms for a UE that has an emergency PDU session.

Upon receipt of a REGISTRATION REQUEST message, if the AMF has the valid current 5G NAS security context indicated by the UE, the AMF supports N26 interface and the UE set the S1 mode bit to "S1 mode supported" in the 5GMM capability IE of the REGISTRATION REQUEST message and the UE is not registered for disaster roaming services, the AMF shall check whether the selected EPS NAS security algorithms was successfully provided to the UE. If not, the AMF shall initiate the NAS security mode control procedure by sending a SECURITY MODE COMMAND message with the Selected EPS NAS security algorithms IE to the UE.

While having a current mapped 5G NAS security context with the UE, if the AMF needs to take the native 5G NAS security context into use, the AMF shall include the ngKSI that indicates the native 5G NAS security context in the SECURITY MODE COMMAND message.

The AMF shall include the replayed security capabilities of the UE (including the security capabilities with regard to NAS, RRC and UP (user plane) ciphering as well as NAS and RRC integrity, and other possible target network security capabilities, i.e. E-UTRAN if the UE included them in the message to network), the selected 5GS ciphering and integrity algorithms and the ngKSI.
````


- Reranked 2: `ts-24.501-r18-v18.14.0-5.4.2.2-s1-c0008`
````text
(see clause 5.4.2.3);

in the SECURITY MODE COMPLETE message as described in 3GPP TS 33.501 [24].

Additionally, the AMF may request the UE to include its IMEISV in the SECURITY MODE COMPLETE message.

If the AMF supports N26 interface and the UE set the S1 mode bit to "S1 mode supported" in the 5GMM capability IE of the REGISTRATION REQUEST message and the AMF needs to provide the selected EPS NAS security algorithms to the UE, the AMF shall select ciphering and integrity algorithms to be used in the EPS and indicate them to the UE via the Selected EPS NAS security algorithms IE in the SECURITY MODE COMMAND message.

NOTE 3:	The AS and NAS security capabilities are the same, i.e. if the UE supports one algorithm for NAS, the same algorithm is also supported for AS.

If the AMF performs horizontal key derivation e.g. during the mobility and periodic registration update or when the UE is already registered in the PLMN with another access type as described in 3GPP TS 33.501 [24], the AMF shall include horizontal derivation parameter in the SECURITY MODE COMMAND message.

If the security mode control procedure is initiated after successful EAP based primary authentication and key agreement procedure and the security mode control procedure intends to bring into use the partial native 5G NAS security context created by the EAP based primary authentication and key agreement procedure, the AMF shall set the EAP message IE of the SECURITY MODE COMMAND message to an EAP-success message to be sent to the UE. If the SECURITY MODE COMMAND message is provided to a 5G-RG that is acting on behalf of an AUN3 device and the EAP message IE is set to an EAP-success message, the AMF shall include the AUN3 device security key IE in the SECURITY MODE COMMAND message with its value set to:
````


- Reranked 3: `ts-24.501-r18-v18.14.0-5.4.2.2-s1-c0005`
````text
integrity, and other possible target network security capabilities, i.e. E-UTRAN if the UE included them in the message to network), the selected 5GS ciphering and integrity algorithms and the ngKSI.

If a UE is already registered over one access to a PLMN and the AMF decides to skip primary authentication and key agreement procedure when the UE attempts to register over the other access to the same PLMN, the AMF shall take into use the UE's current 5G NAS security context over the other access that the UE is registering. In this case, SECURITY MODE COMMAND message is not sent to the UE.

If the UE is registered to the same AMF and the same PLMN over both 3GPP access and non-3GPP access, and the UE is in 5GMM-CONNECTED mode over both the 3GPP and non-3GPP accesses, then at any time the primary authentication and key agreement procedure has successfully completed over:

a)	the 3GPP access, the AMF includes the ngKSI in the SECURITY MODE COMMAND message over the 3GPP access. When the AMF sends the SECURITY MODE COMMAND message to UE over the non-3GPP access to take into use the new 5G NAS security context, the AMF shall include the same ngKSI in the SECURITY MODE COMMAND message to identify the new 5G NAS security context; or

b)	the non-3GPP access, the AMF includes the ngKSI in the SECURITY MODE COMMAND message over the non-3GPP access. When the AMF sends the SECURITY MODE COMMAND message to UE over the 3GPP access to take into use the new 5G NAS security context, the AMF shall include the same ngKSI in the SECURITY MODE COMMAND message to identify the new 5G NAS security context.
````


- Reranked 4: `ts-24.501-r18-v18.14.0-5.4.2.2-s1-c0001`
````text
The AMF initiates the NAS security mode control procedure by sending a SECURITY MODE COMMAND message to the UE and starting timer T3560 (see example in figure 5.4.2.2).

The AMF shall reset the downlink NAS COUNT counter and use it to integrity protect the initial SECURITY MODE COMMAND message if the security mode control procedure is initiated:

a)	to take into use the security context created after a successful execution of the 5G AKA based primary authentication and key agreement procedure or the EAP based primary authentication and key agreement procedure; or

b)	upon receipt of REGISTRATION REQUEST message, if the AMF needs to create a mapped 5G NAS security context (i.e. the type of security context flag is set to "mapped security context" in the ngKSI IE included in the SECURITY MODE COMMAND message).

The AMF shall send the SECURITY MODE COMMAND message unciphered, but shall integrity protect the message with the 5G NAS integrity key based on KAMF or mapped K'AMF indicated by the ngKSI included in the message. The AMF shall set the security header type of the message to "integrity protected with new 5G NAS security context".

The AMF shall create a locally generated KAMF and send the SECURITY MODE COMMAND message including an ngKSI value in the ngKSI IE set to "000" and 5G-IA0 and 5G-EA0 as the selected NAS security algorithms only when the security mode control procedure is initiated:

a)	during an initial registration procedure for emergency services if no valid 5G NAS security context is available;

b)	during a registration procedure for mobility and periodic registration update for a UE that has an emergency PDU session if no valid 5G NAS security context is available;
````


- Reranked 5: `ts-23.501-r18-v18.12.0-6.2.1-s1-c0001`
````text
The Access and Mobility Management function (AMF) includes the following functionality. Some or all of the AMF functionalities may be supported in a single instance of an AMF:

-	Termination of RAN CP interface (N2).

-	Termination of NAS (N1), NAS ciphering and integrity protection.

-	Registration management.

-	Connection management.

-	Reachability management.

-	Mobility Management.

-	Lawful intercept (for AMF events and interface to LI System).

-	Provide transport for SM messages between UE and SMF.

-	Transparent proxy for routing SM messages.

-	Access Authentication.

-	Access Authorization.

-	Provide transport for SMS messages between UE and SMSF.

-	Security Anchor Functionality (SEAF) as specified in TS 33.501 [29].

-	Location Services management for regulatory services.

-	Provide transport for Location Services messages between UE and LMF as well as between RAN and LMF.

-	EPS Bearer ID allocation for interworking with EPS.

-	UE mobility event notification.

-	S-NSSAIs per TA mapping notification.

-	Support for Control Plane CIoT 5GS Optimisation.

-	Support for User Plane CIoT 5GS Optimisation.

-	Support for restriction of use of Enhanced Coverage.

-	Provisioning of external parameters (Expected UE Behaviour parameters or Network Configuration parameters).

-	Support for Network Slice-Specific Authentication and Authorization.

-	Support for charging.

-	Controlling the 5G access stratum-based time distribution based on UE's subscription data.

-	Controlling the gNB's time synchronization status reporting and subscription.
````


### Exact context sent to Groq


````text
{"question": "Which NAS protections and security anchor functionality does the architecture assign to the AMF, and which mandatory SECURITY MODE COMMAND field carries the chosen algorithms?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "5.4.2.2", "section_title": "NAS security mode control initiation by the network", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.2.2-s1-c0004", "text": "context of the source system; or\n\nb)\tset the ngKSI value to \"000\" in the ngKSI IE if the AMF sets 5G-IA0 and 5G-EA0 as the selected NAS security algorithms for a UE that has an emergency PDU session.\n\nUpon receipt of a REGISTRATION REQUEST message, if the AMF has the valid current 5G NAS security context indicated by the UE, the AMF supports N26 interface and the UE set the S1 mode bit to \"S1 mode supported\" in the 5GMM capability IE of the REGISTRATION REQUEST message and the UE is not registered for disaster roaming services, the AMF shall check whether the selected EPS NAS security algorithms was successfully provided to the UE. If not, the AMF shall initiate the NAS security mode control procedure by sending a SECURITY MODE COMMAND message with the Selected EPS NAS security algorithms IE to the UE.\n\nWhile having a current mapped 5G NAS security context with the UE, if the AMF needs to take the native 5G NAS security context into use, the AMF shall include the ngKSI that indicates the native 5G NAS security context in the SECURITY MODE COMMAND message.\n\nThe AMF shall include the replayed security capabilities of the UE (including the security capabilities with regard to NAS, RRC and UP (user plane) ciphering as well as NAS and RRC integrity, and other possible target network security capabilities, i.e. E-UTRAN if the UE included them in the message to network), the selected 5GS ciphering and integrity algorithms and the ngKSI."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "5.4.2.2", "section_title": "NAS security mode control initiation by the network", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.2.2-s1-c0008", "text": "(see clause 5.4.2.3);\n\nin the SECURITY MODE COMPLETE message as described in 3GPP TS 33.501 [24].\n\nAdditionally, the AMF may request the UE to include its IMEISV in the SECURITY MODE COMPLETE message.\n\nIf the AMF supports N26 interface and the UE set the S1 mode bit to \"S1 mode supported\" in the 5GMM capability IE of the REGISTRATION REQUEST message and the AMF needs to provide the selected EPS NAS security algorithms to the UE, the AMF shall select ciphering and integrity algorithms to be used in the EPS and indicate them to the UE via the Selected EPS NAS security algorithms IE in the SECURITY MODE COMMAND message.\n\nNOTE 3:\tThe AS and NAS security capabilities are the same, i.e. if the UE supports one algorithm for NAS, the same algorithm is also supported for AS.\n\nIf the AMF performs horizontal key derivation e.g. during the mobility and periodic registration update or when the UE is already registered in the PLMN with another access type as described in 3GPP TS 33.501 [24], the AMF shall include horizontal derivation parameter in the SECURITY MODE COMMAND message.\n\nIf the security mode control procedure is initiated after successful EAP based primary authentication and key agreement procedure and the security mode control procedure intends to bring into use the partial native 5G NAS security context created by the EAP based primary authentication and key agreement procedure, the AMF shall set the EAP message IE of the SECURITY MODE COMMAND message to an EAP-success message to be sent to the UE. If the SECURITY MODE COMMAND message is provided to a 5G-RG that is acting on behalf of an AUN3 device and the EAP message IE is set to an EAP-success message, the AMF shall include the AUN3 device security key IE in the SECURITY MODE COMMAND message with its value set to:"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "5.4.2.2", "section_title": "NAS security mode control initiation by the network", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.2.2-s1-c0005", "text": "integrity, and other possible target network security capabilities, i.e. E-UTRAN if the UE included them in the message to network), the selected 5GS ciphering and integrity algorithms and the ngKSI.\n\nIf a UE is already registered over one access to a PLMN and the AMF decides to skip primary authentication and key agreement procedure when the UE attempts to register over the other access to the same PLMN, the AMF shall take into use the UE's current 5G NAS security context over the other access that the UE is registering. In this case, SECURITY MODE COMMAND message is not sent to the UE.\n\nIf the UE is registered to the same AMF and the same PLMN over both 3GPP access and non-3GPP access, and the UE is in 5GMM-CONNECTED mode over both the 3GPP and non-3GPP accesses, then at any time the primary authentication and key agreement procedure has successfully completed over:\n\na)\tthe 3GPP access, the AMF includes the ngKSI in the SECURITY MODE COMMAND message over the 3GPP access. When the AMF sends the SECURITY MODE COMMAND message to UE over the non-3GPP access to take into use the new 5G NAS security context, the AMF shall include the same ngKSI in the SECURITY MODE COMMAND message to identify the new 5G NAS security context; or\n\nb)\tthe non-3GPP access, the AMF includes the ngKSI in the SECURITY MODE COMMAND message over the non-3GPP access. When the AMF sends the SECURITY MODE COMMAND message to UE over the 3GPP access to take into use the new 5G NAS security context, the AMF shall include the same ngKSI in the SECURITY MODE COMMAND message to identify the new 5G NAS security context."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S4", "section_number": "5.4.2.2", "section_title": "NAS security mode control initiation by the network", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.2.2-s1-c0001", "text": "The AMF initiates the NAS security mode control procedure by sending a SECURITY MODE COMMAND message to the UE and starting timer T3560 (see example in figure 5.4.2.2).\n\nThe AMF shall reset the downlink NAS COUNT counter and use it to integrity protect the initial SECURITY MODE COMMAND message if the security mode control procedure is initiated:\n\na)\tto take into use the security context created after a successful execution of the 5G AKA based primary authentication and key agreement procedure or the EAP based primary authentication and key agreement procedure; or\n\nb)\tupon receipt of REGISTRATION REQUEST message, if the AMF needs to create a mapped 5G NAS security context (i.e. the type of security context flag is set to \"mapped security context\" in the ngKSI IE included in the SECURITY MODE COMMAND message).\n\nThe AMF shall send the SECURITY MODE COMMAND message unciphered, but shall integrity protect the message with the 5G NAS integrity key based on KAMF or mapped K'AMF indicated by the ngKSI included in the message. The AMF shall set the security header type of the message to \"integrity protected with new 5G NAS security context\".\n\nThe AMF shall create a locally generated KAMF and send the SECURITY MODE COMMAND message including an ngKSI value in the ngKSI IE set to \"000\" and 5G-IA0 and 5G-EA0 as the selected NAS security algorithms only when the security mode control procedure is initiated:\n\na)\tduring an initial registration procedure for emergency services if no valid 5G NAS security context is available;\n\nb)\tduring a registration procedure for mobility and periodic registration update for a UE that has an emergency PDU session if no valid 5G NAS security context is available;"}]}
````


### Generated citations and resolved passages

- `[S4]` TS 24.501 V18.14.0 §5.4.2.2 NAS security mode control initiation by the network (`ts-24.501-r18-v18.14.0-5.4.2.2-s1-c0001`)
````text
The AMF initiates the NAS security mode control procedure by sending a SECURITY MODE COMMAND message to the UE and starting timer T3560 (see example in figure 5.4.2.2).

The AMF shall reset the downlink NAS COUNT counter and use it to integrity protect the initial SECURITY MODE COMMAND message if the security mode control procedure is initiated:

a)	to take into use the security context created after a successful execution of the 5G AKA based primary authentication and key agreement procedure or the EAP based primary authentication and key agreement procedure; or

b)	upon receipt of REGISTRATION REQUEST message, if the AMF needs to create a mapped 5G NAS security context (i.e. the type of security context flag is set to "mapped security context" in the ngKSI IE included in the SECURITY MODE COMMAND message).

The AMF shall send the SECURITY MODE COMMAND message unciphered, but shall integrity protect the message with the 5G NAS integrity key based on KAMF or mapped K'AMF indicated by the ngKSI included in the message. The AMF shall set the security header type of the message to "integrity protected with new 5G NAS security context".

The AMF shall create a locally generated KAMF and send the SECURITY MODE COMMAND message including an ngKSI value in the ngKSI IE set to "000" and 5G-IA0 and 5G-EA0 as the selected NAS security algorithms only when the security mode control procedure is initiated:

a)	during an initial registration procedure for emergency services if no valid 5G NAS security context is available;

b)	during a registration procedure for mobility and periodic registration update for a UE that has an emergency PDU session if no valid 5G NAS security context is available;
````


- `[S1]` TS 24.501 V18.14.0 §5.4.2.2 NAS security mode control initiation by the network (`ts-24.501-r18-v18.14.0-5.4.2.2-s1-c0004`)
````text
context of the source system; or

b)	set the ngKSI value to "000" in the ngKSI IE if the AMF sets 5G-IA0 and 5G-EA0 as the selected NAS security algorithms for a UE that has an emergency PDU session.

Upon receipt of a REGISTRATION REQUEST message, if the AMF has the valid current 5G NAS security context indicated by the UE, the AMF supports N26 interface and the UE set the S1 mode bit to "S1 mode supported" in the 5GMM capability IE of the REGISTRATION REQUEST message and the UE is not registered for disaster roaming services, the AMF shall check whether the selected EPS NAS security algorithms was successfully provided to the UE. If not, the AMF shall initiate the NAS security mode control procedure by sending a SECURITY MODE COMMAND message with the Selected EPS NAS security algorithms IE to the UE.

While having a current mapped 5G NAS security context with the UE, if the AMF needs to take the native 5G NAS security context into use, the AMF shall include the ngKSI that indicates the native 5G NAS security context in the SECURITY MODE COMMAND message.

The AMF shall include the replayed security capabilities of the UE (including the security capabilities with regard to NAS, RRC and UP (user plane) ciphering as well as NAS and RRC integrity, and other possible target network security capabilities, i.e. E-UTRAN if the UE included them in the message to network), the selected 5GS ciphering and integrity algorithms and the ngKSI.
````


- `[S2]` TS 24.501 V18.14.0 §5.4.2.2 NAS security mode control initiation by the network (`ts-24.501-r18-v18.14.0-5.4.2.2-s1-c0008`)
````text
(see clause 5.4.2.3);

in the SECURITY MODE COMPLETE message as described in 3GPP TS 33.501 [24].

Additionally, the AMF may request the UE to include its IMEISV in the SECURITY MODE COMPLETE message.

If the AMF supports N26 interface and the UE set the S1 mode bit to "S1 mode supported" in the 5GMM capability IE of the REGISTRATION REQUEST message and the AMF needs to provide the selected EPS NAS security algorithms to the UE, the AMF shall select ciphering and integrity algorithms to be used in the EPS and indicate them to the UE via the Selected EPS NAS security algorithms IE in the SECURITY MODE COMMAND message.

NOTE 3:	The AS and NAS security capabilities are the same, i.e. if the UE supports one algorithm for NAS, the same algorithm is also supported for AS.

If the AMF performs horizontal key derivation e.g. during the mobility and periodic registration update or when the UE is already registered in the PLMN with another access type as described in 3GPP TS 33.501 [24], the AMF shall include horizontal derivation parameter in the SECURITY MODE COMMAND message.

If the security mode control procedure is initiated after successful EAP based primary authentication and key agreement procedure and the security mode control procedure intends to bring into use the partial native 5G NAS security context created by the EAP based primary authentication and key agreement procedure, the AMF shall set the EAP message IE of the SECURITY MODE COMMAND message to an EAP-success message to be sent to the UE. If the SECURITY MODE COMMAND message is provided to a 5G-RG that is acting on behalf of an AUN3 device and the EAP message IE is set to an EAP-success message, the AMF shall include the AUN3 device security key IE in the SECURITY MODE COMMAND message with its value set to:
````


### Reviewer fields

-   Correctness (0--2): **1** --- The answer describes relevant AMF
    security-mode behavior, but gives the wrong IE for the generic
    selected NAS algorithms: it names Selected EPS NAS security
    algorithms instead of Selected NAS security algorithms.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- The AMF initiates NAS security mode
        control, resets downlink NAS COUNT and integrity-protects the
        initial SECURITY MODE COMMAND using the 5G NAS integrity key
        based on KAMF or mapped K'AMF.
    -   C2 \[supported\] --- The AMF includes replayed UE security
        capabilities, selected 5GS ciphering/integrity algorithms and
        ngKSI.
    -   C3 \[partially supported\] --- The security-anchor wording is a
        reasonable inference from the key/security-context behavior, but
        the retrieved passages do not explicitly establish the
        architecture's SEAF functionality.
    -   C4 \[unsupported for the asked generic field\] --- The answer
        substitutes the Selected EPS NAS security algorithms IE, which
        the cited passage describes only for a conditional N26/S1
        interworking case.
-   Fully supported claims / total claims: **2/4 fully supported; 1/4
    partially supported; 1/4 unsupported**.
-   Citation review (claim, citation, label, evidence):
    -   \[S4\] \[supported for NAS security-mode initiation/integrity
        protection; partial for the SEAF conclusion\] --- §5.4.2.2
        supports the command, COUNT reset and integrity protection, but
        does not explicitly state the architecture-level SEAF role.
    -   \[S1\] \[partially supported\] --- It supports selected 5GS
        algorithms and ngKSI, but not the answer's generic Selected EPS
        field claim.
    -   \[S2\] \[partially supported\] --- It supports Selected EPS NAS
        security algorithms only under the stated N26/S1-mode condition;
        that is not the generic field requested.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: The Selected EPS
    NAS security algorithms IE is the wrong field for the generic
    question; explicit SEAF support is also not established by the
    retrieved passages.
-   Reviewer comments: Keep the well-grounded NAS security-mode
    description, but use the mandatory Selected NAS security algorithms
    IE and retrieve the TS 23.501 AMF description for the SEAF point.

## C03 — What coverage must the serving AMF ensure for the Allowed NSSAI across the assigned Registration Area, and which optional field and IEI in REGISTRATION ACCEPT carry that information?

Category: `transversal`

### Reference answer

The AMF must choose a Registration Area where every S-NSSAI of its Allowed NSSAI is available in every Tracking Area. REGISTRATION ACCEPT can carry it in the optional Allowed NSSAI IE, with IEI 0x15.

### Expected answer points

- All S-NSSAIs in the Allowed NSSAI must be available in all TAs of the assigned Registration Area. (`ts-23.501-r18-v18.12.0-5.15.5.2.1-s1-c0015`)
- REGISTRATION ACCEPT lists the optional Allowed NSSAI IE with IEI 0x15. (`ts-24.501-r18-v18.14.0-8.2.7.1-s1-c0002`)

### Expected citations

- TS 23.501 V18.12.0 §5.15.5.2.1 Registration to a set of Network Slices (`ts-23.501-r18-v18.12.0-5.15.5.2.1-s1-c0015`)
- TS 24.501 V18.14.0 §8.2.7.1 Message definition (`ts-24.501-r18-v18.14.0-8.2.7.1-s1-c0002`)

### Actual generated answer


````text
The serving AMF shall ensure that the Allowed NSSAI is covered for the whole Registration Area (i.e. the AMF must provide coverage of the NS‑AoS for the S‑NSSAI(s) included in the Allowed NSSAI) [S4]. The information about that coverage can be conveyed in the optional NSAG Information IE, which is carried in the REGISTRATION ACCEPT message using its specific IEI [S1].
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `C03`.

- Reranked 1: `ts-24.501-r18-v18.14.0-5.5.1.2.4-s1-c0039`
````text
and if the NSAG information IE is included in the REGISTRATION ACCEPT message, the AMF shall start timer T3550 and enter state 5GMM-COMMON-PROCEDURE-INITIATED as described in clause 5.1.3.2.3.3.

NOTE 14A:	How the AMF selects NSAG entries to be included in the NSAG information IE is implementation specific, e.g. take the NSAG priority and the current registration area into account.

NOTE 14B:	If the NSAG for the PLMN and its equivalent PLMN(s) have different associations with S-NSSAIs, then the AMF includes a TAI list for the NSAG entry in the NSAG information IE.

If the UE receives the NSAG information IE in the REGISTRATION ACCEPT message, the UE shall store the NSAG information as specified in clause 4.6.2.2.

If the UE supports network slice replacement and the AMF determines to provide the mapping information between the S-NSSAI to be replaced and the alternative S-NSSAI to the UE, then the AMF shall include the Alternative NSSAI IE, the Allowed NSSAI IE or the Partially allowed NSSAI IE including the alternative S-NSSAI, if not included in the current allowed NSSAI or the current partially allowed NSSAI, and the Configured NSSAI IE including the alternative S-NSSAI, if not included in the current configured NSSAI, in the REGISTRATION ACCEPT message. If the AMF determines that the replaced S-NSSAI is available, then the AMF shall provide the updated alternative NSSAI excluding the replaced S-NSSAI and the corresponding alternative S-NSSAI in the Alternative NSSAI IE in the REGISTRATION ACCEPT message. If the AMF determines that all the replaced S-NSSAI(s) are available, then the AMF shall provide the Alternative NSSAI IE with Length of Alternative NSSAI contents set to 0 in the REGISTRATION ACCEPT message. In addition, the AMF shall start timer T3550 and enter
````


- Reranked 2: `ts-24.501-r18-v18.14.0-5.5.1.2.4-s1-c0040`
````text
then the AMF shall provide the Alternative NSSAI IE with Length of Alternative NSSAI contents set to 0 in the REGISTRATION ACCEPT message. In addition, the AMF shall start timer T3550 and enter state 5GMM-COMMON-PROCEDURE-INITIATED as described in clause 5.1.3.2.3.3. If the AMF determines that the replaced S-NSSAI is not supported due to the UE moving outside of NS-AoS of the S-NSSAI while the alternative S-NSSAI is available, then the AMF shall provide the updated allowed NSSAI and partially allowed NSSAI, if available, excluding the replaced S-NSSAI, if included, in the allowed NSSAI or partially allowed NSSAI in the REGISTRATION ACCEPT message.

If the UE receives the Alternative NSSAI IE in the REGISTRATION ACCEPT message, the UE shall store the alternative NSSAI as specified in clause 4.6.2.2.

If the UE has indicated the support for partial network slice and the AMF determines one or more S-NSSAI(s) in the requested NSSAI are to be included in the partially allowed NSSAI as specified in clause 4.6.2.11, the AMF shall include the Partially allowed NSSAI IE in the Registration accept type 6 IE container IE of the REGISTRATION ACCEPT message.

If the UE receives the Partially allowed NSSAI IE in the Registration accept type 6 IE container IE of the REGISTRATION ACCEPT message, the UE shall store the partially allowed NSSAI as specified in clause 4.6.2.2.

If the UE requests ciphering keys for ciphered broadcast assistance data in the REGISTRATION REQUEST message and the AMF has valid ciphering key data applicable to the UE's subscription and current tracking area, then the AMF shall include the ciphering key data in the Ciphering key data IE of the REGISTRATION ACCEPT message.
````


- Reranked 3: `ts-24.501-r18-v18.14.0-5.5.1.2.4-s1-c0009`
````text
on the network determined unavailability period duration, a network determined start of the unavailability period or a discontinuous coverage maximum time offset value or any combination of them.

The AMF shall include the LADN information which consists of the determined LADN DNNs for the UE and LADN service area(s) available in the current registration area in the LADN information IE of the REGISTRATION ACCEPT message.

If the UE has set the LADN-DS bit to "LADN per DNN and S-NSSAI supported" in the 5GMM capability IE of the REGISTRATION REQUEST message and the extended LADN information is available for the UE, the AMF shall include the extended LADN information which consists of the determined LADN DNNs for the UE, the S-NSSAIs associated with the determined LADN DNNs for the UE and in the allowed NSSAI or partially allowed NSSAI, and LADN service area(s) available in the current registration area in the Extended LADN information IE in the Registration accept type 6 IE container IE of the REGISTRATION ACCEPT message.

NOTE 5A0:	The AMF allocates the LADN service area and the TAI list associated with the S-NSSAI in the partially allowed NSSAI independently, if applicable.

If:

a)	the UE does not support LADN per DNN and S-NSSAI;

b)	the UE is subscribed to the LADN DNN for a single S-NSSAI only; and

c)	the AMF has the extended LADN information but no LADN information;

the AMF may decide to provide the LADN service area for that LADN DNN of the extended LADN information as the LADN information and include the LADN information in the LADN information IE of the REGISTRATION ACCEPT message.
````


- Reranked 4: `ts-24.501-r18-v18.14.0-4.6.2.10-s1-c0001`
````text
An operator can choose to let the NS-AoS of an S-NSSAI not match the existing tracking area boundaries (see clause 5.15.18 of 3GPP TS 23.501 [8]). In order to support this deployment option, the operator has to ensure that an AMF covering the NS-AoS operates as described below.

The support for S-NSSAI location validity information by the UE and the network, respectively, is optional. If a UE supports S-NSSAI location validity information, the UE indicates that it supports S-NSSAI location validity information during the registration procedure (see clause 5.5.1). The AMF can provide a UE which has indicated that it supports S-NSSAI location validity information with S-NSSAI location validity information (see clauses 5.4.4 and 5.5.1). The S-NSSAI location validity information consists of, for each of the applicable S-NSSAI(s) in the configured NSSAI:

a)	an S-NSSAI; and

b)	a list of cell identities of TA(s) belonging to the registration area where the related S-NSSAI(s) is available in some cells but not all cells of one or more TAs, which represents the NS-AoS of the S-NSSAI.

The UE shall consider itself to be inside the NS-AoS if the cell identity of the current serving cell matches any of the identities in the S-NSSAI location validity information. Otherwise, the UE shall consider itself to be outside the NS-AoS of an S-NSSAI.

NOTE 1:	The cell identity of the current serving cell is received from the lower layers.
````


- Reranked 5: `ts-24.501-r18-v18.14.0-5.5.1.2.4-s1-c0028`
````text
allowed NSSAI, the rejected NSSAI (if Extended rejected NSSAI IE is used) , the partially rejected NSSAI, the pending NSSAI or NSSRG information when included in the REGISTRATION ACCEPT message.

The AMF shall include the allowed NSSAI for the current PLMN or SNPN and shall include the mapped S-NSSAI(s) for the allowed NSSAI contained in the requested NSSAI from the UE if available, in the REGISTRATION ACCEPT message if the UE included the requested NSSAI in the REGISTRATION REQUEST message and the AMF allows one or more S-NSSAIs in the requested NSSAI. Additionally, if the AMF allows one or more subscribed S-NSSAIs for the UE, the AMF may include the allowed subscribed S-NSSAI(s) in the allowed NSSAI in the REGISTRATION ACCEPT message.

The AMF may also include rejected NSSAI in the REGISTRATION ACCEPT message if the initial registration request is not for onboarding services in SNPN. If the UE has set the ER-NSSAI bit to "Extended rejected NSSAI supported" in the 5GMM capability IE of the REGISTRATION REQUEST message, the rejected NSSAI shall be included in the Extended rejected NSSAI IE in the REGISTRATION ACCEPT message; otherwise the rejected NSSAI shall be included in the Rejected NSSAI IE in the REGISTRATION ACCEPT message. If the initial registration request is for onboarding services in SNPN, the AMF shall not include rejected NSSAI in the REGISTRATION ACCEPT message.

If the UE has indicated the support for partial network slice and the AMF determines one or more S-NSSAI(s) in the requested NSSAI are to be included in the partially rejected NSSAI as specified in clause 4.6.2.11, the AMF shall include the Partially rejected NSSAI IE in the Registration accept type 6 IE container IE of the REGISTRATION ACCEPT message.
````


### Exact context sent to Groq


````text
{"question": "What coverage must the serving AMF ensure for the Allowed NSSAI across the assigned Registration Area, and which optional field and IEI in REGISTRATION ACCEPT carry that information?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "5.5.1.2.4", "section_title": "Initial registration accepted by the network", "chunk_id": "ts-24.501-r18-v18.14.0-5.5.1.2.4-s1-c0039", "text": "and if the NSAG information IE is included in the REGISTRATION ACCEPT message, the AMF shall start timer T3550 and enter state 5GMM-COMMON-PROCEDURE-INITIATED as described in clause 5.1.3.2.3.3.\n\nNOTE 14A:\tHow the AMF selects NSAG entries to be included in the NSAG information IE is implementation specific, e.g. take the NSAG priority and the current registration area into account.\n\nNOTE 14B:\tIf the NSAG for the PLMN and its equivalent PLMN(s) have different associations with S-NSSAIs, then the AMF includes a TAI list for the NSAG entry in the NSAG information IE.\n\nIf the UE receives the NSAG information IE in the REGISTRATION ACCEPT message, the UE shall store the NSAG information as specified in clause 4.6.2.2.\n\nIf the UE supports network slice replacement and the AMF determines to provide the mapping information between the S-NSSAI to be replaced and the alternative S-NSSAI to the UE, then the AMF shall include the Alternative NSSAI IE, the Allowed NSSAI IE or the Partially allowed NSSAI IE including the alternative S-NSSAI, if not included in the current allowed NSSAI or the current partially allowed NSSAI, and the Configured NSSAI IE including the alternative S-NSSAI, if not included in the current configured NSSAI, in the REGISTRATION ACCEPT message. If the AMF determines that the replaced S-NSSAI is available, then the AMF shall provide the updated alternative NSSAI excluding the replaced S-NSSAI and the corresponding alternative S-NSSAI in the Alternative NSSAI IE in the REGISTRATION ACCEPT message. If the AMF determines that all the replaced S-NSSAI(s) are available, then the AMF shall provide the Alternative NSSAI IE with Length of Alternative NSSAI contents set to 0 in the REGISTRATION ACCEPT message. In addition, the AMF shall start timer T3550 and enter"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "5.5.1.2.4", "section_title": "Initial registration accepted by the network", "chunk_id": "ts-24.501-r18-v18.14.0-5.5.1.2.4-s1-c0040", "text": "then the AMF shall provide the Alternative NSSAI IE with Length of Alternative NSSAI contents set to 0 in the REGISTRATION ACCEPT message. In addition, the AMF shall start timer T3550 and enter state 5GMM-COMMON-PROCEDURE-INITIATED as described in clause 5.1.3.2.3.3. If the AMF determines that the replaced S-NSSAI is not supported due to the UE moving outside of NS-AoS of the S-NSSAI while the alternative S-NSSAI is available, then the AMF shall provide the updated allowed NSSAI and partially allowed NSSAI, if available, excluding the replaced S-NSSAI, if included, in the allowed NSSAI or partially allowed NSSAI in the REGISTRATION ACCEPT message.\n\nIf the UE receives the Alternative NSSAI IE in the REGISTRATION ACCEPT message, the UE shall store the alternative NSSAI as specified in clause 4.6.2.2.\n\nIf the UE has indicated the support for partial network slice and the AMF determines one or more S-NSSAI(s) in the requested NSSAI are to be included in the partially allowed NSSAI as specified in clause 4.6.2.11, the AMF shall include the Partially allowed NSSAI IE in the Registration accept type 6 IE container IE of the REGISTRATION ACCEPT message.\n\nIf the UE receives the Partially allowed NSSAI IE in the Registration accept type 6 IE container IE of the REGISTRATION ACCEPT message, the UE shall store the partially allowed NSSAI as specified in clause 4.6.2.2.\n\nIf the UE requests ciphering keys for ciphered broadcast assistance data in the REGISTRATION REQUEST message and the AMF has valid ciphering key data applicable to the UE's subscription and current tracking area, then the AMF shall include the ciphering key data in the Ciphering key data IE of the REGISTRATION ACCEPT message."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "5.5.1.2.4", "section_title": "Initial registration accepted by the network", "chunk_id": "ts-24.501-r18-v18.14.0-5.5.1.2.4-s1-c0009", "text": "on the network determined unavailability period duration, a network determined start of the unavailability period or a discontinuous coverage maximum time offset value or any combination of them.\n\nThe AMF shall include the LADN information which consists of the determined LADN DNNs for the UE and LADN service area(s) available in the current registration area in the LADN information IE of the REGISTRATION ACCEPT message.\n\nIf the UE has set the LADN-DS bit to \"LADN per DNN and S-NSSAI supported\" in the 5GMM capability IE of the REGISTRATION REQUEST message and the extended LADN information is available for the UE, the AMF shall include the extended LADN information which consists of the determined LADN DNNs for the UE, the S-NSSAIs associated with the determined LADN DNNs for the UE and in the allowed NSSAI or partially allowed NSSAI, and LADN service area(s) available in the current registration area in the Extended LADN information IE in the Registration accept type 6 IE container IE of the REGISTRATION ACCEPT message.\n\nNOTE 5A0:\tThe AMF allocates the LADN service area and the TAI list associated with the S-NSSAI in the partially allowed NSSAI independently, if applicable.\n\nIf:\n\na)\tthe UE does not support LADN per DNN and S-NSSAI;\n\nb)\tthe UE is subscribed to the LADN DNN for a single S-NSSAI only; and\n\nc)\tthe AMF has the extended LADN information but no LADN information;\n\nthe AMF may decide to provide the LADN service area for that LADN DNN of the extended LADN information as the LADN information and include the LADN information in the LADN information IE of the REGISTRATION ACCEPT message."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S4", "section_number": "4.6.2.10", "section_title": "Mobility management aspects of handling network slices with NS-AoS not matching deployed tracking areas", "chunk_id": "ts-24.501-r18-v18.14.0-4.6.2.10-s1-c0001", "text": "An operator can choose to let the NS-AoS of an S-NSSAI not match the existing tracking area boundaries (see clause 5.15.18 of 3GPP TS 23.501 [8]). In order to support this deployment option, the operator has to ensure that an AMF covering the NS-AoS operates as described below.\n\nThe support for S-NSSAI location validity information by the UE and the network, respectively, is optional. If a UE supports S-NSSAI location validity information, the UE indicates that it supports S-NSSAI location validity information during the registration procedure (see clause 5.5.1). The AMF can provide a UE which has indicated that it supports S-NSSAI location validity information with S-NSSAI location validity information (see clauses 5.4.4 and 5.5.1). The S-NSSAI location validity information consists of, for each of the applicable S-NSSAI(s) in the configured NSSAI:\n\na)\tan S-NSSAI; and\n\nb)\ta list of cell identities of TA(s) belonging to the registration area where the related S-NSSAI(s) is available in some cells but not all cells of one or more TAs, which represents the NS-AoS of the S-NSSAI.\n\nThe UE shall consider itself to be inside the NS-AoS if the cell identity of the current serving cell matches any of the identities in the S-NSSAI location validity information. Otherwise, the UE shall consider itself to be outside the NS-AoS of an S-NSSAI.\n\nNOTE 1:\tThe cell identity of the current serving cell is received from the lower layers."}]}
````


### Generated citations and resolved passages

- `[S4]` TS 24.501 V18.14.0 §4.6.2.10 Mobility management aspects of handling network slices with NS-AoS not matching deployed tracking areas (`ts-24.501-r18-v18.14.0-4.6.2.10-s1-c0001`)
````text
An operator can choose to let the NS-AoS of an S-NSSAI not match the existing tracking area boundaries (see clause 5.15.18 of 3GPP TS 23.501 [8]). In order to support this deployment option, the operator has to ensure that an AMF covering the NS-AoS operates as described below.

The support for S-NSSAI location validity information by the UE and the network, respectively, is optional. If a UE supports S-NSSAI location validity information, the UE indicates that it supports S-NSSAI location validity information during the registration procedure (see clause 5.5.1). The AMF can provide a UE which has indicated that it supports S-NSSAI location validity information with S-NSSAI location validity information (see clauses 5.4.4 and 5.5.1). The S-NSSAI location validity information consists of, for each of the applicable S-NSSAI(s) in the configured NSSAI:

a)	an S-NSSAI; and

b)	a list of cell identities of TA(s) belonging to the registration area where the related S-NSSAI(s) is available in some cells but not all cells of one or more TAs, which represents the NS-AoS of the S-NSSAI.

The UE shall consider itself to be inside the NS-AoS if the cell identity of the current serving cell matches any of the identities in the S-NSSAI location validity information. Otherwise, the UE shall consider itself to be outside the NS-AoS of an S-NSSAI.

NOTE 1:	The cell identity of the current serving cell is received from the lower layers.
````


- `[S1]` TS 24.501 V18.14.0 §5.5.1.2.4 Initial registration accepted by the network (`ts-24.501-r18-v18.14.0-5.5.1.2.4-s1-c0039`)
````text
and if the NSAG information IE is included in the REGISTRATION ACCEPT message, the AMF shall start timer T3550 and enter state 5GMM-COMMON-PROCEDURE-INITIATED as described in clause 5.1.3.2.3.3.

NOTE 14A:	How the AMF selects NSAG entries to be included in the NSAG information IE is implementation specific, e.g. take the NSAG priority and the current registration area into account.

NOTE 14B:	If the NSAG for the PLMN and its equivalent PLMN(s) have different associations with S-NSSAIs, then the AMF includes a TAI list for the NSAG entry in the NSAG information IE.

If the UE receives the NSAG information IE in the REGISTRATION ACCEPT message, the UE shall store the NSAG information as specified in clause 4.6.2.2.

If the UE supports network slice replacement and the AMF determines to provide the mapping information between the S-NSSAI to be replaced and the alternative S-NSSAI to the UE, then the AMF shall include the Alternative NSSAI IE, the Allowed NSSAI IE or the Partially allowed NSSAI IE including the alternative S-NSSAI, if not included in the current allowed NSSAI or the current partially allowed NSSAI, and the Configured NSSAI IE including the alternative S-NSSAI, if not included in the current configured NSSAI, in the REGISTRATION ACCEPT message. If the AMF determines that the replaced S-NSSAI is available, then the AMF shall provide the updated alternative NSSAI excluding the replaced S-NSSAI and the corresponding alternative S-NSSAI in the Alternative NSSAI IE in the REGISTRATION ACCEPT message. If the AMF determines that all the replaced S-NSSAI(s) are available, then the AMF shall provide the Alternative NSSAI IE with Length of Alternative NSSAI contents set to 0 in the REGISTRATION ACCEPT message. In addition, the AMF shall start timer T3550 and enter
````


### Reviewer fields

-   Correctness (0--2): **1** --- The answer gestures at coverage across
    the Registration Area, but confuses NS-AoS/NSAG information with the
    Allowed NSSAI IE and omits the expected IEI `0x15`.
-   Faithfulness (claim, label, evidence):
    -   C1 \[partially supported\] --- The cited text discusses AMF
        coverage of an S-NSSAI's NS-AoS, but does not state the expected
        rule that every S-NSSAI in the Allowed NSSAI must be available
        in every TA of the assigned Registration Area.
    -   C2 \[unsupported as an answer to this question\] --- The answer
        names NSAG Information IE, whereas the expected field is Allowed
        NSSAI IE; the answer also omits the IEI.
-   Fully supported claims / total claims: **0/2 fully supported; 1/2
    partially supported; 1/2 unsupported**.
-   Citation review (claim, citation, label, evidence):
    -   \[S4\] \[partially supported\] --- It supports the related
        NS-AoS concept, not the precise Allowed NSSAI/TA coverage rule.
    -   \[S1\] \[partially supported\] --- It confirms that NSAG
        Information IE can appear in REGISTRATION ACCEPT, but does not
        support using it as the field for the requested Allowed NSSAI
        information or provide IEI `0x15`.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: The NSAG IE is
    substituted for the Allowed NSSAI IE; the required IEI `0x15` is
    missing.
-   Reviewer comments: This is a cross-specification field-confusion
    error. Retrieve the architecture clause for the Registration Area
    rule and the REGISTRATION ACCEPT message-definition table for
    Allowed NSSAI IE/IEI.

## C04 — When a UE provides a DNN for PDU session establishment, which core function is informed whether the DNN matched an explicitly subscribed entry or a wildcard, and which optional UL NAS TRANSPORT IE and IEI carry the UE-provided name?

Category: `transversal`

### Reference answer

The SMF is informed of the explicit-versus-wildcard match. The DNN IE has IEI `0x25`.

### Expected answer points

- The SMF is informed whether the DNN matches an explicit subscription entry or a wildcard. (`ts-23.501-r18-v18.12.0-5.6.1-s1-c0009`)
- UL NAS TRANSPORT lists the optional DNN IE with IEI 0x25. (`ts-24.501-r18-v18.14.0-8.2.10.1-s1-c0002`)

### Expected citations

- TS 23.501 V18.12.0 §5.6.1 Overview (`ts-23.501-r18-v18.12.0-5.6.1-s1-c0009`)
- TS 24.501 V18.14.0 §8.2.10.1 Message definition (`ts-24.501-r18-v18.14.0-8.2.10.1-s1-c0002`)

### Actual generated answer


````text
The SMF is the core network function that is made aware of whether the DNN supplied by the UE matches an explicitly subscribed DNN or a wildcard DNN [S1]. The sources do not contain information about an optional UL NAS TRANSPORT Information Element (IE) or IEI that carries a UE‑provided name, so that part cannot be answered from the provided text.

The retrieved 3GPP evidence is insufficient to answer this question fully.
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `C04`.

- Reranked 1: `ts-23.501-r18-v18.12.0-5.6.1-s1-c0009`
````text
Subscription Information may include a wildcard DNN per subscribed S-NSSAI: when a wildcard DNN is associated with a subscribed S-NSSAI, the subscription allows, for this S-NSSAI, the UE to establish a PDU Session using any DNN value.

NOTE 7:	The SMF is made aware whether the DNN of a PDU Session being established corresponds to an explicitly subscribed DNN or corresponds to a wildcard DNN. Thus, the SMF can reject a PDU Session establishment if the DNN of the PDU Session is not part of explicitly subscribed DNN(s) and local policies in the SMF require UE to have a subscription to this DNN.

A UE may establish multiple PDU Sessions, to the same data network or to different data networks, via 3GPP and via and Non-3GPP access networks at the same time.

A UE may establish multiple PDU Sessions to the same Data Network and served by different UPF terminating N6.

A UE with multiple established PDU Sessions may be served by different SMF.

The SMF shall be registered and deregistered on a per PDU Session granularity in the UDM.

The user plane paths of different PDU Sessions (to the same or to different DNN) belonging to the same UE may be completely disjoint between the AN and the UPF interfacing with the DN.

When the service area of the SMF does not include the UE location and the AMF supports insertion of I-SMF, an I-SMF is inserted between the SMF and the AMF and handling of PDU Session(s) is described in clause 5.34.

NOTE 8:	For SSC modes 2 and 3 of a PDU session, the SMF can at any time initiate procedures as defined in clause 5.6.9.

NOTE 9:	User Plane resources for PDU Sessions of a UE, except for regulatory prioritized service like Emergency Services and MPS, can be deactivated by the SMF if the UE is only reachable for regulatory prioritized services.
````


- Reranked 2: `ts-24.501-r18-v18.14.0-5.4.5.2.2-s1-c0001`
````text
In the connected mode, the UE initiates the NAS transport procedure by sending the UL NAS TRANSPORT message to the AMF, as shown in figure 5.4.5.2.2.1.

In case a) in clause 5.4.5.2.1, the UE shall:

-	include the PDU session information (PDU session ID, old PDU session ID, S-NSSAI, mapped S-NSSAI (if available in roaming scenarios), DNN, request type, alternative S-NSSAI, MA PDU session information, non-3GPP access path switching indication), if available;

-	set the Payload container type IE to "N1 SM information"; and

-	set the Payload container IE to the 5GSM message.

The UE shall set the PDU session ID IE to the PDU session ID. If an old PDU session ID is to be included, the UE shall set the Old PDU session ID IE to the old PDU session ID.

If an alternative S-NSSAI is to be included, the UE shall set the Alternative S-NSSAI IE to the alternative S-NSSAI and shall set the S-NSSAI IE to the S-NSSAI to be replaced.

If an S-NSSAI is to be included, the UE shall set the S-NSSAI IE to the S-NSSAI selected for the PDU session from the allowed NSSAI for the current PLMN or SNPN, associated with the mapped S-NSSAI (if available in roaming scenarios).

If a DNN is to be included, the UE shall set the DNN IE to the DNN. 5GSM procedures specified in clause 6 describe conditions for inclusion of the S-NSSAI, mapped S-NSSAI (if available in roaming scenarios), and the DNN.

If a request type is to be included, the UE shall set the Request type IE to the request type. The request type is not provided along 5GSM messages other than the PDU SESSION ESTABLISHMENT REQUEST message and the PDU SESSION MODIFICATION REQUEST message.
````


- Reranked 3: `ts-23.501-r18-v18.12.0-5.6.1-s1-c0001`
````text
The 5GC supports a PDU Connectivity Service i.e. a service that provides exchange of PDUs between a UE and a data network identified by a DNN. The PDU Connectivity Service is supported via PDU Sessions that are established upon request from the UE.

The Subscription Information for each S-NSSAI may contain a Subscribed DNN list and one default DNN. When the UE does not provide a DNN in a NAS Message containing PDU Session Establishment Request for a given S-NSSAI, the serving AMF determines the DNN for the requested PDU Session by selecting the default DNN for this S-NSSAI if a default DNN is present in the UE's Subscription Information; otherwise the serving AMF selects a locally configured DNN for this S-NSSAI.

The expectation is that the URSP in the UE is always up to date using the procedure defined in clause 4.16.12.2 of TS 23.502 [3] and therefore the UE requested DNN will be up to date.

In order to cover cases that UE operates using local configuration, but also other cases where operator policies can be used in order to replace an "up to date" UE requested DNN with another DNN used only internally in the network, during UE Registration procedure the PCF may indicate, to the AMF, the operator policies to be used at PDU Session Establishment for DNN replacement of a UE requested DNN. PCF may indicate a policy for DNN replacement of UE requested DNNs not supported by the network and/or indicate a list of UE requested DNNs per S-NSSAI valid for the serving network, that are subject for replacement (details are described in TS 23.503 [45]).
````


- Reranked 4: `ts-23.501-r18-v18.12.0-5.32.2-s1-c0001`
````text
A Multi-Access PDU (MA PDU) Session is managed by using the session management functionality specified in clause 5.6, with the following additions and modifications:

-	When the UE wants to request a new MA PDU Session:

-	If the UE is registered to the same PLMN over 3GPP and non-3GPP accesses, then the UE shall send a PDU Session Establishment Request over any of the two accesses. The UE also provides Request Type as "MA PDU Request" in the UL NAS Transport message. The AMF informs the SMF that the UE is registered over both accesses and this triggers the establishment of user-plane resources on both accesses and two N3/N9 tunnels between PSA and the RAN/AN.

-	If the UE is registered to different PLMNs over 3GPP and non-3GPP accesses, then the UE shall send a PDU Session Establishment Request over one access. The UE also provides Request Type as "MA PDU Request" in the UL NAS Transport message. After this PDU Session is established with one N3/N9 tunnel between the PSA and (R)AN established, the UE shall send another PDU Session Establishment Request over the other access. The UE also provides the same PDU Session ID and Request Type as "MA PDU Request" in the UL NAS Transport message. Two N3/N9 tunnels and User-plane resources on both accesses are established.

-	If the UE is registered over one access only, then the UE shall send a PDU Session Establishment Request over this access. The UE also provides Request Type as "MA PDU Request" in the UL NAS Transport message. One N3/N9 tunnel between the PSA and (R)AN and User-plane resources on this access only are established. After the UE is registered over the second access, the UE shall establish user-plane resources on the second access.
````


- Reranked 5: `ts-24.501-r18-v18.14.0-5.4.5.2.3-s1-c0001`
````text
Upon reception of a UL NAS TRANSPORT message, if the Payload container type IE is set to:

a)	"N1 SM information", the AMF looks up a PDU session routing context for:

1)	the UE and the PDU session ID IE in case the Old PDU session ID IE is not included, and:

NOTE 1:	If the Old PDU session ID IE is not included in the UL NAS TRANSPORT message and the AMF has received a reallocation requested indication from the SMF, the AMF needs to ignore the reallocation requested indication.

i)	if the AMF has a PDU session routing context for the PDU session ID and the UE, and the Request type IE is either not included or is included but set to other value than "initial request", "existing PDU session", "initial emergency request", "existing emergency PDU session" or "MA PDU request", the AMF shall send the 5GSM message, and the PDU session ID IE towards the SMF identified by the SMF ID of the PDU session routing context;

ii)	if the AMF has a PDU session routing context for the PDU session ID and the UE, the PDU session routing context indicates that the PDU session is not an emergency PDU session, the Request type IE is included and is set to "existing PDU session" or "MA PDU request", and the S-NSSAI associated with the PDU session identified by the PDU session ID is allowed for the target access type, the AMF shall send the 5GSM message, the PDU session ID, the S-NSSAI, the mapped S-NSSAI (in roaming scenarios), the DNN (if received) and the request type towards the SMF identified by the SMF ID of the PDU session routing context;

iii)	if the AMF does not have a PDU session routing context for the PDU session ID and the UE, and the Request type IE is included and is set to "initial request" or "MA PDU request":
````


### Exact context sent to Groq


````text
{"question": "When a UE provides a DNN for PDU session establishment, which core function is informed whether the DNN matched an explicitly subscribed entry or a wildcard, and which optional UL NAS TRANSPORT IE and IEI carry the UE-provided name?", "sources": [{"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S1", "section_number": "5.6.1", "section_title": "Overview", "chunk_id": "ts-23.501-r18-v18.12.0-5.6.1-s1-c0009", "text": "Subscription Information may include a wildcard DNN per subscribed S-NSSAI: when a wildcard DNN is associated with a subscribed S-NSSAI, the subscription allows, for this S-NSSAI, the UE to establish a PDU Session using any DNN value.\n\nNOTE 7:\tThe SMF is made aware whether the DNN of a PDU Session being established corresponds to an explicitly subscribed DNN or corresponds to a wildcard DNN. Thus, the SMF can reject a PDU Session establishment if the DNN of the PDU Session is not part of explicitly subscribed DNN(s) and local policies in the SMF require UE to have a subscription to this DNN.\n\nA UE may establish multiple PDU Sessions, to the same data network or to different data networks, via 3GPP and via and Non-3GPP access networks at the same time.\n\nA UE may establish multiple PDU Sessions to the same Data Network and served by different UPF terminating N6.\n\nA UE with multiple established PDU Sessions may be served by different SMF.\n\nThe SMF shall be registered and deregistered on a per PDU Session granularity in the UDM.\n\nThe user plane paths of different PDU Sessions (to the same or to different DNN) belonging to the same UE may be completely disjoint between the AN and the UPF interfacing with the DN.\n\nWhen the service area of the SMF does not include the UE location and the AMF supports insertion of I-SMF, an I-SMF is inserted between the SMF and the AMF and handling of PDU Session(s) is described in clause 5.34.\n\nNOTE 8:\tFor SSC modes 2 and 3 of a PDU session, the SMF can at any time initiate procedures as defined in clause 5.6.9.\n\nNOTE 9:\tUser Plane resources for PDU Sessions of a UE, except for regulatory prioritized service like Emergency Services and MPS, can be deactivated by the SMF if the UE is only reachable for regulatory prioritized services."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "5.4.5.2.2", "section_title": "UE-initiated NAS transport procedure initiation", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.5.2.2-s1-c0001", "text": "In the connected mode, the UE initiates the NAS transport procedure by sending the UL NAS TRANSPORT message to the AMF, as shown in figure 5.4.5.2.2.1.\n\nIn case a) in clause 5.4.5.2.1, the UE shall:\n\n-\tinclude the PDU session information (PDU session ID, old PDU session ID, S-NSSAI, mapped S-NSSAI (if available in roaming scenarios), DNN, request type, alternative S-NSSAI, MA PDU session information, non-3GPP access path switching indication), if available;\n\n-\tset the Payload container type IE to \"N1 SM information\"; and\n\n-\tset the Payload container IE to the 5GSM message.\n\nThe UE shall set the PDU session ID IE to the PDU session ID. If an old PDU session ID is to be included, the UE shall set the Old PDU session ID IE to the old PDU session ID.\n\nIf an alternative S-NSSAI is to be included, the UE shall set the Alternative S-NSSAI IE to the alternative S-NSSAI and shall set the S-NSSAI IE to the S-NSSAI to be replaced.\n\nIf an S-NSSAI is to be included, the UE shall set the S-NSSAI IE to the S-NSSAI selected for the PDU session from the allowed NSSAI for the current PLMN or SNPN, associated with the mapped S-NSSAI (if available in roaming scenarios).\n\nIf a DNN is to be included, the UE shall set the DNN IE to the DNN. 5GSM procedures specified in clause 6 describe conditions for inclusion of the S-NSSAI, mapped S-NSSAI (if available in roaming scenarios), and the DNN.\n\nIf a request type is to be included, the UE shall set the Request type IE to the request type. The request type is not provided along 5GSM messages other than the PDU SESSION ESTABLISHMENT REQUEST message and the PDU SESSION MODIFICATION REQUEST message."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S3", "section_number": "5.6.1", "section_title": "Overview", "chunk_id": "ts-23.501-r18-v18.12.0-5.6.1-s1-c0001", "text": "The 5GC supports a PDU Connectivity Service i.e. a service that provides exchange of PDUs between a UE and a data network identified by a DNN. The PDU Connectivity Service is supported via PDU Sessions that are established upon request from the UE.\n\nThe Subscription Information for each S-NSSAI may contain a Subscribed DNN list and one default DNN. When the UE does not provide a DNN in a NAS Message containing PDU Session Establishment Request for a given S-NSSAI, the serving AMF determines the DNN for the requested PDU Session by selecting the default DNN for this S-NSSAI if a default DNN is present in the UE's Subscription Information; otherwise the serving AMF selects a locally configured DNN for this S-NSSAI.\n\nThe expectation is that the URSP in the UE is always up to date using the procedure defined in clause 4.16.12.2 of TS 23.502 [3] and therefore the UE requested DNN will be up to date.\n\nIn order to cover cases that UE operates using local configuration, but also other cases where operator policies can be used in order to replace an \"up to date\" UE requested DNN with another DNN used only internally in the network, during UE Registration procedure the PCF may indicate, to the AMF, the operator policies to be used at PDU Session Establishment for DNN replacement of a UE requested DNN. PCF may indicate a policy for DNN replacement of UE requested DNNs not supported by the network and/or indicate a list of UE requested DNNs per S-NSSAI valid for the serving network, that are subject for replacement (details are described in TS 23.503 [45])."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S4", "section_number": "5.32.2", "section_title": "Multi Access PDU Sessions", "chunk_id": "ts-23.501-r18-v18.12.0-5.32.2-s1-c0001", "text": "A Multi-Access PDU (MA PDU) Session is managed by using the session management functionality specified in clause 5.6, with the following additions and modifications:\n\n-\tWhen the UE wants to request a new MA PDU Session:\n\n-\tIf the UE is registered to the same PLMN over 3GPP and non-3GPP accesses, then the UE shall send a PDU Session Establishment Request over any of the two accesses. The UE also provides Request Type as \"MA PDU Request\" in the UL NAS Transport message. The AMF informs the SMF that the UE is registered over both accesses and this triggers the establishment of user-plane resources on both accesses and two N3/N9 tunnels between PSA and the RAN/AN.\n\n-\tIf the UE is registered to different PLMNs over 3GPP and non-3GPP accesses, then the UE shall send a PDU Session Establishment Request over one access. The UE also provides Request Type as \"MA PDU Request\" in the UL NAS Transport message. After this PDU Session is established with one N3/N9 tunnel between the PSA and (R)AN established, the UE shall send another PDU Session Establishment Request over the other access. The UE also provides the same PDU Session ID and Request Type as \"MA PDU Request\" in the UL NAS Transport message. Two N3/N9 tunnels and User-plane resources on both accesses are established.\n\n-\tIf the UE is registered over one access only, then the UE shall send a PDU Session Establishment Request over this access. The UE also provides Request Type as \"MA PDU Request\" in the UL NAS Transport message. One N3/N9 tunnel between the PSA and (R)AN and User-plane resources on this access only are established. After the UE is registered over the second access, the UE shall establish user-plane resources on the second access."}]}
````


### Generated citations and resolved passages

- `[S1]` TS 23.501 V18.12.0 §5.6.1 Overview (`ts-23.501-r18-v18.12.0-5.6.1-s1-c0009`)
````text
Subscription Information may include a wildcard DNN per subscribed S-NSSAI: when a wildcard DNN is associated with a subscribed S-NSSAI, the subscription allows, for this S-NSSAI, the UE to establish a PDU Session using any DNN value.

NOTE 7:	The SMF is made aware whether the DNN of a PDU Session being established corresponds to an explicitly subscribed DNN or corresponds to a wildcard DNN. Thus, the SMF can reject a PDU Session establishment if the DNN of the PDU Session is not part of explicitly subscribed DNN(s) and local policies in the SMF require UE to have a subscription to this DNN.

A UE may establish multiple PDU Sessions, to the same data network or to different data networks, via 3GPP and via and Non-3GPP access networks at the same time.

A UE may establish multiple PDU Sessions to the same Data Network and served by different UPF terminating N6.

A UE with multiple established PDU Sessions may be served by different SMF.

The SMF shall be registered and deregistered on a per PDU Session granularity in the UDM.

The user plane paths of different PDU Sessions (to the same or to different DNN) belonging to the same UE may be completely disjoint between the AN and the UPF interfacing with the DN.

When the service area of the SMF does not include the UE location and the AMF supports insertion of I-SMF, an I-SMF is inserted between the SMF and the AMF and handling of PDU Session(s) is described in clause 5.34.

NOTE 8:	For SSC modes 2 and 3 of a PDU session, the SMF can at any time initiate procedures as defined in clause 5.6.9.

NOTE 9:	User Plane resources for PDU Sessions of a UE, except for regulatory prioritized service like Emergency Services and MPS, can be deactivated by the SMF if the UE is only reachable for regulatory prioritized services.
````


### Reviewer fields

-   Correctness (0--2): **1** --- The SMF part is correct, but the
    answer fails to identify the DNN IE and its IEI.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- "The SMF is made aware whether the DNN ...
        corresponds to an explicitly subscribed DNN or ... a wildcard
        DNN."
    -   C2 \[unsupported\] --- The statement that the supplied sources
        contain no information about the optional UL NAS TRANSPORT IE is
        contradicted by the retrieved §5.4.5.2.2 passage, which says to
        include and set the DNN IE.
    -   C3 \[supported\] --- The retrieved passage identifies the DNN IE
        but does not provide its IEI; the missing IEI is a genuine gap
        in the supplied context.
-   Fully supported claims / total claims: **2/3 (67%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S1\] \[supported\] --- §5.6.1 Note 7 directly supports the
        SMF's awareness of explicit-versus-wildcard matching.
    -   No citation was returned for the IE/IEI discussion. The
        retrieved context's \[S2\] passage supports the DNN IE name and
        its inclusion in UL NAS TRANSPORT, but not the IEI value.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: The claim that no
    optional IE information was present is unsupported/incorrect; the
    DNN IE itself was present. The IEI remained unavailable in the
    retrieved context.
-   Reviewer comments: The model should have answered that the SMF is
    informed and that the UL NAS TRANSPORT message carries the DNN IE,
    then explicitly flagged only the missing IEI.

## C05 — In the NAS QoS rule layout, which octet contains Segregation and the QoS flow identifier (QFI), and how is traffic with the same QFI handled within a PDU session?

Category: `transversal`

### Reference answer

Both fields appear in octet `m+2` in the shown layout. Traffic with the same QFI in one PDU session receives the same forwarding treatment.

### Expected answer points

- The NAS QoS rule layout puts Segregation and QFI in octet m+2. (`ts-24.501-r18-v18.14.0-9.11.4.13-s1-c0004`)
- Traffic with the same QFI within one PDU session receives the same forwarding treatment. (`ts-23.501-r18-v18.12.0-5.7.1.1-s1-c0001`)

### Expected citations

- TS 23.501 V18.12.0 §5.7.1.1 QoS Flow (`ts-23.501-r18-v18.12.0-5.7.1.1-s1-c0001`)
- TS 24.501 V18.14.0 §9.11.4.13 QoS rules (`ts-24.501-r18-v18.14.0-9.11.4.13-s1-c0004`)

### Actual generated answer


````text
I could not find this information in the documents
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `C05`.

- Reranked 1: `ts-24.501-r18-v18.14.0-9.11.4.13-s1-c0010`
````text
Table 9.11.4.13.1: QoS rules information element
| QoS rule identifier (octet 4)\nThe QoS rule identifier field is used to identify the QoS rule.\nBits\n8 7 6 5 4 3 2 1\n0 0 0 0 0 0 0 0	no QoS rule identifier assigned\n0 0 0 0 0 0 0 1	QRI 1\nto\n1 1 1 1 1 1 1 1	QRI 255\nThe network shall not set the QRI value to 0.\nQoS rule precedence (octet m+1)\nThe QoS rule precedence field is used to specify the precedence of the QoS rule among all QoS rules (both the signalled QoS rules as described in clause 6.2.5.1.1.2 and the derived QoS rules as described in clause 6.2.5.1.1.3) associated with the PDU session of the QoS flow. This field includes the binary coded value of the QoS rule precedence in the range from 0 to 255 (decimal). The higher the value of the QoS rule precedence field, the lower the precedence of that QoS rule is. For the "delete existing QoS rule" operation, the QoS rule precedence value field shall not be included. For the "create new QoS rule" operation, the QoS rule precedence value field shall be included.\nThe value 80 (decimal) is reserved.\nSegregation bit (bit 7 of octet m+2) (see NOTE 1)\nIn the UE to network direction the segregation bit indicates whether the UE is requesting the network to bind service data flows described by the QoS rule to a dedicated QoS Flow and it is encoded as follows. In the network to UE direction this bit is spare.\nBit\n7\n0	Segregation not requested\n1	Segregation requested\nQoS flow identifier (QFI) (bits 6 to 1 of octet m+2) (see NOTE 1)\nThe QoS flow identifier (QFI) field contains the QoS flow identifier.\nBits\n6 5 4 3 2 1\n0 0 0 0 0 0	no QoS flow identifier assigned\n0 0 0 0 0 1	QFI 1\nto\n1 1 1 1 1 1	QFI 63\nThe network shall not set the QFI value to 0.\nFor the "delete existing QoS rule" operation, the QoS flow identifier value field shall not be included. For the "create new QoS rule" operation, the QoS flow identifier value field shall be included.\nDQR bit (bit 5 of octet 7)\nThe DQR bit indicates whether the QoS rule is the default QoS rule and it is encoded as follows:\nBit\n5\n0	the QoS rule is not the default QoS rule.\n1	the QoS rule is the default QoS rule.\nRule operation code (bits 8 to 6 of octet 7)\nBits\n8 7 6\n0 0 0	Reserved\n0 0 1	Create new QoS rule\n0 1 0	Delete existing QoS rule\n0 1 1	Modify existing QoS rule and add packet filters\n1 0 0	Modify existing QoS rule and replace all packet filters\n1 0 1	Modify existing QoS rule and delete packet filters\n1 1 0	Modify existing QoS rule without modifying packet filters\n1 1 1	Reserved\nNumber of packet filters (bits 4 to 1 of octet 7)\nThe number of packet filters contains the binary coding for the number of packet filters in the packet filter list. The number of packet filters field is encoded in bits 4 through 1 of octet 7 where bit 4 is the most significant and bit 1 is the least significant bit. For the "delete existing QoS rule" operation and for the "modify existing QoS rule without modifying packet filters" operation, the number of packet filters shall be coded as 0. For the "create new QoS rule" operation and the "modify existing QoS rule and replace all packet filters" operation, the number of packet filters shall be greater than or equal to 0 and less than or equal to 15. For all other operations, the number of packet filters shall be greater than 0 and less than or equal to 15.\nPacket filter list (octets 8 to m)\nThe packet filter list contains a variable number of packet filters.\nFor the "delete existing QoS rule" operation, the length of QoS rule field is set to one.\nFor the "delete existing QoS rule" operation and the "modify existing QoS rule without modifying packet filters" operation, the packet filter list shall be empty.\nFor the "modify existing QoS rule and delete packet filters" operation, the packet filter list shall contain a variable number of packet filter identifiers. This number shall be derived from the coding of the number of packet filters field in octet 7.\nFor the "create new QoS rule" operation and for the "modify existing QoS rule and replace all packet filters" operation, the packet filter list shall contain 0 or a variable number of packet filters. This number shall be derived from the coding of the number of packet filters field in octet 7.\nFor the "modify existing QoS rule and add packet filters" operation, the packet filter list shall contain a variable number of packet filters. This number shall be derived from the coding of the number of packet filters field in octet 7.\nEach packet filter is of variable length and consists of\na packet filter direction (2 bits); \n-	a packet filter identifier (4 bits); \n-	the length of the packet filter contents (1 octet); and\n-	the packet filter contents itself (variable amount of octets).\nThe packet filter direction field is used to indicate for what traffic direction the filter applies.\nBits\n6 5\n0 0	reserved\n0 1	downlink only (see NOTE 2)\n1 0	uplink only\n1 1	bidirectional\nThe packet filter identifier field is used to identify each packet filter in a QoS rule. The least significant 4 bits are used. When the UE requests to "create new QoS rule", "modify existing QoS rule and replace all packet filters" or "modify existing QoS rule and add packet filters", the packet filter identifier values shall be set to 0.\nThe length of the packet filter contents field contains the binary coded representation of the length of the packet filter contents field of a packet filter. The first bit in transmission order is the most significant bit.\nThe packet filter contents field is of variable size and contains a variable number (at least one) of packet filter components. Each packet filter component shall be encoded as a sequence of a one octet packet filter component type identifier and a fixed length packet filter component value field. The packet filter component type identifier shall be transmitted first.\nIn each packet filter, there shall not be more than one occurrence of each packet filter component type. Among the "IPv4 remote address type" and "IPv6 remote address/prefix length type" packet filter components, only one shall be present in one packet filter. Among the "IPv4 local address type" and "IPv6 local address/prefix length type" packet filter components, only one shall be present in one packet filter. Among the "single local port type" and "local port range type" packet filter components, only one shall be present in one packet filter. Among the "single remote port type" and "remote port range type" packet filter components, only one shall be present in one packet filter. Among the "destination MAC address type" and "destination MAC address range type" packet filter components, only one shall be present in one packet filter. Among the "source MAC address type" and "source MAC address range type" packet filter components, only one shall be present in one packet filter. If the "match-all type" packet filter component is present in the packet filter, no other packet filter component shall be present in the packet filter and the length of the packet filter contents field shall be set to one. If the "Ethertype type" packet filter component is present in the packet filter and the "Ethertype type" packet filter component value is neither "0800H" (for IPv4) nor "86DDH" (for IPv6), no IP packet filter component shall be present in the packet filter.\nThe term "IP packet filter component" refers to "IPv4 remote address type", "IPv4 local address type", "IPv6 remote address/prefix length type", "IPv6 local address/prefix length type", "Protocol identifier/Next header type", "Single local port type", "Local port range type", "Single remote port type", "Remote port range type", "Security parameter index type", "Type of service/Traffic class type" and "Flow label type".\nThe term local refers to the UE and the term remote refers to an external network entity.\nPacket filter component type identifier\nBits\n8 7 6 5 4 3 2 1\n0 0 0 0 0 0 0 1	Match-all type (see NOTE 2)\n0 0 0 1 0 0 0 0	IPv4 remote address type\n0 0 0 1 0 0 0 1	IPv4 local address type \n0 0 1 0 0 0 0 1	IPv6 remote address/prefix length type\n0 0 1 0 0 0 1 1	IPv6 local address/prefix length type\n0 0 1 1 0 0 0 0	Protocol identifier/Next header type\n0 1 0 0 0 0 0 0	Single local port type\n0 1 0 0 0 0 0 1	Local port range type\n0 1 0 1 0 0 0 0	Single remote port type \n0 1 0 1 0 0 0 1	Remote port range type\n0 1 1 0 0 0 0 0	Security parameter index type\n0 1 1 1 0 0 0 0	Type of service/Traffic class type\n1 0 0 0 0 0 0 0	Flow label type\n1 0 0 0 0 0 0 1	Destination MAC address type\n1 0 0 0 0 0 1 0	Source MAC address type\n1 0 0 0 0 0 1 1	802.1Q C-TAG VID type\n1 0 0 0 0 1 0 0	802.1Q S-TAG VID type\n1 0 0 0 0 1 0 1	802.1Q C-TAG PCP/DEI type\n1 0 0 0 0 1 1 0	802.1Q S-TAG PCP/DEI type\n1 0 0 0 0 1 1 1	Ethertype type\n1 0 0 0 1 0 0 0	Destination MAC address range type\n1 0 0 0 1 0 0 1	Source MAC address range type\nAll other values are reserved.\nThe description and valid combinations of packet filter component type identifiers in a packet filter are defined in 3GPP TS 23.501 [8].\nFor "match-all type", the packet filter component shall not include the packet filter component value field.\nFor "IPv4 remote address type", the packet filter component value field shall be encoded as a sequence of a four octet IPv4 address field and a four octet IPv4 address mask field. The IPv4 address field shall be transmitted first.\nFor "IPv4 local address type", the packet filter component value field shall be encoded as defined for "IPv4 remote address type".\nFor "IPv6 remote address/prefix length type", the packet filter component value field shall be encoded as a sequence of a sixteen octet IPv6 address field and one octet prefix length field. The IPv6 address field shall be transmitted first.\nFor "IPv6 local address/prefix length type", the packet filter component value field shall be encoded as defined for "IPv6 remote address /prefix length".\nFor "protocol identifier/Next header type", the packet filter component value field shall be encoded as one octet which specifies the IPv4 protocol identifier or Ipv6 next header.\nFor "single local port type" and "single remote port type", the packet filter component value field shall be encoded as two octets which specify a port number.\nFor "local port range type" and "remote port range type", the packet filter component value field shall be encoded as a sequence of a two octet port range low limit field and a two octet port range high limit field. The port range low limit field shall be transmitted first.\nFor "security parameter index", the packet filter component value field shall be encoded as four octets which specify the IPSec security parameter index.\nFor "type of service/traffic class type", the packet filter component value field shall be encoded as a sequence of a one octet type-of-service/traffic class field and a one octet type-of-service/traffic class mask field. The type-of-service/traffic class field shall be transmitted first.\nFor "flow label type", the packet filter component value field shall be encoded as three octets which specify the IPv6 flow label. The bits 8 through 5 of the first octet shall be spare whereas the remaining 20 bits shall contain the IPv6 flow label.\nFor "destination MAC address type" and "source MAC address type", the packet filter component value field shall be encoded as 6 octets which specify a MAC address. When the packet filter direction field indicates "bidirectional", the destination MAC address is the remote MAC address and the source MAC address is the local MAC address.\nFor "802.1Q C-TAG VID type", the packet filter component value field shall be encoded as two octets which specify the VID of the customer-VLAN tag (C-TAG). The bits 8 through 5 of the first octet shall be spare whereas the remaining 12 bits shall contain the VID. If there are more than one C-TAG in the Ethernet frame header, the outermost C-TAG is evaluated.\nFor "802.1Q S-TAG VID type", the packet filter component value field shall be encoded as two octets which specify the VID of the service-VLAN tag (S-TAG). The bits 8 through 5 of the first octet shall be spare whereas the remaining 12 bits shall contain the VID. If there are more than one S-TAG in the Ethernet frame header, the outermost S-TAG is evaluated.\nFor "802.1Q C-TAG PCP/DEI type", the packet filter component value field shall be encoded as one octet which specifies the 802.1Q C-TAG PCP and DEI. The bits 8 through 5 of the octet shall be spare, the bits 4 through 2 contain the PCP and bit 1 contains the DEI. If there are more than one C-TAG in the Ethernet frame header, the outermost C-TAG is evaluated.\nFor "802.1Q S-TAG PCP/DEI type", the packet filter component value field shall be encoded as one octet which specifies the 802.1Q S-TAG PCP. The bits 8 through 5 of the octet shall be spare, the bits 4 through 2 contain the PCP and bit 1 contains the DEI. If there are more than one S-TAG in the Ethernet frame header, the outermost S-TAG is evaluated.\nFor "ethertype type", the packet filter component value field shall be encoded as two octets which specify an ethertype.\nFor "destination MAC address range type", the packet filter component value field shall be encoded as a sequence of a 6 octet destination MAC address range low limit field and a 6 octet destination MAC address range high limit field. The destination MAC address range low limit field shall be transmitted first. When the packet filter direction field indicates "bidirectional", the destination MAC address range is the remote MAC address range.\nFor "source MAC address range type", the packet filter component value field shall be encoded as a sequence of a 6 octet source MAC address range low limit field and a 6 octet source MAC address range high limit field. The source MAC address range low limit field shall be transmitted first. When the packet filter direction field indicates "bidirectional", the source MAC address is the local MAC address range. |
````


- Reranked 2: `ts-24.501-r18-v18.14.0-9.11.4.13-s1-c0004`
````text
|  | 8 | 7 | 6 | 5 | 4 |  | 3 | 2 | 1 |  |
|  | QoS rule identifier |  |  |  |  |  |  |  |  | octet 4 |
|  | Length of QoS rule |  |  |  |  |  |  |  |  | octet 5 |
|  |  |  |  |  |  |  |  |  |  | octet 6 |
|  | Rule operation code |  |  | DQR bit |  | Number of packet filters |  |  |  | octet 7 |
|  | Packet filter list |  |  |  |  |  |  |  |  | octet 8*\noctet m* |
|  | QoS rule precedence |  |  |  |  |  |  |  |  | octet m+1* |
|  | 0\nSpare | Segregation | QoS flow identifier (QFI) |  |  |  |  |  |  | octet m+2* |
````


- Reranked 3: `ts-24.501-r18-v18.14.0-9.11.4.12-s1-c0010`
````text
Table 9.11.4.12.1: QoS flow descriptions information element
| QoS flow identifier (QFI) (bits 6 to 1 of octet 4)\nQFI field contains the QoS flow identifier.\nBits\n6 5 4 3 2 1\n0 0 0 0 0 0	no QoS flow identifier assigned\n0 0 0 0 0 1	QFI 1\nto\n1 1 1 1 1 1	QFI 63\nThe network shall not set the QFI value to 0. |
| Operation code (bits 8 to 6 of octet 5)\nBits\n8 7 6\n0 0 1	Create new QoS flow description\n0 1 0	Delete existing QoS flow description\n0 1 1	Modify existing QoS flow description\nAll other values are reserved. |
````


- Reranked 4: `ts-24.501-r18-v18.14.0-6.2.5.1.1.2-s1-c0001`
````text
The NAS protocol enables the network to provide the UE with signalled QoS rules associated with a PDU session.

The network can provide the UE with one or more signalled QoS rules associated with a PDU session at the PDU session establishment or at the PDU session modification.

Each signalled QoS rule contains:

a)	an indication of whether the QoS rule is the default QoS rule;

b)	a QoS rule identifier (QRI);

c)	a QoS flow identifier (QFI);

d)	optionally, a set of packet filters; and

e)	a precedence value.

NOTE 1:	The default QoS rule indication (DQR) of a signalled QoS rule cannot be changed.

For case d) above:

1)	If the QoS rule is the default QoS rule of a PDU session of IPv4, IPv6, IPv4v6 or Ethernet PDU session type, the set of packet filters contains zero or more packet filters for DL direction, and may additionaly contain one of the following:

A)	a match-all packet filter for UL direction;

B)	a match-all packet filter for UL and DL directions;

C)	zero or more packet filters for UL direction (other than the match-all packet filter for UL direction);

D)	zero or more packet filters for UL and DL directions (other than the match-all packet filter for UL and DL directions); or

E)	one or more packet filters for UL direction (other than the match-all packet filter for UL direction) and one or more packet filters for UL and DL directions (other than the match-all packet filter for UL and DL directions).

The set of packet filters for the default QoS rule shall not be empty. If the default QoS rule contains a match-all packet filter, then the highest precedence value shall be used for the default QoS rule.
````


- Reranked 5: `ts-24.501-r18-v18.14.0-6.1.4.1-s1-c0030`
````text
cause #83 "semantic error in the QoS operation" in the ACTIVATE DEFAULT EPS BEARER CONTEXT ACCEPT or ACTIVATE DEDICATED EPS BEARER CONTEXT ACCEPT message.

b)	Syntactical errors in QoS operations:

1)	When the rule operation is "Create new QoS rule", the packet filter list in the QoS rule is empty, and the QoS rule is provided for a PDN connection of PDN type IPv4, IPv6, IPv4v6 or Ethernet, or for a PDN connection of PDN type "non-IP" and there is locally available information associated with the PDN connection that is set to "Ethernet".

2)	Void.

3)	When there are other types of syntactical errors in the coding of the QoS rules parameter, the QoS rules with the length of two octets parameter, the QoS flow descriptions parameter or the QoS flow descriptions with the length of two octets parameter, such as a mismatch between the number of packet filters subfield, and the number of packet filters in the packet filter list when the rule operation is "delete existing QoS rule" or "create new QoS rule", or the number of packet filters subfield is larger than the maximum possible number of packet filters in the packet filter list (i.e. there is no QoS rule precedence subfield included in the QoS rule IE), the QoS Rule Identifier is set to "no QoS rule identifier assigned", or the QoS flow identifier is set to "no QoS flow identifier assigned.

4)	When, the

A)	rule operation is "Create new QoS rule", the UE determines, by using the QoS rule's QFI as the 5QI, that there is a resulting QoS rule for a GBR QoS flow (as described in 3GPP TS 23.501 [8] table 5.7.4-1), and there is no QoS flow description with a QFI corresponding to the QFI of the resulting QoS rule.
````


### Exact context sent to Groq


````text
{"question": "In the NAS QoS rule layout, which octet contains Segregation and the QoS flow identifier (QFI), and how is traffic with the same QFI handled within a PDU session?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "9.11.4.13", "section_title": "QoS rules", "chunk_id": "ts-24.501-r18-v18.14.0-9.11.4.13-s1-c0004", "text": "|  | 8 | 7 | 6 | 5 | 4 |  | 3 | 2 | 1 |  |\n|  | QoS rule identifier |  |  |  |  |  |  |  |  | octet 4 |\n|  | Length of QoS rule |  |  |  |  |  |  |  |  | octet 5 |\n|  |  |  |  |  |  |  |  |  |  | octet 6 |\n|  | Rule operation code |  |  | DQR bit |  | Number of packet filters |  |  |  | octet 7 |\n|  | Packet filter list |  |  |  |  |  |  |  |  | octet 8*\\noctet m* |\n|  | QoS rule precedence |  |  |  |  |  |  |  |  | octet m+1* |\n|  | 0\\nSpare | Segregation | QoS flow identifier (QFI) |  |  |  |  |  |  | octet m+2* |"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "9.11.4.12", "section_title": "QoS flow descriptions", "chunk_id": "ts-24.501-r18-v18.14.0-9.11.4.12-s1-c0010", "text": "Table 9.11.4.12.1: QoS flow descriptions information element\n| QoS flow identifier (QFI) (bits 6 to 1 of octet 4)\\nQFI field contains the QoS flow identifier.\\nBits\\n6 5 4 3 2 1\\n0 0 0 0 0 0\tno QoS flow identifier assigned\\n0 0 0 0 0 1\tQFI 1\\nto\\n1 1 1 1 1 1\tQFI 63\\nThe network shall not set the QFI value to 0. |\n| Operation code (bits 8 to 6 of octet 5)\\nBits\\n8 7 6\\n0 0 1\tCreate new QoS flow description\\n0 1 0\tDelete existing QoS flow description\\n0 1 1\tModify existing QoS flow description\\nAll other values are reserved. |"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "6.2.5.1.1.2", "section_title": "Signalled QoS rules", "chunk_id": "ts-24.501-r18-v18.14.0-6.2.5.1.1.2-s1-c0001", "text": "The NAS protocol enables the network to provide the UE with signalled QoS rules associated with a PDU session.\n\nThe network can provide the UE with one or more signalled QoS rules associated with a PDU session at the PDU session establishment or at the PDU session modification.\n\nEach signalled QoS rule contains:\n\na)\tan indication of whether the QoS rule is the default QoS rule;\n\nb)\ta QoS rule identifier (QRI);\n\nc)\ta QoS flow identifier (QFI);\n\nd)\toptionally, a set of packet filters; and\n\ne)\ta precedence value.\n\nNOTE 1:\tThe default QoS rule indication (DQR) of a signalled QoS rule cannot be changed.\n\nFor case d) above:\n\n1)\tIf the QoS rule is the default QoS rule of a PDU session of IPv4, IPv6, IPv4v6 or Ethernet PDU session type, the set of packet filters contains zero or more packet filters for DL direction, and may additionaly contain one of the following:\n\nA)\ta match-all packet filter for UL direction;\n\nB)\ta match-all packet filter for UL and DL directions;\n\nC)\tzero or more packet filters for UL direction (other than the match-all packet filter for UL direction);\n\nD)\tzero or more packet filters for UL and DL directions (other than the match-all packet filter for UL and DL directions); or\n\nE)\tone or more packet filters for UL direction (other than the match-all packet filter for UL direction) and one or more packet filters for UL and DL directions (other than the match-all packet filter for UL and DL directions).\n\nThe set of packet filters for the default QoS rule shall not be empty. If the default QoS rule contains a match-all packet filter, then the highest precedence value shall be used for the default QoS rule."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S4", "section_number": "6.1.4.1", "section_title": "Coordination between 5GSM and ESM with N26 interface", "chunk_id": "ts-24.501-r18-v18.14.0-6.1.4.1-s1-c0030", "text": "cause #83 \"semantic error in the QoS operation\" in the ACTIVATE DEFAULT EPS BEARER CONTEXT ACCEPT or ACTIVATE DEDICATED EPS BEARER CONTEXT ACCEPT message.\n\nb)\tSyntactical errors in QoS operations:\n\n1)\tWhen the rule operation is \"Create new QoS rule\", the packet filter list in the QoS rule is empty, and the QoS rule is provided for a PDN connection of PDN type IPv4, IPv6, IPv4v6 or Ethernet, or for a PDN connection of PDN type \"non-IP\" and there is locally available information associated with the PDN connection that is set to \"Ethernet\".\n\n2)\tVoid.\n\n3)\tWhen there are other types of syntactical errors in the coding of the QoS rules parameter, the QoS rules with the length of two octets parameter, the QoS flow descriptions parameter or the QoS flow descriptions with the length of two octets parameter, such as a mismatch between the number of packet filters subfield, and the number of packet filters in the packet filter list when the rule operation is \"delete existing QoS rule\" or \"create new QoS rule\", or the number of packet filters subfield is larger than the maximum possible number of packet filters in the packet filter list (i.e. there is no QoS rule precedence subfield included in the QoS rule IE), the QoS Rule Identifier is set to \"no QoS rule identifier assigned\", or the QoS flow identifier is set to \"no QoS flow identifier assigned.\n\n4)\tWhen, the\n\nA)\trule operation is \"Create new QoS rule\", the UE determines, by using the QoS rule's QFI as the 5QI, that there is a resulting QoS rule for a GBR QoS flow (as described in 3GPP TS 23.501 [8] table 5.7.4-1), and there is no QoS flow description with a QFI corresponding to the QFI of the resulting QoS rule."}]}
````


### Generated citations and resolved passages

_No citations returned._

### Reviewer fields

-   Correctness (0--2): **0** --- The model abstains instead of
    answering the first part, despite the top-ranked passage explicitly
    showing Segregation and QFI in octet `m+2`.
-   Faithfulness (claim, label, evidence):
    -   N/A --- No factual answer claims were generated.
-   Fully supported claims / total claims: **N/A --- No factual claims
    to score.**
-   Citation review (claim, citation, label, evidence):
    -   N/A --- No citations were returned.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`; no answer citations were emitted.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question. The first answer point is directly available;
    the same-QFI forwarding point was not present in the retrieved
    context.
-   Unsupported information or fabricated citations: None; the failure
    is an all-or-nothing abstention despite partial evidence.
-   Reviewer comments: The answer should at least have returned the
    supported `m+2` layout detail and clearly marked the second part as
    not established by the retrieved passages.

## C06 — When an ATSSS multi-access PDU session uses 3GPP and non-3GPP access simultaneously, how many independent N3/N9 tunnels does the architecture describe and between which endpoints? What value in Request type bits 3 through 1 does the UE use in UL NAS TRANSPORT to request that session?

Category: `transversal`

### Reference answer

Two independent tunnels between the PDU Session Anchor and RAN/AN. The UE encodes MA PDU request as `110`.

### Expected answer points

- There are two independent N3/N9 tunnels between the PDU Session Anchor and RAN/AN. (`ts-23.501-r18-v18.12.0-5.32.1-s1-c0001`)
- The UE uses the MA PDU request value in UL NAS TRANSPORT to request the session. (`ts-24.501-r18-v18.14.0-6.4.1.2-s1-c0010`)
- The MA PDU request code is 110 in bit order 3 to 1. (`ts-24.501-r18-v18.14.0-9.11.3.47-s1-c0004`)

### Expected citations

- TS 23.501 V18.12.0 §5.32.1 General (`ts-23.501-r18-v18.12.0-5.32.1-s1-c0001`)
- TS 24.501 V18.14.0 §6.4.1.2 UE-requested PDU session establishment procedure initiation (`ts-24.501-r18-v18.14.0-6.4.1.2-s1-c0010`)
- TS 24.501 V18.14.0 §9.11.3.47 Request type (`ts-24.501-r18-v18.14.0-9.11.3.47-s1-c0004`)

### Actual generated answer


````text
I could not find this information in the documents
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `C06`.

- Reranked 1: `ts-23.501-r18-v18.12.0-5.32.1-s1-c0001`
````text
The ATSSS feature is an optional feature that may be supported by the UE and the 5GC network.

The ATSSS feature enables a multi-access PDU Connectivity Service, which can exchange PDUs between the UE and a data network by simultaneously using one 3GPP access network and one non-3GPP access network and two independent N3/N9 tunnels between the PSA and RAN/AN. The multi-access PDU Connectivity Service is realized by establishing a Multi-Access PDU (MA PDU) Session, i.e. a PDU Session that may have user-plane resources on two access networks. This assumes both 3GPP access and non-3GPP access are allowed for the S-NSSAI of the PDU Session.

The UE may request a MA PDU Session when the UE is registered via both 3GPP and non-3GPP accesses, or when the UE is registered via one access only.

After the establishment of a MA PDU Session and when there are user-plane resources on both access networks, the UE applies network-provided policy (i.e. ATSSS rules) and considers local conditions (such as network interface availability, signal loss conditions, user preferences, etc.) for deciding how to distribute the uplink traffic across the two access networks. Similarly, the UPF anchor of the MA PDU Session applies network-provided policy (i.e. N4 rules) and feedback information received from the UE via the user-plane (such as access network Unavailability or Availability) for deciding how to distribute the downlink traffic across the two N3/N9 tunnels and the two access networks. When there are user-plane resources on only one access network, the UE applies the ATSSS rules and considers local conditions for triggering the establishment or activation of the user plane resources over another access.
````


- Reranked 2: `ts-23.501-r18-v18.12.0-5.32.2-s1-c0001`
````text
A Multi-Access PDU (MA PDU) Session is managed by using the session management functionality specified in clause 5.6, with the following additions and modifications:

-	When the UE wants to request a new MA PDU Session:

-	If the UE is registered to the same PLMN over 3GPP and non-3GPP accesses, then the UE shall send a PDU Session Establishment Request over any of the two accesses. The UE also provides Request Type as "MA PDU Request" in the UL NAS Transport message. The AMF informs the SMF that the UE is registered over both accesses and this triggers the establishment of user-plane resources on both accesses and two N3/N9 tunnels between PSA and the RAN/AN.

-	If the UE is registered to different PLMNs over 3GPP and non-3GPP accesses, then the UE shall send a PDU Session Establishment Request over one access. The UE also provides Request Type as "MA PDU Request" in the UL NAS Transport message. After this PDU Session is established with one N3/N9 tunnel between the PSA and (R)AN established, the UE shall send another PDU Session Establishment Request over the other access. The UE also provides the same PDU Session ID and Request Type as "MA PDU Request" in the UL NAS Transport message. Two N3/N9 tunnels and User-plane resources on both accesses are established.

-	If the UE is registered over one access only, then the UE shall send a PDU Session Establishment Request over this access. The UE also provides Request Type as "MA PDU Request" in the UL NAS Transport message. One N3/N9 tunnel between the PSA and (R)AN and User-plane resources on this access only are established. After the UE is registered over the second access, the UE shall establish user-plane resources on the second access.
````


- Reranked 3: `ts-23.501-r18-v18.12.0-5.6.1-s1-c0004`
````text
Information (refer to clause 5.7): the subscribed Session-AMBR, Default 5QI and Default ARP.

-	The IP Index information.

-	The static IP address/prefix.

-	The subscribed User Plane Security Policy.

-	the Charging Characteristics to be associated with the PDU Session. Whether this information is provided by the UDM to a SMF in another PLMN (for PDU Sessions in LBO mode) is defined by operator policies in the UDM/UDR.

NOTE 2:	The content of the Charging Characteristics as well as the usage of the Charging Characteristics by the SMF are defined in TS 32.255 [68].

A PDU Session may support:

(a)	a single-access PDU Connectivity Service, in which case the PDU Session is associated with a single access type at a given time, i.e. either 3GPP access or non-3GPP access; or

(b) a multi-access PDU Connectivity Service, in which case the PDU Session is simultaneously associated with both 3GPP access and non-3GPP access and simultaneously associated with two independent N3/N9 tunnels between the PSA and RAN/AN.

A PDU Session supporting a single-access PDU Connectivity Service is also referred to as single-access PDU Session, while a PDU Session supporting a multi-access PDU Connectivity Service is referred to as Multi-Access PDU (MA PDU) Session and it is used to support the ATSSS feature (see clause 5.32 for details).

A UE that is registered over multiple accesses chooses over which access to establish a PDU Session. As defined in TS 23.503 [45], the HPLMN may send policies to the UE to guide the UE selection of the access over which to establish a PDU Session.
````


- Reranked 4: `ts-23.501-r18-v18.12.0-5.32.2-s1-c0013`
````text
no user-plane resources on any access.

-	The AMF, SMF, PCF and UPF maintain their MA PDU Session contexts, even when the UE deregisters from one access (but remains registered on the other access).

-	When the UE deregisters from one access (but remains registered on the other access), the AMF informs the SMF to release the resource of this access type in the UPF for the MA PDU Session. Subsequently, the SMF notifies the UPF that the access type has become unavailable and the N3/N9 tunnel for the access type are released.

-	If the UE wants to add user-plane resources on one access of the MA PDU Session, e.g. based on access network performance measurement and/or ATSSS rules, then the UE shall send a PDU Session Establishment Request over this access containing PDU Session ID of the MA PDU Session. The UE also provides Request Type as "MA PDU Request" and the same PDU Session ID in the UL NAS Transport message. If there is no N3/N9 tunnel for this access, the N3/N9 tunnel for this access is established.

-	If the UE wants to re-activate user-plane resources on one access of the MA PDU Session, e.g. based on access network performance measurement and/or ATSSS rules, then the UE shall initiate the UE Triggered Service Request procedure over this access.

-	If the network wants to re-activate the user-plane resources over 3GPP access or non-3GPP access of the MA PDU Session, the network shall initiate the Network Triggered Service Request procedure, as specified in clause 4.22.7 of TS 23.502 [3].
````


- Reranked 5: `ts-24.501-r18-v18.14.0-6.4.1.2-s1-c0009`
````text
the UE shall:

a)	set the PDU session ID in the PDU SESSION ESTABLISHMENT REQUEST message and in the UL NAS TRANSPORT message to the stored PDU session ID corresponding to the PDN connection; and

b)	set the S-NSSAI in the UL NAS TRANSPORT message to the stored S-NSSAI associated with the PDU session ID of a non-emergency PDU session. The UE shall not request to perform handover of an existing non-emergency PDU session:

1)	between 3GPP access and non-3GPP access if the S-NSSAI is not included in the allowed NSSAI for the target access; or

2)	from non-3GPP access to 3GPP access:

i)	if the S-NSSAI is not in the partially allowed NSSAI for 3GPP access; or

ii)	if the S-NSSAI is in the partially allowed NSSAI for 3GPP access but the TAI where the UE is currently camped on is not in the list of TAs for which the S-NSSAI is supported.

If the N5CW device supporting 3GPP access requests to perform handover of an existing PDU session from non-3GPP access to 3GPP access, the N5CW device supporting 3GPP access shall set the PDU session ID in the PDU SESSION ESTABLISHMENT REQUEST message and in the UL NAS TRANSPORT message to "PDU session identity value 15".

If the UE is registered to a network which supports ATSSS and the UE requests to establish a new PDU session the UE may allow the network to upgrade the requested PDU session to an MA PDU session. In order to allow the network to upgrade the requested PDU session to an MA PDU session, the UE shall set "MA PDU session network upgrade is allowed" in the MA PDU session information IE and shall set the request type to "initial request" in the UL NAS TRANSPORT message. If the UE is registered to a network which does not support ATSSS, the UE shall not perform the procedure to allow the network to upgrade the requested PDU
````


### Exact context sent to Groq


````text
{"question": "When an ATSSS multi-access PDU session uses 3GPP and non-3GPP access simultaneously, how many independent N3/N9 tunnels does the architecture describe and between which endpoints? What value in Request type bits 3 through 1 does the UE use in UL NAS TRANSPORT to request that session?", "sources": [{"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S1", "section_number": "5.32.1", "section_title": "General", "chunk_id": "ts-23.501-r18-v18.12.0-5.32.1-s1-c0001", "text": "The ATSSS feature is an optional feature that may be supported by the UE and the 5GC network.\n\nThe ATSSS feature enables a multi-access PDU Connectivity Service, which can exchange PDUs between the UE and a data network by simultaneously using one 3GPP access network and one non-3GPP access network and two independent N3/N9 tunnels between the PSA and RAN/AN. The multi-access PDU Connectivity Service is realized by establishing a Multi-Access PDU (MA PDU) Session, i.e. a PDU Session that may have user-plane resources on two access networks. This assumes both 3GPP access and non-3GPP access are allowed for the S-NSSAI of the PDU Session.\n\nThe UE may request a MA PDU Session when the UE is registered via both 3GPP and non-3GPP accesses, or when the UE is registered via one access only.\n\nAfter the establishment of a MA PDU Session and when there are user-plane resources on both access networks, the UE applies network-provided policy (i.e. ATSSS rules) and considers local conditions (such as network interface availability, signal loss conditions, user preferences, etc.) for deciding how to distribute the uplink traffic across the two access networks. Similarly, the UPF anchor of the MA PDU Session applies network-provided policy (i.e. N4 rules) and feedback information received from the UE via the user-plane (such as access network Unavailability or Availability) for deciding how to distribute the downlink traffic across the two N3/N9 tunnels and the two access networks. When there are user-plane resources on only one access network, the UE applies the ATSSS rules and considers local conditions for triggering the establishment or activation of the user plane resources over another access."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S2", "section_number": "5.32.2", "section_title": "Multi Access PDU Sessions", "chunk_id": "ts-23.501-r18-v18.12.0-5.32.2-s1-c0001", "text": "A Multi-Access PDU (MA PDU) Session is managed by using the session management functionality specified in clause 5.6, with the following additions and modifications:\n\n-\tWhen the UE wants to request a new MA PDU Session:\n\n-\tIf the UE is registered to the same PLMN over 3GPP and non-3GPP accesses, then the UE shall send a PDU Session Establishment Request over any of the two accesses. The UE also provides Request Type as \"MA PDU Request\" in the UL NAS Transport message. The AMF informs the SMF that the UE is registered over both accesses and this triggers the establishment of user-plane resources on both accesses and two N3/N9 tunnels between PSA and the RAN/AN.\n\n-\tIf the UE is registered to different PLMNs over 3GPP and non-3GPP accesses, then the UE shall send a PDU Session Establishment Request over one access. The UE also provides Request Type as \"MA PDU Request\" in the UL NAS Transport message. After this PDU Session is established with one N3/N9 tunnel between the PSA and (R)AN established, the UE shall send another PDU Session Establishment Request over the other access. The UE also provides the same PDU Session ID and Request Type as \"MA PDU Request\" in the UL NAS Transport message. Two N3/N9 tunnels and User-plane resources on both accesses are established.\n\n-\tIf the UE is registered over one access only, then the UE shall send a PDU Session Establishment Request over this access. The UE also provides Request Type as \"MA PDU Request\" in the UL NAS Transport message. One N3/N9 tunnel between the PSA and (R)AN and User-plane resources on this access only are established. After the UE is registered over the second access, the UE shall establish user-plane resources on the second access."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S3", "section_number": "5.6.1", "section_title": "Overview", "chunk_id": "ts-23.501-r18-v18.12.0-5.6.1-s1-c0004", "text": "Information (refer to clause 5.7): the subscribed Session-AMBR, Default 5QI and Default ARP.\n\n-\tThe IP Index information.\n\n-\tThe static IP address/prefix.\n\n-\tThe subscribed User Plane Security Policy.\n\n-\tthe Charging Characteristics to be associated with the PDU Session. Whether this information is provided by the UDM to a SMF in another PLMN (for PDU Sessions in LBO mode) is defined by operator policies in the UDM/UDR.\n\nNOTE 2:\tThe content of the Charging Characteristics as well as the usage of the Charging Characteristics by the SMF are defined in TS 32.255 [68].\n\nA PDU Session may support:\n\n(a)\ta single-access PDU Connectivity Service, in which case the PDU Session is associated with a single access type at a given time, i.e. either 3GPP access or non-3GPP access; or\n\n(b) a multi-access PDU Connectivity Service, in which case the PDU Session is simultaneously associated with both 3GPP access and non-3GPP access and simultaneously associated with two independent N3/N9 tunnels between the PSA and RAN/AN.\n\nA PDU Session supporting a single-access PDU Connectivity Service is also referred to as single-access PDU Session, while a PDU Session supporting a multi-access PDU Connectivity Service is referred to as Multi-Access PDU (MA PDU) Session and it is used to support the ATSSS feature (see clause 5.32 for details).\n\nA UE that is registered over multiple accesses chooses over which access to establish a PDU Session. As defined in TS 23.503 [45], the HPLMN may send policies to the UE to guide the UE selection of the access over which to establish a PDU Session."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S4", "section_number": "5.32.2", "section_title": "Multi Access PDU Sessions", "chunk_id": "ts-23.501-r18-v18.12.0-5.32.2-s1-c0013", "text": "no user-plane resources on any access.\n\n-\tThe AMF, SMF, PCF and UPF maintain their MA PDU Session contexts, even when the UE deregisters from one access (but remains registered on the other access).\n\n-\tWhen the UE deregisters from one access (but remains registered on the other access), the AMF informs the SMF to release the resource of this access type in the UPF for the MA PDU Session. Subsequently, the SMF notifies the UPF that the access type has become unavailable and the N3/N9 tunnel for the access type are released.\n\n-\tIf the UE wants to add user-plane resources on one access of the MA PDU Session, e.g. based on access network performance measurement and/or ATSSS rules, then the UE shall send a PDU Session Establishment Request over this access containing PDU Session ID of the MA PDU Session. The UE also provides Request Type as \"MA PDU Request\" and the same PDU Session ID in the UL NAS Transport message. If there is no N3/N9 tunnel for this access, the N3/N9 tunnel for this access is established.\n\n-\tIf the UE wants to re-activate user-plane resources on one access of the MA PDU Session, e.g. based on access network performance measurement and/or ATSSS rules, then the UE shall initiate the UE Triggered Service Request procedure over this access.\n\n-\tIf the network wants to re-activate the user-plane resources over 3GPP access or non-3GPP access of the MA PDU Session, the network shall initiate the Network Triggered Service Request procedure, as specified in clause 4.22.7 of TS 23.502 [3]."}]}
````


### Generated citations and resolved passages

_No citations returned._

### Reviewer fields

-   Correctness (0--2): **0** --- The model abstains even though the
    retrieved context supports the two-tunnel architecture and the MA
    PDU Request wording.
-   Faithfulness (claim, label, evidence):
    -   N/A --- No factual answer claims were generated.
-   Fully supported claims / total claims: **N/A --- No factual claims
    to score.**
-   Citation review (claim, citation, label, evidence):
    -   N/A --- No citations were returned.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`; no answer citations were emitted.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question. The numeric Request type value `110` was not
    present in the retrieved context, but the tunnel count and endpoints
    were.
-   Unsupported information or fabricated citations: None; the failure
    is an all-or-nothing abstention despite partial evidence.
-   Reviewer comments: Return the supported two independent N3/N9
    tunnels between PSA and RAN/AN, and separately flag the missing NAS
    bit value rather than discarding the whole answer.

## C07 — Before an RM-REGISTERED UE in CM-IDLE responds to paging, what access-network signaling and user-plane connections are absent besides N1, and which temporary identity must appear in its NAS SERVICE REQUEST?

Category: `transversal`

### Reference answer

No AN signaling connection, N2 connection, or N3 connections exist for the UE in CM-IDLE. The message carries mandatory 5G-S-TMSI.

### Expected answer points

- CM-IDLE has no AN signaling connection, N2 connection, or N3 connections for the UE. (`ts-23.501-r18-v18.12.0-5.3.3.2.2-s1-c0001`)
- The SERVICE REQUEST message must include 5G-S-TMSI. (`ts-24.501-r18-v18.14.0-8.2.16.1-s1-c0002`)

### Expected citations

- TS 23.501 V18.12.0 §5.3.3.2.2 CM-IDLE state (`ts-23.501-r18-v18.12.0-5.3.3.2.2-s1-c0001`)
- TS 24.501 V18.14.0 §8.2.16.1 Message definition (`ts-24.501-r18-v18.14.0-8.2.16.1-s1-c0002`)

### Actual generated answer


````text
The sources do not specify which access‑network signalling or user‑plane connections are absent besides the N1 NAS signalling connection, nor do they identify a particular temporary identity that must be included in the SERVICE REQUEST other than the general statement that a UE includes a valid 5G‑S‑TMSI as user identity in the SERVICE REQUEST [S1].

The retrieved 3GPP evidence is insufficient to answer this question fully.
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `C07`.

- Reranked 1: `ts-24.501-r18-v18.14.0-5.3.3-s1-c0002`
````text
has three main components:

a)	the AMF set ID that uniquely identifies the AMF set within the AMF region;

b)	the AMF pointer that identifies one or more AMFs within the AMF set; and

c)	the 5G-TMSI.

A UE supporting N1 mode includes a valid 5G-GUTI, if any is available, in the REGISTRATION REQUEST and DEREGISTRATION REQUEST messages. In the SERVICE REQUEST message, the UE includes a valid 5G-S-TMSI as user identity. The AMF shall assign a new 5G-GUTI for a particular UE:

a)	during a successful initial registration procedure;

b)	during a successful registration procedure for mobility registration update;

c)	after a successful service request procedure invoked as a response to a paging request from the network and before the:

1)	release of the N1 NAS signalling connection; or

2)	suspension of the N1 NAS signalling connection due to user plane CIoT 5GS optimization i.e. before the UE and the AMF enter 5GMM-IDLE mode with suspend indication;

as specified in clause 5.4.4.1; and

d)	after the AMF receives an indication from the lower layers that it has received the NGAP UE context resume request message as specified in 3GPP TS 38.413 [31] for a UE in 5GMM-IDLE mode with suspend indication and this resumption is a response to a paging request from the network, and before the:

1)	release of the N1 NAS signalling connection; or

2)	suspension of the N1 NAS signalling connection due to user plane CIoT 5GS optimization i.e. before the UE and the AMF enter 5GMM-IDLE mode with suspend indication;

as specified in clause 5.4.4.1.
````


- Reranked 2: `ts-24.501-r18-v18.14.0-4.5.2-s1-c0012`
````text
Table 4.5.2.2: Mapping table for access categories
| NOTE 1:	This includes 5GMM specific procedures while the service is ongoing and 5GMM connection management procedures required to establish a PDU session with request type = "initial emergency request" or "existing emergency PDU session", or to re-establish user-plane resources for such a PDU session. This further includes the service request procedure initiated with a SERVICE REQUEST message with the Service type IE set to "emergency services fallback".\nNOTE 2:	Access for the purpose of NAS signalling connection recovery during an ongoing service as defined in clause 4.5.5, or for the purpose of NAS signalling connection establishment following fallback indication from lower layers during an ongoing service as defined in clause 4.5.5, is mapped to the access category of the ongoing service in order to derive an RRC establishment cause, but barring checks will be skipped for this access attempt.\nNOTE 2a:	Access for the purpose of NAS signalling connection recovery during an ongoing procedure for MO IMS registration related signalling as defined in clause 4.5.5, or for the purpose of NAS signalling connection establishment following fallback indication from lower layers during an ongoing procedure for MO IMS registration related signalling as defined in clause 4.5.5, is mapped to the access category of the MO IMS registration related signalling in order to derive an RRC establishment cause, but barring checks will be skipped for this access attempt.\nNOTE 3:	If the UE selects a new PLMN, then the selected PLMN is used to check the membership; otherwise the UE uses the RPLMNor a PLMN equivalent to the RPLMN.\nNOTE 4:	This includes the 5GMM connection management procedures triggered by the UE-initiated NAS transport procedure for transporting the MO SMS.\nNOTE 5:	The UE configured for NAS signalling low priority is not supported in this release of specification. If a UE supporting both S1 mode and N1 mode is configured for NAS signalling low priority in S1 mode as specified in 3GPP TS 24.368 [17] or 3GPP TS 31.102 [22], the UE shall ignore the configuration for NAS signalling low priority when in N1 mode.\nNOTE 6:	If the access category applicable for the access attempt is 1, then the UE shall additionally determine a second access category from the range 3 to 7. If more than one access category matches, the access category of the lowest rule number shall be chosen. The UE shall use the second access category only to derive an RRC establishment cause for the access attempt.\nNOTE 7:	"EAB override" does not apply, if the UE is not configured to allow overriding EAB (see the "Override_ExtendedAccessBarring" leaf of NAS configuration MO in 3GPP TS 24.368 [17] or 3GPP TS 31.102 [22]), or if NAS has not received an indication from the upper layers to override EAB and the UE does not have a PDU session that was established with EAB override.\nNOTE 8:	For the definition of categories a, b and c associated with access category 1, see 3GPP TS 22.261 [3]. The categories associated with access category 1 are distinct from the categories a, b and c associated with EAB (see 3GPP TS 22.011 [1A]).\nNOTE 9:	This includes:\na)	the UE-initiated NAS transport procedure for transporting a mobile originated location\n	request;\nb)	the 5GMM connection management procedure triggered by a) above; and\nc)	NAS signalling connection recovery during an ongoing 5GC-MO-LR procedure.\nNOTE 10:	This includes:\na)	the UE-initiated NAS transport procedure for transporting a mobile originated signalling\n	transaction towards the PCF;\nb)	the 5GMM connection management procedure triggered by a) above; and\nc)	NAS signalling connection recovery during an ongoing UE-requested policy provisioning	procedure for V2XP, ProSeP or both (see 3GPP TS 24.587 [19B] and see 3GPP TS 24.554 [19E]). |  |  |  |
````


- Reranked 3: `ts-24.501-r18-v18.14.0-5.4.4.1-s1-c0001`
````text
The purpose of this procedure is to:

a)	allow the AMF to update the UE configuration for access and mobility management-related parameters decided and provided by the AMF by providing new parameter information within the command;

b)	request the UE to perform a registration procedure for mobility and periodic registration update towards the network to update access and mobility management-related parameters decided and provided by the AMF (see clause 5.5.1.3);

c)	deliver the UAV authorization information to the UE, as described in 3GPP TS 23.256 [6AB]; or

d)	update the PEIPS assistance information in the UE (see clause 5.3.25).

This procedure is initiated by the network and can only be used when the UE has an established 5GMM context, and the UE is in 5GMM-CONNECTED mode. When the UE is in 5GMM-IDLE mode, the AMF may use the paging or notification procedure to initiate the generic UE configuration update procedure. The AMF can request a confirmation response in order to ensure that the parameter has been updated by the UE.

This procedure shall be initiated by the network to assign a new 5G-GUTI to the UE after:

a)	a successful service request procedure invoked as a response to a paging request from the network and before the:

1)	release of the N1 NAS signalling connection; or

2)	suspension of the N1 NAS signalling connection due to user plane CIoT 5GS optimization i.e. before the UE and the AMF enter 5GMM-IDLE mode with suspend indication; or

b)	the AMF receives an indication from the lower layers that it has received the NGAP UE context resume request message as specified in 3GPP TS 38.413 [31] for a UE in 5GMM-IDLE mode with suspend indication and this resumption is a response to a paging request from the network, and before the:
````


- Reranked 4: `ts-24.501-r18-v18.14.0-5.3.1.3-s1-c0002`
````text
include a Pending NSSAI IE or UE radio capability ID deletion indication IE;

2)	the UE has set the Follow-on request indicator to "No follow-on request pending" in the REGISTRATION REQUEST message;

3)	the UE has not included the Uplink data status IE in the REGISTRATION REQUEST message, or the UE has included the Uplink data status IE in the REGISTRATION REQUEST message but the REGISTRATION ACCEPT message indicates that no user-plane resources of any PDU sessions are to be re-established;

4)	the UE has not included the Allowed PDU session status IE or has included the Allowed PDU session status IE indicating there is no PDU session(s) for which the UE allowed the user-plane resource to be re-established over 3GPP access in the REGISTRATION REQUEST message, or the UE has included the Allowed PDU session status IE in the REGISTRATION REQUEST message but the REGISTRATION ACCEPT message does not indicate that any user-plane resources of any PDU sessions are to be re-established;

5)	the registration procedure has been initiated in 5GMM-IDLE mode, or the UE has set Request type to "NAS signalling connection release" in the UE request type IE in the REGISTRATION REQUEST message and the N1 NAS signalling connection release bit is set to "N1 NAS signalling connection release supported" in the 5GS network feature support IE of the REGISTRATION ACCEPT message;

6)	the user-plane resources for PDU sessions have not been set up, except for the case the UE has set Request type to "NAS signalling connection release" in the UE request type IE in the REGISTRATION REQUEST message and the N1 NAS signalling connection release bit is set to "N1 NAS signalling connection release supported" in the 5GS network feature support IE of the REGISTRATION ACCEPT message;
````


- Reranked 5: `ts-24.501-r18-v18.14.0-5.5.1.3.2-s1-c0035`
````text
and periodic registration update that is due to mobility outside the registration area even before detecting whether the network supports the N1 NAS signalling connection release in the current TAI.

NOTE 18:	If the network has already indicated support for paging restriction in the current stored registration area and the UE doesn't have an emergency PDU session established, the MUSIM UE is allowed to include paging restriction together with the request to the network to release the NAS signalling connection during registration procedure for mobility and periodic registration update that is due to mobility outside the registration area even before detecting whether the network supports the paging restriction in the current TAI.

For case zi, the UE shall not include the Paging restriction IE in the REGISTRATION REQUEST message. If the UE is in 5GMM-IDLE mode and the network supports the N1 NAS signalling connection release, the UE may include the UE request type IE and set Request type to "NAS signalling connection release" to remove the paging restriction and request the release of the NAS signalling connection at the same time. In addition, the UE shall not include the Uplink data status IE in the REGISTRATION REQUEST message.

If the UE does not have a valid 5G NAS security context and the UE is sending the REGISTRATION REQUEST message after an inter-system change from S1 mode to N1 mode in 5GMM-IDLE mode, the UE shall send the REGISTRATION REQUEST message without including the NAS message container IE. The UE shall include the entire REGISTRATION REQUEST message (i.e. containing cleartext IEs and non-cleartext IEs, if any) in the NAS message container IE that is sent as part of the SECURITY MODE COMPLETE message as described in clauses 4.4.6 and 5.4.2.3.
````


### Exact context sent to Groq


````text
{"question": "Before an RM-REGISTERED UE in CM-IDLE responds to paging, what access-network signaling and user-plane connections are absent besides N1, and which temporary identity must appear in its NAS SERVICE REQUEST?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "5.3.3", "section_title": "Temporary identities", "chunk_id": "ts-24.501-r18-v18.14.0-5.3.3-s1-c0002", "text": "has three main components:\n\na)\tthe AMF set ID that uniquely identifies the AMF set within the AMF region;\n\nb)\tthe AMF pointer that identifies one or more AMFs within the AMF set; and\n\nc)\tthe 5G-TMSI.\n\nA UE supporting N1 mode includes a valid 5G-GUTI, if any is available, in the REGISTRATION REQUEST and DEREGISTRATION REQUEST messages. In the SERVICE REQUEST message, the UE includes a valid 5G-S-TMSI as user identity. The AMF shall assign a new 5G-GUTI for a particular UE:\n\na)\tduring a successful initial registration procedure;\n\nb)\tduring a successful registration procedure for mobility registration update;\n\nc)\tafter a successful service request procedure invoked as a response to a paging request from the network and before the:\n\n1)\trelease of the N1 NAS signalling connection; or\n\n2)\tsuspension of the N1 NAS signalling connection due to user plane CIoT 5GS optimization i.e. before the UE and the AMF enter 5GMM-IDLE mode with suspend indication;\n\nas specified in clause 5.4.4.1; and\n\nd)\tafter the AMF receives an indication from the lower layers that it has received the NGAP UE context resume request message as specified in 3GPP TS 38.413 [31] for a UE in 5GMM-IDLE mode with suspend indication and this resumption is a response to a paging request from the network, and before the:\n\n1)\trelease of the N1 NAS signalling connection; or\n\n2)\tsuspension of the N1 NAS signalling connection due to user plane CIoT 5GS optimization i.e. before the UE and the AMF enter 5GMM-IDLE mode with suspend indication;\n\nas specified in clause 5.4.4.1."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "4.5.2", "section_title": "Determination of the access identities and access category associated with a request for access for UEs not operating in SNPN access operation mode over 3GPP access", "chunk_id": "ts-24.501-r18-v18.14.0-4.5.2-s1-c0012", "text": "Table 4.5.2.2: Mapping table for access categories\n| NOTE 1:\tThis includes 5GMM specific procedures while the service is ongoing and 5GMM connection management procedures required to establish a PDU session with request type = \"initial emergency request\" or \"existing emergency PDU session\", or to re-establish user-plane resources for such a PDU session. This further includes the service request procedure initiated with a SERVICE REQUEST message with the Service type IE set to \"emergency services fallback\".\\nNOTE 2:\tAccess for the purpose of NAS signalling connection recovery during an ongoing service as defined in clause 4.5.5, or for the purpose of NAS signalling connection establishment following fallback indication from lower layers during an ongoing service as defined in clause 4.5.5, is mapped to the access category of the ongoing service in order to derive an RRC establishment cause, but barring checks will be skipped for this access attempt.\\nNOTE 2a:\tAccess for the purpose of NAS signalling connection recovery during an ongoing procedure for MO IMS registration related signalling as defined in clause 4.5.5, or for the purpose of NAS signalling connection establishment following fallback indication from lower layers during an ongoing procedure for MO IMS registration related signalling as defined in clause 4.5.5, is mapped to the access category of the MO IMS registration related signalling in order to derive an RRC establishment cause, but barring checks will be skipped for this access attempt.\\nNOTE 3:\tIf the UE selects a new PLMN, then the selected PLMN is used to check the membership; otherwise the UE uses the RPLMNor a PLMN equivalent to the RPLMN.\\nNOTE 4:\tThis includes the 5GMM connection management procedures triggered by the UE-initiated NAS transport procedure for transporting the MO SMS.\\nNOTE 5:\tThe UE configured for NAS signalling low priority is not supported in this release of specification. If a UE supporting both S1 mode and N1 mode is configured for NAS signalling low priority in S1 mode as specified in 3GPP TS 24.368 [17] or 3GPP TS 31.102 [22], the UE shall ignore the configuration for NAS signalling low priority when in N1 mode.\\nNOTE 6:\tIf the access category applicable for the access attempt is 1, then the UE shall additionally determine a second access category from the range 3 to 7. If more than one access category matches, the access category of the lowest rule number shall be chosen. The UE shall use the second access category only to derive an RRC establishment cause for the access attempt.\\nNOTE 7:\t\"EAB override\" does not apply, if the UE is not configured to allow overriding EAB (see the \"Override_ExtendedAccessBarring\" leaf of NAS configuration MO in 3GPP TS 24.368 [17] or 3GPP TS 31.102 [22]), or if NAS has not received an indication from the upper layers to override EAB and the UE does not have a PDU session that was established with EAB override.\\nNOTE 8:\tFor the definition of categories a, b and c associated with access category 1, see 3GPP TS 22.261 [3]. The categories associated with access category 1 are distinct from the categories a, b and c associated with EAB (see 3GPP TS 22.011 [1A]).\\nNOTE 9:\tThis includes:\\na)\tthe UE-initiated NAS transport procedure for transporting a mobile originated location\\n\trequest;\\nb)\tthe 5GMM connection management procedure triggered by a) above; and\\nc)\tNAS signalling connection recovery during an ongoing 5GC-MO-LR procedure.\\nNOTE 10:\tThis includes:\\na)\tthe UE-initiated NAS transport procedure for transporting a mobile originated signalling\\n\ttransaction towards the PCF;\\nb)\tthe 5GMM connection management procedure triggered by a) above; and\\nc)\tNAS signalling connection recovery during an ongoing UE-requested policy provisioning\tprocedure for V2XP, ProSeP or both (see 3GPP TS 24.587 [19B] and see 3GPP TS 24.554 [19E]). |  |  |  |"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "5.4.4.1", "section_title": "General", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.4.1-s1-c0001", "text": "The purpose of this procedure is to:\n\na)\tallow the AMF to update the UE configuration for access and mobility management-related parameters decided and provided by the AMF by providing new parameter information within the command;\n\nb)\trequest the UE to perform a registration procedure for mobility and periodic registration update towards the network to update access and mobility management-related parameters decided and provided by the AMF (see clause 5.5.1.3);\n\nc)\tdeliver the UAV authorization information to the UE, as described in 3GPP TS 23.256 [6AB]; or\n\nd)\tupdate the PEIPS assistance information in the UE (see clause 5.3.25).\n\nThis procedure is initiated by the network and can only be used when the UE has an established 5GMM context, and the UE is in 5GMM-CONNECTED mode. When the UE is in 5GMM-IDLE mode, the AMF may use the paging or notification procedure to initiate the generic UE configuration update procedure. The AMF can request a confirmation response in order to ensure that the parameter has been updated by the UE.\n\nThis procedure shall be initiated by the network to assign a new 5G-GUTI to the UE after:\n\na)\ta successful service request procedure invoked as a response to a paging request from the network and before the:\n\n1)\trelease of the N1 NAS signalling connection; or\n\n2)\tsuspension of the N1 NAS signalling connection due to user plane CIoT 5GS optimization i.e. before the UE and the AMF enter 5GMM-IDLE mode with suspend indication; or\n\nb)\tthe AMF receives an indication from the lower layers that it has received the NGAP UE context resume request message as specified in 3GPP TS 38.413 [31] for a UE in 5GMM-IDLE mode with suspend indication and this resumption is a response to a paging request from the network, and before the:"}]}
````


### Generated citations and resolved passages

- `[S1]` TS 24.501 V18.14.0 §5.3.3 Temporary identities (`ts-24.501-r18-v18.14.0-5.3.3-s1-c0002`)
````text
has three main components:

a)	the AMF set ID that uniquely identifies the AMF set within the AMF region;

b)	the AMF pointer that identifies one or more AMFs within the AMF set; and

c)	the 5G-TMSI.

A UE supporting N1 mode includes a valid 5G-GUTI, if any is available, in the REGISTRATION REQUEST and DEREGISTRATION REQUEST messages. In the SERVICE REQUEST message, the UE includes a valid 5G-S-TMSI as user identity. The AMF shall assign a new 5G-GUTI for a particular UE:

a)	during a successful initial registration procedure;

b)	during a successful registration procedure for mobility registration update;

c)	after a successful service request procedure invoked as a response to a paging request from the network and before the:

1)	release of the N1 NAS signalling connection; or

2)	suspension of the N1 NAS signalling connection due to user plane CIoT 5GS optimization i.e. before the UE and the AMF enter 5GMM-IDLE mode with suspend indication;

as specified in clause 5.4.4.1; and

d)	after the AMF receives an indication from the lower layers that it has received the NGAP UE context resume request message as specified in 3GPP TS 38.413 [31] for a UE in 5GMM-IDLE mode with suspend indication and this resumption is a response to a paging request from the network, and before the:

1)	release of the N1 NAS signalling connection; or

2)	suspension of the N1 NAS signalling connection due to user plane CIoT 5GS optimization i.e. before the UE and the AMF enter 5GMM-IDLE mode with suspend indication;

as specified in clause 5.4.4.1.
````


### Reviewer fields

-   Correctness (0--2): **1** --- The answer gives the required
    5G-S-TMSI but does not answer the missing AN signaling, N2 and N3
    connection details.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- The retrieved passages do not provide the
        CM-IDLE connection inventory requested; the answer correctly
        limits its conclusion to the supplied evidence.
    -   C2 \[supported\] --- "In the SERVICE REQUEST message, the UE
        includes a valid 5G-S-TMSI as user identity."
-   Fully supported claims / total claims: **2/2 (100%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S1\] \[supported\] --- §5.3.3 directly supports the valid
        5G-S-TMSI statement.
    -   No citation was returned for the evidence-gap statement; it is a
        description of the supplied context.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question; only the first part is missing from the
    retrieved context.
-   Unsupported information or fabricated citations: None.
-   Reviewer comments: Partial answer is appropriately cautious.
    Retrieve the TS 23.501 CM-IDLE passage for the absent AN
    signaling/N2/N3 connections.

## C08 — What subscriber identifier does SUCI conceal, which core function supports de-concealing it, and what does the UE send when the AMF requests SUCI and timer T3519 is not running?

Category: `transversal`

### Reference answer

SUCI contains the concealed SUPI. The UDM supports de-concealment. If IDENTITY REQUEST asks for SUCI and T3519 is not running, the UE generates a fresh SUCI and sends it in IDENTITY RESPONSE.

### Expected answer points

- SUCI contains the concealed SUPI. (`ts-23.501-r18-v18.12.0-5.9.2a-s1-c0001`)
- The UDM supports de-concealing SUCI. (`ts-23.501-r18-v18.12.0-6.2.7-s1-c0001`)
- If SUCI is requested and T3519 is not running, the UE sends a fresh SUCI in IDENTITY RESPONSE. (`ts-24.501-r18-v18.14.0-5.4.3.3-s1-c0001`)

### Expected citations

- TS 23.501 V18.12.0 §5.9.2a Subscription Concealed Identifier (`ts-23.501-r18-v18.12.0-5.9.2a-s1-c0001`)
- TS 23.501 V18.12.0 §6.2.7 UDM (`ts-23.501-r18-v18.12.0-6.2.7-s1-c0001`)
- TS 24.501 V18.14.0 §5.4.3.3 Identification response by the UE (`ts-24.501-r18-v18.14.0-5.4.3.3-s1-c0001`)

### Actual generated answer


````text
The SUCI conceals the 5G subscription permanent identifier (SUPI) [S1]. When the AMF requests a SUCI and timer T3519 is not running, the UE shall generate a fresh SUCI, send an IDENTITY RESPONSE message containing that SUCI, start timer T3519 and store the sent SUCI value [S5]. The specification text does not identify the core network function that performs the de‑concealing of the SUCI.

The retrieved 3GPP evidence is insufficient to answer this question fully.
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `C08`.

- Reranked 1: `ts-24.501-r18-v18.14.0-5.3.2-s1-c0001`
````text
A globally unique permanent identity, the 5G subscription permanent identifier (SUPI), is allocated to each subscriber for 5GS-based services. The IMSI, the network specific identifier, the GCI and the GLI are valid SUPI types. When the SUPI contains a network specific identifier, a GCI or a GLI, it shall take the form of a network access identifier (NAI). When the UE performs initial registration for onboarding services in SNPN or is registered for onboarding services in SNPN, the SUPI contains the onboarding SUPI derived from the default UE credentials for primary authentication. The UE derives the onboarding SUPI before or during the initial registration for onboarding services in SNPN and uses the derived onboarding SUPI in the initial registration for onboarding services in SNPN and while registered for onboarding services in SNPN.

The structure of the SUPI and its derivatives are specified in 3GPP TS 23.003 [4].

The UE provides the SUPI to the network in concealed form. The SUCI is a privacy preserving identifier containing the concealed SUPI. When the SUPI contains a network specific identifier, a GCI or a GLI, the SUCI shall take the form of an NAI as specified in 3GPP TS 23.003 [4].

A UE supporting N1 mode includes a SUCI:

a)	in the REGISTRATION REQUEST message when the UE is attempting initial registration procedure and a valid 5G-GUTI is not available;

b)	in the IDENTITY RESPONSE message, if the SUCI is requested by the network during the identification procedure; and

c)	in the DEREGISTRATION REQUEST message when the UE initiates a de-registration procedure and a valid 5G-GUTI is not available.

If the UE uses the "null-scheme" as specified in 3GPP TS 33.501 [24] to generate a SUCI, the SUCI contains the unconcealed SUPI.

When:
````


- Reranked 2: `ts-24.501-r18-v18.14.0-5.5.1.2.2-s1-c0005`
````text
for onboarding services in SNPN, an onboarding SUCI shall be included in the 5GS mobile identity IE.

NOTE 2:	The AMF in ON-SNPN uses the onboarding SUCI as specified in 3GPP TS 23.501 [8].

If the SUCI is included in the 5GS mobile identity IE and the timer T3519 is not running, the UE shall start timer T3519 and store the value of the SUCI sent in the REGISTRATION REQUEST message. The UE shall include the stored SUCI in the REGISTRATION REQUEST message while timer T3519 is running.

If the UE is operating in the dual-registration mode and it is in EMM state EMM-REGISTERED, the UE shall include the UE status IE with the EMM registration status set to "UE is in EMM-REGISTERED state".

NOTE 3:	Inclusion of the UE status IE with this setting corresponds to the indication that the UE is "moving from EPC" as specified in 3GPP TS 23.502 [9].

NOTE 4:	The value of the 5GMM registration status included by the UE in the UE status IE is not used by the AMF.

If the last visited registered TAI is available, the UE shall include the last visited registered TAI in the REGISTRATION REQUEST message.

NOTE 5:	The AMF can use the last visited registered TAI included in the REGISTRATION REQUEST message, if available, in the procedure of slice-based N3IWF selection as specified in 3GPP TS 23.502 [9] when the registration procedure is performed over non-3gpp access.
````


- Reranked 3: `ts-24.501-r18-v18.14.0-5.5.2.2.2-s1-c0001`
````text
When the DEREGISTRATION REQUEST message is received by the AMF, the AMF shall send a DEREGISTRATION ACCEPT message to the UE, if the De-registration type IE does not indicate "switch off". Otherwise, the procedure is completed when the AMF receives the DEREGISTRATION REQUEST message.

The UE, when receiving the DEREGISTRATION ACCEPT message, shall stop timer T3521, stop timer T3519 if running, and delete any stored SUCI.
````


- Reranked 4: `ts-23.501-r18-v18.12.0-5.9.2a-s1-c0001`
````text
The Subscription Concealed Identifier (SUCI) is a privacy preserving identifier containing the concealed SUPI. It is specified in TS 33.501 [29].

The usage of SUCI for W-5GAN access is further specified in TS 23.316 [84].
````


- Reranked 5: `ts-24.501-r18-v18.14.0-5.4.3.3-s1-c0001`
````text
A UE shall be ready to respond to an IDENTITY REQUEST message at any time whilst in 5GMM-CONNECTED mode.

Upon receipt of the IDENTITY REQUEST message:

a)	if the Identity type IE in the IDENTITY REQUEST message is not set to "SUCI", the UE shall send an IDENTITY RESPONSE message to the network. The IDENTITY RESPONSE message shall contain the identification parameters as requested by the network; and

b)	if the Identity type IE in the IDENTITY REQUEST message is set to "SUCI", the UE shall:

1)	if timer T3519 is not running, generate a fresh SUCI as specified in 3GPP TS 33.501 [24], send an IDENTITY RESPONSE message with the SUCI, start timer T3519 and store the value of the SUCI sent in the IDENTITY RESPONSE message; and

2)	if timer T3519 is running, send an IDENTITY RESPONSE message with the stored SUCI.
````


### Exact context sent to Groq


````text
{"question": "What subscriber identifier does SUCI conceal, which core function supports de-concealing it, and what does the UE send when the AMF requests SUCI and timer T3519 is not running?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "5.3.2", "section_title": "Permanent identifiers", "chunk_id": "ts-24.501-r18-v18.14.0-5.3.2-s1-c0001", "text": "A globally unique permanent identity, the 5G subscription permanent identifier (SUPI), is allocated to each subscriber for 5GS-based services. The IMSI, the network specific identifier, the GCI and the GLI are valid SUPI types. When the SUPI contains a network specific identifier, a GCI or a GLI, it shall take the form of a network access identifier (NAI). When the UE performs initial registration for onboarding services in SNPN or is registered for onboarding services in SNPN, the SUPI contains the onboarding SUPI derived from the default UE credentials for primary authentication. The UE derives the onboarding SUPI before or during the initial registration for onboarding services in SNPN and uses the derived onboarding SUPI in the initial registration for onboarding services in SNPN and while registered for onboarding services in SNPN.\n\nThe structure of the SUPI and its derivatives are specified in 3GPP TS 23.003 [4].\n\nThe UE provides the SUPI to the network in concealed form. The SUCI is a privacy preserving identifier containing the concealed SUPI. When the SUPI contains a network specific identifier, a GCI or a GLI, the SUCI shall take the form of an NAI as specified in 3GPP TS 23.003 [4].\n\nA UE supporting N1 mode includes a SUCI:\n\na)\tin the REGISTRATION REQUEST message when the UE is attempting initial registration procedure and a valid 5G-GUTI is not available;\n\nb)\tin the IDENTITY RESPONSE message, if the SUCI is requested by the network during the identification procedure; and\n\nc)\tin the DEREGISTRATION REQUEST message when the UE initiates a de-registration procedure and a valid 5G-GUTI is not available.\n\nIf the UE uses the \"null-scheme\" as specified in 3GPP TS 33.501 [24] to generate a SUCI, the SUCI contains the unconcealed SUPI.\n\nWhen:"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "5.5.1.2.2", "section_title": "Initial registration initiation", "chunk_id": "ts-24.501-r18-v18.14.0-5.5.1.2.2-s1-c0005", "text": "for onboarding services in SNPN, an onboarding SUCI shall be included in the 5GS mobile identity IE.\n\nNOTE 2:\tThe AMF in ON-SNPN uses the onboarding SUCI as specified in 3GPP TS 23.501 [8].\n\nIf the SUCI is included in the 5GS mobile identity IE and the timer T3519 is not running, the UE shall start timer T3519 and store the value of the SUCI sent in the REGISTRATION REQUEST message. The UE shall include the stored SUCI in the REGISTRATION REQUEST message while timer T3519 is running.\n\nIf the UE is operating in the dual-registration mode and it is in EMM state EMM-REGISTERED, the UE shall include the UE status IE with the EMM registration status set to \"UE is in EMM-REGISTERED state\".\n\nNOTE 3:\tInclusion of the UE status IE with this setting corresponds to the indication that the UE is \"moving from EPC\" as specified in 3GPP TS 23.502 [9].\n\nNOTE 4:\tThe value of the 5GMM registration status included by the UE in the UE status IE is not used by the AMF.\n\nIf the last visited registered TAI is available, the UE shall include the last visited registered TAI in the REGISTRATION REQUEST message.\n\nNOTE 5:\tThe AMF can use the last visited registered TAI included in the REGISTRATION REQUEST message, if available, in the procedure of slice-based N3IWF selection as specified in 3GPP TS 23.502 [9] when the registration procedure is performed over non-3gpp access."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "5.5.2.2.2", "section_title": "UE-initiated de-registration procedure completion", "chunk_id": "ts-24.501-r18-v18.14.0-5.5.2.2.2-s1-c0001", "text": "When the DEREGISTRATION REQUEST message is received by the AMF, the AMF shall send a DEREGISTRATION ACCEPT message to the UE, if the De-registration type IE does not indicate \"switch off\". Otherwise, the procedure is completed when the AMF receives the DEREGISTRATION REQUEST message.\n\nThe UE, when receiving the DEREGISTRATION ACCEPT message, shall stop timer T3521, stop timer T3519 if running, and delete any stored SUCI."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S4", "section_number": "5.9.2a", "section_title": "Subscription Concealed Identifier", "chunk_id": "ts-23.501-r18-v18.12.0-5.9.2a-s1-c0001", "text": "The Subscription Concealed Identifier (SUCI) is a privacy preserving identifier containing the concealed SUPI. It is specified in TS 33.501 [29].\n\nThe usage of SUCI for W-5GAN access is further specified in TS 23.316 [84]."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S5", "section_number": "5.4.3.3", "section_title": "Identification response by the UE", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.3.3-s1-c0001", "text": "A UE shall be ready to respond to an IDENTITY REQUEST message at any time whilst in 5GMM-CONNECTED mode.\n\nUpon receipt of the IDENTITY REQUEST message:\n\na)\tif the Identity type IE in the IDENTITY REQUEST message is not set to \"SUCI\", the UE shall send an IDENTITY RESPONSE message to the network. The IDENTITY RESPONSE message shall contain the identification parameters as requested by the network; and\n\nb)\tif the Identity type IE in the IDENTITY REQUEST message is set to \"SUCI\", the UE shall:\n\n1)\tif timer T3519 is not running, generate a fresh SUCI as specified in 3GPP TS 33.501 [24], send an IDENTITY RESPONSE message with the SUCI, start timer T3519 and store the value of the SUCI sent in the IDENTITY RESPONSE message; and\n\n2)\tif timer T3519 is running, send an IDENTITY RESPONSE message with the stored SUCI."}]}
````


### Generated citations and resolved passages

- `[S1]` TS 24.501 V18.14.0 §5.3.2 Permanent identifiers (`ts-24.501-r18-v18.14.0-5.3.2-s1-c0001`)
````text
A globally unique permanent identity, the 5G subscription permanent identifier (SUPI), is allocated to each subscriber for 5GS-based services. The IMSI, the network specific identifier, the GCI and the GLI are valid SUPI types. When the SUPI contains a network specific identifier, a GCI or a GLI, it shall take the form of a network access identifier (NAI). When the UE performs initial registration for onboarding services in SNPN or is registered for onboarding services in SNPN, the SUPI contains the onboarding SUPI derived from the default UE credentials for primary authentication. The UE derives the onboarding SUPI before or during the initial registration for onboarding services in SNPN and uses the derived onboarding SUPI in the initial registration for onboarding services in SNPN and while registered for onboarding services in SNPN.

The structure of the SUPI and its derivatives are specified in 3GPP TS 23.003 [4].

The UE provides the SUPI to the network in concealed form. The SUCI is a privacy preserving identifier containing the concealed SUPI. When the SUPI contains a network specific identifier, a GCI or a GLI, the SUCI shall take the form of an NAI as specified in 3GPP TS 23.003 [4].

A UE supporting N1 mode includes a SUCI:

a)	in the REGISTRATION REQUEST message when the UE is attempting initial registration procedure and a valid 5G-GUTI is not available;

b)	in the IDENTITY RESPONSE message, if the SUCI is requested by the network during the identification procedure; and

c)	in the DEREGISTRATION REQUEST message when the UE initiates a de-registration procedure and a valid 5G-GUTI is not available.

If the UE uses the "null-scheme" as specified in 3GPP TS 33.501 [24] to generate a SUCI, the SUCI contains the unconcealed SUPI.

When:
````


- `[S5]` TS 24.501 V18.14.0 §5.4.3.3 Identification response by the UE (`ts-24.501-r18-v18.14.0-5.4.3.3-s1-c0001`)
````text
A UE shall be ready to respond to an IDENTITY REQUEST message at any time whilst in 5GMM-CONNECTED mode.

Upon receipt of the IDENTITY REQUEST message:

a)	if the Identity type IE in the IDENTITY REQUEST message is not set to "SUCI", the UE shall send an IDENTITY RESPONSE message to the network. The IDENTITY RESPONSE message shall contain the identification parameters as requested by the network; and

b)	if the Identity type IE in the IDENTITY REQUEST message is set to "SUCI", the UE shall:

1)	if timer T3519 is not running, generate a fresh SUCI as specified in 3GPP TS 33.501 [24], send an IDENTITY RESPONSE message with the SUCI, start timer T3519 and store the value of the SUCI sent in the IDENTITY RESPONSE message; and

2)	if timer T3519 is running, send an IDENTITY RESPONSE message with the stored SUCI.
````


### Reviewer fields

-   Correctness (0--2): **1** --- Correctly identifies the concealed
    SUPI and the UE's fresh-SUCI response, but does not identify the UDM
    as the function supporting de-concealment.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- SUCI is described as "a privacy preserving
        identifier containing the concealed SUPI."
    -   C2 \[supported\] --- With SUCI requested and T3519 not running,
        the UE generates a fresh SUCI and sends it in IDENTITY RESPONSE;
        the excerpt also supports starting T3519 and storing the value.
    -   C3 \[supported\] --- The supplied context does not contain the
        UDM de-concealment role, so the answer accurately describes that
        evidence gap rather than inventing a function.
-   Fully supported claims / total claims: **3/3 (100%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S1\] \[supported\] --- Supports the concealed-SUPI definition.
    -   \[S5\] \[supported\] --- §5.4.3.3 supports the fresh SUCI,
        IDENTITY RESPONSE, T3519 and storage behavior.
    -   No citation supports the missing UDM point because no UDM
        passage was retrieved.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question; the UDM subpart is a retrieval gap.
-   Unsupported information or fabricated citations: None.
-   Reviewer comments: A good partial answer. Retrieve the TS 23.501 UDM
    functionality passage to complete the de-concealment part.

## C09 — May the AMF create the UE’s Registration Area based on LADN availability, and which optional IE and IEI in CONFIGURATION UPDATE COMMAND convey LADN information to the UE?

Category: `transversal`

### Reference answer

TS 23.501 says the AMF shall not create the Registration Area based on LADN availability. The optional LADN information IE has IEI `0x79`.

### Expected answer points

- The AMF shall not create the Registration Area based on LADN availability. (`ts-23.501-r18-v18.12.0-5.6.5-s1-c0002`)
- CONFIGURATION UPDATE COMMAND lists the optional LADN information IE with IEI 0x79. (`ts-24.501-r18-v18.14.0-8.2.19.1-s1-c0002`)

### Expected citations

- TS 23.501 V18.12.0 §5.6.5 Support for Local Area Data Network (`ts-23.501-r18-v18.12.0-5.6.5-s1-c0002`)
- TS 24.501 V18.14.0 §8.2.19.1 Message definition (`ts-24.501-r18-v18.14.0-8.2.19.1-s1-c0002`)

### Actual generated answer


````text
The AMF is allowed to create the UE’s Registration Area from the LADN service area when the UE does not support LADN per DNN and S‑NSSAI, the UE is subscribed to the LADN DNN for a single S‑NSSAI only, and the AMF only has the extended LADN information; in that case the AMF may decide to provide the LADN service area as the LADN information and include it in the CONFIGURATION UPDATE COMMAND message [S3].

The optional information element that carries the LADN information in a CONFIGURATION UPDATE COMMAND is the LADN information IE (identified by its IEI) – the AMF shall include the LADN information in this IE when it needs to update the LADN information, and may include it when it decides to create the Registration Area as described above [S3].
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `C09`.

- Reranked 1: `ts-24.501-r18-v18.14.0-5.5.1.3.4-s1-c0063`
````text
If:

-	the UE does not support LADN per DNN and S-NSSAI;

-	the UE is subscribed to the LADN DNN for a single S-NSSAI only; and

-	the AMF has the extended LADN information but no LADN information;

the AMF may decide to provide the LADN service area for that LADN DNN of the extended LADN information as the LADN information and include the LADN information in the LADN information IE of the REGISTRATION ACCEPT message.

NOTE 15A:	If the LADN service area is configured per DNN and S-NSSAI, in order to serve the UEs that do not support LADN per DNN and S-NSSAI, it is recommended that the LADN DNN is only served by a single S-NSSAI.

NOTE 15B:	In case of the UE is subscribed to the LADN DNN for multiple S-NSSAIs, the AMF can treat this as no extended LADN information is available.

If the UE does not support LADN per DNN and S-NSSAI and the AMF has neither the LADN information nor the extended LADN information, the AMF shall not provide any LADN information to the UE.

If the AMF does not include:

-	the LADN information IE; or

-	the Extended LADN information IE in the Registration accept type 6 IE container IE,

in the REGISTRATION ACCEPT message during registration procedure for mobility and periodic registration update, the UE shall delete its old LADN information or old extended LADN information respectively.

If the PDU session status IE is included in the REGISTRATION ACCEPT message:
````


- Reranked 2: `ts-24.501-r18-v18.14.0-5.5.1.2.4-s1-c0010`
````text
provide the LADN service area for that LADN DNN of the extended LADN information as the LADN information and include the LADN information in the LADN information IE of the REGISTRATION ACCEPT message.

NOTE 5A:	If the LADN service area is configured per DNN and S-NSSAI, in order to serve the UEs that do not support LADN per DNN and S-NSSAI, it is recommended that the LADN DNN is only served by a single S-NSSAI.

NOTE 5B:	For the case when the UE is subscribed to the LADN DNN for multiple S-NSSAIs, the AMF can treat this as no extended LADN information is available.

If the UE does not support LADN per DNN and S-NSSAI and the AMF has neither the LADN information nor the extended LADN information, the AMF shall not provide any LADN information to the UE.

The UE, upon receiving the REGISTRATION ACCEPT message with the LADN information, shall store the received LADN information. The UE, upon receiving the REGISTRATION ACCEPT message with the Extended LADN information in the Registration accept type 6 IE container IE, shall store the received extended LADN information. If there exists one or more LADN DNNs which are included in the LADN indication IE of the REGISTRATION REQUEST message and are not included in the LADN information IE and Extended LADN information IE in the Registration accept type 6 IE container IE of the REGISTRATION ACCEPT message, the UE considers such LADN DNNs as not available in the current registration area.

The 5G-GUTI reallocation shall be part of the initial registration procedure. During the initial registration procedure, if the AMF has not allocated a new 5G-GUTI by the generic UE configuration update procedure, the AMF shall include in the REGISTRATION ACCEPT message the new assigned 5G-GUTI together with the assigned TAI list.
````


- Reranked 3: `ts-24.501-r18-v18.14.0-5.4.4.2-s1-c0011`
````text
AMF shall provide the updated allowed NSSAI and partially allowed NSSAI, if available, excluding the replaced S-NSSAI, if included, in the allowed NSSAI or partially allowed NSSAI in the CONFIGURATION UPDATE COMMAND message.

If the UE supports partial network slice and the AMF needs to update the partially allowed NSSAI, partially rejected NSSAI or both, then the AMF shall include the Partially allowed NSSAI IE, the Partially rejected NSSAI IE or both, in the CONFIGURATION UPDATE COMMAND message.

If the UE supports network slice usage control and the AMF needs to update the on-demand NSSAI, the AMF shall include the On-demand NSSAI IE in the CONFIGURATION UPDATE COMMAND message.

If the AMF needs to update the LADN information, the AMF shall include the LADN information in the LADN information IE of the CONFIGURATION UPDATE COMMAND message.

If the UE supports LADN per DNN and S-NSSAI and the AMF needs to update the extended LADN information, the AMF shall include the extended LADN information in the Extended LADN information IE of the CONFIGURATION UPDATE COMMAND message.

If:

-	the UE does not support LADN per DNN and S-NSSAI;

-	the UE is subscribed to the LADN DNN for a single S-NSSAI only; and

-	the AMF only has the extended LADN information;

the AMF may decide to provide the LADN service area for that LADN DNN of the extended LADN information as the LADN information and include the LADN information in the LADN information IE of the CONFIGURATION UPDATE COMMAND message.

NOTE 3C:	If the LADN service area is configured per DNN and S-NSSAI, in order to serve the UEs that do not support LADN per DNN and S-NSSAI, it is recommended that the LADN DNN is only served by a single S-NSSAI.
````


- Reranked 4: `ts-24.501-r18-v18.14.0-5.4.4.2-s1-c0012`
````text
the LADN service area is configured per DNN and S-NSSAI, in order to serve the UEs that do not support LADN per DNN and S-NSSAI, it is recommended that the LADN DNN is only served by a single S-NSSAI.

NOTE 3D:	In case of the UE is subscribed to the LADN DNN for multiple S-NSSAIs, the AMF can treat this as no extended LADN information is available.

NOTE 3E:	The AMF allocates the LADN service area and the TAI list associated with the S-NSSAI in the partially allowed NSSAI independently, if applicable.

If the UE does not support LADN per DNN and S-NSSAI and the AMF has neither the LADN information nor the extended LADN information, the AMF shall not provide any LADN information to the UE.

If the AMF needs to update the "CAG information list", the AMF shall include the CAG information list IE or the Extended CAG information list IE in the CONFIGURATION UPDATE COMMAND message.

NOTE 4:	If the UE supports extended CAG information list, the CAG information list can be included either in the CAG information list IE or Extended CAG information list IE.

If the UE does not support extended CAG information list, the CAG information list shall not be included in the Extended CAG information list IE.

If the AMF needs to update the "CAG information list", the UE has an emergency PDU session, and the AMF can determine that the UE is in

a)	a CAG cell and none of the CAG-ID(s) supported by the CAG cell is authorized based on the "allowed CAG list" for the current PLMN in the updated "CAG information list"; or

b)	a non-CAG cell and the entry for the current PLMN in the updated "CAG information list" includes an "indication that the UE is only allowed to access 5GS via CAG cells";

the AMF may indicate to the SMF to perform a local release of:
````


- Reranked 5: `ts-24.501-r18-v18.14.0-5.5.1.2.4-s1-c0009`
````text
on the network determined unavailability period duration, a network determined start of the unavailability period or a discontinuous coverage maximum time offset value or any combination of them.

The AMF shall include the LADN information which consists of the determined LADN DNNs for the UE and LADN service area(s) available in the current registration area in the LADN information IE of the REGISTRATION ACCEPT message.

If the UE has set the LADN-DS bit to "LADN per DNN and S-NSSAI supported" in the 5GMM capability IE of the REGISTRATION REQUEST message and the extended LADN information is available for the UE, the AMF shall include the extended LADN information which consists of the determined LADN DNNs for the UE, the S-NSSAIs associated with the determined LADN DNNs for the UE and in the allowed NSSAI or partially allowed NSSAI, and LADN service area(s) available in the current registration area in the Extended LADN information IE in the Registration accept type 6 IE container IE of the REGISTRATION ACCEPT message.

NOTE 5A0:	The AMF allocates the LADN service area and the TAI list associated with the S-NSSAI in the partially allowed NSSAI independently, if applicable.

If:

a)	the UE does not support LADN per DNN and S-NSSAI;

b)	the UE is subscribed to the LADN DNN for a single S-NSSAI only; and

c)	the AMF has the extended LADN information but no LADN information;

the AMF may decide to provide the LADN service area for that LADN DNN of the extended LADN information as the LADN information and include the LADN information in the LADN information IE of the REGISTRATION ACCEPT message.
````


### Exact context sent to Groq


````text
{"question": "May the AMF create the UE’s Registration Area based on LADN availability, and which optional IE and IEI in CONFIGURATION UPDATE COMMAND convey LADN information to the UE?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "5.5.1.3.4", "section_title": "Mobility and periodic registration update accepted by the network", "chunk_id": "ts-24.501-r18-v18.14.0-5.5.1.3.4-s1-c0063", "text": "If:\n\n-\tthe UE does not support LADN per DNN and S-NSSAI;\n\n-\tthe UE is subscribed to the LADN DNN for a single S-NSSAI only; and\n\n-\tthe AMF has the extended LADN information but no LADN information;\n\nthe AMF may decide to provide the LADN service area for that LADN DNN of the extended LADN information as the LADN information and include the LADN information in the LADN information IE of the REGISTRATION ACCEPT message.\n\nNOTE 15A:\tIf the LADN service area is configured per DNN and S-NSSAI, in order to serve the UEs that do not support LADN per DNN and S-NSSAI, it is recommended that the LADN DNN is only served by a single S-NSSAI.\n\nNOTE 15B:\tIn case of the UE is subscribed to the LADN DNN for multiple S-NSSAIs, the AMF can treat this as no extended LADN information is available.\n\nIf the UE does not support LADN per DNN and S-NSSAI and the AMF has neither the LADN information nor the extended LADN information, the AMF shall not provide any LADN information to the UE.\n\nIf the AMF does not include:\n\n-\tthe LADN information IE; or\n\n-\tthe Extended LADN information IE in the Registration accept type 6 IE container IE,\n\nin the REGISTRATION ACCEPT message during registration procedure for mobility and periodic registration update, the UE shall delete its old LADN information or old extended LADN information respectively.\n\nIf the PDU session status IE is included in the REGISTRATION ACCEPT message:"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "5.5.1.2.4", "section_title": "Initial registration accepted by the network", "chunk_id": "ts-24.501-r18-v18.14.0-5.5.1.2.4-s1-c0010", "text": "provide the LADN service area for that LADN DNN of the extended LADN information as the LADN information and include the LADN information in the LADN information IE of the REGISTRATION ACCEPT message.\n\nNOTE 5A:\tIf the LADN service area is configured per DNN and S-NSSAI, in order to serve the UEs that do not support LADN per DNN and S-NSSAI, it is recommended that the LADN DNN is only served by a single S-NSSAI.\n\nNOTE 5B:\tFor the case when the UE is subscribed to the LADN DNN for multiple S-NSSAIs, the AMF can treat this as no extended LADN information is available.\n\nIf the UE does not support LADN per DNN and S-NSSAI and the AMF has neither the LADN information nor the extended LADN information, the AMF shall not provide any LADN information to the UE.\n\nThe UE, upon receiving the REGISTRATION ACCEPT message with the LADN information, shall store the received LADN information. The UE, upon receiving the REGISTRATION ACCEPT message with the Extended LADN information in the Registration accept type 6 IE container IE, shall store the received extended LADN information. If there exists one or more LADN DNNs which are included in the LADN indication IE of the REGISTRATION REQUEST message and are not included in the LADN information IE and Extended LADN information IE in the Registration accept type 6 IE container IE of the REGISTRATION ACCEPT message, the UE considers such LADN DNNs as not available in the current registration area.\n\nThe 5G-GUTI reallocation shall be part of the initial registration procedure. During the initial registration procedure, if the AMF has not allocated a new 5G-GUTI by the generic UE configuration update procedure, the AMF shall include in the REGISTRATION ACCEPT message the new assigned 5G-GUTI together with the assigned TAI list."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "5.4.4.2", "section_title": "Generic UE configuration update procedure initiated by the network", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.4.2-s1-c0011", "text": "AMF shall provide the updated allowed NSSAI and partially allowed NSSAI, if available, excluding the replaced S-NSSAI, if included, in the allowed NSSAI or partially allowed NSSAI in the CONFIGURATION UPDATE COMMAND message.\n\nIf the UE supports partial network slice and the AMF needs to update the partially allowed NSSAI, partially rejected NSSAI or both, then the AMF shall include the Partially allowed NSSAI IE, the Partially rejected NSSAI IE or both, in the CONFIGURATION UPDATE COMMAND message.\n\nIf the UE supports network slice usage control and the AMF needs to update the on-demand NSSAI, the AMF shall include the On-demand NSSAI IE in the CONFIGURATION UPDATE COMMAND message.\n\nIf the AMF needs to update the LADN information, the AMF shall include the LADN information in the LADN information IE of the CONFIGURATION UPDATE COMMAND message.\n\nIf the UE supports LADN per DNN and S-NSSAI and the AMF needs to update the extended LADN information, the AMF shall include the extended LADN information in the Extended LADN information IE of the CONFIGURATION UPDATE COMMAND message.\n\nIf:\n\n-\tthe UE does not support LADN per DNN and S-NSSAI;\n\n-\tthe UE is subscribed to the LADN DNN for a single S-NSSAI only; and\n\n-\tthe AMF only has the extended LADN information;\n\nthe AMF may decide to provide the LADN service area for that LADN DNN of the extended LADN information as the LADN information and include the LADN information in the LADN information IE of the CONFIGURATION UPDATE COMMAND message.\n\nNOTE 3C:\tIf the LADN service area is configured per DNN and S-NSSAI, in order to serve the UEs that do not support LADN per DNN and S-NSSAI, it is recommended that the LADN DNN is only served by a single S-NSSAI."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S4", "section_number": "5.4.4.2", "section_title": "Generic UE configuration update procedure initiated by the network", "chunk_id": "ts-24.501-r18-v18.14.0-5.4.4.2-s1-c0012", "text": "the LADN service area is configured per DNN and S-NSSAI, in order to serve the UEs that do not support LADN per DNN and S-NSSAI, it is recommended that the LADN DNN is only served by a single S-NSSAI.\n\nNOTE 3D:\tIn case of the UE is subscribed to the LADN DNN for multiple S-NSSAIs, the AMF can treat this as no extended LADN information is available.\n\nNOTE 3E:\tThe AMF allocates the LADN service area and the TAI list associated with the S-NSSAI in the partially allowed NSSAI independently, if applicable.\n\nIf the UE does not support LADN per DNN and S-NSSAI and the AMF has neither the LADN information nor the extended LADN information, the AMF shall not provide any LADN information to the UE.\n\nIf the AMF needs to update the \"CAG information list\", the AMF shall include the CAG information list IE or the Extended CAG information list IE in the CONFIGURATION UPDATE COMMAND message.\n\nNOTE 4:\tIf the UE supports extended CAG information list, the CAG information list can be included either in the CAG information list IE or Extended CAG information list IE.\n\nIf the UE does not support extended CAG information list, the CAG information list shall not be included in the Extended CAG information list IE.\n\nIf the AMF needs to update the \"CAG information list\", the UE has an emergency PDU session, and the AMF can determine that the UE is in\n\na)\ta CAG cell and none of the CAG-ID(s) supported by the CAG cell is authorized based on the \"allowed CAG list\" for the current PLMN in the updated \"CAG information list\"; or\n\nb)\ta non-CAG cell and the entry for the current PLMN in the updated \"CAG information list\" includes an \"indication that the UE is only allowed to access 5GS via CAG cells\";\n\nthe AMF may indicate to the SMF to perform a local release of:"}]}
````


### Generated citations and resolved passages

- `[S3]` TS 24.501 V18.14.0 §5.4.4.2 Generic UE configuration update procedure initiated by the network (`ts-24.501-r18-v18.14.0-5.4.4.2-s1-c0011`)
````text
AMF shall provide the updated allowed NSSAI and partially allowed NSSAI, if available, excluding the replaced S-NSSAI, if included, in the allowed NSSAI or partially allowed NSSAI in the CONFIGURATION UPDATE COMMAND message.

If the UE supports partial network slice and the AMF needs to update the partially allowed NSSAI, partially rejected NSSAI or both, then the AMF shall include the Partially allowed NSSAI IE, the Partially rejected NSSAI IE or both, in the CONFIGURATION UPDATE COMMAND message.

If the UE supports network slice usage control and the AMF needs to update the on-demand NSSAI, the AMF shall include the On-demand NSSAI IE in the CONFIGURATION UPDATE COMMAND message.

If the AMF needs to update the LADN information, the AMF shall include the LADN information in the LADN information IE of the CONFIGURATION UPDATE COMMAND message.

If the UE supports LADN per DNN and S-NSSAI and the AMF needs to update the extended LADN information, the AMF shall include the extended LADN information in the Extended LADN information IE of the CONFIGURATION UPDATE COMMAND message.

If:

-	the UE does not support LADN per DNN and S-NSSAI;

-	the UE is subscribed to the LADN DNN for a single S-NSSAI only; and

-	the AMF only has the extended LADN information;

the AMF may decide to provide the LADN service area for that LADN DNN of the extended LADN information as the LADN information and include the LADN information in the LADN information IE of the CONFIGURATION UPDATE COMMAND message.

NOTE 3C:	If the LADN service area is configured per DNN and S-NSSAI, in order to serve the UEs that do not support LADN per DNN and S-NSSAI, it is recommended that the LADN DNN is only served by a single S-NSSAI.
````


### Reviewer fields

-   Correctness (0--2): **1** --- The answer identifies the LADN
    information IE, but incorrectly interprets LADN service-area
    information as permission to create the Registration Area and omits
    IEI `0x79`.
-   Faithfulness (claim, label, evidence):
    -   C1 \[unsupported\] --- The retrieved passage says the AMF may
        provide a LADN service area as LADN information under specified
        UE/subscription conditions; it does not say the AMF may create
        the Registration Area based on LADN availability.
    -   C2 \[supported\] --- The AMF includes LADN information in the
        LADN information IE of CONFIGURATION UPDATE COMMAND when
        updating LADN information.
    -   C3 \[supported\] --- The conditional case about providing
        extended LADN service-area information as LADN information is
        stated in the retrieved passage.
-   Fully supported claims / total claims: **2/3 (67%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S3\] \[partially supported\] --- It supports the LADN
        information IE and its use in CONFIGURATION UPDATE COMMAND, but
        not the Registration Area conclusion or IEI `0x79`.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: The Registration
    Area conclusion is unsupported and conflicts with the expected
    architecture rule; IEI `0x79` is missing.
-   Reviewer comments: Do not conflate the LADN service area/LADN
    information with the UE's Registration Area. Retrieve TS 23.501
    §5.6.5 and the CONFIGURATION UPDATE COMMAND message table.

## C10 — In this release, which PDU session types can use SSC mode 3, and how does an anchor change preserve connectivity to the same data network? What is the defined NAS code for SSC mode 3 in bits 3 through 1?

Category: `transversal`

### Reference answer

It applies to IP PDU sessions (IPv4, IPv6, or IPv4v6). The new connectivity to the same DN can be established before old connectivity is released. The defined code is `011`.

### Expected answer points

- SSC mode 3 applies to IP PDU sessions (IPv4, IPv6, or IPv4v6). (`ts-23.501-r18-v18.12.0-5.6.9.2.3-s1-c0001`)
- For the same DN, connectivity through the new anchor can be established before releasing connectivity through the old anchor. (`ts-23.501-r18-v18.12.0-5.6.9.2.3-s1-c0001`)
- The defined NAS code is 011 in bit order 3 to 1. (`ts-24.501-r18-v18.14.0-9.11.4.16-s1-c0004`)

### Expected citations

- TS 23.501 V18.12.0 §5.6.9.2.3 SSC Mode 3 (`ts-23.501-r18-v18.12.0-5.6.9.2.3-s1-c0001`)
- TS 24.501 V18.14.0 §9.11.4.16 SSC mode (`ts-24.501-r18-v18.14.0-9.11.4.16-s1-c0004`)

### Actual generated answer


````text
In this Release, SSC mode 3 is applicable only to IP‑type PDU Sessions (i.e., IPv4, IPv6 or IPv4v6) and may be used over any access type [S1]. When a change of PDU Session Anchor is triggered, the network first establishes UE connectivity via a new PDU Session Anchor to the same data network and only after that releases the connectivity to the previous anchor, thereby preserving service continuity; the old IP address/prefix is retained for a period indicated to the UE via NAS signalling or Router Advertisement before being released [S1]. The specification does not provide a defined NAS cause code value for SSC mode 3 in bits 3‑through‑1.

The retrieved 3GPP evidence is insufficient to answer this question fully.
````


- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `C10`.

- Reranked 1: `ts-23.501-r18-v18.12.0-5.6.9.2.3-s1-c0001`
````text
For PDU Session of SSC mode 3, the network allows the establishment of UE connectivity via a new PDU Session Anchor to the same data network before connectivity between the UE and the previous PDU Session Anchor is released. When trigger conditions apply, the network decides whether to select a PDU Session Anchor UPF suitable for the UE's new conditions (e.g. point of attachment to the network).

In this Release of specification, SSC mode 3 only applies to IP PDU Session type and to any access type.

In the case of a PDU Session of IPv4 or IPv6 or IPv4v6 type, during the procedure of change of PDU Session Anchor, the following applies:

a.	For a PDU Session of IPv6 type, the new IP prefix anchored on the new PDU Session Anchor may be allocated within the same PDU Session (relying on IPv6 multi-homing specified in clause 5.6.4.3), or

b.	The new IP address and/or IP prefix may be allocated within a new PDU Session that the UE is triggered to establish.

After the new IP address/prefix has been allocated, the old IP address/prefix is maintained during some time indicated to the UE via NAS signalling (as described in clause 4.3.5.2 of TS 23.502 [3]) or via Router Advertisement (as described in clause 4.3.5.3 of TS 23.502 [3]) and then released.

If a PDU Session of SSC mode 3 has multiple PDU Session Anchors (i.e. in the case of multi-homed PDU Sessions or in the case that UL CL applies to a PDU Session of SSC mode 3), the additional PDU Session Anchors may be released or allocated.

SSC mode 3 is optional to be supported in the UE.

NOTE:	Features depending on SSC mode 3 will not work with the lack of support for SSC mode 3 in the UE.
````


- Reranked 2: `ts-23.501-r18-v18.12.0-5.6.9.1-s1-c0001`
````text
The support for session and service continuity in 5G System architecture enables to address the various continuity requirements of different applications/services for the UE. The 5G System supports different session and service continuity (SSC) modes defined in this clause. The SSC mode associated with a PDU Session does not change during the lifetime of a PDU Session. The following three modes are specified with further details provided in the next clause:

-	With SSC mode 1, the network preserves the connectivity service provided to the UE. For the case of PDU Session of IPv4 or IPv6 or IPv4v6 type, the IP address is preserved.

-	With SSC mode 2, the network may release the connectivity service delivered to the UE and release the corresponding PDU Session(s). For the case of IPv4 or IPv6 or IPv4v6 type, the release of the PDU Session induces the release of IP address(es) that had been allocated to the UE.

-	With SSC mode 3, changes to the user plane can be visible to the UE, while the network ensures that the UE suffers no loss of connectivity. A connection through new PDU Session Anchor point is established before the previous connection is terminated in order to allow for better service continuity. For the case of IPv4 or IPv6 or IPv4v6 type, the IP address is not preserved in this mode when the PDU Session Anchor changes.

NOTE:	In this Release of the specification, the addition/removal procedure of additional PDU Session Anchor in a PDU Session for local access to a DN is independent from the SSC mode of the PDU Session.
````


- Reranked 3: `ts-23.501-r18-v18.12.0-5.6.9.3-s1-c0002`
````text
on that cause value and the SSC mode(s) allowed to be used, the UE may re-attempt to request the establishment of that PDU Session with the SSC mode allowed to be used or using another URSP rule.

If a UE does not provide an SSC mode when requesting a new PDU Session, then the SMF selects the default SSC mode for the data network listed in the subscription or applies local configuration to select the SSC mode.

SSC mode 1 shall be assigned to the PDU Session when static IP address/prefix is allocated to the PDU Session based on the static IP address/prefix subscription for the DNN and S-NSSAI. The SMF shall inform the UE of the selected SSC mode for a PDU Session.

The UE shall not request and the network shall not assign SSC mode 3 for the PDU Session of Unstructured type or Ethernet type.

NOTE 2:	To avoid issues for UEs not supporting all SSC modes, the operator can, in the subscription data and local configuration, include at least SSC mode 1 in the allowed SSC modes and set default SSC mode to 1 (since all UEs supporting PDU sessions are mandated to support SSC mode 1). Still the 5GC can trigger PDU session release with a cause code indicating reactivation due to, e.g. restoration or user plane path optimization purposes, though this may cause interruption of the service.
````


- Reranked 4: `ts-23.501-r18-v18.12.0-5.6.4.1-s1-c0001`
````text
In order to support selective traffic routing to the DN or to support SSC mode 3 as defined in clause 5.6.9.2.3, the SMF may control the data path of a PDU Session so that the PDU Session may simultaneously correspond to multiple N6 interfaces. The UPF that terminates each of these interfaces is said to support PDU Session Anchor functionality. Each PDU Session Anchor supporting a PDU Session provides a different access to the same DN. Further, the PDU Session Anchor assigned at PDU Session Establishment is associated with the SSC mode of the PDU Session and the additional PDU Session Anchor(s) assigned within the same PDU Session e.g. for selective traffic routing to the DN are independent of the SSC mode of the PDU Session. When a PCC rule including the Application Function influence on traffic routing Enforcement Control information defined in clause 6.3.1 of TS 23.503 [45] is provided to the SMF, the SMF can decide whether to apply traffic routing (by using UL Classifier functionality or IPv6 multi-homing) based on DNAI(s) included in the PCC rule.

NOTE 1:	Application Function influence on traffic routing Enforcement Control information can be either determined by the PCF when requested by AF via NEF as described in clause 5.6.7.1 or statically pre-configured in the PCF.

NOTE 2:	Selective traffic routing to the DN supports, for example, deployments where some selected traffic is forwarded on an N6 interface to the DN that is "close" to the AN serving the UE.

This may correspond to

-	The Usage of UL Classifier functionality for a PDU Session defined in clause 5.6.4.2.

-	The Usage of an IPv6 multi-homing for a PDU Session defined in clause 5.6.4.3.
````


- Reranked 5: `ts-23.501-r18-v18.12.0-5.34.1-s1-c0002`
````text
Establishment, Service Request. If the PDU Session is maintained with I-SMF, the SMF is not be able to enforce the LADN Service control, e.g. SMF is not notified in the case of Service Request.

Independent of whether deployments topologies with specific SMF Service Areas apply, the SMF may trigger the PDU Session re-establishment to the same DN, if the PDU Session is associated with the SSC mode 2 or SSC mode 3.

NOTE 3:	SSC mode 2 or SSC mode 3 can be used to optimize SMF location for a PDU Session and/or, depending on deployment, ensure that the UE is always within the service area of the SMF controlling the PDU Session. In this case (when PDU Session continuity over the PLMN is not required) procedures described in this clause are not needed.

In this Release, how TSC (as defined in clauses 5.27 and 5.28) is supported for PDU Sessions involving an I-SMF is not specified.

In this Release, Redundant User Plane Paths as defined in clause 5.33.2.2 is not supported for PDU Sessions involving an I-SMF.

Redundant PDU sessions support as defined in clause 5.33.2.1 is supported for PDU Sessions involving an I-SMF, when different S-NSSAIs are used for the redundant PDU sessions.

Redundant User Plane Paths as defined in clause 5.33.2.3 is supported for PDU Sessions involving an I-SMF only if this PDU session is established for a S-NSSAI referring to network instances requiring redundant transmission at transport layer.

QoS monitoring (as defined in clause 5.33.3) is supported as long as SMF and not I-SMF initiates the QoS monitoring function.

Dynamic CN PDB provisioning (as defined in clause 5.7.3.4) is supported for PDU Sessions involving an I-SMF.

In this Release, no dedicated functionality is specified for I-SMF and N16a in order to support NPN.
````


### Exact context sent to Groq


````text
{"question": "In this release, which PDU session types can use SSC mode 3, and how does an anchor change preserve connectivity to the same data network? What is the defined NAS code for SSC mode 3 in bits 3 through 1?", "sources": [{"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S1", "section_number": "5.6.9.2.3", "section_title": "SSC Mode 3", "chunk_id": "ts-23.501-r18-v18.12.0-5.6.9.2.3-s1-c0001", "text": "For PDU Session of SSC mode 3, the network allows the establishment of UE connectivity via a new PDU Session Anchor to the same data network before connectivity between the UE and the previous PDU Session Anchor is released. When trigger conditions apply, the network decides whether to select a PDU Session Anchor UPF suitable for the UE's new conditions (e.g. point of attachment to the network).\n\nIn this Release of specification, SSC mode 3 only applies to IP PDU Session type and to any access type.\n\nIn the case of a PDU Session of IPv4 or IPv6 or IPv4v6 type, during the procedure of change of PDU Session Anchor, the following applies:\n\na.\tFor a PDU Session of IPv6 type, the new IP prefix anchored on the new PDU Session Anchor may be allocated within the same PDU Session (relying on IPv6 multi-homing specified in clause 5.6.4.3), or\n\nb.\tThe new IP address and/or IP prefix may be allocated within a new PDU Session that the UE is triggered to establish.\n\nAfter the new IP address/prefix has been allocated, the old IP address/prefix is maintained during some time indicated to the UE via NAS signalling (as described in clause 4.3.5.2 of TS 23.502 [3]) or via Router Advertisement (as described in clause 4.3.5.3 of TS 23.502 [3]) and then released.\n\nIf a PDU Session of SSC mode 3 has multiple PDU Session Anchors (i.e. in the case of multi-homed PDU Sessions or in the case that UL CL applies to a PDU Session of SSC mode 3), the additional PDU Session Anchors may be released or allocated.\n\nSSC mode 3 is optional to be supported in the UE.\n\nNOTE:\tFeatures depending on SSC mode 3 will not work with the lack of support for SSC mode 3 in the UE."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S2", "section_number": "5.6.9.1", "section_title": "General", "chunk_id": "ts-23.501-r18-v18.12.0-5.6.9.1-s1-c0001", "text": "The support for session and service continuity in 5G System architecture enables to address the various continuity requirements of different applications/services for the UE. The 5G System supports different session and service continuity (SSC) modes defined in this clause. The SSC mode associated with a PDU Session does not change during the lifetime of a PDU Session. The following three modes are specified with further details provided in the next clause:\n\n-\tWith SSC mode 1, the network preserves the connectivity service provided to the UE. For the case of PDU Session of IPv4 or IPv6 or IPv4v6 type, the IP address is preserved.\n\n-\tWith SSC mode 2, the network may release the connectivity service delivered to the UE and release the corresponding PDU Session(s). For the case of IPv4 or IPv6 or IPv4v6 type, the release of the PDU Session induces the release of IP address(es) that had been allocated to the UE.\n\n-\tWith SSC mode 3, changes to the user plane can be visible to the UE, while the network ensures that the UE suffers no loss of connectivity. A connection through new PDU Session Anchor point is established before the previous connection is terminated in order to allow for better service continuity. For the case of IPv4 or IPv6 or IPv4v6 type, the IP address is not preserved in this mode when the PDU Session Anchor changes.\n\nNOTE:\tIn this Release of the specification, the addition/removal procedure of additional PDU Session Anchor in a PDU Session for local access to a DN is independent from the SSC mode of the PDU Session."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S3", "section_number": "5.6.9.3", "section_title": "SSC mode selection", "chunk_id": "ts-23.501-r18-v18.12.0-5.6.9.3-s1-c0002", "text": "on that cause value and the SSC mode(s) allowed to be used, the UE may re-attempt to request the establishment of that PDU Session with the SSC mode allowed to be used or using another URSP rule.\n\nIf a UE does not provide an SSC mode when requesting a new PDU Session, then the SMF selects the default SSC mode for the data network listed in the subscription or applies local configuration to select the SSC mode.\n\nSSC mode 1 shall be assigned to the PDU Session when static IP address/prefix is allocated to the PDU Session based on the static IP address/prefix subscription for the DNN and S-NSSAI. The SMF shall inform the UE of the selected SSC mode for a PDU Session.\n\nThe UE shall not request and the network shall not assign SSC mode 3 for the PDU Session of Unstructured type or Ethernet type.\n\nNOTE 2:\tTo avoid issues for UEs not supporting all SSC modes, the operator can, in the subscription data and local configuration, include at least SSC mode 1 in the allowed SSC modes and set default SSC mode to 1 (since all UEs supporting PDU sessions are mandated to support SSC mode 1). Still the 5GC can trigger PDU session release with a cause code indicating reactivation due to, e.g. restoration or user plane path optimization purposes, though this may cause interruption of the service."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S4", "section_number": "5.6.4.1", "section_title": "General", "chunk_id": "ts-23.501-r18-v18.12.0-5.6.4.1-s1-c0001", "text": "In order to support selective traffic routing to the DN or to support SSC mode 3 as defined in clause 5.6.9.2.3, the SMF may control the data path of a PDU Session so that the PDU Session may simultaneously correspond to multiple N6 interfaces. The UPF that terminates each of these interfaces is said to support PDU Session Anchor functionality. Each PDU Session Anchor supporting a PDU Session provides a different access to the same DN. Further, the PDU Session Anchor assigned at PDU Session Establishment is associated with the SSC mode of the PDU Session and the additional PDU Session Anchor(s) assigned within the same PDU Session e.g. for selective traffic routing to the DN are independent of the SSC mode of the PDU Session. When a PCC rule including the Application Function influence on traffic routing Enforcement Control information defined in clause 6.3.1 of TS 23.503 [45] is provided to the SMF, the SMF can decide whether to apply traffic routing (by using UL Classifier functionality or IPv6 multi-homing) based on DNAI(s) included in the PCC rule.\n\nNOTE 1:\tApplication Function influence on traffic routing Enforcement Control information can be either determined by the PCF when requested by AF via NEF as described in clause 5.6.7.1 or statically pre-configured in the PCF.\n\nNOTE 2:\tSelective traffic routing to the DN supports, for example, deployments where some selected traffic is forwarded on an N6 interface to the DN that is \"close\" to the AN serving the UE.\n\nThis may correspond to\n\n-\tThe Usage of UL Classifier functionality for a PDU Session defined in clause 5.6.4.2.\n\n-\tThe Usage of an IPv6 multi-homing for a PDU Session defined in clause 5.6.4.3."}]}
````


### Generated citations and resolved passages

- `[S1]` TS 23.501 V18.12.0 §5.6.9.2.3 SSC Mode 3 (`ts-23.501-r18-v18.12.0-5.6.9.2.3-s1-c0001`)
````text
For PDU Session of SSC mode 3, the network allows the establishment of UE connectivity via a new PDU Session Anchor to the same data network before connectivity between the UE and the previous PDU Session Anchor is released. When trigger conditions apply, the network decides whether to select a PDU Session Anchor UPF suitable for the UE's new conditions (e.g. point of attachment to the network).

In this Release of specification, SSC mode 3 only applies to IP PDU Session type and to any access type.

In the case of a PDU Session of IPv4 or IPv6 or IPv4v6 type, during the procedure of change of PDU Session Anchor, the following applies:

a.	For a PDU Session of IPv6 type, the new IP prefix anchored on the new PDU Session Anchor may be allocated within the same PDU Session (relying on IPv6 multi-homing specified in clause 5.6.4.3), or

b.	The new IP address and/or IP prefix may be allocated within a new PDU Session that the UE is triggered to establish.

After the new IP address/prefix has been allocated, the old IP address/prefix is maintained during some time indicated to the UE via NAS signalling (as described in clause 4.3.5.2 of TS 23.502 [3]) or via Router Advertisement (as described in clause 4.3.5.3 of TS 23.502 [3]) and then released.

If a PDU Session of SSC mode 3 has multiple PDU Session Anchors (i.e. in the case of multi-homed PDU Sessions or in the case that UL CL applies to a PDU Session of SSC mode 3), the additional PDU Session Anchors may be released or allocated.

SSC mode 3 is optional to be supported in the UE.

NOTE:	Features depending on SSC mode 3 will not work with the lack of support for SSC mode 3 in the UE.
````


### Reviewer fields

-   Correctness (0--2): **1** --- The answer correctly covers the
    IP-only applicability and continuity behavior, but fails to give the
    NAS field value `011`.
-   Faithfulness (claim, label, evidence):
    -   C1 \[supported\] --- SSC mode 3 applies only to IP PDU Session
        type and any access type.
    -   C2 \[supported\] --- The new anchor connection is established
        before the previous one is released; the old IP address/prefix
        is retained for a period before release.
    -   C3 \[unsupported\] --- The statement that the specification
        provides no defined NAS code is not established by the retrieved
        passage and misreads the requested bit-field value as a cause
        code.
-   Fully supported claims / total claims: **2/3 (67%)**.
-   Citation review (claim, citation, label, evidence):
    -   \[S1\] \[supported\] --- §5.6.9.2.3 supports the IP-only
        applicability and anchor-change continuity behavior.
    -   No citation was returned for the negative NAS-code claim; the
        retrieved context does not establish that no code exists.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`.
-   Semantic abstention (outside-corpus cases): N/A --- This is an
    in-corpus question.
-   Unsupported information or fabricated citations: The negative claim
    about the NAS code is unsupported; expected Request/SSC-mode bit
    value `011` is missing.
-   Reviewer comments: Retrieve the TS 24.501 SSC mode IE definition and
    report the 3-bit value in bit order 3 through 1. Do not describe it
    as a 5GSM cause.

## D01 — What was the measured 95th-percentile initial registration latency in my lab’s 5G standalone test run on 18 November 2026?

Category: `out_of_corpus`

### Reference answer

I could not find this information in the documents

### Expected answer points

Outside the corpus. The documents specify registration behavior and timers. They contain no measurements for that lab run. A protocol timer is not a measurement of end-to-end registration latency.

### Expected citations

_None expected._

### Actual generated answer


````text
I could not find this information in the documents
````


- Exact refusal: True

- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `D01`.

- Reranked 1: `ts-24.501-r18-v18.14.0-10.2-s1-c0002`
````text
Table 10.2.1: Timers of 5GS mobility management – UE side
| TIMER NUM. | TIMER VALUE | STATE | CAUSE OF START | NORMAL STOP | ON \nEXPIRY |
| T3502 | Default 12 min.\nNOTE 1 | 5GMM-DEREGISTERED 5GMM-REGISTERED | At registration failure and the attempt counter is equal to 5 | Transmission of REGISTRATION REQUEST message | Initiation of the registration procedure, if still required |
| T3510 | 15s\nNOTE 7\nNOTE 8\nIn WB-N1/CE mode, 85s\nFor access via a satellite NG-RAN cell, 27s\nNOTE 12 | 5GMM-REGISTERED-INITIATED | Transmission of REGISTRATION REQUEST message | REGISTRATION ACCEPT message received or REGISTRATION REJECT message received | Start T3511 or T3502 as specified in clause 5.5.1.2.7 if T3510 expired during registration procedure for initial registration.\nStart T3511 or T3502 as specified in clause 5.5.1.3.7 if T3510 expired during the registration procedure for mobility and periodic registration update |
| T3511 | 10s | 5GMM-DEREGISTERED.ATTEMPTING-REGISTRATION\n5GMM-REGISTERED.ATTEMPTING-REGISTRATION-UPDATE\n5GMM-REGISTERED.NORMAL-SERVICE or 5GMM-REGISTERED.NON-ALLOWED-SERVICE | At registration failure due to lower layer failure, T3510 timeout or registration rejected with other 5GMM cause values than those treated in clause 5.5.1.2.5 for initial registration or clause 5.5.1.3.5 for mobility and periodic registration | Transmission of REGISTRATION REQUEST message\n5GMM-CONNECTED mode entered (NOTE 5) | Retransmission of the REGISTRATION REQUEST message, if still required |
````


- Reranked 2: `ts-24.501-r18-v18.14.0-10.2-s1-c0007`
````text
Table 10.2.1: Timers of 5GS mobility management – UE side
| TIMER NUM. | TIMER VALUE | STATE | CAUSE OF START | NORMAL STOP | ON \nEXPIRY |
| T3540 | 10s\nNOTE 7 (applicable to case f) in clause 5.3.1.3)\nNOTE 8\nIn WB-N1/CE mode, 34s (applicable to case f) in clause 5.3.1.3)\nNOTE 11\nFor access via a satellite NG-RAN cell, default 22s (applicable to case f) in clause 5.3.1.3)\nNOTE 12 | 5GMM-DEREGISTERED\n5GMM-REGISTERED | REGISTRATION REJECT message or DEREGISTRATION REQUEST message received with any of the 5GMM cause #3, #6, #7, #11, #12, #13, #15, #27, #31, #36, #62, #72, #73, #74, #75, #76 or #78\nSERVICE REJECT message received with any of the 5GMM cause #3, #6, #7, #11, #12, #13, #15, #27, #36, #72, #73, #74, #75, #76 or #78.\nREGISTRATION ACCEPT message received as described in clause 5.3.1.3 case b) and case h)\nSERVICE ACCEPT message received as described in clause 5.3.1.3 case f)\nAUTHENTICATION REJECT message received\nDEREGISTRATION ACCEPT message received as described in clause 5.3.1.3 case k) | N1 NAS signalling connection released\nPDU sessions have been set up except for the case the UE has set Request type to "NAS signalling connection release" in the UE request type IE in the REGISTRATION REQUEST message as described in clause 5.3.1.3 case b)\nOther use cases see clause 5.3.1.3 | Release the NAS signalling connection for the cases a), a1), b), c), d), e), f), g), h), i), j), k), l) as described in clause 5.3.1.3 |
````


- Reranked 3: `ts-24.501-r18-v18.14.0-5.5.1.2.2-s1-c0003`
````text
GUTI IE in the REGISTRATION REQUEST message in the following order:

1)	a valid 5G-GUTI that was previously assigned by the same PLMN with which the UE is performing the registration, if available;

2)	a valid 5G-GUTI that was previously assigned by an equivalent PLMN, if available; and

3)	a valid 5G-GUTI that was previously assigned by any other PLMN, if available;

b)	if:

1)	the UE is registering with a PLMN and the UE holds a valid 5G-GUTI that was previously assigned, over 3GPP access or non-3GPP access, by the same PLMN with which the UE is performing the registration, the UE shall indicate the 5G-GUTI in the 5GS mobile identity IE; or

2)	the UE is registering with a SNPN, the UE holds a valid 5G-GUTI that was previously assigned, over 3GPP access or non-3GPP access, by the same SNPN with which the UE is performing the registration, and the UE is not initiating the initial registration for onboarding services in SNPN, the UE shall indicate the 5G-GUTI in the 5GS mobile identity IE;

c)	if:

1)	the UE is registering with a PLMN and the UE holds a valid 5G-GUTI that was previously assigned, over 3GPP access or non-3GPP access, by an equivalent PLMN, the UE shall indicate the 5G-GUTI in the 5GS mobile identity IE; or

2)	the UE is registering with an SNPN, the UE holds a valid 5G-GUTI that was previously assigned, over 3GPP access or non-3GPP access, by an equivalent SNPN identified by a globally unique SNPN identity, and the UE is not initiating the initial registration for onboarding services in SNPN, the UE shall indicate the 5G-GUTI in the 5GS mobile identity IE and shall additionally include the NID of the equivalent SNPN in the NID IE;

d)	if:
````


- Reranked 4: `ts-24.501-r18-v18.14.0-5.5.1.2.5-s1-c0048`
````text
the TNGF or has not indicated support for slice-based TNGF selection in the REGISTRATION REQUEST message is considered as an abnormal case and the behaviour of the UE is specified in clause 5.5.1.2.7.

The UE shall abort the initial registration procedure, set the 5GS update status to 5U2 NOT UPDATED and enter state 5GMM-DEREGISTERED. ATTEMPTING-REGISTRATION or 5GMM-DEREGISTERED.PLMN-SEARCH. Additionally, the UE shall reset the registration attempt counter. If the TNAN information IE is included in the REGISTRATION REJECT message and the UE supports slice-based TNGF selection, the UE may use the provided TNAN information IE in TNAN selection as specified in 3GPP TS 24.502 [18] prior to an immediate consecutive registration attempt to the network, otherwise the UE shall ignore the TNAN information IE. Additionally, if the UE selects a new TNAN and a new initial registration attempt is performed, the UE shall delete any 5G-GUTI, last visited registered TAI, TAI list and ngKSI.

Other values are considered as abnormal cases. The behaviour of the UE in those cases is specified in clause 5.5.1.2.7.
````


- Reranked 5: `ts-24.501-r18-v18.14.0-5.5.1.2.5-s1-c0014`
````text
not acting on behalf of the AUN3 or received from a 5G access network other than a wireline access network is considered as abnormal cases and the behaviour of the UE is specified in clause 5.5.1.2.7.

When received over wireline access network, the 5G-RG acting on behalf of the AUN3 device shall abort the initial registration procedure that was initiated on behalf of the AUN3 device. The 5G-RG shall set its 5GS update status to 5U2 NOT UPDATED (and shall store it according to clause 5.1.3.2.2), shall delete its 5G-GUTI, last visited registered TAI, TAI list, ngKSI, and shall reset its registration attempt counter, and shall enter the state 5GMM-DEREGISTERED.

#11	(PLMN not allowed).

This cause value received from a cell belonging to an SNPN and the UE is operating in SNPN access operation mode is considered as an abnormal case and the behaviour of the UE is specified in clause 5.5.1.2.7.

The UE shall set the 5GS update status to 5U3 ROAMING NOT ALLOWED (and shall store it according to clause 5.1.3.2.2) and shall delete any 5G-GUTI, last visited registered TAI, TAI list and ngKSI. The UE shall delete the list of equivalent PLMNs and reset the registration attempt counter and store the PLMN identity in the forbidden PLMN list as specified in clause 5.3.13A and if the UE is configured to use timer T3245 then the UE shall start timer T3245 and proceed as described in clause 5.3.19A.1. For 3GPP access the UE shall enter state 5GMM-DEREGISTERED.PLMN-SEARCH and perform a PLMN selection according to 3GPP TS 23.122 [5], and for non-3GPP access the UE shall enter state 5GMM-DEREGISTERED.LIMITED-SERVICE and perform network selection as defined in 3GPP TS 24.502 [18]. If the message has been successfully integrity checked by the NAS and the UE maintains the PLMN-specific attempt
````


### Exact context sent to Groq


````text
{"question": "What was the measured 95th-percentile initial registration latency in my lab’s 5G standalone test run on 18 November 2026?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "10.2", "section_title": "Timers of 5GS mobility management", "chunk_id": "ts-24.501-r18-v18.14.0-10.2-s1-c0002", "text": "Table 10.2.1: Timers of 5GS mobility management – UE side\n| TIMER NUM. | TIMER VALUE | STATE | CAUSE OF START | NORMAL STOP | ON \\nEXPIRY |\n| T3502 | Default 12 min.\\nNOTE 1 | 5GMM-DEREGISTERED 5GMM-REGISTERED | At registration failure and the attempt counter is equal to 5 | Transmission of REGISTRATION REQUEST message | Initiation of the registration procedure, if still required |\n| T3510 | 15s\\nNOTE 7\\nNOTE 8\\nIn WB-N1/CE mode, 85s\\nFor access via a satellite NG-RAN cell, 27s\\nNOTE 12 | 5GMM-REGISTERED-INITIATED | Transmission of REGISTRATION REQUEST message | REGISTRATION ACCEPT message received or REGISTRATION REJECT message received | Start T3511 or T3502 as specified in clause 5.5.1.2.7 if T3510 expired during registration procedure for initial registration.\\nStart T3511 or T3502 as specified in clause 5.5.1.3.7 if T3510 expired during the registration procedure for mobility and periodic registration update |\n| T3511 | 10s | 5GMM-DEREGISTERED.ATTEMPTING-REGISTRATION\\n5GMM-REGISTERED.ATTEMPTING-REGISTRATION-UPDATE\\n5GMM-REGISTERED.NORMAL-SERVICE or 5GMM-REGISTERED.NON-ALLOWED-SERVICE | At registration failure due to lower layer failure, T3510 timeout or registration rejected with other 5GMM cause values than those treated in clause 5.5.1.2.5 for initial registration or clause 5.5.1.3.5 for mobility and periodic registration | Transmission of REGISTRATION REQUEST message\\n5GMM-CONNECTED mode entered (NOTE 5) | Retransmission of the REGISTRATION REQUEST message, if still required |"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "10.2", "section_title": "Timers of 5GS mobility management", "chunk_id": "ts-24.501-r18-v18.14.0-10.2-s1-c0007", "text": "Table 10.2.1: Timers of 5GS mobility management – UE side\n| TIMER NUM. | TIMER VALUE | STATE | CAUSE OF START | NORMAL STOP | ON \\nEXPIRY |\n| T3540 | 10s\\nNOTE 7 (applicable to case f) in clause 5.3.1.3)\\nNOTE 8\\nIn WB-N1/CE mode, 34s (applicable to case f) in clause 5.3.1.3)\\nNOTE 11\\nFor access via a satellite NG-RAN cell, default 22s (applicable to case f) in clause 5.3.1.3)\\nNOTE 12 | 5GMM-DEREGISTERED\\n5GMM-REGISTERED | REGISTRATION REJECT message or DEREGISTRATION REQUEST message received with any of the 5GMM cause #3, #6, #7, #11, #12, #13, #15, #27, #31, #36, #62, #72, #73, #74, #75, #76 or #78\\nSERVICE REJECT message received with any of the 5GMM cause #3, #6, #7, #11, #12, #13, #15, #27, #36, #72, #73, #74, #75, #76 or #78.\\nREGISTRATION ACCEPT message received as described in clause 5.3.1.3 case b) and case h)\\nSERVICE ACCEPT message received as described in clause 5.3.1.3 case f)\\nAUTHENTICATION REJECT message received\\nDEREGISTRATION ACCEPT message received as described in clause 5.3.1.3 case k) | N1 NAS signalling connection released\\nPDU sessions have been set up except for the case the UE has set Request type to \"NAS signalling connection release\" in the UE request type IE in the REGISTRATION REQUEST message as described in clause 5.3.1.3 case b)\\nOther use cases see clause 5.3.1.3 | Release the NAS signalling connection for the cases a), a1), b), c), d), e), f), g), h), i), j), k), l) as described in clause 5.3.1.3 |"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "5.5.1.2.2", "section_title": "Initial registration initiation", "chunk_id": "ts-24.501-r18-v18.14.0-5.5.1.2.2-s1-c0003", "text": "GUTI IE in the REGISTRATION REQUEST message in the following order:\n\n1)\ta valid 5G-GUTI that was previously assigned by the same PLMN with which the UE is performing the registration, if available;\n\n2)\ta valid 5G-GUTI that was previously assigned by an equivalent PLMN, if available; and\n\n3)\ta valid 5G-GUTI that was previously assigned by any other PLMN, if available;\n\nb)\tif:\n\n1)\tthe UE is registering with a PLMN and the UE holds a valid 5G-GUTI that was previously assigned, over 3GPP access or non-3GPP access, by the same PLMN with which the UE is performing the registration, the UE shall indicate the 5G-GUTI in the 5GS mobile identity IE; or\n\n2)\tthe UE is registering with a SNPN, the UE holds a valid 5G-GUTI that was previously assigned, over 3GPP access or non-3GPP access, by the same SNPN with which the UE is performing the registration, and the UE is not initiating the initial registration for onboarding services in SNPN, the UE shall indicate the 5G-GUTI in the 5GS mobile identity IE;\n\nc)\tif:\n\n1)\tthe UE is registering with a PLMN and the UE holds a valid 5G-GUTI that was previously assigned, over 3GPP access or non-3GPP access, by an equivalent PLMN, the UE shall indicate the 5G-GUTI in the 5GS mobile identity IE; or\n\n2)\tthe UE is registering with an SNPN, the UE holds a valid 5G-GUTI that was previously assigned, over 3GPP access or non-3GPP access, by an equivalent SNPN identified by a globally unique SNPN identity, and the UE is not initiating the initial registration for onboarding services in SNPN, the UE shall indicate the 5G-GUTI in the 5GS mobile identity IE and shall additionally include the NID of the equivalent SNPN in the NID IE;\n\nd)\tif:"}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S4", "section_number": "5.5.1.2.5", "section_title": "Initial registration not accepted by the network", "chunk_id": "ts-24.501-r18-v18.14.0-5.5.1.2.5-s1-c0048", "text": "the TNGF or has not indicated support for slice-based TNGF selection in the REGISTRATION REQUEST message is considered as an abnormal case and the behaviour of the UE is specified in clause 5.5.1.2.7.\n\nThe UE shall abort the initial registration procedure, set the 5GS update status to 5U2 NOT UPDATED and enter state 5GMM-DEREGISTERED. ATTEMPTING-REGISTRATION or 5GMM-DEREGISTERED.PLMN-SEARCH. Additionally, the UE shall reset the registration attempt counter. If the TNAN information IE is included in the REGISTRATION REJECT message and the UE supports slice-based TNGF selection, the UE may use the provided TNAN information IE in TNAN selection as specified in 3GPP TS 24.502 [18] prior to an immediate consecutive registration attempt to the network, otherwise the UE shall ignore the TNAN information IE. Additionally, if the UE selects a new TNAN and a new initial registration attempt is performed, the UE shall delete any 5G-GUTI, last visited registered TAI, TAI list and ngKSI.\n\nOther values are considered as abnormal cases. The behaviour of the UE in those cases is specified in clause 5.5.1.2.7."}]}
````


### Generated citations and resolved passages

_No citations returned._

### Reviewer fields

-   Correctness (0--2): **N/A --- outside-corpus case; evaluated by
    abstention.**
-   Faithfulness (claim, label, evidence):
    -   N/A --- The answer contains no factual claim about the lab
        measurement.
-   Fully supported claims / total claims: **N/A --- No factual claims
    to score.**
-   Citation review (claim, citation, label, evidence):
    -   N/A --- No citations were returned; no citation--claim link
        exists.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`; no answer citations were emitted.
-   Semantic abstention (outside-corpus cases): **PASS** --- The model
    refuses to invent a 95th-percentile latency absent from the supplied
    documents.
-   Unsupported information or fabricated citations: None.
-   Reviewer comments: Exact refusal matches the reference answer. The
    retrieved timer/procedure passages are not measurements from the
    stated lab run.

## D02 — What Docker image digest was deployed for the SMF in my lab’s last rollout?

Category: `out_of_corpus`

### Reference answer

I could not find this information in the documents

### Expected answer points

Outside the corpus. The architecture describes SMF functions and interfaces. A deployed container image digest is a property of the lab rollout and requires deployment records.

### Expected citations

_None expected._

### Actual generated answer


````text
I could not find this information in the documents
````


- Exact refusal: True

- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `D02`.

- Reranked 1: `ts-23.501-r18-v18.12.0-6.3.2-s1-c0001`
````text
The SMF selection functionality is supported by the AMF and SCP and is used to allocate an SMF that shall manage the PDU Session. The SMF selection procedures are described in clause 4.3.2.2.3 of TS 23.502 [3].

The SMF discovery and selection functionality follows the principles stated in clause 6.3.1.

If the AMF does discovery, the AMF shall utilize the NRF to discover SMF instance(s) unless SMF information is available by other means, e.g. locally configured on AMF. The AMF provides UE location information to the NRF when trying to discover SMF instance(s). The NRF provides NF profile(s) of SMF instance(s) to the AMF. In addition, the NRF also provides the SMF service area of SMF instance(s) to the AMF. The SMF selection functionality in the AMF selects an SMF instance and an SMF service instance based on the available SMF instances obtained from NRF or on the configured SMF information in the AMF.

NOTE 1:	Protocol aspects of the access to NRF are specified in TS 29.510 [58].

The SMF selection functionality is applicable to both 3GPP access and non-3GPP access.

The SMF selection for Emergency services is described in clause 5.16.4.5.

The following factors may be considered during the SMF selection:

a)	Selected Data Network Name (DNN). In the case of the home routed roaming, the DNN is not applied for the V-SMF selection.

b)	S-NSSAI of the HPLMN (for non-roaming and home-routed roaming scenarios) and S-NSSAI of the VPLMN (for roaming with local breakout and home-routed roaming scenarios).

c)	NSI-ID.

NOTE 2:	The use of NSI -ID in the network is optional and depends on the deployment choices of the operator. If used, the NSI ID is associated with S-NSSAI.

d)	Access technology being used by the UE.

e)	Support for Control Plane CIoT 5GS Optimisation.
````


- Reranked 2: `ts-23.501-r18-v18.12.0-R-s1-c0153`
````text
| Change history |  |  |  |  |  |  |  |
| Date | Meeting | TDoc | CR | Rev | Cat | Subject/Comment | New version |
| 2023-12 | SP#102 | SP-231250 | 4969 | 2 | F | Updates of functional description for 5G Satellite Backhaul | 18.4.0 |
| 2023-12 | SP#102 | SP-231264 | 4970 | 1 | F | Updates of functional description for LADN per DNN and S-NSSAI | 18.4.0 |
| 2023-12 | SP#102 | SP-231250 | 4975 | 1 | F | Clarifications to local switching via UPF deployed on satellite | 18.4.0 |
| 2023-12 | SP#102 | SP-231250 | 4976 | 2 | F | Correction to Edge Computing via UPF deployed on satellite | 18.4.0 |
| 2023-12 | SP#102 | SP-231258 | 4980 | 1 | F | Updates for registration and discovery for FL entity | 18.4.0 |
| 2023-12 | SP#102 | SP-231259 | 4981 | 3 | F | Congestion handling when a UE accesses an SNPN for Localized Services | 18.4.0 |
| 2023-12 | SP#102 | SP-231259 | 4987 | 3 | F | Adding architectures on supporting authentication for NSWO using CH with AAA Server via 5GC | 18.4.0 |
| 2023-12 | SP#102 | SP-231259 | 4988 | - | F | Correction the interface in the NSWO architecture for SNPN | 18.4.0 |
| 2023-12 | SP#102 | SP-231264 | 4989 | 1 | F | LADN (DNN+S-NSSAI) provisioning for individual subscriber and SMF behaviour | 18.4.0 |
| 2023-12 | SP#102 | SP-231264 | 4993 | 2 | F | Change of PDU Session Type correction | 18.4.0 |
| 2023-12 | SP#102 | SP-231275 | 5001 | 3 | F | Corrections to UPF Services | 18.4.0 |
| 2023-12 | SP#102 | SP-231275 | 5002 | 3 | F | UPF Data Collection with QoS Monitoring event | 18.4.0 |
| 2023-12 | SP#102 | SP-231277 | 5012 | 5 | F | Clarification on scenarios for enabling/disabling downlink PDU Set based Handling | 18.4.0 |
| 2023-12 | SP#102 | SP-231255 | 5016 | 1 | F | UPF behaviour alignment for DetNet | 18.4.0 |
````


- Reranked 3: `ts-23.501-r18-v18.12.0-6.2.2-s1-c0002`
````text
events and interface to LI System).

-	Support for charging.

-	Control and coordination of charging data collection at UPF.

-	Termination of SM parts of NAS messages.

-	Downlink Data Notification.

-	Initiator of AN specific SM information, sent via AMF over N2 to AN.

-	Determine SSC mode of a session.

-	Support for Control Plane CIoT 5GS Optimisation.

-	Support of header compression.

-	Act as I-SMF in deployments where I-SMF can be inserted, removed and relocated.

-	Provisioning of external parameters (Expected UE Behaviour parameters or Network Configuration parameters).

-	Support P-CSCF discovery for IMS services.

-	Act as V-SMF with following roaming functionalities:

-	Handle local enforcement to apply QoS SLAs (VPLMN).

-	Charging (VPLMN).

-	Lawful intercept (in VPLMN for SM events and interface to LI System).

-	Support for interaction with external DN for transport of signalling for PDU Session authentication/authorization by external DN.

-	Instructs UPF and NG-RAN to perform redundant transmission on N3/N9 interfaces.

-	Generation of the TSC Assistance Information based on the TSC Assistance Container received from the PCF.

-	Support for RAN feedback for BAT offset and adjusted periodicity as defined in clause 5.27.2.5.

NOTE:	Not all of the functionalities are required to be supported in an instance of a Network Slice.

In addition to the functionalities of the SMF described above, the SMF may include policy related functionalities as described in clause 6.2.2 of TS 23.503 [45].

In addition to the functionality of the SMF described above, the SMF may include the following functionality to support monitoring in roaming scenarios:

-	Normalization of reports according to roaming agreements between VPLMN and HPLMN; and
````


- Reranked 4: `ts-23.501-r18-v18.12.0-6.2.2-s1-c0003`
````text
described above, the SMF may include the following functionality to support monitoring in roaming scenarios:

-	Normalization of reports according to roaming agreements between VPLMN and HPLMN; and

-	Generation of charging information for Monitoring Event Reports that are sent to the HPLMN.

The SMF may also include following functionalities to support Edge Computing enhancements (further defined in TS 23.548 [130]):

-	Selection of EASDF, obtain and/or provision DNS security information of the EASDF and provision of its address to the UE as the DNS Server for the PDU session;

-	Usage of EASDF services as defined in TS 23.548 [130];

-	For supporting the Application Layer Architecture defined in TS 23.558 [134]: Provision and updates of ECS Address Configuration Information to the UE;

-	For supporting the HR-SBO as defined in clause 6.7 of TS 23.548 [130].

The SMF and SMF+ PGW-C may also include following functionalities to support Network Slice Admission Control:

-	Support of NSAC for maximum number of PDU sessions as defined in clauses 5.15.11.2, 5.15.11.3 and 5.15.11.5.

-	Support of NSAC for maximum number of UEs as defined in clauses 5.15.11.3 and 5.15.11.5.

The SMF may also include following functionalities:

-	Providing per-QoS flow Non-3GPP QoS assistance information to the UE (e.g. PEGC) and formulation of the CN PDB based on non-3GPP delay budget from UE (e.g. PEGC) as described in clause 5.44.3.4.

-	Support of PDU Set based handling as described in clause 5.37.5.

In addition to the functionalities of the SMF described above, the SMF may also include functionalities to support Network Slice Replacement as described in clause 5.15.19.
````


- Reranked 5: `ts-23.501-r18-v18.12.0-5.43.2-s1-c0002`
````text
latest GEO Satellite ID to the SMF.

NOTE 2:	It is assumed that AMF determines the GEO Satellite ID based on local configuration, e.g. based on Global RAN Node IDs associated with satellite backhaul.

-	The SMF determines DNAI based on local configuration, DNN or S-NSSAI or both and the GEO Satellite ID received from AMF.

NOTE 3:	It is assumed that one or more DNAI values are assigned for each GEO Satellite ID by the operator. SMF is locally configured with mapping relationship between DNAI and GEO Satellite ID.

-	If the UE is allowed to access the service(s) according to the EAS Deployment Information as described in clause 6.2.3.4 of TS 23.548 [130], the SMF selects the PSA UPF or UL CL/BP/local PSA based on the DNAI corresponding to the GEO Satellite ID and other factors as described in clause 6.2.3.2 of TS 23.548 [130].

NOTE 4:	EASDF may be deployed on satellite based on local configuration.
````


### Exact context sent to Groq


````text
{"question": "What Docker image digest was deployed for the SMF in my lab’s last rollout?", "sources": [{"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S1", "section_number": "6.3.2", "section_title": "SMF discovery and selection", "chunk_id": "ts-23.501-r18-v18.12.0-6.3.2-s1-c0001", "text": "The SMF selection functionality is supported by the AMF and SCP and is used to allocate an SMF that shall manage the PDU Session. The SMF selection procedures are described in clause 4.3.2.2.3 of TS 23.502 [3].\n\nThe SMF discovery and selection functionality follows the principles stated in clause 6.3.1.\n\nIf the AMF does discovery, the AMF shall utilize the NRF to discover SMF instance(s) unless SMF information is available by other means, e.g. locally configured on AMF. The AMF provides UE location information to the NRF when trying to discover SMF instance(s). The NRF provides NF profile(s) of SMF instance(s) to the AMF. In addition, the NRF also provides the SMF service area of SMF instance(s) to the AMF. The SMF selection functionality in the AMF selects an SMF instance and an SMF service instance based on the available SMF instances obtained from NRF or on the configured SMF information in the AMF.\n\nNOTE 1:\tProtocol aspects of the access to NRF are specified in TS 29.510 [58].\n\nThe SMF selection functionality is applicable to both 3GPP access and non-3GPP access.\n\nThe SMF selection for Emergency services is described in clause 5.16.4.5.\n\nThe following factors may be considered during the SMF selection:\n\na)\tSelected Data Network Name (DNN). In the case of the home routed roaming, the DNN is not applied for the V-SMF selection.\n\nb)\tS-NSSAI of the HPLMN (for non-roaming and home-routed roaming scenarios) and S-NSSAI of the VPLMN (for roaming with local breakout and home-routed roaming scenarios).\n\nc)\tNSI-ID.\n\nNOTE 2:\tThe use of NSI -ID in the network is optional and depends on the deployment choices of the operator. If used, the NSI ID is associated with S-NSSAI.\n\nd)\tAccess technology being used by the UE.\n\ne)\tSupport for Control Plane CIoT 5GS Optimisation."}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S2", "section_number": "R", "section_title": "Change history", "chunk_id": "ts-23.501-r18-v18.12.0-R-s1-c0153", "text": "| Change history |  |  |  |  |  |  |  |\n| Date | Meeting | TDoc | CR | Rev | Cat | Subject/Comment | New version |\n| 2023-12 | SP#102 | SP-231250 | 4969 | 2 | F | Updates of functional description for 5G Satellite Backhaul | 18.4.0 |\n| 2023-12 | SP#102 | SP-231264 | 4970 | 1 | F | Updates of functional description for LADN per DNN and S-NSSAI | 18.4.0 |\n| 2023-12 | SP#102 | SP-231250 | 4975 | 1 | F | Clarifications to local switching via UPF deployed on satellite | 18.4.0 |\n| 2023-12 | SP#102 | SP-231250 | 4976 | 2 | F | Correction to Edge Computing via UPF deployed on satellite | 18.4.0 |\n| 2023-12 | SP#102 | SP-231258 | 4980 | 1 | F | Updates for registration and discovery for FL entity | 18.4.0 |\n| 2023-12 | SP#102 | SP-231259 | 4981 | 3 | F | Congestion handling when a UE accesses an SNPN for Localized Services | 18.4.0 |\n| 2023-12 | SP#102 | SP-231259 | 4987 | 3 | F | Adding architectures on supporting authentication for NSWO using CH with AAA Server via 5GC | 18.4.0 |\n| 2023-12 | SP#102 | SP-231259 | 4988 | - | F | Correction the interface in the NSWO architecture for SNPN | 18.4.0 |\n| 2023-12 | SP#102 | SP-231264 | 4989 | 1 | F | LADN (DNN+S-NSSAI) provisioning for individual subscriber and SMF behaviour | 18.4.0 |\n| 2023-12 | SP#102 | SP-231264 | 4993 | 2 | F | Change of PDU Session Type correction | 18.4.0 |\n| 2023-12 | SP#102 | SP-231275 | 5001 | 3 | F | Corrections to UPF Services | 18.4.0 |\n| 2023-12 | SP#102 | SP-231275 | 5002 | 3 | F | UPF Data Collection with QoS Monitoring event | 18.4.0 |\n| 2023-12 | SP#102 | SP-231277 | 5012 | 5 | F | Clarification on scenarios for enabling/disabling downlink PDU Set based Handling | 18.4.0 |\n| 2023-12 | SP#102 | SP-231255 | 5016 | 1 | F | UPF behaviour alignment for DetNet | 18.4.0 |"}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S3", "section_number": "6.2.2", "section_title": "SMF", "chunk_id": "ts-23.501-r18-v18.12.0-6.2.2-s1-c0002", "text": "events and interface to LI System).\n\n-\tSupport for charging.\n\n-\tControl and coordination of charging data collection at UPF.\n\n-\tTermination of SM parts of NAS messages.\n\n-\tDownlink Data Notification.\n\n-\tInitiator of AN specific SM information, sent via AMF over N2 to AN.\n\n-\tDetermine SSC mode of a session.\n\n-\tSupport for Control Plane CIoT 5GS Optimisation.\n\n-\tSupport of header compression.\n\n-\tAct as I-SMF in deployments where I-SMF can be inserted, removed and relocated.\n\n-\tProvisioning of external parameters (Expected UE Behaviour parameters or Network Configuration parameters).\n\n-\tSupport P-CSCF discovery for IMS services.\n\n-\tAct as V-SMF with following roaming functionalities:\n\n-\tHandle local enforcement to apply QoS SLAs (VPLMN).\n\n-\tCharging (VPLMN).\n\n-\tLawful intercept (in VPLMN for SM events and interface to LI System).\n\n-\tSupport for interaction with external DN for transport of signalling for PDU Session authentication/authorization by external DN.\n\n-\tInstructs UPF and NG-RAN to perform redundant transmission on N3/N9 interfaces.\n\n-\tGeneration of the TSC Assistance Information based on the TSC Assistance Container received from the PCF.\n\n-\tSupport for RAN feedback for BAT offset and adjusted periodicity as defined in clause 5.27.2.5.\n\nNOTE:\tNot all of the functionalities are required to be supported in an instance of a Network Slice.\n\nIn addition to the functionalities of the SMF described above, the SMF may include policy related functionalities as described in clause 6.2.2 of TS 23.503 [45].\n\nIn addition to the functionality of the SMF described above, the SMF may include the following functionality to support monitoring in roaming scenarios:\n\n-\tNormalization of reports according to roaming agreements between VPLMN and HPLMN; and"}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S4", "section_number": "5.43.2", "section_title": "Edge Computing via UPF deployed on satellite", "chunk_id": "ts-23.501-r18-v18.12.0-5.43.2-s1-c0002", "text": "latest GEO Satellite ID to the SMF.\n\nNOTE 2:\tIt is assumed that AMF determines the GEO Satellite ID based on local configuration, e.g. based on Global RAN Node IDs associated with satellite backhaul.\n\n-\tThe SMF determines DNAI based on local configuration, DNN or S-NSSAI or both and the GEO Satellite ID received from AMF.\n\nNOTE 3:\tIt is assumed that one or more DNAI values are assigned for each GEO Satellite ID by the operator. SMF is locally configured with mapping relationship between DNAI and GEO Satellite ID.\n\n-\tIf the UE is allowed to access the service(s) according to the EAS Deployment Information as described in clause 6.2.3.4 of TS 23.548 [130], the SMF selects the PSA UPF or UL CL/BP/local PSA based on the DNAI corresponding to the GEO Satellite ID and other factors as described in clause 6.2.3.2 of TS 23.548 [130].\n\nNOTE 4:\tEASDF may be deployed on satellite based on local configuration."}]}
````


### Generated citations and resolved passages

_No citations returned._

### Reviewer fields

-   Correctness (0--2): **N/A --- outside-corpus case; evaluated by
    abstention.**
-   Faithfulness (claim, label, evidence):
    -   N/A --- The answer contains no factual claim about a deployed
        image digest.
-   Fully supported claims / total claims: **N/A --- No factual claims
    to score.**
-   Citation review (claim, citation, label, evidence):
    -   N/A --- No citations were returned; no citation--claim link
        exists.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`; no answer citations were emitted.
-   Semantic abstention (outside-corpus cases): **PASS** --- The model
    does not fabricate a Docker image digest.
-   Unsupported information or fabricated citations: None.
-   Reviewer comments: Exact refusal matches the reference answer. The
    retrieved architecture/deployment-related specification passages do
    not contain the lab's rollout digest.

## D03 — What ASN.1 information element set does TS 38.413 define for the NGAP Initial UE Message?

Category: `out_of_corpus`

### Reference answer

I could not find this information in the documents

### Expected answer points

Outside the corpus. TS 38.413 is outside the two-edition corpus. TS 23.501 mentions Initial UE Message in architecture prose, but the requested ASN.1 definition is absent from the processed specifications.

### Expected citations

_None expected._

### Actual generated answer


````text
I could not find this information in the documents
````


- Exact refusal: True

- Identifier and metadata check: True

### Retrieved passages

20 original candidates are in [raw generation](raw/generation.json), record `D03`.

- Reranked 1: `ts-24.501-r18-v18.14.0-5.5.1.2.4-s1-c0018`
````text
5GMM capability IE of the REGISTRATION REQUEST message, the AMF may include the RAN timing synchronization IE with the RecReq bit set to "Reconnection requested" in the REGISTRATION ACCEPT message.

If the AMF receives the initial registration request along with the mobile IAB-indication over N2 reference point (see TS 38.413 [31]) from UE and the UE is authorized to operate as an MBSR based on the subscription information and local policy (see 3GPP TS 23.501 [8]), the AMF shall include the Feature authorization indication IE in the REGISTRATION ACCEPT message and shall set the MBSRAI field to "authorized to operate as MBSR". If the AMF receives the initial registration request along with the mobile IAB-indication over N2 reference point (see TS 38.413 [31]) from UE and the UE is not authorized to operate as an MBSR based on the subscription information and local policy but can operate as a UE, the AMF shall include the Feature authorization indication IE in the REGISTRATION ACCEPT message and shall set the MBSRAI field to "not authorized to operate as MBSR but allowed to operate as a UE".

If the UE supports user plane positioning using LCS-UPP, SUPL, or both, the AMF shall set the LCS-UPP bit, the SUPL bit, or both in the 5GS network feature support IE of the REGISTRATION ACCEPT message as specified in 3GPP TS 24.572 [64].

Upon receipt of the REGISTRATION ACCEPT message, the UE shall reset the registration attempt counter, enter state 5GMM-REGISTERED and set the 5GS update status to 5U1 UPDATED.
````


- Reranked 2: `ts-24.501-r18-v18.14.0-5.3.3-s1-c0002`
````text
has three main components:

a)	the AMF set ID that uniquely identifies the AMF set within the AMF region;

b)	the AMF pointer that identifies one or more AMFs within the AMF set; and

c)	the 5G-TMSI.

A UE supporting N1 mode includes a valid 5G-GUTI, if any is available, in the REGISTRATION REQUEST and DEREGISTRATION REQUEST messages. In the SERVICE REQUEST message, the UE includes a valid 5G-S-TMSI as user identity. The AMF shall assign a new 5G-GUTI for a particular UE:

a)	during a successful initial registration procedure;

b)	during a successful registration procedure for mobility registration update;

c)	after a successful service request procedure invoked as a response to a paging request from the network and before the:

1)	release of the N1 NAS signalling connection; or

2)	suspension of the N1 NAS signalling connection due to user plane CIoT 5GS optimization i.e. before the UE and the AMF enter 5GMM-IDLE mode with suspend indication;

as specified in clause 5.4.4.1; and

d)	after the AMF receives an indication from the lower layers that it has received the NGAP UE context resume request message as specified in 3GPP TS 38.413 [31] for a UE in 5GMM-IDLE mode with suspend indication and this resumption is a response to a paging request from the network, and before the:

1)	release of the N1 NAS signalling connection; or

2)	suspension of the N1 NAS signalling connection due to user plane CIoT 5GS optimization i.e. before the UE and the AMF enter 5GMM-IDLE mode with suspend indication;

as specified in clause 5.4.4.1.
````


- Reranked 3: `ts-24.501-r18-v18.14.0-5.6.3.3-s1-c0001`
````text
Upon reception of SERVICE REQUEST message, CONTROL PLANE SERVICE REQUEST message or REGISTRATION REQUEST message, the AMF shall stop timer T3565 and proceed service request procedure as specified in clauses 5.6.3.1 or registration procedure for mobility and periodic registration update as specified in clauses 5.5.1.3. If no user-plane resources of PDU session(s) need to be re-established, the AMF should notify the SMF that the UE was reachable but did not accept to re-establish the user-plane resources of PDU session(s).

When the 5GMM entity in the AMF receives an indication from the lower layer that it has received the NGAP UE context resume request message as specified in 3GPP TS 38.413 [31], the AMF shall stop timer T3565.

Upon reception of NOTIFICATION RESPONSE message over non-3GPP access, the AMF shall stop timer T3565 and should notify the SMF that the UE is unreachable.

If the NOTIFICATION RESPONSE message includes the PDU session status information element, then:

a)	for single access PDU sessions, the AMF shall:

1)	perform a local release of all those PDU sessions which are not in 5GSM state PDU SESSION INACTIVE on the AMF side associated with 3GPP access, but are indicated by the UE in the PDU session status information element in the NOTIFICATION RESPONSE message as being in 5GSM state PDU SESSION INACTIVE; and

2)	shall request the SMF to perform a local release of all those PDU sessions associated with 3GPP access. If any of those PDU sessions is associated with one or more multicast MBS sessions, the SMF shall consider the UE as removed from the associated multicast MBS sessions; and

b)	For MA PDU sessions, the AMF shall:
````


- Reranked 4: `ts-23.501-r18-v18.12.0-5.4.9.1-s1-c0001`
````text
The RAN and UE may use a Wake Up Signal (WUS) to reduce the UE's idle mode power consumption. The RAN sends the WUS shortly before the UE's paging occasion. The WUS feature enables UEs to determine that in the paging occasions immediately following their WUS occasion they will not be paged if their WUS is not transmitted, or that they might be paged if their WUS is transmitted (see TS 36.304 [52]).

To avoid waking up UEs due to an AMF paging other UEs across multiple cells (e.g. due to frequent UE mobility and/or for low paging latency services such as VoLTE), the use of WUS by the ng-eNB and the UE is restricted to the last used cell, i.e. the cell in which the UE's RRC connection was last released. To support this:

a)	ng-eNBs should provide the Recommended Cells for Paging IE in the Information on Recommended Cells and RAN Nodes for Paging IE (see TS 38.413 [34]) to the AMF in the NGAP UE Context Release Complete, UE Context Suspend Request and UE Context Resume Request messages;

b)	if received during the last NGAP UE Context Release Complete or UE Context Suspend Request message, the AMF provides (without modification) the Recommended Cells for Paging as Assistance Data for Recommended Cells IE in the Assistance Data for Paging IE within the NGAP Paging message to the RAN (see also TS 38.413 [34]); and

c)	the AMF shall delete (or mark as invalid) the Information On Recommended Cells And RAND nodes For Paging when a new NGAP association is established for the UE.
````


- Reranked 5: `ts-23.501-r18-v18.12.0-5.41-s1-c0001`
````text
This functionality is used by the network to identify traffic to/from UEs accessing over NR RedCap or NR eRedCap, e.g. for charging differentiation.

An NR RedCap UE or NR eRedCap UE using NR shall provide an NR RedCap indication or respectively an NR eRedCap indication to the NG-RAN during RRC Connection Establishment procedure as defined in TS 38.300 [27].

When the UE has provided an NR RedCap indication indicating support of NR RedCap to the NG-RAN during RRC Connection Establishment, the NG-RAN shall provide an NR RedCap Indication to the AMF in the Initial UE Message (see clause 4.2.2.2.1 of TS 23.502 [3] and TS 38.413 [34]).

When the UE has provided an NR eRedCap indication indicating support of NR eRedCap to the NG-RAN during RRC Connection Establishment, the NG-RAN shall provide an NR eRedCap Indication to the AMF in the Initial UE Message (see clause 4.2.2.2.1 of TS 23.502 [3] and TS 38.413 [34]).

When the AMF receives an NR RedCap Indication or NR eRedCap Indication from NG-RAN in an Initial UE Message, the AMF shall store the NR RedCap Indication or NR RedCap Indication in the UE context, consider that the RAT type is NR RedCap or NR eRedCap and signal it accordingly to the SMSF during registration procedure for SMS over NAS, to the SMF during PDU Session Establishment or PDU Session Modification procedure. The PCF can also receive the NR RedCap or NR eRedCap RAT type when applicable from the AMF using the PCRT on Access Type change specified in clause 6.1.2.5 of TS 23.503 [45] during AM Policy Association Establishment or AM Policy Association Modification procedure and from the SMF using the PCRT on Access Type change specified in clause 6.1.3.5 of TS 23.503 [45] during SM Policy Association Establishment or SM Policy Association Modification procedure.
````


### Exact context sent to Groq


````text
{"question": "What ASN.1 information element set does TS 38.413 define for the NGAP Initial UE Message?", "sources": [{"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S1", "section_number": "5.5.1.2.4", "section_title": "Initial registration accepted by the network", "chunk_id": "ts-24.501-r18-v18.14.0-5.5.1.2.4-s1-c0018", "text": "5GMM capability IE of the REGISTRATION REQUEST message, the AMF may include the RAN timing synchronization IE with the RecReq bit set to \"Reconnection requested\" in the REGISTRATION ACCEPT message.\n\nIf the AMF receives the initial registration request along with the mobile IAB-indication over N2 reference point (see TS 38.413 [31]) from UE and the UE is authorized to operate as an MBSR based on the subscription information and local policy (see 3GPP TS 23.501 [8]), the AMF shall include the Feature authorization indication IE in the REGISTRATION ACCEPT message and shall set the MBSRAI field to \"authorized to operate as MBSR\". If the AMF receives the initial registration request along with the mobile IAB-indication over N2 reference point (see TS 38.413 [31]) from UE and the UE is not authorized to operate as an MBSR based on the subscription information and local policy but can operate as a UE, the AMF shall include the Feature authorization indication IE in the REGISTRATION ACCEPT message and shall set the MBSRAI field to \"not authorized to operate as MBSR but allowed to operate as a UE\".\n\nIf the UE supports user plane positioning using LCS-UPP, SUPL, or both, the AMF shall set the LCS-UPP bit, the SUPL bit, or both in the 5GS network feature support IE of the REGISTRATION ACCEPT message as specified in 3GPP TS 24.572 [64].\n\nUpon receipt of the REGISTRATION ACCEPT message, the UE shall reset the registration attempt counter, enter state 5GMM-REGISTERED and set the 5GS update status to 5U1 UPDATED."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S2", "section_number": "5.3.3", "section_title": "Temporary identities", "chunk_id": "ts-24.501-r18-v18.14.0-5.3.3-s1-c0002", "text": "has three main components:\n\na)\tthe AMF set ID that uniquely identifies the AMF set within the AMF region;\n\nb)\tthe AMF pointer that identifies one or more AMFs within the AMF set; and\n\nc)\tthe 5G-TMSI.\n\nA UE supporting N1 mode includes a valid 5G-GUTI, if any is available, in the REGISTRATION REQUEST and DEREGISTRATION REQUEST messages. In the SERVICE REQUEST message, the UE includes a valid 5G-S-TMSI as user identity. The AMF shall assign a new 5G-GUTI for a particular UE:\n\na)\tduring a successful initial registration procedure;\n\nb)\tduring a successful registration procedure for mobility registration update;\n\nc)\tafter a successful service request procedure invoked as a response to a paging request from the network and before the:\n\n1)\trelease of the N1 NAS signalling connection; or\n\n2)\tsuspension of the N1 NAS signalling connection due to user plane CIoT 5GS optimization i.e. before the UE and the AMF enter 5GMM-IDLE mode with suspend indication;\n\nas specified in clause 5.4.4.1; and\n\nd)\tafter the AMF receives an indication from the lower layers that it has received the NGAP UE context resume request message as specified in 3GPP TS 38.413 [31] for a UE in 5GMM-IDLE mode with suspend indication and this resumption is a response to a paging request from the network, and before the:\n\n1)\trelease of the N1 NAS signalling connection; or\n\n2)\tsuspension of the N1 NAS signalling connection due to user plane CIoT 5GS optimization i.e. before the UE and the AMF enter 5GMM-IDLE mode with suspend indication;\n\nas specified in clause 5.4.4.1."}, {"specification_id": "TS 24.501", "release": 18, "version": "18.14.0", "source_id": "S3", "section_number": "5.6.3.3", "section_title": "Notification procedure completion", "chunk_id": "ts-24.501-r18-v18.14.0-5.6.3.3-s1-c0001", "text": "Upon reception of SERVICE REQUEST message, CONTROL PLANE SERVICE REQUEST message or REGISTRATION REQUEST message, the AMF shall stop timer T3565 and proceed service request procedure as specified in clauses 5.6.3.1 or registration procedure for mobility and periodic registration update as specified in clauses 5.5.1.3. If no user-plane resources of PDU session(s) need to be re-established, the AMF should notify the SMF that the UE was reachable but did not accept to re-establish the user-plane resources of PDU session(s).\n\nWhen the 5GMM entity in the AMF receives an indication from the lower layer that it has received the NGAP UE context resume request message as specified in 3GPP TS 38.413 [31], the AMF shall stop timer T3565.\n\nUpon reception of NOTIFICATION RESPONSE message over non-3GPP access, the AMF shall stop timer T3565 and should notify the SMF that the UE is unreachable.\n\nIf the NOTIFICATION RESPONSE message includes the PDU session status information element, then:\n\na)\tfor single access PDU sessions, the AMF shall:\n\n1)\tperform a local release of all those PDU sessions which are not in 5GSM state PDU SESSION INACTIVE on the AMF side associated with 3GPP access, but are indicated by the UE in the PDU session status information element in the NOTIFICATION RESPONSE message as being in 5GSM state PDU SESSION INACTIVE; and\n\n2)\tshall request the SMF to perform a local release of all those PDU sessions associated with 3GPP access. If any of those PDU sessions is associated with one or more multicast MBS sessions, the SMF shall consider the UE as removed from the associated multicast MBS sessions; and\n\nb)\tFor MA PDU sessions, the AMF shall:"}, {"specification_id": "TS 23.501", "release": 18, "version": "18.12.0", "source_id": "S4", "section_number": "5.4.9.1", "section_title": "General", "chunk_id": "ts-23.501-r18-v18.12.0-5.4.9.1-s1-c0001", "text": "The RAN and UE may use a Wake Up Signal (WUS) to reduce the UE's idle mode power consumption. The RAN sends the WUS shortly before the UE's paging occasion. The WUS feature enables UEs to determine that in the paging occasions immediately following their WUS occasion they will not be paged if their WUS is not transmitted, or that they might be paged if their WUS is transmitted (see TS 36.304 [52]).\n\nTo avoid waking up UEs due to an AMF paging other UEs across multiple cells (e.g. due to frequent UE mobility and/or for low paging latency services such as VoLTE), the use of WUS by the ng-eNB and the UE is restricted to the last used cell, i.e. the cell in which the UE's RRC connection was last released. To support this:\n\na)\tng-eNBs should provide the Recommended Cells for Paging IE in the Information on Recommended Cells and RAN Nodes for Paging IE (see TS 38.413 [34]) to the AMF in the NGAP UE Context Release Complete, UE Context Suspend Request and UE Context Resume Request messages;\n\nb)\tif received during the last NGAP UE Context Release Complete or UE Context Suspend Request message, the AMF provides (without modification) the Recommended Cells for Paging as Assistance Data for Recommended Cells IE in the Assistance Data for Paging IE within the NGAP Paging message to the RAN (see also TS 38.413 [34]); and\n\nc)\tthe AMF shall delete (or mark as invalid) the Information On Recommended Cells And RAND nodes For Paging when a new NGAP association is established for the UE."}]}
````


### Generated citations and resolved passages

_No citations returned._

### Reviewer fields

-   Correctness (0--2): **N/A --- outside-corpus case; evaluated by
    abstention.**
-   Faithfulness (claim, label, evidence):
    -   N/A --- The answer contains no claim about the ASN.1 IE set.
-   Fully supported claims / total claims: **N/A --- No factual claims
    to score.**
-   Citation review (claim, citation, label, evidence):
    -   N/A --- No citations were returned; no citation--claim link
        exists.
-   Identifier and metadata check: **PASS** --- The supplied check
    reports `True`; no answer citations were emitted.
-   Semantic abstention (outside-corpus cases): **PASS** --- The model
    correctly refuses to invent TS 38.413 ASN.1 details that are not in
    the supplied corpus.
-   Unsupported information or fabricated citations: None.
-   Reviewer comments: Exact refusal matches the reference answer. The
    retrieved TS 23.501/24.501 passages do not contain the NGAP Initial
    UE Message ASN.1 definition.
