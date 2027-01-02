"""Headless Blender 4.0 Cycles renderer for:
  1. Realistic CAD cutaway cross-section (docs/images/hero_cross_section_realistic.jpg)
  2. 7 step-by-step assembly images (docs/images/step_01_prep.jpg .. step_07_final.jpg)

Reuses real watertight STLs from parts/ and helpers from scripts/render_blender.py.
Zero AI-generated imagery; zero invented features.

Usage:
  blender --background --python scripts/render_assembly_and_cutaway.py -- all
  blender --background --python scripts/render_assembly_and_cutaway.py -- cutaway
  blender --background --python scripts/render_assembly_and_cutaway.py -- steps
  blender --background --python scripts/render_assembly_and_cutaway.py -- step4 step5
"""

import math
import os
import sys
import bpy
import bmesh
from mathutils import Euler, Vector

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

import render_blender as rb  # noqa: E402

S = rb.S
OUT_DIR = rb.OUT_DIR
SOCK_TOP_Z = rb.GEAR_BOT_Z + 3.2  # 7.8 mm
SAMPLES_CUT = int(os.environ.get("HORO_CUT_SAMPLES", "56"))
SAMPLES_STEP = int(os.environ.get("HORO_STEP_SAMPLES", "32"))


def make_cut_mat(name, rgb, roughness=0.52, metallic=0.04):
    """Flat, finely matte section-face shader so cut planes read like a Leica cutaway."""
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*rgb, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.25
    return mat


def make_cut_box(cut_mat, y_max_mm=0.0, name="cut_box"):
    """Giant half-space cutter removing Y < y_max_mm."""
    bpy.ops.mesh.primitive_cube_add(size=1.0)
    box = bpy.context.active_object
    box.name = name
    # Span X=[-160,160], Y=[-180, y_max_mm], Z=[-90, 90]
    w, d, h = 320.0, 180.0, 180.0
    box.scale = (w * S, d * S, h * S)
    box.location = (0.0, (y_max_mm - d / 2.0) * S, 0.0)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    box.data.materials.append(cut_mat)
    box.hide_render = True
    box.hide_viewport = True
    return box


def boolean_cut(obj, cutter, cut_mat, solver="EXACT"):
    """Slice obj cleanly with cutter and stamp cut_mat onto the newly exposed section face."""
    if obj.data.users > 1:
        obj.data = obj.data.copy()
    # Assign matching cut_mat to cutter so Blender stamps distinct section-face color per part!
    if cutter.data.materials:
        cutter.data.materials[0] = cut_mat
    else:
        cutter.data.materials.append(cut_mat)
    if cut_mat.name not in [m.name for m in obj.data.materials if m]:
        obj.data.materials.append(cut_mat)
    # Remove any existing EdgeSplit before boolean so the mesh stays watertight manifold, then re-add after!
    had_edgesplit = None
    for m in list(obj.modifiers):
        if m.type == "EDGE_SPLIT":
            had_edgesplit = m.split_angle
            obj.modifiers.remove(m)
    bpy.context.view_layer.update()
    mod = obj.modifiers.new("Cutaway", "BOOLEAN")
    mod.operation = "DIFFERENCE"
    mod.object = cutter
    mod.solver = solver
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.modifier_apply(modifier=mod.name)
    obj.select_set(False)
    if had_edgesplit is not None:
        es = obj.modifiers.new("EdgeSplit", "EDGE_SPLIT")
        es.split_angle = had_edgesplit
        es.use_edge_angle = True
    return obj


