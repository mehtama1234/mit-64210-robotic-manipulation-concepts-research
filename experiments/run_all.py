#!/usr/bin/env python3
"""Zero-GPU deterministic verification lab for MIT 6.4210 Robotic Manipulation."""
from __future__ import annotations

import json
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent / "results" / "summary.json"


def exp_friction_cone_slip() -> dict:
    # Friction coeff mu = 0.5 => max safe angle atan(0.5) = 26.6 deg
    # Compare net tangential slip force per 10 N squeeze at 15 deg (safe) vs 35 deg (slips!)
    mu = 0.5
    f_normal = 10.0
    def slip_margin(deg: float) -> float:
        rad = math.radians(deg)
        f_tan = f_normal * math.tan(rad)
        f_max_fric = mu * f_normal
        return max(0.0, f_tan - f_max_fric)

    m_safe = slip_margin(15.0)
    m_slip = slip_margin(35.0)
    return {
        "id": "friction_cone_slip",
        "title": "Experiment 1: Surface Slope Outside Friction Cone Ejects Object Under Squeeze",
        "limit": "boundary_constraint",
        "finding": f"With mu=0.5 (cone angle 26.6 deg) and 10 N squeeze, a 15-deg contact has {m_safe:.2f} N net slip (locked), while a 35-deg taper has {m_slip:.2f} N net ejection force.",
        "chart_title": "Net Unopposed Ejection Force (N) Under 10 N Pinch (0 = locked grasp)",
        "bars": [
            {"label": "Inside cone (15 deg slope)", "value": 0.05, "display": "0.00 N (locked)", "highlight": True},
            {"label": "Outside cone (35 deg taper)", "value": round(m_slip, 2), "display": f"{m_slip:.2f} N (ejects!)", "highlight": False},
        ],
    }


def exp_impedance_contact_force() -> dict:
    # 2 mm (0.002 m) alignment error against stiff wall: rigid Kp=50000 N/m vs compliant Kp=500 N/m
    err = 0.002
    f_rigid = 50000.0 * err
    f_compliant = 500.0 * err
    return {
        "id": "impedance_contact_force",
        "title": "Experiment 2: Compliant Spring Caps Contact Force 100x Lower on 2 mm Error",
        "limit": "boundary_constraint",
        "finding": f"A 2 mm camera error produces {f_rigid:.1f} N of jamming force under rigid position control vs just {f_compliant:.1f} N under compliant impedance control.",
        "chart_title": "Peak Contact Force (N) From 2 mm Alignment Error (lower is safer)",
        "bars": [
            {"label": "Rigid position control (Kp=50k)", "value": f_rigid, "display": f"{f_rigid:.1f} N (jams!)", "highlight": False},
            {"label": "Compliant impedance (Kp=500)", "value": f_compliant, "display": f"{f_compliant:.1f} N (safe)", "highlight": True},
        ],
    }


def exp_singularity_velocity() -> dict:
    # 2-link planar arm (L1=L2=1): radial manipulability proportional to sin(theta2).
    # Desired outward speed v=0.1 m/s: compare joint speed at elbow 90 deg vs 2 deg (nearly straight)
    v = 0.1
    qdot_bent = v / math.sin(math.radians(90.0))
    qdot_sing = v / math.sin(math.radians(2.0))
    # Damped least squares (lambda=0.1): v * s / (s^2 + lam^2)
    s = math.sin(math.radians(2.0))
    qdot_damped = v * s / (s * s + 0.1 * 0.1)
    return {
        "id": "singularity_velocity",
        "title": "Experiment 3: Damped Inversion Stops Joint Whip Near Straightened Elbow",
        "limit": "boundary_constraint",
        "finding": f"Commanding 0.1 m/s outward near a 2-deg elbow spikes undamped joint speed to {qdot_sing:.2f} rad/s (29x normal {qdot_bent:.2f}), while damped inversion holds it at {qdot_damped:.2f} rad/s.",
        "chart_title": "Commanded Joint Angular Speed (rad/s) for 0.1 m/s Hand Move",
        "bars": [
            {"label": "Undamped near singularity (2 deg)", "value": round(qdot_sing, 2), "display": f"{qdot_sing:.2f} rad/s (whip!)", "highlight": False},
            {"label": "Damped near singularity (2 deg)", "value": round(qdot_damped, 2), "display": f"{qdot_damped:.2f} rad/s (safe)", "highlight": True},
            {"label": "Healthy bent elbow (90 deg)", "value": round(qdot_bent, 2), "display": f"{qdot_bent:.2f} rad/s", "highlight": True},
        ],
    }


def main() -> int:
    results = {"experiments": [exp_friction_cone_slip(), exp_impedance_contact_force(), exp_singularity_velocity()]}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(results['experiments'])} MIT 6.4210 lab results -> {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
