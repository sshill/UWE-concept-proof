Cyber-physical analysis of the Skyways Cargo UAV V3 / Skyreach heavy-fuel hybrid VTOL aircraft (USA).

🏷️ CLASSIFICATION UNDER UWE STANDARD (Unmanned Warfare Engine):
UAV: AL-HP-WR

• A (Atmospheric Fixed-Wing) — Aerodynamic lift on a 22-foot (6.7m) carbon-composite wing with cruise glide ratio (L/D ~11–13).
• L (Light Carrier Tier C2) — Operational container tier (MTOW 360 lbs / 163 kg), pickup truck / trailer transportable, ship deck footprint.
• H (Hybrid Powertrain) — 2-stroke heavy-fuel ICE running on naval JP-5/JP-8 with onboard generator + 8 electric VTOL motors (octo-quad on twin booms).
• P (Passage Transit) — Long-range point-to-point cargo transit (up to 100 lbs useful load, >1,000–1,300 nautical miles / 2,000+ km range).
• W (Logistics Sustainment) — Autonomous contested logistics doctrine (US Navy Blue Water Logistics UAS / UNREP, ship-to-ship, ship-to-shore).
• R (Resilient Mesh / BLOS) — SATCOM / RF mesh data link with edge-vision beaconless precision landing on pitching warship flight decks.

🟢 ENERGY PHYSICS & BLUE-WATER NAVAL LOGISTICS:
Skyways solves the physical bottleneck of maritime logistics. Pure battery multirotors hit an energy density ceiling (250 Wh/kg), restricting endurance to under 45 minutes.
By decoupling flight regimes, Skyways pairs electric octo-quad VTOL with a heavy-fuel ICE burning standard naval JP-5/JP-8 (11,900 Wh/kg specific energy, ~48x higher than lithium batteries).
In cruise, the ICE turns the pusher propeller while simultaneously spinning an alternator to recharge the buffer batteries to 100% state-of-charge before arrival. This unlocks runway-independent 1,000+ nautical mile point-to-point delivery across contested maritime theaters.
The operational breakthrough demonstrated with NAWCAD UX-24 is fully beaconless deck recovery: onboard computer vision estimates moving ship deck pose and heave without requiring external beacons or modifications to host warships.

🔴 LIMITATIONS & TRADE-OFFS:
Parasitic drag tax: twin lift booms and 8 stopped rotors impose a Delta CD0 penalty of +25–35%, degrading clean-wing glide efficiency to L/D ~11–12.
Payload-fuel trade-off: fuel and cargo share a combined 100 lb useful load envelope. Delivering an 80 lb payload reduces transit range to ~280 miles, while the full 1,300+ nautical mile radius requires throttling payload down to 10 lbs.

🔹 HAL CONTRACTS:
IVtolTransitionDrive, IHybridPowerBusManager, IShipUnderwayLandingController
