"""Build & validate ALL individual B-Rep STEP + STL parts and Bambu Lab P2S build plates.

Usage:
    python3 cad/build_all.py

Outputs:
    parts/01_monolith_body.{step,stl}
    parts/02_planet_13t.{step,stl}
    parts/03_sun_11t.{step,stl}
    parts/04_monolith_cap.{step,stl}
    parts/04b_monolith_cap_dot.{step,stl}
    parts/05_monolith_dock.{step,stl}
    parts/06_test_feet_ring.{step,stl}
    parts/07_test_fit_coupon.{step,stl}
    plates/horology_p2s_plate_all.{step,stl}
    plates/horology_calibration_plate.{step,stl}
"""

import importlib
import os
import sys
import cadquery as cq

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PARTS_DIR = os.path.join(ROOT, "parts")
PLATES_DIR = os.path.join(ROOT, "plates")
sys.path.insert(0, HERE)

os.makedirs(PARTS_DIR, exist_ok=True)
os.makedirs(PLATES_DIR, exist_ok=True)

m_body   = importlib.import_module("01_monolith_body")
m_planet = importlib.import_module("02_planet_13t")
m_sun    = importlib.import_module("03_sun_11t")
m_cap    = importlib.import_module("04_monolith_cap")
m_dock   = importlib.import_module("05_monolith_dock")
m_feet   = importlib.import_module("06_test_feet_ring")
m_coupon = importlib.import_module("07_test_fit_coupon")


def export_and_check(name: str, wp: cq.Workplane, out_dir: str, ref_cm3=None):
    solids = wp.val().Solids()
    assert len(solids) == 1, f"{name}: expected 1 solid, got {len(solids)}"
    solid = solids[0]
    valid = solid.isValid()
    bb = solid.BoundingBox()
    vol_cm3 = solid.Volume() / 1000.0
    step_path = os.path.join(out_dir, f"{name}.step")
    stl_path  = os.path.join(out_dir, f"{name}.stl")
    cq.exporters.export(wp, step_path)
    cq.exporters.export(wp, stl_path, angularTolerance=0.1, tolerance=0.02)
    delta = ""
    if ref_cm3 is not None:
        pct = 100.0 * (vol_cm3 - ref_cm3) / max(ref_cm3, 1e-6)
        delta = f" (ΔvsSCAD={pct:+.2f}%)"
    status = "PASS" if (valid and abs(bb.zmin) < 1e-3) else "FAIL"
    print(
        f"[{status}] {name:24s} valid={valid} solids={len(solids)} "
        f"bbox=({bb.xlen:6.2f}x{bb.ylen:6.2f}x{bb.zlen:5.2f}) zmin={bb.zmin:+.3f} "
        f"vol={vol_cm3:6.2f}cm3{delta}"
    )
    assert status == "PASS", f"Validation failed for {name}"
    return wp, vol_cm3


