"""Zero-GPU Lab 06: Diffusion Policy & Multimodal Action Generation vs MSE Regression."""
from __future__ import annotations

import math
import random


def mse_mean_offset(p_left: float, mode_offset: float = 0.8) -> float:
    """Conditional expectation E[y | s] for mixture p_left*(+mode) + (1-p_left)*(-mode)."""
    return (2.0 * p_left - 1.0) * mode_offset


def score_mixture_1d(y: float, p_left: float, mode_offset: float = 0.8, sigma: float = 0.12) -> float:
    """Exact log-density gradient d/dy log(p*N(+m, s^2) + (1-p)*N(-m, s^2))."""
    var = sigma * sigma
    log_w1 = math.log(max(1e-9, p_left)) - 0.5 * ((y - mode_offset) ** 2) / var
    log_w2 = math.log(max(1e-9, 1.0 - p_left)) - 0.5 * ((y + mode_offset) ** 2) / var
    m_max = max(log_w1, log_w2)
    w1 = math.exp(log_w1 - m_max)
    w2 = math.exp(log_w2 - m_max)
    r1 = w1 / (w1 + w2)
    r2 = 1.0 - r1
    return r1 * (-(y - mode_offset) / var) + r2 * (-(y + mode_offset) / var)


def sample_denoising(p_left: float, n_rollouts: int = 20, obs_radius: float = 0.35) -> tuple[float, float]:
    """Deterministic seeded Langevin/denoising sampler; returns (clearance_rate, mean_abs_offset)."""
    rng = random.Random(7)
    cleared = 0
    abs_offsets = []
    for _ in range(n_rollouts):
        y = rng.gauss(0.0, 0.9)
        for step in range(40):
            sigma = 0.45 * (0.94 ** step) + 0.10
            grad = score_mixture_1d(y, p_left, mode_offset=0.8, sigma=sigma)
            noise_scale = 0.08 * (0.90 ** step)
            y = y + 0.025 * grad + noise_scale * rng.gauss(0.0, 1.0)
        abs_offsets.append(abs(y))
        if abs(y) > obs_radius:
            cleared += 1
    return cleared / n_rollouts, sum(abs_offsets) / len(abs_offsets)


def simulate() -> dict:
    obs_radius = 0.35
    mode_offset = 0.80
    # Crossover p* where MSE mean |(2p - 1)*0.8| > 0.35 -> p* = 0.5 + 0.35 / 1.6 = 0.71875
    crossover_p = 0.5 + obs_radius / (2.0 * mode_offset)

    sweep = []
    for p_left in (0.50, 0.60, 0.70, 0.75, 0.85, 0.95):
        y_mse = mse_mean_offset(p_left, mode_offset)
        mse_clears = abs(y_mse) > obs_radius
        diff_clear_rate, diff_abs_y = sample_denoising(p_left, n_rollouts=20, obs_radius=obs_radius)
        sweep.append({
            "p_left": p_left,
            "mse_y": round(y_mse, 3),
            "mse_clears_obstacle": mse_clears,
            "denoising_clear_rate": round(diff_clear_rate, 2),
            "denoising_mean_abs_y": round(diff_abs_y, 3),
        })

    return {
        "lab_id": "lab06_diffusion_policy_multimodal_actions",
        "topic": "Diffusion Policy and Multimodal Action Generation",
        "fundamental_limit": "information",
        "metrics": {
            "obstacle_radius": obs_radius,
            "mse_clearance_crossover_p": round(crossover_p, 5),
            "symmetric_50_50_mse_y": sweep[0]["mse_y"],
            "symmetric_50_50_denoising_clear_rate": sweep[0]["denoising_clear_rate"],
            "mode_balance_sweep": sweep,
        },
        "takeaway": (
            f"At 50/50 split, MSE predicts y={sweep[0]['mse_y']} dead-center into the obstacle (radius {obs_radius}), "
            f"only clearing above crossover p*={crossover_p:.3f}; score-based denoising clears at "
            f"{sweep[0]['denoising_clear_rate']*100:.0f}% across all mode balances."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
