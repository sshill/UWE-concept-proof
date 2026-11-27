# Military Communications at a Generational Crossroads: From Franklin Roosevelt’s Walkie-Talkie to the Networked Game-Changer of Modern Warfare
## C4ISR Communications Architecture, 3-Tier Taxonomy & Canonical C2 Command Center Matrix

* **Document ID:** `KB-UWE-C4ISR-001`
* **Classification:** UWE Operational Doctrine & C4ISR Standard
* **Author:** Serhii Khylevych (Principal Systems Architect, MilTech Strategist)
* **Date Published:** Aug 9, 2026 (Live LinkedIn Pulse Architecture)
* **Canonical Link:** [LinkedIn Pulse Article](https://www.linkedin.com/pulse/military-communications-generational-crossroads-from-modern-serhii-wjdaf/)
* **Status:** 🟢 **DOCTRINAL CANON & ARCHITECTURAL FOUNDATION**

---

## 1. Preamble: The Historical Myth of Resistance to Innovation

In the history of military technology, there is a popular urban legend about how the first portable Motorola radios (Galvin Manufacturing Corp.) fought their way to the front lines of World War II. The story goes that conservative generals in the U.S. Army Signal Corps stubbornly refused to adopt the first "walkie-talkies" (SCR-300 backpacks) and "handie-talkies" (SCR-536 handhelds). Only direct, forceful intervention by President Franklin Roosevelt’s security detail—who demonstrated the devices' effectiveness to the President, bypassing bureaucratic hurdles—forced the military leadership to abandon their skepticism.

While real-world archives suggest a more systematic testing process, this myth illustrates an eternal truth: **military bureaucracy and traditional doctrines almost always resist radical technological shifts.** Today, amidst the Russo-Ukrainian war, the Armed Forces of Ukraine face a similar challenge. However, the modern problem is significantly more complex: attempting to adapt civilian technology to the requirements of the Forward Edge of the Battle Area (FEBA) often clashes not just with bureaucracy, but with the fundamental laws of physics, signals intelligence (SIGINT/ESM), and the dynamics of maneuver warfare.

---

## 2. Deconstruction of Frontline Civilian Cellular: The Tactical LTE Trap

Attempts to implement tactical LTE on the front line by individual enthusiasts, specific combat units (such as the 3rd Separate Assault Brigade or the K2 unit of the 54th Mechanized Brigade), and specialized directorates (GUS) are a logical reaction to the "digital starvation" of the front. However, adapting commercial civilian technologies is fundamentally insufficient for modern warfare.

The modern front line requires far more than basic telemetry or voice. The key requirement is the **massive volume of streaming data** (hundreds of real-time, low-latency, uncompressed video feeds from reconnaissance and strike UAVs/UGVs) under extreme electromagnetic saturation.

In these conditions, civilian LTE protocols fail across three critical criteria:
1. **Integrity (Data Reliability):** Under enemy EW, civilian packets drop en masse, causing video streams to freeze at decisive moments.
2. **Survivability (Network Resilience):** Critically dependent on core network (EPC/5GC) stability. Severed backhaul collapses the entire bubble.
3. **LPI/Stealth:** Distinct, standard emission signatures are triangulated via TDoA by enemy SIGINT (Leer-3, Zhitel) within seconds for artillery strikes.

### The Static Tower Death-Trap in the 50-km Kill Zone
Modern artillery and drone warfare, with an active kill-zone reaching 20–50 km deep, renders static communication infrastructure completely untenable. Traditional cellular topology—relying on high masts and static base stations—turns equipment and signal personnel into immediate targets.

* **The Tactical Exception:** Static nodes are viable strictly as **deeply hardened, reinforced underground strongpoints (OPs)** capable of withstanding guided bombs (KAB-1500) and 152mm shells. Forward-deployed antennas must be viewed strictly as **cheap, disposable consumables** that enemy strikes will destroy repeatedly, and which signal units must be prepared to replace in minutes.
* **Operational Classification:** Civilian LTE is strictly a **"best-effort" secondary overlay**, never a primary C2 conduit. It functions solely as a fallback for non-critical logistics traffic when hardened military vectors are degraded.

---

## 3. The C4 Command Architecture in UWE: Purpose, Manned-Unmanned Continuum & HAL Contracts

Command, Control, Communications, and Computers (C4) in the Unmanned Warfare Engine (UWE) is not a standalone seventh physical domain: it is the software-defined cognitive meta-layer, multi-bearer spectrum fabric, and high-speed orchestration bus governing all six physical operational domains (`UAV`, `UCV`, `UGV`, `USV`, `UUV`, `UOV`). The modern architecture explicitly fuses Communications, Electronic Warfare (EW), and Cybersecurity into a unified, cyber-physical transport and defense layer. Within this architectural framework, Command & Control (C2) functions as the sovereign cognitive core—further detailed in Section 3.3—while Intelligence, Surveillance, and Reconnaissance (ISR) assets are treated strictly as sensor-to-shooter target-processing pipeline components dynamically orchestrated and scheduled by the C2/control stack.

### 3.0 The C4 Cyber-Physical Architecture Blueprint

The C4 architecture translates the Multi-Domain Operations (MDO) strategic intent into real-time Cyber-Physical Systems (CPS) execution across all physical domains. The architecture strictly separates the **EAL Environmental World Model (Pure Kinematic Physics Barrier)** from the **C4 Cyber-Defense & Transport Fabric**, while streaming MDO inputs directly into the **C2 Sovereign Cognitive Core**:

```mermaid
flowchart TD
  subgraph COL1["COLUMN 1: MDO STRATEGIC ENVELOPE & ISR PIPELINE"]
    MDO["<b>Streamlined MDO Envelope</b><br/>Air · Land · Sea · Subsea · Space<br/>• Sovereign Strategic Intent & ROE<br/>• Lethal CPM Tokens (Moore: 2-3 CPM)"]
    ISR["<b>Subordinate ISR Target Pipeline</b><br/>• Real-Time ATR Classification<br/>• Threat Priority Scoring<br/>• Emits Normalized TargetVector"]
    AGGR["<b>Bidirectional Dynamic Aggregation</b><br/>• Downlink: Senior Heavy Offload & Masking<br/>• Uplink: Junior Mesh Restoration & Relays"]
    MDO --> ISR
    ISR --> AGGR
  end

  subgraph COL2["COLUMN 2: C4 COGNITIVE META-LAYER (UWE ENGINE)"]
    C2["<b>C2 Sovereign Cognitive Core</b><br/>• Moore-Plumley Law (CPM 2-3 vs APM 300-400)<br/>• ICrossDomainKillWebRouter (Microsecond Match)<br/>• Dynamic Officer Ranking (Ry: 1..6)"]
    COMMS["<b>Unified Multi-Bearer Comms Fabric</b><br/>• Dynamic Optical Mobility (Micro-Spool/FSO/Seabed)<br/>• Stratospheric Laser (HAWK) & Orbital (CONDOR)<br/>• IMultiBearerCommsGateway (Hitless Failover)"]
    EW["<b>Cumulative Cyber-EW Continuum (Ew)</b><br/>• 8 Phases: [D] Detect → [B] Barrage → [P] DF →<br/>  [M] Mask → [S] Spot → [R] Protocol → [F] Spoof → [I] Intrusion<br/>• IElectronicWarfareResilienceGovernor"]
    CYBER["<b>Zero-Trust Cybersecurity Bus</b><br/>• Line-Rate eBPF/XDP Discard (10-40 Gbps)<br/>• State-Machine Anti-APT & Session HMAC Passports<br/>• Air-Gapped Post-Quantum (QKD) Crypto Core"]
    C2 <--> COMMS
    C2 <--> EW
    C2 <--> CYBER
  end

  subgraph COL3["COLUMN 3: CPS HARDWARE & HAL EXECUTION"]
    CARRIER["<b>Manned & UxS Carrier Payloads</b><br/>• Hardened Bunkers (C4) · Mobile CPs (C2) · ПКП (A)<br/>• Modular UxS Hosts (UAV, UGV, USV, UUV, UOV)<br/>• IC2PayloadHost Driver Interface"]
    BEARERS["<b>Physical Comms Actuators</b><br/>• High-Tensile Optical Micro-Spool Dispensers<br/>• Gimbaled Airborne/Space FSO Optical Heads<br/>• Tactical SDR Frontends & Acoustic Transceivers"]
    SPECTRAL["<b>RF & Spectral Actuators</b><br/>• Fast GaN RF Synthesizers (&lt;1 µs PLL)<br/>• Digital AESA Null-Steering Arrays (&gt;30 dB)<br/>• CWDM & Coherent DWDM ROADM Filters"]
    POWER["<b>Operational Power Index (Ac) & Thermal HAL</b><br/>• Tri-fold: Compute TOPS + Watts + Thermal Margin<br/>• IPowerEnergy::C2PowerBudgetManager<br/>• Conductive Cold-Wall & Active Thermal Throttling"]
    CARRIER --> BEARERS
    CARRIER --> SPECTRAL
    CARRIER --> POWER
  end

  subgraph EAL_SIDECAR["DEDICATED PHYSICAL SIDECAR (STRICT SEPARATION FROM CYBERSECURITY)"]
    EAL["<b>EAL: Cyber-Physical World Model (HLD-0) — Dynamic 4D Tensor</b><br/>• Ground Truth: METOC (JP 3-59) · Terramechanics (Soil Shear) · Hydrodynamics (Wave Slamming 15G) · Aero (L/D Polars)<br/>• <b>Pre-Flight Kinematic Feasibility Barrier:</b> Blocks physically impossible missions before C4 routing (Pure Physics, Zero Cyber Logic)"]
  end

  MDO ==>|Sovereign Orders & TargetVector| C2
  EAL -.->|Kinematic Feasibility Gate| C2
  COMMS <==>|Sub-Packet Routing| BEARERS
  EW <==>|Spectral Synthesis & Hop Control| SPECTRAL
  CYBER <==>|Hardware Token Verification| CARRIER
  C2 ==>|HAL Driver Directives & Thermal Gate| POWER
```

### 3.1 The Manned-Unmanned C2 Continuum & The "Any Carrier is a C2 Node" Law
C2 in the UWE architecture is a **unified, unbroken cyber-physical continuum**. It explicitly integrates all manned command installations and formations (hardened underground command bunkers, mobile command staff vehicles, tactical operations centers) working in symbiotic harmony with uncrewed robotic fleets (UxS) carrying modular, uncrewed C2 payload modules.

> **Law III of UWE — Hardware Abstraction & Decoupled Lethality:**  
> *The physical chassis operates as an invariant robotic carrier. Command & Control capabilities, like lethal payloads or OWM status, are decoupled modular software-hardware payloads integrated via standardized Hardware Abstraction Layer (HAL) contracts.*

In UWE, C2 capability is not locked to fixed physical structures. Any robotic platform across any of the six physical domains—as well as any manned command vehicle or hardened bunker—can act as an active C2 node by hosting a modular C2 payload. This creates a scalable Kill-Web where tactical authority, sensor fusion, and communications routing flow dynamically through whichever manned or uncrewed node possesses the optimal line-of-sight, compute headroom, and electromagnetic survivability.

### 3.2 Standardized HAL Contracts for C2 Carrier Integration
The interaction between the invariant kinematic platform and the modular C2 payload is governed strictly by deterministic Hardware Abstraction Layer contracts:

1. **`IC2PayloadHost`:** Governs host-payload lifecycle management (initialization, standby, emergency shutdown), monitors thermal dissipation, vibration levels, and passes carrier kinematic state vectors to the C2 stack.
2. **`ICrossDomainKillWebRouter`:** Coordinates distributed sensor-to-shooter telemetry, resolving heterogeneous multi-domain data into unified tactical execution tokens across air, ground, maritime, and orbital nodes.
3. **`IMultiBearerCommsGateway`:** Enforces sub-millisecond physical bearer arbitration and hitless failover across spooled optical fiber, SDR MANET, directional RF, and LEO satellite links.
4. **`IElectronicWarfareResilienceGovernor`:** Dynamically modulates edge compute clock frequencies, prioritizes cognitive message queues, and enforces degraded-mode throughput floors under electronic jamming.
5. **`IPowerEnergy::C2PowerBudgetManager`:** Arbitrates the carrier's energy bus between propulsion and C2 computing, ensuring guaranteed energy reserves for critical compute and transmission.

### 3.3 The Moore-Plumley Command Paradigm in Autonomous Environments
The integration of human intent with machine execution strictly follows the **Moore-Plumley Command Model**, codified in depth in [The Cyber-Physical Officer](https://sshill.github.io/UWE-concept-proof/c2/officer.html):

* **The Human Commander (Lt. Col. Hal Moore):** Holds sovereign constitutional authority, moral responsibility, and delivers deliberate **Commands Per Minute (CPM: 2–3)** via cryptographically signed tokens.
* **The Master Sergeant (UWE Engine / CSM Basil Plumley):** Controls the mechanical execution, managing **Actions Per Minute (APM: 300–400)** at machine speed: spatial maneuvers, radio frequency hopping, and millisecond Kill-Web routing.

In autonomous warfare, edge nodes execute high-rate kinematic APM autonomously according to pre-authorized rules of engagement. Lethal release authority strictly requires human CPM sanction over a secure token bridge, or execution of a pre-signed sovereign mandate under full EW severance.

---

## 4. The Cumulative Cyber-EW Lifecycle Continuum (Character 5: `E_w`)

Electronic warfare in UWE is modeled as an **8-phase cumulative continuum**. Higher phases strictly require the successful execution of all preceding phases:

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│                 THE 8-PHASE CUMULATIVE CYBER-EW CONTINUUM                   │
├─────────────────────────────────────────────────────────────────────────────┤
│  [D] Detection  ──►  [B] Barrage  ──►  [P] Direction Finding  ──►  [M] Mask │
│        │                   │                   │                      │     │
│        ▼                   ▼                   ▼                      ▼     │
│  [S] Selective  ──►  [R] Protocol ──►  [F] Spoofing  ──►  [I] Intrusion     │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 4.1 Principle of Bidirectional Dynamic Aggregation
A core architectural law of UWE C2 is that **aggregation between senior and junior nodes is strictly bidirectional**:

1. **Downlink Resource Augmentation & Substitution (Senior $\rightarrow$ Junior):**  
   Senior C2 nodes augment, supplement, or substitute the operational capabilities of junior nodes. When a forward drone or robotic scout faces complex EW, the senior node offloads heavy neural inference, executes high-power multi-channel direction finding, synthesizes inverse spectral masks, or throttles junior compute to preserve precious battery reserves by temporarily reducing junior nodes to "dumb sensor pickets."
2. **Uplink Survivability & Connectivity Restoration (Junior $\rightarrow$ Senior):**  
   Simultaneously, junior nodes maintain the connectivity and ensure the survivability of the senior node. Distributed junior nodes act as sacrificial RF repeaters, decoys drawing hostile artillery triangulation away from the senior command post, and forward sensor pickets. If the senior node's primary high-power communications are jammed or severed, junior nodes autonomously bridge fragmented links, re-establishing the senior node's Kill-Web connectivity via low-probability-of-intercept mesh hops or spooled optical fiber.

### 4.2 Detailed Phase Deconstruction & Operational Doctrine:
1. **Phase 1: Detection (`D`) — Spectral Energy Intercept & Threshold Trigger:**
   * *Doctrinal Role:* The initial tripwire of the electromagnetic battlefield. Passively scans predefined spectrum windows to register anomalous RF power spikes above the ambient noise floor (e.g., miniature intercept receivers like "Tsukorok").
   * *Compute & Power Envelope:* Extremely low (<1W, 8-bit MCU or analog comparator, zero DSP overhead).
2. **Phase 2: Barrage Dump Jamming (`B`) — Broadband Electromagnetic Denial:**
   * *Doctrinal Role:* Raw, uncoordinated electromagnetic suppression. Transmits high-power Gaussian white noise across wide operational bands to create an immediate "noise dome" ("brick" jammer), denying enemy control channels at the cost of blinding friendly unshielded receivers.
   * *Compute & Power Envelope:* Minimal compute, massive electrical power and high RF power-amplifier thermal dissipation (50–200W RF).
3. **Phase 3: Direction Finding & Spatial Profiling (`P`) — Multi-Node Angle Tracking:**
   * *Doctrinal Role:* Spatial localization of hostile emitters. Correlates Time Difference of Arrival (TDoA) and Angle of Arrival (AoA) phase data across synchronized spatial antenna arrays to fix enemy transmitter coordinates for artillery or drone counter-strikes.
   * *Compute & Power Envelope:* High-speed multi-channel ADCs, phase-coherent clocking, FPGA cross-correlation engines (5–15W).
4. **Phase 4: Demodulation & Counter-Mask Synthesis (`M`) — Inverse Waveform Matching:**
   * *Doctrinal Role:* Cognitive signal dissection. Extracts modulation schemes (FHSS, DSSS, OFDM) and instantaneous bandwidth parameters of hostile emissions, generating real-time digital inverse spectral cancellation masks.
   * *Compute & Power Envelope:* Dedicated DSP arrays, continuous $\ge 4096$-bin FFT processing, sub-millisecond waveform synthesis (15–30W).
5. **Phase 5: Selective Smart Jamming (`S`) — Agile Hop-Following Spot Suppression:**
   * *Doctrinal Role:* Precision spectral interdiction. Employs fast frequency-synthesizers to track hostile frequency-hopping sequences in real time, injecting targeted jamming energy strictly into the enemy's active channels while leaving friendly adjacent frequencies completely clean.
   * *Compute & Power Envelope:* Sub-microsecond synthesizer PLL agility, real-time SDR firmware control, high-efficiency GaN power amplifiers (20–60W).
6. **Phase 6: Network Protocol Decoding (`R`) — Frame Dissection & TDMA Synchronization:**
   * *Doctrinal Role:* Data-link penetration. Demodulates hostile MAC and physical layer frames, extracts preamble timing, maps TDMA time-slot allocations, and parses unencrypted packet headers to expose network topology.
   * *Compute & Power Envelope:* Multi-core CPU/NPU protocol stack analyzers, real-time software-defined packet disassemblers (30–80W).
7. **Phase 7: Deceptive Spoofing (`F`) — Semantic Packet & Constellation Manipulation:**
   * *Doctrinal Role:* Electromagnetic cognitive deception. Injects syntactically valid but strategically false telemetry, generates coordinated fake GNSS constellations, and replays manipulated control packets to divert enemy autonomous systems into pre-planned kill-zones.
   * *Compute & Power Envelope:* Real-time protocol state machine emulation, sub-microsecond timing synchronization, high-fidelity SDR vector signal generators (40–100W).
8. **Phase 8: Network Intrusion & Cyber-EW (`I`) — Protocol Hijacking & Fleet Takeover:**
   * *Doctrinal Role:* The apex of cyber-physical warfare. Exploits cryptographic and firmware vulnerabilities over the air, desynchronizes hostile mesh routing cores, extracts session keys, and executes command-injection payloads to seize flight control of enemy robotic fleets in mid-air.
   * *Compute & Power Envelope:* Server-class edge AI/NPU running real-time neural exploit generation and cryptanalytic hardware accelerators (100–300W+).

---

## 5. Aggregate Operational Node Power Index & Resilience Matrix (Character 6: `A_c`)

> **The Fundamental Law of UWE Node Power Allocation:**  
> *In autonomous cyber-physical warfare, the sixth character ($A_c$) is NOT merely a silicon TOPS count. It is the **Aggregate Operational Node Power Index (Загальний операційний індекс потужності та ресурсоємності вузла)**, uniting compute density (TOPS/GBps), electrical energy budget (Watts, battery C-rate), and thermal dissipation envelope (cooling margin). A node cannot execute protocol decoding, AESA null-steering, or multi-stream Kill-Web routing without the required tri-fold physical envelope.*

The sixth character ($A_c$) designates the node's **combined compute, electrical power, and thermal management class** allocated to the distributed UWE processing mesh:

```text
┌───────┬───────────────────────────────┬────────────────┬──────────────┬───────────────┬───────────────────────────────────────────┐
│ CODE  │ HARDWARE CLASS & BENCHMARK    │ COMPUTE TOPS   │ MEMORY / BUS │ POWER / TDP   │ PRIMARY OPERATIONAL ENVELOPE & ROLE       │
├───────┼───────────────────────────────┼────────────────┼──────────────┼───────────────┼───────────────────────────────────────────┤
│   Z   │ Micro-ASIC / SmartNIC Wire    │ ≤ 0.5 TOPS     │ ≤ 256 MB     │ < 1W          │ Wire-rate packet drop, micro-fiber tether │
│   D   │ Low-Power Edge-AI SoC         │ 1 – 26 TOPS    │ 1 – 2 GB     │ 2.5 – 5W      │ Local sensor ATR, CWDM optical filter     │
│   B   │ Embedded AI Accelerator       │ 20 – 40 TOPS   │ 4 – 8 GB     │ 7 – 25W       │ Video analytics, eBPF UDP flood filtering │
│   S   │ Heavy Tactical Industrial SoM │ 100 – 275 TOPS │ 16 – 64 GB   │ 40 – 75W      │ Full C2 stack, hardware WAF, AESA nulls   │
│   F   │ Rugged SOSA 3U VPX Cluster    │ 300 – 1000 TOPS│ 64 – 128 GB  │ 150 – 500W    │ Theater Kill-Web routing, Zero-Trust mesh │
│   I   │ Quantum-Resilient Core Node   │ > 1000 TOPS    │ > 256 GB     │ > 1 kW        │ Strategic sovereign AI, QKD cryptosystem  │
└───────┴───────────────────────────────┴────────────────┴──────────────┴───────────────┴───────────────────────────────────────────┘
```

### 5.1 Detailed Silicon, Power & Thermal Profiles (Validated Industry Benchmarks):

1. **`Z`: Zero-RF / Pure Optical (Micro-ASIC Wire-Speed Filtering):**
   * *Hardware Benchmark:* Low-power micro-controller or vision SoC (e.g., Rockchip RV1106 / RV1103 with 0.5 TOPS NPU) or FPGA SmartNIC wired directly to single-mode micro-fiber (80/165 µm).
   * *Electrical & Thermal Envelope:* Power consumption **< 1W**; passive conductive heat sinking; runs on tiny internal LiPo cells for 4–12 hours.
   * *Cyber-Resilience & DDoS Role:* Wire-rate silicon packet discard against line-speed buffer flooding; guarantees zero-RF, unjammable delivery of lethal CPM tokens.
2. **`D`: Detection (Tactical Edge SoC & Single-Strand CWDM):**
   * *Hardware Benchmark:* Ultra-efficient structure-driven dataflow NPU module (e.g., [Hailo-8](https://hailo.ai/products/ai-accelerators/hailo-8-m-2-ai-acceleration-module/) delivering **26 TOPS INT8** at **~2.5W typical**, utilizing on-chip distributed SRAM without external memory bottlenecks).
   * *Electrical & Thermal Envelope:* Power budget **2.5–5W**; natural convection or minimal chassis thermal plate; 24–72 hours battery operation.
   * *Cyber-Resilience & DDoS Role:* Filters 10–50 Mbps corrupted telemetry flooding; isolates jammed RF frontends and falls back to local inertial dead-reckoning.
3. **`B`: Barrage / Edge Generative (Embedded AI Accelerator & Armored Trunk):**
   * *Hardware Benchmark:* Edge generative AI processors (e.g., [Hailo-10H](https://hailo.ai/products/ai-accelerators/hailo-10h-m-2-generative-ai-acceleration-module/) delivering **40 TOPS INT4 / 20 TOPS INT8** with 8GB LPDDR4X at **~2.5W**, or NVIDIA Jetson Orin Nano **20–40 TOPS** at **7–15W**).
   * *Electrical & Thermal Envelope:* Power budget **7–25W**; chassis-integrated thermal conduction plate; 1–3 weeks autonomous field deployment on vehicle 24V bus.
   * *Cyber-Resilience & DDoS Role:* Kernel-level eBPF/XDP stateful filters suppress 100–500 Mbps UDP storms; maintains a dedicated 9600-baud cryptographic command channel.
4. **`S`: Selective / Heavy Tactical Edge (Industrial Rugged SoM & Dense DWDM):**
   * *Hardware Benchmark:* High-rel tactical compute modules (e.g., [NVIDIA Jetson AGX Orin Industrial](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) delivering up to **248 TOPS INT8**, 64GB 256-bit LPDDR5 with ECC, 205 GB/s memory bandwidth, operating from **-40°C to +85°C**, or 3U VPX single-board computers like [Curtiss-Wright CHAMP-XD3](https://www.curtisswrightds.com/products/computing/dsp/3u-vpx/champ-xd3) powered by Intel Xeon D-1700 processors).
   * *Electrical & Thermal Envelope:* Power budget **40–75W** (module) up to **120W** (system); forced-air or sealed cold-wall conduction cooling; integrates with vehicle APU or heavy drone hybrid bus.
   * *Cyber-Resilience & DDoS Role:* Hardware Web Application Firewall (WAF) mitigates 10–50 Gbps L4–L7 API storms; coordinates digital beamforming null-steering (>30 dB jammer suppression).
5. **`F`: Fake / Spoofing (Rugged SOSA 3U VPX HPEC Cluster & Coherent ROADM):**
   * *Hardware Benchmark:* High-Performance Embedded Computing (HPEC) SOSA-aligned clusters pairing Intel Xeon D servers with GPGPU accelerators (e.g., [Curtiss-Wright VPX3-4936 / VPX3-730](https://www.curtisswrightds.com/products/computing/gpgpu/3u-vpx/vpx3-4936) with NVIDIA RTX 5000 Ada / Blackwell GPUs delivering massive parallel TFLOPS and hundreds of Tensor TOPS over 100GbE optical backplanes).
   * *Electrical & Thermal Envelope:* Power budget **150–500W**; circulating liquid-to-air heat exchangers; deployed in armored command vehicles (C2) or containerized shelters (C3).
   * *Cyber-Resilience & DDoS Role:* Zero-Trust microsegmentation isolates state-machine desynchronization botnets (100–500 Gbps); ATSSS dynamically reroutes uncompromised shards.
6. **`I`: Intrusion (Quantum-Resilient Sovereign Core & Multi-Core Fiber):**
   * *Hardware Benchmark:* Fault-tolerant datacenter compute clusters (>1000 TOPS effective) linked via Multi-Core Fiber (MCF) and Quantum Key Distribution (QKD).
   * *Electrical & Thermal Envelope:* Power budget **> 1 kW**; facility-grade precision climate control and redundant dual generator/UPS grid.
   * *Cyber-Resilience & DDoS Role:* Hardened against multi-terabit (>1–10 Tbps) nation-state Advanced Persistent Threats (APTs); air-gapped cryptographic cores guarantee strategic Kill-Web continuity.

---

## 6. The 3-Tier Military Communications Taxonomy

```text
┌─────────────────────────────────────────────────────────────────────────────┐
│                 THE 3-TIER MILITARY COMMUNICATIONS TAXONOMY                 │
├───────────────┬───────────────────────────────┬─────────────────────────────┤
│ TIER          │ HARDWARE & NETWORK STACK      │ UWE DOCTRINAL STATUS        │
├───────────────┼───────────────────────────────┼─────────────────────────────┤
│ Tier 1 (Old)  │ P-274M copper, TA-57, TDM/SDH │ Survival Lifeline (Zero-RF) │
├───────────────┼───────────────────────────────┼─────────────────────────────┤
│ Tier 2 (Base) │ Tactical MANET, Starlink, SM  │ Transitional Embryo         │
├───────────────┼───────────────────────────────┼─────────────────────────────┤
│ Tier 3 (NG)   │ UWE Multi-Bearer, Dynamic C2  │ Full Cyber-Physical Web     │
└───────────────┴───────────────────────────────┴─────────────────────────────┘
```

### 6.1 Tier 1: Old Plan (T1 — Legacy Terminal / Circuit-Switched TDM & SDH)
* **Hardware & Lines:** 
  * *Analog Voiceband:* Field copper wire (P-274M, P-268) with analog TA-57 magneto phones and P-193/194 switchboards based on voiceband channels (**канали ТЧ 0.3–3.4 kHz**).
  * *Digital Multiplexed Trunks (TDM / SDH):* High-capacity digital transmission lines based on Pulse-Code Modulation (**ІКМ-15/30, P-330**), Plesiochronous/Synchronous Digital Hierarchy (**PDH/SDH: E1 2.048 Mbps, E3 34 Mbps, STM-1 155 Mbps, STM-4 622 Mbps, STM-16 2.488 Gbps**) over balanced copper, coaxial cable, and first-generation optical links.
  * *Legacy Radios:* Motorola MOTOTRBO, APCO P25, DMR/VHF/UHF.
* **Capabilities:** 
  * Total independence from complex software stacks, modern operating systems, and IP routing tables.
  * Inductor-cranked analog handsets operate with zero external electrical power.
  * Zero radiofrequency emission along physical copper or buried optical lines (complete immunity to SIGINT/ESM).
  * High-speed TDM/SDH trunks deliver substantial, guaranteed bandwidth (up to multiple Gbps on STM-16) with zero packet jitter and strictly predictable hardware latency.
  * Massive strategic mobilization stockpiles available across all post-Soviet and NATO depots.
* **Why TDM/SDH is Fundamentally "Old Plan":**  
  Despite the substantial bandwidth of digital SDH trunks, TDM/SDH architectures are fundamentally Old Plan because they are **rigid, circuit-switched, static time-division pipelines**. They allocate fixed, pre-provisioned time slots rather than dynamic, packet-switched meshes. When a physical node or trunk is severed, TDM/SDH lacks autonomous Layer 3/4 dynamic re-routing, cognitive flow control, or adaptive cyber-resilience.
* **Why UWE Strictly Retains T1:**  
  UWE **does NOT discard** Old Plan assets. In near-peer warfare, when hostile electronic warfare burns through all wireless bands and EMP disables commercial routers, Tier 1 serves as the **ultimate survival lifeline**. UWE HAL acoustic and DTMF/FSK modems inject compact cryptographic tokens into 9600-baud analog copper lines and dedicated TDM time-slots, enabling basic sensor-to-shooter handoffs and 2–3 CPM lethal authorizations when all higher-tier networks are dark.

### 6.2 Tier 2: Base Plan (T2 — Transitional L3 Transport Pipeline)
* **Hardware & Lines:** Armored single-mode (SM 9/125) and multi-mode field fiber with ODC plugs. Fixed microwave relays (Ceragon, Radwin). Tactical MANET/SDR: Silvus SC4200/4400, TrellisWare, DTC Sol8SDR, L3Harris Falcon III/IV. Commercial LEO satellite terminals (Starlink).
* **Capabilities:** Full Layer 3 IP routing, uncompressed sensor telemetry transport, low-latency compressed video streaming (H.264/H.265) to command nodes.
* **Critical Deficiencies & Frontline Vulnerabilities (The Starlink Lesson):**
  * *Static Transport Pipeline:* Operates as an un-abstracted pipe lacking real-time environmental awareness; cannot adapt modulation dynamically to localized EW gradients.
  * *Exponential MANET Degradation:* Bandwidth degrades by a factor of $\approx 1/2^n$ with each mesh relay hop, causing video freeze under multi-drone operations.
  * *Starlink Vulnerabilities on the Ukrainian Frontline:*
    1. *Geofencing & Sovereign Denial:* Centralized policy controls restrict usage over water bodies and contested border regions.
    2. *Vulnerability of Ground Gateways:* Dependency on fixed, unhardened ground uplink stations outside the theater.
    3. *SIGINT Triangulation:* Ku/Ka-band phased array side-lobe emissions can be detected by specialized airborne electronic surveillance.
    4. *Downlink & GPS Jamming:* Localized jamming of GPS signals disables Starlink dish antenna steering and spatial alignment.
* **The UWE Conclusion:** Tier 2 represents only the **embryonic beginning of a true Kill-Web**. Without autonomous architecture, Tier 2 assets collapse under saturated electronic warfare. UWE compensates for these vulnerabilities through EAL dynamic link abstraction, sub-packet multi-bearer routing, and local edge caching.

### 6.3 Tier 3: NG Plan (T3 — UWE Dynamic Resource-Aware Processing Web)
* **Hardware & Stack:** Tactical 5G NR (3GPP Rel 17/18) expeditionary bubbles, Non-Terrestrial Networks (NTN multi-orbit LEO/MEO/GEO), micro-spooled optical fiber (10–20 km), Free-Space Optical (FSO) lasers, and cognitive SDRs with dynamic spectrum access (DSA).
* **Core Architectural Differentiator:**  
  UWE C2 does not merely route data packets; it executes **dynamic calculation and arbitration of C2 resources (Compute, Power, Thermal, and Bandwidth)** and task routing.
* **Mobile Distributed Processing:**  
  Unlike static commercial data centers, UWE C2 creates a **hyper-resilient, mobile distributed processing mesh**. By dynamically migrating workloads across moving platforms (UAVs, UGVs, USVs) based on local EW conditions and available TOPS, UWE achieves survivability and cognitive flexibility that exceeds fixed server infrastructures.

---

## 7. The Doctrinal Fiber Invariant & Dynamic Optical Mobility

> **THE LAW OF THE DYNAMIC OPTICAL BACKBONE:**  
> *Optical fiber is NOT a static, immovable trench infrastructure. Modern physical packaging enables optical transmission across dynamic, moving platforms in almost all operational media. Non-optical nodes are temporary, compromised operational exceptions dictated by extreme physical constraints, which must be overcome as deployable optical technology matures.*

### 7.1 Cross-Domain Optical Mobility in UWE:
1. **Kinematic Micro-Spools (Air & Ground):** High-tensile single-mode micro-fiber (80/165 µm) deployed from 10–20 km spools mounted on strike FPV copters (UCV) and ground scout robots (UGV). Delivers unjammable, zero-emission 4K telemetry through active EW zones.
2. **Subsea Optical Cables (Maritime & Seabed):** Armored benthic optical lines connect stationary seabed sentinels (UUV) and wave-piercing surface buoys (USV), enabling silent acoustic-to-optical gateway routing.
3. **Direct Laser Links for Stratospheric UAVs (HAPS / HALE):** High-Altitude Pseudo-Satellites and stabilized stratospheric UAVs operating at 18–22 km (e.g., Airbus Zephyr, AALTO) utilize low-SWaP airborne optical communication terminals such as [Mynaric HAWK](https://mynaric.com/). Operating above tropospheric cloud layers, direct Free-Space Optics (FSO) provide 1–10 Gbps bidirectional, unjammable laser crosslinks across hundreds of kilometers, creating an airborne optical backbone.
4. **Direct Optical Inter-Satellite Links for UOV (Orbital Space):** Low-Earth-Orbit SmallSats (UOV) utilize space-qualified laser terminals such as [Mynaric CONDOR Mk3](https://mynaric.com/) (compliant with U.S. Space Development Agency Tranche standards). CONDOR establishes high-speed (1–10 Gbps) inter-satellite crosslinks across distances up to 6,500 km, enabling instantaneous space-to-space and space-to-stratosphere data routing completely immune to terrestrial electronic warfare.

Wireless radio systems (RF Mesh, Tactical LTE/5G, SATCOM) are classified strictly as **auxiliary (допоміжними) vectors**, deployed exclusively where physical wire payout or direct optical line-of-sight is physically impossible.

---

## 8. The Canonical 6-Character C2 Command Center Matrix

To seamlessly integrate Command & Control nodes into UWE algorithmic processing, every command post and C2 payload is codified using the canonical 6-character matrix:

$$\mathbf{C2: [C_x R_y] - [T_c R_c] - [E_w A_c]}$$

```text
┌─────────────────────────┬─────────────────────────┬─────────────────────────┐
│       OCTET 1           │       OCTET 2           │       OCTET 3           │
│  [C_x R_y] Logistics    │  [T_c R_c] Generation   │  [E_w A_c] Cumulative   │
│   & Officer Rank        │   & Backbone Topology   │   EW & Compute Matrix   │
├─────────────────────────┼─────────────────────────┼─────────────────────────┤
│ C_x: Physical Container │ T_c: Generation Tier    │ E_w: Cumulative EW      │
│ R_y: Cyber-Officer Rank │ R_c: Backbone Topo      │ A_c: Operational Power  │
└─────────────────────────┴─────────────────────────┴─────────────────────────┘
```

### 8.1 Octet 1: `[C_x R_y]` — Logistics Resource Framework & Cyber-Officer Rank
* **`C_x` (Containerization — Physical Resource Framework):**  
  *Defines the SWaP-C boundary (mass, volume, electrical power, cooling budget) of the node, rather than dictating its operational role:*
  * `0` — **Wearable (C0):** <5 kg, battery-powered soldier wearable.
  * `1` — **Man-Portable (C1):** 5–25 kg, backpack or micro-drone payload.
  * `2` — **Light Mobile (C2):** 25–250 kg, 4x4 tactical vehicle or medium UGV/UAV carrier.
  * `3` — **Heavy Operational (C3):** 250–2,500 kg, containerized ISO shelter, heavy USV, surface ship.
  * `4` — **Deep Hardened Bunker (C4):** >2.5 t, hardened underground facility with dual grid/generator power.
  * `A` — **Airborne Command Post (ПКП):** Dedicated aircraft platform (BACN E-11A, E-7, HALE UAV).
  * `O` — **Orbital Space Platform:** Spacecraft bus operating in Low Earth Orbit (UOV).

* **`R_y` (Cyber-Officer & Edge Compute Rank 1..6):**  
  *Grounded in the doctrinal principles established in [The Cyber-Physical Officer](https://sshill.github.io/UWE-concept-proof/c2/officer.html):*
  * `1` — **Tactical Operator / Edge Sensor Router:** Low-level kinematics, sensor tracking, APM-focused.
  * `2` — **Platoon / Local Swarm Coordinator:** Directs multi-drone flight corridors, local deconfliction.
  * `3` — **Strike Coordinator:** Manages sensor-to-shooter matches, allocates kinetic assets.
  * `4` — **Fleet Commander (Moore-Plumley CPM 2–3):** Orchestrates multi-swarm operations, holds lethal release tokens.
  * `5` — **Cross-Domain Architect:** Coordinates Air-Ground-Sea-Space joint operations and gateway routing.
  * `6` — **Strategic Theater Commander:** Sovereign legal authority, strategic interdiction governance.

### 8.2 Octet 2: `[T_c R_c]` — Generation Tier & Dynamic Role Interchange
* **`T_c` (Generation Tier):**
  * *Provides baseline HAL contracts and prompt context for the node's tactical AI core:*
  * `O` — **Old Plan (T1):** TDM voiceband ТЧ/ІКМ, digital SDH trunks, analog lines, inductor acoustic interfaces.
  * `B` — **Base Plan (T2):** Layer 3 static IP transport pipe, MANET, commercial LEO satcom.
  * `N` — **Next-Gen (T3):** Tactical 5G NR/NTN, dynamic spectrum access, cognitive SDR.
  * `M` — **Multi-Tier Hybrid Hub:** Integrates T1, T2, and T3 simultaneously with dynamic bridging.

* **`R_c` (Backbone Integration & Data Center Federation):**
  * *Defines base comms topology with **dynamic role interchange**: junior nodes take over relay and restoration roles when senior nodes are suppressed; senior nodes dynamically offload processing from junior nodes or reduce junior nodes to "dumb terminals" during severe jamming to conserve energy:*
  * `T` — **Tactical Edge:** Isolated local autonomous field mesh.
  * `O` — **Operational Backbone:** Resilient connection of field units to fixed operational networks.
  * `S` — **Strategic Backbone:** Direct integration into national fixed fiber infrastructure (JADC2/NDBB).
  * `C` — **Clustered Federation:** Federation of distributed data centers and C4 cloud nodes.
  * `G` — **Global Sovereign Cloud:** Unified cross-domain space-air-ground-sea federated matrix.

### 8.3 Octet 3: `[E_w A_c]` — Cumulative EW & Aggregate Operational Power Matrix

#### Character 5: `E_w` (Cumulative EW Lifecycle Continuum)
Electronic warfare in UWE is structured as an **unbroken 8-phase cumulative progression**, where higher-order capabilities strictly depend on completing lower-order spectral tasks:
* `D` — **Detection (Energy Intercept):** Passive threshold trigger tripping on anomalous RF power spikes (e.g. "Tsukorok"). Zero DSP overhead.
* `B` — **Barrage (Noise Suppression):** High-power Gaussian white noise flood across wide bands to create an immediate local denial dome.
* `P` — **Direction Finding (Spatial Profiling):** TDoA/AoA phase correlation across synchronized multi-antenna arrays to pinpoint hostile emitter coordinates.
* `M` — **Demodulation / Mask (Inverse Matching):** Parameter extraction of hostile modulation and digital synthesis of real-time inverse spectral cancellation masks.
* `S` — **Selective Spot (Agile Jamming):** Fast frequency-hop tracking targeted strictly into active enemy channels without degrading friendly spectrum.
* `R` — **Protocol Decoding (Frame Dissection):** Demodulation of hostile MAC frames, mapping TDMA slot allocations, and header disassembly.
* `F` — **Spoofing (Deceptive Injection):** Generation of syntactically valid false telemetry, fake GNSS constellations, and coordinated replay deception.
* `I` — **Intrusion (Cyber-EW Takeover):** Over-the-air cryptographic exploit execution, desynchronizing hostile mesh routing, and seizing in-flight control of robotic fleets.

*Role of $E_w$ Indices in UWE:* This 8-letter hierarchy allows the UWE C2 algorithmic engine to instantly assess fleet electromagnetic readiness, routing EW countermeasure tasks strictly to nodes possessing the required silicon, phase agility, and antenna array geometry.

#### Character 6: `A_c` (Aggregate Operational Node Power Index)
As established in Section 5, $A_c$ is the **tri-fold physical metric of operational capability**: Compute Density (TOPS, memory bandwidth) + Electrical Energy Delivery (Watts, battery C-rate) + Thermal Dissipation Envelope (cooling headroom). It is directly governed by HAL contracts (`IPowerEnergy::C2PowerBudgetManager`, `IC2PayloadHost::GetChassisThermalMarginCelsius`).
* `Z` — **Zero-RF Micro-Power:** $\le 0.5$ TOPS, $\le 256$ MB RAM, $< 1$W power, wire-rate packet filtering on micro-fiber.
* `D` — **Detection Class:** $1\text{--}26$ TOPS ([Hailo-8](https://hailo.ai/products/ai-accelerators/hailo-8-m-2-ai-acceleration-module/)), $1\text{--}2$ GB RAM, $2.5\text{--}5$W power, CWDM optical filter.
* `B` — **Barrage / Edge Generative Class:** $20\text{--}40$ TOPS ([Hailo-10H](https://hailo.ai/products/ai-accelerators/hailo-10h-m-2-generative-ai-acceleration-module/) / Jetson Orin Nano), $4\text{--}8$ GB LPDDR4X/5, $7\text{--}25$W power, eBPF UDP flood suppression.
* `S` — **Selective / Heavy Tactical Class:** $100\text{--}275$ TOPS ([NVIDIA Jetson AGX Orin Industrial](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/) / [Curtiss-Wright CHAMP-XD3](https://www.curtisswrightds.com/products/computing/dsp/3u-vpx/champ-xd3)), $16\text{--}64$ GB ECC, $40\text{--}75$W power, WAF & AESA null-steering.
* `F` — **Fake / HPEC Cluster Class:** $300\text{--}1000$ TOPS ([Curtiss-Wright VPX3-4936 / VPX3-730](https://www.curtisswrightds.com/products/computing/gpgpu/3u-vpx/vpx3-4936)), $64\text{--}128$ GB, $150\text{--}500$W liquid/air, theater Kill-Web routing.
* `I` — **Intrusion / Sovereign Core Class:** $> 1000$ TOPS, $> 256$ GB, $> 1$ kW, Multi-Core Fiber + QKD, multi-terabit APT defense.

### 8.4 Token Examples in UWE Fleet Orchestration:
* 🏷️ `C2: 01-OT-DZ` — Trench soldier: Wearable $C_0$, Rank 1, Old Plan, Tactical local mesh, Detection EW (`D`), Zero-RF micro-spool (`Z`).
* 🏷️ `C2: 24-MO-SB` — Fleet Commander 4x4 CP: Mobile $C_2$, Rank 4, Multi-Tier, Operational backbone, Selective smart EW (`S`), Armored CWDM / GPU (`B`).
* 🏷️ `C2: A5-MS-FF` — Airborne Command Post (BACN/E-11A): Airborne $A$, Rank 5, Multi-Tier, Strategic backbone link, Spoofing EW (`F`), Coherent ROADM optical relay (`F`).
* 🏷️ `C2: 34-MR-SF` — Autonomous USV Littoral Hub: Heavy Marine $C_3$, Rank 4, Multi-Tier, Resilient mesh, Spoofing EW (`F`), High-Performance Tensor Core (`S`).
* 🏷️ `C2: 46-NC-II` — Strategic Deep Bunker: Bunker $C_4$, Rank 6, Next-Gen, Clustered Data Center Federation, Intrusion EW (`I`), Multi-Core Fiber + QKD (`I`).

---

## 9. Harmonization of Historical Tokens & UxS Dual-Token Matrix

### 9.1 Harmonization of Non-Systemic Legacy Tokens
Across the empirical benchmarks of the UWE cycle, C2 and C4I tokens are harmonized as follows:
* **`C2: MB-HR-GW` (Cases #32, #95, #96):** Mapped to **`C2: 24-MO-SB`** (Multi-Bearer High-Resilience Gateway Router).
* **`C4I: CD-MO-SR` (Cases #57, #58):** Mapped to **`C2: 45-NS-SF`** (Counter-Drone Multi-Domain Sovereign Resilient Cloud).

### 9.2 UxS Cross-Domain Dual-Token Gateway Matrix
Robotic platforms across the six physical domains that carry C2 payloads receive a **Dual Token** (`[UxS Primary Token] + [C2 Gateway Token]`):

| Domain & UxS Type | UxS Comms (6th Char) | Compatible C2 Container ($C_x$) | Gateway Translation Role | Dual-Token Example |
|---|:---:|:---:|---|---|
| **Tactical UAV** (C0–C1) | `W` (Wideband Mesh) | `C1` (Man-Portable Edge) | Forward airborne SDR mesh repeater | `UAV: AI-CP-HW` + `C2: 12-BT-SD` |
| **High-Altitude UAV** (C3–C4) | `W` / `S` (Satcom/AESA) | `A` (Airborne CP / ПКП) | BACN high-altitude theater gateway | `UAV: SA-HP-MW` + `C2: A5-MS-FF` |
| **Tactical UGV** (C1–C2) | `F` (Fiber-Optic) | `C1` / `C2` (Light Mobile) | Micro-spool to field mesh tether bridge | `UGV: TT-EH-DF` + `C2: 23-BO-SB` |
| **Heavy USV** (C2–C3) | `W` / `S` (Starlink/LEO) | `C3` (Manned/Floating Node) | Littoral surface hub & subsea-to-RF gateway | `USV: PO-EL-SW` + `C2: 34-MR-SF` |
| **Shelf/Littoral UUV** (C2–C3) | `A` (Acoustic) / `F` (STFOC) | `C2` / `C3` (Shelf Gateway) | Subsea acoustic-to-optical seabed node | `UUV: DP-EM-TF` + `C2: 24-MO-DZ` |
| **Orbital SmallSat** (C1–C2) | `L` (Laser OISL) | `O` (Orbital Platform) | LEO space-ground low-latency router | `UOV: OL-EE-PS` + `C2: O5-NC-FI` |

---

## 10. Hardware Abstraction Layer (HAL) Interfaces & C++ Code Contracts

The C2 comms and modular payload orchestration layer is codified into deterministic C++ HAL contracts:

```cpp
#pragma once
#include <cstdint>
#include <string>
#include <vector>

namespace uwe::hal::c2 {

enum class BearerType : uint8_t {
    OPTICAL_FIBER_SPOOL = 0,
    FIELD_FIBER_CWDM    = 1,
    TACTICAL_SDR_MANET  = 2,
    LEO_SATCOM_STARLINK = 3,
    FREE_SPACE_OPTICS   = 4,
    ACOUSTIC_MODEM_TDM  = 5
};

enum class DomainType : uint8_t {
    UAV = 0, UCV = 1, UGV = 2, USV = 3, UUV = 4, UOV = 5
};

struct TargetVector {
    uint64_t target_id;
    double latitude;
    double longitude;
    double altitude_or_depth;
    float velocity_vector[3];
    uint32_t classification_token;
    uint8_t threat_priority;
};

// HAL Contract: Host Carrier interface for Modular C2 Payloads
class IC2PayloadHost {
public:
    virtual ~IC2PayloadHost() = default;
    virtual bool InitializePayload() = 0;
    virtual bool ShutdownPayload(const std::string& reason) = 0;
    virtual float GetAvailableComputeWatts() const = 0;
    virtual float GetChassisThermalMarginCelsius() const = 0;
    virtual bool PassKinematicTelemetry(float lat, float lon, float alt, float heading) = 0;
};

// HAL Contract: Multi-Bearer Comms Gateway
class IMultiBearerCommsGateway {
public:
    virtual ~IMultiBearerCommsGateway() = default;
    virtual float EvaluateBearerHealth(BearerType bearer) const = 0;
    virtual bool SwitchBearer(BearerType primary, BearerType fallback) = 0;
    virtual void EnforceDDoSIsolation(uint32_t max_pps_threshold) = 0;
    virtual bool TransmitSurvivalToken(const uint8_t* token_bytes, size_t len) = 0;
};

// HAL Contract: Cross-Domain Kill-Web Router
class ICrossDomainKillWebRouter {
public:
    virtual ~ICrossDomainKillWebRouter() = default;
    virtual bool RouteEngagementOrder(const TargetVector& target, DomainType domain) = 0;
    virtual bool VerifySovereignCPMAuthorization(const uint8_t* ed25519_sig, size_t sig_len) = 0;
    virtual uint32_t GetActiveSwarmNodesCount() const = 0;
};

// HAL Contract: Electronic Warfare Resilience Governor
class IElectronicWarfareResilienceGovernor {
public:
    virtual ~IElectronicWarfareResilienceGovernor() = default;
    virtual uint8_t AssessEWPhase() const = 0; // Returns 1 (D) to 8 (I)
    virtual void ApplyClockThrottleForThermalRegulation(float scale_factor) = 0;
    virtual bool ReconfigureWaveformMask(const uint8_t* mask_profile, size_t len) = 0;
};

} // namespace uwe::hal::c2
```

---
*Authored by Serhii Khylevych. Codified in UWE Knowledge Base (KB-UWE-C4ISR-001).*
