"""Part 03 — 11T Spinning Sun Gear (Ø15.2 × 10.35 mm · 4.36× carrier speed!).

Rides on the integral Ø4.0 mm axle grown from 04_monolith_cap (zero dowel pin, zero Sun screw!).
Exports in PRINT ORIENTATION (upside-down: flat 11T gear on PEI -> 0 supports!).
Pass print_orientation=False to get assembled datum (Z=0 is flange bottom @ Z_asm=4.60 mm).
"""

import math
import cadquery as cq
from params import (
    GEAR_H,
    GEAR_MOD,
    GEAR_PA,
    GEAR_TIP_RELIEF,
    SUN_BORE_D,
    SUN_BORE_DEPTH,
    SUN_BOSS_H,
    SUN_FLANGE_OD,
    SUN_H_TOTAL,
    SUN_NEEDLES,
    XY_GEAR_OFFSET,
    Z_SUN,
    bottom_needle_socket,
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

    # Blind Ø4.35 × 6.75 mm top running bore (0.40 mm barrier above socket, 0.20 mm tip clearance!)
    part = part.cut(
        cq.Solid.makeCylinder(SUN_BORE_D / 2.0, SUN_BORE_DEPTH + 0.20, cq.Vector(0, 0, SUN_H_TOTAL - SUN_BORE_DEPTH))
    )
    part = part.cut(
        cq.Solid.makeCone(SUN_BORE_D / 2.0, (SUN_BORE_D + 0.8) / 2.0, 0.50, cq.Vector(0, 0, SUN_H_TOTAL - 0.40))
    )

    # 1× bottom-loaded vertical center needle (r = 1.00 mm, sweeps dead center!)
    for sr, sa in SUN_NEEDLES:
        a = math.radians(sa)
        sock = bottom_needle_socket().translate(cq.Vector(sr * math.cos(a), sr * math.sin(a), 0))
        part = part.cut(sock)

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
