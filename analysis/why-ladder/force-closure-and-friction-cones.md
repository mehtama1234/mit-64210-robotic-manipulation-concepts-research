# Why Grasping Without Crushing Depends on Friction Cones Rather Than Raw Squeeze Force

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mit64210-friction-cones`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/mit-manipulation-toc.html`
- **SHA-256:** `6c90e02122fe27f465a9a3736c9a6011595699cc3338bac83ca6019482ec4263`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Grasp planning models Coulomb friction cones at each finger contact and checks force closure—whether contact forces inside the cones can resist any external wrench.
2. **Why it helps:** Aligning finger contacts so opposing normals sit inside each other's friction cones holds an object firmly without needing huge crushing forces that slip or break fragile objects.
3. **Why that matters (`boundary_constraint` limit):** If a contact angle lies outside the friction cone, squeezing harder actually increases the sideways slipping force proportionally, shooting the object out of the hand.
4. **Simple picture:** Pinching a wet bar of soap near its tapered ends makes it shoot out faster the harder you squeeze, whereas placing fingers on two flat opposite faces lifts it effortlessly.
5. **Disproof test:** Oil the object's surface so the friction coefficient drops near zero: previously safe angled grasps immediately slip out regardless of how hard the gripper squeezes.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `angle`, `grip`, `slip`, `squeeze`, `cone`
- **Question & purpose:** Why does squeezing a slippery object harder sometimes make it shoot out of your fingers faster?
- **Plain answer:** Friction only resists sideways slide up to a fixed angle cone set by how rough the surfaces are. If your fingers press at a slope outside that cone, every extra ounce of squeeze creates more sideways push than grip can hold. Placing fingers on opposing faces inside the cone keeps the object locked without slip.
- **Answer-changing condition:** If the surface gets wet or oily, the safe friction cone shrinks sharply and a grasp that worked dry will suddenly slip.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Trying to pick up a wet cherry tomato with smooth chopsticks from a steep angle versus gripping its widest opposite sides.
- **What the analogy does NOT preserve:** Human fingers deform softly around objects to create a patch of contact that also resists twisting, whereas rigid point-contact models ignore soft-pad twist resistance.
- **Unfamiliar transfer puzzle:** A warehouse robot drops tapered cardboard cones whenever it increases gripper pinch force. Why does raising force fail, and what geometric change fixes the grasp?
- **Same mechanism:** On a steep taper outside the friction cone, normal force creates a net upward ejection component proportional to squeeze force; shifting contact points or adding a compliant cradle restores force closure.

### Transfer Rubric

- **Strong:** Explains that the taper angle exceeds the friction cone so higher squeeze increases ejection force, and fixes it via antipodal/caged contact geometry or higher-friction pads.
- **Partial:** Notes the cone is too steep without explaining why higher pinch force worsens slip.
- **Misconception:** Assumes increasing gripper motor torque always prevents an object from slipping.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Coulomb friction cone** | The geometric cone of safe push angles where surface friction prevents sliding. |
| **Antipodal force closure** | A grasp where the line joining two contact points lies inside both friction cones so all disturbances are resisted. |

### Evidence Boundaries

- **Boundaries:** Covers rigid-body Coulomb friction cones from MIT 6.4210; soft deformable fingers add torsional friction not captured by point contacts.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/mit-manipulation-toc.html: Geometric Pose Estimation and Antipodal Grasping
