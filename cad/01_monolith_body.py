"""Part 01 — Monolith Body (Seamless Ø82 × 32.9 mm).

Includes: 3 solid anti-rotation ear feet, Ø63.0 mm rim seat, Ø52.8 mm bottom-up chamber,
8× vertical bottom-entry N52 magnet flutes (Ø6.20 mm, BCD 60.9 mm), internal 37T m=1.20
involute ring gear with 0.45 mm × 45° bottom tooth-tip bevel, and 6810-2RS outer seat.
"""

import math
import cadquery as cq
from params import (
    BASKET_RIM_OD,
    EAR_ANGLES,
    EAR_SLOT_ARC,
    EAR_SLOT_TOP_Z,
    EAR_TRACK_OD,
    FLANGE_CHAMB_ID,
    FOOT_INNER_R,
    GEAR_MOD,
    GEAR_PA,
    GEAR_TIP_RELIEF,
    MAG_BCD,
    MAG_COUNT,
    MAG_D,
    MAG_H,
    MAG_PHASE_DEG,
    MAIN_BRG_H,
    MAIN_BRG_OD,
    MONOLITH_OD,
    RIM_CLR,
    RING_CHAMB_H,
    RING_GEAR_H,
    RP_RING,
    SHELF_TOP_Z,
    SKIRT_BOTTOM_Z,
    XY_GEAR_OFFSET,
    Z_RING,
    BODY_H_TOTAL,
    involute_gear_points,
    make_chamfered_cylinder,
    sector_wire_points,
)


def build(only_feet_ring: bool = False) -> cq.Workplane:
    ear_top   = abs(SKIRT_BOTTOM_Z) + EAR_SLOT_TOP_Z       #  6.0 mm
    rim_top   = abs(SKIRT_BOTTOM_Z)                        # 10.5 mm
    shelf_top = rim_top + SHELF_TOP_Z                      # 14.5 mm
    gear_bot  = shelf_top + RING_CHAMB_H                   # 19.3 mm
    brg_bot   = gear_bot + RING_GEAR_H                     # 25.9 mm
    h_total   = (rim_top + 2.0) if only_feet_ring else BODY_H_TOTAL

    body = make_chamfered_cylinder(
        MONOLITH_OD,
        h_total,
        bot_ch=0.60,
        top_ch=0.0 if only_feet_ring else 0.40,
    )

    # PF barrel clearance bore (Ø66.0 mm)
    body = body.cut(cq.Solid.makeCylinder(FOOT_INNER_R, ear_top + 0.55, cq.Vector(0, 0, -0.5)))

    # 3× anti-rotation ear cutouts through bottom skirt
    for ang in EAR_ANGLES:
        spts = sector_wire_points(FOOT_INNER_R - 1.2, EAR_TRACK_OD / 2.0, ang - EAR_SLOT_ARC / 2.0, ang + EAR_SLOT_ARC / 2.0, segs=24)
        ear_cut = cq.Workplane("XY").workplane(offset=-0.5).polyline(spts).close().extrude(ear_top + 0.52)
        body = body.cut(ear_cut)

    # Basket rim seat bore (ID Ø63.0 mm)
    body = body.cut(
        cq.Solid.makeCylinder((BASKET_RIM_OD + RIM_CLR) / 2.0, (rim_top - ear_top) + 0.10, cq.Vector(0, 0, ear_top - 0.05))
    )

    # Inner bottom-up chamber (ID Ø52.8 mm)
    chamb_h = 3.0 if only_feet_ring else (gear_bot - rim_top + 0.25)
    body = body.cut(cq.Solid.makeCylinder(FLANGE_CHAMB_ID / 2.0, chamb_h, cq.Vector(0, 0, rim_top - 0.1)))

    if not only_feet_ring:
        # 8× full-height vertical bottom-entry N52 magnet flutes (0.1 mm recessed above rim)
        for i in range(MAG_COUNT):
            a = math.radians(MAG_PHASE_DEG + i * 360.0 / MAG_COUNT)
            mx, my = (MAG_BCD / 2.0) * math.cos(a), (MAG_BCD / 2.0) * math.sin(a)
            body = body.cut(cq.Solid.makeCylinder(MAG_D / 2.0, rim_top + MAG_H + 0.1, cq.Vector(mx, my, -0.1)))

        # Internal 37T m=1.20 involute ring gear
        rpts = involute_gear_points(
            GEAR_MOD, Z_RING, GEAR_PA,
            flank_offset=XY_GEAR_OFFSET,
            tip_relief=GEAR_TIP_RELIEF,
            is_internal_space=True,
            steps=10,
        )
        ring_cut = cq.Workplane("XY").workplane(offset=gear_bot - 0.05).polyline(rpts).close().extrude(RING_GEAR_H + 0.20)
        body = body.cut(ring_cut)

        # 0.45 mm × 45° bottom tooth-tip entry chamfer
        body = body.cut(
            cq.Solid.makeCone(
                (RP_RING * 2.0 - 2.0 * GEAR_MOD + 1.2) / 2.0,
                (RP_RING * 2.0 - 2.0 * GEAR_MOD + 0.3) / 2.0,
                0.50,
                cq.Vector(0, 0, gear_bot - 0.05),
            )
        )

        # 6810-2RS outer race seat (ID Ø65.10 mm) + 0.6 mm top lead-in chamfer
        body = body.cut(cq.Solid.makeCylinder(MAIN_BRG_OD / 2.0, MAIN_BRG_H + 0.5, cq.Vector(0, 0, brg_bot)))
        body = body.cut(
            cq.Solid.makeCone(MAIN_BRG_OD / 2.0, (MAIN_BRG_OD + 1.2) / 2.0, 0.70, cq.Vector(0, 0, h_total - 0.60))
        )

    return body


if __name__ == "__main__":
    import os
    os.makedirs("../parts", exist_ok=True)
    part = build(False)
    cq.exporters.export(part, "../parts/01_monolith_body.step")
    cq.exporters.export(part, "../parts/01_monolith_body.stl", angularTolerance=0.1, tolerance=0.02)
    print(f"01_monolith_body: vol={part.val().Volume()/1000:.2f} cm3")
