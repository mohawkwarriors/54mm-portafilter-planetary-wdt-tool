"""Headless Blender 4.0 Cycles studio renderer for HOROLOGY 54 mm Planetary WDT.

Renders ALL 5 README product images directly from the REAL exported B-Rep CAD files
(parts/*.stl) plus dimension-accurate OTS hardware (6810-2RS, 3x M3x16 ISO 7380-1,
8x Ø6x3 N52 magnets, 10x 0.35x29.8 mm needles) — zero AI imagery.

Usage:
    blender --background --python scripts/render_blender.py -- [all|hero1|hero2|hero3|exploded|assembly]
"""

import math
import os
import sys
import bpy
import bmesh
from mathutils import Vector, Euler

# --- Paths & Scale (1 mm = 0.001 m for true physical camera optics!) ---------
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS_DIR = os.path.join(ROOT, "parts")
OUT_DIR = os.path.join(ROOT, "docs", "images")
os.makedirs(OUT_DIR, exist_ok=True)
S = 0.001  # mm -> meters

# --- CAD Constants (matches cad/params.py exactly!) --------------------------
SKIRT_BOTTOM_Z   = -10.5
SHELF_TOP_Z      = 4.0
RING_CHAMB_H     = 4.8
RING_GEAR_H      = 6.6
MAIN_BRG_H       = 7.0
CAP_SHADOW_GAP   = 0.8
CAP_HEAD_H       = 9.0
CAP_HUB_BOT_Z    = 15.9
GEAR_BOT_Z       = 4.6
M3_CBORE_H       = 2.0
M3_HEAD_H        = 1.65
M3_SCREW_LEN     = 16.0
ORBIT_R          = 14.40
Z_RING           = 37
Z_PLANET         = 13
FLANGE_H         = 4.2
GEAR_H           = 6.0
SUN_CRADLE_GAP   = 0.15
SUN_BOT_Z        = GEAR_BOT_Z                            #  4.60
SUN_BOSS_H       = FLANGE_H + SUN_CRADLE_GAP             #  4.35
SUN_H_TOTAL      = SUN_BOSS_H + GEAR_H                   # 10.35
CAP_H_TOTAL      = CAP_HEAD_H + CAP_SHADOW_GAP + 6.5     # 16.30
CAP_TOP_Z        = SHELF_TOP_Z + RING_CHAMB_H + RING_GEAR_H + MAIN_BRG_H + CAP_SHADOW_GAP + CAP_HEAD_H  # 32.2
BRG_Z            = SHELF_TOP_Z + RING_CHAMB_H + RING_GEAR_H  # 15.4
MAG_BCD          = 60.9
MAG_PHASE_DEG    = 4.0
CUT_NEEDLE_MM    = 29.8
NEEDLE_DROP      = 22.0
PLANET_NEEDLES   = [(10.45, i * 120.0) for i in range(3)]
SUN_NEEDLES      = [(1.00, 0.0)]
PLANET_CLOCK_TEETH = (0, 3, 6)  # +0 / +3 / +6 teeth CCW (360/13 deg per tooth)

# Allow passing scene selector after "--"
argv = sys.argv
targets = argv[argv.index("--") + 1:] if "--" in argv else ["all"]
if "all" in targets:
    targets = ["hero1", "hero2", "hero3", "exploded", "assembly"]

SAMPLES = int(os.environ.get("HORO_SAMPLES", "64"))
USE_FAST = os.environ.get("HORO_FAST", "0") == "1"


# =============================================================================
# Scene & Cycles Setup
# =============================================================================
def reset_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 24 if USE_FAST else SAMPLES
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.015
    scene.cycles.adaptive_min_samples = 16
    scene.cycles.max_bounces = 6
    scene.cycles.diffuse_bounces = 3
    scene.cycles.glossy_bounces = 3
    scene.cycles.transmission_bounces = 2
    scene.cycles.transparent_max_bounces = 2
    scene.cycles.sample_clamp_direct = 10.0
    scene.cycles.sample_clamp_indirect = 4.0
    # Denoising (use OpenImageDenoise if compiled into this Blender build)
    try:
        scene.cycles.use_denoising = True
        scene.cycles.denoising_input_passes = "RGB_ALBEDO_NORMAL"
        scene.cycles.denoiser = "OPENIMAGEDENOISE"
    except Exception:
        scene.cycles.use_denoising = False

    # Color management: AgX (Blender 4.0 filmic studio look!)
    try:
        scene.view_settings.view_transform = "AgX"
        scene.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        scene.view_settings.view_transform = "Filmic"
        scene.view_settings.look = "Medium High Contrast"
    scene.view_settings.exposure = -0.35
    scene.render.image_settings.file_format = "JPEG"
    scene.render.image_settings.quality = 94
    return scene


