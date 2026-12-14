Classic GNSS spoofing. Here is the essence of the illusion a captain sees on the bridge display:

These are not real vessel movements—receivers are being fed forged coordinates. The chart renders "phantom" convoys, unnatural geometric fans, converging tracks, and instant position jumps that are physically impossible for displacement hulls. Trusting that screen risks false collision-avoidance maneuvers or loss of situational awareness.

Kyiv drivers, for what it's worth, adapted to this exact illusion long ago whenever "Lima" is switched on: they simply stop trusting the GPS map and navigate visually and inertially by landmarks.

In the UWE (Unmanned Warfare Engine) maritime architecture for USV, UUV, and C4, this is enforced at the HAL layer:

🔹 IGnssDeniedNavFusion:
GNSS-denied navigation fusing INS, DVL, optical/radar horizon matching, and bathymetric dead-reckoning.

🔹 IAisSpoofAnomalyFilter:
Kinematic AIS filtering (rejecting physically impossible jumps and geometric fans) cross-correlated against radar and EO/IR.

Spoofing only blinds those who treat GNSS as a single source of truth.
