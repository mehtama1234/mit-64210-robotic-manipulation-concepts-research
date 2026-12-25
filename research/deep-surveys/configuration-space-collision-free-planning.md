# Joint-Space Maps Prevent Elbow Collisions That Hand-Only Paths Miss

- **Repository:** `mit-64210-robotic-manipulation-concepts-research`
- **Topic Slug:** `configuration-space-collision-free-planning`
- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Primary Source:** `raw-material/sources/mit-manipulation-toc.html` (SHA-256: `6c90e02122fe27f465a9a3736c9a6011595699cc3338bac83ca6019482ec4263`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/configuration-space-collision-free-planning.json`
- **Course Anchor:** Chapter 6 (*Motion Planning*: Sampling-based motion planning, Motion Planning w/ Graphs of Convex Sets (GCS), Convex decomposition of collision-free configuration space) in `raw-material/sources/mit-manipulation-toc.html`

**Why does moving a robot hand along a clear straight line still crash its elbow into nearby obstacles?**

## 1. Core Mechanism
Planning a robot arm's path by interpolating only the hand position in 3D space fails whenever the elbow or forearm swings into shelves, walls, or tabletops. **Configuration space (C-space)** fixes this by representing the entire arm's list of joint angles $q = (q_1, \dots, q_n)$ as a single point in an $n$-dimensional map.

Every 3D obstacle maps to a forbidden region $\mathcal{C}_{\text{obs}}$ of joint angles where *any* link of the arm touches the obstacle. The remaining valid poses form the collision-free space $\mathcal{C}_{\text{free}} = \mathcal{C} \setminus \mathcal{C}_{\text{obs}}$. Finding a safe whole-arm motion then reduces to finding a continuous curve in $\mathcal{C}_{\text{free}}$ from $q_{\text{start}}$ to $q_{\text{goal}}$, using either random sampling planners or shortest-path optimization over **Graphs of Convex Sets (GCS)** built from convex pieces of $\mathcal{C}_{\text{free}}$.

## 2. Failure Mode and Boundary Condition
Although C-space turns the whole arm into one point, the shape of $\mathcal{C}_{\text{obs}}$ is curved and high-dimensional. When a safe path must thread through a **narrow corridor** in joint space, uniform random sampling rarely lands inside the gap. In `labs/lab05_configuration_space_collision_free_planning.py`, straight-line hand interpolation hits the obstacle at $10$ of $21$ waypoints, while C-space breadth-first search finds a collision-free whole-arm path in $15$ steps. As the corridor width narrows from $0.25$ to $0.15$, $0.08$, and $0.03$, uniform random sampling's hit rate drops from $1.0$ to $0.84$, $0.40$, and $0.10$. When the obstacle radius grows to $0.42$ or $0.75$, $\mathcal{C}_{\text{free}}$ splits apart and no collision-free path exists at all.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-manipulation-toc.html` and `analysis/why-ladder/configuration-space-collision-free-planning.json`.
- Covers geometric collision-free planning from MIT 6.4210 Chapter 6; contact-rich tasks also require force, speed, and momentum limits.
- Verified deterministically in `labs/lab05_configuration_space_collision_free_planning.py` and recorded in `data/exports/lab-verification-results.json`.
