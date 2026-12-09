# Deep Survey: Force Closure and Friction Cones in Robotic Grasping

- **Repository:** `mit-64210-robotic-manipulation-concepts-research`
- **Topic Slug:** `force-closure-and-friction-cones`
- **Primary Source:** `raw-material/sources/mit-manipulation-toc.html` (SHA-256: `6c90e02122fe27f465a9a3736c9a6011595699cc3338bac83ca6019482ec4263`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/force-closure-and-friction-cones.json`
- **Course Anchor:** Chapter 3 (*Basic Pick and Place*), Chapter 4 (*Geometric Pose Estimation*), Chapter 5 (*Bin Picking*) in `raw-material/sources/mit-manipulation-toc.html`

## 1. Core Mechanism
When a two-fingered gripper pinches an object, each finger applies a normal push perpendicular to the surface plus a tangential friction force along the surface. Under the Coulomb friction model, the maximum sideways friction force is bounded by $\mu f_n$, where $\mu$ is the surface friction coefficient and $f_n$ is the normal squeeze force. Geometrically, all physically realizable contact forces at a point lie inside a **friction cone** whose half-angle is $\alpha = \arctan(\mu)$.

A two-fingered grasp achieves **antipodal force closure** when the line segment connecting the two contact points lies strictly inside both friction cones. Under that geometric condition, the two opposing fingers can cancel each other's normal forces while generating arbitrary small restoring forces and torques to resist external wrenches without needing excessive squeeze force.

## 2. Failure Mode and Boundary Condition
If the contact normal is tilted at an angle $\theta > \arctan(\mu)$ relative to the line between fingers, the grasp lies **outside** the friction cone. In that regime, increasing the normal squeeze force $f_n$ increases the outward tangential ejection component $f_n \sin(\theta)$ faster than the maximum friction resistance $\mu f_n \cos(\theta)$ can hold. Squeezing harder literally accelerates slip.

Conversely, if the surface becomes wet or oily ($\mu$ drops), the friction cone shrinks and a previously stable grasp can cross outside the cone boundary and fail.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-manipulation-toc.html` and `analysis/why-ladder/force-closure-and-friction-cones.json`.
- Rigid-body Coulomb point-contact models do not capture soft-finger pad deformation, which adds torsional friction around the contact normal.
- Verified deterministically in `labs/lab01_force_closure_and_friction_cones.py` by sweeping contact slope angle and friction coefficient $\mu$ to measure net ejection force vs. safe force-closure margin.
