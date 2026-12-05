Huge thanks to the NUAA & HKUST team for A2A-UAV (105k samples, 5 modalities)—a brilliant stress-test for UWE C4!

🏷️ UWE TOPONOMY: UAV: AM-PS-PR + C4: 12-MT-MB (lab rig: UCV: CL-ES-MR)
CARRIER [UAV: AM-PS-PR]:
• A — Atmospheric picket
• M — Medium 1-2 kW wing
• P — Piston 12+ hr
• S — 5 sensors (RGB/LWIR/Pano/RF/77GHz)
• P — C-UAS Patrol
• R — Relay cueing

ONBOARD C4 [C4: 12-MT-MB]:
• 1 — C1 pod
• 2 — Rank 2 fusion
• M — 300 km Mesh
• T — Tactical router
• M — Spectral/EW filter
• B — BARRACUDA Ac:B (~300W, 3,500 TFLOPS FP4)

⚠️ ACADEMIC PIPELINE CAVEATS:
1. The Airborne FP32 Illusion: 18 Pano R-CNN tiles + PNGs from 500 MB/s IQ cost ~13.3 TFLOPs/sweep. Even at 4 Hz this requires ~152 TFLOPS FP32 (Ac:C, 600W), and at 30 fps demands ground racks Ac:D/E (2.4-10 kW)—a 19x-140x deficit on Ac:A (Thor, 8.06 TFLOPS FP32)!
2. Soft 250 ms sync smears fast threats by 20-60 m.

🟢 UWE ARCHITECTURE: In-memory DSP, PPS-synced FP4 + radar ROI-gating on the relay (Ac:A/B), elastically offloading heavy classification down the mesh to Ac:D/E nodes.

⚡ HAL: IHardwareTriggerTimeSyncGovernor & IC4ElasticComputeOffloadGovernor.
