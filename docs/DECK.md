# Six Physical Boundaries Decide Whether a Robot Arm Succeeds or Breaks

- **Repository:** `mit-64210-robotic-manipulation-concepts-research`
- **review_status:** `draft_awaiting_meaning_review` · **claims_allowed:** `false`
- **Primary Source:** `raw-material/sources/mit-manipulation-toc.html` (SHA-256: `6c90e02122fe27f465a9a3736c9a6011595699cc3338bac83ca6019482ec4263`, `selected_sections_read`)
- **Grounded In:** `research/deep-surveys/*.md` and `data/exports/lab-verification-results.json`

**Why do simple open-air robot rules fail at the exact moment a robot touches, sees, or chooses around real objects?**

---

## Slide 1 — The Core Thesis
- **Open-air geometry is forgiving; physical contact and choice are not.**
- Across six MIT 6.4210 manipulation principles verified in `data/exports/lab-verification-results.json`, failure happens when a controller crosses a sharp boundary in friction, joint reach, surface stiffness, starting pose, narrow corridors, or split human demonstrations.

---

## Slide 2 — Grasp Physics: Friction Cones (`lab01`)
- **Why does squeezing harder sometimes eject an object faster?**
- Sideways grip is capped at $\mu f_n$, forming a friction cone of half-angle $\alpha = \arctan(\mu)$.
- **Dry cone ($26.57^\circ$):** A $15^\circ$ contact holds with $0.0\text{ N}$ ejection at both $10\text{ N}$ and $100\text{ N}$.
- **Outside the cone ($35^\circ$):** Raising squeeze $10\times$ ($10\text{ N} \to 100\text{ N}$) multiplies ejection $10\times$ ($1.64\text{ N} \to 16.40\text{ N}$).
- **Oiled cone ($5.71^\circ$):** The same $15^\circ$ grasp slips and ejects at $8.111\text{ N}$ under $50\text{ N}$ squeeze.

---

## Slide 3 — Arm Reach: Damped Inverse Kinematics (`lab02`)
- **Why does a slow straight-line hand command whip a nearly straight elbow?**
- Near a straight elbow, the smallest directional gain drops toward zero, so undamped solvers divide by near-zero.
- **Bent ($45^\circ$):** Undamped speed is a calm $2.613\text{ rad/s}$.
- **Near-straight ($0.5^\circ$):** Undamped speed explodes to $256.23\text{ rad/s}$.
- **Damping cushion ($\lambda = 0.05$):** Caps joint speed to $1.552\text{ rad/s}$ ($165.1\times$ reduction), trading $0.9939$ tracking error along the locked direction for safety.

---

## Slide 4 — Touch Control: Soft Spring-Like Force Control (`lab03`)
- **Why does a $2\text{ mm}$ camera error make a rigid arm slam into a table?**
- In open air, both stiff position control and soft spring-like force control have $0.0\text{ mm}$ error.
- Against a $50{,}000\text{ N/m}$ wall with a $2.0\text{ mm}$ offset:
  - **Stiff position control:** Spikes to $50.0\text{ N}$ contact force.
  - **$500\text{ N/m}$ spring-like force control:** Caps contact force at $0.99\text{ N}$ ($50.5\times$ lower).

---

## Slide 5 — 3D Pose Estimation: Local Basins in ICP (`lab04`)
- **Why does nearest-point shape matching work from $15^\circ$ off yet fail from $165^\circ$ off?**
- Iterative Closest Point pairs each point to its nearest neighbor and solves for the rigid rotation and shift.
- **$15^\circ$ initial error:** Snaps cleanly to $0.0$ RMSE.
- **$165^\circ$ initial error:** Pairs points to the wrong side of the object and locks into a flipped trap at $1.9101$ RMSE.

---

## Slide 6 — Whole-Arm Motion: Joint-Space Maps (`lab05`)
- **Why does a clear straight line for the hand still crash the elbow?**
- Interpolating only the hand hits the obstacle at $10$ of $21$ waypoints.
- **Joint-space search:** Plans all joints at once and clears in $15$ steps.
- **Narrow-corridor limit:** Uniform random sampling hit rate drops from $1.0$ (width $0.25$) to $0.84$ ($0.15$), $0.40$ ($0.08$), and $0.10$ ($0.03$). Above obstacle radius $0.42$, no collision-free path exists.

---

## Slide 7 — Imitation Learning: Multimodal Denoising (`lab06`)
- **Why does averaging safe human paths steer straight into an obstacle?**
- With valid paths at $y = \pm 0.8$ around a $0.35$-radius obstacle:
  - **Mean-squared-error averaging:** Predicts $y = 0.0$ at a $50/50$ split and crashes until one side exceeds $p^* = 0.71875$.
  - **Step-by-step denoising:** Commits to one coherent side and clears $100\%$ across every split ($0.50$ to $0.95$) with mean $|y| = 0.8$.

---

## Slide 8 — Synthesis & Review Status
- Every manipulation failure above is a boundary crossing: cone angle, straight-arm reach, wall stiffness, pose basin, corridor width, or mode balance.
- **Gate:** `review_status: draft_awaiting_meaning_review` · `claims_allowed: false` until human Meaning Review.
