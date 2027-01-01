"""Part 02 — 13T Planet Gear (Ø22.8 × 10.2 mm · PRINT 3× IDENTICAL!).

Includes: 0.25 mm bottom outer chamfer (zero funnel clipping!), Ø6.2×2.0 mm recessed
ISO 7380 M3 button-head counterbore, Ø3.35 mm smooth running bore, 13T m=1.20 external
involute gear, and 3× bottom-loaded needle sockets @ 120° (r = 10.45 mm).
"""

import math
import cadquery as cq
from params import (
    FLANGE_H,
    FLANGE_OD,
    GEAR_H,
    GEAR_MOD,
    GEAR_PA,
    GEAR_TIP_RELIEF,
    M3_CBORE_D,
    M3_CBORE_H,
    PLANET_BORE_D,
    PLANET_NEEDLES,
    XY_GEAR_OFFSET,
    Z_PLANET,
    bottom_needle_socket,
    involute_gear_points,
    make_chamfered_cylinder,
)


def build() -> cq.Workplane:
    h_total = FLANGE_H + GEAR_H  # 10.2 mm

    flange = make_chamfered_cylinder(FLANGE_OD, FLANGE_H, bot_ch=0.25, top_ch=0.0)
    gpts = involute_gear_points(
        GEAR_MOD, Z_PLANET, GEAR_PA,
        flank_offset=XY_GEAR_OFFSET,
        tip_relief=GEAR_TIP_RELIEF,
        is_internal_space=False,
        steps=10,
    )
    gear = cq.Workplane("XY").workplane(offset=FLANGE_H).polyline(gpts).close().extrude(GEAR_H)
    part = flange.union(gear)

    # Smooth Ø3.35 mm running bore + top chamfer
    part = part.cut(cq.Solid.makeCylinder(PLANET_BORE_D / 2.0, h_total + 1.0, cq.Vector(0, 0, -0.5)))
    part = part.cut(
        cq.Solid.makeCone(PLANET_BORE_D / 2.0, (PLANET_BORE_D + 0.8) / 2.0, 0.50, cq.Vector(0, 0, h_total - 0.40))
    )

    # Recessed Ø6.2 × 2.0 mm M3 button-head counterbore + lead-in & inner step chamfers
    part = part.cut(cq.Solid.makeCylinder(M3_CBORE_D / 2.0, M3_CBORE_H + 0.1, cq.Vector(0, 0, -0.1)))
    part = part.cut(
        cq.Solid.makeCone((M3_CBORE_D + 0.6) / 2.0, M3_CBORE_D / 2.0, 0.35, cq.Vector(0, 0, -0.05))
    )
    part = part.cut(
        cq.Solid.makeCone((PLANET_BORE_D + 0.6) / 2.0, PLANET_BORE_D / 2.0, 0.35, cq.Vector(0, 0, M3_CBORE_H - 0.05))
    )

    # 3× vertical bottom-loaded needle sockets @ 120°
    for nr, na in PLANET_NEEDLES:
        a = math.radians(na)
        sock = bottom_needle_socket().translate(cq.Vector(nr * math.cos(a), nr * math.sin(a), 0))
        part = part.cut(sock)

    return part


if __name__ == "__main__":
    import os
    os.makedirs("../parts", exist_ok=True)
    part = build()
    cq.exporters.export(part, "../parts/02_planet_13t.step")
    cq.exporters.export(part, "../parts/02_planet_13t.stl", angularTolerance=0.1, tolerance=0.02)
    print(f"02_planet_13t: vol={part.val().Volume()/1000:.2f} cm3")
