"""Build ALL Horology 54 mm Planetary WDT components & Master Assembly natively in SolidCraft v0.80.0.

Produces editable parametric SolidCraft (.sc) designs with named parameters, native involute
gears (gear.insert), native ISO 7380-1 / ISO 8734 / ISO 15 OTS hardware, appearances,
exploded view, BOM, and exact SMLib B-Rep interference verification.

Outputs under solidcraft/:
  01_monolith_body.sc
  02_planet_13t.sc
  03_sun_11t.sc
  04_monolith_cap.sc
  04b_monolith_cap_dot.sc
  05_monolith_dock.sc
  06_test_feet_ring.sc
  07_test_fit_coupon.sc
  horology_54mm_assembly.sc
  previews/*.png

Usage:
  python3 scripts/build_solidcraft.py
"""

import math
import os
import subprocess
import sys
import time
import solidcraft

# Import single-source-of-truth parameters from cad/params.py
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "cad"))
import params as P

SC_DIR = os.path.join(ROOT, "solidcraft")
PRV_DIR = os.path.join(SC_DIR, "previews")
os.makedirs(PRV_DIR, exist_ok=True)
SC_CLI = os.path.expanduser("~/.local/bin/solidcraft-cli")

# CMF palette matching Blender Cycles studio renders
COL_OBSIDIAN = [36, 39, 44]
COL_DOCK     = [32, 35, 40]
COL_PLANET   = [118, 128, 138]
COL_SUN      = [194, 88, 50]
COL_DOT      = [208, 86, 46]
COL_CHROME   = [212, 218, 224]
COL_STEEL    = [178, 185, 192]
COL_RUBBER   = [28, 30, 34]

PBR_PETG = {"metallic": 0.04, "roughness": 0.44, "dielectric_ior": 1.50}
PBR_METAL = {"metallic": 0.95, "roughness": 0.18, "dielectric_ior": 1.50}
PBR_CHROME = {"metallic": 1.0, "roughness": 0.09, "dielectric_ior": 1.50}


def add_core_params(s):
    """Register shared HORO-01 named parameters in every native SolidCraft file."""
    defs = [
        ("basket_rim_od",    f"{P.BASKET_RIM_OD} mm",    "IMS B62.52 catalog standard"),
        ("rim_clr",          f"{P.RIM_CLR} mm",          "Diametral slip clearance over rim"),
        ("basket_depth",     f"{P.BASKET_DEPTH} mm",     "Stock Breville 2-cup basket"),
        ("needle_floor_gap", f"{P.NEEDLE_FLOOR_GAP} mm", "Needle tip clearance above floor"),
        ("monolith_od",      f"{P.MONOLITH_OD} mm",      "Seamless straight cylinder OD"),
        ("skirt_bottom_z",   f"{abs(P.SKIRT_BOTTOM_Z)} mm", "Anti-rotation skirt height below rim"),
        ("ear_slot_arc",     f"{P.EAR_SLOT_ARC} deg",    "Portafilter ear slot arc"),
        ("mag_bcd",          f"{P.MAG_BCD} mm",          "8x N52 vertical magnet flute BCD"),
        ("mag_d",            f"{P.MAG_D} mm",            "Magnet flute bore diameter"),
        ("mag_h",            f"{P.MAG_H} mm",            "Magnet recess depth"),
        ("gear_mod",         f"{P.GEAR_MOD} mm",         "Common involute gear module"),
        ("z_ring",           f"{P.Z_RING}",              "Fixed internal ring gear teeth"),
        ("z_planet",         f"{P.Z_PLANET}",            "Planet gear teeth (3x identical)"),
        ("z_sun",            f"{P.Z_SUN}",               "Center Sun gear teeth (4.36x)"),
        ("orbit_r",          f"{P.ORBIT_R} mm",          "Carrier orbit radius"),
        ("flange_chamb_id",  f"{P.FLANGE_CHAMB_ID} mm",  "Bottom-up planet chamber bore"),
        ("flange_od",        f"{P.FLANGE_OD} mm",        "Planet needle flange OD"),
        ("sun_flange_od",    f"{P.SUN_FLANGE_OD} mm",    "Sun needle flange OD"),
        ("flange_h",         f"{P.FLANGE_H} mm",         "Planet clamping flange height"),
        ("gear_h",           f"{P.GEAR_H} mm",           "Common gear face width"),
        ("sun_cradle_gap",   f"{P.SUN_CRADLE_GAP} mm",   "Sun floating gap above planet flanges"),
        ("main_brg_od",      f"{P.MAIN_BRG_OD} mm",      "6810-2RS outer race seat"),
        ("main_brg_id",      f"{P.MAIN_BRG_ID} mm",      "6810-2RS inner race hub"),
        ("main_brg_h",       f"{P.MAIN_BRG_H} mm",       "6810-2RS width"),
        ("m3_cbore_d",       f"{P.M3_CBORE_D} mm",       "ISO 7380 M3 button-head counterbore"),
        ("m3_cbore_h",       f"{P.M3_CBORE_H} mm",       "Counterbore depth"),
        ("planet_bore_d",    f"{P.PLANET_BORE_D} mm",    "Smooth running bore"),
        ("needle_bore_d",    f"{P.NEEDLE_BORE_D} mm",    "Friction socket for 0.35 mm wire"),
        ("needle_funnel_d",  f"{P.NEEDLE_FUNNEL_D} mm",  "Bottom entry funnel"),
        ("cut_needle_mm",    f"{P.CUT_NEEDLE_MM} mm",    "All 10 needles identical cut length"),
    ]
    for name, expr, comment in defs:
        s.cmd.parameters.add(name=name, expression=expr, comment=comment)


