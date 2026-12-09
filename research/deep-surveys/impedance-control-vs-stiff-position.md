# Deep Survey: Impedance Control vs. Stiff Position Tracking During Contact

- **Repository:** `mit-64210-robotic-manipulation-concepts-research`
- **Topic Slug:** `impedance-control-vs-stiff-position`
- **Primary Source:** `raw-material/sources/mit-manipulation-toc.html` (SHA-256: `6c90e02122fe27f465a9a3736c9a6011595699cc3338bac83ca6019482ec4263`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/impedance-control-vs-stiff-position.json`
- **Course Anchor:** Force Control and Impedance Control in `raw-material/sources/mit-manipulation-toc.html`

## 1. Core Mechanism
High-gain position control tries to force the robot's end-effector to follow a geometric trajectory $x_d(t)$ regardless of external forces. In free space, this produces tight tracking. However, when the robot makes contact with a stiff environment (such as a table or peg-in-hole wall) and perception has even 2 mm of error, the controller interprets the physical barrier as a tracking error and commands huge motor torques until either the part jams or hardware breaks.

**Impedance (or stiffness) control** replaces rigid coordinate enforcement with a programmable virtual spring-damper law at the end-effector:
$$f = K_p (x_d - x) - K_d \dot{x}$$
mapped to joint torques via $\tau = J(q)^T f$. When the hand hits a stiff surface 2 mm early, the contact force is capped at $K_p \cdot 0.002\,\text{m}$ rather than spiking to the actuator torque limit.

## 2. Failure Mode and Boundary Condition
- **Free space vs. contact:** In open air, high-gain position tracking is accurate and fast; only when stiff physical boundaries meet millimeter uncertainty does rigid tracking become destructive.
- **Control latency:** Synthesizing virtual compliance via torque feedback requires low-latency torque sensing or backdrivable actuators; excessive loop delay can cause contact chatter or oscillation.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-manipulation-toc.html` and `analysis/why-ladder/impedance-control-vs-stiff-position.json`.
- Verified deterministically in `labs/lab03_impedance_control_vs_stiff_position.py` by simulating contact against a stiff wall ($k_{\text{env}} = 50{,}000\,\text{N/m}$) under a 2 mm perception offset and comparing peak contact force for stiff position control vs. compliant impedance control.
