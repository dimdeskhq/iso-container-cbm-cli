#!/usr/bin/env python3
"""
iso_cbm.py — Zero-dependency ISO 668 shipping container (20GP / 40GP / 40HQ)
and standard pallet (GMA 48x40 / EUR 1200x800) volumetric stowage calculator.
"""
from __future__ import annotations

import argparse
import json
from typing import Dict

ISO_CONTAINERS: Dict[str, Dict[str, float]] = {
    "20GP": {"L": 5898.0, "W": 2352.0, "H": 2393.0, "max_kg": 28200.0},
    "40GP": {"L": 12032.0, "W": 2352.0, "H": 2393.0, "max_kg": 26700.0},
    "40HQ": {"L": 12032.0, "W": 2352.0, "H": 2698.0, "max_kg": 26500.0},
}


def compute_stowage(length_mm: float, width_mm: float, height_mm: float, weight_kg: float = 5.0) -> Dict[str, object]:
    if min(length_mm, width_mm, height_mm, weight_kg) <= 0:
        raise ValueError("Dimensions and weight must be positive.")
    unit_cbm = (length_mm * width_mm * height_mm) / 1e9
    report: Dict[str, object] = {"carton_cbm": round(unit_cbm, 5), "containers": {}}
    for code, spec in ISO_CONTAINERS.items():
        upright_a = int(spec["L"] // length_mm) * int(spec["W"] // width_mm) * int(spec["H"] // height_mm)
        upright_b = int(spec["L"] // width_mm) * int(spec["W"] // length_mm) * int(spec["H"] // height_mm)
        by_grid = max(upright_a, upright_b)
        by_mass = int(spec["max_kg"] // weight_kg)
        units = min(by_grid, by_mass)
        container_cbm = (spec["L"] * spec["W"] * spec["H"]) / 1e9
        report["containers"][code] = {
            "max_upright_units": units,
            "loaded_cbm": round(units * unit_cbm, 2),
            "loaded_kg": round(units * weight_kg, 1),
            "utilization_pct": round((units * unit_cbm) / container_cbm * 100.0, 1),
        }
    return report


def main() -> None:
    p = argparse.ArgumentParser(description="ISO 668 Container Carton Stowage CLI")
    p.add_argument("length_mm", type=float, nargs="?", default=500.0)
    p.add_argument("width_mm", type=float, nargs="?", default=280.0)
    p.add_argument("height_mm", type=float, nargs="?", default=510.0)
    p.add_argument("--kg", type=float, default=6.0)
    args = p.parse_args()
    print(json.dumps(compute_stowage(args.length_mm, args.width_mm, args.height_mm, args.kg), indent=2))


if __name__ == "__main__":
    main()
