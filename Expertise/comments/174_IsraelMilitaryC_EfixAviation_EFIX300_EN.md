🏷️ CLASSIFICATION UNDER UWE STANDARD (Unmanned Warfare Engine):
UCV: TH-HM-LR

• T (Tactical Horizon) — tactical echelon (500 km range, 90-knot cruise, 50-knot wind stability).
• H (Heavy Container C3) — heavy rotary-wing container (136 kg payload, runway-free operations).
• H (Hybrid-Electric) — hybrid-electric powertrain delivering up to 15 hours endurance.
• M (Multi-Payload) — modular bay for cargo, ISR, and maritime missions.
• L (Logistics / Maritime) — runway-free tactical resupply and maritime patrol.
• R (RF / SATCOM) — resilient command and telemetry link.

⚡ HAL CONTRACT (Hardware Abstraction Layer):
IPowerEnergy::HybridBusManager -> IAutorotationController::EngageGlide

EFIX300 enforces a hybrid-electric rotorcraft contract: `IPowerEnergy::HybridBusManager` balances generator output against 90-knot cruise and 50-knot wind gust loads, while `IAutorotationController` guarantees safe kinetic energy recovery via full autorotation.

🟢 ENGINEERING VERDICT:
Efix Aviation's EFIX300 shows how hybrid-electric propulsion in the heavy `UCV` class breaks the battery-only endurance ceiling—delivering 136 kg payload over 500 km with full autorotation safety.
