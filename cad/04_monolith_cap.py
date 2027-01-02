"""Part 04 — Monolith Cap (Ø82 × 23.8 mm incl. integral Ø4.0 Sun axle, prints hero face DOWN!).

Includes: 120 Leica-style vertical micro-knurl flutes, flush Ø4.2 × 0.8 mm terracotta
AMS dot pocket, Ø52.4 mm steel-only bearing shoulder, Ø50.08 mm firm-press inner race hub,
integral Ø4.0 × 7.5 mm Sun axle pin (0.60 mm root collar, zero dowel!), and 3× blind Ø2.65 mm M3 pilot bores.
"""

import math
import cadquery as cq
from params import (
    CAP_HEAD_H,
    CAP_HUB_H,
    CAP_KNURL_COUNT,
    CAP_KNURL_D,
    CAP_SHADOW_GAP,
    CAP_SHOULDER_OD,
    DOT_D,
    DOT_H,
    DOT_R,
    M3_PILOT_D,
    M3_PILOT_DEPTH,
    MAIN_BRG_ID,
    MONOLITH_OD,
    ORBIT_R,
    SUN_AXLE_D,
    SUN_AXLE_FILLET,
    SUN_AXLE_LEN,
    make_chamfered_cylinder,
)


def build(dot_only: bool = False) -> cq.Workplane:
    if dot_only:
        return cq.Workplane("XY").center(DOT_R, 0).circle((DOT_D - 0.10) / 2.0).extrude(DOT_H)

    h_shoulder = CAP_HEAD_H + CAP_SHADOW_GAP     #  9.8 mm
    h_total    = h_shoulder + CAP_HUB_H          # 16.3 mm

    head = make_chamfered_cylinder(MONOLITH_OD, CAP_HEAD_H, bot_ch=0.80, top_ch=0.60)
    shoulder = cq.Workplane("XY").workplane(offset=CAP_HEAD_H - 0.1).circle(CAP_SHOULDER_OD / 2.0).extrude(CAP_SHADOW_GAP + 0.1)
    hub = make_chamfered_cylinder(MAIN_BRG_ID, CAP_HUB_H, bot_ch=0.0, top_ch=0.60).translate((0, 0, h_shoulder))
    part = head.union(shoulder).union(hub)

    # Integral Ø4.0 × 7.5 mm vertical Sun axle pin w/ 0.60 mm root collar & 0.40 mm tip chamfer (prints support-free!)
    axle_pts = [
        (0.0, h_total - 0.2),
        (SUN_AXLE_D / 2.0 + SUN_AXLE_FILLET, h_total - 0.2),
        (SUN_AXLE_D / 2.0 + SUN_AXLE_FILLET, h_total),
        (SUN_AXLE_D / 2.0, h_total + SUN_AXLE_FILLET),
        (SUN_AXLE_D / 2.0, h_total + SUN_AXLE_LEN - 0.40),
        (SUN_AXLE_D / 2.0 - 0.40, h_total + SUN_AXLE_LEN),
        (0.0, h_total + SUN_AXLE_LEN),
    ]
    axle = cq.Workplane("XZ").polyline(axle_pts).close().revolve(360.0, (0.0, 0.0), (0.0, 1.0))
    part = part.union(axle)

    # 120 Leica-style vertical micro-knurl flutes (single compound cut for speed!)
    knurl_solids = []
    r_knurl = MONOLITH_OD / 2.0 + 0.18
    k_rad = CAP_KNURL_D / 2.0
    for i in range(CAP_KNURL_COUNT):
        ang = math.radians(i * 360.0 / CAP_KNURL_COUNT)
        kx, ky = r_knurl * math.cos(ang), r_knurl * math.sin(ang)
        hex_pts = [
            (kx + k_rad * math.cos(ang + math.radians(j * 60.0)),
             ky + k_rad * math.sin(ang + math.radians(j * 60.0)))
            for j in range(6)
        ]
        wire = cq.Wire.makePolygon([cq.Vector(px, py, 1.0) for px, py in hex_pts], close=True)
        face = cq.Face.makeFromWires(wire)
        knurl_solids.append(cq.Solid.extrudeLinear(face, cq.Vector(0, 0, CAP_HEAD_H - 1.2)))
    part = part.cut(cq.Compound.makeCompound(knurl_solids))

    # Flush AMS terracotta dot pocket
    part = part.cut(cq.Solid.makeCylinder(DOT_D / 2.0, DOT_H + 0.10, cq.Vector(DOT_R, 0, -0.05)))

    # 3× outer blind Ø2.65 × 8.5 mm M3 self-tapping pilot bores (@ 120°)
    for k in range(3):
        ang = math.radians(k * 120.0)
        px, py = ORBIT_R * math.cos(ang), ORBIT_R * math.sin(ang)
        part = part.cut(cq.Solid.makeCylinder(M3_PILOT_D / 2.0, M3_PILOT_DEPTH + 0.2, cq.Vector(px, py, h_total - M3_PILOT_DEPTH)))
        part = part.cut(
            cq.Solid.makeCone(M3_PILOT_D / 2.0, (M3_PILOT_D + 0.8) / 2.0, 0.50, cq.Vector(px, py, h_total - 0.40))
        )

    return part


if __name__ == "__main__":
    import os
    os.makedirs("../parts", exist_ok=True)
    cap = build(False)
    dot = build(True)
    cq.exporters.export(cap, "../parts/04_monolith_cap.step")
    cq.exporters.export(cap, "../parts/04_monolith_cap.stl", angularTolerance=0.1, tolerance=0.02)
    cq.exporters.export(dot, "../parts/04b_monolith_cap_dot.step")
    cq.exporters.export(dot, "../parts/04b_monolith_cap_dot.stl", angularTolerance=0.1, tolerance=0.02)
    print(f"04_monolith_cap: vol={cap.val().Volume()/1000:.2f} cm3 | dot={dot.val().Volume()/1000:.3f} cm3")
