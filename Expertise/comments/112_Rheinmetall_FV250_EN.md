🏷️ CLASSIFICATION UNDER UWE STANDARD (Unmanned Warfare Engine):
UAV: AL-PK-DA

CHARACTER-BY-CHARACTER DECODING:
• A (Atmospheric) — atmospheric cruise at 220-230 km/h up to 1,500 km.
• L (Light C2) — pickup-bed launch (90 km/h), zero catapults.
• P (Piston ICE) — cost-effective piston-propeller engine.
• K (Kinetic Strike) — standard 155-mm artillery shell payload.
• D (Deep-Strike) — autonomous deep-strike doctrine (<€100k unit cost).
• A (Autonomous Nav) — autonomous navigation without constant RF link.

🎯 CYBER-PHYSICAL ANALYSIS OF RHEINMETALL FV-250:

1. DECOUPLED LETHALITY: Replacing bespoke warheads with a standard 155-mm artillery shell removes warhead manufacturing bottlenecks and leverages mass artillery logistics.
2. ZERO-G SHOCK LAUNCH: Pickup-assisted acceleration to ~90 km/h eliminates high-G catapult and JATO shock loads, enabling low-cost commercial avionics.
3. KINEMATIC TRADE-OFF: Piston cruise at 220-230 km/h yields 1,500 km reach under €100k, but requires swarm saturation against SHORAD.

⚡ HAL CONTROL LAW CONTRACT:
IPickupDynamicLaunchDirector governs unlatching at V_air >= V_lift; IStandardMunitionPayloadAdapter abstracts 155-mm fuzing.
