# Why Averaging Two Good Robot Demonstrations Drives Straight Into the Obstacle

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mit64210-diffusion-policy`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/mit-manipulation-toc.html`
- **SHA-256:** `6c90e02122fe27f465a9a3736c9a6011595699cc3338bac83ca6019482ec4263`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Diffusion Policy models a robot's action chunk as a conditional generative distribution refined from noise rather than predicting one mean action via squared-error regression.
2. **Why it helps:** When half of human demonstrations go left around an obstacle and half go right, a generative sampler picks one clean valid path (left OR right) instead of outputting their average straight into the obstacle.
3. **Why that matters (`information` limit):** Human manipulation tasks naturally have multiple equally valid ways to succeed; unimodal mean-squared regression collapses distinct valid modes into invalid hybrids.
4. **Simple picture:** If half of drivers steer left around a boulder and half steer right, averaging their steering wheels sends a robot straight into the boulder.
5. **Disproof test:** On a single-solution task where every demonstration follows the exact same unique path, plain squared-error regression matches generative action sampling at lower inference cost.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `left`, `right`, `average`, `crash`, `pick`
- **Question & purpose:** Why does a robot trained to copy human demonstrations sometimes freeze or crash straight into an obstacle sitting between two clean paths?
- **Plain answer:** When half of human demos go left around a post and half go right, a simple regression model learns to output the average of both. The average of left and right points straight into the post and causes a crash. Generating one full action plan from a multi-choice distribution lets the robot pick either left or right cleanly.
- **Answer-changing condition:** If a task only ever has one single valid path with no forks, predicting the plain average works cleanly and runs faster.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Asking a GPS to average the northern highway and southern highway around a lake—the midpoint line runs straight through the water.
- **What the analogy does NOT preserve:** A GPS knows the lake is impassable on a map, whereas imitation learning must infer valid action modes purely from finite human demonstrations.
- **Unfamiliar transfer puzzle:** A surgical suturing robot trained by MSE imitation on two expert surgeons (one clockwise knot-tier, one counter-clockwise) tangles the thread in the middle. Why?
- **Same mechanism:** MSE regression averages two incompatible valid demonstration modes into an invalid midpoint action; multimodal action-chunk generation resolves mode collapse.

### Transfer Rubric

- **Strong:** Identifies multimodal demonstration averaging under MSE and proposes conditional generative action-chunk policies (like Diffusion Policy) to sample one coherent mode.
- **Partial:** Suggests training only on one surgeon's data without explaining why MSE fails on multimodal distributions.
- **Misconception:** Thinks collecting twice as many mixed demonstrations will fix MSE mode averaging.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Diffusion Policy** | A visuomotor policy that generates coherent multi-step action chunks via iterative denoising to represent multimodal behaviors. |
| **Action-chunking** | Predicting a short coherent sequence of future actions together so the robot stays committed to one chosen mode. |

### Evidence Boundaries

- **Boundaries:** Covers multimodal visuomotor imitation from MIT 6.4210; diffusion policies still fail outside the spatial/visual support of training demos.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/mit-manipulation-toc.html: Behavior Cloning and Diffusion Policy
