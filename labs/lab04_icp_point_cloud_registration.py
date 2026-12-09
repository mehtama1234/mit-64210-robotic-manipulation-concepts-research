"""Zero-GPU Lab 04: Iterative Closest Point (ICP) Attraction Basin vs. Local Traps."""
from __future__ import annotations

import math


def rotate_2d(pts: list[tuple[float, float]], angle_rad: float, tx: float = 0.0, ty: float = 0.0) -> list[tuple[float, float]]:
    c, s = math.cos(angle_rad), math.sin(angle_rad)
    return [(c * x - s * y + tx, s * x + c * y + ty) for x, y in pts]


def icp_2d(model: list[tuple[float, float]], scene: list[tuple[float, float]], init_angle_deg: float, iters: int = 25) -> float:
    curr = rotate_2d(model, math.radians(init_angle_deg))
    for _ in range(iters):
        # Nearest neighbor correspondence
        pairs = []
        for px, py in curr:
            best = min(scene, key=lambda s: (s[0] - px) ** 2 + (s[1] - py) ** 2)
            pairs.append(((px, py), best))
        # Closed-form 2D rigid alignment
        mx = sum(p[0][0] for p in pairs) / len(pairs)
        my = sum(p[0][1] for p in pairs) / len(pairs)
        sx = sum(p[1][0] for p in pairs) / len(pairs)
        sy = sum(p[1][1] for p in pairs) / len(pairs)
        num = sum((p[0][0] - mx) * (p[1][1] - sy) - (p[0][1] - my) * (p[1][0] - sx) for p in pairs)
        den = sum((p[0][0] - mx) * (p[1][0] - sx) + (p[0][1] - my) * (p[1][1] - sy) for p in pairs)
        dtheta = math.atan2(num, den)
        c, s = math.cos(dtheta), math.sin(dtheta)
        curr = [(c * (px - mx) - s * (py - my) + sx, s * (px - mx) + c * (py - my) + sy) for px, py in curr]

    # Mean squared distance to true scene (ordered)
    mse = sum((cx - sx) ** 2 + (cy - sy) ** 2 for (cx, cy), (sx, sy) in zip(curr, scene)) / len(curr)
    return math.sqrt(mse)


def simulate() -> dict:
    # Asymmetric L-shaped wrench point set
    scene = [(0.0, 0.0), (1.0, 0.0), (2.0, 0.0), (2.0, 0.5), (0.0, 1.0)]
    rmse_good_init = icp_2d(scene, scene, init_angle_deg=15.0)
    rmse_bad_init = icp_2d(scene, scene, init_angle_deg=165.0)

    return {
        "lab_id": "lab04_icp_point_cloud_registration",
        "topic": "ICP Point Cloud Registration",
        "fundamental_limit": "information",
        "metrics": {
            "init_15deg_rmse": round(rmse_good_init, 6),
            "init_165deg_rmse": round(rmse_bad_init, 4),
            "converged_from_15deg": rmse_good_init < 1e-4,
            "trapped_from_165deg": rmse_bad_init > 0.5,
        },
        "takeaway": (
            f"From a 15-deg initial guess, ICP snaps to RMSE={rmse_good_init:.6f}; "
            f"from 165 deg, nearest-neighbor pairing locks into a flipped local trap (RMSE={rmse_bad_init:.3f})."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
