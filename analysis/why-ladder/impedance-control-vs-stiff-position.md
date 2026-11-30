# Why Acting Like a Soft Spring Beats Rigid Position Tracking During Contact

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mit64210-impedance-control`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/mit-manipulation-toc.html`
- **SHA-256:** `6c90e02122fe27f465a9a3736c9a6011595699cc3338bac83ca6019482ec4263`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Impedance/stiffness control commands joint torques that make the robot hand behave like a programmable virtual spring-damper instead of enforcing rigid millimeter position targets.
2. **Why it helps:** When the robot touches a stiff table or peg-hole wall with 2 mm of perception error, a virtual spring yields gently with bounded force instead of commanding infinite torque and jamming.
3. **Why that matters (`boundary_constraint` limit):** Rigid position control over stiff physical contact turns tiny sensor uncertainty into destructive contact forces.
4. **Simple picture:** Wiping a chalkboard with a relaxed wrist that presses gently along the glass instead of locking your arm rigid like a steel battering ram.
5. **Disproof test:** If you command a stiff position controller 3 mm inside a steel table, contact force spikes to the motor torque limit immediately; a compliant spring caps force at stiffness times 3 mm.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `stiff`, `spring`, `bump`, `force`, `yield`
- **Question & purpose:** Why do rigid industrial robot arms snap pegs or dent tables when a hole is off by just two millimeters?
- **Plain answer:** A stiff arm tries to force its hand to an exact target point no matter what sits in the way. If a camera is off by two millimeters and the hand hits a solid wall, a stiff controller cranks motor force to maximum until something breaks. Making the arm act like a tuned spring lets it yield gently on a bump and slide right into the hole.
- **Answer-changing condition:** In open free space far from any solid obstacle, a stiff arm tracks fast paths accurately without causing any contact force spike.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Opening a sticky cabinet door by letting your hand follow the hinge arc rather than pulling in a rigid straight line.
- **What the analogy does NOT preserve:** Human arms have mechanical muscle compliance built into tendons, whereas electric robot arms often synthesize compliance through high-rate torque feedback loops that can oscillate if delayed.
- **Unfamiliar transfer puzzle:** A surgical robot inserts a probe into tissue that moves 2 mm with breathing. Why is compliant force/impedance control safer than high-gain position tracking?
- **Same mechanism:** Controlled compliance bounds peak contact force under millimeter geometric uncertainty.

### Transfer Rubric

- **Strong:** Explains that high-gain position control converts 2 mm motion uncertainty into huge contact force spikes, whereas impedance control caps force via programmable stiffness and damping.
- **Partial:** Says softer control is gentler without linking contact stiffness to perception/position error.
- **Misconception:** Thinks buying a more precise motor encoder eliminates contact jamming under environment uncertainty.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Impedance / stiffness control** | Controlling the spring-and-damper force response of a robot hand rather than forcing rigid coordinates. |
| **Contact jamming** | Wedging caused when rigid position commands fight stiff physical geometry under small alignment errors. |

### Evidence Boundaries

- **Boundaries:** Covers virtual spring-damper contact control from MIT 6.4210; requires low-latency torque sensing or backdrivable actuators.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/mit-manipulation-toc.html: Force Control and Impedance Control
