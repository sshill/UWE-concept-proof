🏷️ UWE COMPOSITE TOPONOMY (CARRIER + C4):
UAV: AM-PS-PR + C4: 12-MT-MB (lab rig: UCV: CL-ES-MR)

CARRIER [UAV: AM-PS-PR]:
• A (Atmospheric) — high-altitude picket.
• M (Medium C2) — wing with 1-2 kW generator.
• P (Piston ICE) — piston engine (10-12+ hr).
• S (Sensor Suite) — RGB, LWIR, 360 Pano, RF, 77 GHz.
• P (Patrol Picket) — C-UAS early-warning patrol.
• R (Relay Link) — cueing to interceptors.

ONBOARD C4 [C4: 12-MT-MB]:
• 1 (C1 Pod) — modular airborne compute crate.
• 2 (Rank 2) — automated sector fusion.
• M (Clustered Mesh) — COFDM/MIMO 300 km mesh.
• T (Tactical Relay) — airborne routing node.
• M (Multi-Spectral EW) — spectral filtering & EW defense.
• B (BARRACUDA Ac:B) — ~300 W (3,500 TFLOPS FP4).

🎯 AUDIT OF A2A-UAV (arXiv:2611.21311v1):
Running this FP32 pipeline live (18 Pano R-CNN tiles + 500 MB/s IQ = ~13.3 TFLOPs/sweep, ~397 TFLOPS at 30 fps) needs ground racks Ac:D/E (2.4-10 kW), while 250 ms soft sync causes 20-60 m smear. In UWE, load is elastic: the heavy relay (UAV + C4 Ac:B) runs PPS-synced FP4 ROI triage onboard and offloads heavy classification down the mesh to Ac:D/E nodes.

⚡ HAL: IHardwareTriggerTimeSyncGovernor & IC4ElasticComputeOffloadGovernor.
