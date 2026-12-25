# Robotic Manipulation Fails When Geometry, Force, and Choice Boundaries Are Ignored

- **Course:** MIT 6.4210 — Robotic Manipulation
- **review_status:** `draft_awaiting_meaning_review` · **claims_allowed:** `false`
- **Primary Source:** `raw-material/sources/mit-manipulation-toc.html` (SHA-256: `6c90e02122fe27f465a9a3736c9a6011595699cc3338bac83ca6019482ec4263`, `selected_sections_read`)
- **Grounded In:** `research/deep-surveys/*.md` and `data/exports/lab-verification-results.json` (`labs/lab01` through `labs/lab06`)

**Why does a robot that tracks clean open-air paths suddenly drop objects, whip its joints, slam into tables, or steer into posts when it touches the real world?**

---

## Six Sharp Boundaries Where Open-Air Robot Rules Break Down
Robotic manipulation breaks down at six sharp boundaries where geometry, contact forces, camera error, or multi-choice human demonstrations meet physical limits. Across six deterministic verification labs (`data/exports/lab-verification-results.json`), the same pattern holds: blind position or averaging rules fail catastrophically past a critical threshold, while geometry-aware and force-aware rules remain safe and bounded.

| Lab | Mechanism | Fundamental Limit | Verified Quantitative Result |
| :--- | :--- | :--- | :--- |
| `lab01` | Friction cones & force closure | `boundary_constraint` | Inside $26.57^\circ$ dry cone ($15^\circ$), ejection is $0.0\text{ N}$; outside ($35^\circ$), $10\times$ squeeze multiplies ejection $10\times$ ($1.64\text{ N} \to 16.40\text{ N}$). |
| `lab02` | Damped inverse kinematics | `boundary_constraint` | At $0.5^\circ$ from straight elbow, undamped speed spikes to $256.23\text{ rad/s}$; a $0.05$ damping cushion caps it to $1.552\text{ rad/s}$ ($165.1\times$ lower). |
| `lab03` | Soft spring-like force control | `boundary_constraint` | With a $2.0\text{ mm}$ camera offset against a $50{,}000\text{ N/m}$ wall, stiff tracking hits $50.0\text{ N}$; $500\text{ N/m}$ spring control caps force at $0.99\text{ N}$ ($50.5\times$ lower). |
| `lab04` | Iterative Closest Point (ICP) | `information` | From a $15^\circ$ starting error, ICP reaches $0.0$ RMSE; from $165^\circ$, nearest-point matching traps at $1.9101$ RMSE. |
| `lab05` | Joint-space motion planning | `boundary_constraint` | Hand-only straight interpolation hits obstacles at $10/21$ waypoints; joint-space search clears in $15$ steps. |
| `lab06` | Step-by-step action denoising | `information` | At a $50/50$ left/right split, mean-squared-error averaging predicts $y = 0.0$ into the $0.35$-radius post; denoising clears $100\%$ across all splits. |

---

## 1. Contact Physics: Squeezing Only Holds Inside the Friction Cone
When two fingers pinch an object, sideways friction is bounded by $\mu f_n$, forming a friction cone with half-angle $\alpha = \arctan(\mu)$. Only when the line between the two contacts stays inside both cones can opposing pushes hold the object without slipping (`lab01`).

- **Dry vs. oiled boundary:** In `lab01`, a dry surface has a $26.57^\circ$ cone half-angle, so a $15^\circ$ slope holds with $0.0\text{ N}$ ejection at both $10\text{ N}$ and $100\text{ N}$ squeeze. When oil shrinks the cone to $5.71^\circ$, that same $15^\circ$ grasp crosses outside the cone and ejects at $8.111\text{ N}$ under a $50\text{ N}$ squeeze.
- **Squeezing harder outside the cone:** At $35^\circ$ (outside the dry cone), raising the squeeze from $10\text{ N}$ to $100\text{ N}$ multiplies the outward ejection force from $1.64\text{ N}$ to $16.40\text{ N}$.

## 2. Arm Kinematics: Damping Prevents Straight-Arm Speed Spikes
Commanding hand velocity $\dot{x} = J(q)\dot{q}$ works smoothly while the arm is bent ($2.613\text{ rad/s}$ at a $45^\circ$ elbow in `lab02`). Near a straight-arm singularity, the smallest directional gain $\sigma_{\min}(J)$ collapses toward zero, so an undamped solver divides by near-zero and commands violent joint whips.

- **Damped cushion trade-off:** At $0.5^\circ$ from straight, undamped control commands $256.23\text{ rad/s}$. Adding a $\lambda = 0.05$ damping cushion cuts joint speed by $165.1\times$ down to $1.552\text{ rad/s}$, trading a $0.9939$ tracking error along the impossible direction for hardware safety.

## 3. Touch Control: Soft Spring-Like Force Control Absorbs Camera Error
In open air, rigid position tracking and soft spring-like force control both achieve $0.0\text{ mm}$ error (`lab03`). When a hand meets a hard surface ($50{,}000\text{ N/m}$) with a $2.0\text{ mm}$ camera offset, rigid position control treats the solid wall as a tracking error and drives contact force up to $50.0\text{ N}$. Replacing rigid tracking with a $500\text{ N/m}$ virtual spring and damper caps the contact force at $0.99\text{ N}$ ($50.5\times$ lower).

## 4. 3D Perception: Nearest-Point Shape Matching Needs a Good Starting Basin
Iterative Closest Point alternates between pairing each model point with its nearest camera point and solving for the best rigid rotation and shift (`lab04`). Because nearest-point matching is purely local, it only finds the true pose inside its attraction basin: starting $15^\circ$ away converges to $0.0$ RMSE, whereas starting $165^\circ$ away locks onto the wrong side of the object at $1.9101$ RMSE.

## 5. Whole-Arm Planning: Joint-Space Maps Prevent Elbow Collisions
Interpolating only the hand position in 2D or 3D space ignores the rest of the arm: in `lab05`, a straight hand path collides at $10$ of $21$ waypoints. Representing every joint angle as a point in configuration space ($\mathcal{C}_{\text{free}}$) lets breadth-first search find a collision-free whole-arm path in $15$ steps. However, uniform random sampling struggles in narrow passages—its hit rate drops from $1.0$ (width $0.25$) to $0.84$ ($0.15$), $0.40$ ($0.08$), and $0.10$ ($0.03$)—and when the obstacle radius grows to $0.42$ or $0.75$, $\mathcal{C}_{\text{free}}$ disconnects completely.

## 6. Learning From Demonstrations: Denoising Preserves Separate Valid Choices
When humans avoid an obstacle by going either left ($y = +0.8$) or right ($y = -0.8$), standard mean-squared-error averaging predicts the average action (`lab06`). At a $50/50$ split, that average is $y = 0.0$—dead-center into the $0.35$-radius obstacle. Averaging only clears the obstacle once one side exceeds $p^* = 0.71875$ ($71.9\%$). By contrast, step-by-step score-based denoising commits to one coherent path and clears the obstacle $100\%$ of the time across all splits ($p = 0.50$ through $0.95$) with mean $|y| = 0.8$.

---

## Evidence Boundaries & Review Gate
- All claims above are pinned to `raw-material/sources/mit-manipulation-toc.html`, `research/deep-surveys/*.md`, and deterministic simulations in `data/exports/lab-verification-results.json`.
- Status remains `draft_awaiting_meaning_review` with `claims_allowed: false` pending human Meaning Review.
