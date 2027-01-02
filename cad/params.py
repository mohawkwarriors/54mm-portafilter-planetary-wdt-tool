"""Shared single-source-of-truth parameters & involute gear helpers for HOROLOGY 54 mm Planetary WDT.

Matches wdt_54mm_planetary_gearbox.scad (commit 5088b06) down to 0.001 mm.
All dimensions in millimeters (mm), angles in degrees.
"""

import math
from typing import List, Tuple
import cadquery as cq

# --- 1. Breville 54 mm Basket & Portafilter ----------------------------------
BASKET_RIM_OD    = 62.5     # IMS B62.52 catalog standard
RIM_CLR          = 0.5      # Diametral slip clearance over rim (ID = 63.0 mm)
BASKET_DEPTH     = 24.0     # Stock Breville 2-cup single-wall basket
NEEDLE_FLOOR_GAP = 2.0      # Deep needles stop 2.0 mm above basket floor

EAR_TRACK_OD     = 76.0     # Radial outer clearance for PF ears
EAR_SLOT_TOP_Z   = -4.5     # Rim top (Z=0) down to top face of PF ears
SKIRT_BOTTOM_Z   = -10.5    # Bottom of 3 solid anti-rotation feet (6.0 mm lap)
FOOT_INNER_R     = 33.0     # Ø66.0 mm bore clears ~64 mm PF barrel
EAR_ANGLES       = (90.0, 210.0, 330.0)
EAR_SLOT_ARC     = 44.0     # Straddles 22 mm ear chord (~40.9° at R=31.5)

# --- 2. Seamless Monolith Envelope & N52 Magnets -----------------------------
MONOLITH_OD      = 82.0     # Pure uninterrupted straight cylinder
SHELF_TOP_Z      = 4.0      # Z_asm = 0..4 mm solid magnet & floor ring

MAG_BCD          = 60.9     # R = 30.45 mm (0.95 mm inner wall to Ø52.8 bore)
MAG_D            = 6.20     # Prints ~6.05 mm on 0.4 mm nozzle (smooth N52 + CA)
MAG_H            = 3.10     # 0.1 mm recessed above steel rim
MAG_COUNT        = 8
MAG_PHASE_DEG    = 4.0

# --- 3. Epicyclic Planetary Gearbox (Zr=37 / Zp=13 / Zs=11, m=1.20) ----------
GEAR_MOD         = 1.20
GEAR_PA          = 20.0
Z_RING           = 37       # gcd(37, 13) = 1
Z_PLANET         = 13       # 3× identical planets @ 0° / 120° / 240°
Z_SUN            = 11       # 4.36× carrier speed
XY_GEAR_OFFSET   = 0.10     # Per-flank backlash (0.20 mm total mesh play)
GEAR_TIP_RELIEF  = 0.15

RP_RING          = GEAR_MOD * Z_RING / 2.0     # 22.20 mm
RP_PLANET        = GEAR_MOD * Z_PLANET / 2.0   #  7.80 mm
RP_SUN           = GEAR_MOD * Z_SUN / 2.0      #  6.60 mm
ORBIT_R          = RP_RING - RP_PLANET         # 14.40 mm (= RP_SUN + RP_PLANET)

FLANGE_CHAMB_ID  = 52.8     # Clears Ø51.20 planet sweep bottom-up (+0.80/side)
FLANGE_OD        = 22.6     # Planet solid needle flange (0.35 mm flat rim outside funnel)
SUN_FLANGE_OD    = 5.0      # Sun center needle flange (0.65 mm/side clear to planet flanges)
FLANGE_H         = 4.2      # Bottom-loaded needle clamping sleeve
GEAR_H           = 6.0      # Common face width
SUN_CRADLE_GAP   = 0.15     # Sun 11T teeth float 0.15 mm above planet flanges
GEAR_BOT_Z       = 4.6      # 0.6 mm clearance above Z_asm = 4.0 floor
GEAR_TOP_Z       = GEAR_BOT_Z + FLANGE_H + GEAR_H  # 14.8 mm

RING_CHAMB_H     = 4.8      # Z_asm = 4.0..8.8 mm
RING_GEAR_H      = 6.6      # Z_asm = 8.8..15.4 mm

# --- 4. Bearing, 3× M3×16 Screws, Integral Sun Axle & Crown Cap -------------
MAIN_BRG_OD      = 65.10    # Light press for 6810-2RS outer race (65.0 OD)
MAIN_BRG_ID      = 50.08    # Firm press hub for 6810-2RS inner race (50.0 ID)
MAIN_BRG_H       = 7.0      # Z_asm = 15.4..22.4 mm