def add_6810_detailed(pal, z_bot_mm, cut_cutter=None, cut_steel=None, cut_rubber=None):
    """Detailed 6810-2RS bearing with inner/outer races, black 2RS seals, and chrome balls."""
    outer = rb.make_tube("brg_outer", 32.5, 30.75, 7.0, pal["chrome"], (0, 0, z_bot_mm), segs=96, bevel_mm=0.25)
    inner = rb.make_tube("brg_inner", 26.75, 25.0, 7.0, pal["chrome"], (0, 0, z_bot_mm), segs=96, bevel_mm=0.25)
    seal_t = rb.make_tube("brg_seal_t", 30.75, 26.75, 0.65, pal["rubber"], (0, 0, z_bot_mm + 6.0), segs=96, bevel_mm=0.05)
    seal_b = rb.make_tube("brg_seal_b", 30.75, 26.75, 0.65, pal["rubber"], (0, 0, z_bot_mm + 0.35), segs=96, bevel_mm=0.05)
    objs = [outer, inner, seal_t, seal_b]

    # 16 chrome bearing balls around R = 28.75 mm (0° & 180° sit dead on the Y=0 cut plane!)
    n_balls = 18
    for i in range(n_balls):
        a = math.radians(i * 360.0 / n_balls)
        if cut_cutter is not None and math.sin(a) < -0.05:
            continue
        bx = 28.75 * math.cos(a) * S
        by = 28.75 * math.sin(a) * S
        bz = (z_bot_mm + 3.5) * S
        bpy.ops.mesh.primitive_uv_sphere_add(segments=28, ring_count=16, radius=1.95 * S, location=(bx, by, bz))
        ball = bpy.context.active_object
        ball.name = f"brg_ball_{i}"
        ball.data.materials.append(pal["chrome"])
        rb.set_smooth_sharp(ball, 45.0)
        objs.append(ball)

    if cut_cutter is not None:
        for o in (outer, inner):
            boolean_cut(o, cut_cutter, cut_steel)
        for o in (seal_t, seal_b):
            boolean_cut(o, cut_cutter, cut_rubber)
    return objs


def add_cut_basket_ref(pal, cut_cutter, cut_steel):
    """Minimal brushed-stainless Breville 54 mm basket shell cut cleanly at Y=0 to show the 2.0 mm floor gap."""
    prof = [
        (31.25, -2.0), (31.25, 0.0), (26.7, 0.0), (26.7, -22.8),
        (25.5, -24.0), (0.0, -24.0), (0.0, -24.9), (26.0, -24.9),
        (27.6, -23.3), (27.6, -2.0), (31.25, -2.0),
    ]
    basket_mat = rb.make_metal_mat("basket_ref", (0.64, 0.67, 0.71), roughness=0.28, metallic=0.92, brushed=True)
    b = rb.make_revolved_profile("basket_ref", prof, basket_mat, (0, 0, 0), segs=96, sharp_deg=38.0)
    boolean_cut(b, cut_cutter, cut_steel)
    return b


def setup_scene_base(res_x=1000, res_y=625, samples=32, world_rgb=(0.91, 0.89, 0.86), strength=0.40):
    scene = rb.reset_scene()
    scene.render.resolution_x = res_x
    scene.render.resolution_y = res_y
    scene.cycles.samples = samples
    pal = rb.make_palette()
    rb.set_world(world_rgb, strength)
    return scene, pal


def add_standard_travertine_lights(target=(0, 0, 10), key_e=2.5, fill_e=1.0, rim_e=1.4):
    rb.add_area_light("key",  (-240, -220, 260), target, key_e,  300, (1.0, 0.96, 0.91))
    rb.add_area_light("fill", ( 280, -160, 190), target, fill_e, 380, (0.93, 0.96, 1.0))
    rb.add_area_light("rim",  (  40,  280, 210), target, rim_e,  260, (1.0, 0.98, 0.94))