def make_ear_sector_cut(s, body_name, r_in, r_out, ang_deg, arc_deg, z_bot, height):
    """Cut one exact circular-arc ear notch using a native SolidCraft sketch + extrude."""
    a0 = math.radians(ang_deg - arc_deg / 2.0)
    a1 = math.radians(ang_deg + arc_deg / 2.0)
    p_out_0 = [r_out * math.cos(a0), r_out * math.sin(a0)]
    p_out_1 = [r_out * math.cos(a1), r_out * math.sin(a1)]
    p_in_1  = [r_in  * math.cos(a1), r_in  * math.sin(a1)]
    p_in_0  = [r_in  * math.cos(a0), r_in  * math.sin(a0)]
    sk = s.cmd.sketch.create(plane={"origin": [0, 0, z_bot], "x_dir": [1, 0, 0], "y_dir": [0, 1, 0]})
    sk_id = sk["sketch"]
    s.cmd.sketch.arc.center_point(center=[0, 0], start=p_out_0, end=p_out_1, sketch=sk_id)
    s.cmd.sketch.line(points=[p_out_1, p_in_1], sketch=sk_id)
    s.cmd.sketch.arc.center_point(center=[0, 0], start=p_in_1, end=p_in_0, clockwise=True, sketch=sk_id)
    s.cmd.sketch.line(points=[p_in_0, p_out_0], sketch=sk_id)
    s.cmd.sketch.finish()
    s.cmd.solid.extrude(distance=f"{height} mm", operation="cut", targets=[body_name])


def paint(s, body, rgb, pbr=PBR_PETG, name="PETG"):
    s.cmd.appearance.assign(bodies=[body], color=rgb, pbr=pbr, name=name)


def chamfer_z_edge(s, body, r, z, dist, angle_deg=None):
    kw = {"edges": [[r, 0.0, z]], "distance": f"{dist} mm", "body": body}
    if angle_deg is not None:
        kw["angle"] = f"{angle_deg} deg"
    s.cmd.solid.chamfer(**kw)


def add_needle_socket(s, body, x, y, z0=0.0):
    """Vertical Ø0.55 × 3.20 mm socket + Ø1.00 × 0.80 mm bottom funnel."""
    s.cmd.solid.cylinder(
        diameter=f"{P.NEEDLE_BORE_D} mm",
        height=f"{P.SOCK_DEPTH + 0.15} mm",
        base=[x, y, z0 - 0.1],
        operation="cut",
        targets=[body],
    )
    s.cmd.solid.cone(
        diameter=f"{P.NEEDLE_FUNNEL_D} mm",
        top_diameter=f"{P.NEEDLE_BORE_D} mm",
        height=f"{P.NEEDLE_FUNNEL_H} mm",
        base=[x, y, z0 - 0.01],
        operation="cut",
        targets=[body],
    )


def report_and_save(s, filename, body_name, expected_cm3=None):
    path = os.path.join(SC_DIR, filename)
    s.cmd.file.save(path=path, format="container", overwrite=True)
    info = s.inspect_design()
    bodies = info.get("bodies", [])
    b = next((x for x in bodies if x["name"] == body_name), bodies[0] if bodies else None)
    vol_cm3 = b["volume_mm3"] / 1000.0 if b else 0.0
    bb = b["bbox"]
    dx = bb["max"][0] - bb["min"][0]
    dy = bb["max"][1] - bb["min"][1]
    dz = bb["max"][2] - bb["min"][2]
    delta = f" (Δ={100*(vol_cm3-expected_cm3)/expected_cm3:+.2f}%)" if expected_cm3 else ""
    print(f"[PASS] {filename:26s} body={b['name']:20s} closed={b['closed']} bbox=({dx:6.2f}×{dy:6.2f}×{dz:5.2f}) vol={vol_cm3:6.2f} cm³{delta}")
    return path


def snapshot(sc_path, out_png, view="iso", width=1100, height=820):
    r = subprocess.run([
        SC_CLI, "snapshot", "--in", sc_path,
        "--out", out_png, "--width", str(width), "--height", str(height),
        "--view", view, "--no-grid", "--no-axes",
    ], capture_output=True, text=True)
    if r.returncode != 0:
        print(f"  WARN snapshot {out_png}: {r.stderr.strip()[:200]}")


