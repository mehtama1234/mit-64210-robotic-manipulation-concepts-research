# Why Planning in Joint-Angle Space Turns a Complex Robot Arm Into One Moving Point

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mit64210-cspace-planning`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/mit-manipulation-toc.html`
- **SHA-256:** `6c90e02122fe27f465a9a3736c9a6011595699cc3338bac83ca6019482ec4263`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Motion planners map 3D workspace obstacles into forbidden regions of the robot's joint-angle configuration space (C-space) and connect start to goal with sampling-based trees or convex graphs of free sets.
2. **Why it helps:** In configuration space, the entire multi-link robot arm shrinks to a single point, so collision-free motion reduces to finding a continuous curve that stays inside free space.
3. **Why that matters (`boundary_constraint` limit):** Planning only for the hand tip in 3D space ignores elbow collisions with shelves and gets trapped behind concave obstacles.
4. **Simple picture:** Turning the problem of carrying a bulky L-shaped sofa around a tight hallway corner into tracing a single pencil line through a pre-marked maze of allowed sofa positions and angles.
5. **Disproof test:** If a narrow doorway passage occupies a tiny fraction of high-dimensional joint space, uniform random sampling may miss the passage unless guided by convex free regions or informed sampling.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `joint`, `point`, `maze`, `free`, `narrow`
- **Question & purpose:** How can a robot plan a path for a seven-joint arm around a crowded shelf without banging its elbow?
- **Plain answer:** Watching only the hand tip misses the elbow swinging into the shelf. Instead, list all seven joint angles together so the entire robot pose becomes one single point inside a seven-dimensional maze. Any curve through the free zone of that maze guarantees the whole arm moves without a single bump.
- **Answer-changing condition:** If the only safe path squeezes through a razor-narrow corridor of joint angles, blind random guessing takes a long time to find it.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Solving a Rubik's cube as a path of valid cube states rather than staring at one single colored sticker.
- **What the analogy does NOT preserve:** A Rubik's cube has discrete finite moves, whereas robot joint angles form a continuous high-dimensional space where exact obstacle boundaries are too complex to write down explicitly.
- **Unfamiliar transfer puzzle:** A factory painting arm moves its spray nozzle in a straight 3D line between two car panels, and its upper arm slams into the car roof. Why did straight-line hand planning fail?
- **Same mechanism:** A collision-free hand path in 3D does not guarantee the full joint configuration stays inside collision-free C-space.

### Transfer Rubric

- **Strong:** Explains full-body configuration-space planning (RRT/PRM or GCS over convex free sets) so every link's collision constraints are checked jointly.
- **Partial:** Says the planner should check elbow collisions without formulating full joint configuration space.
- **Misconception:** Thinks a straight line for the end-effector in 3D is always the shortest safe robot motion.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Configuration space (C-space)** | The space of all joint-angle vectors where the entire robot reduces to one point. |
| **Sampling-based / GCS motion planning** | Finding collision-free paths through C-space using random trees or shortest paths across convex free regions. |

### Evidence Boundaries

- **Boundaries:** Covers kinematic collision-free planning from MIT 6.4210; dynamic contact-rich tasks also require force and momentum constraints.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/mit-manipulation-toc.html: Motion Planning and Graphs of Convex Sets