# =============================================================================
# 1. REALISTIC BLENDER CYCLES CUTAWAY CROSS-SECTION (Y = 0.00 mm)
# =============================================================================
def render_cutaway():
    scene, pal = setup_scene_base(1600, 960, SAMPLES_CUT, (0.90, 0.91, 0.92), 0.44)
    # Clean architectural light cyclorama floor & backdrop (Apple/Leica technical cutaway feel!)
    rb.add_plane("floor", 1400, -24.9, pal["cyclo"])
    rb.add_back_wall("wall", 380, 160, 1400, 560, pal["cyclo"])

    # Distinct matte-machined section-cut face colors for unmistakable read
    cut_body = make_cut_mat("cut_body", (0.095, 0.105, 0.120), roughness=0.58, metallic=0.04)
    cut_cap = make_cut_mat("cut_cap", (0.140, 0.155, 0.175), roughness=0.54, metallic=0.05)
    cut_planet = make_cut_mat("cut_planet", (0.34, 0.37, 0.41), roughness=0.48, metallic=0.10)
    cut_sun = make_cut_mat("cut_sun", (0.68, 0.22, 0.09), roughness=0.44, metallic=0.08)
    cut_dot = make_cut_mat("cut_dot", (0.76, 0.20, 0.07), roughness=0.40, metallic=0.02)
    cut_steel = make_cut_mat("cut_steel", (0.74, 0.77, 0.81), roughness=0.22, metallic=0.95)
    cut_rubber = make_cut_mat("cut_rubber", (0.045, 0.048, 0.055), roughness=0.72, metallic=0.0)

    cutter = make_cut_box(cut_body, y_max_mm=0.0, name="cut_box")

    # 1. Basket reference shell (cut at Y=0 -> shows exact 2.0 mm needle gap!)
    add_cut_basket_ref(pal, cutter, cut_steel)

    # 2. Monolith body (37T ring + vertical magnet flutes + skirt)
    body = rb.import_cad_stl("01_monolith_body.stl", "body", pal["obsidian"], (0, 0, rb.SKIRT_BOTTOM_Z))
    boolean_cut(body, cutter, cut_body)

    # 3. Monolith cap + integral Ø4.0×7.5 Sun axle (rotated 0° Z so right pilot bore aligns cleanly with Planet 0!)
    cap = rb.import_cad_stl("04_monolith_cap.stl", "cap", pal["obsidian"], (0, 0, rb.CAP_TOP_Z), (180, 0, 0))
    boolean_cut(cap, cutter, cut_cap)
    # Dot placed at +X = 31.0 mm (right on Y = 0 cut plane -> sliced flush!)
    dot = rb.import_cad_stl("04b_monolith_cap_dot.stl", "dot", pal["dot"], (0, 0, rb.CAP_TOP_Z), (180, 0, 0))
    boolean_cut(dot, cutter, cut_dot)

    # 4. Detailed 6810-2RS bearing (cut at Y=0 -> exposes steel balls & rubber 2RS seals!)
    add_6810_detailed(pal, rb.BRG_Z, cut_cutter=cutter, cut_steel=cut_steel, cut_rubber=cut_rubber)

    # 5. 3× Planet 13T gears (Planet 0 @ +X=14.4 is sliced straight through its M3 screw & counterbore!)
    tooth_deg = 360.0 / rb.Z_PLANET
    for k in range(3):
        ca = k * 120.0
        px = rb.ORBIT_R * math.cos(math.radians(ca))
        py = rb.ORBIT_R * math.sin(math.radians(ca))
        rp = (1.0 - rb.Z_RING / rb.Z_PLANET) * ca + rb.PLANET_CLOCK_TEETH[k] * tooth_deg
        if k == 2:
            # Planet 2 (Y < 0) is completely removed by cut plane — skip cleanly!
            continue
        pl = rb.import_cad_stl("02_planet_13t.stl", f"planet_{k}", pal["planet"], (px, py, rb.GEAR_BOT_Z), (0, 0, rp))
        if k == 0:
            boolean_cut(pl, cutter, cut_planet)
        # Keep Planet 0's M3×16 button-head screw sliced cleanly at Y=0 (reveals self-tapped pilot!)
        if k == 0:
            sc = rb.add_m3_button_head("m3_0", pal, (px, py, rb.GEAR_BOT_Z + rb.M3_CBORE_H))
            boolean_cut(sc, cutter, cut_steel)
        else:
            rb.add_m3_button_head(f"m3_{k}", pal, (px, py, rb.GEAR_BOT_Z + rb.M3_CBORE_H))

    # 6. 11T terracotta Sun gear (sliced cleanly through blind Ø4.35 bore, 0.20 tip gap & 0.40 barrier!)
    sun = rb.import_cad_stl("03_sun_11t.stl", "sun", pal["sun"], (0, 0, rb.SUN_BOT_Z + rb.SUN_H_TOTAL), (180, 0, 0))
    boolean_cut(sun, cutter, cut_sun)

    # 7. Visible N52 magnets seated in vertical flutes (ONLY those with Y >= -0.5 mm; slice near Y=0!)
    for i in range(8):
        a = math.radians(rb.MAG_PHASE_DEG + i * 45.0)
        mx = (rb.MAG_BCD / 2.0) * math.cos(a)
        my = (rb.MAG_BCD / 2.0) * math.sin(a)
        if my < -3.5:
            continue
        mg = rb.make_cyl(f"mag_{i}", 3.0, 3.0, pal["chrome"], (mx, my, 0.10), segs=40, bevel_mm=0.14)
        if my < 3.5:
            boolean_cut(mg, cutter, cut_steel)

    # 8. Representative UNCUT stainless WDT needles hanging straight down to Z = -22.0 mm!
    # Planet 0 outer needle (+X = 24.85, Y = 0) + inner needle (+X = 3.95? wait clocked 0° -> 0°/120°/240°!)
    rb.make_cyl("nd_p0_out", 0.20, rb.CUT_NEEDLE_MM, pal["steel"],
                (rb.ORBIT_R + 10.45, 0.0, SOCK_TOP_Z - rb.CUT_NEEDLE_MM), segs=16, bevel_mm=0.0)
    # Planet 1 back needle (in Y > 0 cavity so you see depth behind section!)
    rb.add_needles_for_planet(pal, rb.ORBIT_R * math.cos(math.radians(120)), rb.ORBIT_R * math.sin(math.radians(120)),
                              SOCK_TOP_Z, (1.0 - rb.Z_RING / rb.Z_PLANET) * 120.0 + 3 * tooth_deg, "p1")
    # Center Sun needle (r = +1.00 mm, Y = 0) — terracotta metallic accent or crisp steel!
    rb.make_cyl("nd_sun", 0.21, rb.CUT_NEEDLE_MM, pal["dot"],
                (1.00, 0.0, SOCK_TOP_Z - rb.CUT_NEEDLE_MM), segs=16, bevel_mm=0.0)

    # Studio lighting aimed directly onto the machined front cut face + top rim highlight
    rb.add_area_light("key",  (-160, -280, 140), (0, 0, 8), 2.7, 280, (1.0, 0.98, 0.95))
    rb.add_area_light("fill", ( 220, -240,  70), (0, 0, 8), 1.7, 320, (0.94, 0.97, 1.0))
    rb.add_area_light("rim",  (   0,  180, 220), (0, 0, 16), 1.5, 260, (1.0, 0.99, 0.97))

    # Crisp slightly-elevated orthographic-feeling tele lens (115 mm!) so section reads flat & true-to-scale!
    cam = rb.add_camera(scene, (18, -325, 42), (0, 0, 5.0), lens_mm=105.0, fstop=16.0)
    cam.data.dof.use_dof = False
    scene.render.filepath = os.path.join(OUT_DIR, "hero_cross_section_realistic.jpg")
    bpy.ops.render.render(write_still=True)


