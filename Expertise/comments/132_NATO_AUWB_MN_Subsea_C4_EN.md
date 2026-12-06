🏷️ UWE SUBSEA GATEWAY TOPONOMY (NATO AUWB-MN / MANGROVE):
Surface Bridge USV: WV-HS-PR + C4: 12-MT-LA ⟺ Benthic UUV: CD-EB-DR

GATEWAY [C4: 12-MT-LA] ON [USV: WV-HS-PR]:
• 1 (C1 Pod) — modular gateway on a wave-powered USV (WV).
• 2 (Rank 2 Bridge) — autonomous acoustic-to-RF/SATCOM bridge.
• M (Clustered Mesh) — links JANUS (900Hz-60kHz) to above-water mesh.
• T (Tactical Relay) — cross-medium CUI & ASW barrier router.
• L (LPI/LPD Burst) — single-burst EMCON vs chatty IP keep-alives.
• A (AERO Ac:A) — 40-130 W edge NPU for local acoustic triage.

📜 NATO DIRECTIVES VS. UWE C4 PHYSICS:
AUWB-MN (Saab MANGROVE, Task Force X Arctic trial 07/2027) builds on Digital Ocean, FMN, STANAG 4748/ANEP-87 (JANUS, 64-bit frame), and STANAG 4817/CATL.
• Convergence: ending proprietary modem lock-in via USV-UUV gateways.
• Why "Underwater Internet" Misleads: sound speed (1,500 m/s, >13 s RTT at 10 km) breaks XML/JSON-heavy STANAG 4817/IP stacks, while chatty routing betrays UUV positions. UWE enforces zero-emission benthic sleep and packs its 6-char token (36-48 bits) into ONE 64-bit JANUS frame!

⚡ HAL: ISubseaJanusTokenCodec & ICrossMediumAcousticRfGateway.
