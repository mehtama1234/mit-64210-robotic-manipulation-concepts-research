"""Zero-GPU Lab 05: Configuration Space (C-space) Collision-Free Motion Planning."""
from __future__ import annotations

from collections import deque
import math
import random


def link_endpoints(q1: float, q2: float, l1: float = 1.0, l2: float = 1.0) -> tuple[tuple[float, float], tuple[float, float]]:
    elbow = (l1 * math.cos(q1), l1 * math.sin(q1))
    tip = (elbow[0] + l2 * math.cos(q1 + q2), elbow[1] + l2 * math.sin(q1 + q2))
    return elbow, tip


def seg_circle_dist(p0: tuple[float, float], p1: tuple[float, float], center: tuple[float, float]) -> float:
    vx, vy = p1[0] - p0[0], p1[1] - p0[1]
    wx, wy = center[0] - p0[0], center[1] - p0[1]
    vv = vx * vx + vy * vy
    t = 0.0 if vv < 1e-12 else max(0.0, min(1.0, (wx * vx + wy * vy) / vv))
    px, py = p0[0] + t * vx, p0[1] + t * vy
    return math.hypot(center[0] - px, center[1] - py)


def in_collision(q1: float, q2: float, obs_center: tuple[float, float], obs_radius: float) -> bool:
    elbow, tip = link_endpoints(q1, q2)
    if seg_circle_dist((0.0, 0.0), elbow, obs_center) <= obs_radius:
        return True
    if seg_circle_dist(elbow, tip, obs_center) <= obs_radius:
        return True
    return False


def ik_two_link(x: float, y: float, l1: float = 1.0, l2: float = 1.0, elbow_up: bool = False) -> tuple[float, float]:
    r2 = x * x + y * y
    cos_q2 = max(-1.0, min(1.0, (r2 - l1 * l1 - l2 * l2) / (2.0 * l1 * l2)))
    q2 = -math.acos(cos_q2) if elbow_up else math.acos(cos_q2)
    q1 = math.atan2(y, x) - math.atan2(l2 * math.sin(q2), l1 + l2 * math.cos(q2))
    return q1, q2


def cspace_bfs_path_exists(
    q_start: tuple[float, float],
    q_goal: tuple[float, float],
    obs_center: tuple[float, float],
    obs_radius: float,
    n_grid: int = 36,
) -> tuple[bool, int]:
    """Deterministic grid BFS in 2D C-space [-pi, pi]^2."""
    step = (2.0 * math.pi) / n_grid

    def to_idx(q: tuple[float, float]) -> tuple[int, int]:
        i = int(round(((q[0] + math.pi) % (2.0 * math.pi)) / step)) % n_grid
        j = int(round(((q[1] + math.pi) % (2.0 * math.pi)) / step)) % n_grid
        return i, j

    def to_q(idx: tuple[int, int]) -> tuple[float, float]:
        return -math.pi + idx[0] * step, -math.pi + idx[1] * step

    s_idx = to_idx(q_start)
    g_idx = to_idx(q_goal)
    if in_collision(*to_q(s_idx), obs_center, obs_radius) or in_collision(*to_q(g_idx), obs_center, obs_radius):
        return False, 0

    visited = {s_idx}
    queue: deque[tuple[tuple[int, int], int]] = deque([(s_idx, 0)])
    while queue:
        (i, j), dist = queue.popleft()
        if (i, j) == g_idx:
            return True, dist
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ni, nj = (i + di) % n_grid, (j + dj) % n_grid
            if (ni, nj) not in visited:
                q_cand = to_q((ni, nj))
                if not in_collision(q_cand[0], q_cand[1], obs_center, obs_radius):
                    visited.add((ni, nj))
                    queue.append(((ni, nj), dist + 1))
    return False, 0


def narrow_passage_random_hit_rate(corridor_width: float, n_samples: int = 80, trials: int = 50) -> float:
    """Measure how often uniform random sampling in [0, 1]^2 lands inside a narrow corridor."""
    rng = random.Random(42)
    hits = 0
    for _ in range(trials):
        found = False
        for _ in range(n_samples):
            x = rng.random()
            y = rng.random()
            if abs(x - 0.5) <= corridor_width / 2.0 and abs(y - 0.5) <= corridor_width / 2.0:
                found = True
                break
        if found:
            hits += 1
    return hits / trials


def simulate() -> dict:
    obs_center = (1.1, 0.7)
    obs_radius = 0.30
    start_xy = (1.55, 0.15)
    goal_xy = (0.35, 1.35)

    # Check naive straight-line workspace end-effector interpolation (20 steps)
    workspace_collisions = 0
    for k in range(21):
        alpha = k / 20.0
        x = (1.0 - alpha) * start_xy[0] + alpha * goal_xy[0]
        y = (1.0 - alpha) * start_xy[1] + alpha * goal_xy[1]
        q1, q2 = ik_two_link(x, y, elbow_up=False)
        if in_collision(q1, q2, obs_center, obs_radius):
            workspace_collisions += 1

    q_start = ik_two_link(*start_xy, elbow_up=False)
    q_goal = ik_two_link(*goal_xy, elbow_up=False)
    cspace_found, cspace_steps = cspace_bfs_path_exists(q_start, q_goal, obs_center, obs_radius)

    # Parameter sweep / crossover failure-boundary check:
    # 1) Narrow-passage uniform random sampling hit rate vs corridor width
    passage_sweep = [
        {"corridor_width": w, "uniform_hit_rate": round(narrow_passage_random_hit_rate(w), 2)}
        for w in (0.25, 0.15, 0.08, 0.03)
    ]
    # 2) Obstacle radius sweep showing C-space connectivity crossover
    radius_sweep = []
    for r in (0.20, 0.30, 0.42, 0.75):
        ok, steps = cspace_bfs_path_exists(q_start, q_goal, obs_center, r)
        radius_sweep.append({"obs_radius": r, "cspace_path_found": ok, "steps": steps})

    return {
        "lab_id": "lab05_configuration_space_collision_free_planning",
        "topic": "Configuration Space and Collision-Free Planning",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "workspace_line_collision_waypoints": workspace_collisions,
            "cspace_bfs_path_found": cspace_found,
            "cspace_bfs_steps": cspace_steps,
            "passage_sweep": passage_sweep,
            "radius_sweep": radius_sweep,
        },
        "takeaway": (
            f"Straight-line 2D hand interpolation hits the obstacle at {workspace_collisions}/21 waypoints, "
            f"while C-space BFS finds a collision-free whole-arm path in {cspace_steps} steps; "
            f"uniform random sampling drops from {passage_sweep[0]['uniform_hit_rate']} to "
            f"{passage_sweep[-1]['uniform_hit_rate']} hit rate as corridor width narrows to 0.03."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