# =============================================================================
# 2. SEVEN STEP-BY-STEP REAL-CAD ASSEMBLY IMAGES
# =============================================================================
def render_step1():
    """Step 1 — Clean prints, remove PLA supports, verify tolerances on calibration strip."""
    scene, pal = setup_scene_base(1000, 625, SAMPLES_STEP, (0.91, 0.89, 0.86), 0.42)
    rb.add_plane("trav", 1200, 0.0, pal["travertine"])
    # Note: 07_test_fit_coupon.stl spans local X=[0..150], Y=[0..74]!
    rb.import_cad_stl("07_test_fit_coupon.stl", "coupon", pal["planet"], (-75, -82, 0.0), (0, 0, 0))
    rb.import_cad_stl("01_monolith_body.stl", "body", pal["obsidian"], (-66, 46, 0.0), (0, 0, 12))
    rb.import_cad_stl("06_test_feet_ring.stl", "feet", pal["planet"], (34, 46, 0.0), (0, 0, -10))
    rb.import_cad_stl("02_planet_13t.stl", "p0", pal["planet"], (102, 22, 0.0), (0, 0, 18))
    rb.import_cad_stl("03_sun_11t.stl", "sun", pal["sun"], (102, -16, 0.0), (0, 0, 0))
    add_standard_travertine_lights((4, -6, 12), 2.5, 1.05, 1.4)
    cam = rb.add_camera(scene, (12, -255, 225), (6, -4, 6), lens_mm=40.0, fstop=11.0)
    cam.data.dof.use_dof = False
    scene.render.filepath = os.path.join(OUT_DIR, "step_01_prep.jpg")
    bpy.ops.render.render(write_still=True)