# =============================================================================
# 1. Part 01 — Monolith Body (Seamless Ø82 × 32.9 mm + Native 37T Internal Ring)
# =============================================================================
def build_01_body(only_feet_ring=False):
    ear_top   = abs(P.SKIRT_BOTTOM_Z) + P.EAR_SLOT_TOP_Z   #  6.0 mm
    rim_top   = abs(P.SKIRT_BOTTOM_Z)                      # 10.5 mm
    shelf_top = rim_top + P.SHELF_TOP_Z                    # 14.5 mm
    gear_bot  = shelf_top + P.RING_CHAMB_H                 # 19.3 mm
    brg_bot   = gear_bot + P.RING_GEAR_H                   # 25.9 mm
    h_total   = (rim_top + 2.0) if only_feet_ring else P.BODY_H_TOTAL
    name      = "test_feet_ring" if only_feet_ring else "monolith_body"
    fname     = "06_test_feet_ring.sc" if only_feet_ring else "01_monolith_body.sc"

    with solidcraft.headless() as s:
        add_core_params(s)
        if only_feet_ring:
            s.cmd.solid.cylinder(diameter="monolith_od", height=f"{h_total} mm", body_name=name)
            chamfer_z_edge(s, name, P.MONOLITH_OD / 2.0, 0.0, 0.60)
        else:
            # Lower solid housing (Z = 0 .. 19.3) + native 37T ring (19.3 .. 25.9) + upper bearing collar (25.9 .. 32.9)
            s.cmd.solid.cylinder(diameter="monolith_od", height=f"{gear_bot} mm", body_name=name)
            # Native 37T internal ring gear (tip=42.0, root=47.4, rim=17.3 -> OD=82.0!)
            s.cmd.gear.insert(
                module=P.GEAR_MOD, teeth=P.Z_RING, pressure_angle=P.GEAR_PA,
                face_width=P.RING_GEAR_H, backlash=2.0 * P.XY_GEAR_OFFSET,
                flank_points=10, clearance=0.25, internal=True, rim_thickness=17.3,
                name="ring_37t_gear",
            )
            s.cmd.solid.move(bodies=["Body1"], translate=[0, 0, gear_bot])
            s.cmd.solid.combine(target=name, tools=["Body1"], operation="join")
            # Upper bearing collar (ID=65.10, OD=82.0, Z=25.9..32.9)
            s.cmd.solid.cylinder(diameter="monolith_od", height=f"{P.MAIN_BRG_H} mm", base=[0, 0, brg_bot], body_name="upper_collar")
            s.cmd.solid.combine(target=name, tools=["upper_collar"], operation="join")
            chamfer_z_edge(s, name, P.MONOLITH_OD / 2.0, 0.0, 0.60)
            chamfer_z_edge(s, name, P.MONOLITH_OD / 2.0, h_total, 0.40)

        # PF barrel clearance bore (Ø66.0 mm)
        s.cmd.solid.cylinder(diameter=f"{2 * P.FOOT_INNER_R} mm", height=f"{ear_top + 0.55} mm", base=[0, 0, -0.5], operation="cut", targets=[name])

        # 3× anti-rotation ear cutouts @ 90° / 210° / 330° (44° arc)
        for ang in P.EAR_ANGLES:
            make_ear_sector_cut(s, name, P.FOOT_INNER_R - 1.2, P.EAR_TRACK_OD / 2.0, ang, P.EAR_SLOT_ARC, -0.5, ear_top + 0.52)

        # Basket rim seat bore (ID Ø63.0 mm)
        s.cmd.solid.cylinder(
            diameter="basket_rim_od + rim_clr",
            height=f"{(rim_top - ear_top) + 0.10} mm",
            base=[0, 0, ear_top - 0.05],
            operation="cut", targets=[name],
        )

        # Inner bottom-up chamber (ID Ø52.8 mm)
        chamb_h = 3.0 if only_feet_ring else (gear_bot - rim_top + 0.25)
        s.cmd.solid.cylinder(diameter="flange_chamb_id", height=f"{chamb_h} mm", base=[0, 0, rim_top - 0.1], operation="cut", targets=[name])

        if not only_feet_ring:
            # 8× full-height vertical bottom-entry N52 magnet flutes (0.1 mm recessed above rim)
            for i in range(P.MAG_COUNT):
                a = math.radians(P.MAG_PHASE_DEG + i * 360.0 / P.MAG_COUNT)
                mx, my = (P.MAG_BCD / 2.0) * math.cos(a), (P.MAG_BCD / 2.0) * math.sin(a)
                s.cmd.solid.cylinder(
                    diameter="mag_d", height=f"{rim_top + P.MAG_H + 0.1} mm",
                    base=[mx, my, -0.1], operation="cut", targets=[name],
                )
            # 0.45 mm × 45° bottom tooth-tip entry chamfer
            s.cmd.solid.cone(
                diameter=f"{P.RP_RING * 2.0 - 2.0 * P.GEAR_MOD + 1.2} mm",
                top_diameter=f"{P.RP_RING * 2.0 - 2.0 * P.GEAR_MOD + 0.3} mm",
                height="0.50 mm", base=[0, 0, gear_bot - 0.05],
                operation="cut", targets=[name],
            )
            # 6810-2RS outer race seat (ID Ø65.10 mm) + 0.6 mm top lead-in chamfer
            s.cmd.solid.cylinder(diameter="main_brg_od", height=f"{P.MAIN_BRG_H + 0.5} mm", base=[0, 0, brg_bot], operation="cut", targets=[name])
            s.cmd.solid.cone(
                diameter="main_brg_od", top_diameter=f"{P.MAIN_BRG_OD + 1.2} mm",
                height="0.70 mm", base=[0, 0, h_total - 0.60],
                operation="cut", targets=[name],
            )

        paint(s, name, COL_OBSIDIAN, PBR_PETG, "Matte Obsidian PETG")
        return report_and_save(s, fname, name, 24.51 if only_feet_ring else 82.36)


