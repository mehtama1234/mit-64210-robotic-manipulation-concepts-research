"""Zero-GPU Lab 01: Coulomb Friction Cones & Antipodal Force Closure."""
from __future__ import annotations

import math


def net_ejection_force(squeeze_n: float, slope_deg: float, mu: float) -> float:
    theta = math.radians(slope_deg)
    tangential_push = squeeze_n * math.sin(theta)
    max_friction = mu * squeeze_n * math.cos(theta)
    return max(0.0, tangential_push - max_friction)


def simulate() -> dict:
    mu_dry = 0.50
    mu_oiled = 0.10
    cone_half_angle_dry_deg = math.degrees(math.atan(mu_dry))
    cone_half_angle_oiled_deg = math.degrees(math.atan(mu_oiled))

    # Compare grasping at 15 deg (inside dry cone) vs 35 deg (outside dry cone)
    eject_15_low_squeeze = net_ejection_force(10.0, 15.0, mu_dry)
    eject_15_high_squeeze = net_ejection_force(100.0, 15.0, mu_dry)
    eject_35_low_squeeze = net_ejection_force(10.0, 35.0, mu_dry)
    eject_35_high_squeeze = net_ejection_force(100.0, 35.0, mu_dry)
    eject_15_oiled = net_ejection_force(50.0, 15.0, mu_oiled)

    return {
        "lab_id": "lab01_force_closure_and_friction_cones",
        "topic": "Force Closure and Friction Cones",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "dry_cone_half_angle_deg": round(cone_half_angle_dry_deg, 2),
            "oiled_cone_half_angle_deg": round(cone_half_angle_oiled_deg, 2),
            "eject_15deg_10N": round(eject_15_low_squeeze, 3),
            "eject_15deg_100N": round(eject_15_high_squeeze, 3),
            "eject_35deg_10N": round(eject_35_low_squeeze, 3),
            "eject_35deg_100N": round(eject_35_high_squeeze, 3),
            "eject_15deg_oiled_50N": round(eject_15_oiled, 3),
        },
        "takeaway": (
            f"Inside the {cone_half_angle_dry_deg:.1f}-deg dry friction cone, 15-deg contacts hold at 0 N ejection; "
            f"at 35 deg outside the cone, 10x squeeze multiplies ejection force 10x ({eject_35_low_squeeze:.2f} N -> {eject_35_high_squeeze:.2f} N)."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
