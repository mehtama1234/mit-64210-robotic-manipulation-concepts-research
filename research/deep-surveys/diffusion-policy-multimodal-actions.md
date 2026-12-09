# Deep Survey: Diffusion Policy and Multimodal Action Generation

- **Repository:** `mit-64210-robotic-manipulation-concepts-research`
- **Topic Slug:** `diffusion-policy-multimodal-actions`
- **Primary Source:** `raw-material/sources/mit-manipulation-toc.html` (SHA-256: `6c90e02122fe27f465a9a3736c9a6011595699cc3338bac83ca6019482ec4263`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/diffusion-policy-multimodal-actions.json`
- **Course Anchor:** Chapter 6 (*Motion Planning*) and Chapter 11 (*Reinforcement Learning*) in `raw-material/sources/mit-manipulation-toc.html`, and `analysis/why-ladder/diffusion-policy-multimodal-actions.json` (*Behavior Cloning and Diffusion Policy*)

## 1. Core Mechanism
Human manipulation demonstrations are naturally **multimodal**: when an obstacle sits between a robot and its target, half of valid demonstrations may steer left while the other half steer right. Standard behavior cloning trained with mean-squared error (MSE) regression predicts the conditional expectation $\mathbb{E}[a \mid s]$ of the demonstration distribution. When two distinct valid modes are equally represented, their average lies dead-center between them—steering the robot straight into the obstacle.

**Diffusion Policy** replaces unimodal point regression with a conditional generative model that represents the full distribution $p(a_{t:t+H} \mid o_t)$ over coherent multi-step **action chunks**. Starting from Gaussian noise, iterative denoising steps follow the learned score field toward *one* coherent mode (either left *or* right), committing to a complete collision-free trajectory chunk without averaging incompatible paths.

## 2. Failure Mode and Boundary Condition
The MSE averaging failure depends directly on the **mode balance** in the training demonstrations. When demonstrations are evenly split (e.g., $50\%$ left, $50\%$ right), the MSE mean lands directly on the obstacle. As one mode dominates (increasing the mode fraction $p$ toward $1.0$), the MSE mean shifts away from the center until it crosses outside the obstacle boundary—a sharp crossover where unimodal regression transitions from crashing to clearing, while multimodal denoising succeeds across all mode balances. Conversely, on strictly unimodal tasks with a single unique path, MSE regression matches generative sampling at much lower inference cost; and diffusion policies still fail outside the visual or spatial support of training demonstrations.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-manipulation-toc.html` and `analysis/why-ladder/diffusion-policy-multimodal-actions.json`.
- Covers multimodal visuomotor imitation concepts from MIT 6.4210; real-world deployment also depends on receding-horizon replanning latency and out-of-distribution visual generalization.
- Verified deterministically in `labs/lab06_diffusion_policy_multimodal_actions.py` by comparing MSE mean regression against iterative score-based denoising on a bimodal obstacle-avoidance task and sweeping mode-balance fraction $p$ to locate the exact collision crossover.