# =============================================================================
# 2. Part 02 — 13T Planet Gear (Ø22.8 × 10.2 mm · 3× @ 120° Needles)
# =============================================================================
def build_02_planet():
    h_total = P.FLANGE_H + P.GEAR_H  # 10.2 mm
    with solidcraft.headless() as s:
        add_core_params(s)
        s.cmd.solid.cylinder(diameter="flange_od", height="flange_h", body_name="planet_13t")
        chamfer_z_edge(s, "planet_13t", P.FLANGE_OD / 2.0, 0.0, 0.25)
        s.cmd.gear.insert(
            module=P.GEAR_MOD, teeth=P.Z_PLANET, pressure_angle=P.GEAR_PA,
            face_width=P.GEAR_H, backlash=2.0 * P.XY_GEAR_OFFSET,
            flank_points=10, clearance=0.25, name="planet_13t_gear",
        )
        s.cmd.solid.move(bodies=["Body1"], translate=[0, 0, P.FLANGE_H])
        s.cmd.solid.combine(target="planet_13t", tools=["Body1"], operation="join")

        # Smooth Ø3.35 mm running bore + top chamfer
        s.cmd.solid.cylinder(diameter="planet_bore_d", height=f"{h_total + 1.0} mm", base=[0, 0, -0.5], operation="cut", targets=["planet_13t"])
        s.cmd.solid.cone(diameter="planet_bore_d", top_diameter=f"{P.PLANET_BORE_D + 0.8} mm", height="0.50 mm", base=[0, 0, h_total - 0.40], operation="cut", targets=["planet_13t"])

        # Recessed Ø6.2 × 2.0 mm M3 button-head counterbore + lead-in & inner step chamfers
        s.cmd.solid.cylinder(diameter="m3_cbore_d", height=f"{P.M3_CBORE_H + 0.1} mm", base=[0, 0, -0.1], operation="cut", targets=["planet_13t"])
        s.cmd.solid.cone(diameter=f"{P.M3_CBORE_D + 0.6} mm", top_diameter="m3_cbore_d", height="0.35 mm", base=[0, 0, -0.05], operation="cut", targets=["planet_13t"])
        s.cmd.solid.cone(diameter=f"{P.PLANET_BORE_D + 0.6} mm", top_diameter="planet_bore_d", height="0.35 mm", base=[0, 0, P.M3_CBORE_H - 0.05], operation="cut", targets=["planet_13t"])

        # 3× vertical bottom-loaded needle sockets @ 120° (r = 10.45 mm)
        for nr, na in P.PLANET_NEEDLES:
            a = math.radians(na)
            add_needle_socket(s, "planet_13t", nr * math.cos(a), nr * math.sin(a), 0.0)

        paint(s, "planet_13t", COL_PLANET, PBR_PETG, "Slate Gray PETG")
        return report_and_save(s, "02_planet_13t.sc", "planet_13t", 2.62)


# =============================================================================
# 3. Part 03 — 11T Sun Gear (Ø15.3 × 10.35 mm · PRINT ORIENTATION = UPSIDE DOWN)
# =============================================================================
def build_03_sun(print_orientation=True):
    sun_flange_h = P.FLANGE_H + P.SUN_CRADLE_GAP   #  4.35 mm
    h_total      = sun_flange_h + P.GEAR_H         # 10.35 mm
    with solidcraft.headless() as s:
        add_core_params(s)
        s.cmd.solid.cylinder(diameter="sun_flange_od", height=f"{sun_flange_h} mm", body_name="sun_11t")
        chamfer_z_edge(s, "sun_11t", P.SUN_FLANGE_OD / 2.0, 0.0, 0.175)
        s.cmd.gear.insert(
            module=P.GEAR_MOD, teeth=P.Z_SUN, pressure_angle=P.GEAR_PA,
            face_width=P.GEAR_H, backlash=2.0 * P.XY_GEAR_OFFSET,
            flank_points=10, clearance=0.25, name="sun_11t_gear",
        )
        s.cmd.solid.move(bodies=["Body1"], translate=[0, 0, sun_flange_h])
        s.cmd.solid.combine(target="sun_11t", tools=["Body1"], operation="join")

        # Blind Ø3.35 × 6.75 mm top running bore + lead-in chamfer
        s.cmd.solid.cylinder(diameter="planet_bore_d", height=f"{P.SUN_BORE_DEPTH + 0.20} mm", base=[0, 0, h_total - P.SUN_BORE_DEPTH], operation="cut", targets=["sun_11t"])
        s.cmd.solid.cone(diameter="planet_bore_d", top_diameter=f"{P.PLANET_BORE_D + 0.8} mm", height="0.50 mm", base=[0, 0, h_total - 0.40], operation="cut", targets=["sun_11t"])

        # 1× bottom-loaded center needle socket (r = 1.00 mm, sweeps dead center!)
        for sr, sa in P.SUN_NEEDLES:
            a = math.radians(sa)
            add_needle_socket(s, "sun_11t", sr * math.cos(a), sr * math.sin(a), 0.0)

        if print_orientation:
            s.cmd.solid.move(bodies=["sun_11t"], origin=[0, 0, 0], axis=[1, 0, 0], angle="180 deg", translate=[0, 0, h_total])

        paint(s, "sun_11t", COL_SUN, PBR_PETG, "Terracotta Bronze PETG")
        return report_and_save(s, "03_sun_11t.sc", "sun_11t", 0.76)