def render_step2():
    """Step 2 — Dry-test 4 alternating N52 magnets & glue up to 8 inside the vertical flutes."""
    scene, pal = setup_scene_base(1000, 625, SAMPLES_STEP, (0.91, 0.89, 0.86), 0.42)
    rb.add_plane("trav", 1200, 0.0, pal["travertine"])
    # Body flipped upside-down (top crown face rests flat at Z=0, bottom skirt at Z=32.9!)
    rb.import_cad_stl("01_monolith_body.stl", "body_inv", pal["obsidian"], (-18, 8, 32.9), (180, 0, 0))
    # 4 alternating magnets hovered just above the empty flutes + 4 extra waiting flat on counter!
    for i in range(8):
        a = math.radians(rb.MAG_PHASE_DEG + i * 45.0)
        mx = -18 + (rb.MAG_BCD / 2.0) * math.cos(a)
        my = 8 + (rb.MAG_BCD / 2.0) * math.sin(a)
        if i % 2 == 0:
            rb.make_cyl(f"mag_in_{i}", 3.0, 3.0, pal["chrome"], (mx, my, 40.0), segs=40, bevel_mm=0.18)
        else:
            row = i // 2
            rb.make_cyl(f"mag_wait_{i}", 3.0, 3.0, pal["chrome"], (46, -12 + row * 12.0, 0.0), segs=40, bevel_mm=0.18)
    add_standard_travertine_lights((-4, 6, 20), 2.5, 1.1, 1.5)
    cam = rb.add_camera(scene, (16, -145, 138), (-4, 6, 20), lens_mm=48.0, fstop=11.0)
    cam.data.dof.use_dof = False
    scene.render.filepath = os.path.join(OUT_DIR, "step_02_magnets.jpg")
    bpy.ops.render.render(write_still=True)


def render_step3():
    """Step 3 — Pre-tap 3 outer pilot bores empty, press 6810-2RS bearing, seat cap hub."""
    scene, pal = setup_scene_base(1000, 625, SAMPLES_STEP, (0.91, 0.89, 0.86), 0.42)
    rb.add_plane("trav", 1200, 0.0, pal["travertine"])
    # Left: body right-side-up with 6810-2RS hovering straight above top seat
    rb.import_cad_stl("01_monolith_body.stl", "body", pal["obsidian"], (-46, 4, 0.0), (0, 0, 10))
    b_objs = add_6810_detailed(pal, 42.0)
    for o in b_objs:
        o.location.x += -46 * S
        o.location.y += 4 * S
    # Right: upside-down cap showing integral Ø4.0 axle + 3× outer pilot bores + 1× M3 pre-tapping!
    rb.import_cad_stl("04_monolith_cap.stl", "cap_inv", pal["obsidian"], (46, 4, 0.0), (0, 0, 0))
    px = 46 + rb.ORBIT_R
    rb.add_m3_button_head("pre_tap_m3", pal, (px, 4.0, 39.0), (180, 0, 0))
    add_standard_travertine_lights((0, 4, 22), 2.5, 1.05, 1.45)
    cam = rb.add_camera(scene, (0, -210, 148), (0, 4, 18), lens_mm=46.0, fstop=11.0)
    cam.data.dof.use_dof = False
    scene.render.filepath = os.path.join(OUT_DIR, "step_03_bearing_cap.jpg")
    bpy.ops.render.render(write_still=True)


