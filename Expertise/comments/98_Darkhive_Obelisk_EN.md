Cyber-physical analysis of Darkhive Obelisk MK1 (USA) and the REDQUEEN edge-voice C2 architecture.

🏷️ CLASSIFICATION UNDER UWE STANDARD (Unmanned Warfare Engine):
UCV: LQ-HE-PM

• L (Low-Altitude) — Tactical 0–300m squad reconnaissance horizon.
• Q (Quadrotor) — 4-rotor folding layout on carbon-polymer airframe.
• H (Hand/Backpack) — C0/C1 containerization (15x4x4 inches stowed).
• E (Electric) — Modular 4-pack battery with USB-C (up to 45 min).
• P (Persistent) — Autonomous waypoint patrol & mapping without RC sticks.
• M (MANET/Mesh) — Doodle Labs 900MHz/2.4GHz + VIO dead-reckoning on RF loss.

🟢 DISC LOADING & HANDS-FREE VOICE ATAK:
Unfolding to a 45-inch (1.14m) span, large rotor diameter lowers disc loading (T/A <= 1.8 kg/m2), maximizing Figure of Merit (FM >= 0.70) to sustain 45-min loiter on a 1.8kg frame.
The breakthrough is cognitive decoupling: REDQUEEN parses voice intent via tactical PTT directly into ATAK Cursor-on-Target (CoT). In a frontline trench, staring at a screen is fatal. Voice C2 preserves situational awareness, while onboard VIO ensures mission continuation through GNSS jamming and radio severance.

🔴 VULNERABILITIES:
Folding arm hinges act as mechanical stress and debris concentrators. In dense smoke, fog, or featureless snow, passive visual odometry degrades, accumulating inertial drift.

🔹 HAL CONTRACTS:
IAutonomousWaypointMissionGovernor, IVoiceTacticalIntentTranslator
