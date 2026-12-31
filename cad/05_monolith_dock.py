"""Part 05 — Monolith Storage Dock (Seamless Ø82 × 23.0 mm coaster + spigot)."""

import math
import cadquery as cq
from params import (
    BASKET_RIM_OD,
    MONOLITH_OD,
    NEEDLE_DEEP_DROP,
    SKIRT_BOTTOM_Z,
    make_chamfered_cylinder,
)


def build() -> cq.Workplane:
    wall        = 3.0
    well_d      = 54.0
    needle_hang = NEEDLE_DEEP_DROP - abs(SKIRT_BOTTOM_Z)   # 11.5 mm
    well_depth  = needle_hang + 4.5                        # 16.0 mm
    body_h      = wall + well_depth                        # 19.0 mm (docked = 61.7 mm)
    spigot_h    = 4.0

    base = make_chamfered_cylinder(MONOLITH_OD, body_h, bot_ch=0.80, top_ch=0.40)
    spigot = make_chamfered_cylinder(BASKET_RIM_OD - 0.10, spigot_h + 0.10, bot_ch=0.0, top_ch=0.60).translate((0, 0, body_h - 0.10))
    part = base.union(spigot)

    # Central needle well (Ø54.0 mm)
    part = part.cut(cq.Solid.makeCylinder(well_d / 2.0, body_h + spigot_h, cq.Vector(0, 0, wall)))

    # 3× dust-drain / ventilation holes
    for ang_deg in (0.0, 120.0, 240.0):
        a = math.radians(ang_deg)
        part = part.cut(cq.Solid.makeCylinder(1.5, wall + 1.0, cq.Vector(15.0 * math.cos(a), 15.0 * math.sin(a), -0.5)))

    return part


if __name__ == "__main__":
    import os
    os.makedirs("../parts", exist_ok=True)
    part = build()
    cq.exporters.export(part, "../parts/05_monolith_dock.step")
    cq.exporters.export(part, "../parts/05_monolith_dock.stl", angularTolerance=0.1, tolerance=0.02)
    print(f"05_monolith_dock: vol={part.val().Volume()/1000:.2f} cm3")
