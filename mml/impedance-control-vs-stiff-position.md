# Why Acting Like a Soft Spring Beats Rigid Position Tracking During Contact

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** stiff, spring, bump, force, yield

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why do rigid industrial robot arms snap pegs or dent tables when a hole is off by just two millimeters?

A stiff arm tries to force its hand to an exact point no matter what sits in the way. When a camera is off by two millimeters and the hand hits a solid wall, a stiff controller cranks motor force until something breaks. Acting like a soft spring lets the hand yield gently on a bump and slide into place. In open air far from obstacles, stiff tracking works fine.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Impedance control commands joint torques that make the robot hand behave like a programmable virtual spring-damper instead of enforcing rigid millimeter position targets.
2. **Why it helps:** When the robot touches a stiff table or peg-hole wall with 2 mm of perception error, a virtual spring yields gently with bounded force instead of commanding infinite torque and jamming.
3. **Why that matters:** Rigid position control over stiff physical contact turns tiny sensor uncertainty into destructive contact forces.
4. **Simple picture:** Wiping a chalkboard with a relaxed wrist that presses gently along the glass instead of locking your arm rigid like a steel battering ram.
5. **What would disprove it:** Command a stiff position controller 3 mm inside a steel table: contact force spikes to the motor torque limit immediately, whereas a compliant spring caps force at stiffness times 3 mm.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Opening a sticky cabinet door by letting your hand follow the hinge arc rather than pulling in a rigid straight line.
- **Where the analogy breaks:** Human arms have mechanical muscle compliance built into tendons, whereas electric robot arms synthesize compliance through high-rate torque feedback loops that can oscillate if delayed.
- **Boundary / counterexample:** Virtual impedance requires low-latency torque sensing or backdrivable actuators; excessive loop delay causes contact chatter.
- **Transfer puzzle:** A surgical robot inserts a probe into tissue that moves 2 mm with breathing. *Why is compliant force control safer than high-gain position tracking, and what hardware limit still matters?*
  - *Strong answer:* Explains that high-gain position control converts 2 mm motion uncertainty into huge contact force spikes, whereas impedance control caps force via programmable stiffness and damping.
  - *Common misconception:* Thinks buying a more precise motor encoder eliminates contact jamming under environment uncertainty.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Impedance control** (Controlling the spring-and-damper force response of a robot hand rather than forcing rigid coordinates.), **Contact jamming** (Wedging caused when rigid position commands fight stiff physical geometry under small alignment errors.)
- **Source:** `research/deep-surveys/impedance-control-vs-stiff-position.md` (SHA-256: `e5601bb35a9168c6…`)
- **What proof does not establish:** Low-stiffness impedance alone cannot guarantee stability if torque feedback loops have large communication delays.
