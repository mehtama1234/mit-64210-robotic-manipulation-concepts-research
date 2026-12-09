# Deep Survey: Jacobian Kinematic Singularities and Damped Inverse Kinematics

- **Repository:** `mit-64210-robotic-manipulation-concepts-research`
- **Topic Slug:** `jacobian-kinematic-singularities`
- **Primary Source:** `raw-material/sources/mit-manipulation-toc.html` (SHA-256: `6c90e02122fe27f465a9a3736c9a6011595699cc3338bac83ca6019482ec4263`, `selected_sections_read`)
- **Promoted From:** `analysis/why-ladder/jacobian-kinematic-singularities.json`
- **Course Anchor:** Chapter 3 (*Basic Pick and Place* — Differential Inverse Kinematics) in `raw-material/sources/mit-manipulation-toc.html`

## 1. Core Mechanism
Differential inverse kinematics maps a desired end-effector velocity $\dot{x}$ to joint angular velocities $\dot{q}$ using the geometric Jacobian $J(q)$:
$$\dot{x} = J(q)\,\dot{q}$$

In normal postures away from workspace boundaries or aligned axes, $J(q)$ has full row rank and its pseudoinverse $J^+$ produces smooth, bounded joint speeds. When an arm approaches a **kinematic singularity**—such as fully straightening its elbow or aligning two rotary axes—the smallest singular value $\sigma_{\min}(J)$ drops toward zero. The arm physically loses the ability to move the hand along the singular direction.

## 2. Failure Mode and Damped Regularization
If an undamped pseudoinverse $J^+$ is asked to move the hand even slightly along the lost direction, dividing by $\sigma_{\min}(J) \approx 0$ commands joint velocities $\dot{q}$ that blow up toward infinity, causing violent joint whips.

**Damped least-squares (DLS) inverse kinematics** replaces the raw inverse with:
$$\dot{q} = J^T (J J^T + \lambda^2 I)^{-1} \dot{x}$$
where $\lambda > 0$ is a small damping cushion. Each singular value $\sigma_i$ is inverted as $\frac{\sigma_i}{\sigma_i^2 + \lambda^2}$, which smoothly decays to $0$ as $\sigma_i \to 0$. This trades a small amount of tracking accuracy along the impossible direction for bounded, safe joint speeds.

## 3. Evidence Boundaries
- Pinned to `raw-material/sources/mit-manipulation-toc.html` and `analysis/why-ladder/jacobian-kinematic-singularities.json`.
- Differential kinematics is local; avoiding large obstacles or escaping deep singular traps still requires global configuration-space motion planning.
- Verified deterministically in `labs/lab02_jacobian_kinematic_singularities.py` by sweeping a two-link planar arm elbow angle toward $0$ (fully extended) and comparing undamped vs. damped joint velocity norms.
