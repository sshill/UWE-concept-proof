🏷️ ТОПОНОМІЯ UWE (НОСІЙ + БОРТОВИЙ C4):
UAV: AM-PS-PR + C4: 12-MT-MB (лаб. коптер: UCV: CL-ES-MR)

НОСІЙ [UAV: AM-PS-PR]:
• A (Atmospheric) — висотний дозор.
• M (Medium C2) — крило з генератором 1-2 кВт.
• P (Piston ICE) — ДВЗ (10-12+ год).
• S (Sensor Suite) — RGB, LWIR, 360 Pano, RF, 77 GHz.
• P (Patrol Picket) — дозор раннього виявлення.
• R (Relay Link) — цілевказання перехоплювачам.

БОРТОВИЙ C4 [C4: 12-MT-MB]:
• 1 (C1 Pod) — модульний бортовий крейт.
• 2 (Rank 2) — автозведення потоків сектору.
• M (Clustered Mesh) — COFDM/MIMO лінк 300 км.
• T (Tactical Relay) — повітряний маршрутизатор.
• M (Multi-Spectral EW) — фільтрація спектру і завад.
• B (BARRACUDA Ac:B) — ~300 Вт (3500 TFLOPS FP4).

🎯 АУДИТ A2A-UAV (arXiv:2611.21311v1):
FP32-конвеєр статті (18 тайлів Pano R-CNN + 500 MB/s IQ = ~13.3 TFLOPs/цикл, ~397 TFLOPS на 30 fps) потребує стійки Ac:D/E (2.4-10 кВт), а розсинхрон 250 мс дає зсув 20-60 м. В UWE релей (UAV + C4 Ac:B) робить PPS-синхрон і FP4-відсів ROI на борту, еластично делегуючи важку класифікацію вниз по мережі вузлам C2/C3 (Ac:D/E).

⚡ HAL: IHardwareTriggerTimeSyncGovernor & IC4ElasticComputeOffloadGovernor.
