Cyber-physical analysis of the Aquadrone Cargo Whale 700 amphibious USV carrier (Aquadrone B.V., Netherlands) and deconstruction of the waterborne mothership archetype in riverine warfare.

🏷️ CARRIER CLASSIFICATION UNDER UWE STANDARD (Unmanned Warfare Engine):
USV: PT-PC-RS

• P (Planing Monohull) — Ultra-shallow draft landing craft hull with flat bow ramp.
• T (Trailer / Slipway C2) — Road-trailer transportable (7.0m length, 2–3t AUW) requiring zero fixed crane infrastructure.
• P (Petrol ICE) — Marine 115 hp outboard or waterjet engine delivering up to 46 km/h sprint.
• C (Carrier Mothership) — Amphibious deployment platform for ground robots (UGVs) and 1,500 kg heavy cargo.
• R (Remote Teleoperation) — Operator-in-the-loop navigation paired with autonomous beaching approach.
• S (LEO SATCOM) — Starlink satellite transceiver backed by resilient tactical RF mesh link.

🟢 THE AMPHIBIOUS CARRIER MULTIPLIER: BREAKING THE RIVERINE BOTTLENECK
In high-intensity riverine conflicts (e.g. Dnipro and wetland delta operations), manned small-boat logistics suffers extreme attrition from adversary FPV loitering munitions and artillery.
The Cargo Whale 700 transforms contested water barrier crossing:
1. Ultra-shallow 38 cm draft enables direct beach grounding (Beaching Approach) on unpaved sand or mud riverbanks without fixed dock infrastructure.
2. The 1,500 kg payload capacity establishes a true unmanned mothership capability: transporting non-amphibious Ground Robots (UGVs) across rivers and deploying them directly onto the beachhead via ramp for assault, minelaying, or resupply.
3. Rapid crewless casualty evacuation (CASEVAC), extracting wounded troops on litters without exposing boat operators to direct fire.

🔴 CYBER-PHYSICAL RISKS & HYDRODYNAMIC TRADE-OFFS:
1. Broaching Hazard during Grounding: Cross-currents on river shoals generate lateral moments that attempt to pivot the 7-meter hull beam-to-waves. The propulsion system must sustain continuous forward thrust to lock the bow onto shore until cargo egress completes.
2. Center-of-Gravity Discontinuity: Rapid rollout of a 1.5-ton ground robot produces an abrupt longitudinal CG shift and stern buoyancy snap, risking bow swamping in choppy river chop.
3. Radar Silhouette: A flat, exposed open deck laden with metallic cargo produces a high radar cross-section, requiring localized EW spoofing or aerosol screening.

🔹 HARDWARE CONTROL LAW & HAL CONTRACT:
Unmanned littoral and riverine cargo carrier USVs operating under IAmphibiousBeachingController and ICarrierRampDeploymentGateway decouple heavy logistics crossing from crew attrition by executing autonomous shallow-draft (38 cm) beaching approaches, maintaining hull-on-sand thrust stabilization against cross-current broaching, and actively compensating center-of-gravity shifts during drive-off deployment of 1,500 kg UGV parasites or casualty litters.