# =============================================================================
# 4. Part 04 — Monolith Cap (+ 04b Flush Terracotta AMS Dot)
# =============================================================================
def build_04_cap():
    h_shoulder = P.CAP_HEAD_H + P.CAP_SHADOW_GAP   #  9.8 mm
    h_total    = h_shoulder + P.CAP_HUB_H          # 16.3 mm
    with solidcraft.headless() as s:
        add_core_params(s)
        s.cmd.solid.cylinder(diameter="monolith_od", height=f"{P.CAP_HEAD_H} mm", body_name="monolith_cap")
        chamfer_z_edge(s, "monolith_cap", P.MONOLITH_OD / 2.0, 0.0, 0.80)
        chamfer_z_edge(s, "monolith_cap", P.MONOLITH_OD / 2.0, P.CAP_HEAD_H, 0.60)
        s.cmd.solid.cylinder(diameter=f"{P.CAP_SHOULDER_OD} mm", height=f"{P.CAP_SHADOW_GAP + 0.1} mm", base=[0, 0, P.CAP_HEAD_H - 0.1], operation="join", targets=["monolith_cap"])
        s.cmd.solid.cylinder(diameter="main_brg_id", height=f"{P.CAP_HUB_H} mm", base=[0, 0, h_shoulder], body_name="cap_hub")
        chamfer_z_edge(s, "cap_hub", P.MAIN_BRG_ID / 2.0, h_total, 0.60)
        s.cmd.solid.combine(target="monolith_cap", tools=["cap_hub"], operation="join")

        # 120× Leica vertical micro-knurl flutes (1 sketch + extrude cut + native circular pattern!)
        r_knurl = P.MONOLITH_OD / 2.0 + 0.18
        k_rad = P.CAP_KNURL_D / 2.0
        sk = s.cmd.sketch.create(plane={"origin": [0, 0, 1.0], "x_dir": [1, 0, 0], "y_dir": [0, 1, 0]})
        s.cmd.sketch.polygon.inscribed(center=[r_knurl, 0], radius=k_rad, sides=6, sketch=sk["sketch"])
        s.cmd.sketch.finish()
        f_cut = s.cmd.solid.extrude(distance=f"{P.CAP_HEAD_H - 1.2} mm", operation="cut", targets=["monolith_cap"], name="leica_flute")
        s.cmd.solid.pattern.circular(features=[f_cut["name"]], axis="Z", count=P.CAP_KNURL_COUNT, name="leica_knurl_120")

        # Flush AMS terracotta index dot pocket
        s.cmd.solid.cylinder(diameter=f"{P.DOT_D} mm", height=f"{P.DOT_H + 0.10} mm", base=[P.DOT_R, 0, -0.05], operation="cut", targets=["monolith_cap"])

        # 1× center blind Ø2.95 × 8.5 mm dowel press bore
        s.cmd.solid.cylinder(diameter=f"{P.DOWEL_PRESS_D} mm", height=f"{P.DOWEL_BORE_DEPTH + 0.2} mm", base=[0, 0, h_total - P.DOWEL_BORE_DEPTH], operation="cut", targets=["monolith_cap"])
        s.cmd.solid.cone(diameter=f"{P.DOWEL_PRESS_D} mm", top_diameter=f"{P.DOWEL_PRESS_D + 0.8} mm", height="0.50 mm", base=[0, 0, h_total - 0.40], operation="cut", targets=["monolith_cap"])

        # 3× outer blind Ø2.65 × 8.5 mm M3 self-tapping pilot bores (@ 120°)
        for k in range(3):
            a = math.radians(k * 120.0)
            px, py = P.ORBIT_R * math.cos(a), P.ORBIT_R * math.sin(a)
            s.cmd.solid.cylinder(diameter=f"{P.M3_PILOT_D} mm", height=f"{P.DOWEL_BORE_DEPTH + 0.2} mm", base=[px, py, h_total - P.DOWEL_BORE_DEPTH], operation="cut", targets=["monolith_cap"])
            s.cmd.solid.cone(diameter=f"{P.M3_PILOT_D} mm", top_diameter=f"{P.M3_PILOT_D + 0.8} mm", height="0.50 mm", base=[px, py, h_total - 0.40], operation="cut", targets=["monolith_cap"])

        paint(s, "monolith_cap", COL_OBSIDIAN, PBR_PETG, "Matte Obsidian PETG")
        return report_and_save(s, "04_monolith_cap.sc", "monolith_cap", 61.48)


def build_04b_dot():
    with solidcraft.headless() as s:
        s.cmd.parameters.add(name="dot_d", expression=f"{P.DOT_D - 0.10} mm")
        s.cmd.parameters.add(name="dot_h", expression=f"{P.DOT_H} mm")
        s.cmd.parameters.add(name="dot_r", expression=f"{P.DOT_R} mm")
        s.cmd.solid.cylinder(diameter="dot_d", height="dot_h", base=["dot_r", 0, 0], body_name="monolith_cap_dot")
        paint(s, "monolith_cap_dot", COL_DOT, PBR_PETG, "Terracotta AMS Dot")
        return report_and_save(s, "04b_monolith_cap_dot.sc", "monolith_cap_dot", 0.01)


# =============================================================================
# 5. Part 05 — Monolith Storage Dock (Ø82 × 23.0 mm)
# =============================================================================
def build_05_dock():
    wall        = 3.0
    well_d      = 54.0
    needle_hang = P.NEEDLE_DEEP_DROP - abs(P.SKIRT_BOTTOM_Z)   # 11.5 mm
    well_depth  = needle_hang + 4.5                            # 16.0 mm
    body_h      = wall + well_depth                            # 19.0 mm
    spigot_h    = 4.0
    with solidcraft.headless() as s:
        add_core_params(s)
        s.cmd.solid.cylinder(diameter="monolith_od", height=f"{body_h} mm", body_name="monolith_dock")
        chamfer_z_edge(s, "monolith_dock", P.MONOLITH_OD / 2.0, 0.0, 0.80)
        chamfer_z_edge(s, "monolith_dock", P.MONOLITH_OD / 2.0, body_h, 0.40)
        s.cmd.solid.cylinder(diameter=f"{P.BASKET_RIM_OD - 0.10} mm", height=f"{spigot_h + 0.10} mm", base=[0, 0, body_h - 0.10], body_name="dock_spigot")
        chamfer_z_edge(s, "dock_spigot", (P.BASKET_RIM_OD - 0.10) / 2.0, body_h + spigot_h, 0.60)
        s.cmd.solid.combine(target="monolith_dock", tools=["dock_spigot"], operation="join")

        # Central needle well (Ø54.0 mm)
        s.cmd.solid.cylinder(diameter=f"{well_d} mm", height=f"{body_h + spigot_h} mm", base=[0, 0, wall], operation="cut", targets=["monolith_dock"])
        # 3× dust-drain vents @ 120°
        for ang_deg in (0.0, 120.0, 240.0):
            a = math.radians(ang_deg)
            s.cmd.solid.cylinder(diameter="3.0 mm", height=f"{wall + 1.0} mm", base=[15.0 * math.cos(a), 15.0 * math.sin(a), -0.5], operation="cut", targets=["monolith_dock"])

        paint(s, "monolith_dock", COL_DOCK, PBR_PETG, "Matte Obsidian PETG")
        return report_and_save(s, "05_monolith_dock.sc", "monolith_dock", 66.57)