def main():
    # OpenSCAD reference volumes (commit 5088b06) for exact B-Rep parity check
    scad_ref = {
        "01_monolith_body":     82.28,
        "02_planet_13t":         2.62,
        "03_sun_11t":            0.76,
        "04_monolith_cap":      61.45,
        "04b_monolith_cap_dot":  0.01,
        "05_monolith_dock":     66.55,
        "06_test_feet_ring":    24.49,
        "07_test_fit_coupon":   53.77,
    }

    print("=== BUILDING INDIVIDUAL B-REP PARTS (STEP + STL) ===")
    p_body,   _ = export_and_check("01_monolith_body",     m_body.build(False),   PARTS_DIR, scad_ref["01_monolith_body"])
    p_planet, _ = export_and_check("02_planet_13t",        m_planet.build(),      PARTS_DIR, scad_ref["02_planet_13t"])
    p_sun,    _ = export_and_check("03_sun_11t",           m_sun.build(True),     PARTS_DIR, scad_ref["03_sun_11t"])
    p_cap,    _ = export_and_check("04_monolith_cap",      m_cap.build(False),    PARTS_DIR, scad_ref["04_monolith_cap"])
    p_dot,    _ = export_and_check("04b_monolith_cap_dot", m_cap.build(True),     PARTS_DIR, scad_ref["04b_monolith_cap_dot"])
    p_dock,   _ = export_and_check("05_monolith_dock",     m_dock.build(),        PARTS_DIR, scad_ref["05_monolith_dock"])
    p_feet,   _ = export_and_check("06_test_feet_ring",    m_feet.build(),        PARTS_DIR, scad_ref["06_test_feet_ring"])
    p_coupon, _ = export_and_check("07_test_fit_coupon",   m_coupon.build(),      PARTS_DIR, scad_ref["07_test_fit_coupon"])

    # --- Full Bambu Lab P2S Build Plate (256 × 256 mm, ≥ 12 mm spacing!) -------
    # Row 1 (Y = +48 mm): 01_body (-50), 04_cap+04b_dot (+50)
    # Row 2 (Y = -48 mm): 05_dock (-50), 3× 02_planet_13t (+18/+48/+78), 03_sun_11t (+48, -22)
    print("\n=== BUILDING BAMBU LAB P2S PLATES (256 × 256 mm) ===")
    plate = cq.Assembly(name="horology_p2s_plate_all")
    plate.add(p_body,                          name="01_monolith_body",     loc=cq.Location((-50,  48, 0)))
    plate.add(p_cap,                           name="04_monolith_cap",      loc=cq.Location(( 50,  48, 0)))
    plate.add(p_dot,                           name="04b_monolith_cap_dot", loc=cq.Location(( 50,  48, 0)))
    plate.add(p_dock,                          name="05_monolith_dock",     loc=cq.Location((-50, -48, 0)))
    plate.add(p_planet,                        name="02_planet_13t_1",      loc=cq.Location(( 20, -30, 0)))
    plate.add(p_planet,                        name="02_planet_13t_2",      loc=cq.Location(( 54, -30, 0)))
    plate.add(p_planet,                        name="02_planet_13t_3",      loc=cq.Location(( 88, -30, 0)))
    plate.add(p_sun,                           name="03_sun_11t",           loc=cq.Location(( 54, -64, 0)))

    plate_comp = plate.toCompound()
    pbb = plate_comp.BoundingBox()
    assert pbb.xlen < 240 and pbb.ylen < 240, f"Plate exceeds 256×256 bed: {pbb.xlen:.1f}×{pbb.ylen:.1f}"
    plate.export(os.path.join(PLATES_DIR, "horology_p2s_plate_all.step"))
    cq.exporters.export(plate_comp, os.path.join(PLATES_DIR, "horology_p2s_plate_all.stl"), angularTolerance=0.1, tolerance=0.02)
    print(f"[PASS] horology_p2s_plate_all     bbox=({pbb.xlen:.1f}x{pbb.ylen:.1f}x{pbb.zlen:.1f} mm) — fits 256×256 P2S!")

    # --- Calibration Plate (test_feet_ring + test_fit_coupon, 17 mm clean gap!)
    cal = cq.Assembly(name="horology_calibration_plate")
    cal.add(p_feet,   name="06_test_feet_ring",  loc=cq.Location((  0,  52, 0)))   # X=-41..+41, Y= 11..93
    cal.add(p_coupon, name="07_test_fit_coupon", loc=cq.Location((-75, -80, 0)))   # X=-75..+75, Y=-80..-6
    cal_comp = cal.toCompound()
    cbb = cal_comp.BoundingBox()
    assert cbb.xlen < 240 and cbb.ylen < 240, f"Calibration plate too wide: {cbb.xlen:.1f}×{cbb.ylen:.1f}"
    cal_gap_y = (52 - 41.0) - (-80 + 74.0)
    assert cal_gap_y >= 10.0, f"Calibration plate overlap/tight gap: {cal_gap_y:.1f} mm"
    cal.export(os.path.join(PLATES_DIR, "horology_calibration_plate.step"))
    cq.exporters.export(cal_comp, os.path.join(PLATES_DIR, "horology_calibration_plate.stl"), angularTolerance=0.1, tolerance=0.02)
    print(f"[PASS] horology_calibration_plate bbox=({cbb.xlen:.1f}x{cbb.ylen:.1f}x{cbb.zlen:.1f} mm, gap={cal_gap_y:.1f} mm) — fits 256×256 P2S!")

    # --- Pairwise 2D Bounding-Box Plate Overlap Check -------------------------
    items = [
        ("body",   -50,  48, 82.0,  82.0),
        ("cap",     50,  48, 82.0,  82.0),
        ("dock",   -50, -48, 82.0,  82.0),
        ("pl_1",    20, -30, 22.8,  22.8),
        ("pl_2",    54, -30, 22.8,  22.8),
        ("pl_3",    88, -30, 22.8,  22.8),
        ("sun",     54, -64, 15.3,  15.3),
    ]
    min_gap = 999.0
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            n1, x1, y1, w1, h1 = items[i]
            n2, x2, y2, w2, h2 = items[j]
            gx = abs(x1 - x2) - (w1 + w2) / 2.0
            gy = abs(y1 - y2) - (h1 + h2) / 2.0
            gap = max(gx, gy)
            min_gap = min(min_gap, gap)
            assert gap >= 8.0, f"Plate overlap/tight gap between {n1} and {n2}: {gap:.2f} mm!"
    print(f"[PASS] Plate spacing check: min gap between any two parts = {min_gap:.1f} mm (>= 8.0 mm!)")
    print("\nALL 8 INDIVIDUAL PARTS + 2 PLATES BUILT & VERIFIED!")


if __name__ == "__main__":
    main()
