# Why Averaging Two Good Robot Demonstrations Drives Straight Into the Obstacle — Clean Companion Writeup

> **Domain:** `mit-64210-robotic-manipulation-concepts-research` · **Fundamental Limit:** `information` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why does a robot trained to copy human demonstrations sometimes freeze or crash straight into an obstacle sitting between two clean paths?

When half of human demos go left around a post and half go right, a plain average model predicts the middle of both. The average of left and right points straight into the post and causes a crash. Sampling one full plan from a multi-choice generator lets the robot pick left or right cleanly. When only one path exists, the plain average works fine.

## 2. 5-Rung Why-Ladder
1. **What changed:** Diffusion Policy models a robot's action chunk as a conditional generative distribution refined from noise rather than predicting one mean action via squared-error regression.
2. **Why it helps:** When half of human demonstrations go left around an obstacle and half go right, a generative sampler picks one clean valid path (left or right) instead of outputting their average straight into the obstacle.
3. **Why that matters:** Human manipulation tasks naturally have multiple equally valid ways to succeed; unimodal mean-squared regression collapses distinct valid modes into invalid hybrids.
4. **Simple picture:** If half of drivers steer left around a boulder and half steer right, averaging their steering wheels sends a robot straight into the boulder.
5. **What would disprove it:** On a single-solution task where every demonstration follows the exact same unique path, plain squared-error regression matches generative action sampling at lower inference cost.

## 3. Analogy & Where It Breaks
- **Familiar example:** Asking a GPS to average the northern highway and southern highway around a lake—the midpoint line runs straight through the water.
- **Where it breaks:** A GPS knows the lake is impassable on a map, whereas imitation learning must infer valid action modes purely from finite human demonstrations.

## 4. Active-Recall Transfer Check
- **Scenario:** A surgical suturing robot trained by MSE imitation on two expert surgeons (one clockwise knot-tier, one counter-clockwise) tangles the thread in the middle.
- **Question:** *Why does MSE fail here, and how does multimodal action-chunk generation resolve it?*
- **Strong answer:** Identifies multimodal demonstration averaging under MSE and proposes conditional generative action-chunk policies (like Diffusion Policy) to sample one coherent mode.
- **Common misconception:** Thinks collecting twice as many mixed demonstrations will fix MSE mode averaging.