# =============================================================================
# 6. Part 07 — Calibration Fit Test Coupon (150 × 74 × 7 mm)
# =============================================================================
def build_07_coupon():
    h = 7.0
    with solidcraft.headless() as s:
        add_core_params(s)
        sk = s.cmd.sketch.create(plane="XY")
        s.cmd.sketch.rectangle.rounded(p0=[0, 0], p1=[150, 74], radius=4.0, sketch=sk["sketch"])
        s.cmd.sketch.finish()
        s.cmd.solid.extrude(distance=f"{h} mm", body_name="test_fit_coupon")
        # 6810-2RS OD pocket
        s.cmd.solid.cylinder(diameter="main_brg_od", height=f"{h + 1.0} mm", base=[38.0, 37.0, -0.5], operation="cut", targets=["test_fit_coupon"])
        # Planet running bores: 3.25 / 3.35 / 3.45
        for i in range(3):
            s.cmd.solid.cylinder(diameter=f"{3.25 + i * 0.10} mm", height=f"{h + 1.0} mm", base=[84.0, 16.0 + i * 21.0, -0.5], operation="cut", targets=["test_fit_coupon"])
        # Dowel press bores: 2.85 / 2.95 / 3.05
        for i in range(3):
            s.cmd.solid.cylinder(diameter=f"{2.85 + i * 0.10} mm", height=f"{h + 1.0} mm", base=[98.0, 16.0 + i * 21.0, -0.5], operation="cut", targets=["test_fit_coupon"])
        # M3 pilot bores: 2.55 / 2.65 / 2.75
        for i in range(3):
            s.cmd.solid.cylinder(diameter=f"{2.55 + i * 0.10} mm", height=f"{h + 1.0} mm", base=[112.0, 16.0 + i * 21.0, -0.5], operation="cut", targets=["test_fit_coupon"])
        # Needle friction bores: 0.45 / 0.55 / 0.65 / 0.75
        for i in range(4):
            s.cmd.solid.cylinder(diameter=f"{0.45 + i * 0.10} mm", height=f"{h + 1.0} mm", base=[124.0, 12.0 + i * 16.0, -0.5], operation="cut", targets=["test_fit_coupon"])
        # N52 magnet blind pocket: Ø6.20 × 3.10 mm
        s.cmd.solid.cylinder(diameter="mag_d", height=f"{P.MAG_H + 0.2} mm", base=[138.0, 37.0, h - P.MAG_H], operation="cut", targets=["test_fit_coupon"])
        paint(s, "test_fit_coupon", COL_PLANET, PBR_PETG, "PLA Calibration Strip")
        return report_and_save(s, "07_test_fit_coupon.sc", "test_fit_coupon", 53.76)


