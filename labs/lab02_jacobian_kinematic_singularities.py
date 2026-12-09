"""Zero-GPU Lab 02: Jacobian Kinematic Singularities & Damped Least-Squares IK."""
from __future__ import annotations

import math


def two_link_jacobian(q1: float, q2: float, l1: float = 1.0, l2: float = 1.0) -> tuple[list[list[float]], float]:
    s1, c1 = math.sin(q1), math.cos(q1)
    s12, c12 = math.sin(q1 + q2), math.cos(q1 + q2)
    j11 = -l1 * s1 - l2 * s12
    j12 = -l2 * s12
    j21 = l1 * c1 + l2 * c12
    j22 = l2 * c12
    det = j11 * j22 - j12 * j21
    return [[j11, j12], [j21, j22]], det


def solve_ik_norms(q2_deg: float, damping: float) -> tuple[float, float]:
    """Return (joint_speed_norm, tracking_error_norm) for outward unit x-velocity at q1=0."""
    j, _ = two_link_jacobian(0.0, math.radians(q2_deg))
    # J J^T (2x2 symmetric) + lambda^2 I
    a = j[0][0] ** 2 + j[0][1] ** 2 + damping ** 2
    b = j[0][0] * j[1][0] + j[0][1] * j[1][1]
    c = j[1][0] ** 2 + j[1][1] ** 2 + damping ** 2
    det = a * c - b * b
    # Solve (J J^T + lambda^2 I) y = [1, 0]^T
    if abs(det) < 1e-18:
        return float("inf"), 0.0
    y0 = c / det
    y1 = -b / det
    dq0 = j[0][0] * y0 + j[1][0] * y1
    dq1 = j[0][1] * y0 + j[1][1] * y1
    qd_norm = math.hypot(dq0, dq1)
    vx = j[0][0] * dq0 + j[0][1] * dq1
    vy = j[1][0] * dq0 + j[1][1] * dq1
    err_norm = math.hypot(vx - 1.0, vy - 0.0)
    return qd_norm, err_norm


def simulate() -> dict:
    undamped_bent_qdot, _ = solve_ik_norms(45.0, 0.0)
    undamped_near_sing_qdot, _ = solve_ik_norms(0.5, 0.0)
    damped_near_sing_qdot, damped_err = solve_ik_norms(0.5, 0.05)

    return {
        "lab_id": "lab02_jacobian_kinematic_singularities",
        "topic": "Jacobian Kinematic Singularities",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "bent_45deg_undamped_qdot": round(undamped_bent_qdot, 3),
            "near_straight_0_5deg_undamped_qdot": round(undamped_near_sing_qdot, 2),
            "near_straight_0_5deg_damped_qdot": round(damped_near_sing_qdot, 3),
            "damped_tracking_error": round(damped_err, 4),
            "speed_reduction_factor": round(undamped_near_sing_qdot / damped_near_sing_qdot, 1),
        },
        "takeaway": (
            f"At 0.5 deg from a straight elbow, undamped IK commands {undamped_near_sing_qdot:.1f} rad/s; "
            f"a 0.05 damping cushion caps joint speed to {damped_near_sing_qdot:.2f} rad/s."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
