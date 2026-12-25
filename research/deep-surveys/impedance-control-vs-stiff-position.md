# Soft Spring-Like Force Control Prevents Millimeter Camera Errors From Breaking Hardware

- **Repository:** `mit-64210-robotic-manipulation-concepts-research`
- **Topic Slug:** `impedance-control-vs-stiff-position`
- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Primary Source:** `raw-material/sources/mit-manipulation-toc.html` (SHA-256: `6c90e02122fe27f465a9a3736c9a6011595699cc3338bac83ca6019482ec4263`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/impedance-control-vs-stiff-position.json`
- **Course Anchor:** Force Control and Stiffness Control in `raw-material/sources/mit-manipulation-toc.html`

**Why does a tiny two-millimeter camera error cause a rigid position-tracking robot to slam into a table with dangerous force?**

## 1. Core Mechanism
High-gain position control tries to hold a robot hand on a target path $x_d(t)$ no matter what solid object sits in the way. In open air, this produces tight tracking. However, when the hand meets a hard surface (such as a tabletop or slot wall) and camera perception is off by even $2\text{ mm}$, the position controller treats the physical wall as a tracking mistake and drives motor torques up until the part jams or hardware breaks.

**Soft spring-like force control** (stiffness control) replaces rigid coordinate enforcement with a programmable virtual spring and damper at the hand:
$$f = K_p (x_d - x) - K_d \dot{x}$$
mapped to joint torques via $\tau = J(q)^T f$. When the hand touches a hard surface $2\text{ mm}$ early, the contact push stays bounded at $K_p \cdot 0.002\text{ m}$ instead of spiking to the motor limit.

## 2. Failure Mode and Boundary Condition
- **Open air vs. hard contact:** In open air, both controllers track cleanly ($0.0\text{ mm}$ free-space error in the lab test). Only when hard physical boundaries meet millimeter perception error does rigid position tracking turn destructive.
- **Loop delay:** Synthesizing virtual softness through motor torque commands requires fast torque sensing or easily backdrivable joints; slow control loops can cause bouncing or chatter on hard surfaces.

In `labs/lab03_impedance_control_vs_stiff_position.py`, pressing $2.0\text{ mm}$ past a hard wall ($k_{\text{env}} = 50{,}000\text{ N/m}$) drives rigid position control to $50.0\text{ N}$ of contact force, whereas $500\text{ N/m}$ spring-like force control caps the force at $0.99\text{ N}$ ($50.5\times$ lower).

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-manipulation-toc.html` and `analysis/why-ladder/impedance-control-vs-stiff-position.json`.
- Verified deterministically in `labs/lab03_impedance_control_vs_stiff_position.py` and recorded in `data/exports/lab-verification-results.json`.
