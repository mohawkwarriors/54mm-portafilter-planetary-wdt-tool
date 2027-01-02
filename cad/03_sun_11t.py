"""Part 03 — 11T Spinning Sun Gear (Ø15.3 × 8.70 mm · 4.36× carrier speed!).

Rides on the 4th identical ISO 7380-1 M3×16 button-head screw (no dowel pin, no Sun needle).
Exports in PRINT ORIENTATION (upside-down: flat 11T gear on PEI -> 0 supports!).
Pass print_orientation=False to get assembled datum (Z=0 is boss bottom @ Z_asm=6.25 mm).
"""

import cadquery as cq
from params import (
    GEAR_H,
    GEAR_MOD,
    GEAR_PA,
    GEAR_TIP_RELIEF,
    PLANET_BORE_D,
    SUN_BOSS_H,
    SUN_FLANGE_OD,
    SUN_H_TOTAL,
    XY_GEAR_OFFSET,
    Z_SUN,
    involute_gear_points,
    make_chamfered_cylinder,
)


def build(print_orientation: bool = True) -> cq.Workplane:
    flange = make_chamfered_cylinder(SUN_FLANGE_OD, SUN_BOSS_H, bot_ch=0.175, top_ch=0.0)
    gpts = involute_gear_points(
        GEAR_MOD, Z_SUN, GEAR_PA,
        flank_offset=XY_GEAR_OFFSET,
        tip_relief=GEAR_TIP_RELIEF,
        is_internal_space=False,
        steps=10,
    )
    gear = cq.Workplane("XY").workplane(offset=SUN_BOSS_H).polyline(gpts).close().extrude(GEAR_H)
    part = flange.union(gear)

    # Smooth Ø3.35 mm through running bore + lead-in chamfers on both ends
    part = part.cut(cq.Solid.makeCylinder(PLANET_BORE_D / 2.0, SUN_H_TOTAL + 1.0, cq.Vector(0, 0, -0.5)))
    part = part.cut(
        cq.Solid.makeCone((PLANET_BORE_D + 0.8) / 2.0, PLANET_BORE_D / 2.0, 0.50, cq.Vector(0, 0, -0.10))
    )
    part = part.cut(
        cq.Solid.makeCone(PLANET_BORE_D / 2.0, (PLANET_BORE_D + 0.8) / 2.0, 0.50, cq.Vector(0, 0, SUN_H_TOTAL - 0.40))
    )

    if print_orientation:
        part = part.rotate((0, 0, 0), (1, 0, 0), 180.0).translate((0, 0, SUN_H_TOTAL))
    return part


if __name__ == "__main__":
    import os
    os.makedirs("../parts", exist_ok=True)
    part = build(True)
    cq.exporters.export(part, "../parts/03_sun_11t.step")
    cq.exporters.export(part, "../parts/03_sun_11t.stl", angularTolerance=0.1, tolerance=0.02)
    print(f"03_sun_11t: vol={part.val().Volume()/1000:.2f} cm3")
