# Squeezing Harder Holds a Grasp Only Inside the Friction Cone

- **Repository:** `mit-64210-robotic-manipulation-concepts-research`
- **Topic Slug:** `force-closure-and-friction-cones`
- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Primary Source:** `raw-material/sources/mit-manipulation-toc.html` (SHA-256: `6c90e02122fe27f465a9a3736c9a6011595699cc3338bac83ca6019482ec4263`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/force-closure-and-friction-cones.json`
- **Course Anchor:** Chapter 3 (*Basic Pick and Place*), Chapter 4 (*Geometric Pose Estimation*), Chapter 5 (*Bin Picking*) in `raw-material/sources/mit-manipulation-toc.html`

**Why does squeezing a tilted object harder sometimes push it out of a robot's fingers faster instead of holding it in place?**

## 1. Core Mechanism
When two opposing fingers pinch an object, each finger applies an inward push straight into the surface (normal force $f_n$) plus a sideways grip along the surface (friction). Under the standard Coulomb friction law, the strongest sideways grip a surface can supply is $\mu f_n$, where $\mu$ is the surface friction number. All physically possible contact pushes at a point sit inside a V-shaped boundary called the **friction cone**, whose half-angle is $\alpha = \arctan(\mu)$.

A two-finger grasp achieves **antipodal force closure** when the straight line joining the two contact points lies strictly inside both friction cones. Inside this geometric zone, the two fingers cancel each other's inward pushes while still keeping enough sideways grip to resist outside pulls and twists without crushing the object.

## 2. Failure Mode and Boundary Condition
If the surface slope angle $\theta$ is steeper than $\arctan(\mu)$, the grasp line falls **outside** the friction cone. Outside that angle boundary, pressing harder increases the outward sliding push $f_n \sin(\theta)$ faster than the sideways friction limit $\mu f_n \cos(\theta)$ can hold. Squeezing harder multiplies the ejection force and shoots the object out of the fingers.

In the deterministic verification sweep (`labs/lab01_force_closure_and_friction_cones.py`), a dry surface has a cone half-angle of $26.57^\circ$. A $15^\circ$ contact stays inside the cone and produces $0.0\text{ N}$ of ejection force at both $10\text{ N}$ and $100\text{ N}$ of squeeze. At $35^\circ$ (outside the cone), raising the squeeze tenfold from $10\text{ N}$ to $100\text{ N}$ multiplies the ejection force tenfold from $1.64\text{ N}$ to $16.40\text{ N}$. When oil drops the cone half-angle to $5.71^\circ$, the same $15^\circ$ grasp crosses outside the cone and ejects at $8.111\text{ N}$ under a $50\text{ N}$ squeeze.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-manipulation-toc.html` and `analysis/why-ladder/force-closure-and-friction-cones.json`.
- Rigid point-contact friction models do not capture soft rubber finger pads, which deform to create a patch of contact and add twisting resistance around the contact point.
- Verified deterministically in `labs/lab01_force_closure_and_friction_cones.py` and recorded in `data/exports/lab-verification-results.json`.