def render_step4():
    """Step 4 — Upside-down top-down view showing Sun on integral axle & +0 / +3 / +6 clocked planets."""
    scene, pal = setup_scene_base(1000, 625, SAMPLES_STEP, (0.91, 0.89, 0.86), 0.44)
    rb.add_plane("trav", 1200, 0.0, pal["travertine"])
    # Assembled housing upside down: cap crown flat on table @ Z=0, skirt facing UP @ Z=42.7!
    rb.import_cad_stl("04_monolith_cap.stl", "cap_bot", pal["obsidian"], (0, 0, 0.0), (0, 0, 0))
    add_6810_detailed(pal, 9.8)
    rb.import_cad_stl("01_monolith_body.stl", "body_inv", pal["obsidian"], (0, 0, 42.7), (180, 0, 0))
    # Sun & 3× clocked planets sitting inside chamber (visible right through Ø52.8 bottom opening!)
    # Upside-down mapping: Z_inv = 32.2 - Z_asm
    rb.import_cad_stl("03_sun_11t.stl", "sun", pal["sun"], (0, 0, 32.2 - rb.SUN_BOT_Z - rb.SUN_H_TOTAL), (0, 0, 0))
    tooth_deg = 360.0 / rb.Z_PLANET
    for k in range(3):
        ca = k * 120.0
        px = rb.ORBIT_R * math.cos(math.radians(ca))
        py = rb.ORBIT_R * math.sin(math.radians(ca))
        rp = (1.0 - rb.Z_RING / rb.Z_PLANET) * ca + rb.PLANET_CLOCK_TEETH[k] * tooth_deg
        # Flip planet upside down so its 3× needle funnels face UP toward camera!
        rb.import_cad_stl("02_planet_13t.stl", f"planet_{k}", pal["planet"], (px, py, 32.2 - rb.GEAR_BOT_Z), (180, 0, rp))
        # Subtle short terracotta marker pin in the 1st needle hole of each planet so clocking jumps off the page!
        a = math.radians(rp)
        nx, ny = px + 10.45 * math.cos(a), py + 10.45 * math.sin(a)
        rb.make_cyl(f"clk_dot_{k}", 0.72, 1.4, pal["dot"], (nx, ny, 32.2 - rb.GEAR_BOT_Z - 0.2), segs=20, bevel_mm=0.1)
    add_standard_travertine_lights((0, 0, 28), 2.4, 1.2, 1.3)
    cam = rb.add_camera(scene, (0, -32, 185), (0, 0, 26), lens_mm=58.0, fstop=11.0)
    cam.data.dof.use_dof = False
    scene.render.filepath = os.path.join(OUT_DIR, "step_04_clocking.jpg")
    bpy.ops.render.render(write_still=True)


