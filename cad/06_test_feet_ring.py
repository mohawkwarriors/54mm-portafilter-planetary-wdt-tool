"""Calibration Part 06 — Test Feet Ring (12-min PLA drop-on fit check for Breville PF 3 ears)."""

import importlib
import cadquery as cq

body_mod = importlib.import_module("01_monolith_body")


def build() -> cq.Workplane:
    return body_mod.build(only_feet_ring=True)


if __name__ == "__main__":
    import os
    os.makedirs("../parts", exist_ok=True)
    part = build()
    cq.exporters.export(part, "../parts/06_test_feet_ring.step")
    cq.exporters.export(part, "../parts/06_test_feet_ring.stl", angularTolerance=0.1, tolerance=0.02)
    print(f"06_test_feet_ring: vol={part.val().Volume()/1000:.2f} cm3")
