🏷️ CLASSIFICATION UNDER UWE STANDARD (Unmanned Warfare Engine):
UAV: TL-PM-HR (Carrier) + UCV: SH-EM-OR (Parasite Drones)

• T (Tactical Horizon) — tactical stand-off echelon (up to 18,000 ft ceiling, deploying payloads outside short-range air defense envelopes).
• L (Light Container C2) — light rotary-wing container (50 kg MTOW, 12–15 kg payload capacity).
• P (Piston ICE) — 120 cc twin-cylinder liquid-cooled piston engine supporting sustained hover and transit.
• M (Mothership / Carrier) — underbelly release rack carrying tactical ISR and precision strike multirotors.
• H (Hover-Deploy) — pinpoint hover release combined with EO/IR target lock and laser rangefinding.
• R (RF / Relay) — airborne C2 and telemetry relay bridging deployed parasite drones.

⚡ HAL CONTRACT (Hardware Abstraction Layer):
IRotaryCarrier::HoverRelease -> IParasiteReleaseRack::Detach -> IAirborneRelay::BridgeC2

The Golden Eagle Mothership enforces a decoupled carrier-parasite control law: the piston-powered rotary carrier stabilizes stand-off hover and optical target lock, while the underbelly rack executes sequential electric UCV detachment and airborne C2 relaying without exposing the carrier to terminal engagement.

🟢 ENGINEERING VERDICT:
Steadicopter's Golden Eagle Mothership is a textbook Carrier-Parasite architecture: instead of burning limited battery energy of small electric multirotors on long-range transit, a piston-driven rotary hub delivers them to the release point and acts as an elevated C2 relay.
