🏷️ CLASSIFICATION UNDER UWE STANDARD (Unmanned Warfare Engine):
USV: LB-GM-DR

• L (Littoral / Coastal Horizon) — littoral maritime echelon (Sea State 4 survivability, 600–1,000+ NM range).
• B (Boat Container C2) — high-volume 24–28 ft commercial hull (Brunswick), 1,000 lb (453.6 kg) payload.
• G (Gasoline ICE) — gasoline marine propulsion for streamlined field logistics.
• M (Modular Multi-Payload) — open systems bus supporting USCG MDA sensors or US Army autonomous fuel distribution.
• D (Distributed Patrol) — distributed maritime domain awareness and contested logistics.
• R (RF / SATCOM) — maritime C2 and CUSV telemetry link.

⚡ HAL CONTRACT (Hardware Abstraction Layer):
IMaritimeHull::SeaState4Envelope -> ICusvAutonomy::OpenPayloadBus

TSUNAMI enforces a commercial-hull autonomy contract: `IMaritimeHull` bounds planing kinematics within Sea State 4 limits, while `ICusvAutonomy` abstracts modular MDA sensors and contested fuel-logistics payloads over an open bus.

🟢 ENGINEERING VERDICT:
The Textron + Brunswick partnership validates UWE's Law of Hierarchical Containerization: pairing high-volume commercial boat hulls with a decoupled CUSV autonomy stack delivers scalable, attritable naval mass.
