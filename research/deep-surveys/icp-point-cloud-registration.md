# Nearest-Neighbor Shape Matching Locks Onto the True Pose Only Inside Its Local Basin

- **Repository:** `mit-64210-robotic-manipulation-concepts-research`
- **Topic Slug:** `icp-point-cloud-registration`
- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Primary Source:** `raw-material/sources/mit-manipulation-toc.html` (SHA-256: `6c90e02122fe27f465a9a3736c9a6011595699cc3338bac83ca6019482ec4263`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/icp-point-cloud-registration.json`
- **Course Anchor:** Chapter 4 (*Geometric Pose Estimation*) in `raw-material/sources/mit-manipulation-toc.html`

**Why does a depth-camera shape matcher snap cleanly onto an object from a small angle error yet lock onto a completely flipped pose from a large angle error?**

## 1. Core Mechanism
A depth camera sees an object as an unordered cloud of 3D points $\{p_i\}$ without labels saying which point belongs to which part of the known 3D object model $\{m_j\}$. Solving for both the 3D rigid pose $(R, t)$ and the point-to-point matches at the same time is hard because wrong matches pull the pose in the wrong direction.

**Iterative Closest Point (ICP)** splits this into two alternating steps starting from an initial pose guess $(R_0, t_0)$:
1. **Matching step:** Pair each moved model point with the nearest observed camera point in space.
2. **Alignment step:** Given those pairs, compute the exact closed-form rotation $R$ and shift $t$ (via center subtraction and singular value decomposition) that minimizes the sum of squared distances between pairs.

Each round lowers the total squared gap until the alignment settles.

## 2. Failure Mode and Attraction Basin
Because nearest-point matching only looks locally, ICP is only guaranteed to reach a **local** minimum. If the starting pose guess is turned far away—such as $165^\circ$ from the true pose—nearest-point pairing matches points to the wrong side of the object and locks the fit into a flipped trap. Cluttered tables and hidden backsides also require outlier filtering before alignment.

In `labs/lab04_icp_point_cloud_registration.py`, starting $15^\circ$ from the true pose converges cleanly to a root-mean-square error of $0.0$, whereas starting $165^\circ$ away locks into a flipped local trap with an error of $1.9101$.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-manipulation-toc.html` and `analysis/why-ladder/icp-point-cloud-registration.json`.
- Verified deterministically in `labs/lab04_icp_point_cloud_registration.py` and recorded in `data/exports/lab-verification-results.json`.
