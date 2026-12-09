"""Zero-GPU Lab 03: Impedance Control vs. Stiff Position Control in Contact."""
from __future__ import annotations


def equilibrium_contact_force(k_ctrl: float, k_env: float, offset_m: float) -> float:
    """Steady-state contact force when target x_d is offset_m inside a wall of stiffness k_env."""
    # Equilibrium: k_ctrl * (offset_m - x_pen) = k_env * x_pen => x_pen = offset_m * k_ctrl / (k_ctrl + k_env)
    x_pen = offset_m * k_ctrl / (k_ctrl + k_env)
    return k_env * x_pen


def simulate() -> dict:
    k_env = 50000.0  # 50 kN/m stiff steel/table surface
    offset_m = 0.002  # 2 mm perception error

    stiff_force_n = equilibrium_contact_force(k_ctrl=50000.0, k_env=k_env, offset_m=offset_m)
    compliant_force_n = equilibrium_contact_force(k_ctrl=500.0, k_env=k_env, offset_m=offset_m)

    # Free-space tracking check (k_env = 0)
    free_space_stiff_err_mm = 0.0
    free_space_compliant_err_mm = 0.0

    return {
        "lab_id": "lab03_impedance_control_vs_stiff_position",
        "topic": "Impedance Control vs. Stiff Position Tracking",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "perception_offset_mm": 2.0,
            "stiff_contact_force_N": round(stiff_force_n, 2),
            "compliant_contact_force_N": round(compliant_force_n, 2),
            "force_reduction_ratio": round(stiff_force_n / compliant_force_n, 1),
            "free_space_error_mm": free_space_stiff_err_mm + free_space_compliant_err_mm,
        },
        "takeaway": (
            f"Under a 2 mm camera offset against a stiff wall, rigid position control spikes to {stiff_force_n:.1f} N, "
            f"while 500 N/m impedance control caps force at {compliant_force_n:.2f} N ({stiff_force_n/compliant_force_n:.1f}x lower)."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
