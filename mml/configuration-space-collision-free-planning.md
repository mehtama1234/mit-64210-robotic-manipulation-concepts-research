# Why Planning in Joint-Angle Space Turns a Complex Robot Arm Into One Moving Point

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** joint, point, maze, free, narrow

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can a robot plan a path for a seven-joint arm around a crowded shelf without banging its elbow?

Watching only the hand tip misses the elbow swinging into the shelf. Instead, list every joint angle together so the whole arm becomes one single point inside a joint maze. Any smooth line through the free zone of that maze moves every part without a bump. If the only safe path squeezes through a narrow gap, random guessing takes a long time.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Motion planners map 3D workspace obstacles into forbidden regions of the robot's joint-angle configuration space (C-space) and connect start to goal with sampling-based trees or convex graphs of free sets.
2. **Why it helps:** In configuration space, the entire multi-link robot arm shrinks to a single point, so collision-free motion reduces to finding a continuous curve that stays inside free space.
3. **Why that matters:** Planning only for the hand tip in 3D space ignores elbow collisions with shelves and gets trapped behind concave obstacles.
4. **Simple picture:** Turning the problem of carrying a bulky L-shaped sofa around a tight hallway corner into tracing a single pencil line through a pre-marked maze of allowed sofa positions and angles.
5. **What would disprove it:** If a narrow doorway passage occupies a tiny fraction of high-dimensional joint space, uniform random sampling misses the passage unless guided by convex free regions or informed sampling.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Solving a Rubik's cube as a path of valid cube states rather than staring at one single colored sticker.
- **Where the analogy breaks:** A Rubik's cube has discrete finite moves, whereas robot joint angles form a continuous high-dimensional space where exact obstacle boundaries are too complex to write down explicitly.
- **Boundary / counterexample:** When the only safe passage is a narrow corridor in high-dimensional joint space, uniform random sampling fails to cross it within a fixed sample budget.
- **Transfer puzzle:** A factory painting arm moves its spray nozzle in a straight 3D line between two car panels, and its upper arm slams into the car roof. *Why did straight-line hand planning fail, and how does joint-space planning prevent the crash?*
  - *Strong answer:* Explains full-body configuration-space planning (RRT/PRM or GCS over convex free sets) so every link's collision constraints are checked jointly.
  - *Common misconception:* Thinks a straight line for the end-effector in 3D is always the shortest safe robot motion.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Configuration space (C-space)** (The space of all joint-angle vectors where the entire robot reduces to one point.), **Graphs of Convex Sets (GCS)** (Connecting convex collision-free regions in C-space to find shortest collision-free paths without blind random sampling.)
- **Source:** `research/deep-surveys/configuration-space-collision-free-planning.md` (SHA-256: `8b91e4ff98dfe730…`)
- **What proof does not establish:** Kinematic C-space planning does not capture dynamic contact forces, friction, or momentum constraints during contact-rich manipulation.