# =============================================================================
# Procedural PBR Materials
# =============================================================================
def make_petg_mat(name, base_rgb, roughness=0.44, metallic=0.04, layer_strength=0.018):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (*base_rgb, 1.0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.36

    tex_coord = nt.nodes.new("ShaderNodeTexCoord")
    # Fine matte powder micro-grain
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 2600.0
    noise.inputs["Detail"].default_value = 8.0
    noise.inputs["Roughness"].default_value = 0.65
    nt.links.new(tex_coord.outputs["Object"], noise.inputs["Vector"])

    # Subtle authentic 0.16 mm horizontal FDM layer lines along Z
    wave = nt.nodes.new("ShaderNodeTexWave")
    wave.wave_type = "BANDS"
    wave.bands_direction = "Z"
    wave.inputs["Scale"].default_value = 1100.0
    wave.inputs["Distortion"].default_value = 0.4
    nt.links.new(tex_coord.outputs["Object"], wave.inputs["Vector"])

    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "FLOAT"
    mix.inputs["Factor"].default_value = 0.45
    nt.links.new(noise.outputs["Fac"], mix.inputs["A"])
    nt.links.new(wave.outputs["Fac"], mix.inputs["B"])

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = layer_strength
    bump.inputs["Distance"].default_value = 0.00015
    nt.links.new(mix.outputs["Result"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    # Slight roughness modulation for tactile matte PETG feel
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["To Min"].default_value = max(0.18, roughness - 0.06)
    mr.inputs["To Max"].default_value = min(0.85, roughness + 0.06)
    nt.links.new(noise.outputs["Fac"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], bsdf.inputs["Roughness"])

    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def make_metal_mat(name, rgb, roughness=0.18, metallic=1.0, brushed=True):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Base Color"].default_value = (*rgb, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if brushed:
        tc = nt.nodes.new("ShaderNodeTexCoord")
        mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (120.0, 120.0, 1200.0)
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = 18.0
        n.inputs["Detail"].default_value = 6.0
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.inputs["To Min"].default_value = max(0.06, roughness - 0.05)
        mr.inputs["To Max"].default_value = min(0.45, roughness + 0.08)
        nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
        nt.links.new(mp.outputs["Vector"], n.inputs["Vector"])
        nt.links.new(n.outputs["Fac"], mr.inputs["Value"])
        nt.links.new(mr.outputs["Result"], bsdf.inputs["Roughness"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def make_stone_mat(name, c1, c2, scale=18.0, rough_min=0.48, rough_max=0.72, stretch=(1.0, 2.2, 1.0)):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = stretch
    n1 = nt.nodes.new("ShaderNodeTexNoise")
    n1.inputs["Scale"].default_value = scale
    n1.inputs["Detail"].default_value = 10.0
    n1.inputs["Roughness"].default_value = 0.62
    n1.inputs["Distortion"].default_value = 0.6
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.28
    ramp.color_ramp.elements[0].color = (*c1, 1.0)
    ramp.color_ramp.elements[1].position = 0.74
    ramp.color_ramp.elements[1].color = (*c2, 1.0)
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["To Min"].default_value = rough_min
    mr.inputs["To Max"].default_value = rough_max
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.055
    bump.inputs["Distance"].default_value = 0.0006
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], n1.inputs["Vector"])
    nt.links.new(n1.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(n1.outputs["Fac"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], bsdf.inputs["Roughness"])
    nt.links.new(n1.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def make_walnut_mat(name="walnut"):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.6, 12.0, 4.0)
    w = nt.nodes.new("ShaderNodeTexWave")
    w.wave_type = "BANDS"
    w.bands_direction = "X"
    w.inputs["Scale"].default_value = 6.5
    w.inputs["Distortion"].default_value = 4.2
    w.inputs["Detail"].default_value = 6.0
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.18
    ramp.color_ramp.elements[0].color = (0.048, 0.025, 0.012, 1.0)
    ramp.color_ramp.elements[1].position = 0.85
    ramp.color_ramp.elements[1].color = (0.145, 0.082, 0.040, 1.0)
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["To Min"].default_value = 0.32
    mr.inputs["To Max"].default_value = 0.50
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.04
    bump.inputs["Distance"].default_value = 0.0004
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], w.inputs["Vector"])
    nt.links.new(w.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(w.outputs["Fac"], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], bsdf.inputs["Roughness"])
    nt.links.new(w.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def make_palette():
    return {
        "obsidian":   make_petg_mat("obsidian", (0.015, 0.017, 0.020), roughness=0.44, metallic=0.04, layer_strength=0.020),
        "dock":       make_petg_mat("dock",     (0.013, 0.015, 0.018), roughness=0.46, metallic=0.04, layer_strength=0.020),
        "planet":     make_petg_mat("planet",   (0.18,  0.20,  0.23),  roughness=0.40, metallic=0.14, layer_strength=0.016),
        "sun":        make_petg_mat("sun",      (0.42,  0.092, 0.032), roughness=0.36, metallic=0.12, layer_strength=0.016),
        "dot":        make_petg_mat("dot",      (0.50,  0.088, 0.028), roughness=0.32, metallic=0.03, layer_strength=0.008),
        "rubber":     make_petg_mat("rubber",   (0.012, 0.013, 0.015), roughness=0.58, metallic=0.00, layer_strength=0.002),
        "steel":      make_metal_mat("steel",   (0.68,  0.71,  0.74),  roughness=0.20, metallic=1.0, brushed=True),
        "chrome":     make_metal_mat("chrome",  (0.84,  0.86,  0.89),  roughness=0.09, metallic=1.0, brushed=False),
        "pf_handle":  make_petg_mat("pf_hdl",   (0.014, 0.014, 0.016), roughness=0.24, metallic=0.02, layer_strength=0.0),
        "travertine": make_stone_mat("trav",    (0.56, 0.49, 0.39), (0.72, 0.65, 0.54), scale=26.0, rough_min=0.48, rough_max=0.68),
        "concrete":   make_stone_mat("conc",    (0.48, 0.50, 0.51), (0.60, 0.62, 0.63), scale=38.0, rough_min=0.56, rough_max=0.76, stretch=(1,1,1)),
        "walnut":     make_walnut_mat("walnut"),
        "plaster":    make_stone_mat("plaster", (0.76, 0.74, 0.70), (0.83, 0.81, 0.78), scale=12.0, rough_min=0.78, rough_max=0.92, stretch=(1,1,1)),
        "cyclo":      make_petg_mat("cyclo",    (0.88, 0.89, 0.90), roughness=0.88, metallic=0.0, layer_strength=0.0),
    }


# =============================================================================
# Mesh Helpers — Real STL Import + Edge-Split Smooth Shading
# =============================================================================
def set_smooth_sharp(obj, angle_deg=34.0):
    mesh = obj.data
    mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
    mod = obj.modifiers.new("EdgeSplit", "EDGE_SPLIT")
    mod.split_angle = math.radians(angle_deg)
    mod.use_edge_angle = True
    mesh.update()


def import_cad_stl(filename, name, mat, loc_mm=(0, 0, 0), rot_deg=(0, 0, 0)):
    path = os.path.join(PARTS_DIR, filename)
    before = set(bpy.data.objects)
    if hasattr(bpy.ops.wm, "stl_import"):
        bpy.ops.wm.stl_import(filepath=path, global_scale=S)
    else:
        bpy.ops.import_mesh.stl(filepath=path, global_scale=S)
    created = list(set(bpy.data.objects) - before)
    obj = created[0]
    obj.name = name
    obj.rotation_euler = Euler([math.radians(a) for a in rot_deg], "XYZ")
    obj.location = Vector((loc_mm[0] * S, loc_mm[1] * S, loc_mm[2] * S))
    obj.data.materials.clear()
    obj.data.materials.append(mat)
    set_smooth_sharp(obj, 34.0)
    return obj


def make_tube(name, r_out_mm, r_in_mm, h_mm, mat, loc_mm=(0, 0, 0), segs=96, bevel_mm=0.2):
    bm = bmesh.new()
    ro, ri, hh = r_out_mm * S, r_in_mm * S, h_mm * S
    # Revolve crisp rectangular profile around Z
    prof = [(ri, 0), (ro, 0), (ro, hh), (ri, hh)]
    verts = [bm.verts.new((r, 0, z)) for (r, z) in prof]
    edges = [bm.edges.new((verts[i], verts[(i + 1) % len(verts)])) for i in range(len(verts))]
    bmesh.ops.spin(bm, geom=verts + edges, cent=(0, 0, 0), axis=(0, 0, 1), angle=2 * math.pi, steps=segs, use_merge=True)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = Vector((loc_mm[0] * S, loc_mm[1] * S, loc_mm[2] * S))
    obj.data.materials.append(mat)
    set_smooth_sharp(obj, 34.0)
    if bevel_mm > 0:
        b = obj.modifiers.new("Bevel", "BEVEL")
        b.width = bevel_mm * S
        b.segments = 2
        b.limit_method = "ANGLE"
    return obj


def make_cyl(name, r_mm, h_mm, mat, loc_mm=(0, 0, 0), rot_deg=(0, 0, 0), segs=48, bevel_mm=0.15):
    bpy.ops.mesh.primitive_cylinder_add(vertices=segs, radius=r_mm * S, depth=h_mm * S, location=(0, 0, h_mm * 0.5 * S))
    obj = bpy.context.active_object
    obj.name = name
    bpy.ops.object.transform_apply(location=True)
    obj.rotation_euler = Euler([math.radians(a) for a in rot_deg], "XYZ")
    obj.location = Vector((loc_mm[0] * S, loc_mm[1] * S, loc_mm[2] * S))
    obj.data.materials.append(mat)
    set_smooth_sharp(obj, 34.0)
    if bevel_mm > 0:
        b = obj.modifiers.new("Bevel", "BEVEL")
        b.width = bevel_mm * S
        b.segments = 2
        b.limit_method = "ANGLE"
    return obj


# --- Dimension-Accurate OTS Hardware Builders --------------------------------
def add_6810_2rs(pal, z_mm, prefix="brg"):
    objs = []
    objs.append(make_tube(f"{prefix}_outer", 32.5, 30.75, 7.0, pal["chrome"], (0, 0, z_mm), segs=96, bevel_mm=0.35))
    objs.append(make_tube(f"{prefix}_inner", 26.75, 25.0, 7.0, pal["chrome"], (0, 0, z_mm), segs=96, bevel_mm=0.35))
    objs.append(make_tube(f"{prefix}_seal",  30.78, 26.72, 6.3, pal["rubber"], (0, 0, z_mm + 0.35), segs=96, bevel_mm=0.1))
    return objs


def add_m3_button_head(name, pal, loc_mm, rot_deg=(0, 0, 0)):
    """True ISO 7380 M3×16 mm SS button-head screw (local Z=0 is under-head face)."""
    bm = bmesh.new()
    # Shaft Z = 0..16, Head dome Z = -1.65..0 (Ø5.7 mm)
    r_sh = 1.50 * S
    r_hd = 2.85 * S
    prof = [
        (0.0, 16.0 * S),
        (1.25 * S, 16.0 * S),
        (r_sh, 15.6 * S),
        (r_sh, 0.0),
        (r_hd, 0.0),
        (r_hd, -0.35 * S),
        (2.62 * S, -0.95 * S),
        (2.05 * S, -1.42 * S),
        (1.30 * S, -1.65 * S),
        (0.0, -1.65 * S),
    ]
    verts = [bm.verts.new((r, 0, z)) for (r, z) in prof]
    edges = [bm.edges.new((verts[i], verts[i + 1])) for i in range(len(verts) - 1)]
    bmesh.ops.spin(bm, geom=verts + edges, cent=(0, 0, 0), axis=(0, 0, 1), angle=2 * math.pi, steps=40, use_merge=True)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.rotation_euler = Euler([math.radians(a) for a in rot_deg], "XYZ")
    obj.location = Vector((loc_mm[0] * S, loc_mm[1] * S, loc_mm[2] * S))
    obj.data.materials.append(pal["chrome"])
    set_smooth_sharp(obj, 34.0)
    return obj



def add_magnets_ring(pal, z_mm):
    objs = []
    for i in range(8):
        a = math.radians(MAG_PHASE_DEG + i * 45.0)
        objs.append(make_cyl(f"mag_{i}", 3.0, 3.0, pal["chrome"],
                             ((MAG_BCD / 2) * math.cos(a), (MAG_BCD / 2) * math.sin(a), z_mm), segs=40, bevel_mm=0.18))
    return objs


def add_needles_for_planet(pal, cx_mm, cy_mm, z_top_mm, rot_z_deg, prefix):
    objs = []
    rz = math.radians(rot_z_deg)
    for idx, (nr, na) in enumerate(PLANET_NEEDLES):
        a = math.radians(na) + rz
        nx = cx_mm + nr * math.cos(a)
        ny = cy_mm + nr * math.sin(a)
        objs.append(make_cyl(f"{prefix}_n{idx}", 0.175, CUT_NEEDLE_MM, pal["steel"],
                             (nx, ny, z_top_mm - CUT_NEEDLE_MM), segs=12, bevel_mm=0.0))
    return objs


def add_needles_for_sun(pal, z_top_mm):
    objs = []
    for idx, (sr, sa) in enumerate(SUN_NEEDLES):
        a = math.radians(sa)
        objs.append(make_cyl(f"sun_n{idx}", 0.175, CUT_NEEDLE_MM, pal["steel"],
                             (sr * math.cos(a), sr * math.sin(a), z_top_mm - CUT_NEEDLE_MM), segs=12, bevel_mm=0.0))
    return objs


def make_revolved_profile(name, prof_mm, mat, loc_mm=(0, 0, 0), rot_deg=(0, 0, 0), segs=72, sharp_deg=42.0):
    """Build a smooth revolved mesh from (r, z) mm profile points."""
    bm = bmesh.new()
    verts = [bm.verts.new((r * S, 0.0, z * S)) for (r, z) in prof_mm]
    edges = [bm.edges.new((verts[i], verts[i + 1])) for i in range(len(verts) - 1)]
    bmesh.ops.spin(bm, geom=verts + edges, cent=(0, 0, 0), axis=(0, 0, 1),
                   angle=2 * math.pi, steps=segs, use_merge=True)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.rotation_euler = Euler([math.radians(a) for a in rot_deg], "XYZ")
    obj.location = Vector((loc_mm[0] * S, loc_mm[1] * S, loc_mm[2] * S))
    obj.data.materials.append(mat)
    set_smooth_sharp(obj, sharp_deg)
    return obj


def make_swept_hollow_spout(name, path_pts_mm, outer_r_mm, wall_mm, mat, segs=28):
    """Sweep a smooth curved hollow stainless espresso spout along a 3D centerline."""
    pts = [Vector((p[0] * S, p[1] * S, p[2] * S)) for p in path_pts_mm]
    n_pts = len(pts)
    frames = []
    for i in range(n_pts):
        if i == 0:
            t = (pts[1] - pts[0]).normalized()
        elif i == n_pts - 1:
            t = (pts[-1] - pts[-2]).normalized()
        else:
            t = (pts[i + 1] - pts[i - 1]).normalized()
        ref = Vector((1, 0, 0)) if abs(t.x) < 0.9 else Vector((0, 1, 0))
        b = t.cross(ref).normalized()
        n = b.cross(t).normalized()
        frames.append((pts[i], t, n, b))

    bm = bmesh.new()
    outer_rings, inner_rings = [], []
    for i, (c, t, n, b) in enumerate(frames):
        # Slightly flare root and add subtle rounded rolled lip at outlet tip
        u = i / (n_pts - 1)
        ro = outer_r_mm[i] * S
        ri = max(0.8 * S, (outer_r_mm[i] - wall_mm) * S)
        ro_ring, ri_ring = [], []
        for s in range(segs):
            ang = 2 * math.pi * s / segs
            d = n * math.cos(ang) + b * math.sin(ang)
            ro_ring.append(bm.verts.new(c + d * ro))
            ri_ring.append(bm.verts.new(c + d * ri))
        outer_rings.append(ro_ring)
        inner_rings.append(ri_ring)

    for i in range(n_pts - 1):
        for s in range(segs):
            sn = (s + 1) % segs
            bm.faces.new((outer_rings[i][s], outer_rings[i][sn], outer_rings[i + 1][sn], outer_rings[i + 1][s]))
            bm.faces.new((inner_rings[i + 1][s], inner_rings[i + 1][sn], inner_rings[i][sn], inner_rings[i][s]))
    # Cap root & outlet annular rim
    for s in range(segs):
        sn = (s + 1) % segs
        bm.faces.new((outer_rings[0][sn], outer_rings[0][s], inner_rings[0][s], inner_rings[0][sn]))
        bm.faces.new((outer_rings[-1][s], outer_rings[-1][sn], inner_rings[-1][sn], inner_rings[-1][s]))

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(mat)
    set_smooth_sharp(obj, 48.0)
    return obj


def add_breville_54mm_pf(pal, z_rim_mm=0.0):
    """Dimension-faithful Breville Barista Express (BES870XL) 54 mm portafilter (no fake logos).

    Sits naturally with BOTH curved twin spout tips AND ergonomic handle pommel resting on Z = -47.5 mm.
    """
    objs = []
    # Rich reflective cast-stainless & satin black phenolic polymer materials (no flat grey look)
    pf_chrome = make_metal_mat("pf_chrome", (0.80, 0.82, 0.85), roughness=0.11, metallic=1.0, brushed=False)
    pf_brushed = make_metal_mat("pf_brushed", (0.72, 0.74, 0.77), roughness=0.22, metallic=1.0, brushed=True)
    pf_grip = make_petg_mat("pf_grip", (0.011, 0.011, 0.013), roughness=0.30, metallic=0.02, layer_strength=0.0)
    bsdf_grip = pf_grip.node_tree.nodes.get("Principled BSDF")
    if bsdf_grip and "Coat Weight" in bsdf_grip.inputs:
        bsdf_grip.inputs["Coat Weight"].default_value = 0.14
        bsdf_grip.inputs["Coat Roughness"].default_value = 0.28

    # 1. Rolled basket rim flange (Ø62.5 mm OD, Z = -2.2..0.0)
    objs.append(make_tube("pf_rim", 31.25, 26.7, 2.2, pf_chrome, (0, 0, z_rim_mm - 2.2), segs=96, bevel_mm=0.35))

    # 2. Cast stainless head bowl (real curved underside tapering cleanly to spout boss!)
    bowl_prof = [
        (31.8, -2.0), (32.0, -3.5), (32.0, -10.5), (31.8, -14.0),
        (31.2, -17.8), (30.0, -21.2), (28.1, -24.4), (25.2, -27.2),
        (21.4, -29.3), (16.5, -30.5), (12.0, -30.8), (10.5, -31.8),
        (9.2, -33.2), (0.0, -33.2),
    ]
    objs.append(make_revolved_profile("pf_head", bowl_prof, pf_chrome, (0, 0, z_rim_mm), segs=96, sharp_deg=44.0))

    # 3. Three 120° locking ears (Z = -10.5..-4.5 mm, nested inside WDT skirt cutouts)
    for i, ea in enumerate((90.0, 210.0, 330.0)):
        bpy.ops.mesh.primitive_cube_add(size=1.0)
        ear = bpy.context.active_object
        ear.name = f"pf_ear_{i}"
        ear.scale = (21.5 * S, 5.4 * S, 5.2 * S)
        a = math.radians(ea)
        ear.location = (33.0 * math.cos(a) * S, 33.0 * math.sin(a) * S, (z_rim_mm - 7.5) * S)
        ear.rotation_euler = (0, 0, a + math.pi / 2)
        bpy.ops.object.transform_apply(scale=True)
        b = ear.modifiers.new("Bevel", "BEVEL")
        b.width = 0.85 * S
        b.segments = 3
        ear.data.materials.append(pf_brushed)
        set_smooth_sharp(ear, 36.0)
        objs.append(ear)

    # 4. Sculpted threaded center spout hub (T-junction dome from Z = -32.0 to -39.5)
    hub_prof = [
        (0.0, -32.0), (11.2, -32.0), (10.4, -33.2), (9.0, -34.2),
        (8.6, -36.5), (8.2, -38.4), (7.0, -39.6), (4.6, -40.2), (0.0, -40.2),
    ]
    objs.append(make_revolved_profile("pf_spout_hub", hub_prof, pf_chrome, (0, 0, z_rim_mm), segs=64, sharp_deg=44.0))
    # Subtle matte-black inner flow ring inside hub seam (looks machined)
    objs.append(make_tube("pf_spout_gasket", 10.6, 8.8, 0.7, pf_grip, (0, 0, z_rim_mm - 32.5), segs=64, bevel_mm=0.1))

    # 5. Curved hollow twin spouts sweeping smoothly out to ±Y (perpendicular to handle, resting at Z = -47.5 mm!)
    for side in (-1.0, 1.0):
        path = []
        radii = []
        n_seg = 18
        for i in range(n_seg):
            u = i / (n_seg - 1)
            # Smooth cubic curve: exits horizontally from hub @ Z=-36.4, bends gently downward to vertical @ Y=±16.5, Z=-47.5!
            p0 = Vector((0.0, side * 3.5, z_rim_mm - 36.4))
            p1 = Vector((0.0, side * 12.2, z_rim_mm - 36.4))
            p2 = Vector((0.0, side * 16.4, z_rim_mm - 39.2))
            p3 = Vector((0.0, side * 16.5, z_rim_mm - 47.5))
            p = ((1-u)**3)*p0 + 3*((1-u)**2)*u*p1 + 3*(1-u)*(u**2)*p2 + (u**3)*p3
            path.append((p.x, p.y, p.z))
            # Slightly thicker cast root tapering to crisp 4.3 mm OD stainless spout tip
            r = 5.4 * (1 - u)**2 + 4.5 * 2 * (1 - u) * u + 4.25 * (u**2)
            radii.append(r)
        objs.append(make_swept_hollow_spout(f"pf_spout_{'L' if side < 0 else 'R'}", path, radii, 0.95, pf_chrome, segs=32))

    # 6. Contoured ergonomic handle pointing toward -X, angled 5.2° down so pommel kisses Z = -47.5 mm counter!
    # Local +Z of revolved profile maps along (-cos θ, 0, -sin θ) via rot_deg = (0, -95.2, 0)!
    # Origin at bowl entry (-28.5, 0, -18.5): at s = 128 mm (peak R=16.35), cos(-95.67°)=-0.0988
    # => z_center = -31.15 mm => z_bottom = -47.50 mm EXACTLY flush with twin spout tips!
    pivot = (-28.5, 0.0, z_rim_mm - 18.5)
    tilt_rot = (0.0, -95.67, 0.0)

    # 6a. Flared chrome shank & stepped bolster collar (s = 0..29 mm)
    bolster_prof = [
        (0.0, 0.0), (13.8, 0.0), (13.2, 2.5), (10.6, 5.2), (10.1, 13.0),
        (10.8, 17.5), (12.2, 22.0), (12.8, 25.5), (13.0, 27.6), (12.6, 28.4),
        (12.2, 28.4), (12.2, 29.0), (0.0, 29.0),
    ]
    objs.append(make_revolved_profile("pf_bolster", bolster_prof, pf_chrome, pivot, tilt_rot, segs=72, sharp_deg=44.0))

    # 6b. Sculpted ergonomic black phenolic grip (smooth waist → palm swell → domed pommel, s = 28.2..149 mm)
    grip_pts = [
        (0.0, 28.2), (12.4, 28.2), (12.9, 29.4), (12.6, 36.0),
        (12.3, 45.0), (12.6, 56.0), (13.3, 68.0), (14.2, 82.0),
        (15.2, 98.0), (16.0, 114.0), (16.35, 128.0), (16.2, 136.0),
        (15.6, 141.5), (14.3, 145.6), (12.4, 148.0), (10.8, 148.6), (0.0, 148.6),
    ]
    objs.append(make_revolved_profile("pf_handle", grip_pts, pf_grip, pivot, tilt_rot, segs=80, sharp_deg=48.0))

    # 6c. Minimal flush brushed-chrome end cap medallion (NO fake logos)
    cap_prof = [
        (0.0, 148.2), (10.9, 148.2), (11.2, 148.8), (10.4, 149.8),
        (7.5, 150.6), (3.8, 151.0), (0.0, 151.1),
    ]
    objs.append(make_revolved_profile("pf_endcap", cap_prof, pf_brushed, pivot, tilt_rot, segs=64, sharp_deg=42.0))
    return objs


def add_steel_dish(pal, loc_mm):
    """Minimal brushed stainless magnetic parts tray."""
    bm = bmesh.new()
    prof = [
        (0.0, 0.0), (21.5, 0.0), (25.0, 2.2), (27.5, 9.5), (27.5, 10.5),
        (26.2, 10.5), (24.0, 3.0), (21.0, 1.3), (0.0, 1.3)
    ]
    verts = [bm.verts.new((r * S, 0, z * S)) for (r, z) in prof]
    edges = [bm.edges.new((verts[i], verts[i + 1])) for i in range(len(verts) - 1)]
    bmesh.ops.spin(bm, geom=verts + edges, cent=(0, 0, 0), axis=(0, 0, 1), angle=2 * math.pi, steps=72, use_merge=True)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new("parts_dish")
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new("parts_dish", mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = Vector((loc_mm[0] * S, loc_mm[1] * S, loc_mm[2] * S))
    obj.data.materials.append(pal["steel"])
    set_smooth_sharp(obj, 34.0)
    return obj


# =============================================================================
# Camera & Lighting Helpers
# =============================================================================
def add_camera(scene, loc_mm, target_mm, lens_mm=85.0, fstop=5.6):
    bpy.ops.object.camera_add(location=Vector((loc_mm[0] * S, loc_mm[1] * S, loc_mm[2] * S)))
    cam = bpy.context.active_object
    direction = Vector((target_mm[0] * S, target_mm[1] * S, target_mm[2] * S)) - cam.location
    cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = lens_mm
    cam.data.clip_start = 0.001
    cam.data.clip_end = 10.0
    cam.data.dof.use_dof = True
    cam.data.dof.focus_distance = direction.length
    cam.data.dof.aperture_fstop = fstop
    scene.camera = cam
    return cam


def add_area_light(name, loc_mm, target_mm, energy, size_mm, color=(1.0, 1.0, 1.0)):
    bpy.ops.object.light_add(type="AREA", location=Vector((loc_mm[0] * S, loc_mm[1] * S, loc_mm[2] * S)))
    lt = bpy.context.active_object
    lt.name = name
    lt.data.energy = energy
    lt.data.size = size_mm * S
    lt.data.color = color
    d = Vector((target_mm[0] * S, target_mm[1] * S, target_mm[2] * S)) - lt.location
    lt.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    return lt


def set_world(rgb=(0.90, 0.90, 0.91), strength=0.45):
    w = bpy.data.worlds.new("StudioWorld")
    bpy.context.scene.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (*rgb, 1.0)
    bg.inputs["Strength"].default_value = strength


def add_plane(name, size_mm, z_mm, mat):
    bpy.ops.mesh.primitive_plane_add(size=size_mm * S, location=(0, 0, z_mm * S))
    pl = bpy.context.active_object
    pl.name = name
    pl.data.materials.append(mat)
    return pl


def add_back_wall(name, y_mm, z_mm, w_mm, h_mm, mat):
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0, y_mm * S, z_mm * S), rotation=(math.pi / 2, 0, 0))
    wl = bpy.context.active_object
    wl.name = name
    wl.scale = (w_mm * S, h_mm * S, 1.0)
    wl.data.materials.append(mat)
    return wl


# =============================================================================
# 5 REAL-CAD STUDIO SCENES
# =============================================================================
def render_hero1():
    scene = reset_scene()
    pal = make_palette()
    scene.render.resolution_x = 1600
    scene.render.resolution_y = 900
    set_world((0.92, 0.90, 0.87), 0.38)

    # Travertine counter at Z = -47.5 mm (BOTH twin spout tips AND handle pommel rest flush!)
    add_plane("counter", 1600, -47.5, pal["travertine"])
    add_back_wall("wall", 440, 180, 1600, 640, pal["plaster"])

    # Off-camera black negative-fill cards so chrome bowl, bolster & curved spouts show crisp liquid metal contrast
    neg_mat = make_petg_mat("neg_fill", (0.008, 0.008, 0.009), roughness=0.95, metallic=0.0, layer_strength=0.0)
    for nm, loc, rot, sc in [
        ("neg_left",  (-320, -110, 60), (0, math.pi / 2, math.radians(-18)), (220, 260, 1.0)),
        ("neg_right", ( 290,  -40, 40), (0, math.pi / 2, math.radians(24)),  (200, 260, 1.0)),
    ]:
        bpy.ops.mesh.primitive_plane_add(size=1.0, location=(loc[0] * S, loc[1] * S, loc[2] * S), rotation=rot)
        fl = bpy.context.active_object
        fl.name = nm
        fl.scale = (sc[0] * S, sc[1] * S, 1.0)
        fl.data.materials.append(neg_mat)

    # Breville 54 mm BES870XL portafilter reference (angled -14° so twin spouts & full handle read clearly!)
    pf_objs = add_breville_54mm_pf(pal, z_rim_mm=0.0)
    bpy.context.view_layer.update()
    m_rot = Euler((0.0, 0.0, math.radians(-14.0)), "XYZ").to_matrix().to_4x4()
    for obj in pf_objs:
        obj.matrix_world = m_rot @ obj.matrix_world

    # Real assembled HOROLOGY WDT sitting magnetically on Z = 0.0 rim!
    import_cad_stl("01_monolith_body.stl", "body", pal["obsidian"], (0, 0, SKIRT_BOTTOM_Z))
    import_cad_stl("04_monolith_cap.stl",  "cap",  pal["obsidian"], (0, 0, CAP_TOP_Z), (180, 0, -28))
    import_cad_stl("04b_monolith_cap_dot.stl", "dot", pal["dot"], (0, 0, CAP_TOP_Z), (180, 0, -28))
    add_6810_2rs(pal, BRG_Z)

    # Sculpted studio softbox lighting (strong key + crisp cool side fill + warm rim strip)
    add_area_light("key",  (-240, -290, 290), (-50, 0, -6), 3.1, 260, (1.0, 0.96, 0.90))
    add_area_light("fill", ( 280, -180, 170), (-45, 0, -10), 1.05, 360, (0.91, 0.95, 1.0))
    add_area_light("rim",  ( 110,  280, 210), (-30, 0, 8), 1.9, 210, (1.0, 0.97, 0.93))
    add_area_light("strip_low", (40, -260, -2), (-20, 0, -28), 0.55, 110, (1.0, 0.99, 0.97))

    add_camera(scene, (55, -395, 122), (-54, 6, -6), lens_mm=56.0, fstop=9.0)
    scene.render.filepath = os.path.join(OUT_DIR, "hero_01_espresso_bar.jpg")
    bpy.ops.render.render(write_still=True)


def render_hero2():
    scene = reset_scene()
    pal = make_palette()
    scene.render.resolution_x = 1400
    scene.render.resolution_y = 1050
    set_world((0.90, 0.88, 0.84), 0.34)

    # Walnut espresso counter at Z = 0
    add_plane("walnut_top", 1200, 0.0, pal["walnut"])
    add_back_wall("wall", 360, 180, 1200, 560, pal["plaster"])

    # Real seamless docked column (61.7 mm total height!)
    # Dock rests on Z = 0..19.0 (spigot 19.0..23.0). Body skirt rests on Z = 19.0!
    import_cad_stl("05_monolith_dock.stl", "dock", pal["dock"], (0, 0, 0))
    body_z0 = 19.0
    cap_top = body_z0 + abs(SKIRT_BOTTOM_Z) + CAP_TOP_Z  # 61.7 mm!
    import_cad_stl("01_monolith_body.stl", "body", pal["obsidian"], (0, 0, body_z0))
    import_cad_stl("04_monolith_cap.stl",  "cap",  pal["obsidian"], (0, 0, cap_top), (180, 0, -85))
    import_cad_stl("04b_monolith_cap_dot.stl", "dot", pal["dot"], (0, 0, cap_top), (180, 0, -85))
    add_6810_2rs(pal, body_z0 + abs(SKIRT_BOTTOM_Z) + BRG_Z)

    add_area_light("key",  (-240, -190, 210), (0, 0, 31), 2.1, 240, (1.0, 0.96, 0.90))
    add_area_light("fill", ( 260, -120, 150), (0, 0, 31), 0.85, 300, (0.90, 0.95, 1.0))
    add_area_light("rim",  ( 100,  220, 165), (0, 0, 38), 1.15, 190, (1.0, 0.97, 0.93))

    add_camera(scene, (20, -248, 106), (0, 0, 29), lens_mm=68.0, fstop=14.0)
    scene.render.filepath = os.path.join(OUT_DIR, "hero_02_docked_profile.jpg")
    bpy.ops.render.render(write_still=True)


def render_hero3():
    scene = reset_scene()
    pal = make_palette()
    scene.render.resolution_x = 1400
    scene.render.resolution_y = 1050
    set_world((0.88, 0.90, 0.92), 0.36)

    add_plane("concrete", 900, 0.0, pal["concrete"])

    # Real open gearbox: 01_monolith_body + 3x 02_planet_13t + 03_sun_11t (cap & 6810 lifted off!)
    z_body_bot = 0.0
    z_gear = abs(SKIRT_BOTTOM_Z) + GEAR_BOT_Z  # 15.1 mm
    import_cad_stl("01_monolith_body.stl", "body", pal["obsidian"], (0, 0, z_body_bot))
    for k in range(3):
        ca = k * 120.0
        rp = (1.0 - Z_RING / Z_PLANET) * ca
        px = ORBIT_R * math.cos(math.radians(ca))
        py = ORBIT_R * math.sin(math.radians(ca))
        import_cad_stl("02_planet_13t.stl", f"planet_{k}", pal["planet"], (px, py, z_gear), (0, 0, rp))
    import_cad_stl("03_sun_11t.stl", "sun", pal["sun"], (0, 0, z_gear + SUN_H_TOTAL), (180, 0, 0))

    add_area_light("key",  (-160, -160, 220), (0, 0, 22), 1.65, 200, (1.0, 0.97, 0.93))
    add_area_light("fill", ( 190, -110, 170), (0, 0, 22), 0.75, 260, (0.93, 0.96, 1.0))
    add_area_light("rim",  (  40,  190, 175), (0, 0, 24), 1.05, 170, (1.0, 0.98, 0.95))

    cam = add_camera(scene, (0, -178, 222), (0, -2, 16), lens_mm=80.0, fstop=16.0)
    cam.data.dof.use_dof = False
    scene.render.filepath = os.path.join(OUT_DIR, "hero_03_gearbox_macro.jpg")
    bpy.ops.render.render(write_still=True)


def render_exploded():
    scene = reset_scene()
    pal = make_palette()
    scene.render.resolution_x = 1200
    scene.render.resolution_y = 1600
    set_world((0.93, 0.93, 0.94), 0.46)

    # Clean light-gray floor far below so subtle shadow anchors the dock
    add_plane("cyclo_floor", 1800, -124.0, pal["cyclo"])

    # Exact stacked real-CAD vertical exploded teardown along Z axis (no fake parts!)
    import_cad_stl("05_monolith_dock.stl", "dock", pal["dock"], (0, 0, -124.0))
    add_magnets_ring(pal, -72.0)
    import_cad_stl("01_monolith_body.stl", "body", pal["obsidian"], (0, 0, -40.0))

    # 3× M3×16 button-head screws below planets (planets only — integral Ø4.0 axle on cap!)
    for k in range(3):
        a = math.radians(k * 120.0)
        add_m3_button_head(f"m3_{k}", pal, (ORBIT_R * math.cos(a), ORBIT_R * math.sin(a), 2.0))

    # 3× 13T planets + 11T Sun + all 10× 29.8 mm needles (needle tips +25.4, gear top +62.35)
    z_g = 52.0
    for k in range(3):
        ca = k * 120.0
        rp = (1.0 - Z_RING / Z_PLANET) * ca + PLANET_CLOCK_TEETH[k] * (360.0 / Z_PLANET)
        px = ORBIT_R * math.cos(math.radians(ca))
        py = ORBIT_R * math.sin(math.radians(ca))
        import_cad_stl("02_planet_13t.stl", f"planet_{k}", pal["planet"], (px, py, z_g), (0, 0, rp))
        add_needles_for_planet(pal, px, py, z_g + 3.2, rp, f"p{k}")
    import_cad_stl("03_sun_11t.stl", "sun", pal["sun"], (0, 0, z_g + SUN_H_TOTAL), (180, 0, 0))
    add_needles_for_sun(pal, z_g + 3.2)

    add_6810_2rs(pal, 84.0)
    import_cad_stl("04_monolith_cap.stl", "cap", pal["obsidian"], (0, 0, 130.0), (180, 0, -25))
    import_cad_stl("04b_monolith_cap_dot.stl", "dot", pal["dot"], (0, 0, 142.0), (180, 0, -25))

    add_area_light("key",  (-320, -280, 260), (0, 0, 18), 3.4, 360, (1.0, 0.99, 0.97))
    add_area_light("fill", ( 340, -180, 120), (0, 0, 14), 1.5, 420, (0.94, 0.96, 1.0))
    add_area_light("rim",  ( 100,  340, 200), (0, 0, 28), 2.0, 300, (1.0, 1.0, 1.0))

    cam = add_camera(scene, (0, -560, 250), (0, 0, 12), lens_mm=58.0, fstop=11.0)
    cam.data.dof.use_dof = False  # crisp end-to-end technical teardown!
    scene.render.filepath = os.path.join(OUT_DIR, "horology_exploded.jpg")
    bpy.ops.render.render(write_still=True)


def render_assembly():
    scene = reset_scene()
    pal = make_palette()
    scene.render.resolution_x = 1600
    scene.render.resolution_y = 900
    set_world((0.91, 0.89, 0.86), 0.40)

    add_plane("travertine", 1200, 0.0, pal["travertine"])

    # LEFT: Inverted 01_monolith_body (EXACT 8 empty flutes + 3 ear cutouts + 37T ring!)
    import_cad_stl("01_monolith_body.stl", "body_inv", pal["obsidian"], (-96, 26, 32.9), (180, 0, 15))
    # 6810-2RS bearing flat on counter
    add_6810_2rs(pal, 0.0)
    for obj in bpy.data.objects:
        if obj.name.startswith("brg_"):
            obj.location.x -= 104 * S
            obj.location.y -= 52 * S
    # 8× N52 disc magnets in clean 2×4 grid (ZERO duplicates!)
    for i in range(8):
        col, row = i % 4, i // 4
        make_cyl(f"kit_mag_{i}", 3.0, 3.0, pal["chrome"], (-60 + col * 10.0, -46 - row * 10.0, 0.0), segs=40, bevel_mm=0.18)

    # CENTER: Upside-down 04_monolith_cap (shows integral Ø4.0 Sun axle + 3 outer Ø2.65 M3 pilot bores!)
    import_cad_stl("04_monolith_cap.stl", "cap_inv", pal["obsidian"], (0, 34, 0.0), (0, 0, 20))

    # 1× Sun 11T (terracotta, 1 funnel) + 3× Planet 13T (1 flipped showing 3 funnels @ 120° + M3 cbore!)
    import_cad_stl("03_sun_11t.stl", "kit_sun", pal["sun"], (-14, -42, 0.0), (0, 0, 18))
    import_cad_stl("02_planet_13t.stl", "kit_p0", pal["planet"], (14, -26, 0.0), (0, 0, 10))
    import_cad_stl("02_planet_13t.stl", "kit_p1", pal["planet"], (44, -26, 0.0), (0, 0, -18))
    import_cad_stl("02_planet_13t.stl", "kit_p2_inv", pal["planet"], (29, -54, 10.2), (180, 0, 12))

    # RIGHT: 3× M3×16 ISO 7380-1 button-head screws lying cleanly on counter!
    for i in range(3):
        add_m3_button_head(f"kit_m3_{i}", pal, (54 + i * 9.0, 30, 2.85), (90, 0, 0))

    # Brushed steel parts dish holding ALL 10× uniform 29.8 mm needles cleanly!
    add_steel_dish(pal, (108, 34, 0.0))
    for i in range(10):
        off = (i - 4.5) * 2.15
        make_cyl(f"kit_n_{i}", 0.175, CUT_NEEDLE_MM, pal["steel"],
                 (108 + off * 0.85, 34 - 14.5 + off * 0.15, 2.2), rot_deg=(-88, 0, 8), segs=12, bevel_mm=0.0)

    # Matching Ø82 mm dock coaster
    import_cad_stl("05_monolith_dock.stl", "kit_dock", pal["dock"], (106, -42, 0.0))

    add_area_light("key",  (-260, -180, 280), (4, 0, 10), 2.7, 320, (1.0, 0.97, 0.92))
    add_area_light("fill", ( 280, -120, 220), (4, 0, 10), 1.15, 380, (0.93, 0.96, 1.0))
    add_area_light("rim",  (   0,  260, 210), (4, 0, 15), 1.1, 280, (1.0, 0.98, 0.95))

    cam = add_camera(scene, (2, -265, 295), (2, -6, 6), lens_mm=42.0, fstop=11.0)
    cam.data.dof.use_dof = False
    scene.render.filepath = os.path.join(OUT_DIR, "horology_assembly_kit.jpg")
    bpy.ops.render.render(write_still=True)


DISPATCH = {
    "hero1": render_hero1,
    "hero2": render_hero2,
    "hero3": render_hero3,
    "exploded": render_exploded,
    "assembly": render_assembly,
}

if __name__ == "__main__":
    for t in targets:
        print(f"\n=== RENDERING {t} (samples={24 if USE_FAST else SAMPLES}) ===")
        DISPATCH[t]()
        print(f"DONE: {t}")
