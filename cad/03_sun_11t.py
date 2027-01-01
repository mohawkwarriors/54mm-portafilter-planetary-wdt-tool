"""Part 03 — 11T Spinning Sun Gear (Ø15.3 × 10.35 mm · 4.36× carrier speed!).

Exports in PRINT ORIENTATION (upside-down: flat 11T gear on PEI -> 0 supports!).
Pass print_orientation=False to get assembled datum (Z=0 is flange bottom @ Z_asm=4.6).
"""

import math
import cadquery as cq
from params import (
    FLANGE_H,
    GEAR_H,
    GEAR_MOD,
    GEAR_PA,
    GEAR_TIP_RELIEF,
    PLANET_BORE_D,
    SUN_BORE_DEPTH,
    SUN_CRADLE_GAP,
    SUN_FLANGE_OD,
    SUN_NEEDLES,
    XY_GEAR_OFFSET,
    Z_SUN,
    bottom_needle_socket,
    involute_gear_points,
    make_chamfered_cylinder,
)


def build(print_orientation: bool = True) -> cq.Workplane:
    sun_flange_h = FLANGE_H + SUN_CRADLE_GAP    #  4.35 mm (+0.15 mm cradle gap)
    h_total      = sun_flange_h + GEAR_H        # 10.35 mm

    flange = make_chamfered_cylinder(SUN_FLANGE_OD, sun_flange_h, bot_ch=0.175, top_ch=0.0)
    gpts = involute_gear_points(
        GEAR_MOD, Z_SUN, GEAR_PA,
        flank_offset=XY_GEAR_OFFSET,
        tip_relief=GEAR_TIP_RELIEF,
        is_internal_space=False,
        steps=10,
    )
    gear = cq.Workplane("XY").workplane(offset=sun_flange_h).polyline(gpts).close().extrude(GEAR_H)
    part = flange.union(gear)

    # Blind Ø3.35 × 6.75 mm top running bore (0.40 mm barrier above sockets, 0.20 mm below dowel!)
    part = part.cut(
        cq.Solid.makeCylinder(PLANET_BORE_D / 2.0, SUN_BORE_DEPTH + 0.20, cq.Vector(0, 0, h_total - SUN_BORE_DEPTH))
    )
    part = part.cut(
        cq.Solid.makeCone(PLANET_BORE_D / 2.0, (PLANET_BORE_D + 0.8) / 2.0, 0.50, cq.Vector(0, 0, h_total - 0.40))
    )

    # 1× bottom-loaded vertical center needle (C-1 @ 1.00 mm, sweeps dead center!)
    for sr, sa in SUN_NEEDLES:
        a = math.radians(sa)
        sock = bottom_needle_socket().translate(cq.Vector(sr * math.cos(a), sr * math.sin(a), 0))
        part = part.cut(sock)

    if print_orientation:
        part = part.rotate((0, 0, 0), (1, 0, 0), 180.0).translate((0, 0, h_total))
    return part


if __name__ == "__main__":
    import os
    os.makedirs("../parts", exist_ok=True)
    part = build(True)
    cq.exporters.export(part, "../parts/03_sun_11t.step")
    cq.exporters.export(part, "../parts/03_sun_11t.stl", angularTolerance=0.1, tolerance=0.02)
    print(f"03_sun_11t: vol={part.val().Volume()/1000:.2f} cm3")