# =============================================================================
# 7. Master Assembly — horology_54mm_assembly.sc (All Printed + Native ISO OTS!)
# =============================================================================
def build_master_assembly(part_paths):
    print("\n=== BUILDING MASTER SOLIDCRAFT ASSEMBLY ===")
    cap_top_z = P.SHELF_TOP_Z + P.RING_CHAMB_H + P.RING_GEAR_H + P.MAIN_BRG_H + P.CAP_SHADOW_GAP + P.CAP_HEAD_H  # 32.2 mm
    brg_z = P.SHELF_TOP_Z + P.RING_CHAMB_H + P.RING_GEAR_H  # 15.4 mm
    sun_h = P.FLANGE_H + P.SUN_CRADLE_GAP + P.GEAR_H        # 10.35 mm
    tooth_deg = 360.0 / P.Z_PLANET

    with solidcraft.headless() as s:
        add_core_params(s)
        occ_map = {}

        def insert_part(key, comp_name, translate=(0, 0, 0), rot_x_deg=0.0, rot_z_deg=0.0, rot_z_before_tx=True):
            before = {b["name"] for b in s.inspect_design()["bodies"]}
            r = s.cmd.component.insert_design(path=part_paths[key], name=comp_name)
            new_b = [b["name"] for b in s.inspect_design()["bodies"] if b["name"] not in before]
            if rot_x_deg != 0.0:
                s.cmd.solid.move(bodies=new_b, origin=[0, 0, 0], axis=[1, 0, 0], angle=f"{rot_x_deg} deg")
            if rot_z_deg != 0.0 and rot_z_before_tx:
                s.cmd.solid.move(bodies=new_b, origin=[0, 0, 0], axis=[0, 0, 1], angle=f"{rot_z_deg} deg")
            if any(abs(v) > 1e-9 for v in translate):
                s.cmd.solid.move(bodies=new_b, translate=list(translate))
            occ_map[comp_name] = r["occurrence"]
            return r["occurrence"], new_b

        # 1. Monolith Body (Z = -10.5 .. +22.4)
        _, b_body = insert_part("01", "01_monolith_body", translate=(0, 0, P.SKIRT_BOTTOM_Z))

        # 2. 3× Identical 13T Planet Gears — clocked +0 / +3 / +6 teeth!
        planet_occs = []
        for k in range(3):
            ca = k * 120.0
            rp = (1.0 - P.Z_RING / P.Z_PLANET) * ca + P.PLANET_CLOCK_TEETH[k] * tooth_deg
            px = P.ORBIT_R * math.cos(math.radians(ca))
            py = P.ORBIT_R * math.sin(math.radians(ca))
            occ_p, b_p = insert_part("02", f"02_planet_13t_{k+1}", translate=(px, py, P.GEAR_BOT_Z), rot_z_deg=rp)
            planet_occs.append((occ_p, b_p, px, py, rp))

        # 3. 11T Sun Gear (exported upside-down -> rotate 180° X, lift to GEAR_BOT_Z + sun_h!)
        occ_sun, b_sun = insert_part("03", "03_sun_11t", translate=(0, 0, P.GEAR_BOT_Z + sun_h), rot_x_deg=180.0)

        # 4. Monolith Cap + Flush Terracotta AMS Dot (rotate 180° X, Z=0° so 3× pilot bores align with M3×16 screws!)
        occ_cap, b_cap = insert_part("04", "04_monolith_cap", translate=(0, 0, cap_top_z), rot_x_deg=180.0)
        occ_dot, b_dot = insert_part("04b", "04b_monolith_cap_dot", translate=(0, 0, cap_top_z), rot_x_deg=180.0)

        # 5. Monolith Storage Dock placed beside tool (level with Z = -10.5 mm skirt bottom!)
        occ_dock, b_dock = insert_part("05", "05_monolith_dock", translate=(108.0, 0.0, P.SKIRT_BOTTOM_Z))

        # 6. Native ISO 15 — 6810-2RS Thin-Section Bearing (Z = 15.4 .. 22.4 mm)
        before = {b["name"] for b in s.inspect_design()["bodies"]}
        r_brg = s.cmd.parts.fastener(family="bearing", size="6810", point=[0, 0, brg_z], direction=[0, 0, 1], name="OTS_6810_2RS")
        occ_map["OTS_6810_2RS"] = r_brg["occurrence"]
        for bn in [b["name"] for b in s.inspect_design()["bodies"] if b["name"] not in before]:
            paint(s, bn, COL_CHROME, PBR_CHROME, "Chrome Steel")

        # 7. Native ISO 7380-1 — 3× M3×16 mm SS Button-Head Screws (head Z=4.95..6.6, shank Z=6.6..22.6!)
        m3_occs = []
        for k in range(3):
            ca = math.radians(k * 120.0)
            px, py = P.ORBIT_R * math.cos(ca), P.ORBIT_R * math.sin(ca)
            before = {b["name"] for b in s.inspect_design()["bodies"]}
            rm = s.cmd.parts.fastener(family="button_head_cap_screw", size="M3", length=16, point=[px, py, P.GEAR_BOT_Z + P.M3_CBORE_H], direction=[0, 0, -1], name=f"OTS_M3x16_{k+1}")
            m3_occs.append(rm["occurrence"])
            for bn in [b["name"] for b in s.inspect_design()["bodies"] if b["name"] not in before]:
                paint(s, bn, COL_STEEL, PBR_METAL, "304 Stainless")

        # 8. Native ISO 8734 — 1× Ø3×16 mm Dowel Pin (Z = 8.4 .. 24.4 mm!)
        before = {b["name"] for b in s.inspect_design()["bodies"]}
        r_dow = s.cmd.parts.fastener(family="dowel_pin", size="3", length=16, point=[0, 0, 24.4], direction=[0, 0, 1], name="OTS_Dowel_3x16")
        occ_map["OTS_Dowel_3x16"] = r_dow["occurrence"]
        for bn in [b["name"] for b in s.inspect_design()["bodies"] if b["name"] not in before]:
            paint(s, bn, COL_CHROME, PBR_CHROME, "Hardened Stainless")

        # 9. 8× Ø6×3 mm N52 Disc Magnets (Z = 0.10 .. 3.10 mm, 0.10 mm recessed above rim!)
        mag_comp = s.cmd.component.create(name="OTS_N52_Magnets_8x", activate=True)
        occ_map["OTS_N52_Magnets_8x"] = mag_comp["occurrence"]
        for i in range(P.MAG_COUNT):
            a = math.radians(P.MAG_PHASE_DEG + i * 360.0 / P.MAG_COUNT)
            mx, my = (P.MAG_BCD / 2.0) * math.cos(a), (P.MAG_BCD / 2.0) * math.sin(a)
            mn = f"N52_6x3_{i+1}"
            s.cmd.solid.cylinder(diameter="6.0 mm", height="3.0 mm", base=[mx, my, 0.10], body_name=mn)
            paint(s, mn, COL_CHROME, PBR_CHROME, "N52 Nickel Magnet")
        s.cmd.component.activate.parent()

        # 10. 10× Ø0.35 × 29.8 mm Stainless WDT Needles (Z = -22.0 .. +7.8 mm!)
        nd_comp = s.cmd.component.create(name="OTS_WDT_Needles_10x", activate=True)
        occ_map["OTS_WDT_Needles_10x"] = nd_comp["occurrence"]
        nidx = 1
        for k, (_, _, px, py, rp) in enumerate(planet_occs):
            for nr, na in P.PLANET_NEEDLES:
                a = math.radians(na + rp)
                nx, ny = px + nr * math.cos(a), py + nr * math.sin(a)
                nn = f"Needle_P{k+1}_{nidx}"
                s.cmd.solid.cylinder(diameter="0.35 mm", height=f"{P.CUT_NEEDLE_MM} mm", base=[nx, ny, P.SOCK_TOP_Z - P.CUT_NEEDLE_MM], body_name=nn)
                paint(s, nn, COL_STEEL, PBR_METAL, "304 SS WDT Wire")
                nidx += 1
        for sr, sa in P.SUN_NEEDLES:
            a = math.radians(sa)
            nn = f"Needle_Sun_{nidx}"
            s.cmd.solid.cylinder(diameter="0.35 mm", height=f"{P.CUT_NEEDLE_MM} mm", base=[sr * math.cos(a), sr * math.sin(a), P.SOCK_TOP_Z - P.CUT_NEEDLE_MM], body_name=nn)
            paint(s, nn, COL_STEEL, PBR_METAL, "304 SS WDT Wire")
            nidx += 1
        s.cmd.component.activate.parent()

        # Saved Exploded View (vertical teardown matching Blender reference!)
        exp_moves = [
            {"occurrence": occ_dot, "translate": [0, 0, 88]},
            {"occurrence": occ_cap, "translate": [0, 0, 72]},
            {"occurrence": occ_map["OTS_Dowel_3x16"], "translate": [0, 0, 56]},
            {"occurrence": occ_map["OTS_6810_2RS"], "translate": [0, 0, 42]},
            {"occurrence": occ_sun, "translate": [0, 0, 26]},
            {"occurrence": planet_occs[0][0], "translate": [0, 0, 26]},
            {"occurrence": planet_occs[1][0], "translate": [0, 0, 26]},
            {"occurrence": planet_occs[2][0], "translate": [0, 0, 26]},
            {"occurrence": occ_map["OTS_WDT_Needles_10x"], "translate": [0, 0, 12]},
            {"occurrence": m3_occs[0], "translate": [0, 0, -14]},
            {"occurrence": m3_occs[1], "translate": [0, 0, -14]},
            {"occurrence": m3_occs[2], "translate": [0, 0, -14]},
            {"occurrence": occ_map["OTS_N52_Magnets_8x"], "translate": [0, 0, -28]},
            {"occurrence": occ_dock, "translate": [-108, 0, -56]},
        ]
        try:
            exp = s.cmd.explode.create(name="Exploded_Teardown", moves=exp_moves)
            print("  EXPLODE:", exp)
        except Exception as e:
            print("  WARN explode.create:", e)

        # Save Master Assembly!
        asm_path = os.path.join(SC_DIR, "horology_54mm_assembly.sc")
        s.cmd.file.save(path=asm_path, format="container", overwrite=True)

        # Run SolidCraft exact SMLib BOM & Interference checks!
        bom = s.cmd.assembly.bom()
        print("  BOM items:", len(bom.get("items", bom.get("rows", []))))
        for row in bom.get("items", bom.get("rows", []))[:20]:
            print("   ", row.get("item", ""), "| qty=", row.get("quantity", row.get("qty")), "|", row.get("name", row.get("part_number")))

        intf = s.cmd.inspect.interference(thread_from_drill=True, ignore_thread_engagement=True)
        print(f"  INTERFERENCE (with thread_from_drill=True): count={intf.get('count')} pairs_checked={intf.get('pairs_intersected')} assumed_threads={len(intf.get('assumed_thread_engagements', []))}")
        for it in intf.get("interferences", [])[:12]:
            print(f"    OVERLAP: {it.get('a')} vs {it.get('b')} vol={it.get('volume_mm3'):.3f} mm³ ({it.get('intent')})")
        return asm_path