def render_step5():
    """Step 5 — Install 3× M3×16 button-head screws (2 seated, 3rd hovering above empty counterbore; ZERO center screw!)."""
    scene, pal = setup_scene_base(1000, 625, SAMPLES_STEP, (0.91, 0.89, 0.86), 0.42)
    rb.add_plane("trav", 1200, 0.0, pal["travertine"])
    rb.import_cad_stl("04_monolith_cap.stl", "cap_bot", pal["obsidian"], (0, 0, 0.0), (0, 0, 0))
    add_6810_detailed(pal, 9.8)
    rb.import_cad_stl("01_monolith_body.stl", "body_inv", pal["obsidian"], (0, 0, 42.7), (180, 0, 0))
    rb.import_cad_stl("03_sun_11t.stl", "sun", pal["sun"], (0, 0, 32.2 - rb.SUN_BOT_Z - rb.SUN_H_TOTAL), (0, 0, 0))
    tooth_deg = 360.0 / rb.Z_PLANET
    for k in range(3):
        ca = k * 120.0
        px = rb.ORBIT_R * math.cos(math.radians(ca))
        py = rb.ORBIT_R * math.sin(math.radians(ca))
        rp = (1.0 - rb.Z_RING / rb.Z_PLANET) * ca + rb.PLANET_CLOCK_TEETH[k] * tooth_deg
        rb.import_cad_stl("02_planet_13t.stl", f"planet_{k}", pal["planet"], (px, py, 32.2 - rb.GEAR_BOT_Z), (180, 0, rp))
        z_head = 32.2 - (rb.GEAR_BOT_Z + rb.M3_CBORE_H)
        if k < 2:
            rb.add_m3_button_head(f"m3_{k}", pal, (px, py, z_head), (180, 0, 0))
        else:
            # 3rd screw hovers cleanly above Planet 2's open counterbore!
            rb.add_m3_button_head(f"m3_{k}", pal, (px, py, z_head + 28.0), (180, 0, 0))
    add_standard_travertine_lights((0, 0, 28), 2.5, 1.15, 1.5)
    cam = rb.add_camera(scene, (42, -118, 128), (0, -2, 26), lens_mm=52.0, fstop=11.0)
    cam.data.dof.use_dof = False
    scene.render.filepath = os.path.join(OUT_DIR, "step_05_screws.jpg")
    bpy.ops.render.render(write_still=True)


def render_step6():
    """Step 6 — Press all 10× uniform 29.8 mm WDT needles from underneath (9 planet + 1 Sun @ r=1.00 mm)."""
    scene, pal = setup_scene_base(1000, 625, SAMPLES_STEP, (0.91, 0.89, 0.86), 0.42)
    rb.add_plane("trav", 1200, 0.0, pal["travertine"])
    rb.import_cad_stl("04_monolith_cap.stl", "cap_bot", pal["obsidian"], (-26, 4, 0.0), (0, 0, 0))
    b_objs = add_6810_detailed(pal, 9.8)
    for o in b_objs:
        o.location.x += -26 * S
        o.location.y += 4 * S
    rb.import_cad_stl("01_monolith_body.stl", "body_inv", pal["obsidian"], (-26, 4, 42.7), (180, 0, 0))
    rb.import_cad_stl("03_sun_11t.stl", "sun", pal["sun"], (-26, 4, 32.2 - rb.SUN_BOT_Z - rb.SUN_H_TOTAL), (0, 0, 0))
    tooth_deg = 360.0 / rb.Z_PLANET
    for k in range(3):
        ca = k * 120.0
        px = -26 + rb.ORBIT_R * math.cos(math.radians(ca))
        py = 4 + rb.ORBIT_R * math.sin(math.radians(ca))
        rp = (1.0 - rb.Z_RING / rb.Z_PLANET) * ca + rb.PLANET_CLOCK_TEETH[k] * tooth_deg
        rb.import_cad_stl("02_planet_13t.stl", f"planet_{k}", pal["planet"], (px, py, 32.2 - rb.GEAR_BOT_Z), (180, 0, rp))
        rb.add_m3_button_head(f"m3_{k}", pal, (px, py, 32.2 - (rb.GEAR_BOT_Z + rb.M3_CBORE_H)), (180, 0, 0))
        # Seated needles stick straight UP 22 mm on planets 0 & 1; hover 16 mm higher on planet 2!
        z_bot = (32.2 - SOCK_TOP_Z) + (18.0 if k == 2 else 0.0)
        for idx, (nr, na) in enumerate(rb.PLANET_NEEDLES):
            a = math.radians(na + rp)
            rb.make_cyl(f"p{k}_n{idx}", 0.19, rb.CUT_NEEDLE_MM, pal["steel"],
                        (px + nr * math.cos(a), py + nr * math.sin(a), z_bot), segs=12, bevel_mm=0.0)
    # 10th Sun needle seated cleanly at r = 1.00 mm (terracotta accent tint optional -> bright steel!)
    rb.make_cyl("sun_n0", 0.21, rb.CUT_NEEDLE_MM, pal["dot"],
                (-26 + 1.00, 4.0, 32.2 - SOCK_TOP_Z), segs=12, bevel_mm=0.0)
    # Brushed steel dish right beside holding remaining spare feel
    rb.add_steel_dish(pal, (58, 12, 0.0))
    for i in range(3):
        off = (i - 1.0) * 3.0
        rb.make_cyl(f"dish_n_{i}", 0.18, rb.CUT_NEEDLE_MM, pal["steel"],
                    (58 + off, 12 - 14.5, 2.2), rot_deg=(-88, 0, 8), segs=12, bevel_mm=0.0)
    add_standard_travertine_lights((0, 4, 28), 2.5, 1.15, 1.6)
    cam = rb.add_camera(scene, (22, -162, 134), (-2, 4, 30), lens_mm=48.0, fstop=11.0)
    cam.data.dof.use_dof = False
    scene.render.filepath = os.path.join(OUT_DIR, "step_06_needles.jpg")
    bpy.ops.render.render(write_still=True)