SUN_AXLE_D       = 4.00     # Integral printed Sun axle on monolith_cap (zero dowel pin!)
SUN_AXLE_LEN     = 7.50     # Tip @ Z_asm = 15.9 - 7.5 = 8.40 mm (0.20 mm clear above bore floor)
SUN_AXLE_FILLET  = 0.60     # 45° root collar (Ø5.2 -> Ø4.0 mm, clears Sun top by 0.35 mm)
SUN_BORE_D       = 4.35     # Blind top running bore in Sun (2.92 mm wall to 11T tooth roots!)
SUN_BORE_DEPTH   = 6.75     # Blind bore floor @ Z_asm = 8.20 mm (0.40 mm barrier above socket)

M3_SCREW_LEN     = 16.0     # 3× ISO 7380-1 M3×16 mm SS button-head screws (planets only)
M3_HEAD_H        = 1.65     # ISO 7380-1 M3 button-head height
M3_PILOT_D       = 2.65     # 3× self-tapping PETG pilot bores in cap hub
M3_PILOT_DEPTH   = 8.5      # Blind pilot bore depth (Z_asm = 15.9..24.4 mm; 1.80 mm headroom)
M3_CBORE_D       = 6.20     # Recessed pocket for Ø5.7 mm max button-head
M3_CBORE_H       = 2.00     # Sinks 1.65 mm head 0.35 mm flush
PLANET_BORE_D    = 3.35     # Prints ~3.20 mm smooth running fit (planets only)
SUN_BOT_Z        = GEAR_BOT_Z                      #  4.60 mm
SUN_BOSS_H       = FLANGE_H + SUN_CRADLE_GAP       #  4.35 mm
SUN_H_TOTAL      = SUN_BOSS_H + GEAR_H             # 10.35 mm (Z_asm = 4.60..14.95 mm)

CAP_HUB_BOT_Z    = 15.9
CAP_HEAD_H       = 9.0
CAP_SHADOW_GAP   = 0.8
CAP_SHOULDER_OD  = 52.4     # Steel-only inner race contact (clears 2RS seal)
CAP_HUB_H        = 6.5
CAP_KNURL_COUNT  = 120
CAP_KNURL_D      = 1.15
DOT_D            = 4.2
DOT_H            = 0.8
DOT_R            = 31.0

# --- 5. 10-Needle Uniform Cut Schedule (ALL 10 = 29.8 mm!) -------------------
NEEDLE_BORE_D    = 0.55     # Verify on test_fit_coupon for 0.35 mm wire
NEEDLE_FUNNEL_D  = 1.00     # Zero bottom-chamfer clipping
NEEDLE_FUNNEL_H  = 0.80
SOCK_DEPTH       = 3.20     # 0.40 mm solid barrier below Sun blind bore floor (Z=8.20)
NEEDLE_DEEP_DROP = BASKET_DEPTH - NEEDLE_FLOOR_GAP  # 22.0 mm

PLANET_NEEDLES: List[Tuple[float, float]] = [(10.45, i * 120.0) for i in range(3)]
SUN_NEEDLES: List[Tuple[float, float]]    = [(1.00, 0.0)]  # Sweeps dead center (0,0)!
PLANET_CLOCK_TEETH: Tuple[int, int, int]  = (0, 3, 6)  # +0 / +3 / +6 teeth -> 99.4% / 100.0% @ 5T!

SOCK_TOP_Z       = GEAR_BOT_Z + SOCK_DEPTH          # +7.8 mm
CUT_NEEDLE_MM    = SOCK_TOP_Z + NEEDLE_DEEP_DROP    # 29.8 mm

# --- Derived Body / Tool Heights ---------------------------------------------
BODY_H_TOTAL     = abs(SKIRT_BOTTOM_Z) + SHELF_TOP_Z + RING_CHAMB_H + RING_GEAR_H + MAIN_BRG_H  # 32.9 mm
TOOL_H_TOTAL     = BODY_H_TOTAL + CAP_SHADOW_GAP + CAP_HEAD_H                                   # 42.7 mm

# Sanity assertions
assert Z_RING == Z_SUN + 2 * Z_PLANET, "Zr != Zs + 2*Zp"
assert (Z_RING + Z_SUN) % 3 == 0, "(Zr+Zs) not divisible by 3"
assert math.gcd(Z_RING, Z_PLANET) == 1, "Ring/planet not coprime"


def inv_rad(a_deg: float) -> float:
    r = math.radians(a_deg)
    return math.tan(r) - r


