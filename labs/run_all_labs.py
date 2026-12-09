#!/usr/bin/env python3
"""Deterministic Zero-GPU Lab Runner for mit-64210-robotic-manipulation-concepts-research."""
from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path


def main() -> int:
    labs_dir = Path(__file__).resolve().parent
    repo_root = labs_dir.parent
    out_path = repo_root / "data" / "exports" / "lab-verification-results.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    results = []
    for py_file in sorted(labs_dir.glob("lab*.py")):
        spec = importlib.util.spec_from_file_location(py_file.stem, py_file)
        if spec is None or spec.loader is None:
            continue
        mod = importlib.util.module_from_spec(spec)
        sys.modules[py_file.stem] = mod
        spec.loader.exec_module(mod)
        if hasattr(mod, "simulate"):
            results.append(mod.simulate())

    payload = {"domain_id": repo_root.name, "labs": results}
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Verified {len(results)} labs -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