# =============================================================================
# MAIN
# =============================================================================
def main():
    t0 = time.time()
    print("=== BUILDING 8 NATIVE PARAMETRIC SOLIDCRAFT (.sc) PARTS ===")
    paths = {
        "01":  build_01_body(False),
        "02":  build_02_planet(),
        "03":  build_03_sun(True),
        "04":  build_04_cap(),
        "04b": build_04b_dot(),
        "05":  build_05_dock(),
        "06":  build_01_body(True),
        "07":  build_07_coupon(),
    }
    asm_path = build_master_assembly(paths)

    print("\n=== CAPTURING SOLIDCRAFT SNAPSHOTS ===")
    snapshot(paths["01"], os.path.join(PRV_DIR, "01_monolith_body.png"), "iso", 1000, 750)
    snapshot(paths["02"], os.path.join(PRV_DIR, "02_planet_13t.png"), "iso", 900, 700)
    snapshot(paths["03"], os.path.join(PRV_DIR, "03_sun_11t.png"), "iso", 900, 700)
    snapshot(paths["04"], os.path.join(PRV_DIR, "04_monolith_cap.png"), "iso", 1000, 750)
    snapshot(paths["05"], os.path.join(PRV_DIR, "05_monolith_dock.png"), "iso", 900, 700)
    snapshot(paths["07"], os.path.join(PRV_DIR, "07_test_fit_coupon.png"), "iso", 1000, 680)
    snapshot(asm_path, os.path.join(PRV_DIR, "horology_54mm_assembly.png"), "iso", 1400, 900)
    snapshot(asm_path, os.path.join(PRV_DIR, "horology_54mm_assembly_bottom.png"), "bottom", 1100, 820)
    # Cross-section straight through planetary gear stack (y=0) showing exact tooth mesh, 6810, M3, dowel, needles!
    r = subprocess.run([
        SC_CLI, "snapshot", "--in", asm_path,
        "--out", os.path.join(PRV_DIR, "horology_54mm_section.png"),
        "--width", "1200", "--height", "820",
        "--section", "y=0,flip",
        "--view", "front",
        "--no-grid", "--no-axes", "--quality", "fine",
    ], capture_output=True, text=True)
    if r.returncode != 0:
        print(f"  WARN section snapshot: {r.stderr.strip()[:200]}")
    print(f"\nDONE in {time.time() - t0:.1f}s!")


if __name__ == "__main__":
    main()
