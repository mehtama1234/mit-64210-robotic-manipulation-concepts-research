# Deep Survey: Configuration Space and Collision-Free Motion Planning

- **Repository:** `mit-64210-robotic-manipulation-concepts-research`
- **Topic Slug:** `configuration-space-collision-free-planning`
- **Primary Source:** `raw-material/sources/mit-manipulation-toc.html` (SHA-256: `6c90e02122fe27f465a9a3736c9a6011595699cc3338bac83ca6019482ec4263`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/configuration-space-collision-free-planning.json`
- **Course Anchor:** Chapter 6 (*Motion Planning*: Sampling-based motion planning, Motion Planning w/ Graphs of Convex Sets (GCS), Convex decomposition of collision-free configuration space) in `raw-material/sources/mit-manipulation-toc.html`

## 1. Core Mechanism
Planning a motion for a multi-joint robot arm directly in 3D workspace by interpolating only the end-effector position fails whenever intermediate links (such as the elbow or forearm) swing into shelves, walls, or tabletops. **Configuration space (C-space)** resolves this by representing the entire robot's joint-angle vector $q = (q_1, \dots, q_n)$ as a single point in an $n$-dimensional space.

Every 3D obstacle in the workspace maps to a forbidden region $\mathcal{C}_{\text{obs}}$ of joint angles where *any* link of the robot intersects the obstacle. The remaining valid poses form the collision-free configuration space $\mathcal{C}_{\text{free}} = \mathcal{C} \setminus \mathcal{C}_{\text{obs}}$. Finding a safe whole-body trajectory then reduces to finding a continuous curve in $\mathcal{C}_{\text{free}}$ from $q_{\text{start}}$ to $q_{\text{goal}}$, using either sampling-based planners (RRT/PRM) or shortest-path optimization over **Graphs of Convex Sets (GCS)** built from convex decompositions of $\mathcal{C}_{\text{free}}$.

## 2. Failure Mode and Boundary Condition
Although C-space turns the whole arm into a single point, the boundary of $\mathcal{C}_{\text{obs}}$ is nonlinear and high-dimensional. When a safe trajectory must pass through a **narrow corridor** in joint space (such as threading an arm through a tight shelf opening), uniform random sampling has a vanishingly small probability of landing inside the corridor. Below a critical passage width relative to the sampling budget, blind sampling fails to connect start and goal, whereas structured C-space graph search or convex-region decomposition (GCS) finds the corridor deterministically. If the obstacle gap shrinks below the physical link thickness, $\mathcal{C}_{\text{free}}$ disconnects completely and no collision-free path exists.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-manipulation-toc.html` and `analysis/why-ladder/configuration-space-collision-free-planning.json`.
- Covers kinematic collision-free planning from MIT 6.4210 Chapter 6; dynamic contact-rich tasks also require force, velocity, and momentum constraints.
- Verified deterministically in `labs/lab05_configuration_space_collision_free_planning.py` by comparing naive 3D workspace end-effector interpolation against C-space grid planning and sweeping narrow-passage gap width vs. uniform random sampling budget.
