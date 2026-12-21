#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# [AI_PROVENANCE: TIER_1_OLLAMA | MODEL: qwen2.5-coder:1.5b]
"""
Extended Empirical Benchmark Cases (#33 and #56-#111) and Vendors for UWE.
Autonomous Defense & Canonical C4 Architecture Integration.
"""

CASES_EXTENDED_DATA = [
    {
        "id": "33",
        "slug": "33-neuronautics-toroidal",
        "domain": "UCV",
        "name": "Neuronautics AI Toroidal Propeller Benchmark",
        "token": "UCV: MQ-EE-AR",
        "token_full": "UCV: Neuronautics AI Toroidal Propeller Benchmark • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IRotorcraftAeroacousticDynamics",
        "hal_def": "Neuronautics AI Toroidal Propeller Benchmark integrates standardized HAL contracts to ensure deterministic low-latency edge autonomy.",
        "vendor": "Neuronautics AI & Ukrainian Aeroacoustic Cluster",
        "vendor_slug": "neuronautics",
        "date": "2026-11-13",
        "source_name": "Facebook Reel",
        "source_url": "https://www.facebook.com/reel/1391513959448828",
        "advantages": [
            "Tip Vortex Dissipation:: Closed arch loop eliminates discrete tips; spreads vorticity into a curved sheet, dropping noise 4–6 dBA and shifting tonal BPF peaks (200–800 Hz) into broadband white noise (>2 kHz) attenuating within 40–50 m.",
            "Arch Load Sharing & Thin-Foil Recovery:: Closed loop acts as an arch truss (Euler's elastica), dropping bending loads 3–4x vs open cantilevers; enables ultrathin composite foils ($t/c \\approx 4\\text{--}5\\%$) halving profile drag ($C_{d0}$ from 0.030 to 0.015), neutralizing doubled wetted area ($2 \\times 0.5 = 1.0$) and recovering the 15% efficiency deficit.",
            "Bearingless Pitch Morphing:: Anisotropic composite tailoring ($[0^\\circ / \\pm 45^\\circ]$) or superelastic Nitinol enables root-driven cyclic/collective pitch morphing without mechanical bearings."
        ],
        "vulnerabilities": [
            "Gyroscopic Precession Cross-Coupling ($I_{zz}$):: Outer perimeter mass doubles polar inertia ($I_{zz}$), raising gyroscopic moments ($\\vec{M}_{\\text{gyro}} = I_{zz}(\\vec{\\Omega} \\times \\vec{\\omega}_{\\text{tilt}})$) by 50–70% during VTOL tilt; mandates reinforced motor bearings and tilt servos.",
            "Centrifugal Ballooning:: High RPM (>12,000) generates severe radial tension; demands continuous $0^\\circ$ fiber loops and expansion-tolerant root anchor sockets.",
            "Acoustic Ringing:: Closed loops can exhibit resonant flutter; requires Constrained Layer Damping (CLD viscoelastic film) between composite plies."
        ],
        "lesson": "3D-Printed Failure vs Composite Supremacy:** FDM 3D printing forces thick profiles ($t/c > 12\\%$) due to polymer weakness, causing an aerodynamic collapse ($S_{\\text{wet}} \\times 2$ plus high $C_{d0}$); aerospace composites reverse this via arch mechanics, yielding razor-thin foils ($t/c \\approx 4\\%$) that achieve full efficiency parity while delivering absolute acoustic masking.",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "56",
        "slug": "56-delta-c4isr",
        "domain": "C4",
        "name": "DELTA C4ISR & UWE Autonomous Orchestration Engine (Closing the C2 Decision Loop)",
        "token": "C4: 46-NC-IH",
        "token_full": "C4: DELTA C4ISR & UWE Autonomous Orchestration Engine (Closing the C2 Decision Loop) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ICombatFleetEnvironmentSolver",
        "hal_def": "DELTA C4ISR & UWE Autonomous Orchestration Engine (Closing the C2 Decision Loop) integrates standardized HAL contracts to ensure deterministic low-latency edge autonomy.",
        "vendor": "Center for Innovation and Defense Technologies (DELTA)",
        "vendor_slug": "delta-c4isr",
        "date": "2026-11-19",
        "source_name": "LinkedIn",
        "source_url": "https://lnkd.in/p/d2YJEydW",
        "advantages": [
            "Closing Gap 1 (Automated 4D Combat Solver):: Replaces human operator cognitive bottlenecks in \"Understand\" with real-time computation of EW attenuation, radar horizons, and terrain masking, synthesizing multi-echelon mission packages across $C_0\\text{--}C_4$ in microseconds.",
            "Sovereign Symbiosis with DELTA:: Integrates DELTA as the Situational Awareness COP (Common Operational Picture, Link 16 / MIP data) with UWE as the Cyber-Physical Fleet Execution Engine, feeding real-time BDA back into DELTA Mission Control.",
            "Scale Decoupling:: Eliminates 1:1 or 1:N pilot fatigue by shifting to autonomous, policy-bounded swarm kill-webs backed by 3M+ mission datasets."
        ],
        "vulnerabilities": [
            "Closing Gap 2 (Dynamic Mutating HAL vs. Button Push):: Traditional \"Act\" button-pushing fails under frontline RF jamming; autonomy requires onboard injection of mutating HAL contracts (e.g. GPS-loss -> VIO, radar -> nap-of-the-earth) executed strictly within operator policy envelopes.",
            "Bandwidth Choke Points in Contested EW:: Telemetry backhaul from millions of sorties demands local edge condensation to prevent RF signature blooms.",
            "Policy Enforcement Latency:: Onboard policy validation engines must operate under <10ms latency budgets to prevent deadlocks during high-G terminal terminal maneuvers."
        ],
        "lesson": "The Continuous Autonomous Combat Loop Law:** Validates UWE Law 3 (Hardware Abstraction & Decoupled Lethality) and Law 4 (Dual-Read Cognitive Synchronization). Connected warfare is incomplete when restricted to digital map visualization (DELTA alone); true combat superiority requires binding situational awareness to an autonomous cyber-physical execution engine (UWE) that replaces manual cognitive operational analysis with mathematical multi-echelon fleet trajectory solving and injects mutating HAL contracts down to edge effectors.",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "57",
        "slug": "57-cuas-airspace-governance",
        "domain": "C4",
        "name": "C2: Counter-Drone Airspace Governance & Autonomous Interdiction Shield (SIPRI EUNPDC Paper 102 / Tim De Zitter)",
        "token": "C4: 45-NS-SF",
        "token_full": "C4: C2: Counter-Drone Airspace Governance & Autonomous Interdiction Shield (SIPRI EUNPDC Paper 102 / Tim De Zitter) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ICounterUasArbitrationEngine",
        "hal_def": "C2: Counter-Drone Airspace Governance & Autonomous Interdiction Shield (SIPRI EUNPDC Paper 102 / Tim De Zitter) integrates standardized HAL contracts to ensure deterministic low-latency edge autonomy.",
        "vendor": "SIPRI & European Defense Architecture Consortium",
        "vendor_slug": "sipri-consortium",
        "date": "2026-11-19",
        "source_name": "LinkedIn",
        "source_url": "https://lnkd.in/p/djdZ6QRD",
        "advantages": [
            "Rejection of Flat MTCR Benchmarks (500kg / 300km):: Validates UWE Article 1 (*The Alt-Endurance Trap*). Proves that legacy MTCR and STANAG 4670 mass/altitude boxes fail to capture cheap ($500), low-altitude (30m AGL), long-range (700+ km) attritable foam/plywood drones carrying 5kg explosive trains with strategic cruise-missile impact.",
            "Operational Reconnaissance-Strike Role over Airframe Geometry:: Validates UWE Law 3 (Hardware Abstraction & Decoupled Lethality). Proves that static airframe geometry is inherently neutral; true threat classification depends on the transient software state and payload module (ISR, strike loitering, EW, signal relay) integrated onto an invariant $C_1/C_2$ chassis.",
            "Hardware Abstraction of Commercial COTS Diffusion:: Weaponization of mass consumer microelectronics, BLDC motors, and ESCs proves that modern aerial warfare relies on commodity hardware abstracted and governed by unified software execution loops."
        ],
        "vulnerabilities": [
            "The Regulatory / Bureaucratic Illusion vs. Attrition Warfare:: Peacetime hopes of stopping drone proliferation via tighter customs codes, arms-trade registers, and EU dual-use export directives are fundamentally flawed; ubiquitous consumer electronics cannot be cut off without collapsing global commerce, mandating scalable kinetic interception in the sky.",
            "Static \"Drone Wall\" Misconception:: Treating a drone wall as a physical fence of stationary radars and exquisite, multi-million-dollar surface-to-air missiles leads to rapid economic exhaustion; true defense requires a dynamic, software-defined containment line deploying swarms of cheap ($1k–$5k) autonomous interceptors.",
            "Administrative Jurisdictional Paralysis:: Relying on inter-agency meetings between border police, civil aviation, and military air defense creates deadly hours-long decision latency; multi-domain airspace defense requires microsecond Edge-AI deconfliction and cryptographically verified Machine-Readable RoE."
        ],
        "lesson": "The Software-Defined Interdiction Shield Law:** Validates UWE Law 3 (Decoupled Lethality) and the \"First to See, First to Strike\" Law. In high-intensity asymmetric saturation warfare, paper arms-control treaties and administrative border protocols are rendered void by COTS proliferation. Sovereign airspace integrity can be preserved only through a Software-Defined Containment Line—a continuous C4ISR battle-cloud (`C4I: CD-MO-SR`) that arbitrates sensor tracks in microseconds and neutralizes mass drone incursions with attritable autonomous interceptors operating at an exchange ratio where the interceptor is cheaper than the attacking threat.",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "58",
        "slug": "58-cyber-physical-officer",
        "domain": "C4",
        "name": "C2: The Cyber-Physical Officer & Zero-Human FLOT (RUSI Infantry Battalion vs UWE Fleet Doctrine)",
        "token": "C4: 45-NS-SF",
        "token_full": "C4: C2: The Cyber-Physical Officer & Zero-Human FLOT (RUSI Infantry Battalion vs UWE Fleet Doctrine) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ISwarmOrchestrator",
        "hal_def": "C2: The Cyber-Physical Officer & Zero-Human FLOT (RUSI Infantry Battalion vs UWE Fleet Doctrine) integrates standardized HAL contracts to ensure deterministic low-latency edge autonomy.",
        "vendor": "RUSI Strategic Defense Studies",
        "vendor_slug": "rusi-analysis",
        "date": "2026-11-19",
        "source_name": "RUSI Paper",
        "source_url": "https://www.linkedin.com/posts/preview-integrating-tactical-uavs-into-the-ugcPost-7529169117287714816-iXrA/",
        "advantages": [
            "Empirical Scale Reality (500–700 Drones/Week):: Conclusively shatters Western peacetime procurement illusions of low-volume \"Wunderwaffen\", validating UWE Law of Attrition Mass and continuous industrial consumption of modular robotic effectors.",
            "Uncrewed Logistics Supremacy:: Validates UWE Anti-1812 Engine and Environmental Abstraction Layer (EAL): in a transparent kill-zone, human-crewed wheeled logistics collapse under FPV saturation, requiring low-cost, expendable robotic resupply lines.",
            "High-efficiency kinematic integration under UWE C4 physical laws."
        ],
        "vulnerabilities": [
            "The 45% Battalion Personnel Trap & Fleet Officer Doctrine:: Shoehorning drone warfare into 18th-century infantry battalions consumes 45% of troops on manual piloting. UWE resolves this via the Naval Fleet Analogy: command shifts from riflemen with antennas to Cyber-Physical Fleet Officers directing autonomous flotillas.",
            "The \"Automation Won't Save Personnel\" Fallacy (The Moore-Plumley Paradigm):: RUSI's skepticism assumes 1:1 manual piloting. Under UWE's Moore-Plumley doctrine, the Commander provides CPM (2–3 decisions/min) moral intent, while the Invariant HAL Engine executes APM (300–400 actions/min) reflexive kinematics and edge-AI terminal lock, enabling 1 operator to oversee 15–20 autonomous effectors.",
            "Zero-Human FLOT & Standoff Deployment vs. Trench Mass:: Packing infantry into trenches in a transparent 700-FPV kill zone is demographic suicide. UWE strictly excludes human presence on the forward line, placing crews in the Yellow Zone (15 km behind FLOT) and scaling autonomous interdiction from 40 km to 300 km."
        ],
        "lesson": "The Standoff Cyber-Physical Fleet Law:** Validates UWE Law 2 (Hierarchical Containerization) and Law 3 (Hardware Abstraction & Decoupled Lethality). In saturation attrition warfare, military forces cannot survive by burdening biological infantry with manual drone tasks. Operational victory requires decoupling human personnel from the forward line, concentrating biological command authority in Yellow Zone standoff hubs (CPM moral intent), and fielding autonomous, containerized robotic fleets (APM execution) that project a Software-Defined Containment Line up to 300 km deep.",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "59",
        "slug": "59-aero-sentinel-g2",
        "domain": "UCV",
        "name": "Aero Sentinel G2 Tactical Multirotor (Aero Sol)",
        "token": "UCV: CQ-EB-AR",
        "token_full": "UCV: Aero Sentinel G2 Tactical Multirotor (Aero Sol) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IRotorcraftAeroacousticDynamics",
        "hal_def": "An acoustic-damped quadrotor flight controller minimizing propeller blade-vortex interaction noise while maintaining 80-minute hover loiter on swappable Li-ion packs.",
        "vendor": "Aero Sol Tactical",
        "vendor_slug": "aero-sentinel",
        "date": "2026-11-20",
        "source_name": "Aero Sentinel G2",
        "source_url": "https://aero-sentinel.com/sentinel-g2/",
        "advantages": [
            "Ultra-low acoustic signature (<29 dB at 200m standoff), enabling covert day/night squad ISTAR.",
            "Rapid pack deployment (sub-2 minute battery hot-swap) with dual EO/IR gimbal.",
            "High-efficiency kinematic integration under UWE UCV physical laws."
        ],
        "vulnerabilities": [
            "Wind envelope limited to <12 m/s; high hover power consumption in adverse weather.",
            "Direct line-of-sight RF datalink susceptible to front-line electronic warfare.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "60",
        "slug": "60-airbus-eurodrone",
        "domain": "UAV",
        "name": "Eurodrone MALE RPAS (Airbus Defence and Space)",
        "token": "UAV: AM-TD-DR",
        "token_full": "UAV: Eurodrone MALE RPAS (Airbus Defence and Space) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ITwinTurbopropFlightDirector",
        "hal_def": "A dual-redundant turboprop flight control system enforcing non-ITAR open avionics and full civil airspace airworthiness certification (STANAG 4671) across sovereign European theaters.",
        "vendor": "Airbus Defence and Space",
        "vendor_slug": "airbus-defence",
        "date": "2026-11-20",
        "source_name": "Airbus Eurodrone",
        "source_url": "https://www.airbus.com/en/products-services/defence/uas/eurodrone",
        "advantages": [
            "Massive 10,000 kg MTOW and 2,300 kg payload capacity with twin-turboprop redundancy.",
            "Direct integration into non-segregated European civil airspace without operational waivers.",
            "High-efficiency kinematic integration under UWE UAV physical laws."
        ],
        "vulnerabilities": [
            "Substantial thermal and radar cross-section (RCS) makes it vulnerable to long-range SAMs.",
            "Multi-national defense consortium bureaucracy introduces software update latency.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "61",
        "slug": "61-bae-taranis",
        "domain": "UAV",
        "name": "Taranis UCAV Demonstrator (BAE Systems)",
        "token": "UAV: AL-TK-WR",
        "token_full": "UAV: Taranis UCAV Demonstrator (BAE Systems) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ITaillessLowObservableFlightControl",
        "hal_def": "An autonomous multi-axis flight control law stabilizing an aerodynamically unstable flying-wing tailless airframe while dynamically managing serpentine infrared and radar cross-section signatures.",
        "vendor": "BAE Systems",
        "vendor_slug": "bae-systems",
        "date": "2026-11-20",
        "source_name": "BAE Systems Taranis",
        "source_url": "https://www.baesystems.com/en/product/taranis",
        "advantages": [
            "Extreme all-aspect radar cross-section (RCS) reduction with buried Rolls-Royce Adour turbofan.",
            "Autonomous waypoint routing and simulated weapon bay target engagement.",
            "High-efficiency kinematic integration under UWE UAV physical laws."
        ],
        "vulnerabilities": [
            "Complex, flight-critical fly-by-wire software vulnerable to aerodynamic surface flutter.",
            "High unit production cost prevents attritable mass deployment.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "62",
        "slug": "62-gdls-mutt",
        "domain": "UGV",
        "name": "MUTT 8x8 Tactical UGV (General Dynamics Land Systems)",
        "token": "UGV: GM-HE-MR",
        "token_full": "UGV: MUTT 8x8 Tactical UGV (General Dynamics Land Systems) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ISquadSupportUtilityKinematics",
        "hal_def": "An 8x8 skid-steer and hybrid-electric powertrain governor managing dynamic wheel torque vectoring, dismounted squad tethered/optical follow-me navigation, and exportable silent-watch power distribution.",
        "vendor": "General Dynamics Land Systems",
        "vendor_slug": "general-dynamics",
        "date": "2026-11-20",
        "source_name": "GDLS MUTT Systems",
        "source_url": "https://www.gdls.com/mutt/",
        "advantages": [
            "Massive 1,200 lb (544 kg) payload capacity and 8x8 mobility relieving soldier physical overburden.",
            "Hybrid-electric architecture providing 3+ kW exportable power and silent electric crawl capability.",
            "High-efficiency kinematic integration under UWE UGV physical laws."
        ],
        "vulnerabilities": [
            "Skid-steer kinematics induce severe tire scrubbing resistance and energy loss on high-friction surfaces.",
            "Visual/tether squad follow-me modes vulnerable to line-of-sight obstruction in complex wooded or rubble terrain.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "63",
        "slug": "63-ga-mq9b-skyguardian",
        "domain": "UAV",
        "name": "MQ-9B SkyGuardian (General Atomics Aeronautical Systems)",
        "token": "UAV: AM-TD-DR",
        "token_full": "UAV: MQ-9B SkyGuardian (General Atomics Aeronautical Systems) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ITurbopropHighAltitudeDirector",
        "hal_def": "An automated turboprop flight director managing all-weather STANAG 4671 certified flight regimes, detect-and-avoid radar, and high-altitude multi-payload sensor pods.",
        "vendor": "General Atomics Aeronautical Systems",
        "vendor_slug": "general-atomics",
        "date": "2026-11-20",
        "source_name": "GA-ASI MQ-9B",
        "source_url": "https://www.ga-asi.com/remotely-piloted-aircraft/mq-9b-skyguardian",
        "advantages": [
            "Extraordinary 40+ hour endurance and 40,000 ft service ceiling on heavy fuel.",
            "Robust dual-redundant SATCOM beyond-line-of-sight (BLOS) global C2 link.",
            "High-efficiency kinematic integration under UWE UAV physical laws."
        ],
        "vulnerabilities": [
            "Large physical footprint and radar signature make it an easy target in non-permissive air defense environments.",
            "Relies on paved runway infrastructure for take-off and landing.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "64",
        "slug": "64-elbit-hermes900",
        "domain": "UAV",
        "name": "Hermes 900 StarLiner (Elbit Systems)",
        "token": "UAV: AM-PD-DR",
        "token_full": "UAV: Hermes 900 StarLiner (Elbit Systems) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ICivilAirspaceCertificationGovernor",
        "hal_def": "An airworthiness compliance manager integrating IFR avionics, terrain avoidance, and heavy-fuel engine governors for seamless civilian airspace transit.",
        "vendor": "Elbit Systems",
        "vendor_slug": "elbit-systems",
        "date": "2026-11-20",
        "source_name": "Elbit Systems StarLiner",
        "source_url": "https://www.elbitsystems.com/blog/the-star-in-the-sky-elbit-systems-hermes-900-starliner",
        "advantages": [
            "Type-certified for non-segregated civilian airspace operations across Europe and Israel.",
            "Multi-sensor payload bay accommodating maritime radar, COMINT, and multispectral optical turrets simultaneously.",
            "High-efficiency kinematic integration under UWE UAV physical laws."
        ],
        "vulnerabilities": [
            "Piston engine limits transit speed to ~110 knots.",
            "Susceptible to electronic jamming on non-hardened datalinks.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "65",
        "slug": "65-honeywell-thawk",
        "domain": "UCV",
        "name": "T-Hawk MAV (Honeywell Aerospace)",
        "token": "UCV: CD-PI-AR",
        "token_full": "UCV: T-Hawk MAV (Honeywell Aerospace) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IDuctedFanHoverDirector",
        "hal_def": "A compact ducted-fan flight control law stabilizing an axial hover duct and electronic fuel-injected piston engine under high ground-effect turbulence.",
        "vendor": "Honeywell Aerospace",
        "vendor_slug": "honeywell",
        "date": "2026-11-20",
        "source_name": "Honeywell T-Hawk MAV",
        "source_url": "https://static1.squarespace.com/static/54f8af0ce4b087f9c65cf093/t/550826d4e4b0aae83a29f16b/1426597588911/T-Hawk+MAV.pdf",
        "advantages": [
            "Shrouded ducted-fan rotor provides safe operations around personnel and obstacles in confined urban corridors.",
            "Electronic fuel injection (ECU) on 2-stroke gasoline engine delivers 50-minute hover loiter and all-weather operation (-7°C to 49°C).",
            "High-efficiency kinematic integration under UWE UCV physical laws."
        ],
        "vulnerabilities": [
            "Severe acoustic signature (75 dBA at 100m) from high tip-speed ducted fan and 2-stroke piston exhaust.",
            "Forward airspeed capped at 40 knots; high fuel consumption compared to electric micro-rotors.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "66",
        "slug": "66-lm-rq170-sentinel",
        "domain": "UAV",
        "name": "RQ-170 Sentinel (Lockheed Martin Skunk Works)",
        "token": "UAV: AH-TR-SS",
        "token_full": "UAV: RQ-170 Sentinel (Lockheed Martin Skunk Works) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IStealthFlyingWingDirector",
        "hal_def": "An autonomous stealth flying-wing navigation interface optimizing low-observable passive flight paths through radar-dense threat rings with zero RF emissions.",
        "vendor": "Lockheed Martin Skunk Works",
        "vendor_slug": "lockheed-martin",
        "date": "2026-11-20",
        "source_name": "Air & Space Forces RQ-170",
        "source_url": "https://www.airandspaceforces.com/weapons/rq-170/",
        "advantages": [
            "Substantial radar cross-section and infrared suppression, penetrating dense anti-access air defense envelopes.",
            "Long endurance high-altitude optical and ELINT collection capabilities.",
            "High-efficiency kinematic integration under UWE UAV physical laws."
        ],
        "vulnerabilities": [
            "Extreme vulnerability if autonomous control loop fails (historical 2011 Iranian capture incident).",
            "Extreme acquisition and operational maintenance costs.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "67",
        "slug": "67-iai-heron-tp",
        "domain": "UAV",
        "name": "Heron TP Eitan Strategic UAS (Israel Aerospace Industries)",
        "token": "UAV: AH-TD-SS",
        "token_full": "UAV: Heron TP Eitan Strategic UAS (Israel Aerospace Industries) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IStrategicHeavyTurbopropDirector",
        "hal_def": "An endurance and altitude management system optimizing high-altitude (45,000 ft) loiter, heavy sensor payload stabilization (1,000+ kg), and SATCOM routing.",
        "vendor": "Israel Aerospace Industries",
        "vendor_slug": "iai",
        "date": "2026-11-20",
        "source_name": "IAI Heron TP",
        "source_url": "https://www.iai.co.il/p/heron-tp",
        "advantages": [
            "Massive 5,400 kg MTOW and 1,000 kg payload capacity powered by Pratt & Whitney PT6A turboprop.",
            "Over 30 hours of continuous high-altitude strategic ELINT and maritime surveillance.",
            "High-efficiency kinematic integration under UWE UAV physical laws."
        ],
        "vulnerabilities": [
            "Large visual, radar, and acoustic signature requiring air supremacy to operate safely.",
            "Significant support and logistics tail for expeditionary deployment.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "68",
        "slug": "68-l3harris-fvr90",
        "domain": "UAV",
        "name": "FVR-90 Tactical UAS (L3Harris Technologies)",
        "token": "UAV: AL-HE-DR",
        "token_full": "UAV: FVR-90 Tactical UAS (L3Harris Technologies) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IHeldRotaryWingTransitionDirector",
        "hal_def": "An aerodynamic transition governor orchestrating electric quad-rotor lift with a heavy-fuel pusher propeller for runway-independent long-endurance flight.",
        "vendor": "L3Harris Technologies",
        "vendor_slug": "l3harris",
        "date": "2026-11-20",
        "source_name": "Inside Unmanned Systems FVR-90",
        "source_url": "https://insideunmannedsystems.com/the-trusted-disruptor-up-close-with-l3harris-and-the-fvr-90/",
        "advantages": [
            "True vertical takeoff and landing (VTOL) from austere ship decks or rough terrain with zero catapult/net.",
            "Long endurance (12-16 hours) achieved via aerodynamic fixed-wing cruise efficiency on heavy fuel.",
            "High-efficiency kinematic integration under UWE UAV physical laws."
        ],
        "vulnerabilities": [
            "Deadweight penalty of carrying stationary quadrotor lift motors during horizontal cruise.",
            "Complex aerodynamics during crosswind vertical-to-horizontal conversion.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "69",
        "slug": "69-ng-mq4c-triton",
        "domain": "UAV",
        "name": "MQ-4C Triton (Northrop Grumman)",
        "token": "UAV: AH-TR-SS",
        "token_full": "UAV: MQ-4C Triton (Northrop Grumman) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IStrategicMaritimeWideAreaSurveillance",
        "hal_def": "A high-altitude maritime surveillance flight director managing 360-degree AESA radar scheduling, automatic de-icing descents, and oceanic AIS tracking across 24-hour patrols.",
        "vendor": "Northrop Grumman",
        "vendor_slug": "northrop-grumman",
        "date": "2026-11-20",
        "source_name": "Northrop Grumman Triton",
        "source_url": "https://www.northropgrumman.com/what-we-do/aircraft/triton",
        "advantages": [
            "Persistent oceanic coverage (24+ hours at 55,000+ ft), monitoring millions of square miles per sortie.",
            "Reinforced airframe allowing rapid descent below cloud layers to visually identify surface vessels.",
            "High-efficiency kinematic integration under UWE UAV physical laws."
        ],
        "vulnerabilities": [
            "Huge radar cross-section and non-maneuverable airframe make it unviable in contested air defense envelopes (e.g. 2019 Strait of Hormuz shootdown).",
            "Extreme acquisition and operational flight hour cost.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "70",
        "slug": "70-raytheon-coyote",
        "domain": "UAV",
        "name": "Coyote Block 2/3 C-UAS (Raytheon / RTX)",
        "token": "UAV: AC-TE-AQ",
        "token_full": "UAV: Coyote Block 2/3 C-UAS (Raytheon / RTX) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IKineticAirInterceptorDirector",
        "hal_def": "A tube-launched loitering interceptor guidance law fusing Ku-band RF radar tracks and proximity fusing for high-g terminal interception of enemy drone swarms.",
        "vendor": "Raytheon / RTX",
        "vendor_slug": "raytheon",
        "date": "2026-11-20",
        "source_name": "RTX Coyote C-UAS",
        "source_url": "https://www.rtx.com/raytheon/what-we-do/integrated-air-and-missile-defense/coyote#gdpr",
        "advantages": [
            "Compact canister-launched deployment from ground vehicles or fixed bases.",
            "Turbine/rocket propulsion providing high sprint speed and dogfight agility against maneuvering Group 1-3 UAS.",
            "High-efficiency kinematic integration under UWE UAV physical laws."
        ],
        "vulnerabilities": [
            "Cost-exchange ratio ($100k+ interceptor vs $1k-$5k FPV targets) creates economic vulnerability in saturation raids.",
            "Finite battery/fuel restricts loitering endurance to ~15-30 minutes.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "71",
        "slug": "71-saab-skeldar-v200",
        "domain": "UCV",
        "name": "Skeldar V-200 Maritime VTOL (Saab AB / UMS Skeldar)",
        "token": "UCV: HL-PD-DR",
        "token_full": "UCV: Skeldar V-200 Maritime VTOL (Saab AB / UMS Skeldar) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "INavalRotaryWingGovernor",
        "hal_def": "An automated shipboard helicopter flight governor managing dynamic deck motion compensation, heavy fuel injection, and harsh offshore maritime landing harpoon capture.",
        "vendor": "Saab AB / UMS Skeldar",
        "vendor_slug": "saab",
        "date": "2026-11-20",
        "source_name": "UMS Skeldar V-200",
        "source_url": "https://umskeldar.aero/unmanned-vtol-system-v-200-skeldar/",
        "advantages": [
            "Heavy fuel engine (Jet A-1 / JP-8 / diesel) compliant with single-fuel naval warship logistics.",
            "Robust automatic landing on moving frigate and offshore patrol vessel (OPV) flight decks.",
            "High-efficiency kinematic integration under UWE UCV physical laws."
        ],
        "vulnerabilities": [
            "High acoustic signature and complex rotary mechanical linkages requiring frequent maintenance.",
            "Forward flight speed restricted to <75 knots compared to fixed-wing assets.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "72",
        "slug": "72-bell-v247-vigilant",
        "domain": "UAV",
        "name": "Bell V-247 Vigilant Tiltrotor (Textron / Bell)",
        "token": "UAV: AT-TD-DR",
        "token_full": "UAV: Bell V-247 Vigilant Tiltrotor (Textron / Bell) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ITiltrotorTransitionDirector",
        "hal_def": "A dynamic proprotor nacelle tilt governor synchronizing conversion between helicopter hover mode and turboprop airplane cruise while maintaining weapon bay stability.",
        "vendor": "Bell Textron",
        "vendor_slug": "bell-textron",
        "date": "2026-11-20",
        "source_name": "Bell V-247 Vigilant",
        "source_url": "https://www.bellflight.com/products/bell-v-247",
        "advantages": [
            "Speed of an airplane (300 knots) combined with runway-independent VTOL from small naval decks (DDG/frigate).",
            "Long loiter (11+ hours) and heavy payload capacity (up to 4,000 kg).",
            "High-efficiency kinematic integration under UWE UAV physical laws."
        ],
        "vulnerabilities": [
            "Extremely complex mechanical tilting gearbox and nacelle linkage increases failure modes and maintenance burden.",
            "High acoustic and downwash ground-effect footprint during hover recovery.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "73",
        "slug": "73-teledyne-black-hornet4",
        "domain": "UCV",
        "name": "Black Hornet 4 Nano-UAV (Teledyne FLIR)",
        "token": "UCV: CQ-EB-AR",
        "token_full": "UCV: Black Hornet 4 Nano-UAV (Teledyne FLIR) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "INanoRotorcraftAeroacousticDynamics",
        "hal_def": "A micro-rotorcraft stabilization controller operating in low Reynolds number regimes to deliver stabilized day/night optical situational awareness with near-zero acoustic detectability.",
        "vendor": "Teledyne FLIR",
        "vendor_slug": "teledyne-flir",
        "date": "2026-11-20",
        "source_name": "Teledyne FLIR Black Hornet 4",
        "source_url": "https://www.flir.com/products/black-hornet-4/",
        "advantages": [
            "Pocket-sized 70-gram airframe that is inaudible beyond 5–10 meters.",
            "Over 30 minutes endurance and 2 km operational range with high-resolution thermal imaging.",
            "High-efficiency kinematic integration under UWE UCV physical laws."
        ],
        "vulnerabilities": [
            "Extreme vulnerability to wind gusts exceeding 10 m/s and severe precipitation.",
            "High replacement cost for a non-kinetic reconnaissance-only nano asset.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "74",
        "slug": "74-echoblue-heavy-octocopter",
        "domain": "UCV",
        "name": "Heavy-Lift Tactical Cargo Octocopter (EchoBlue Systems)",
        "token": "UCV: CL-EB-MS",
        "token_full": "UCV: Heavy-Lift Tactical Cargo Octocopter (EchoBlue Systems) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IHeavyLiftMultirotorPowerBus",
        "hal_def": "An electric multi-bus power distribution manager regulating high-discharge C-rates across coaxial motors while dynamically balancing suspended underslung cargo loads.",
        "vendor": "EchoBlue Systems",
        "vendor_slug": "echoblue",
        "date": "2026-11-20",
        "source_name": "EchoBlue Tech Showcase",
        "source_url": "https://www.tiktok.com/@echobluetechshowcase/video/7697961589735017750",
        "advantages": [
            "Coaxial motor redundancy ensures controlled descent even after single-motor failure.",
            "Direct vertical resupply of ammunition, medical kits, and batteries to isolated positions without landing gear touchdown.",
            "High-efficiency kinematic integration under UWE UCV physical laws."
        ],
        "vulnerabilities": [
            "Battery energy density limits round-trip operational radius to <15–20 km under full payload.",
            "High radar and thermal signature during vertical descent.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "75",
        "slug": "75-bonv-airorca",
        "domain": "UCV",
        "name": "AirOrca Mountain Heavy-Lift eVTOL (BonV Aero)",
        "token": "UCV: CL-EB-MS",
        "token_full": "UCV: AirOrca Mountain Heavy-Lift eVTOL (BonV Aero) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IHighAltitudeCargoDeliveryGovernor",
        "hal_def": "An extreme-altitude propulsion and battery thermal governor compensating for thin air density ($\\rho \\le 0.8\\text{ kg/m}^3$) and sub-zero cell degradation during mountain logistics sorties.",
        "vendor": "BonV Aero",
        "vendor_slug": "bonv-aero",
        "date": "2026-11-20",
        "source_name": "BonV Aero AirOrca",
        "source_url": "https://bonvaero.com/products/airorca/",
        "advantages": [
            "Proven high-altitude heavy-lift performance, lifting 30 kg at 19,024 ft (Umling La pass, Himalayas).",
            "Fully autonomous logistics flight control tailored for defense resupply across extreme mountain terrain.",
            "High-efficiency kinematic integration under UWE UCV physical laws."
        ],
        "vulnerabilities": [
            "Severe battery capacity reduction in sub-zero alpine conditions requiring active cell thermal conditioning.",
            "Mountain turbulence and sudden katabatic winds challenge stability margins during ridge landings.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "76",
        "slug": "76-av-puma3-ae",
        "domain": "UAV",
        "name": "Puma 3 AE Tactical UAS (AeroVironment)",
        "token": "UAV: AC-EB-AR",
        "token_full": "UAV: Puma 3 AE Tactical UAS (AeroVironment) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IHandLaunchedAeroDynamicsDirector",
        "hal_def": "An expeditionary hand-launched fixed-wing autopilot orchestrating low-speed deep-stall belly landings and waterproof maritime recovery with high-definition optical payload tracking.",
        "vendor": "AeroVironment",
        "vendor_slug": "aerovironment",
        "date": "2026-11-20",
        "source_name": "AeroVironment Puma 3 AE",
        "source_url": "https://www.avinc.com/uas/puma-ae",
        "advantages": [
            "Hand-launched, bungee-free expeditionary deployment; deep-stall belly landing on land or saltwater.",
            "Mantis i45 continuous 360-degree dual EO/IR gimbal with onboard target tracking.",
            "High-efficiency kinematic integration under UWE UAV physical laws."
        ],
        "vulnerabilities": [
            "Pushed out of operational envelope in winds >15 m/s or severe icing.",
            "Point-to-point digital datalink (DDL) vulnerable to focused electronic jamming.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "77",
        "slug": "77-operation-vivaldi-lyman",
        "domain": "C4",
        "name": "Operation Vivaldi (3rd Army Corps / Lyman Sector Counter-Offensive)",
        "token": "C4: 24-MO-SB",
        "token_full": "C4: Operation Vivaldi (3rd Army Corps / Lyman Sector Counter-Offensive) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ICombatFleetEnvironmentSolver",
        "hal_def": "An autonomous multi-echelon theater solver orchestrating low-altitude air superiority denial (DEGRADE), cross-medium carrier-parasite deployment of ground robotics behind enemy lines (CLEAR), and automated perimeter consolidation (CONSOLIDATE).",
        "vendor": "SIDEC Strategic Briefing & 3rd Army Corps",
        "vendor_slug": "sidec-briefing",
        "date": "2026-11-20",
        "source_name": "SIDEC Briefing / Operation Vivaldi",
        "source_url": "https://lnkd.in/p/dJw5mPqF",
        "advantages": [
            "Sequential Cyber-Physical Maneuver:: Enforces the 5-phase doctrine (*Detect - Isolate - Degrade - Clear - Consolidate*), eliminating frontline infantry exposure before achieving low-altitude air superiority.",
            "Mothership-Parasite Air-Ground Delivery:: Heavy multicopter bombers (*\"Babusya\"*) transport and deploy mini-UGVs deep behind enemy lines for automated remote mining and reconnaissance.",
            "Pilot Hunting & Air Superiority:: Systematic destruction of adversary FPV ground control stations and antennas collapses enemy tactical air defense and loitering strike capability."
        ],
        "vulnerabilities": [
            "Phase 3 Transition Latency:: Clearing enemy drone presence requires hours-to-days of persistent electronic and kinetic interception before ground breaching can commence.",
            "Multirotor Parasite Payload Limits:: Transporting tracked robots restricts bomber loiter endurance to <15–20 minutes.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "78",
        "slug": "78-firestorm250-multirotor",
        "domain": "UCV",
        "name": "Firestorm 250 Armed Multirotor (IAI & SIG Sauer)",
        "token": "UCV: CL-PC-DR",
        "token_full": "UCV: Firestorm 250 Armed Multirotor (IAI & SIG Sauer) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IAirborneWeaponStation",
        "hal_def": "Airborne tactical weapon multirotors require IAirborneWeaponStation and IAerialRecoilCountermeasureGovernor to synchronize gimbal target tracking with feedforward rotor RPM differential thrust, cancelling the ~70N firing recoil of the 6.8x51mm cartridge and dynamically adjusting flight balance as 200 rounds of ammunition are depleted.",
        "vendor": "SIG Sauer & IAI Task Group",
        "vendor_slug": "sig-sauer-iai",
        "date": "2026-11-21",
        "source_name": "YouTube Short",
        "source_url": "https://www.youtube.com/shorts/lcrG264uc6w",
        "advantages": [
            "Heavy-Fuel Chemical Energy Density:: Internal combustion engine burning kerosene/diesel/JP-8 provides 2–3 hours of continuous loiter, breaking the 20-minute battery exhaustion limit of electric multirotors.",
            "Persistent Organic Fire Support:: Reusable tactical platform providing selective single-shot and burst fire from hovering defilade, returning to base for re-arming.",
            "Precision Recoil Isolation:: SIG Sauer MICROLIGHT RCWS mount decouples machine gun shock forces from airframe gyros, enabling stabilized target tracking during automatic bursts."
        ],
        "vulnerabilities": [
            "Severe Recoil Shock Vectoring (~70N):: Continuous automatic bursts induce high tipping moments, requiring strict rate-of-fire limits (3–5 round bursts) to prevent aerodynamic stalls.",
            "Acoustic & Thermal Signature:: Heavy-fuel piston engine generates prominent infrared and acoustic emissions (exhaust muffling required for survivability).",
            "Ammunition Depletion CG Migration:: Expending 200 rounds of 6.8mm ammunition (~4.5 kg) continuously migrates the vehicle center-of-gravity, demanding dynamic trim adaptation."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "79",
        "slug": "79-nato-undersea-cui",
        "domain": "UUV",
        "name": "NATO Undersea Warfare & CUI Initiatives vs. UWE Subsea Doctrine (DPE-MTC Matrix & Benthic Pirnachka Paradigm)",
        "token": "UUV: CD-EB-DR",
        "token_full": "UUV: NATO Undersea Warfare & CUI Initiatives vs. UWE Subsea Doctrine (DPE-MTC Matrix & Benthic Pirnachka Paradigm) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ISubseaDepthHorizonGovernor",
        "hal_def": "Subsea autonomous platforms operating across contested littoral and abyssal pipelines require ISubseaDepthHorizonGovernor to regulate variable ballast and hydrostatic pressure envelopes without active thruster power, and IBenthicSeabedDrive to execute hard-contact seabed crawling with zero acoustic and thermal emissions.",
        "vendor": "NATO Undersea Warfare & CUI Task Force",
        "vendor_slug": "nato-cui-consortium",
        "date": "2026-11-21",
        "source_name": "NATO CUI Briefing",
        "source_url": "https://lnkd.in/p/dbZrdis2",
        "advantages": [
            "Depth Horizon Supremacy (DPE-MTC):: Classifies vehicles strictly by hydrostatic depth regime rather than commercial dry displacement boxes, matching hull thickness and energy to ambient pressure.",
            "Benthic Hard-Contact Efficiency (Role 5):: Crawling along the seabed or pipeline jacket eliminates hydrodynamic current drag, slashing propulsion power consumption by up to 90% compared to fluid-column hovering.",
            "Sleeper Posture (\"Zhdun\"):: Neutral-buoyancy resting on the continental shelf with thrusters off yields zero acoustic and thermal signatures, granting indefinite tactical persistence."
        ],
        "vulnerabilities": [
            "Fluid-Column Hovering Energy Drain:: Continuous thruster fighting against ocean currents burns up to 70% of battery capacity on mere station-keeping.",
            "Subsea INS Dead-Reckoning Drift:: Absence of GNSS under water leads to rapid positional divergence during prolonged hovering.",
            "Bespoke \"Silver-Bullet\" Cost:: Multi-million dollar legacy UUVs cannot be deployed in attritable, distributed swarms."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "80",
        "slug": "80-baykar-kizilelma",
        "domain": "UAV",
        "name": "Baykar Bayraktar Kızılelma Unmanned Fighter Jet (BVR Intercept & Canard-Delta Stealth Airframe)",
        "token": "UAV: AH-TK-AS",
        "token_full": "UAV: Baykar Bayraktar Kızılelma Unmanned Fighter Jet (BVR Intercept & Canard-Delta Stealth Airframe) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IUnmannedFighterFlightDirector",
        "hal_def": "Unmanned air-superiority fighter platforms require IUnmannedFighterFlightDirector to manage relaxed static stability canard-delta aerodynamics beyond human G-load constraints, synchronized with IBvrWeaponsReleaseGovernor to orchestrate AESA radar target track handoff, high-speed internal weapons bay acoustic door clearance, and beyond-visual-range missile guidance.",
        "vendor": "Baykar Technologies",
        "vendor_slug": "baykar",
        "date": "2026-11-21",
        "source_name": "Defence Industry Europe",
        "source_url": "https://defence-industry.eu/baykar-delivers-turkiyes-first-kizilelma-unmanned-fighter-jets-for-active-service/",
        "advantages": [
            "Law of Kinematic Primacy (Human G-Limit Removal):: Unconstrained by pilot cardiovascular blackout (+9G), the canard-delta layout enables sustained high-G (12G–15G) defensive and offensive air combat maneuvers.",
            "Aerodynamic & RCS Cleanliness:: Removal of cockpit canopy, ejection seat, and life support shrinks fuselage frontal cross-section, optimizing serpentine S-duct engine shielding for low radar cross-section (stealth).",
            "Autonomous BVR Interception:: Seamless coupling of Aselsan MURAD AESA radar and TOYGUN EOTS compresses the OODA loop to milliseconds, executing missile handoff without human cognitive latency."
        ],
        "vulnerabilities": [
            "Strategic Infrastructure Dependency:: 8,500 kg MTOW requires reinforced paved runways or arresting-gear carrier decks (TCG Anadolu STOL envelope).",
            "Engine Industrial Bottleneck:: Reliance on Ukrainian Ivchenko-Progress AI-25TLT / AI-322F engines during wartime supply constraints (until domestic TEI TF-6000 reaches full serial output).",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "81",
        "slug": "81-shieldai-xbat",
        "domain": "UAV",
        "name": "Shield AI X-BAT (Fighter Tailsitter & 25-Ton Mobile Cradle)",
        "token": "UAV: AH-TK-AS",
        "token_full": "UAV: Shield AI X-BAT (Fighter Tailsitter & 25-Ton Mobile Cradle) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ITailsitterJetVtolGovernor",
        "hal_def": "Runway-independent jet tailsitter combat platforms require ITailsitterJetVtolGovernor to maintain attitude stability at zero dynamic pressure via high-bandwidth thrust vectoring (AVEN), coupled with IMobileCradleRecoveryDirector to coordinate side-approach trajectory, prevent hot gas ingestion, and lock into the 25-ton mobile recovery latch without conventional landing gear.",
        "vendor": "Shield AI",
        "vendor_slug": "shield-ai",
        "date": "2026-11-21",
        "source_name": "FB Reel / DetailFuse",
        "source_url": "https://www.facebook.com/reel/1121953140321799",
        "advantages": [
            "Runway Independence & Dispersal:: Eliminates airbase runway vulnerability; operates from austere roads or ship decks via a 25-ton mobile TEL trailer.",
            "Gearless Mass Reduction:: Omitting heavy tricycle landing gear and hydraulics saves ~4–7% structural mass, dedicating maximum weight to fuel and weapons.",
            "Fighter-Class T/W Envelope:: GE F110 afterburning turbofan (~130 kN thrust) enables $T/W > 1.0$ for vertical liftoff and high-subsonic dash."
        ],
        "vulnerabilities": [
            "Hot Gas Ingestion (HGI) & Ground Effect:: A 130 kN jet blast hitting a flat platform creates turbulent recirculation; ingestion of oxygen-starved thermal exhaust causes compressor stall and flameout at hover. Angled side-latch capture mitigates this but adds high structural impact risks.",
            "Wind-Shear at Zero Dynamic Pressure ($q \\approx 0$):: In vertical hover, the 12m delta wing acts as a massive sail. Elevons produce zero aerodynamic moment, forcing 100% of attitude control onto the AVEN nozzle gimbal margin.",
            "The Infrastructure Trap & Zero Divert Capability:: Discarding landing gear shifts total operational risk onto the bespoke 25-ton recovery trailer. Damaged trailer or low fuel prevents landing at conventional airfields."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "82",
        "slug": "82-thor-rotor-wing",
        "domain": "UAV",
        "name": "Transformable Rotor-Wing / Stop-Rotor VTOL (Wide-Blade Propeller as Rotating Rotor & Fixed Wing)",
        "token": "UAV: AL-ER-AR",
        "token_full": "UAV: Transformable Rotor-Wing / Stop-Rotor VTOL (Wide-Blade Propeller as Rotating Rotor & Fixed Wing) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IStoppedRotorTransitionGovernor",
        "hal_def": "Stop-rotor VTOL platforms employing wide-chord propeller blades as deployable fixed wings require IStoppedRotorTransitionGovernor to synchronize rotor deceleration, 180-degree retreating-blade pitch inversion, and zero-backlash electromechanical locking, governed by IAeroelasticResonanceDamper to suppress gyroscopic cross-coupling torques across the trans-rotational conversion corridor.",
        "vendor": "THOR Aerospace & Transformable Flight Lab",
        "vendor_slug": "thor-rotorwing",
        "date": "2026-11-21",
        "source_name": "FB Post",
        "source_url": "https://www.facebook.com/story.php?story_fbid=122124290331369735&id=61591092073863&post_id=61591092073863_122124290331369735",
        "advantages": [
            "Zero Dead-Weight Architecture:: 100% of aerodynamic surface area is utilized in both flight regimes; eliminates redundant VTOL motors, carbon booms, and escwiring (saving 15–25% empty airframe weight).",
            "High Disc-Loading Static Thrust:: Wide-chord blades (high solidity $\\sigma = Bc/\\pi R$) maximize low-speed static thrust in hover, enabling runway-independent vertical launch from tight footprints.",
            "Cruise Power Reduction:: Shifting from hover power ($P_{\\text{hover}} \\propto T^{1.5}$) to fixed-wing glide ($L/D > 10\\text{--}14$) slashes battery discharge rate by ~65%, multiplying flight endurance."
        ],
        "vulnerabilities": [
            "Airfoil Inversion Dilemma:: When locked, the retreating blade meets airflow backward. Without 180° pitch inversion, symmetrical airfoils must be used, capping $L/D$ at ~8–10 (40–50% penalty).",
            "Gyroscopic Resonance Corridor:: Spin-down in forward airflow triggers severe cross-coupling ($\\vec{\\tau} = I \\vec{\\Omega} \\times \\vec{\\omega}$) and 1/rev flutter during conversion.",
            "Low Aspect Ratio Drag Tax:: Wide-chord blades locked as wings yield $AR \\approx 2\\text{--}4$. High induced drag ($C_{Di} \\propto 1/AR$) penalizes climb and glide endurance."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "83",
        "slug": "83-fusionflight-jetquad",
        "domain": "UCV",
        "name": "FusionFlight JetQuad (Micro-Turbine Sprint Logistics VTOL Drone)",
        "token": "UCV: CL-TL-AR",
        "token_full": "UCV: FusionFlight JetQuad (Micro-Turbine Sprint Logistics VTOL Drone) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IMicroTurbineVectorHoverGovernor",
        "hal_def": "Wingless micro-turbine VTOL platforms require IMicroTurbineVectorHoverGovernor to bypass 1,500ms turbine spool latency by decoupling constant-RPM gas generator thrust from microsecond mechanical vectoring vanes, coupled with ISupersonicPlumeGroundEffectMitigator to prevent thermal soil excavation and compressor FOD ingestion during ground proximity.",
        "vendor": "FusionFlight",
        "vendor_slug": "fusion-flight",
        "date": "2026-11-21",
        "source_name": "FB Reel / Gadgetxplorer",
        "source_url": "https://www.facebook.com/reel/999434699888530",
        "advantages": [
            "Extreme Velocity Sprint Logistics (450 km/h):: Quad micro-turbines produce ~200 hp / 800 N thrust, propelling a wingless airframe to 450 km/h (280 mph) to cover a 15 km frontline stretch in under 2 minutes.",
            "Radically Compressed Intercept Window:: Electric multirotors (60 km/h) spend 15–20 minutes exposed to hostile FPV interceptors and EW; a 450 km/h jet dash cuts vulnerability window by 85% for urgent plasma, blood, or high-value munitions delivery.",
            "Hydrocarbon Energy Density in Transit:: Diesel / Jet-A contains ~12,000 Wh/kg (48x higher than LiPo batteries), allowing dense liquid fuel storage in a compact car-trunk footprint without bulky battery packs."
        ],
        "vulnerabilities": [
            "Actuator Disk Hover Inefficiency:: Total nozzle exhaust area ($A \\approx 0.02\\text{ m}^2$) creates extreme disc loading ($DL > 2,500\\text{ kg/m}^2$). Massive slipstream kinetic energy losses drain 19L of fuel in 15 min, limiting flight strictly to short sprints.",
            "Turbine Spool-Up Latency (1,500ms):: Massive compressor inertia (150,000 RPM) prevents RPM-based attitude leveling; stabilization relies 100% on mechanical vectoring vanes exposed to 700°C supersonic gas.",
            "Thermal Soil Excavation & Compressor FOD:: 700°C supersonic downwash melts asphalt and blasts soil/gravel back into compressor intakes, causing catastrophic FOD on unprepared launch sites."
        ],
        "lesson": "Validates UWE cyber-physical architecture for UCV platforms.",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "84",
        "slug": "84-orb-nomad-boxwing",
        "domain": "UAV",
        "name": "Orb Aerospace Nomad (Box-Wing eVTOL Aircraft)",
        "token": "UAV: AL-HL-AR",
        "token_full": "UAV: Orb Aerospace Nomad (Box-Wing eVTOL Aircraft) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IBoxWingVtolTransitionGovernor",
        "hal_def": "Box-wing VTOL architectures require IBoxWingVtolTransitionGovernor to manage continuous aerodynamic handoff between vertical lift thrust and dual closed-loop lifting surfaces while IPrandtlAerodynamicStallMitigator prevents catastrophic pitching moments caused by differential boundary layer separation between fore and aft wing elements.",
        "vendor": "Orb Aerospace",
        "vendor_slug": "orb-aerospace",
        "date": "2026-11-21",
        "source_name": "FB Reel / The Manav Podcast",
        "source_url": "https://www.facebook.com/reel/1092687230097417",
        "advantages": [
            "PrandtlPlane Induced Drag Reduction:: The closed box-wing geometry eliminates free wingtip vortices, redistributing circulation over a closed loop to reduce induced drag ($C_{Di}$) by 20–30% relative to a cantilever monoplane of equivalent span.",
            "Closed Structural Loop Rigidity:: Structural interconnects between lower fore wing and upper aft wing convert bending moments into tension/compression couples, yielding high torsional stiffness and enabling lighter composite spar layups.",
            "Compact Logistics Footprint ($C_2/C_3$):: Achieving monoplane aerodynamic efficiency at reduced wingspan allows the aircraft to fit inside standard tactical transport containers or C-130 cargo bays without wing detachment."
        ],
        "vulnerabilities": [
            "Severe Crosswind Sail Area ($q \\approx 0$):: High lateral wetted area from vertical tip endplates and staggered tandem wings creates massive side-force in crosswinds during hover, demanding extreme cyclic or vectoring authority to prevent drift.",
            "Rotor Downwash Impingement:: Downwash from upper lift thrusters impinges directly onto lower wing surfaces, generating negative lift / download penalties (up to 12–15% thrust loss) in hover.",
            "Deep Stall & Pitching Moment Non-Linearity:: At high angles of attack ($\\alpha$), the fore wing downwash and wake can cause abrupt stall of the upper aft wing, triggering severe pitch-up instability ($dC_m/d\\alpha > 0$)."
        ],
        "lesson": "Validates UWE cyber-physical architecture for UAV platforms.",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "85",
        "slug": "85-spider-excavator",
        "domain": "UGV",
        "name": "Heavy Walking Spider Excavator (Iron Mantis / Menzi Muck Class)",
        "token": "UGV: GH-DE-DR",
        "token_full": "UGV: Heavy Walking Spider Excavator (Iron Mantis / Menzi Muck Class) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ISpiderLegKinematicsGovernor",
        "hal_def": "High-altitude walking spider engineering platforms require ISpiderLegKinematicsGovernor to coordinate multi-degree-of-freedom hydraulic leg articulation for autonomous slope leveling and gait stability while IProportionalHydraulicLoadBalancer dynamically modulates valve-bank flow to prevent tipping under extreme digging reactions on shear inclines.",
        "vendor": "Menzi Muck & Iron Mantis Robotics",
        "vendor_slug": "menzi-muck",
        "date": "2026-11-21",
        "source_name": "FB Reel / Thais love peace",
        "source_url": "https://www.facebook.com/reel/956304350433548",
        "advantages": [
            "Discrete Foothold Alpine Kinematics:: 4 independent multi-axis hydraulic legs with claw/pad terminals allow discrete contact point selection, preventing continuous soil shear and rock-face landslides where tracked or wheeled vehicles suffer catastrophic rollover.",
            "Active Multi-Axis Self-Leveling:: Articulated legs self-level the cab and turntable on slopes up to 45°, maintaining steady gravitational vertical alignment for high-torque excavation and rock drilling.",
            "Chasm & Trench Straddling:: Hydraulic extension enables stepping over 1.2–2.4 m vertical barriers, straddling 3–4 m crevasses, and wading through 1.5 m mountain torrents."
        ],
        "vulnerabilities": [
            "Severe Transit Velocity Penalty ($V \\approx 1\\text{--}5\\text{ km/h}$):: Stepping kinematics are extremely slow; long-distance deployment demands dedicated heavy transport flatbed trailers ($C_3/C_4$).",
            "High Hydraulic Power Drain & Thermal Exposure:: Multi-actuator continuous stabilization operates hydraulic circuits at high duty cycle (>300 bar), resulting in heavy diesel fuel consumption and pronounced infrared signature.",
            "Extreme Seal & Actuator Mechanical Stress:: Articulated pivot joints and hydraulic cylinder seals operate in abrasive granite dust and sub-zero temperatures, causing seal wear and fluid leaks under high shock loads."
        ],
        "lesson": "Validates UWE cyber-physical architecture for UGV platforms.",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "86",
        "slug": "86-ga-fq42-vengeance",
        "domain": "UAV",
        "name": "General Atomics FQ-42 Vengeance (USAF Collaborative Combat Aircraft)",
        "token": "UAV: AT-TC-HR",
        "token_full": "UAV: General Atomics FQ-42 Vengeance (USAF Collaborative Combat Aircraft) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ITransonicCavityWeaponSeparationGovernor",
        "hal_def": "Collaborative combat aircraft architectures require the ITransonicCavityWeaponSeparationGovernor and IModularAirframeMassBalanceController HAL contracts to actively suppress supersonic cavity resonance (Rossiter modes) during internal weapon bay deployment at Mach 0.9+ while dynamically recalculating center-of-gravity shifts and inertia tensors across the Gambit common core to prevent trim departure and ensure high-g separation clearance.",
        "vendor": "General Atomics Aeronautical Systems",
        "vendor_slug": "general-atomics",
        "date": "2026-11-21",
        "source_name": "FB Post / Avioen Defense Watch",
        "source_url": "https://www.facebook.com/story.php?story_fbid=1433195322347855&id=100069722016667",
        "advantages": [
            "Gambit Core Modularity (~70% Commonality):: Unifies landing gear, avionics, power bus, and thermal systems into an invariant chassis, slashing lifecycle cost and enabling multi-mission airframe variants.",
            "Spirit Defense Industrial Scaling:: Partnership with Spirit Defense decouples fuselage build into high-rate automated composite manufacturing, mitigating single-source bottlenecks.",
            "VLO Transonic Airframe:: Dorsal flush intake with S-duct masks turbine blades from radar lines-of-sight while V-tails and internal weapons sustain cruise (Mach 0.85–0.92) at >45,000 ft."
        ],
        "vulnerabilities": [
            "Weapons Bay Cavity Resonance (Rossiter Modes):: Door opening at Mach 0.9+ creates acoustic pressure spikes (>160 dB) requiring active damping spoilers and >40g positive ejection.",
            "Autopilot Mass-Balance & Trim Sensitivity:: Missile release shifts center-of-gravity ($\\vec{x}_{\\text{cg}}$); requires algorithmic recalculation to prevent rate saturation.",
            "Fixed Airfield Dependency ($C_3$):: 5–6 ton MTOW requires paved runways (>1,500 m), exposing deployment to standoff missile strikes."
        ],
        "lesson": "Validates UWE cyber-physical architecture for UAV platforms.",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "87",
        "slug": "87-quantum-systems-reliant",
        "domain": "UAV",
        "name": "Quantum-Systems Reliant Armed Strike eVTOL (Recon-to-Bomber Transformation)",
        "token": "UAV: AL-HS-DR",
        "token_full": "UAV: Quantum-Systems Reliant Armed Strike eVTOL (Recon-to-Bomber Transformation) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IVtolTransitionDrive",
        "hal_def": "Long-range hybrid-electric tactical strike UAVs operating under IVtolTransitionDrive and IAsymmetricStoresRelease dynamically crossfade vertical rotor torque and aerodynamic elevon authority while calculating continuous ballistic release vectors (CCRP) for external gravity stores, executing microsecond feedforward trim compensation to counteract lateral rolling moments and parasitic drag imbalances during mixed 82mm mortar and 40mm grenade drop sequences across contested littoral and terrestrial combat zones.",
        "vendor": "Quantum-Systems",
        "vendor_slug": "quantum-systems",
        "date": "2026-11-21",
        "source_name": "LinkedIn Post",
        "source_url": "https://lnkd.in/p/dZvSCED9",
        "advantages": [
            "Aerodynamic Lift-to-Drag Superiority:: Fixed-wing cruise achieves $L/D \\approx 14\\text{--}18$, yielding $>10\\text{ hours}$ loiter and 160+ km radius on hybrid power, breaking multirotor battery limits.",
            "Recon-to-Bomber Decoupled Lethality:: Rapid field interchange transforms passive ISR payload bays into kinetic bomb racks carrying up to 9 kg external munitions (82mm mortar + 40mm grenades).",
            "Runway-Independent Footprint:: Vertical eVTOL launch requires only a 10×10m clearing, eliminating catapults, arrestor nets, and vulnerable paved airfields."
        ],
        "vulnerabilities": [
            "Parasitic Pylon Drag Overhead:: External munitions and hardpoints disrupt laminar flow, increasing zero-lift drag by 25–35% ($\\Delta C_{D0} > 0.015$) and cutting clean cruise endurance.",
            "Asymmetric Release Trim Dynamics:: Releasing a 3.5kg mortar round from a single wing generates an instant rolling moment ($\\Delta M_{\\text{roll}}$), requiring microsecond feedforward flight control trim.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "Validates UWE cyber-physical architecture for UAV platforms.",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "88",
        "slug": "88-airbus-bird-of-prey",
        "domain": "UAV",
        "name": "Airbus Bird of Prey (Do-DT25 & Frankenburg Mark I C-UAS)",
        "token": "UAV: AL-TK-DR",
        "token_full": "UAV: Airbus Bird of Prey (Do-DT25 & Frankenburg Mark I C-UAS) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IAirborneInterceptionDynamics",
        "hal_def": "High-subsonic attritable air defense interceptor UAS operating under IAirborneInterceptionDynamics and IMicroMissileSeparationGovernor dynamically crossfades aerodynamic pitch/yaw steering with IBMS networked sensor cues to intercept low-altitude Shahed-class targets at 550 km/h, executing microsecond safe weapon separation sequences for salvo launches of up to eight Frankenburg Mark I solid-fuel micro-missiles across contested airspace.",
        "vendor": "Airbus Defence and Space",
        "vendor_slug": "airbus-defence",
        "date": "2026-11-21",
        "source_name": "FB Reel",
        "source_url": "https://www.facebook.com/reel/1797724578260958",
        "advantages": [
            "Asymmetric Cost-Curve Inversion:: Counters $20k–$50k Shahed-136 drones with reusable jet platforms firing attritable micro-missiles, preserving multi-million-dollar SAM stockpiles (Patriot/IRIS-T).",
            "High-Subsonic Intercept Kinematics ($V \\approx 550\\text{ km/h}$):: Micro-turbojet provides speed margin to execute stern-chase intercepts and close tactical kill corridors across 60 min loiter windows.",
            "Runway-Independent C2 Logistics:: Catapult rail launch and parachute recovery enable austere basing without prepared airfields."
        ],
        "vulnerabilities": [
            "Short Micro-Missile Reach ($R_{\\text{eff}} \\approx 1.5\\text{ km}$):: Frankenburg Mark I relies on close-in launch, mandating high-precision fire control vectoring to prevent target fly-by.",
            "Pylon Parasitic Drag Tax:: Carrying 8 external underwing missiles and launch rails increases zero-lift drag ($\\Delta C_{D0}$), trimming loiter endurance to 40–50 min during high-g maneuvers.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "Validates UWE cyber-physical architecture for UAV platforms.",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "89",
        "slug": "89-bell-hsvtol-sprint",
        "domain": "UAV",
        "name": "Bell HSVTOL / DARPA SPRINT (Stop-Fold Rotor & Convertible Propulsion Architecture)",
        "token": "UAV: AT-TD-AR",
        "token_full": "UAV: Bell HSVTOL / DARPA SPRINT (Stop-Fold Rotor & Convertible Propulsion Architecture) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IStopFoldRotorTransitionGovernor",
        "hal_def": "High-speed convertible vertical lift aircraft operating under IStopFoldRotorTransitionGovernor and IConvertibleEngineClutchPowerManager dynamically crossfade turboshaft rotor drive torque into turbofan core exhaust thrust while managing microsecond clutch decoupling, aeroelastic blade aero-brake deceleration, and pylon aerodynamic stowage across the high-dynamic-pressure transition corridor.",
        "vendor": "Bell Textron",
        "vendor_slug": "bell-textron",
        "date": "2026-11-21",
        "source_name": "FB Reel",
        "source_url": "https://www.facebook.com/reel/2297744850789231",
        "advantages": [
            "Dual-Flight Envelope Conquest:: Combines low disc loading helicopter vertical hover with 400–450 knot (Mach 0.65–0.75) jet cruise, breaking the legacy tiltrotor 300-knot compressibility limit.",
            "Runway-Independent Strategic Speed:: Enables runway-independent insertion into contested theater depths without requiring vulnerable 2,000m paved runways.",
            "Hover Fuel Efficiency vs Pure Jet VTOL:: Large diameter rotors achieve Figure of Merit (FM > 0.75), using 70% less fuel in hover than Harrier/F-35B direct jet lift."
        ],
        "vulnerabilities": [
            "Severe Parasitic Deadweight Penalty (25–35% $M_{\\text{empty}}$):: Stop-fold rotor hubs, blade latching mechanisms, and heavy clutches constitute pure deadweight during jet cruise, severely penalizing payload and range.",
            "Convertible Single-Engine Clutch Dilemma:: Transmitting 5,000–10,000 shp through mechanical decoupling clutches creates immense thermal shock, gearbox mass equivalent to a second engine, and catastrophic single points of failure.",
            "Transition Corridor Aeroelastic Flutter:: Stopping flexible rotor blades in a 200–250 knot dynamic airflow risks violent aeroelastic flutter and blade-fuselage clashing during the 15–30 second stowage sequence."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "91",
        "slug": "91-xdown-stud",
        "domain": "UAV",
        "name": "XDOWN STUD (Small Tactical Unmanned Drone / High-Speed Hand-Launched Kinetic Strike Interceptor)",
        "token": "UAV: AB-EK-DR",
        "token_full": "UAV: XDOWN STUD (Small Tactical Unmanned Drone / High-Speed Hand-Launched Kinetic Strike Interceptor) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IHandLaunchThrowDetectionGovernor",
        "hal_def": "Hand-launched tactical strike micro-aerospace interceptors operating under IHandLaunchThrowDetectionGovernor and IHighSpeedTerminalInterceptorDrive autonomously identify kinematic human throw separation, initiate millisecond fin deployment and high-RPM motor spin-up to transition from zero airspeed into a 165-knot aerodynamic intercept corridor with edge-vision terminal guidance.",
        "vendor": "XDOWN Technologies",
        "vendor_slug": "xdown-robotics",
        "date": "2026-11-21",
        "source_name": "LinkedIn Post",
        "source_url": "https://lnkd.in/p/dS2sQAtA",
        "advantages": [
            "Transonic-Sprint Aerodynamic Efficiency vs. Rotary FPV Drag:: Ultra-compact cross-section (8x8 cm) minimizes frontal wetted area, allowing sprint at 165 knots (305 km/h) over 64 km. Overcomes the drag wall ($D \\propto V^2$) that caps rotary FPVs below 140–160 km/h.",
            "Instantaneous Throw-to-Fly Deployment ($C_1$ Logistics):: Eliminates catapults and rails. Operators grab and throw by hand, transitioning from backpack to stabilized flight within 2.0 s (8–12 units per soldier rucksack).",
            "Decoupled Terminal Autonomy:: Replaces manual FPV goggle piloting with onboard edge-AI computer vision, defeating tactical RF jamming and pilot cognitive exhaustion."
        ],
        "vulnerabilities": [
            "Aerodynamic Power Tax at Sprint Speeds ($P \\propto V^3$):: Overcoming dynamic pressure ($q \\approx 4,400\\text{ Pa}$) at 305 km/h requires ~500W electric power, bounding endurance to 17 min.",
            "Hand-Launch Stall Window:: 2-second transition between human throw ($10\\text{–}15\\text{ m/s}$) and stabilized motor spin-up ($V_{\\text{cruise}} \\ge 45\\text{ m/s}$) risks gust stall if release velocity is insufficient.",
            "Micro-Payload Limits:: Payload capped at 1.7 lbs (0.77 kg) requires sub-meter CEP terminal precision for hard-target defeat."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "92",
        "slug": "92-howe-scorpion-rs2",
        "domain": "UGV",
        "name": "Howe & Howe / ARDEC Scorpion RS2 (Combat UGV & .50 Cal RCWS)",
        "token": "UGV: TL-3D-AR",
        "token_full": "UGV: Howe & Howe / ARDEC Scorpion RS2 (Combat UGV & .50 Cal RCWS) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IRecoilDynamicStabilizationGovernor",
        "hal_def": "Tracked combat robotic weapon platforms operating under IRecoilDynamicStabilizationGovernor and IElevatedRwsBallisticDirector dynamically synchronize track brake clamping and suspension damping with automatic weapon burst cycles, countering 12.7mm high-cadence recoil moments (M_pitch) to preserve point-target fire precision across unprepared off-road soils.",
        "vendor": "Howe & Howe Technologies (Textron)",
        "vendor_slug": "howe-howe",
        "date": "2026-11-22",
        "source_name": "FB Reel",
        "source_url": "https://www.facebook.com/reel/1958126931561451",
        "advantages": [
            "Ultra-Low Ground Pressure vs. Mud Flotation:: Continuous rubber tracks distribute 1.5–2.0t MTOW across ~11,200 cm² contact area, yielding ~0.16 kg/cm² ground pressure (lower than human foot), guaranteeing flotation in mud/snow where wheeled armor bogs down.",
            "Direct Fire Standoff Suppression:: Integrates .50 cal (12.7mm) M2 Browning RCWS delivering 18 kJ muzzle energy out to 1,500m, suppressing light armor while removing operators from direct line of fire.",
            "High-efficiency kinematic integration under UWE UGV physical laws."
        ],
        "vulnerabilities": [
            "Thermal & Acoustic Exposure:: Diesel ICE exhaust (>400°C) and mechanical roar (>85 dB at 100m) render the chassis an easy target for thermal FPV hunter-killer drones in night operations.",
            "Skid-Steer Lateral Friction Tax:: Zero-radius pivot turns in clay or mud consume 50–60% of engine power in lateral track scrubbing, accelerating track de-tracking under high-dynamic maneuvers.",
            "RF Control Vulnerability:: Reliance on unshielded wireless C2 leaves the platform susceptible to EW severance unless backed by tethered or optical follow-me modes."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "93",
        "slug": "93-gd-knifefish-smcm",
        "domain": "UUV",
        "name": "General Dynamics / Bluefin Robotics Knifefish SMCM UUV",
        "token": "UUV: CV-RL-HU",
        "token_full": "UUV: General Dynamics / Bluefin Robotics Knifefish SMCM UUV • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IVectoredThrustDrive",
        "hal_def": "Autonomous mine-hunting undersea platforms operating under IVectoredThrustDrive and IBroadbandSyntheticApertureSonar dynamically coordinate gimbaled ducted-thruster pitch and yaw deflections with Doppler Velocity Log trackline corrections, stabilizing 2.5–3.0 knot survey velocity and sub-degree attitude hold to enable Low-Frequency Broadband (LFBB) synthetic aperture acoustic penetration of seabed sediment and edge classification of buried ordnance.",
        "vendor": "General Dynamics Mission Systems",
        "vendor_slug": "general-dynamics",
        "date": "2026-11-22",
        "source_name": "YouTube Shorts",
        "source_url": "https://www.youtube.com/shorts/DsgURzHglfk",
        "advantages": [
            "Buried Mine Classification via LFBB Resonance:: Exploits low-frequency broadband acoustic pulses that penetrate seabed sediment and excite structural acoustic resonance inside metallic/composite mine casings, reliably classifying buried and volume mines missed by standard high-frequency sonars.",
            "Vectored-Thrust Maneuvering Efficiency:: Gimbaled ducted thruster provides low-speed (2.5 kt) yaw and pitch control without external hydrodynamic control fins, slashing parasitic boundary-layer drag and eliminating fin entanglement with marine growth or tether lines.",
            "Decoupling Manned Fleet from Minefields:: Replaces multibillion-dollar manned MCM ships and diver teams in lethal mine zones with an autonomous, dispensable, standoff robotic vector operating tens of nautical miles ahead of the fleet."
        ],
        "vulnerabilities": [
            "Active Acoustic Beacon Signature:: Emitting powerful low-frequency broadband acoustic pulses illuminates the vehicle across entire littoral basins, making Knifefish an easily detectable beacon for hostile passive sonar arrays and torpedoes.",
            "Launch and Recovery (LARS) Sea State Fragility:: Handling an 800–900 kg, 6-meter delicate torpedo body in Sea State 3+ from high-freeboard warships risks severe hull impact damage during crane deployment.",
            "Hydroacoustic Bandwidth Throttling:: Submerged acoustic modems provide only low-baud telemetry; gigabytes of raw broadband SAS imagery cannot be transmitted in real time, creating an operational latency where minefield confirmation occurs only after vehicle recovery and physical memory retrieval."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "94",
        "slug": "94-splash-typhoon-usv",
        "domain": "USV",
        "name": "Splash Industries Typhoon USV (Autonomous Underway Well-Deck Resupply)",
        "token": "USV: PW-PL-AQ",
        "token_full": "USV: Splash Industries Typhoon USV (Autonomous Underway Well-Deck Resupply) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IUnderwayWellDeckDocking",
        "hal_def": "High-speed logistics uncrewed surface vessels operating under IVelocityMatchingApproachDrive and IUnderwayWellDeckDocking dynamically match relative 3-axis velocity vectors with a moving capital warship, counteracting stern-gate wake turbulence, Bernoulli hull suction, and flooded well-deck surge dynamics via microsecond waterjet reversing bucket deflection and edge-optical pose estimation without human teleoperation.",
        "vendor": "Splash Industries",
        "vendor_slug": "splash-industries",
        "date": "2026-11-22",
        "source_name": "FB Reel",
        "source_url": "https://www.facebook.com/reel/1087863540688091",
        "advantages": [
            "Autonomous Underway Well-Deck Resupply:: First demonstrated underway autonomous docking of an uncrewed craft inside a moving warship (*USS Essex*, LHD 2) well-deck at RIMPAC 2026. Removes human crew and small-craft coxswains from lethal pinch points during heavy-sea amphibious operations.",
            "High-Speed Boundary Sprint & Survivability:: >50 kt cruise and >70 kt sprint speed (>130 km/h) with 600–800 nmi range, compressing transit exposure time and enabling rapid intra-theater distributed logistics across archipelagos.",
            "RF-Silent Optical Edge Guidance:: Closed-loop relative velocity matching and terminal alignment rely purely on onboard optical/LiDAR edge compute, operating seamlessly in dense GPS-denied and satellite-jammed combat environments."
        ],
        "vulnerabilities": [
            "Hydrodynamic Bernoulli Suction & Well-Deck Surging:: Entering a confined well-deck behind a moving ship subjects an 11-ft craft to intense cross-flow currents, boundary-layer suction toward hull walls, and surging standing waves that can cause broaching or slamming.",
            "Planing Hull Sea State Ceiling:: Ultra-high speeds (>50 kts) on an 11-ft hull are strictly bounded by Sea State ($G_z \\propto V^2$); vertical shock accelerations in Sea State 4+ risk sensor damage or delamination.",
            "Payload Mass Constraints:: Compact 11-foot footprint restricts internal payload mass, requiring high-frequency sortie rotations to transfer meaningful tonnage."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "95",
        "slug": "95-nato-drone-landscape",
        "domain": "C4",
        "name": "NATO / EDA / New Space Economy \"Drone Warfare: The Tactical Landscape\" (Doctrinal Audit)",
        "token": "C4: 24-MO-SB",
        "token_full": "C4: NATO / EDA / New Space Economy \"Drone Warfare: The Tactical Landscape\" (Doctrinal Audit) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ICrossDomainKillWebRouter",
        "hal_def": "Cross-domain tactical kill-web orchestration frameworks operating under ICrossDomainKillWebRouter and IDecoupledLethalityGovernor translate multi-tier uncrewed assets into standardized HAL primitives, dynamically matching target telemetry (TTT) and prioritizing aggressive UAS interdiction in-flight without static C-UAS silos.",
        "vendor": "Defense Acquisition & Strategic Markets Analysis",
        "vendor_slug": "defense-acquisition-cluster",
        "date": "2026-11-22",
        "source_name": "LinkedIn",
        "source_url": "https://lnkd.in/p/dH9HVkep",
        "advantages": [
            "De-noising \"FPV\":: Footnote confirms *\"FPV describes the pilot's view, not a level of autonomy\"*, converging with UWE Article 2.",
            "Autonomy is Not Immunity:: Explicitly states AI does not confer EW immunity; vision degrades under smoke, fog, and obscurants.",
            "Total Cost of Ownership:: Replaces unit-price marketing with full life-cycle economics (training, data links, C2, batteries)."
        ],
        "vulnerabilities": [
            "C-UAS as an Obsolete Silo:: Isolates anti-drone defense into a separate static box; UWE focuses all fleet dynamics against aggressive UAS while decoupling mission targets dynamically in-flight.",
            "Flat Descriptive Taxonomy:: Descriptive buckets violate Decoupled Lethality; ignores modularity between airframe chassis and mission kits.",
            "Missing Hardware Abstraction Layer:: Lacks HAL/TTT abstraction, leaving C2 bound to proprietary vendor silos and human-in-the-loop latency."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "96",
        "slug": "96-tale-of-two-markets",
        "domain": "C4",
        "name": "\"A Tale of Two Markets\" (FitzGerald / Boyle) vs. UWE Cyber-Physical Doctrine",
        "token": "C4: 24-MO-SB",
        "token_full": "C4: \"A Tale of Two Markets\" (FitzGerald / Boyle) vs. UWE Cyber-Physical Doctrine • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IHardwareAbstractionLayerGovernor",
        "hal_def": "Defense software architecture operating under IHardwareAbstractionLayerGovernor decouples uncrewed chassis from mission payloads as disposable commodity executors, while ITotalAttritionEconomicsEngine optimizes mass kinetic delivery per kilowatt-hour across contested kill-zones, eliminating prime contractor lock-in and multi-year procurement valleys of death.",
        "vendor": "Defense Acquisition & Strategic Markets Analysis",
        "vendor_slug": "defense-acquisition-cluster",
        "date": "2026-11-22",
        "source_name": "LinkedIn",
        "source_url": "https://lnkd.in/p/dvdsTXja",
        "advantages": [
            "Exposing the \"Product Contracts\" Trap:: Accurately diagnoses that buying single bespoke platforms breeds monopolies, stifles continuous R&D, and rewards political lobbying over technical capability.",
            "The Valley of Death Reality:: Proves that venture-funded prototypes cannot scale without crossing into production programs, risking mass bankruptcy across Western MilTech.",
            "Engineering Solutions Provided by UWE (🔴)::"
        ],
        "vulnerabilities": [
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "97",
        "slug": "97-single-wheel-gyro-ugv",
        "domain": "UGV",
        "name": "Experimental Single-Wheel Gyro UGV vs. Legged Robotic Walkers",
        "token": "UGV: WM-1E-PR",
        "token_full": "UGV: Experimental Single-Wheel Gyro UGV vs. Legged Robotic Walkers • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ISingleWheelDynamicBalancingGovernor",
        "hal_def": "Single-wheel dynamically balanced tactical UGVs operating under ISingleWheelDynamicBalancingGovernor and IKinematicTractionMarginController decouple payload mass from leg articulation friction by utilizing continuous rotational momentum and reaction-mass attitude compensation, achieving a fivefold reduction in Cost of Transport (CoT) over quadrupedal walkers until terrain incline exceeds surface friction traction limits (\\(\\mu < \\tan\\theta\\)).",
        "vendor": "Syber Monday Robotics",
        "vendor_slug": "syber-monday",
        "date": "2026-11-22",
        "source_name": "FB Reel 1396489555451389",
        "source_url": "https://www.facebook.com/reel/1396489555451389",
        "advantages": [
            "No Reciprocating Dead-Stroke:: Continuous wheel rotation eliminates the 60–75% energy waste inherent in quadrupedal stance/swing limb acceleration. Cost of transport $\\text{CoT} \\ll 0.2$ vs $0.8–1.5$ for legged robotics.",
            "Extreme Payload Ratio:: Allows 3–5× greater useful payload mass (armor, optics, EW, or warhead) on identical battery capacity ($E$).",
            "Agile Kinematic Envelope:: Instantaneous zero-radius yaw rotation ($\\dot{\\psi}$) and high sprint velocity, breaking FPV drone tracking angles in urban and trench sectors."
        ],
        "vulnerabilities": [
            "Inverted Pendulum Falloff Risk:: Relies on active motor torque to sustain upright equilibrium; power loss results in instantaneous airframe collapse.",
            "The Alpine Traction Ceiling:: When terrain slope exceeds tire traction ($\\tan\\theta > \\mu$), rolling fails into wheel-spin; multi-point legged crawlers (`L`) remain the sole viable architecture for extreme rocky cliffs and loose scree.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "98",
        "slug": "98-darkhive-obelisk",
        "domain": "UCV",
        "name": "Darkhive Obelisk MK1 (Autonomous Tactical Copter & Edge-Voice C2)",
        "token": "UCV: LQ-HE-PM",
        "token_full": "UCV: Darkhive Obelisk MK1 (Autonomous Tactical Copter & Edge-Voice C2) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IAutonomousWaypointMissionGovernor",
        "hal_def": "Backpack autonomous tactical multirotors operating under IAutonomousWaypointMissionGovernor and IVoiceTacticalIntentTranslator decouple soldier intent from screen-staring latency via edge-voice ATAK C2 and complete GNSS-denied waypoint patrols on visual-inertial odometry with disc loading \\(T/A \\le 1.8\\text{ kg/m}^2\\), sustaining a 45-minute mission loiter beyond radio line-of-sight.",
        "vendor": "Darkhive Inc.",
        "vendor_slug": "darkhive",
        "date": "2026-11-23",
        "source_name": "FB Reel 1439060601061075",
        "source_url": "https://www.facebook.com/reel/1439060601061075",
        "advantages": [
            "Low Disc Loading & High Loiter Ratio:: 4 folding arms stow into 15x4x4\" tube but expand to 1.14m diameter, cutting disc loading ($T/A \\le 1.8\\text{ kg/m}^2$) and raising Figure of Merit ($\\text{FM} \\ge 0.70$) to achieve 45 minutes on 1.8 kg AUW.",
            "Operator Cognitive Decoupling (REDQUEEN):: Voice-activated Cursor-on-Target (CoT) over tactical PTT radios removes the lethality bottleneck of looking down at ground control screens in contested trenches.",
            "Radio-Silent VIO Autonomous Continuation:: Losing radio link or encountering hostile GNSS denial triggers automatic visual dead-reckoning continuation rather than hovering as a static RF/optical target."
        ],
        "vulnerabilities": [
            "Folding Arm Hinge Fatigue:: Multi-axis folding hinges act as structural stress risers, vulnerable to vibration loosening and sand/grit ingress.",
            "Visual Odometry Degeneracy:: Passive VIO degrades in thick smoke, blizzard whiteouts, or over featureless mud, inducing quadratic inertial drift accumulation.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "99",
        "slug": "99-skyways-v3-cargo",
        "domain": "UAV",
        "name": "Skyways Cargo UAV V3 / Skyreach (Heavy-Fuel Hybrid VTOL & Blue Water Logistics)",
        "token": "UAV: AL-HP-WR",
        "token_full": "UAV: Skyways Cargo UAV V3 / Skyreach (Heavy-Fuel Hybrid VTOL & Blue Water Logistics) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IVtolTransitionDrive",
        "hal_def": "Long-range hybrid cargo UAVs operating under IVtolTransitionDrive, IHybridPowerBusManager, and IShipUnderwayLandingController decouple naval blue-water logistics from multi-million-dollar tiltrotor flight hours by pairing high-energy-density heavy fuel cruise (JP-5, 11.9 kWh/kg) with runway-independent electric octo-quad VTOL and beaconless deck recovery, sustaining a 1,000+ nautical mile transit with up to 100 lbs of critical payload.",
        "vendor": "Skyways Unmanned",
        "vendor_slug": "skyways",
        "date": "2026-11-23",
        "source_name": "FB Reel 3396055770603256",
        "source_url": "https://www.facebook.com/reel/3396055770603256",
        "advantages": [
            "Heavy Fuel Specific Energy Arbitrage:: Decouples hover from cruise. 2-stroke heavy-fuel ICE running on standard naval JP-5/JP-8 delivers $11\\,900\\text{ Wh/kg}$ specific energy (48× higher than Li-ion batteries at $250\\text{ Wh/kg}$), enabling 18–20 hour endurance and $>1,000\\text{--}1,300\\text{ nmi}$ trans-oceanic radius on a 163 kg ($C_2$) airframe.",
            "In-Flight Bus Buffer Regeneration:: In forward wing-borne cruise, the ICE powers the pusher prop and simultaneously drives an onboard generator/alternator to recharge the electric VTOL buffer batteries to 100% SOC before arrival at distant vessels.",
            "Beaconless Underway Naval Recovery:: Developed with US Navy NAWCAD UX-24, edge visual-inertial odometry tracks pitching flight decks and executes touchdown on moving warships without requiring specialized shipboard beacons or hardware modifications."
        ],
        "vulnerabilities": [
            "Lift-Boom Parasitic Drag Tax:: Twin longitudinal booms and 8 stopped coaxial VTOL rotors impose a parasitic zero-lift drag penalty ($\\Delta C_{D0} +25\\dots35\\%$), degrading clean fixed-wing $L/D$ from $\\sim 17$ down to $11\\dots12$.",
            "Useful Load Exchange Rate:: Fuel mass ($m_{\\text{fuel}}$) and cargo mass ($m_{\\text{cargo}}$) share a strict 100 lb ceiling; carrying 80 lbs of payload contracts operating range down to $\\sim 280\\text{ miles}$, while maximum range requires throttling cargo to 10 lbs.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "100",
        "slug": "100-ga-mq9a-reaper",
        "domain": "UAV",
        "name": "General Atomics MQ-9A Reaper (Armed Tactical MALE Strike Benchmark)",
        "token": "UAV: AM-TA-DR",
        "token_full": "UAV: General Atomics MQ-9A Reaper (Armed Tactical MALE Strike Benchmark) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ITurbopropManeuverFlightDirector",
        "hal_def": "An autonomous turboprop tactical flight director orchestrating 50,000-ft loiter profiles, Hellfire/GBU-12 weapon release envelopes, and Ku/Ka SATCOM BLOS targeting loops.",
        "vendor": "General Atomics Aeronautical Systems",
        "vendor_slug": "general-atomics",
        "date": "2026-11-23",
        "source_name": "Frontier Vision Top 10 Infographic",
        "source_url": "https://www.facebook.com/story.php?story_fbid=122127721191032600&id=61580978027855",
        "advantages": [
            "Engineering Vulnerabilities & Attrition Limits (🔴):: High radar cross-section ($\\sigma > 1.5\\text{ m}^2$) makes it vulnerable to SAMs (S-300/400, Buk) in A2/AD airspace; strict dependency on 1,500m+ paved runways ($C_4$).",
            "High-efficiency kinematic integration under UWE UAV physical laws."
        ],
        "vulnerabilities": [
            "Architectural Lesson for UWE:: Validates UWE Article 1 (*The Alt-Endurance Trap*): classical MALE platforms designed for counter-insurgency fail in peer attrition warfare; high loiter hours cannot compensate for lack of kinetic survivability or runway dependence.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "101",
        "slug": "101-ng-rq4-global-hawk",
        "domain": "UAV",
        "name": "Northrop Grumman RQ-4 Global Hawk (Strategic HALE High-Altitude Reconnaissance)",
        "token": "UAV: AH-TR-SS",
        "token_full": "UAV: Northrop Grumman RQ-4 Global Hawk (Strategic HALE High-Altitude Reconnaissance) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IHighAltitudeTurbofanFlightDirector",
        "hal_def": "An autonomous high-altitude turbofan flight director managing continuous 60,000-ft laminar cruise regimes, dynamic HISAR SAR/MTI radar scheduling, and wideband strategic SATCOM uplinks.",
        "vendor": "Northrop Grumman",
        "vendor_slug": "northrop-grumman",
        "date": "2026-11-23",
        "source_name": "Frontier Vision Top 10 Infographic",
        "source_url": "https://www.facebook.com/story.php?story_fbid=122127721191032600&id=61580978027855",
        "advantages": [
            "Engineering Vulnerabilities & Attrition Limits (🔴):: Extremely high unit acquisition cost ($130M+) and large physical wingspan (39.9m); completely vulnerable to long-range high-altitude SAMs (S-400, Patriot, Iranian Khordad-15 historical shootdown in 2019); rigid dependence on massive airbases ($C_4$).",
            "High-efficiency kinematic integration under UWE UAV physical laws."
        ],
        "vulnerabilities": [
            "Architectural Lesson for UWE:: Validates UWE Law 1 (Kinematic Primacy) in strategic ISR: exquisite, super-expensive HALE giants are non-attritable liabilities over near-peer battlefields; true strategic resilience requires disaggregated LEO orbital constellations (`UOV`) paired with attritable high-speed aerodynamic penetrators.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "102",
        "slug": "102-baykar-tb2",
        "domain": "UAV",
        "name": "Baykar Bayraktar TB2 (Tactical Light MALE Armed Strike)",
        "token": "UAV: AL-PA-HR",
        "token_full": "UAV: Baykar Bayraktar TB2 (Tactical Light MALE Armed Strike) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ILightTacticalPistonFlightDirector",
        "hal_def": "An autonomous piston tactical flight director managing austere runway operations, line-of-sight C-band tracking, and micro-munition (MAM-L/C) gravity release profiles.",
        "vendor": "Baykar Technologies",
        "vendor_slug": "baykar",
        "date": "2026-11-23",
        "source_name": "Frontier Vision Top 10 Infographic",
        "source_url": "https://www.facebook.com/story.php?story_fbid=122127721191032600&id=61580978027855",
        "advantages": [
            "Engineering Vulnerabilities & Attrition Limits (🔴):: Limited 150 kg payload; slow cruise (130 km/h) and moderate ceiling (25,000 ft) make it an easy intercept for layered SHORAD (Tor-M2, Pantsir) and C-band jamming.",
            "High-efficiency kinematic integration under UWE UAV physical laws."
        ],
        "vulnerabilities": [
            "Architectural Lesson for UWE:: Validates UWE Law 2 (Hierarchical Containerization) and Law 3 (Hardware Abstraction): light tactical MALE represents the transitional bridge from exquisite $C_4$ airbases toward tactical $C_2$ mobility.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "103",
        "slug": "103-baykar-akinci",
        "domain": "UAV",
        "name": "Baykar Bayraktar Akinci (Heavy High-Altitude Twin-Turboprop UCAV)",
        "token": "UAV: AH-TT-AR",
        "token_full": "UAV: Baykar Bayraktar Akinci (Heavy High-Altitude Twin-Turboprop UCAV) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ITwinTurbopropMultiRoleFlightDirector",
        "hal_def": "An autonomous twin-turboprop flight director managing asymmetric engine-out thrust trim, nose-mounted AESA radar air-to-air/air-to-ground mode interleaving, and heavy standoff cruise missile (SOM-A) deployment envelopes.",
        "vendor": "Baykar Technologies",
        "vendor_slug": "baykar",
        "date": "2026-11-23",
        "source_name": "Frontier Vision Top 10 Infographic",
        "source_url": "https://www.facebook.com/story.php?story_fbid=122127721191032600&id=61580978027855",
        "advantages": [
            "Engineering Vulnerabilities & Attrition Limits (🔴):: Large physical radar cross-section ($\\sigma > 2\\text{ m}^2$) and total reliance on major military airfields with long paved runways ($C_4$).",
            "High-efficiency kinematic integration under UWE UAV physical laws."
        ],
        "vulnerabilities": [
            "Architectural Lesson for UWE:: Validates the heavy multi-role UCAV archetype; demonstrates that carrier-class payloads (SOM cruise missiles) require standoff deployment outside adversary integrated SAM rings.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "104",
        "slug": "104-tai-anka",
        "domain": "UAV",
        "name": "Turkish Aerospace TAI Anka (MALE Theater Reconnaissance & Strike UAS)",
        "token": "UAV: AM-PD-DR",
        "token_full": "UAV: Turkish Aerospace TAI Anka (MALE Theater Reconnaissance & Strike UAS) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ITurboDieselHighAltitudeGovernor",
        "hal_def": "An autonomous turbodiesel engine and flight director managing high-altitude fuel-air mixture, onboard SAR/ISAR moving target indication, and secure SATCOM BLOS targeting.",
        "vendor": "Turkish Aerospace Industries (TUSAŞ)",
        "vendor_slug": "tai",
        "date": "2026-11-23",
        "source_name": "Frontier Vision Top 10 Infographic",
        "source_url": "https://www.facebook.com/story.php?story_fbid=122127721191032600&id=61580978027855",
        "advantages": [
            "Engineering Vulnerabilities & Attrition Limits (🔴):: 1.7t MTOW platform with 17.5m wingspan remains an unstealthy radar target; dependent on protected airbases with prepared runways ($C_4$).",
            "High-efficiency kinematic integration under UWE UAV physical laws."
        ],
        "vulnerabilities": [
            "Architectural Lesson for UWE:: Validates national supply-chain sovereignty (indigenous PD170 turbodiesel); demonstrates that theater MALE platforms must transition from vulnerable frontline strike to deep-rear C4ISR standoff ISR anchors.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "105",
        "slug": "105-ch5-wingloong2",
        "domain": "UAV",
        "name": "AVIC Wing Loong II & CASC CH-5 Rainbow (Chinese MALE Strike Suite)",
        "token": "UAV: AM-TA-DR",
        "token_full": "UAV: AVIC Wing Loong II & CASC CH-5 Rainbow (Chinese MALE Strike Suite) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ITurbopropCombatFlightDirector",
        "hal_def": "An integrated export flight director governing turboprop (WJ-9A) and heavy-fuel piston architectures, multi-hardpoint missile release, and 60-hour ultra-endurance loiter routes.",
        "vendor": "AVIC & CASC Consortium",
        "vendor_slug": "chinese-aviation-cluster",
        "date": "2026-11-23",
        "source_name": "Frontier Vision Top 10 Infographic",
        "source_url": "https://www.facebook.com/story.php?story_fbid=122127721191032600&id=61580978027855",
        "advantages": [
            "Engineering Vulnerabilities & Attrition Limits (🔴):: Standard subsonic, high-RCS layout vulnerable to medium-tier SAM systems; total operational dependency on vulnerable $C_4$ airbase runways.",
            "High-efficiency kinematic integration under UWE UAV physical laws."
        ],
        "vulnerabilities": [
            "Architectural Lesson for UWE:: Validates UWE Article 1 (*The Alt-Endurance Trap*): Chinese mass production of classical MALE systems demonstrates industrial capacity, but unstealthy, runway-bound MALE drones cannot survive in peer anti-access warfare.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "106",
        "slug": "106-shenzhen-uav3-folding",
        "domain": "UCV",
        "name": "Shenzhen Number Three (uav3.com) Folding Multirotor Suite",
        "token": "UCV: CB-EL-DR",
        "token_full": "UCV: Shenzhen Number Three (uav3.com) Folding Multirotor Suite • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IFoldingArmKinematicsDeployer",
        "hal_def": "An autonomous multirotor flight director that decouples volumetric transport limits from aerodynamic disc area by collapsing the airframe into a compact C1 logistics footprint and dynamically tuning digital notch filter banks to suppress hinge vibration harmonics upon locked deployment.",
        "vendor": "Shenzhen Number Three (uav3.com)",
        "vendor_slug": "shenzhen-uav3",
        "date": "2026-11-23",
        "source_name": "FB Reel 971635529040716",
        "source_url": "https://www.facebook.com/reel/971635529040716",
        "advantages": [
            "Volumetric Transport Multiplication:: Reduces stowed volume by 65–75% ($C_1$ backpack/canister tier), allowing squads to transport 4–6 drones in standard crates where only 1 rigid frame fit previously.",
            "Zero-Setup Rapid Deployment (Canister Launch):: Enables instantaneous deployment from transport tubes or cover without 3–5 minutes of exposed field assembly.",
            "High-efficiency kinematic integration under UWE UCV physical laws."
        ],
        "vulnerabilities": [
            "Hinge Compliance & Gyro Resonances:: Folding arm joints introduce structural compliance; micro-play excites harmonic resonance ($\\omega_n$) saturating flight controller gyros.",
            "Wiring Fatigue:: Repeated folding cycles high-current ESC/motor copper cables across the hinge axis, creating fatigue fracture risks.",
            "Parasitic Mass:: Mechanical locks and pivots add 7–12% to empty frame weight, reducing hover efficiency."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "107",
        "slug": "107-aquadrone-cargo-whale",
        "domain": "USV",
        "name": "Aquadrone Cargo Whale 700 (Amphibious Riverine Carrier USV)",
        "token": "USV: PT-PC-RS",
        "token_full": "USV: Aquadrone Cargo Whale 700 (Amphibious Riverine Carrier USV) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IAmphibiousBeachingController",
        "hal_def": "An autonomous landing craft flight director governing shallow-draft (38 cm) beaching approaches, maintaining thrust lock against broaching, and compensating center-of-gravity shifts during deployment of 1,500 kg UGV parasites or casualty litters.",
        "vendor": "Aquadrone Marine Systems",
        "vendor_slug": "aquadrone",
        "date": "2026-11-23",
        "source_name": "FB Reel 1130129246083534",
        "source_url": "https://www.facebook.com/reel/1130129246083534",
        "advantages": [
            "Ultra-Shallow Draft (38 cm):: Direct beaching onto sand/mud shoals without dock facilities.",
            "Amphibious Carrier Symbiosis:: Transports 1,500 kg payload (115 hp petrol engine, 46 km/h sprint); deploys non-amphibious Ground Robots (UGVs) onto contested beachheads.",
            "High-efficiency kinematic integration under UWE USV physical laws."
        ],
        "vulnerabilities": [
            "Current-Induced Broaching Hazard:: Grounding on river shoals exposes the 7m hull to cross-flow lateral moments; requires continuous forward thrust until cargo egress completes to prevent beam-to-wave swamping.",
            "Center-of-Gravity Discontinuity:: Rapid rollout of a 1.5t UGV creates sudden trim changes and stern snap, risking deck immersion in river chop.",
            "Radar Silhouette:: Open flat cargo deck loaded with metallic UGV/ammo containers exhibits high RCS without aerosol/smoke masking."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "108",
        "slug": "108-saildrone-surveyor-sd3001",
        "domain": "USV",
        "name": "Saildrone Surveyor SD-3001 Armed USV (Lockheed Martin JAGM)",
        "token": "USV: WV-HK-PS",
        "token_full": "USV: Saildrone Surveyor SD-3001 Armed USV (Lockheed Martin JAGM) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IAresRemoteMissileFireDirector",
        "hal_def": "An autonomous oceanic wingsail fire director governing persistent wind-powered station-keeping, third-party off-board targeting handoff via ARES, and real-time wingsail feathering during AGM-179 JAGM rocket motor ignition to maintain roll stability under Sea State 5.",
        "vendor": "Saildrone Inc.",
        "vendor_slug": "saildrone",
        "date": "2026-11-23",
        "source_name": "FB Reel 2136237396992265",
        "source_url": "https://www.facebook.com/reel/2136237396992265",
        "advantages": [
            "Persistent Loiter (200–270 Days):: Wingsail and solar deck provide near-perpetual oceanic station-keeping without acoustic signature.",
            "Decoupled Kinetic Lethality (ARES):: Distributed missile cell cued off-board by carrier strike groups without active radar emission.",
            "High-efficiency kinematic integration under UWE USV physical laws."
        ],
        "vulnerabilities": [
            "Low Speed of Advance:: 3–6 knots sailing speed precludes chasing targets; acts strictly as a persistent pre-positioned picket across maritime approaches.",
            "Wingsail Thermal & Shock Load:: Rocket exhaust from JAGM launch imposes severe blast loads on the composite wingsail, requiring millisecond wing-lock synchronization.",
            "Saline Corrosion in Open Ocean:: Months of exposure in Sea State 5/6 salt spray demands hermetic launcher canister protection."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "109",
        "slug": "109-rannon-40mm-cuas",
        "domain": "UAV",
        "name": "Rannon 40mm C-UAS Mini-Rocket (Belgian MoD ARTEX 26)",
        "token": "UAV: AL-TK-DR",
        "token_full": "UAV: Rannon 40mm C-UAS Mini-Rocket (Belgian MoD ARTEX 26) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "ITerminalCorrectionPayload",
        "hal_def": "An autonomous terminal homing micro-rocket effector contract executing edge-AI visual target tracking (Proportional Navigation) via dual-axis micro-canards within the final 1.5s of high-closing-velocity intercept, compensating carrier launch dispersion and guaranteeing penetration of the 3m proximity burst sphere.",
        "vendor": "Rannon Technologies & ARTEX",
        "vendor_slug": "rannon-cuas",
        "date": "2026-11-25",
        "source_name": "LinkedIn Post",
        "source_url": "https://lnkd.in/p/dfnn3Mry",
        "advantages": [
            "Ultra-Low Cost:: 40mm, 1.2 kg, 500g HE-FRAG payload; €70 Edge-AI retrofit (CMOS + RV1106 + 2 micro-canards) yields ~$420 total unit cost vs $30k target (1:70 cost-exchange ratio).",
            "High-Speed Terminal Maneuver:: Dynamic pressure $q \\approx 78\\text{ kPa}$ at 5000m provides $2.0\\text{--}2.5G$ lateral acceleration, correcting $\\Delta y \\approx 22.5\\text{ m}$ of trajectory error within 1.5s.",
            "High-Capacity Salvo:: 8-round axial revolver drum fired in 10-12s, destroying drone swarms at standoff ranges (2–4 km)."
        ],
        "vulnerabilities": [
            "Unguided Dispersion Failure:: Base unguided version exhibits $\\ge 0.5^\\circ$ error ($\\Delta y \\ge 13.1\\text{ m}$ at 1500m), completely missing the 3m lethal burst sphere.",
            "Carrier Pre-Pointing Dependency:: Narrow seeker FOV ($\\pm 8^\\circ$) demands carrier pre-alignment with TVC and nose RCS bleed thrusters within 0.25s.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "110",
        "slug": "110-stark-virtus-helsing-hx2",
        "domain": "UAV",
        "name": "STARK OWE-V VIRTUS & Helsing HX-2 Loitering Munitions (Bundeswehr Live-Fire Trials)",
        "token": "UAV: AL-EK-DO",
        "token_full": "UAV: STARK OWE-V VIRTUS & Helsing HX-2 Loitering Munitions (Bundeswehr Live-Fire Trials) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IVtolLoiteringTransitionDirector",
        "hal_def": "An autonomous strike director abstracting airframe kinematics (vertical lift-to-cruise transition vs. cruciform X-wing high-G terminal tracking) while enforcing ITerminalOpticalTrackingGateway to maintain millisecond target track lock through RF-jammed dives without operator datalinks.",
        "vendor": "STARK Defense & Helsing AI",
        "vendor_slug": "stark-helsing",
        "date": "2026-11-25",
        "source_name": "LinkedIn Post",
        "source_url": "https://lnkd.in/p/dw9HHjCM",
        "advantages": [
            "STARK VIRTUS (VTOL Independence):: Vertical launch eliminates catapults, pneumatic rails, and cleared strip requirements; deployable from dense forest clearings or tight infantry fighting vehicle perimeters.",
            "Helsing HX-2 (Cruciform Agility):: Symmetrical tandem X-wing control surfaces provide decoupled pitch/yaw response without roll-to-turn lag, sustaining high-G terminal corrections at 220+ km/h against moving targets.",
            "EW-Resilient Visual Navigation:: Onboard edge AI (*Altra* and optical seeker architectures) executes scene matching and contrast tracking, ensuring terminal CEP < 1m even with severed C2 datalinks."
        ],
        "vulnerabilities": [
            "VTOL Parasitic Mass Tax (VIRTUS):: Dedicated vertical lift motors impose a ~15–20% deadweight and drag penalty during horizontal cruise, slightly degrading maximum loiter efficiency relative to pure aerodynamic wings.",
            "Launch Footprint (HX-2):: Relying on container tube/rail launch requires vehicle-mounted or pneumatic acceleration hardware, increasing tactical setup signature relative to zero-footprint VTOL platforms.",
            "Battery Thermal Gradient in Cold Climates:: Deployment in Baltic operational theaters (Brigade 45 Lithuania) risks internal cell resistance spikes ($R_{\\text{int}}$) and voltage sag ($V_{\\text{sag}}$) at sub-zero temperatures, mandating active pre-launch battery thermal conditioning."
        ],
        "lesson": "",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
        ]
    },
    {
        "id": "111",
        "slug": "111-kai-aap150",
        "domain": "UAV",
        "name": "KAI AAP-150 High-Speed Jet UAV (MUM-T with FA-50)",
        "token": "UAV: AL-TC-DR",
        "token_full": "UAV: KAI AAP-150 High-Speed Jet UAV (MUM-T with FA-50) • Standardized Cyber-Physical Node • Verified HAL Bus • Redundant Tactical MESH",
        "hal": "IMannedUnmannedTeamingFlightDirector",
        "hal_def": "An autonomous collaborative combat flight director managing formation holding and mission allocation from crewed fighter cockpits while executing high-cadence (>50 Hz) aerodynamic trim to suppress destructive wingtip vortex coupling during 30–100 ft close-formation flight.",
        "vendor": "Korea Aerospace Industries",
        "vendor_slug": "kai",
        "date": "2026-11-25",
        "source_name": "Facebook Reel 1119154367633218",
        "source_url": "https://www.facebook.com/reel/1119154367633218",
        "advantages": [
            "Transonic Speed Matching (790 km/h / Mach 0.65):: Micro-turbojet propulsion enables the drone to keep pace with fighter cruise corridors, eliminating the kinematic lag of turboprop loyal wingmen.",
            "Pylon Containerization ($C_2$ Class):: 150 kg MTOW and 3.1m length enable carriage on standard underwing weapon stations (MIL-STD-1760/1553), turning crewed fighters into mothership launch platforms.",
            "Decoupled 24 kg Modular Payload:: Interchangeable nose section supports active AESA EW jammers, passive RF decoys, EO/IR sensors, or kinetic warheads without airframe alterations."
        ],
        "vulnerabilities": [
            "Leader Wake Induced Roll Coupling:: Maintaining 30–100 ft separation behind a 12-tonne FA-50 exposes the 150 kg airframe to asymmetric wingtip vortices ($M_{\\text{roll}} \\propto \\Gamma_{\\text{vortex}}$), risking dynamic departure without sub-20ms control surface response.",
            "Micro-Turbojet Specific Fuel Consumption:: Small single-spool turbojets exhibit high SFC ($1.2\\text{--}1.6\\text{ kg/(daN}\\cdot\\text{h)}$), restricting unrefueled flight duration to 30–60 minutes and mandating high-altitude cruise or mother-aircraft carry.",
            "Susceptibility to electromagnetic interference in contested electronic warfare environments."
        ],
        "lesson": "Validates UWE cyber-physical architecture for UAV platforms.",
        "related": [
            "01-honda-evtol",
            "02-slimak-ugv",
            "07-ghostshark-auv"
]
    },
    {
        "id": "112",
        "slug": "112-rheinmetall-fv250",
        "domain": "UAV",
        "name": "Rheinmetall FV-250 One-Way Effector",
        "token": "UAV: AL-PK-DA",
        "token_full": "UAV: Atmospheric Lift • C2 Light • Piston Heavy-Fuel • Kinetic OWE • Deep Strike • Anti-Jam GNSS/INS",
        "hal": "IPickupDynamicLaunchDirector",
        "hal_def": "Manages vehicle-assisted dynamic launch from standard pickup beds (~90 km/h) and decoupled 155-mm artillery shell payload integration.",
        "vendor": "Rheinmetall",
        "vendor_slug": "rheinmetall",
        "date": "2026-12-01",
        "source_name": "Defence Network",
        "source_url": "https://lnkd.in/p/dVWpB3Hi",
        "advantages": ["Carries standard 155-mm artillery shell eliminating bespoke warhead bottlenecks.", "Pickup bed launch (~90 km/h) eliminates high-G catapult/JATO shock on commercial electronics.", "Up to 1,500 km range at <€100k unit cost."],
        "vulnerabilities": ["Piston-propeller cruise (220-230 km/h) vulnerable to fast jet C-UAS interceptors.", "Requires flat road/field stretch for 90 km/h launch vehicle."],
        "lesson": "Validates UWE Law 2 (Containerization) and Law 3 (Decoupled Lethality) by mating a 155-mm shell to a sub-€100k airframe.",
        "related": ["115-modini-dart250", "117-zone5-rusty-dagger", "123-firepoint-fp5-flamingo"]
    },
    {
        "id": "113",
        "slug": "113-nato-sact-gnss-jammer",
        "domain": "C4",
        "name": "NATO HQ SACT Portable GNSS Jammer Kits",
        "token": "C4: 11-BT-BA",
        "token_full": "C4: Man-Portable C1 • Rank 1 • Base Plan T2 • Tactical Edge • Barrage EW • AERO SWaP-C",
        "hal": "IElectromagneticDenialGovernor",
        "hal_def": "Governs band-selectable GNSS (L/G/E/B) and UxV 400 MHz-6 GHz denial domes with 10,000m airspace deconfliction and encrypted SATCOM kill-switch.",
        "vendor": "NATO HQ SACT Cyberspace Branch",
        "vendor_slug": "nato-hq-sact",
        "date": "2026-12-01",
        "source_name": "NATO HQ SACT",
        "source_url": "https://lnkd.in/p/d2b5TGW4",
        "advantages": ["Carrier-agnostic C4 node deployable on ship, RIB, USV, vehicle, or tripod.", "Band-selectable GNSS/UxV denial with >=4h battery SWaP-C."],
        "vulnerabilities": ["Barrage EW risks fratricide without strict 10,000m airspace deconfliction."],
        "lesson": "Validates canonical C4 taxonomy and the principle that any carrier is a C4 node.",
        "related": ["56-delta-c4isr", "57-cuas-airspace-governance", "132-nato-auwb-mn"]
    },
    {
        "id": "114",
        "slug": "114-stellar-exploration-interceptor",
        "domain": "UAV",
        "name": "Stellar Exploration C-UAS Interceptor Family",
        "token": "UAV: AC-TK-DR",
        "token_full": "UAV: Atmospheric Compact • C1 • Turbojet/Electric • Kinetic Interceptor • Defend • Redundant RF/Optical",
        "hal": "IIsrToInterceptorCueingGateway",
        "hal_def": "Translates engagement orders and target vectors from loitering ISR drones into high-speed kinetic interception trajectories.",
        "vendor": "Stellar Exploration",
        "vendor_slug": "stellar-exploration",
        "date": "2026-12-01",
        "source_name": "UST & TADTE",
        "source_url": "https://www.facebook.com/reel/1161790319522033",
        "advantages": ["Decouples persistent sensing from high-speed kinetic interception (UWE Law 3).", "Turbojet variants close tail-chase speed deficit against 185+ km/h loitering munitions."],
        "vulnerabilities": ["Electric variant (200 km/h) limited to head-on or slow targets."],
        "lesson": "Cooperative ISR-to-interceptor cueing eliminates heavy onboard radar weight on expendable interceptors.",
        "related": ["23-lpp-jwi4000", "70-raytheon-coyote", "109-rannon-40mm-cuas"]
    },
    {
        "id": "115",
        "slug": "115-modini-dart250",
        "domain": "UAV",
        "name": "Dart 250 (Modini)",
        "token": "UAV: AL-TK-DA",
        "token_full": "UAV: Atmospheric Lift • C2 • Turbojet • Kinetic Strike • Deep Strike • Anti-Jam/Passive ARM",
        "hal": "ITerrainFollowingAntiRadiationDirector",
        "hal_def": "Executes low-altitude terrain-following flight and passive anti-radiation homing against air-defense emitters.",
        "vendor": "Modini",
        "vendor_slug": "modini",
        "date": "2026-12-03",
        "source_name": "Covert Shores",
        "source_url": "https://www.hisutton.com",
        "advantages": ["UK-designed jet OWE (>250 km, >400 km/h, 25 kg payload).", "Passive ARM EW seeker variant (Dart 250EW) suppresses SAM radars."],
        "vulnerabilities": ["25 kg warhead limits effectiveness against hardened bunkers."],
        "lesson": "Passive anti-radiation seekers turn enemy air-defense radars into terminal guidance beacons.",
        "related": ["116-nyan-jet", "118-ukrjet-uj08-skyline300", "119-peklo-missile-drone"]
    },
    {
        "id": "116",
        "slug": "116-nyan-jet",
        "domain": "UAV",
        "name": "Nyan Micro-Turbojet OWE",
        "token": "UAV: AL-TK-DA",
        "token_full": "UAV: Atmospheric Lift • C1 • Micro-Turbojet • Kinetic Strike • Deep Strike • Anti-Jam",
        "hal": "IMicroTurbojetStrikeDirector",
        "hal_def": "Manages high-speed micro-turbojet penetration profiles to compress SHORAD reaction windows.",
        "vendor": "Ukrainian Defense Cluster",
        "vendor_slug": "ukrainian-defense-cluster",
        "date": "2026-12-03",
        "source_name": "Covert Shores",
        "source_url": "https://www.hisutton.com",
        "advantages": ["Ultra-compact C1 jet-planer compressing SHORAD reaction time.", "Low-cost attritable micro-turbojet propulsion."],
        "vulnerabilities": ["High specific fuel consumption of micro-turbojets limits payload mass."],
        "lesson": "C1 containerization paired with micro-turbojet speed bridges the gap between FPVs and cruise missiles.",
        "related": ["115-modini-dart250", "118-ukrjet-uj08-skyline300", "119-peklo-missile-drone"]
    },
    {
        "id": "117",
        "slug": "117-zone5-rusty-dagger",
        "domain": "UAV",
        "name": "Rusty Dagger (AGM-188A ERAM)",
        "token": "UAV: AM-TK-DA",
        "token_full": "UAV: Atmospheric Medium • C2/C3 • Turbojet • Kinetic Strike • Deep Strike • Anti-Jam",
        "hal": "IEwResilientSubsonicStrikeDirector",
        "hal_def": "Governs high-subsonic EW-resilient deep strike navigation for 500-lb class air-launched/ground-launched effectors.",
        "vendor": "Zone 5 Technologies",
        "vendor_slug": "zone-5-technologies",
        "date": "2026-12-03",
        "source_name": "Covert Shores",
        "source_url": "https://www.hisutton.com",
        "advantages": ["US/UA low-cost subsonic jet-planer (~227 kg / 500 lb class).", "High-subsonic EW-resilient deep strike capability."],
        "vulnerabilities": ["Requires standardized pylon or booster launch infrastructure."],
        "lesson": "Standardizing 500-lb class effectors lowers unit cost by an order of magnitude vs legacy cruise missiles.",
        "related": ["112-rheinmetall-fv250", "121-destinus-ruta-block1", "123-firepoint-fp5-flamingo"]
    },
    {
        "id": "118",
        "slug": "118-ukrjet-uj08-skyline300",
        "domain": "UAV",
        "name": "UJ-08 Skyline 300 (UkrJet)",
        "token": "UAV: AL-TK-DA",
        "token_full": "UAV: Atmospheric Lift • C2 • Turbojet • Kinetic Strike • Deep Strike • Anti-Jam",
        "hal": "IHighSubsonicDeepStrikeDirector",
        "hal_def": "Controls forward-swept wing and V-tail aerodynamics at 600-800 km/h high-subsonic cruise.",
        "vendor": "UkrJet",
        "vendor_slug": "ukrjet",
        "date": "2026-12-03",
        "source_name": "Covert Shores",
        "source_url": "https://www.hisutton.com",
        "advantages": ["Forward-swept wing and V-tail turbojet OWE (600-800 km/h).", "Derived from proven UJ-23 Topaz target drone airframe."],
        "vulnerabilities": ["Forward-swept wings require stiff composite layups to prevent aeroelastic divergence."],
        "lesson": "Converting target drone airframes into OWEs accelerates high-subsonic strike fielding.",
        "related": ["115-modini-dart250", "116-nyan-jet", "119-peklo-missile-drone"]
    },
    {
        "id": "119",
        "slug": "119-peklo-missile-drone",
        "domain": "UAV",
        "name": "Peklo Missile-Drone",
        "token": "UAV: AL-TK-DA",
        "token_full": "UAV: Atmospheric Lift • C2 • Turbojet • Kinetic Strike • Deep Strike • Anti-Jam",
        "hal": "IBoosterAssistedTurbojetLaunchDirector",
        "hal_def": "Coordinates solid-booster zero-length launch transition into 700 km/h turbojet cruise.",
        "vendor": "Ukrainian Defense Industry",
        "vendor_slug": "ukrainian-defense-industry",
        "date": "2026-12-03",
        "source_name": "Covert Shores",
        "source_url": "https://www.hisutton.com",
        "advantages": ["~700 km/h, ~700 km range, ~50 kg warhead with ~70% domestic parts.", "Booster-launched for runway independence."],
        "vulnerabilities": ["Booster launch imposes high initial axial G-load on avionics."],
        "lesson": "High domestic component share (~70%) insulates deep-strike production from export bottlenecks.",
        "related": ["118-ukrjet-uj08-skyline300", "120-bavovna-bars", "123-firepoint-fp5-flamingo"]
    },
    {
        "id": "120",
        "slug": "120-bavovna-bars",
        "domain": "UAV",
        "name": "Bars (Bavovna.AI)",
        "token": "UAV: AL-TK-DO",
        "token_full": "UAV: Atmospheric Lift • C2 • Turbojet • Kinetic Strike • Dual-Role • Optical AI",
        "hal": "IDualRoleStrikeInterceptorDirector",
        "hal_def": "Manages modular jet UAV flight (450-700+ km/h) with AI optical terminal tracking for strike or interception.",
        "vendor": "Bavovna.AI",
        "vendor_slug": "bavovna-ai",
        "date": "2026-12-03",
        "source_name": "Covert Shores",
        "source_url": "https://www.hisutton.com",
        "advantages": ["Modular 22-105 kg payload across 700-1,000 km range.", "AI optical terminal tracking immune to RF jamming."],
        "vulnerabilities": ["Optical terminal seeker degraded by dense low-altitude cloud/fog."],
        "lesson": "Modular payload bays allow a single jet airframe to serve as both deep-strike OWE and interceptor.",
        "related": ["119-peklo-missile-drone", "121-destinus-ruta-block1", "123-firepoint-fp5-flamingo"]
    },
    {
        "id": "121",
        "slug": "121-destinus-ruta-block1",
        "domain": "UAV",
        "name": "Ruta Block 1 (Destinus)",
        "token": "UAV: AM-TK-DO",
        "token_full": "UAV: Atmospheric Medium • C2 • Turbojet • Kinetic Strike • Deep Strike • Optical/TERCOM",
        "hal": "ITercomOpticalTerminalDirector",
        "hal_def": "Fuses RATO launch, terrain-contour matching (TERCOM), and EO/IR terminal guidance at 500-800 km/h.",
        "vendor": "Destinus",
        "vendor_slug": "destinus",
        "date": "2026-12-03",
        "source_name": "Covert Shores",
        "source_url": "https://www.hisutton.com",
        "advantages": ["500-800 km/h, >300 km range, 150 kg warhead with RATO launch.", "TERCOM + EO/IR operates in total GNSS-denied environments."],
        "vulnerabilities": ["Requires up-to-date digital elevation models (DEM) for TERCOM."],
        "lesson": "TERCOM + EO/IR provides cruise-missile accuracy without GNSS dependency.",
        "related": ["122-destinus-ruta-block2", "120-bavovna-bars", "117-zone5-rusty-dagger"]
    },
    {
        "id": "122",
        "slug": "122-destinus-ruta-block2",
        "domain": "UAV",
        "name": "Ruta Block 2 (Destinus)",
        "token": "UAV: AM-TK-DO",
        "token_full": "UAV: Atmospheric Medium • C3 • Turbojet • Kinetic Strike • Deep Strike • Optical/TERCOM",
        "hal": "ILongRangeTercomOpticalDirector",
        "hal_def": "Scales TERCOM + EO/IR low-altitude GNSS-denied penetration to ~700 km range with 250 kg warhead.",
        "vendor": "Destinus",
        "vendor_slug": "destinus",
        "date": "2026-12-03",
        "source_name": "Covert Shores",
        "source_url": "https://www.hisutton.com",
        "advantages": ["~700 km range and 250 kg warhead for hardened targets.", "Low-altitude GNSS-denied penetration."],
        "vulnerabilities": ["Larger airframe increases RCS compared to Block 1."],
        "lesson": "Scaling warhead mass to 250 kg bridges tactical OWEs and heavy strategic cruise missiles.",
        "related": ["121-destinus-ruta-block1", "123-firepoint-fp5-flamingo", "117-zone5-rusty-dagger"]
    },
    {
        "id": "123",
        "slug": "123-firepoint-fp5-flamingo",
        "domain": "UAV",
        "name": "FP-5 Flamingo (Fire Point)",
        "token": "UAV: AH-TK-DR",
        "token_full": "UAV: Atmospheric Heavy • C4 • Turbofan • Kinetic Strike • Deep Strike • Redundant Mesh OITL",
        "hal": "IStrategicTurbofanHeavyStrikeDirector",
        "hal_def": "Governs 6t strategic jet-planer (AI-25TL turbofan, 850-950 km/h, 3,000 km) with mesh OITL telemetry.",
        "vendor": "Fire Point",
        "vendor_slug": "fire-point",
        "date": "2026-12-03",
        "source_name": "Covert Shores",
        "source_url": "https://www.hisutton.com",
        "advantages": ["1,150 kg warhead and 3,000 km range at 850-950 km/h.", "Uses proven AI-25TL turbofan."],
        "vulnerabilities": ["6t MTOW and 12-14m span require C4 launch infrastructure."],
        "lesson": "Repurposing legacy trainer turbofans (AI-25TL) unlocks 3,000 km strategic strike mass.",
        "related": ["119-peklo-missile-drone", "122-destinus-ruta-block2", "117-zone5-rusty-dagger"]
    },
    {
        "id": "124",
        "slug": "124-geran4-jet",
        "domain": "UAV",
        "name": "Geran-4 Jet OWE",
        "token": "UAV: AM-TK-DO",
        "token_full": "UAV: Atmospheric Medium • C2 • Turbojet • Kinetic Strike • Deep Strike • Optical AI",
        "hal": "ICompositeAirframeOpticalStrikeDirector",
        "hal_def": "Controls composite jet OWE (300-400+ km/h, Telefly turbojet) with optical/AI terminal seeker.",
        "vendor": "Russian Defense Industry",
        "vendor_slug": "russian-defense-industry",
        "date": "2026-12-03",
        "source_name": "Covert Shores",
        "source_url": "https://www.hisutton.com",
        "advantages": ["300-400+ km/h speed evades slow piston/propeller C-UAS interceptors.", "Optical/AI terminal seeker."],
        "vulnerabilities": ["High thermal signature from exposed Telefly turbojet."],
        "lesson": "Adversary shift from piston to turbojet OWEs forces defender C-UAS to adopt jet interceptors.",
        "related": ["125-molniya-filin", "127-geran5-jet", "114-stellar-exploration-interceptor"]
    },
    {
        "id": "125",
        "slug": "125-molniya-filin",
        "domain": "UAV",
        "name": "Filin (NPO Molniya)",
        "token": "UAV: AM-TK-DA",
        "token_full": "UAV: Atmospheric Medium • C2 • Turbojet • Kinetic Strike • Deep Strike • Anti-Jam",
        "hal": "ILowCostCompositeTurbojetDirector",
        "hal_def": "Manages low-cost fiberglass/3D-printed jet-planer up to 800 km/h and 1,200 km range.",
        "vendor": "NPO Molniya",
        "vendor_slug": "npo-molniya",
        "date": "2026-12-03",
        "source_name": "Covert Shores",
        "source_url": "https://www.hisutton.com",
        "advantages": ["Low-cost fiberglass/3D-printed airframe (50-100 kg warhead).", "Up to 800 km/h dash speed."],
        "vulnerabilities": ["3D-printed/fiberglass airframe limits high-G evasive maneuvering."],
        "lesson": "Additive manufacturing lowers unit cost of 800 km/h jet-planers for saturation attacks.",
        "related": ["124-geran4-jet", "126-kronshtadt-banderol", "127-geran5-jet"]
    },
    {
        "id": "126",
        "slug": "126-kronshtadt-banderol",
        "domain": "UAV",
        "name": "Banderol (S8000, Kronshtadt)",
        "token": "UAV: AM-TK-DR",
        "token_full": "UAV: Atmospheric Medium • C3 • Turbojet • Kinetic Strike • Deep Strike • Relay/SATCOM",
        "hal": "IAirLaunchedModularCruiseDirector",
        "hal_def": "Executes air-launched modular cruise (~700 km/h, ~500 km range, 150 kg warhead) with relay/SATCOM.",
        "vendor": "Kronshtadt",
        "vendor_slug": "kronshtadt",
        "date": "2026-12-03",
        "source_name": "Covert Shores",
        "source_url": "https://www.hisutton.com",
        "advantages": ["Air-launched standoff release extends effective range.", "150 kg warhead with SW800Pro turbojet."],
        "vulnerabilities": ["Relay/SATCOM link susceptible to directional jamming."],
        "lesson": "Air-launched low-cost jet-planers multiply tactical aviation standoff strike capacity.",
        "related": ["125-molniya-filin", "127-geran5-jet", "128-geran5-k5k"]
    },
    {
        "id": "127",
        "slug": "127-geran5-jet",
        "domain": "UAV",
        "name": "Geran-5 Jet OWE",
        "token": "UAV: AM-TK-DA",
        "token_full": "UAV: Atmospheric Medium • C3 • Turbojet • Kinetic Strike • Deep Strike • Anti-Jam",
        "hal": "IScaledTurbojetAirframeDirector",
        "hal_def": "Controls scaled jet-powered OWE airframe for deep-strike saturation beyond propeller interception envelopes.",
        "vendor": "Russian Defense Industry",
        "vendor_slug": "russian-defense-industry",
        "date": "2026-12-03",
        "source_name": "Covert Shores",
        "source_url": "https://www.hisutton.com",
        "advantages": ["Bypasses propeller-driven C-UAS interception envelopes.", "Scaled payload and range for saturation."],
        "vulnerabilities": ["Higher cost and logistics footprint than Geran-2."],
        "lesson": "Deep-strike saturation is migrating to high-subsonic jet airframes.",
        "related": ["124-geran4-jet", "128-geran5-k5k", "125-molniya-filin"]
    },
    {
        "id": "128",
        "slug": "128-geran5-k5k",
        "domain": "UAV",
        "name": "Geran-5 K5-K",
        "token": "UAV: AM-TK-DA",
        "token_full": "UAV: Atmospheric Medium • C2 • Turbojet TRD-200 • Kinetic Strike • Deep Strike • Anti-Jam",
        "hal": "IHighAltitudeSprintStrikeDirector",
        "hal_def": "Manages shortened Geran-5 (~4m, TRD-200, 450-1,000 km/h, 6 km ceiling) with 90 kg thermobaric warhead.",
        "vendor": "Russian Defense Industry",
        "vendor_slug": "russian-defense-industry",
        "date": "2026-12-03",
        "source_name": "Covert Shores",
        "source_url": "https://www.hisutton.com",
        "advantages": ["450-1,000 km/h sprint speed and 6 km ceiling.", "90 kg thermobaric warhead."],
        "vulnerabilities": ["Shortened airframe reduces fuel volume and range."],
        "lesson": "High-altitude 1,000 km/h sprint profiles force defenders to expend expensive SAMs.",
        "related": ["127-geran5-jet", "124-geran4-jet", "126-kronshtadt-banderol"]
    },
    {
        "id": "129",
        "slug": "129-kbp-gryf-mothership",
        "domain": "UAV",
        "name": "KBP International GRYF (C-UAS Mothership)",
        "token": "UAV: AM-PC-PR",
        "token_full": "UAV: Atmospheric Medium • C2 • Piston Pusher • Carrier • Patrol/C-UAS • Redundant RF",
        "hal": "IParasiteInterceptorReleaseDirector",
        "hal_def": "Decouples 12h piston loiter (150 km/h, 500 km range) from high-C terminal interceptor sprint across 4 hardpoints.",
        "vendor": "KBP International",
        "vendor_slug": "kbp-international",
        "date": "2026-12-04",
        "source_name": "Future Forces Forum",
        "source_url": "https://lnkd.in/p/eu93yyCh",
        "advantages": ["12h piston endurance carrying 50 kg across 4 hardpoints (Odin interceptors).", "Decouples persistent loiter from high-C terminal sprint (UWE Law 3)."],
        "vulnerabilities": ["150 km/h carrier speed vulnerable if enemy fighters enter patrol zone."],
        "lesson": "Airborne motherships solve the battery endurance bottleneck of C-UAS interceptors.",
        "related": ["19-petrel-aero-sky", "114-stellar-exploration-interceptor", "109-rannon-40mm-cuas"]
    },
    {
        "id": "130",
        "slug": "130-nuaa-hkust-a2a-uav",
        "domain": "UAV",
        "name": "NUAA & HKUST A2A-UAV Multimodal Platform",
        "token": "UAV: AM-PS-PR",
        "token_full": "UAV: Atmospheric Medium • C2 • Piston/Hybrid • Sensor Fusion • Patrol • Redundant Mesh",
        "hal": "IHardwareTriggerTimeSyncGovernor",
        "hal_def": "Enforces PPS-synced FP4 ROI/STFT onboard triage and elastic compute offload down 300 km mesh to ground nodes.",
        "vendor": "NUAA & HKUST",
        "vendor_slug": "nuaa-hkust",
        "date": "2026-12-05",
        "source_name": "arXiv:2611.21311v1",
        "source_url": "https://github.com/lht-research/A2A-UAV",
        "advantages": ["5-modality A2A dataset (105,294 samples; RF IQ, 77 GHz radar, RGB/LWIR, 5.7K Pano).", "PPS hardware sync eliminates 20-60m spatial smear at combat closure speeds."],
        "vulnerabilities": ["Naive FP32 pipeline (~397 TFLOPS @ 30 fps) exceeds airborne SWaP-C without FP4 triage."],
        "lesson": "Composite airborne relay + elastic C4 compute offload solves multimodal A2A sensor SWaP-C.",
        "related": ["56-delta-c4isr", "57-cuas-airspace-governance", "114-stellar-exploration-interceptor"]
    },
    {
        "id": "131",
        "slug": "131-eu-dteb-vs-dote",
        "domain": "C4",
        "name": "European Defence T&E Autonomy vs. U.S. DOT&E",
        "token": "C4: 12-BT-MC",
        "token_full": "C4: Tier 1-2 • Base Plan • Tactical • Multi-Domain • Coalition",
        "hal": "ISovereignTelemetryTapGateway",
        "hal_def": "Provides vendor-independent 6-character taxonomy and sovereign telemetry tap bridging acquisition T&E and coalition combat.",
        "vendor": "Belgian MoD / U.S. GAO-15-503",
        "vendor_slug": "belgian-mod-dote",
        "date": "2026-12-06",
        "source_name": "Tim De Zitter / GAO-15-503",
        "source_url": "https://lnkd.in/p/de4wtt-Z",
        "advantages": ["Breaks OEM black-box data lock-in via sovereign telemetry tap.", "Enables plug-and-play coalition employment without owning physical test ranges."],
        "vulnerabilities": ["Legacy European DTEB (>400 ranges) lacks wartime priority access."],
        "lesson": "Vendor-independent 6-character taxonomy bridges acquisition acceptance and coalition combat employment.",
        "related": ["56-delta-c4isr", "113-nato-sact-gnss-jammer", "132-nato-auwb-mn"]
    },
    {
        "id": "132",
        "slug": "132-nato-auwb-mn",
        "domain": "C4",
        "name": "NATO AUWB-MN Underwater Internet (Saab MANGROVE)",
        "token": "C4: 12-MT-LA",
        "token_full": "C4: Tier 1-2 • Mesh • Tactical • Littoral • Acoustic/JANUS",
        "hal": "ISubseaJanusTokenCodec",
        "hal_def": "Encodes 36-48 bit UWE 6-character tokens inside single 64-bit STANAG 4748 JANUS acoustic bursts (900 Hz-60 kHz).",
        "vendor": "Saab MANGROVE Consortium",
        "vendor_slug": "saab-mangrove",
        "date": "2026-12-06",
        "source_name": "Defence Network / NATO",
        "source_url": "https://defence-network.com/auwb-mn-nato-test-unterwasser-internet/",
        "advantages": ["12-nation NATO subsea C2 stack (Digital Ocean, FMN, STANAG 4748 JANUS, STANAG 4817).", "Compact 6-char token fits inside a single 64-bit JANUS acoustic burst."],
        "vulnerabilities": ["1,500 m/s acoustic channel bandwidth rejects chatty IP/XML schemas."],
        "lesson": "UWE 6-character tokens are natively compatible with 64-bit JANUS underwater acoustic bursts.",
        "related": ["07-ghostshark-auv", "79-nato-undersea-cui", "161-lavansari-baltic-shield"]
    },
    {
        "id": "133",
        "slug": "133-enterprise-ai-vs-uwe-c4",
        "domain": "C4",
        "name": "Enterprise AI Oversight vs. UWE C4 Battlefield Command",
        "token": "C4: 23-MC-SE",
        "token_full": "C4: Tier 2-3 • Mesh • Command • Sovereign • Edge Biometric",
        "hal": "IBiometricConsciousnessFailSafe",
        "hal_def": "Decouples 300-400 APM HOTL maneuvering from 2-3 CPM ED25519-signed lethal Approval Gates with STDFUA biometric lockout.",
        "vendor": "UWE C4 Doctrine / Matthew Coombs",
        "vendor_slug": "uwe-c4-doctrine",
        "date": "2026-12-07",
        "source_name": "LinkedIn / C4 Benchmark",
        "source_url": "https://lnkd.in/p/dMPstdZx",
        "advantages": ["Solves 3 peacetime enterprise AI blind spots under EW link blackout.", "STDFUA biometric reverse-override locks out CPM if blast trauma incapacitates commander."],
        "vulnerabilities": ["Corporate HITL/Escalation models fail when RF links are severed."],
        "lesson": "Battlefield C4 requires hardware pre-signed bounds and biometric fail-safes, not cloud escalation.",
        "related": ["58-cyber-physical-officer", "158-klyn-swarm-c4", "160-mod-a1-spectr-vs-uwe"]
    },
    {
        "id": "155",
        "slug": "155-volyn-amphibious-ugv",
        "domain": "UGV",
        "name": "Volyn Amphibious UGV (6-Month Build)",
        "token": "UGV: CL-EA-MR",
        "token_full": "UGV: C2 Van-Portable • Logistics Wheeled • Electric • Amphibious • Modular Cargo • RF Remote",
        "hal": "IAmphibiousTractionSwitch",
        "hal_def": "Shifts drivetrain torque between snow/mud tire traction and buoyant water transit for contested resupply.",
        "vendor": "Volyn Engineers",
        "vendor_slug": "volyn-engineers",
        "date": "2026-12-14",
        "source_name": "Yigal Levin / Local Case",
        "source_url": "https://t.me/yigal_levin",
        "advantages": ["Van-portable (C2) footprint with sealed boat hull.", "Low-signature electric drivetrain traversing snow, mud, and water obstacles."],
        "vulnerabilities": ["Operator LOS RF link requires relay support in riverine valleys."],
        "lesson": "Rapid 6-month frontline engineering delivers amphibious C2 logistics without heavy prime-mover mass.",
        "related": ["08-unex-artillery", "45-tencore-mat1lda", "46-nodrics-mat1lda"]
    },
    {
        "id": "156",
        "slug": "156-gur-ugv-mro-workshop",
        "domain": "UGV",
        "name": "GUR UGV Field MRO & Diagnostics Workshop",
        "token": "UGV: CL-EW-CR",
        "token_full": "UGV: C1/C2 • Logistics/Armed 4x4 • Electric • Wheeled • Combat RWS • RF Remote",
        "hal": "IBatteryHealthDiagnostics",
        "hal_def": "Standardizes 65.90V battery pack bench diagnostics, lugged-tire running gear MRO, and tactical RF tuning.",
        "vendor": "GUR UGV Workshop",
        "vendor_slug": "gur-ugv-workshop",
        "date": "2026-12-14",
        "source_name": "DroneWars / Local Case",
        "source_url": "https://sshill.github.io/UWE-concept-proof/",
        "advantages": ["Field MRO sustains combat readiness of 4x4 armed RWS and compact scout UGVs.", "Standardized 65.90V pack diagnostics prevent sudden cell-sag failures."],
        "vulnerabilities": ["Lugged-tire running gear requires frequent field servicing in mud/rubble."],
        "lesson": "UGV combat readiness is won in field MRO and battery diagnostics, not in brochures.",
        "related": ["17-frodo-ugv", "52-rovertech-zmiy", "155-volyn-amphibious-ugv"]
    },
    {
        "id": "158",
        "slug": "158-klyn-swarm-c4",
        "domain": "UCV",
        "name": "Klyn Swarm (429th Achilles Brigade)",
        "token": "UCV: CQ-HE-SA",
        "token_full": "UCV: C1 • Quadcopter • Hybrid/Electric • Strike • Autonomous Swarm • Anti-Jam",
        "hal": "ICognitiveBifurcationGate",
        "hal_def": "Isolates 1-to-N HOTL kinematic supervision from cryptographically signed HIC lethal Approval Gates.",
        "vendor": "429th Achilles Brigade / Klyn",
        "vendor_slug": "429th-achilles-klyn",
        "date": "2026-12-14",
        "source_name": "Tim De Zitter / Local Case",
        "source_url": "https://sshill.github.io/UWE-concept-proof/",
        "advantages": ["1-to-N kinematic supervision offloads piloting workload to onboard autonomy.", "Preserves human lethal monopoly via signed Approval Gate."],
        "vulnerabilities": ["Conflating 1-to-N transit with autonomous lethality risks doctrinal ambiguity."],
        "lesson": "Swarm maturity is measured by how cleanly an architecture isolates autonomous kinematics from human accountability.",
        "related": ["58-cyber-physical-officer", "133-enterprise-ai-vs-uwe-c4", "24-lurtz-kill-zone"]
    },
    {
        "id": "159",
        "slug": "159-baltic-gnss-spoofing",
        "domain": "USV",
        "name": "Baltic GNSS Spoofing & Maritime Illusion",
        "token": "USV: SL-PA-DR",
        "token_full": "USV: Surface • C2 • Propulsion • Anti-Spoof • Defense • Redundant INS/DVL",
        "hal": "IGnssDeniedNavFusion",
        "hal_def": "Fuses INS, DVL, optical/radar horizon matching, and bathymetric dead-reckoning with IAisSpoofAnomalyFilter.",
        "vendor": "Baltic Maritime Defense",
        "vendor_slug": "baltic-maritime-defense",
        "date": "2026-12-14",
        "source_name": "Rendezvous / Local Case",
        "source_url": "https://sshill.github.io/UWE-concept-proof/",
        "advantages": ["Rejects forged GNSS coordinates, phantom convoys, and impossible position jumps.", "Cross-correlates AIS against radar and EO/IR."],
        "vulnerabilities": ["Treating GNSS as a single source of truth blinds bridge displays."],
        "lesson": "Spoofing only blinds systems that treat GNSS as a single source of truth.",
        "related": ["06-exail-usv", "29-fitburg-sentinel", "161-lavansari-baltic-shield"]
    },
    {
        "id": "160",
        "slug": "160-mod-a1-spectr-vs-uwe",
        "domain": "C4",
        "name": "MoD Ukraine A1 Centre SPECTR vs. UWE",
        "token": "C4: 23-MO-SB",
        "token_full": "C4: Tier 2-3 • Mesh • Operational • Sovereign • Battle-Tested",
        "hal": "IAirGappedOperationalCore",
        "hal_def": "Translates air-gapped staff forecasts into deterministic 6-character cross-domain fleet missions.",
        "vendor": "MoD Ukraine A1 Centre",
        "vendor_slug": "mod-ukraine-a1",
        "date": "2026-12-14",
        "source_name": "MoD A1 / Local Case",
        "source_url": "https://sshill.github.io/UWE-concept-proof/",
        "advantages": ["Sovereign offline planning without foreign cloud dependencies.", "Complements UWE execution-grade fleet OS with staff-level forecasting."],
        "vulnerabilities": ["Staff-level copilots cannot directly execute real-time HAL control loops."],
        "lesson": "SPECTR (staff forecast) and UWE (fleet execution OS) form complementary sovereign layers.",
        "related": ["56-delta-c4isr", "133-enterprise-ai-vs-uwe-c4", "158-klyn-swarm-c4"]
    },
    {
        "id": "161",
        "slug": "161-lavansari-baltic-shield",
        "domain": "UUV",
        "name": "Lavansari Island & Baltic Automated Shield",
        "token": "UUV: CD-EB-DR",
        "token_full": "UUV: Continental Shelf • C2 • Electric • Benthic Sentinel • Defense • Redundant Acoustic/RF",
        "hal": "IStraitsInterdictionShield",
        "hal_def": "Deploys distributed seabed sentinels and littoral interceptors with GNSS-denied nav and zero-leakage hardware.",
        "vendor": "Baltic Shield Consortium",
        "vendor_slug": "baltic-shield-consortium",
        "date": "2026-12-14",
        "source_name": "Vladyslav Klochkov / Local Case",
        "source_url": "https://sshill.github.io/UWE-concept-proof/",
        "advantages": ["Seals Gulf of Finland chokepoints without exposing manned warships.", "Hardware-isolated platforms yield zero intelligence leakage if captured."],
        "vulnerabilities": ["Fixed coastal radar/SIGINT on Lavansari threatens surface-only patrols."],
        "lesson": "Unmanned seabed sentinels turn contested straits into transparent, automated containment lines.",
        "related": ["29-fitburg-sentinel", "79-nato-undersea-cui", "132-nato-auwb-mn"]
    },
    {
        "id": "162",
        "slug": "162-iceye-tactical-access",
        "domain": "UOV",
        "name": "ICEYE Tactical Access (Sovereign LEO SAR)",
        "token": "UOV: LM-CA-HR",
        "token_full": "UOV: LEO • Medium • Constellation • All-Weather SAR • High-Res • Redundant Downlink",
        "hal": "ICrossDomainOrbitalCueing",
        "hal_def": "Streams sovereign EDGE-processed orbital SAR cueing directly into UAV and UGV tactical fleets.",
        "vendor": "ICEYE",
        "vendor_slug": "iceye",
        "date": "2026-12-14",
        "source_name": "ICEYE / Local Case",
        "source_url": "https://sshill.github.io/UWE-concept-proof/",
        "advantages": ["Single-pass all-weather SAR penetrates cloud cover.", "Direct UOV -> UAV -> UGV cross-domain execution cueing."],
        "vulnerabilities": ["Revisit latency requires constellation density for continuous tracking."],
        "lesson": "Orbital SAR cueing must flow directly from EDGE processors into tactical unmanned fleets.",
        "related": ["10-orbital-guardian", "31-spm-kondratyuk", "167-space-war-uov-constellations"]
    },
    {
        "id": "163",
        "slug": "163-cht7-solar-haps",
        "domain": "UAV",
        "name": "CHT-7 Stratospheric Solar HAPS (20 km / 48 m)",
        "token": "UAV: AS-EI-SR",
        "token_full": "UAV: Atmospheric Stratospheric • C4 • Electric Solar • ISR • Strategic • Redundant",
        "hal": "IStratosphericEnergyContinuity",
        "hal_def": "Orchestrates cross-domain UOV <-> UAV <-> USV/UGV handoffs to overcome nocturnal/altitude solar HAPS limits.",
        "vendor": "CHT-7 Aerospace",
        "vendor_slug": "cht7-aerospace",
        "date": "2026-12-14",
        "source_name": "DroneWars / Local Case",
        "source_url": "https://sshill.github.io/UWE-concept-proof/",
        "advantages": ["Persistent stratospheric recon at 20 km altitude with 48 m wingspan.", "Zero fuel consumption during sunlit loiter."],
        "vulnerabilities": ["Hard dependency on >10,000 m altitude and Earth sunlit side; unsuitable for direct combat."],
        "lesson": "Solar HAPS requires cross-domain UWE orchestration to deliver operational-strategic continuity.",
        "related": ["16-rq81-diana", "162-iceye-tactical-access", "167-space-war-uov-constellations"]
    },
    {
        "id": "164",
        "slug": "164-elbit-cuas-fast-reload",
        "domain": "UCV",
        "name": "Elbit C-UAS (Iron Hawk) & Fast Auto-Reload",
        "token": "UCV: HQ-TE-IR",
        "token_full": "UCV: High-Speed • Quadcopter • Turbine/Electric • Interceptor • Redundant",
        "hal": "IFastAutoReloadStation",
        "hal_def": "Executes rapid autonomous swap of batteries, ordnance, and interceptors for UGV and UAV C-UAS nodes.",
        "vendor": "Elbit Systems",
        "vendor_slug": "elbit-systems",
        "date": "2026-12-14",
        "source_name": "NexDef / Local Case",
        "source_url": "https://sshill.github.io/UWE-concept-proof/",
        "advantages": ["Fast automatic reload sustains continuous interception tempo.", "Eliminates human reload bottlenecks under saturation waves."],
        "vulnerabilities": ["Finite interceptor magazines saturate rapidly without automated reload."],
        "lesson": "Counter-swarm endurance depends on autonomous fast-reload stations as much as interceptor kinematics.",
        "related": ["23-lpp-jwi4000", "64-elbit-hermes900", "109-rannon-40mm-cuas"]
    },
    {
        "id": "165",
        "slug": "165-iai-elta-fiber-optic",
        "domain": "UCV",
        "name": "IAI ELTA C2 Links vs. Fiber-Optic Primary",
        "token": "UCV: LQ-HE-AF",
        "token_full": "UCV: Low-Alt • Quadcopter • Hybrid/Electric • Strike • Anti-Jam • Fiber-Optic",
        "hal": "IFiberOpticSpoolManager",
        "hal_def": "Enforces fiber-optic tether as primary real-time link with LOS/SATCOM/5G relegated to secondary fallback.",
        "vendor": "IAI ELTA",
        "vendor_slug": "iai-elta",
        "date": "2026-12-14",
        "source_name": "IsraelMilitaryC / Local Case",
        "source_url": "https://sshill.github.io/UWE-concept-proof/",
        "advantages": ["Zero RF signature and total EW immunity via fiber-optic tether.", "Maintains real-time controllability inside dense jamming domes."],
        "vulnerabilities": ["RF links (LOS, SATCOM, 5G) fail as primary links under dense frontline EW."],
        "lesson": "Under dense EW, fiber-optic tethers must be primary while RF links serve only as secondary.",
        "related": ["21-tactical-ucv-spectrum", "14-knds-centurio", "158-klyn-swarm-c4"]
    },
    {
        "id": "166",
        "slug": "166-hanwha-containerized-law2",
        "domain": "USV",
        "name": "Hanwha Containerized K239 & H38 USV (LAW-2)",
        "token": "USV: PM-DE-AR",
        "token_full": "USV: Planing/Modular • Medium • Diesel-Electric • Strike • Autonomous • Redundant",
        "hal": "IContainerizedPayloadBay",
        "hal_def": "Standardizes invariant C3/C4 ISO payload modules (K239 Chunmoo, CVLS-I/II) decoupled from carrier hulls.",
        "vendor": "Hanwha Aerospace",
        "vendor_slug": "hanwha-aerospace",
        "date": "2026-12-14",
        "source_name": "Mason / Local Case",
        "source_url": "https://sshill.github.io/UWE-concept-proof/",
        "advantages": ["Validates Law 2 (Hierarchical Containerization C0-C4) on Hanwha H38 USV.", "Decouples launcher lethality from carrier platform."],
        "vulnerabilities": ["C3/C4 ISO modules require deck-load and blast-deflection engineering."],
        "lesson": "Invariant C3/C4 containerized payload bays turn standard hulls into multi-role strike platforms.",
        "related": ["35-hopaero-rook", "107-aquadrone-cargo-whale", "108-saildrone-surveyor-sd3001"]
    },
    {
        "id": "167",
        "slug": "167-space-war-uov-constellations",
        "domain": "UOV",
        "name": "Space War Escalation & UOV Distributed Constellations",
        "token": "UOV: LM-CA-HR",
        "token_full": "UOV: LEO • Medium • Constellation • Autonomous • High-Resilience • Redundant Mesh",
        "hal": "IOrbitalManeuverDeltaVController",
        "hal_def": "Combines <100 ms Kessler evasion, hardware-isolated attribution telemetry, and GNSS-denied DDIL lower-domain fallback.",
        "vendor": "NewSpaceEconomy / UOV",
        "vendor_slug": "newspace-economy-uov",
        "date": "2026-12-14",
        "source_name": "NewSpaceEconomy / Local Case",
        "source_url": "https://sshill.github.io/UWE-concept-proof/",
        "advantages": ["Eliminates single-point-of-failure fragility of monolithic satellites.", "Separates internal faults from external kinetic/EW interference."],
        "vulnerabilities": ["Monolithic strategic satellites trigger escalatory panic upon node loss."],
        "lesson": "Orbital deterrence starts with distributed LEO meshes and GNSS-denied DDIL fallback.",
"related": ["10-orbital-guardian", "31-spm-kondratyuk", "162-iceye-tactical-access"]
    },
    {
        "id": "170",
        "slug": "170-usaf-mma-mosa",
        "domain": "UAV",
        "name": "USAF MMA (Modular Multi-Payload Attritable)",
        "token": "UAV: MH-TM-MR",
        "token_full": "UAV: Medium/High-Alt • Heavy C3 (1,270 kg) • Turboprop • MOSA Multi-Payload • Massed Attritable • RF/SATCOM Mesh",
        "hal": "IMosaPayloadBus",
        "hal_def": "Separates an invariant ~$10M airframe from 1,270 kg mission kits, enabling IAttritableFleet to absorb attrition.",
        "vendor": "USAF / MOSA Industry",
        "vendor_slug": "usaf-mma",
        "date": "2026-12-21",
        "source_name": "KJ Choo / USAF MMA",
        "source_url": "https://sshill.github.io/UWE-concept-proof/",
        "advantages": ["500 units by 2032 at ~$10M replacing bespoke silver-bullets.", "MOSA open-bus bay for rapid sensor/weapon hot-swapping."],
        "vulnerabilities": ["Requires contested-environment resilient SATCOM/RF mesh."],
        "lesson": "Losing ~25% of MQ-9 fleet proved supremacy belongs to standardized, MOSA-modular, mass-producible carriers.",
        "related": ["100-ga-mq9a-reaper", "63-ga-mq9b-skyguardian", "60-airbus-eurodrone"]
    },
    {
        "id": "171",
        "slug": "171-textron-tsunami-usv",
        "domain": "USV",
        "name": "Textron & Brunswick TSUNAMI USV",
        "token": "USV: LB-GM-DR",
        "token_full": "USV: Littoral • Boat C2 (24-28 ft) • Gasoline ICE • Modular Multi-Payload • Distributed Patrol • RF/SATCOM",
        "hal": "IMaritimeHull",
        "hal_def": "Bounds planing kinematics within Sea State 4 limits while ICusvAutonomy abstracts modular MDA and fuel payloads.",
        "vendor": "Textron Systems & Brunswick",
        "vendor_slug": "textron-brunswick",
        "date": "2026-12-21",
        "source_name": "Naval Today",
        "source_url": "https://sshill.github.io/UWE-concept-proof/",
        "advantages": ["600-1,000+ NM range with 453.6 kg payload on high-volume commercial hulls.", "Decoupled CUSV autonomy stack."],
        "vulnerabilities": ["Planing hull kinematics bounded by Sea State 4."],
        "lesson": "Pairing high-volume commercial boat hulls with a decoupled CUSV autonomy stack delivers scalable naval mass.",
        "related": ["06-exail-usv", "107-aquadrone-cargo-whale", "166-hanwha-containerized-law2"]
    },
    {
        "id": "172",
        "slug": "172-korean-air-xmap-bms",
        "domain": "UAV",
        "name": "Korean Air X-Map BMS & Modular Stealth Airframe",
        "token": "UAV: SH-JM-OR",
        "token_full": "UAV: Stealth • Heavy Tactical • Jet/Turbine • Modular Nosecone • OWM/Decoy • RF/Mesh C2",
        "hal": "IBattleManagement",
        "hal_def": "Orchestrates multi-platform missions via X-Map BMS while IModularNosecone hot-swaps IR EMITTER and WARHEAD roles.",
        "vendor": "Korean Air",
        "vendor_slug": "korean-air",
        "date": "2026-12-21",
        "source_name": "Janes / K-DEX",
        "source_url": "https://sshill.github.io/UWE-concept-proof/",
        "advantages": ["Hot-swappable nosecones (WARHEAD vs IR EMITTER decoy/EW) on one invariant hull.", "Unified X-Map BMS coordination."],
        "vulnerabilities": ["High-subsonic turbine penetration requires tight thermal/RCS management."],
        "lesson": "One invariant low-observable chassis can execute both decoy and kinetic strike via modular payload abstraction.",
        "related": ["111-kai-aap150", "80-baykar-kizilelma", "61-bae-taranis"]
    },
    {
        "id": "173",
        "slug": "173-quantum-systems-vector-ai",
        "domain": "UAV",
        "name": "Quantum Systems Vector AI vs. Reliant",
        "token": "UAV: VL-ET-IR",
        "token_full": "UAV: Visual/Low-Alt • Light C1 • Electric • Tactical ISR • Individual/Squad • RF/Mesh",
        "hal": "IVtolTransitionDrive",
        "hal_def": "Crossfades Lift+Cruise VTOL while IMosaicUxs assigns echelon (BORDER_GUARD vs BATTALION_ISR).",
        "vendor": "Quantum Systems (Vector AI)",
        "vendor_slug": "quantum-systems-vector",
        "date": "2026-12-21",
        "source_name": "Dylan Malyasov",
        "source_url": "https://sshill.github.io/UWE-concept-proof/",
        "advantages": ["Man-portable C1 Lift+Cruise VTOL ideal for border guard and perimeter security.", "MOSAIC UXS software autonomy."],
        "vulnerabilities": ["Pure battery propulsion limits endurance vs Reliant for high-intensity attrition warfare."],
        "lesson": "Vector AI fits border guard; high-intensity attrition warfare requires Reliant at the battalion level.",
        "related": ["87-quantum-systems-reliant", "38-preneu-tactical", "41-chaklun-uav"]
    },
    {
        "id": "174",
        "slug": "174-efix-aviation-efix300",
        "domain": "UCV",
        "name": "Efix Aviation EFIX300 Hybrid-Electric Rotorcraft",
        "token": "UCV: TH-HM-LR",
        "token_full": "UCV: Tactical • Heavy C3 (136 kg) • Hybrid-Electric • Multi-Payload • Logistics/Maritime • RF/SATCOM",
        "hal": "IAutorotationController",
        "hal_def": "Balances generator output against 90-knot cruise and 50-knot wind loads with full autorotation energy recovery.",
        "vendor": "Efix Aviation",
        "vendor_slug": "efix-aviation",
        "date": "2026-12-21",
        "source_name": "IsraelMilitaryC",
        "source_url": "https://sshill.github.io/UWE-concept-proof/",
        "advantages": ["136 kg payload over 500 km range and up to 15 hours endurance.", "Full autorotation safety."],
        "vulnerabilities": ["Heavy rotary-wing acoustic signature."],
        "lesson": "Hybrid-electric propulsion in heavy UCVs breaks the battery-only endurance ceiling.",
        "related": ["09-capstone-coaxial", "15-tekever-ar6", "36-avidrone-tandem"]
    },
    {
        "id": "175",
        "slug": "175-armada-cognitive-ew-c4",
        "domain": "C4",
        "name": "Cognitive EW & Controlled Adaptation (UWE C4)",
        "token": "C4: 23-CA-SM",
        "token_full": "C4: Tier 2-3 • Controlled Adaptation • Sovereign Mesh (EW-CA-SM)",
        "hal": "ICognitiveEw",
        "hal_def": "Executes closed-loop ESM -> real-time ECM synthesis -> BDA while IRoeGuardrail enforces spectrum limits.",
        "vendor": "Armada International / Thomas Withington",
        "vendor_slug": "armada-cew",
        "date": "2026-12-21",
        "source_name": "Armada International",
        "source_url": "https://sshill.github.io/UWE-concept-proof/",
        "advantages": ["Shifts from static threat libraries to DRFM/SDR and ML-driven adaptation.", "Encodes doctrine and ROEs as software guardrails."],
        "vulnerabilities": ["Data poisoning and SIGINT data atrophy without sovereign tactical mesh."],
        "lesson": "UWE C4 unifies EW, comms, and platform physics under one 6-character token with software ROE guardrails.",
        "related": ["113-nato-sact-gnss-jammer", "133-enterprise-ai-vs-uwe-c4", "160-mod-a1-spectr-vs-uwe"]
    },
    {
        "id": "176",
        "slug": "176-iran-uav-echelon-gaps",
        "domain": "UAV",
        "name": "Iranian UAV Inventory & Echelon Gaps",
        "token": "UAV: VL-PO-IN",
        "token_full": "UAV: Visual/Tactical • Expendable • Piston/Jet • OWM Only • Isolated Launch • No Mesh",
        "hal": "IOwmSalvoScheduler",
        "hal_def": "Schedules mixed-speed OWM salvoes (Shahed-101/136, Hadid-110) with GAP: NO_ISR_RELAY / NO_C4_MESH.",
        "vendor": "Eran Salmon / OSINT",
        "vendor_slug": "iran-uav-echelon",
        "date": "2026-12-21",
        "source_name": "Eran Salmon",
        "source_url": "https://sshill.github.io/UWE-concept-proof/",
        "advantages": ["Mixed-speed salvo saturation across piston and jet OWM tiers."],
        "vulnerabilities": ["Zero ISR/relay echelons, only 3 GCS for 181+ UAVs, and no reusable carrier-parasite platforms."],
        "lesson": "Mixed-speed salvo saturation is not network-centric warfare without ISR relays and sovereign C4 mesh.",
        "related": ["124-geran4-jet", "127-geran5-jet", "129-kbp-gryf-mothership"]
    }
]

VENDORS_EXTENDED_DATA = [
    {
        "slug": "neuronautics",
        "name": "Neuronautics AI & Ukrainian Aeroacoustic Cluster",
        "origin": "Ukraine",
        "type": "Frontline Cluster",
        "platforms": [
            "Neuronautics AI Toroidal Propeller"
        ],
        "focus": "Toroidal aeroacoustic rotors, acoustic stealth, ultrathin elastica airfoils."
    },
    {
        "slug": "delta-c4isr",
        "name": "Center for Innovation and Defense Technologies (DELTA)",
        "origin": "Ukraine",
        "type": "Frontline Cluster",
        "platforms": [
            "DELTA C4ISR Platform",
            "Mission Control COP"
        ],
        "focus": "Situational awareness, Link 16 / MIP integration, sovereign combat fleet orchestration."
    },
    {
        "slug": "sipri-consortium",
        "name": "SIPRI & European Defense Architecture Consortium",
        "origin": "Sweden / EU",
        "type": "Defense Think-Tank",
        "platforms": [
            "SIPRI EUNPDC Paper 102",
            "Autonomous Interdiction Shield Architecture"
        ],
        "focus": "Asymmetric counter-drone governance, software-defined containment line, machine-readable RoE."
    },
    {
        "slug": "aero-sentinel",
        "name": "Aero Sol Tactical",
        "origin": "Israel",
        "type": "OEM",
        "platforms": [
            "Aero Sentinel G2"
        ],
        "focus": "Ultra-low acoustic quadrotors (<29 dB), tactical squad ISTAR, hot-swappable battery packs."
    },
    {
        "slug": "airbus-defence",
        "name": "Airbus Defence and Space",
        "origin": "France / Germany",
        "type": "OEM",
        "platforms": [
            "Eurodrone MALE RPAS",
            "Airbus Bird of Prey"
        ],
        "focus": "Non-ITAR European strategic RPAS, high-subsonic counter-swarm jet interceptors."
    },
    {
        "slug": "bae-systems",
        "name": "BAE Systems",
        "origin": "UK",
        "type": "OEM",
        "platforms": [
            "Taranis UCAV Demonstrator"
        ],
        "focus": "Low-observable flying wing stealth combat airframes, autonomous deep strike."
    },
    {
        "slug": "general-dynamics",
        "name": "General Dynamics Land Systems & Mission Systems",
        "origin": "USA",
        "type": "OEM",
        "platforms": [
            "MUTT 8x8 Tactical UGV",
            "Knifefish SMCM UUV"
        ],
        "focus": "Multi-utility tactical wheeled ground robotics, synthetic aperture sonar mine countermeasures."
    },
    {
        "slug": "general-atomics",
        "name": "General Atomics Aeronautical Systems",
        "origin": "USA",
        "type": "OEM",
        "platforms": [
            "MQ-9B SkyGuardian",
            "FQ-42 Vengeance",
            "MQ-9A Reaper"
        ],
        "focus": "Medium/high altitude long-endurance RPAS, Collaborative Combat Aircraft, Gambit Core."
    },
    {
        "slug": "elbit-systems",
        "name": "Elbit Systems",
        "origin": "Israel",
        "type": "OEM",
        "platforms": [
            "Hermes 900 StarLiner"
        ],
        "focus": "STANAG 4671 certified MALE, unsegregated civil airspace integration, heavy-fuel engines."
    },
    {
        "slug": "honeywell",
        "name": "Honeywell Aerospace",
        "origin": "USA",
        "type": "OEM",
        "platforms": [
            "T-Hawk MAV"
        ],
        "focus": "Micro ducted-fan backpackable VTOL, close-quarters hover-and-stare urban reconnaissance."
    },
    {
        "slug": "iai",
        "name": "Israel Aerospace Industries",
        "origin": "Israel",
        "type": "OEM",
        "platforms": [
            "Heron TP Eitan",
            "Firestorm 250"
        ],
        "focus": "Strategic heavy turboprop MALE/HALE, armed tactical multirotors."
    },
    {
        "slug": "l3harris",
        "name": "L3Harris Technologies",
        "origin": "USA",
        "type": "OEM",
        "platforms": [
            "FVR-90 Tactical UAS"
        ],
        "focus": "Hybrid Quadrotor eVTOL, heavy-fuel pusher prop, runway-independent expeditionary ISR."
    },
    {
        "slug": "northrop-grumman",
        "name": "Northrop Grumman",
        "origin": "USA",
        "type": "OEM",
        "platforms": [
            "MQ-4C Triton",
            "RQ-4 Global Hawk"
        ],
        "focus": "Maritime wide-area surveillance HALE, strategic reconnaissance, stealth flying wings."
    },
    {
        "slug": "raytheon",
        "name": "Raytheon / RTX",
        "origin": "USA",
        "type": "OEM",
        "platforms": [
            "Coyote Block 2/3 C-UAS"
        ],
        "focus": "Tube-launched jet/rocket propelled kinetic counter-drone interceptors, proximity seekers."
    },
    {
        "slug": "saab",
        "name": "Saab AB / UMS Skeldar",
        "origin": "Sweden",
        "type": "OEM",
        "platforms": [
            "Skeldar V-200"
        ],
        "focus": "Heavy-fuel maritime rotary-wing VTOL, autonomous shipboard deck operations."
    },
    {
        "slug": "bell-textron",
        "name": "Bell Textron",
        "origin": "USA",
        "type": "OEM",
        "platforms": [
            "Bell V-247 Vigilant",
            "Bell HSVTOL / SPRINT"
        ],
        "focus": "Shipboard expeditionary tiltrotors, stop-fold high-speed convertible rotorcraft."
    },
    {
        "slug": "teledyne-flir",
        "name": "Teledyne FLIR",
        "origin": "USA / Norway",
        "type": "OEM",
        "platforms": [
            "Black Hornet 4"
        ],
        "focus": "Nano-reconnaissance rotorcraft (70g), covert squad-level micro-surveillance."
    },
    {
        "slug": "echoblue",
        "name": "EchoBlue Systems",
        "origin": "USA",
        "type": "OEM",
        "platforms": [
            "Heavy-Lift Tactical Cargo Octocopter"
        ],
        "focus": "Heavy-payload coaxial multirotor forward logistics, high-voltage battery architecture."
    },
    {
        "slug": "bonv-aero",
        "name": "BonV Aero",
        "origin": "India",
        "type": "OEM",
        "platforms": [
            "AirOrca Mountain Heavy-Lift eVTOL"
        ],
        "focus": "High-altitude mountain logistics eVTOL, thin air Figure of Merit optimization."
    },
    {
        "slug": "aerovironment",
        "name": "AeroVironment",
        "origin": "USA",
        "type": "OEM",
        "platforms": [
            "Puma 3 AE Tactical UAS"
        ],
        "focus": "Man-portable hand-launched tactical UAS, maritime all-environment recovery."
    },
    {
        "slug": "sidec-briefing",
        "name": "SIDEC Strategic Briefing & 3rd Army Corps",
        "origin": "Ukraine",
        "type": "Frontline Cluster",
        "platforms": [
            "Operation Vivaldi Lyman Counter-Offensive"
        ],
        "focus": "Combined arms autonomous offensive doctrine, pilot hunting, multi-tier air superiority."
    },
    {
        "slug": "sig-sauer-iai",
        "name": "SIG Sauer & IAI Task Group",
        "origin": "USA / Israel",
        "type": "OEM",
        "platforms": [
            "Firestorm 250 Armed Multirotor"
        ],
        "focus": "Recoil-stabilized airborne remote weapon stations, 6.8x51mm machine gun aerial integration."
    },
    {
        "slug": "nato-cui-consortium",
        "name": "NATO Undersea Warfare & CUI Task Force",
        "origin": "International",
        "type": "Strategic Source",
        "platforms": [
            "NATO CUI Architecture",
            "Benthic Seabed Infrastructure Defense"
        ],
        "focus": "Subsea critical infrastructure protection, seabed sensing nodes, heterogeneous acoustic triad."
    },
    {
        "slug": "baykar",
        "name": "Baykar Technologies",
        "origin": "Turkey",
        "type": "OEM",
        "platforms": [
            "Bayraktar Kızılelma",
            "Bayraktar TB2",
            "Bayraktar Akinci"
        ],
        "focus": "Unmanned supersonic fighter jets, armed MALE/HALE strike platforms."
    },
    {
        "slug": "shield-ai",
        "name": "Shield AI",
        "origin": "USA",
        "type": "OEM",
        "platforms": [
            "X-BAT Tailsitter Fighter",
            "Hivemind AI Pilot"
        ],
        "focus": "Runway-independent jet tailsitters, mobile TEL recovery cradles, autonomous edge dogfighting."
    },
    {
        "slug": "thor-rotorwing",
        "name": "THOR Aerospace & Transformable Flight Lab",
        "origin": "International",
        "type": "Research Source",
        "platforms": [
            "Transformable Rotor-Wing / Stop-Rotor VTOL"
        ],
        "focus": "Wide-blade stop-rotor convertible airframes, retreating airfoil stall mitigation."
    },
    {
        "slug": "fusion-flight",
        "name": "FusionFlight",
        "origin": "USA",
        "type": "OEM",
        "platforms": [
            "JetQuad AB5 Micro-Turbine Drone"
        ],
        "focus": "Micro-turbine high-speed sprint VTOL, thrust-vectored dash logistics."
    },
    {
        "slug": "orb-aerospace",
        "name": "Orb Aerospace",
        "origin": "USA",
        "type": "OEM",
        "platforms": [
            "Nomad Box-Wing eVTOL"
        ],
        "focus": "Closed PrandtlPlane box-wing aerodynamics, high structural rigidity austere logistics."
    },
    {
        "slug": "menzi-muck",
        "name": "Menzi Muck & Iron Mantis Robotics",
        "origin": "Switzerland",
        "type": "OEM",
        "platforms": [
            "Heavy Walking Spider Excavator (Schreitbagger)"
        ],
        "focus": "Multi-legged articulated hydraulic walking chassis, extreme alpine slope engineering."
    },
    {
        "slug": "quantum-systems",
        "name": "Quantum-Systems",
        "origin": "Germany",
        "type": "OEM",
        "platforms": [
            "Reliant Armed Strike eVTOL",
            "Vector UAS"
        ],
        "focus": "Modular recon-to-bomber eVTOL conversion, wing-mounted precision munition release."
    },
    {
        "slug": "xdown-robotics",
        "name": "XDOWN Technologies",
        "origin": "USA",
        "type": "OEM",
        "platforms": [
            "XDOWN STUD Kinetic Strike Interceptor"
        ],
        "focus": "Tube/throw-launched high-speed sprint strike drones, C1 backpack mass logistics."
    },
    {
        "slug": "howe-howe",
        "name": "Howe & Howe Technologies (Textron)",
        "origin": "USA",
        "type": "OEM",
        "platforms": [
            "Scorpion RS2 Combat UGV"
        ],
        "focus": "Ultra-low ground pressure tracked combat robots, high-recoil .50 cal RCWS."
    },
    {
        "slug": "splash-industries",
        "name": "Splash Industries",
        "origin": "USA",
        "type": "OEM",
        "platforms": [
            "Typhoon High-Speed USV"
        ],
        "focus": "High-speed waterjet USVs, autonomous underway well-deck docking and resupply."
    },
    {
        "slug": "defense-acquisition-cluster",
        "name": "Defense Acquisition & Strategic Markets Analysis",
        "origin": "International",
        "type": "Defense Think-Tank",
        "platforms": [
            "NATO Drone Warfare Landscape",
            "A Tale of Two Markets Analysis"
        ],
        "focus": "Total cost of attrition, hardware abstraction acquisition models, Valley of Death elimination."
    },
    {
        "slug": "syber-monday",
        "name": "Syber Monday Robotics",
        "origin": "International",
        "type": "Research Source",
        "platforms": [
            "Experimental Single-Wheel Gyro UGV"
        ],
        "focus": "Single-wheel self-balancing rolling kinematics, quadruped inertia tax elimination."
    },
    {
        "slug": "darkhive",
        "name": "Darkhive Inc.",
        "origin": "USA",
        "type": "OEM",
        "platforms": [
            "Obelisk MK1 Autonomous Tactical Copter"
        ],
        "focus": "Compact folding tactical sUAS, edge-voice ATAK C2, GNSS-denied VIO dead-reckoning."
    },
    {
        "slug": "skyways",
        "name": "Skyways Unmanned",
        "origin": "USA",
        "type": "OEM",
        "platforms": [
            "Skyways Cargo UAV V3 / Skyreach"
        ],
        "focus": "Heavy-fuel hybrid Lift+Cruise cargo VTOL, autonomous shipboard deck recovery."
    },
    {
        "slug": "tai",
        "name": "Turkish Aerospace Industries (TUSAŞ)",
        "origin": "Turkey",
        "type": "OEM",
        "platforms": [
            "TAI Anka MALE UAS"
        ],
        "focus": "Turbodiesel long-endurance theater reconnaissance and strike UAS."
    },
    {
        "slug": "chinese-aviation-cluster",
        "name": "AVIC & CASC Consortium",
        "origin": "China",
        "type": "OEM",
        "platforms": [
            "Wing Loong II",
            "CH-5 Rainbow"
        ],
        "focus": "Heavy-fuel ultra-endurance strike MALE platforms."
    },
    {
        "slug": "shenzhen-uav3",
        "name": "Shenzhen Number Three (uav3.com)",
        "origin": "China",
        "type": "OEM",
        "platforms": [
            "Shenzhen Number Three Folding Multirotor Suite"
        ],
        "focus": "Compact folding-arm multirotor kinematics, rapid canister trench deployment."
    },
    {
        "slug": "aquadrone",
        "name": "Aquadrone Marine Systems",
        "origin": "International",
        "type": "OEM",
        "platforms": [
            "Cargo Whale 700 Amphibious Carrier USV"
        ],
        "focus": "Shallow-draft landing craft carrier USVs, unpaved riverbank beaching."
    },
    {
        "slug": "saildrone",
        "name": "Saildrone Inc.",
        "origin": "USA",
        "type": "OEM",
        "platforms": [
            "Saildrone Surveyor SD-3001 Armed USV"
        ],
        "focus": "Wave-piercing wingsail persistent ocean loiter, off-board missile targeting."
    },
    {
        "slug": "rannon-cuas",
        "name": "Rannon Technologies & ARTEX",
        "origin": "Belgium",
        "type": "OEM",
        "platforms": [
            "Rannon 40mm C-UAS Mini-Rocket"
        ],
        "focus": "Low-cost micro-rocket counter-drone interceptors, edge-AI terminal homing."
    },
    {
        "slug": "stark-helsing",
        "name": "STARK Defense & Helsing AI",
        "origin": "Germany",
        "type": "OEM",
        "platforms": [
            "STARK OWE-V VIRTUS",
            "Helsing HX-2 Loitering Munitions"
        ],
        "focus": "Tandem cruciform X-wing loitering strike munitions, edge-AI visual tracking under EW."
    },
    {
        "slug": "kai",
        "name": "Korea Aerospace Industries",
        "origin": "South Korea",
        "type": "OEM",
        "platforms": [
            "KAI AAP-150 MUM-T Loyal Wingman"
        ],
"focus": "Compact jet-powered manned-unmanned teaming loyal wingman, fighter pylon carriage."
    },
    {"slug": "rheinmetall", "name": "Rheinmetall", "origin": "Germany", "type": "OEM", "platforms": ["Rheinmetall FV-250"], "focus": "Deep-strike OWEs and containerized artillery payload integration."},
    {"slug": "nato-hq-sact", "name": "NATO HQ SACT Cyberspace Branch", "origin": "NATO", "type": "Military Trial Center", "platforms": ["Portable GNSS Jammer Kits"], "focus": "Carrier-agnostic C4 EW denial nodes."},
    {"slug": "stellar-exploration", "name": "Stellar Exploration", "origin": "USA", "type": "OEM", "platforms": ["Stellar C-UAS Interceptor"], "focus": "Cooperative ISR-cued jet/electric C-UAS interceptors."},
    {"slug": "modini", "name": "Modini", "origin": "UK", "type": "OEM", "platforms": ["Dart 250"], "focus": "Terrain-following jet OWEs with passive ARM seekers."},
    {"slug": "ukrainian-defense-cluster", "name": "Ukrainian Defense Cluster", "origin": "Ukraine", "type": "Frontline Cluster", "platforms": ["Nyan Micro-Turbojet OWE"], "focus": "Attritable C1 micro-turbojet deep-strike airframes."},
    {"slug": "zone-5-technologies", "name": "Zone 5 Technologies", "origin": "USA", "type": "OEM", "platforms": ["Rusty Dagger (AGM-188A)"], "focus": "Low-cost subsonic EW-resilient 500-lb effectors."},
    {"slug": "ukrjet", "name": "UkrJet", "origin": "Ukraine", "type": "OEM", "platforms": ["UJ-08 Skyline 300"], "focus": "High-subsonic forward-swept wing jet OWEs."},
    {"slug": "ukrainian-defense-industry", "name": "Ukrainian Defense Industry", "origin": "Ukraine", "type": "OEM", "platforms": ["Peklo Missile-Drone"], "focus": "Domestic booster-launched turbojet missile-drones."},
    {"slug": "bavovna-ai", "name": "Bavovna.AI", "origin": "Ukraine", "type": "OEM", "platforms": ["Bars"], "focus": "Modular jet UAVs with AI optical terminal tracking."},
    {"slug": "destinus", "name": "Destinus", "origin": "Europe", "type": "OEM", "platforms": ["Ruta Block 1", "Ruta Block 2"], "focus": "RATO-launched TERCOM + EO/IR turbojet strike gliders."},
    {"slug": "fire-point", "name": "Fire Point", "origin": "Ukraine", "type": "OEM", "platforms": ["FP-5 Flamingo"], "focus": "6t strategic turbofan jet-planers (3,000 km)."},
    {"slug": "russian-defense-industry", "name": "Russian Defense Industry", "origin": "Russia", "type": "Strategic Source", "platforms": ["Geran-4", "Geran-5", "Geran-5 K5-K"], "focus": "Adversary turbojet OWE saturation airframes."},
    {"slug": "npo-molniya", "name": "NPO Molniya", "origin": "Russia", "type": "Strategic Source", "platforms": ["Filin"], "focus": "Low-cost fiberglass/3D-printed jet-planers."},
    {"slug": "kronshtadt", "name": "Kronshtadt", "origin": "Russia", "type": "Strategic Source", "platforms": ["Banderol (S8000)"], "focus": "Air-launched modular jet-planers."},
    {"slug": "kbp-international", "name": "KBP International", "origin": "Czechia", "type": "OEM", "platforms": ["GRYF C-UAS Mothership"], "focus": "12h piston airborne motherships for C-UAS interceptors."},
    {"slug": "nuaa-hkust", "name": "NUAA & HKUST", "origin": "China / HK", "type": "Research Source", "platforms": ["A2A-UAV Multimodal Platform"], "focus": "5-modality A2A sensing and PPS-synced compute."},
    {"slug": "belgian-mod-dote", "name": "Belgian MoD / U.S. GAO-15-503", "origin": "Belgium / USA", "type": "Defense Think-Tank", "platforms": ["European T&E vs DOT&E"], "focus": "Sovereign telemetry taps and coalition T&E taxonomy."},
    {"slug": "saab-mangrove", "name": "Saab MANGROVE Consortium", "origin": "NATO / Sweden", "type": "OEM", "platforms": ["NATO AUWB-MN"], "focus": "JANUS 64-bit subsea acoustic C2 networks."},
    {"slug": "uwe-c4-doctrine", "name": "UWE C4 Doctrine", "origin": "Ukraine", "type": "Strategic Architect", "platforms": ["Enterprise AI vs UWE C4"], "focus": "Cognitive bifurcation and biometric fail-safes."},
    {"slug": "volyn-engineers", "name": "Volyn Engineers", "origin": "Ukraine", "type": "Frontline Cluster", "platforms": ["Volyn Amphibious UGV"], "focus": "Van-portable electric amphibious logistics UGVs."},
    {"slug": "gur-ugv-workshop", "name": "GUR UGV Workshop", "origin": "Ukraine", "type": "Defense Force Source", "platforms": ["GUR Field MRO Workshop"], "focus": "65.90V pack diagnostics and 4x4 UGV field sustainment."},
    {"slug": "429th-achilles-klyn", "name": "429th Achilles Brigade / Klyn", "origin": "Ukraine", "type": "Defense Force Source", "platforms": ["Klyn Swarm"], "focus": "1-to-N kinematic swarm supervision with HIC lethal gate."},
    {"slug": "baltic-maritime-defense", "name": "Baltic Maritime Defense", "origin": "Baltic", "type": "Strategic Source", "platforms": ["Baltic GNSS Spoofing"], "focus": "GNSS-denied INS/DVL fusion and AIS spoof filtering."},
    {"slug": "mod-ukraine-a1", "name": "MoD Ukraine A1 Centre", "origin": "Ukraine", "type": "Defense Force Source", "platforms": ["SPECTR vs UWE"], "focus": "Air-gapped military planning and fleet execution."},
    {"slug": "baltic-shield-consortium", "name": "Baltic Shield Consortium", "origin": "Baltic", "type": "Strategic Source", "platforms": ["Lavansari Baltic Shield"], "focus": "Automated seabed sentinels and littoral chokepoints."},
    {"slug": "iceye", "name": "ICEYE", "origin": "Finland", "type": "OEM", "platforms": ["ICEYE Tactical Access"], "focus": "Single-pass sovereign LEO SAR orbital cueing."},
    {"slug": "cht7-aerospace", "name": "CHT-7 Aerospace", "origin": "International", "type": "OEM", "platforms": ["CHT-7 Solar HAPS"], "focus": "Stratospheric 20 km solar HAPS platforms."},
    {"slug": "iai-elta", "name": "IAI ELTA", "origin": "Israel", "type": "OEM", "platforms": ["IAI ELTA C2 Links"], "focus": "EW-resilient C2 and fiber-optic primary links."},
    {"slug": "hanwha-aerospace", "name": "Hanwha Aerospace", "origin": "South Korea", "type": "OEM", "platforms": ["K239 Chunmoo / H38 USV"], "focus": "Containerized C3/C4 ISO payload modules."},
{"slug": "newspace-economy-uov", "name": "NewSpaceEconomy / UOV", "origin": "International", "type": "Research Source", "platforms": ["UOV Distributed Constellations"], "focus": "Distributed LEO meshes and Kessler evasion."},
    {"slug": "usaf-mma", "name": "USAF / MOSA Industry", "origin": "USA", "type": "Defense Force Source", "platforms": ["USAF MMA"], "focus": "MOSA open-bus modular multi-payload attritable UAVs."},
    {"slug": "textron-brunswick", "name": "Textron Systems & Brunswick", "origin": "USA", "type": "OEM", "platforms": ["TSUNAMI USV"], "focus": "Commercial hull CUSV autonomy for littoral mass."},
    {"slug": "korean-air", "name": "Korean Air", "origin": "South Korea", "type": "OEM", "platforms": ["X-Map BMS Stealth Airframe"], "focus": "Modular nosecone stealth UAVs and X-Map BMS."},
    {"slug": "quantum-systems-vector", "name": "Quantum Systems (Vector AI)", "origin": "Germany", "type": "OEM", "platforms": ["Vector AI"], "focus": "Man-portable C1 Lift+Cruise VTOL for border security."},
    {"slug": "efix-aviation", "name": "Efix Aviation", "origin": "Israel", "type": "OEM", "platforms": ["EFIX300"], "focus": "Hybrid-electric heavy rotary-wing UCVs with autorotation."},
    {"slug": "armada-cew", "name": "Armada International / Thomas Withington", "origin": "International", "type": "Research Source", "platforms": ["Cognitive EW C4"], "focus": "Controlled Adaptation and software ROE guardrails."},
    {"slug": "iran-uav-echelon", "name": "Eran Salmon / OSINT", "origin": "International", "type": "Strategic Source", "platforms": ["Iranian UAV Echelon"], "focus": "OSINT analysis of mixed-speed OWM salvo gaps."}
]