def render_step7():
    """Step 7 — Finished Horology WDT seated in its matching dock beside the Breville 54 mm portafilter."""
    scene, pal = setup_scene_base(1000, 625, SAMPLES_STEP, (0.91, 0.89, 0.86), 0.40)
    rb.add_plane("trav", 1400, 0.0, pal["travertine"])
    rb.add_back_wall("wall", 380, 160, 1400, 560, pal["plaster"])
    # Left: realistic Breville 54 mm portafilter resting flat on counter (rim @ Z = +47.5 mm)
    pf_objs = rb.add_breville_54mm_pf(pal, z_rim_mm=47.5)
    bpy.context.view_layer.update()
    m_rot = Euler((0.0, 0.0, math.radians(-22.0)), "XYZ").to_matrix().to_4x4()
    m_tx = Vector((-44.0 * S, -10.0 * S, 0.0))
    for obj in pf_objs:
        obj.matrix_world = m_rot @ obj.matrix_world
        obj.location += m_tx
    # Right: full docked Horology WDT column (61.7 mm tall!)
    dx, dy = 68.0, 22.0
    rb.import_cad_stl("05_monolith_dock.stl", "dock", pal["dock"], (dx, dy, 0.0))
    body_z0 = 19.0
    cap_top = body_z0 + abs(rb.SKIRT_BOTTOM_Z) + rb.CAP_TOP_Z
    rb.import_cad_stl("01_monolith_body.stl", "body", pal["obsidian"], (dx, dy, body_z0))
    rb.import_cad_stl("04_monolith_cap.stl", "cap", pal["obsidian"], (dx, dy, cap_top), (180, 0, -45))
    rb.import_cad_stl("04b_monolith_cap_dot.stl", "dot", pal["dot"], (dx, dy, cap_top), (180, 0, -45))
    b_objs = add_6810_detailed(pal, body_z0 + abs(rb.SKIRT_BOTTOM_Z) + rb.BRG_Z)
    for o in b_objs:
        o.location.x += dx * S
        o.location.y += dy * S
    add_standard_travertine_lights((-20, 0, 28), 2.8, 1.1, 1.6)
    cam = rb.add_camera(scene, (62, -335, 130), (-18, 0, 24), lens_mm=52.0, fstop=9.5)
    scene.render.filepath = os.path.join(OUT_DIR, "step_07_final.jpg")
    bpy.ops.render.render(write_still=True)


def main():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["all"]
    jobs = {
        "cutaway": render_cutaway,
        "step1": render_step1,
        "step2": render_step2,
        "step3": render_step3,
        "step4": render_step4,
        "step5": render_step5,
        "step6": render_step6,
        "step7": render_step7,
    }
    if "all" in args:
        selected = list(jobs.keys())
    elif "steps" in args:
        selected = [f"step{i}" for i in range(1, 8)]
    else:
        selected = [a for a in args if a in jobs]
    for name in selected:
        print(f"\n=== RENDERING {name} ===")
        jobs[name]()
        print(f"DONE: {name}")


if __name__ == "__main__":
    main()
