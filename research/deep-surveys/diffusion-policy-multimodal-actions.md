# Step-by-Step Denoising Avoids the Mid-Obstacle Trap of Averaging Two Valid Paths

- **Repository:** `mit-64210-robotic-manipulation-concepts-research`
- **Topic Slug:** `diffusion-policy-multimodal-actions`
- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Primary Source:** `raw-material/sources/mit-manipulation-toc.html` (SHA-256: `6c90e02122fe27f465a9a3736c9a6011595699cc3338bac83ca6019482ec4263`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/diffusion-policy-multimodal-actions.json`
- **Course Anchor:** Chapter 6 (*Motion Planning*) and Chapter 11 (*Reinforcement Learning*) in `raw-material/sources/mit-manipulation-toc.html`, and `analysis/why-ladder/diffusion-policy-multimodal-actions.json` (*Behavior Cloning and Diffusion Policy*)

**Why does a robot trained by averaging human demonstrations steer straight into an obstacle that every single human avoided?**

## 1. Core Mechanism
Human demonstrations often have **multiple valid choices**: when a post sits between a robot and its goal, half of valid demonstrations may steer left while the other half steer right. Standard behavior cloning trained with mean-squared error predicts the average action $\mathbb{E}[a \mid s]$ across all demonstrations seen from that state. When two opposite choices are equally common, their average lies dead-center between them—steering the robot straight into the post.

**Diffusion Policy** replaces single-point averaging with a conditional generative policy over multi-step **action chunks** $p(a_{t:t+H} \mid o_t)$. Starting from random noise, iterative denoising steps follow the learned gradient field toward *one* coherent choice (either left *or* right), committing to a complete collision-free chunk without blending incompatible paths.

## 2. Failure Mode and Boundary Condition
The averaging crash depends directly on the **mode balance** in the training data. In `labs/lab06_diffusion_policy_multimodal_actions.py` (obstacle radius $0.35$, valid paths at $y = \pm 0.8$), a $50/50$ split causes mean-squared-error averaging to predict $y = 0.0$ dead-center into the obstacle. As one side becomes more frequent, the average shifts outward until it crosses the obstacle edge at $p^* = 0.71875$ ($71.9\%$ one-sided): at $p = 0.50, 0.60, 0.70$ averaging crashes, and only at $p \ge 0.75$ does it clear. Step-by-step denoising clears the obstacle $100\%$ of the time across every mode balance ($0.50$ through $0.95$) with mean $|y| = 0.8$. On strictly single-path tasks, however, simple averaging matches denoising at lower compute cost, and diffusion policies still fail outside the camera or spatial coverage of training demonstrations.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-manipulation-toc.html` and `analysis/why-ladder/diffusion-policy-multimodal-actions.json`.
- Covers multimodal visuomotor imitation concepts from MIT 6.4210; real-world deployment also depends on replanning speed and out-of-distribution visual generalization.
- Verified deterministically in `labs/lab06_diffusion_policy_multimodal_actions.py` and recorded in `data/exports/lab-verification-results.json`.
