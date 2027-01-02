"""Calibration Part 07 — Quick Fit Test Coupon (150 × 74 × 7 mm, 15-min PLA test strip).

Tests: 6810-2RS OD (65.10 mm), planet running bores (3.25/3.35/3.45 mm), Sun axle
running bores (4.25/4.35/4.45 mm), M3 pilot self-tap (2.55/2.65/2.75 mm), WDT needle
press (0.45/0.55/0.65/0.75 mm), and N52 magnet flute pocket (6.20 × 3.10 mm).
"""

import cadquery as cq
from params import MAG_D, MAG_H, MAIN_BRG_OD


def build() -> cq.Workplane:
    h = 7.0
    strip = (
        cq.Workplane("XY")
        .center(75.0, 37.0)
        .rect(150.0, 74.0)
        .extrude(h)
        .edges("|Z")
        .fillet(4.0)
    )
    # 6810-2RS OD test pocket
    strip = strip.cut(cq.Solid.makeCylinder(MAIN_BRG_OD / 2.0, h + 1.0, cq.Vector(38.0, 37.0, -0.5)))
    # Planet running bores: 3.25 / 3.35 / 3.45 mm
    for i in range(3):
        strip = strip.cut(cq.Solid.makeCylinder((3.25 + i * 0.10) / 2.0, h + 1.0, cq.Vector(84.0, 16.0 + i * 21.0, -0.5)))
    # Sun integral-axle running bores: 4.25 / 4.35 / 4.45 mm (for Ø4.0 mm cap axle!)
    for i in range(3):
        strip = strip.cut(cq.Solid.makeCylinder((4.25 + i * 0.10) / 2.0, h + 1.0, cq.Vector(98.0, 16.0 + i * 21.0, -0.5)))
    # M3 self-tapping pilot bores: 2.55 / 2.65 / 2.75 mm
    for i in range(3):
        strip = strip.cut(cq.Solid.makeCylinder((2.55 + i * 0.10) / 2.0, h + 1.0, cq.Vector(112.0, 16.0 + i * 21.0, -0.5)))
    # Needle friction bores: 0.45 / 0.55 / 0.65 / 0.75 mm
    for i in range(4):
        strip = strip.cut(cq.Solid.makeCylinder((0.45 + i * 0.10) / 2.0, h + 1.0, cq.Vector(124.0, 12.0 + i * 16.0, -0.5)))
    # N52 magnet blind pocket: Ø6.20 × 3.10 mm
    strip = strip.cut(cq.Solid.makeCylinder(MAG_D / 2.0, MAG_H + 0.2, cq.Vector(138.0, 37.0, h - MAG_H)))

    return strip


if __name__ == "__main__":
    import os
    os.makedirs("../parts", exist_ok=True)
    part = build()
    cq.exporters.export(part, "../parts/07_test_fit_coupon.step")
    cq.exporters.export(part, "../parts/07_test_fit_coupon.stl", angularTolerance=0.1, tolerance=0.02)
    print(f"07_test_fit_coupon: vol={part.val().Volume()/1000:.2f} cm3")