def involute_gear_points(
    m: float,
    Z: int,
    pa: float = 20.0,
    flank_offset: float = 0.0,
    tip_relief: float = 0.0,
    is_internal_space: bool = False,
    steps: int = 12,
) -> List[Tuple[float, float]]:
    """Return closed, deduplicated 2D involute tooth-profile points."""
    rp = m * Z / 2.0
    rb = rp * math.cos(math.radians(pa))
    r_out = (rp + 1.25 * m + tip_relief) if is_internal_space else (rp + 1.0 * m - tip_relief)
    r_in  = (rp - 1.0 * m + tip_relief) if is_internal_space else (rp - 1.25 * m)
    sign_off = 1.0 if is_internal_space else -1.0
    d_ang_deg = math.degrees(sign_off * flank_offset / rp)
    base_half_deg = (90.0 / Z) + d_ang_deg + math.degrees(inv_rad(pa))
    t_min = math.sqrt((r_in / rb) ** 2 - 1.0) if r_in > rb else 0.0
    t_max = math.sqrt((r_out / rb) ** 2 - 1.0)

    def pt_pol(r: float, ang_deg: float) -> Tuple[float, float]:
        a = math.radians(ang_deg)
        return (r * math.cos(a), r * math.sin(a))

    raw: List[Tuple[float, float]] = []
    for i in range(Z):
        base_a = i * 360.0 / Z
        if r_in < rb:
            raw.append(pt_pol(r_in, base_a - base_half_deg))
        for s in range(steps + 1):
            t = t_min + (t_max - t_min) * (s / steps)
            r = rb * math.sqrt(1.0 + t * t)
            phi = math.degrees(t) - math.degrees(math.atan(t))
            raw.append(pt_pol(r, base_a - base_half_deg + phi))
        for s in range(steps, -1, -1):
            t = t_min + (t_max - t_min) * (s / steps)
            r = rb * math.sqrt(1.0 + t * t)
            phi = math.degrees(t) - math.degrees(math.atan(t))
            raw.append(pt_pol(r, base_a + base_half_deg - phi))
        if r_in < rb:
            raw.append(pt_pol(r_in, base_a + base_half_deg))

    # Deduplicate near-coincident consecutive vertices for clean OCCT wires
    pts: List[Tuple[float, float]] = []
    for p in raw:
        if not pts or math.hypot(p[0] - pts[-1][0], p[1] - pts[-1][1]) > 1e-6:
            pts.append(p)
    if len(pts) > 2 and math.hypot(pts[0][0] - pts[-1][0], pts[0][1] - pts[-1][1]) <= 1e-6:
        pts.pop()
    return pts


def sector_wire_points(r_in: float, r_out: float, a0: float, a1: float, segs: int = 24) -> List[Tuple[float, float]]:
    outer = [
        (r_out * math.cos(math.radians(a0 + (a1 - a0) * k / segs)),
         r_out * math.sin(math.radians(a0 + (a1 - a0) * k / segs)))
        for k in range(segs + 1)
    ]
    inner = [
        (r_in * math.cos(math.radians(a0 + (a1 - a0) * k / segs)),
         r_in * math.sin(math.radians(a0 + (a1 - a0) * k / segs)))
        for k in range(segs, -1, -1)
    ]
    return outer + inner


def make_chamfered_cylinder(od: float, h: float, bot_ch: float = 0.0, top_ch: float = 0.0) -> cq.Workplane:
    """Create a vertical cylinder on Z=0..h with clean exact revolved chamfers."""
    pts = [(0.0, 0.0)]
    if bot_ch > 0:
        pts.append((od / 2.0 - bot_ch, 0.0))
        pts.append((od / 2.0, bot_ch))
    else:
        pts.append((od / 2.0, 0.0))
    if top_ch > 0:
        pts.append((od / 2.0, h - top_ch))
        pts.append((od / 2.0 - top_ch, h))
    else:
        pts.append((od / 2.0, h))
    pts.append((0.0, h))
    return cq.Workplane("XZ").polyline(pts).close().revolve(360.0, (0.0, 0.0), (0.0, 1.0))


def bottom_needle_socket(depth: float = SOCK_DEPTH) -> cq.Shape:
    """Vertical Ø0.55 mm friction socket + Ø1.00 mm bottom entry funnel on Z=0..depth."""
    bore = cq.Solid.makeCylinder(NEEDLE_BORE_D / 2.0, depth + 0.1, cq.Vector(0, 0, -0.1))
    funnel = cq.Solid.makeCone(
        NEEDLE_FUNNEL_D / 2.0,
        NEEDLE_BORE_D / 2.0,
        NEEDLE_FUNNEL_H + 0.1,
        cq.Vector(0, 0, -0.1),
    )
    return bore.fuse(funnel)
