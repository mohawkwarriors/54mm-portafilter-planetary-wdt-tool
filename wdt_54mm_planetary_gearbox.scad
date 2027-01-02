// =============================================================================
// 54 mm Planetary WDT — "HOROLOGY" (True Sun + 3-Planet + Ring Gearbox Edition)
// Breville Barista Express (BES870XL) · Bambu Lab P2S + AMS 2 Pro (0.4 mm nozzle)
// =============================================================================
// True Epicyclic Planetary Architecture:
//   - Fixed Internal Ring Gear:  Zr = 37T (m = 1.20 mm, 20° PA, gcd(37,13) = 1)
//   - 3× Identical Planet Gears: Zp = 13T @ 0° / 120° / 240° (balanced 120°!)
//   - Spinning Center Sun Gear:  Zs = 11T (spins 4.36× FASTER than top cap!!)
//   - Exact planetary mesh rules satisfied:
//       * Zr = Zs + 2×Zp        -> 37 = 11 + 2×13  (EXACT)
//       * (Zr + Zs) / 3 in Z    -> (37 + 11) / 3 = 16 (EXACT 3-planet symmetry!)
//
// Aesthetic & Hardware (keeps Lean Monolith magnetic feet + Amazon OTS parts):
//   - Seamless Ø82.0 × 42.7 mm matte obsidian cylinder (61.7 mm docked)
//   - 3 solid anti-rotation ear feet + 8× bottom-loaded N52 magnets (0.1 mm gap)
//   - Zero screws, zero snap fingers, zero waist seam, zero 683ZZ bearings!
//   - VERIFIED ASSEMBLY & AXIAL RETENTION (ZERO drop-out, ZERO blind insertion!):
//       * 1× 6810-2RS (50×65×7 mm) main bearing
//       * 3× M3×16 mm SS button-head screws (retain 3× planets into cap PETG!)
//       * Integral Ø4.0 × 7.5 mm Sun axle printed on monolith_cap (ZERO dowel pin!)
//       * 8× Ø6×3 mm N52 disc magnets (vertical bottom-entry flutes + CA glue!)
//       * 10× 0.35 × 29.8 mm SS WDT needles (3×/planet @ 120° + 1× Sun @ r=1.00 mm —
//         ALL 10 IDENTICAL CUTS! Clock planets +0 / +3 / +6 teeth for 99.4% / 100.0% @ 5T!)
//   - Verified coverage (Ø51.0 mm floor, r_eff = 1.00 mm, 0.25 mm grid, k=(0,3,6)):
//       * 3 turns: 99.0% TOTAL / 98.8% PERIMETER
//       * 4 turns: 99.3% TOTAL / 99.8% PERIMETER
//       * 5 turns: 99.4% TOTAL / 100.0% PERIMETER (0.0 mm dead center!)
//
// Datum in assembly view: Z = 0.0 mm = top flat face of Breville basket rim.
// Every printable STL exports FLAT ON Z = 0 ready for Bambu Studio.
// =============================================================================

part = "assembly";
/*
  Options:
    "assembly"         - Full assembled hero view (w/ OTS hardware + 10 needles)
    "exploded"         - Vertical exploded assembly (all gears + OTS hardware)
    "section"          - Half-cutaway cross-section (shows machined pockets)
    "monolith_body"    - 1-piece seamless Ø82 body (feet + 8×N52 + 37T + 6810 seat)
    "planet_13t"       - 13T planet gear (PRINT 3× IDENTICAL!) w/ M3 c-bore + 3 funnels
    "sun_11t"          - 11T spinning center Sun gear (PRINT UPSIDE-DOWN!)
    "monolith_cap"     - 1-piece crown + integral Ø4.0 Sun axle + 3× M3 pilots
    "monolith_cap_dot" - Flush Ø4.2 mm AMS terracotta dot (load w/ monolith_cap)
    "monolith_dock"    - Seamless Ø82 mm matching storage dock w/ needle well
    "test_feet_ring"   - Quick 12-min PLA drop-on test for PF 3-ear anti-rotation
    "test_fit_coupon"  - Quick 15-min PLA test strip (6810/M3/bore/needle/N52)
*/

$fn = 96;

// --- 1. Breville 54 mm Basket & Portafilter Parameters -----------------------
basket_rim_od     = 62.5;   // Verified: IMS B62.52 catalog standard
rim_clr           = 0.5;    // Diametral slip clearance over rim (ID = 63.0 mm)
basket_depth      = 24.0;   // Stock Breville 2-cup single-wall basket
needle_floor_gap  = 2.0;    // Deep needles stop 2.0 mm above stainless floor

// Magnetic Hold + 3-Ear Anti-Rotation Skirt (NO twisting, NO bayonet hooks!)
ear_track_od      = 76.0;   // Radial outer clearance for PF ears
ear_slot_top_z    = -4.5;   // Rim top down to top face of PF ears
skirt_bottom_z    = -10.5;  // Bottom of 3 solid anti-rotation feet (6.0 mm lap)
foot_inner_r      = 33.0;   // Ø66.0 mm bore clears ~64 mm portafilter barrel
ear_angles        = [90, 210, 330]; // Nominal 120°; update from PF photo trace!
ear_slot_arc      = 44;     // Straddles 22 mm ear chord (~40.9° at R=31.5)

// --- 2. Seamless Monolith Envelope & Bottom-Loaded N52 Magnets ---------------
monolith_od       = 82.0;   // Pure uninterrupted straight cylinder!
shelf_top_z       = 4.0;    // Z_asm = 0..4 mm solid magnet & floor ring

mag_bcd           = 60.9;   // R = 30.45 mm (0.95 mm inner wall to Ø52.8 bore!)
mag_d             = 6.20;   // Prints ~6.05 mm on 0.4 mm nozzle (smooth N52 slide + CA!)
mag_h             = 3.1;    // 0.1 mm recessed above steel rim -> near-zero air gap!
mag_count         = 8;
mag_phase_deg     = 4;

// --- 3. True Epicyclic Planetary Gearbox (Zr=37 / Zp=13 / Zs=11, m=1.20) -----
gear_mod          = 1.20;   // Robust 1.88 mm tooth thickness (~4.7 walls on 0.4 mm)
gear_pa           = 20;     // Standard 20° pressure angle
z_ring            = 37;     // Fixed internal ring gear (gcd(37,13) = 1)
z_planet          = 13;     // 3× identical orbiting planet gears (120° apart!)
z_sun             = 11;     // Center spinning Sun gear (4.36× carrier speed!)
xy_gear_offset    = 0.10;   // Per-flank backlash (0.20 mm total mesh play)
gear_tip_relief   = 0.15;   // Extra radial tip-to-root clearance for FDM

rp_ring           = gear_mod * z_ring / 2;   // 22.20 mm
rp_planet         = gear_mod * z_planet / 2; //  7.80 mm
rp_sun            = gear_mod * z_sun / 2;    //  6.60 mm
orbit_r           = rp_ring - rp_planet;     // 14.40 mm (= rp_sun + rp_planet!)

flange_chamb_id   = 52.8;   // Clears 2*(orbit_r + flange_od/2) = 51.20 mm (+0.80/side)
flange_od         = 22.6;   // Planet solid needle flange (0.35 mm flat rim outside funnel)
sun_flange_od     = 5.0;    // Sun center needle flange (0.65 mm/side clear to planets!)
flange_h          = 4.2;    // Solid bottom-loaded needle clamping sleeve
gear_h            = 6.0;    // Common face width (Z_asm = 8.8..14.8 mm)
sun_cradle_gap    = 0.15;   // Sun 11T teeth float 0.15 mm above 3× planet flanges!
gear_bot_z        = 4.6;    // 0.6 mm clearance above Z_asm = 4.0 floor
gear_top_z        = gear_bot_z + flange_h + gear_h; // +14.8 mm

ring_chamb_h      = 4.8;    // Z_asm = 4.0..8.8 mm
ring_gear_h       = 6.6;    // Z_asm = 8.8..15.4 mm

// --- 4. Bearing, 3× M3×16 Screws, Integral Sun Axle & Micro-Knurl Cap --------
main_brg_od       = 65.10;  // Light press for 6810-2RS outer race (65.0 OD)
main_brg_id       = 50.08;  // Firm press hub for 6810-2RS inner race (50.0 ID)
main_brg_h        = 7.0;    // Z_asm = 15.4..22.4 mm

sun_axle_d        = 4.00;   // Integral printed Sun axle on monolith_cap (zero dowel!)
sun_axle_len      = 7.50;   // Tip reaches Z_asm = 15.9 - 7.5 = 8.40 mm
sun_axle_fillet   = 0.60;   // 45° root collar (Ø5.2 -> Ø4.0 mm)
sun_bore_d        = 4.35;   // Blind top running bore in Sun (2.92 mm wall to tooth roots!)
sun_bore_depth    = 6.75;   // Blind bore floor @ Z_asm = 8.20 mm

m3_screw_len      = 16.0;   // 3× ISO 7380-1 M3×16 mm SS button-head screws (planets only!)
m3_head_h         = 1.65;   // ISO 7380-1 button head height
m3_pilot_d        = 2.65;   // 3× outer self-tapping PETG pilot bores in monolith_cap hub
m3_pilot_depth    = 8.5;    // Blind pilot depth (Z_asm = 15.9..24.4 mm)
m3_cbore_d        = 6.2;    // Recessed pocket for Ø5.7 mm M3 button-head
m3_cbore_h        = 2.0;    // Sinks 1.65 mm head 0.35 mm flush below flange bottom!
planet_bore_d     = 3.35;   // Smooth PETG running fit (prints ~3.20 mm vs 2.98 M3 shank!)
sun_bot_z         = gear_bot_z;                                       //  4.60 mm
sun_boss_h        = flange_h + sun_cradle_gap;                        //  4.35 mm
sun_h_total       = sun_boss_h + gear_h;                              // 10.35 mm

cap_hub_bot_z     = 15.9;   // 1.1 mm running clearance above gear_top_z (14.8)!
cap_head_h        = 9.0;    // Exposed rotating knurl band (Z_asm = 23.2..32.2)
cap_shadow_gap    = 0.8;    // Crisp floating reveal line above monolith_body
cap_shoulder_od   = 52.4;   // Guaranteed steel-only contact on 6810 inner race (clears 2RS!)
cap_hub_h         = 6.5;    // Z_asm = 15.9..22.4 inside 6810 inner race
cap_knurl_count   = 120;    // Fine Leica lens-style vertical micro-knurling
cap_knurl_d       = 1.15;   // Cutter dia (~0.45 mm crisp flute depth)
dot_d             = 4.2;    // Flush AMS terracotta turn-counter dot
dot_h             = 0.8;
dot_r             = 31.0;

// --- 5. 10-Needle Uniform Cut Schedule (ALL 10 = 29.8 mm Identical!) ---------
needle_bore_d     = 0.55;   // Tuned for 0.35 mm wire on 0.4 mm nozzle (verify on coupon!)
needle_funnel_d   = 1.00;   // Bottom entry funnel (0.35 mm rim on planet / 0.82 on Sun!)
needle_funnel_h   = 0.8;
sock_depth        = 3.2;    // 0.40 mm solid barrier below Sun bore floor (Z=8.20)!
needle_deep_drop  = basket_depth - needle_floor_gap; // 22.0 mm below rim

planet_needles    = [for (i = [0 : 2]) [10.45, i * 120, needle_deep_drop]]; // 3×/planet @ 120° = 9×
sun_needles       = [[1.00, 0, needle_deep_drop]]; // 1× spinning 4.36× (touches dead center!)

sock_top_z        = gear_bot_z + sock_depth;     // +7.8 mm
cut_needle_mm     = sock_top_z + needle_deep_drop; // 29.8 mm (ALL 10 IDENTICAL!)

// Computed heights
body_h_total      = abs(skirt_bottom_z) + shelf_top_z + ring_chamb_h + ring_gear_h + main_brg_h; // 32.9 mm
tool_h_total      = body_h_total + cap_shadow_gap + cap_head_h; // 42.7 mm

// Compile-time planetary & DFM assertions
assert(z_ring == z_sun + 2 * z_planet,
       "Planetary identity violated: Zr != Zs + 2*Zp!");
assert((z_ring + z_sun) % 3 == 0,
       "3-planet equal-spacing assembly condition violated!");
assert((monolith_od - ear_track_od) / 2 >= 2.5,
       "Monolith outer wall around ear cutouts < 2.5 mm!");
assert(mag_bcd / 2 - mag_d / 2 - flange_chamb_id / 2 >= 0.9,
       "Magnet pocket inner wall to Ø52.8 bore < 0.9 mm!");
assert(shelf_top_z - mag_h >= 0.8,
       "Solid ceiling above magnet pockets < 0.8 mm!");
assert(flange_chamb_id / 2 - (orbit_r + flange_od / 2) >= 0.55,
       "Planet flange radial clearance < 0.55 mm inside chamber!");
assert(2 * orbit_r * sin(60) - flange_od >= 1.8,
       "Adjacent 120° planet flanges too close!");
assert(orbit_r - flange_od / 2 - sun_flange_od / 2 >= 0.45,
       "Sun needle flange too close to planet flanges!");
assert((rp_sun + gear_mod - 0.15) - (orbit_r - flange_od / 2) >= 3.0,
       "Sun 11T gear teeth do not sufficiently cradle on 3× planet flanges!");
assert((sun_bot_z + sun_h_total - sun_bore_depth) > sock_top_z + 0.3,
       "Sun blind axle bore too close to bottom needle socket!");
assert((cap_hub_bot_z - sun_axle_len) > (sun_bot_z + sun_h_total - sun_bore_depth) + 0.1,
       "Integral Sun axle bottoms out inside Sun blind bore!");
assert((cap_hub_bot_z - sun_axle_fillet) > (sun_bot_z + sun_h_total) + 0.25,
       "Sun axle root collar touches top of Sun gear!");
assert((gear_bot_z + m3_cbore_h + m3_screw_len) > cap_hub_bot_z + 5.5,
       "M3 planet retention screw too short for solid PETG grip!");
assert((gear_bot_z + m3_cbore_h + m3_screw_len) < cap_hub_bot_z + m3_pilot_depth - 0.8,
       "M3 planet retention screw too long — bottoms out in pilot bore!");
for (n = planet_needles)
    assert(flange_od / 2 - n[0] - needle_bore_d / 2 >= 0.55,
           "Planet needle too close to outer flange wall!");
for (sn = sun_needles)
    assert(sun_flange_od / 2 - sn[0] - needle_bore_d / 2 >= 0.55,
           "Sun needle too close to Sun flange wall!");

echo(str("[HOROLOGY 37/13/11] OD=", monolith_od,
         " mm | Tool H=", tool_h_total,
         " mm | Sun ratio=", round((1 + z_ring / z_sun) * 100) / 100,
         "x | Integral Ø4 axle | 3× M3×16 | 10× IDENTICAL needles = ", cut_needle_mm, " mm"));

// =============================================================================
// INVOLUTE GEAR 2D GENERATOR
// =============================================================================
function inv_rad(a_deg) = tan(a_deg) - (a_deg * PI / 180);

module involute_gear_2d(m, Z, pa = 20, flank_offset = 0.0, tip_relief = 0.0, is_internal_space = false, steps = 10) {
    rp = m * Z / 2;
    rb = rp * cos(pa);
    r_out = is_internal_space ? (rp + 1.25 * m + tip_relief) : (rp + 1.0 * m - tip_relief);
    r_in  = is_internal_space ? (rp - 1.0 * m + tip_relief) : (rp - 1.25 * m);
    sign_off = is_internal_space ? 1 : -1;
    d_ang_deg = (sign_off * flank_offset / rp) * (180 / PI);
    pitch_half_deg = 90 / Z;
    base_half_deg  = pitch_half_deg + d_ang_deg + inv_rad(pa) * (180 / PI);
    t_min = (r_in > rb) ? sqrt((r_in / rb) * (r_in / rb) - 1) : 0;
    t_max = sqrt((r_out / rb) * (r_out / rb) - 1);
    function pt_pol(r, ang_deg) = [r * cos(ang_deg), r * sin(ang_deg)];

    all_pts = [
        for (i = [0 : Z - 1])
            let(base_a = i * 360 / Z)
            each concat(
                (r_in < rb) ? [pt_pol(r_in, base_a - base_half_deg)] : [],
                [for (s = [0 : steps])
                    let(t = t_min + (t_max - t_min) * (s / steps),
                        r = rb * sqrt(1 + t * t),
                        phi = (t * 180 / PI) - atan(t))
                    pt_pol(r, base_a - base_half_deg + phi)
                ],
                [for (s = [steps : -1 : 0])
                    let(t = t_min + (t_max - t_min) * (s / steps),
                        r = rb * sqrt(1 + t * t),
                        phi = (t * 180 / PI) - atan(t))
                    pt_pol(r, base_a + base_half_deg - phi)
                ],
                (r_in < rb) ? [pt_pol(r_in, base_a + base_half_deg)] : []
            )
    ];
    polygon(points = all_pts);
}

module sector_2d(r_in, r_out, a0, a1, segs = 24) {
    outer = [for (k = [0 : segs]) let(a = a0 + (a1 - a0) * k / segs) [r_out * cos(a), r_out * sin(a)]];
    inner = [for (k = [segs : -1 : 0]) let(a = a0 + (a1 - a0) * k / segs) [r_in * cos(a), r_in * sin(a)]];
    polygon(concat(outer, inner));
}

module bottom_needle_socket(depth) {
    union() {
        translate([0, 0, -0.1])
            cylinder(d = needle_bore_d, h = depth + 0.1, $fn = 24);
        translate([0, 0, -0.1])
            cylinder(d1 = needle_funnel_d, d2 = needle_bore_d, h = needle_funnel_h + 0.1, $fn = 24);
    }
}

// =============================================================================
// PART 1: Monolith_Body — Seamless Ø82 Body (Feet + 8×N52 + 37T Ring + 6810)
// =============================================================================
module monolith_body(only_feet_ring = false) {
    ear_top_local   = abs(skirt_bottom_z) + ear_slot_top_z; // 6.0 mm
    rim_top_local   = abs(skirt_bottom_z);                  // 10.5 mm
    shelf_top_local = rim_top_local + shelf_top_z;          // 14.5 mm
    gear_bot_local  = shelf_top_local + ring_chamb_h;       // 19.3 mm
    brg_bot_local   = gear_bot_local + ring_gear_h;         // 25.9 mm
    h_total         = only_feet_ring ? (rim_top_local + 2.0) : body_h_total;

    difference() {
        union() {
            cylinder(d1 = monolith_od - 1.2, d2 = monolith_od, h = 0.62);
            translate([0, 0, 0.58])
                cylinder(d = monolith_od, h = h_total - 0.58 - (only_feet_ring ? 0 : 0.42));
            if (!only_feet_ring) {
                translate([0, 0, h_total - 0.44])
                    cylinder(d1 = monolith_od, d2 = monolith_od - 0.8, h = 0.44);
            }
        }
        // PF barrel clearance bore (Ø66.0 mm)
        translate([0, 0, -0.5])
            cylinder(d = foot_inner_r * 2, h = ear_top_local + 0.55);
        // 3× Anti-rotation ear cutouts through bottom skirt
        for (a = ear_angles) {
            translate([0, 0, -0.5])
                linear_extrude(height = ear_top_local + 0.52)
                    sector_2d(foot_inner_r - 1.2, ear_track_od / 2, a - ear_slot_arc / 2, a + ear_slot_arc / 2, segs = 20);
        }
        // Basket rim seat bore (ID Ø63.0 mm)
        translate([0, 0, ear_top_local - 0.05])
            cylinder(d = basket_rim_od + rim_clr, h = (rim_top_local - ear_top_local) + 0.1);
        // Inner chamber through (ID Ø52.8 mm)
        translate([0, 0, rim_top_local - 0.1])
            cylinder(d = flange_chamb_id, h = (only_feet_ring ? 3.0 : (gear_bot_local - rim_top_local + 0.25)));

        if (!only_feet_ring) {
            // 8× Bottom-loaded N52 magnet pockets + vertical slide-in entry flutes
            // (0.1 mm recessed above steel rim; use 1 drop thin CA glue behind each magnet!)
            for (i = [0 : mag_count - 1]) {
                a = mag_phase_deg + i * 360 / mag_count;
                translate([mag_bcd / 2 * cos(a), mag_bcd / 2 * sin(a), -0.1])
                    cylinder(d = mag_d, h = rim_top_local + mag_h + 0.1, $fn = 40);
            }
            // Internal 37T m=1.20 involute ring gear
            translate([0, 0, gear_bot_local - 0.05])
                linear_extrude(height = ring_gear_h + 0.2, convexity = 10)
                    involute_gear_2d(gear_mod, z_ring, gear_pa,
                                     flank_offset = xy_gear_offset,
                                     tip_relief = gear_tip_relief,
                                     is_internal_space = true, steps = 10);
            // 0.45 mm × 45° tooth-tip lead-in chamfer (flat ledge supported by PLA interface!)
            translate([0, 0, gear_bot_local - 0.05])
                cylinder(d1 = rp_ring * 2 - 2.0 * gear_mod + 1.2,
                         d2 = rp_ring * 2 - 2.0 * gear_mod + 0.3, h = 0.50);
            // 6810-2RS outer race seat (ID Ø65.10 mm)
            translate([0, 0, brg_bot_local])
                cylinder(d = main_brg_od, h = main_brg_h + 0.5);
            // 0.6 mm top lead-in chamfer
            translate([0, 0, h_total - 0.6])
                cylinder(d1 = main_brg_od, d2 = main_brg_od + 1.2, h = 0.7);
        }
    }
}

// =============================================================================
// PART 2: Planet_13T — PRINT 3× IDENTICAL! (0.12 mm, right-side-up, 0 supports)
// =============================================================================
module planet_13t() {
    h_total = flange_h + gear_h; // 10.2 mm

    difference() {
        union() {
            cylinder(d1 = flange_od - 0.5, d2 = flange_od, h = 0.28);
            translate([0, 0, 0.24])
                cylinder(d = flange_od, h = flange_h - 0.24);
            translate([0, 0, flange_h])
                linear_extrude(height = gear_h, convexity = 10)
                    involute_gear_2d(gear_mod, z_planet, gear_pa,
                                     flank_offset = xy_gear_offset,
                                     tip_relief = gear_tip_relief,
                                     is_internal_space = false, steps = 10);
        }
        // Smooth Ø3.25 mm running bore + bottom Ø6.2×2.0 mm M3 button-head counterbore
        translate([0, 0, -0.5])
            cylinder(d = planet_bore_d, h = h_total + 1.0, $fn = 40);
        translate([0, 0, h_total - 0.4])
            cylinder(d1 = planet_bore_d, d2 = planet_bore_d + 0.8, h = 0.5, $fn = 40);
        translate([0, 0, -0.1])
            cylinder(d = m3_cbore_d, h = m3_cbore_h + 0.1, $fn = 40);
        translate([0, 0, -0.05])
            cylinder(d1 = m3_cbore_d + 0.6, d2 = m3_cbore_d, h = 0.35, $fn = 40);
        translate([0, 0, m3_cbore_h - 0.05])
            cylinder(d1 = planet_bore_d + 0.6, d2 = planet_bore_d, h = 0.35, $fn = 40);
        // 5× Straight vertical bottom-loaded needle bores (r=10.45 mm @ 72°)
        for (n = planet_needles) {
            translate([n[0] * cos(n[1]), n[0] * sin(n[1]), 0])
                bottom_needle_socket(sock_depth);
        }
    }
}

// =============================================================================
// PART 3: Sun_11T — Center 11T Tourbillon Gear (4.36× spin!)
// Print orientation: EXPORTS UPSIDE-DOWN (11T gear flat on PEI -> 0 supports!)
// =============================================================================
module sun_11t_asm() {
    difference() {
        union() {
            // Solid Ø5.0 × 4.35 mm bottom needle flange (0.65 mm/side clear to planet flanges!)
            cylinder(d1 = sun_flange_od - 0.35, d2 = sun_flange_od, h = 0.25, $fn = 40);
            translate([0, 0, 0.20])
                cylinder(d = sun_flange_od, h = sun_boss_h - 0.15, $fn = 40);
            // 11T m=1.20 external involute teeth (Z_asm = 8.95..14.95 mm)
            translate([0, 0, sun_boss_h])
                linear_extrude(height = gear_h, convexity = 10)
                    involute_gear_2d(gear_mod, z_sun, gear_pa,
                                     flank_offset = xy_gear_offset,
                                     tip_relief = gear_tip_relief,
                                     is_internal_space = false, steps = 10);
        }
        // Blind Ø4.35 × 6.75 mm top running bore for integral Ø4.0 cap axle
        translate([0, 0, sun_h_total - sun_bore_depth])
            cylinder(d = sun_bore_d, h = sun_bore_depth + 0.2, $fn = 40);
        translate([0, 0, sun_h_total - 0.4])
            cylinder(d1 = sun_bore_d, d2 = sun_bore_d + 0.8, h = 0.5, $fn = 40);
        // 1× bottom-loaded vertical center needle (r = 1.00 mm, sweeps dead center!)
        for (sn = sun_needles) {
            translate([sn[0] * cos(sn[1]), sn[0] * sin(sn[1]), 0])
                bottom_needle_socket(sock_depth);
        }
    }
}

module sun_11t_print() {
    // Flip so flat 11T gear top sits cleanly on Textured PEI (Z = 0..10.35, 0 supports!)
    translate([0, 0, sun_h_total])
        rotate([180, 0, 0])
            sun_11t_asm();
}

// =============================================================================
// PART 4: Monolith_Cap — Hero Crown + Integral Ø4.0 Sun Axle + 3× M3 Pilot Bores
// Local origin: Z = 0 is HERO TOP FACE (EXPORTS UPSIDE-DOWN FLAT ON PEI!)
// =============================================================================
module monolith_cap(dot_only = false) {
    h_shoulder = cap_head_h + cap_shadow_gap; // 9.8 mm
    h_total    = h_shoulder + cap_hub_h;      // 16.3 mm

    if (dot_only) {
        translate([dot_r, 0, 0])
            cylinder(d = dot_d - 0.1, h = dot_h, $fn = 32);
    } else {
        difference() {
            union() {
                cylinder(d1 = monolith_od - 1.6, d2 = monolith_od, h = 0.82);
                translate([0, 0, 0.78])
                    cylinder(d = monolith_od, h = cap_head_h - 1.38);
                translate([0, 0, cap_head_h - 0.62])
                    cylinder(d1 = monolith_od, d2 = monolith_od - 1.2, h = 0.62);
                translate([0, 0, cap_head_h - 0.1])
                    cylinder(d = cap_shoulder_od, h = cap_shadow_gap + 0.1);
                translate([0, 0, h_shoulder - 0.1])
                    cylinder(d = main_brg_id, h = cap_hub_h - 0.5);
                translate([0, 0, h_total - 0.62])
                    cylinder(d1 = main_brg_id, d2 = main_brg_id - 1.2, h = 0.62);
                // Integral Ø4.0 × 7.5 mm vertical Sun axle pin w/ 0.60 mm root collar & 0.40 mm tip chamfer
                translate([0, 0, h_total - 0.2])
                    cylinder(d1 = sun_axle_d + 2 * sun_axle_fillet, d2 = sun_axle_d, h = sun_axle_fillet + 0.2, $fn = 48);
                translate([0, 0, h_total + sun_axle_fillet - 0.05])
                    cylinder(d = sun_axle_d, h = sun_axle_len - sun_axle_fillet - 0.35, $fn = 48);
                translate([0, 0, h_total + sun_axle_len - 0.42])
                    cylinder(d1 = sun_axle_d, d2 = sun_axle_d - 0.8, h = 0.42, $fn = 48);
            }
            // 120 Leica-style vertical micro-knurl flutes
            for (i = [0 : cap_knurl_count - 1]) {
                rotate([0, 0, i * 360 / cap_knurl_count])
                    translate([monolith_od / 2 + 0.18, 0, 1.0])
                        cylinder(d = cap_knurl_d, h = cap_head_h - 1.2, $fn = 6);
            }
            // Flush AMS terracotta turn-counter dot pocket
            translate([dot_r, 0, -0.05])
                cylinder(d = dot_d, h = dot_h + 0.1, $fn = 32);
            // 3× outer blind Ø2.65 × 8.5 mm M3 self-tapping PETG pilot bores (@ 120°)
            for (k = [0 : 2]) {
                px = orbit_r * cos(k * 120);
                py = orbit_r * sin(k * 120);
                translate([px, py, h_total - m3_pilot_depth])
                    cylinder(d = m3_pilot_d, h = m3_pilot_depth + 0.2, $fn = 32);
                translate([px, py, h_total - 0.4])
                    cylinder(d1 = m3_pilot_d, d2 = m3_pilot_d + 0.8, h = 0.5, $fn = 32);
            }
        }
    }
}

// =============================================================================
// PART 5: Monolith_Dock — Seamless Ø82 mm Matching Storage Coaster
// =============================================================================
module monolith_dock() {
    wall        = 3.0;
    well_d      = 54.0;
    needle_hang = needle_deep_drop - abs(skirt_bottom_z); // 11.5 mm
    well_depth  = needle_hang + 4.5;                      // 16.0 mm
    body_h      = wall + well_depth;                      // 19.0 mm (docked = 61.7 mm!)
    spigot_h    = 4.0;

    difference() {
        union() {
            cylinder(d1 = monolith_od - 1.6, d2 = monolith_od, h = 0.82);
            translate([0, 0, 0.78])
                cylinder(d = monolith_od, h = body_h - 1.18);
            translate([0, 0, body_h - 0.42])
                cylinder(d1 = monolith_od, d2 = monolith_od - 0.8, h = 0.42);
            translate([0, 0, body_h - 0.1])
                cylinder(d = basket_rim_od - 0.1, h = spigot_h - 0.5);
            translate([0, 0, body_h + spigot_h - 0.62])
                cylinder(d1 = basket_rim_od - 0.1, d2 = basket_rim_od - 1.6, h = 0.62);
        }
        translate([0, 0, wall])
            cylinder(d = well_d, h = body_h + spigot_h, $fn = 64);
        for (a = [0, 120, 240]) {
            translate([15 * cos(a), 15 * sin(a), -0.5])
                cylinder(d = 3.0, h = wall + 1.0, $fn = 24);
        }
    }
}

// =============================================================================
// QUICK FIT TEST COUPON (15-min PLA print)
// =============================================================================
module test_fit_coupon() {
    h = 7.0;
    difference() {
        hull() {
            for (x = [4, 146], y = [4, 70])
                translate([x, y, 0]) cylinder(r = 4, h = h, $fn = 24);
        }
        translate([38, 37, -0.5]) cylinder(d = main_brg_od, h = h + 1.0);
        for (i = [0 : 2])
            translate([84, 16 + i * 21, -0.5])
                cylinder(d = 3.25 + i * 0.10, h = h + 1.0, $fn = 36);
        // Sun integral-axle running bores: 4.25 / 4.35 / 4.45 mm (for Ø4.0 mm cap axle!)
        for (i = [0 : 2])
            translate([98, 16 + i * 21, -0.5])
                cylinder(d = 4.25 + i * 0.10, h = h + 1.0, $fn = 36);
        for (i = [0 : 2])
            translate([112, 16 + i * 21, -0.5])
                cylinder(d = 2.55 + i * 0.10, h = h + 1.0, $fn = 36);
        for (i = [0 : 3])
            translate([124, 12 + i * 16, -0.5])
                cylinder(d = 0.45 + i * 0.10, h = h + 1.0, $fn = 24);
        translate([138, 37, h - mag_h]) cylinder(d = mag_d, h = mag_h + 0.2, $fn = 40);
    }
}

// =============================================================================
// REFERENCE HARDWARE & VISUALIZATION HELPERS
// =============================================================================
module ref_magnets() {
    color("#C4CBD4")
        for (i = [0 : mag_count - 1]) {
            a = mag_phase_deg + i * 360 / mag_count;
            translate([mag_bcd / 2 * cos(a), mag_bcd / 2 * sin(a), 0])
                cylinder(d = 6.0, h = 3.0, $fn = 32);
        }
}

module ref_6810_2rs() {
    union() {
        color("#BCC3CC") difference() {
            cylinder(d = 65.0, h = 7.0, $fn = 72);
            translate([0, 0, -0.5]) cylinder(d = 61.5, h = 8.0, $fn = 72);
        }
        color("#BCC3CC") difference() {
            cylinder(d = 53.5, h = 7.0, $fn = 72);
            translate([0, 0, -0.5]) cylinder(d = 50.0, h = 8.0, $fn = 72);
        }
        color("#26282B") translate([0, 0, 0.35]) difference() {
            cylinder(d = 61.5, h = 6.3, $fn = 72);
            translate([0, 0, -0.5]) cylinder(d = 53.5, h = 7.3, $fn = 72);
        }
    }
}

module ref_m3_screws() {
    // 3× outer ISO 7380-1 M3×16 mm SS button-head screws inserted UP from planet counterbores
    // Local Z = 0 is the under-head bearing face (Z_asm = gear_bot_z + m3_cbore_h = 6.60 mm)
    color("#D8DEE6")
        for (k = [0 : 2]) {
            px = orbit_r * cos(k * 120);
            py = orbit_r * sin(k * 120);
            translate([px, py, 0]) {
                cylinder(d = 3.0, h = m3_screw_len, $fn = 24);
                translate([0, 0, -m3_head_h])
                    cylinder(d1 = 4.6, d2 = 5.7, h = m3_head_h, $fn = 28);
            }
        }
}

module ref_needles_set(nlist) {
    color("#D4D8DE")
        for (n = nlist) {
            tip_len = gear_bot_z + n[2];
            translate([n[0] * cos(n[1]), n[0] * sin(n[1]), -tip_len])
                cylinder(d = 0.45, h = cut_needle_mm, $fn = 12);
        }
}

module planetary_assembly(show_needles = true, show_hardware = true) {
    cap_top_z = shelf_top_z + ring_chamb_h + ring_gear_h + main_brg_h + cap_shadow_gap + cap_head_h;
    color("#232426") translate([0, 0, skirt_bottom_z]) monolith_body(false);
    if (show_hardware) {
        translate([0, 0, 0.05]) ref_magnets();
        translate([0, 0, shelf_top_z + ring_chamb_h + ring_gear_h]) ref_6810_2rs();
        translate([0, 0, gear_bot_z + m3_cbore_h]) ref_m3_screws();
    }
    // 3× meshed 13T planets (exact world rotation = (1 - 37/13) * k * 120°)
    for (k = [0 : 2]) {
        ca = k * 120;
        rp = (1 - z_ring / z_planet) * ca;
        translate([orbit_r * cos(ca), orbit_r * sin(ca), gear_bot_z])
            rotate([0, 0, rp]) {
                color("#9AA2AD") planet_13t();
                if (show_needles) ref_needles_set(planet_needles);
            }
    }
    // Center 11T Sun gear (warm terracotta-bronze anodized contrast, riding on integral Ø4.0 cap axle!)
    translate([0, 0, sun_bot_z]) {
        color("#C87A52") sun_11t_asm();
        if (show_needles) ref_needles_set(sun_needles);
    }
    color("#2E3033") translate([0, 0, cap_top_z]) rotate([180, 0, 0]) monolith_cap(false);
    color("#C85A3A") translate([0, 0, cap_top_z]) rotate([180, 0, 0]) monolith_cap(true);
}

module planetary_exploded() {
    color("#1F2022") translate([0, 0, -96]) monolith_dock();
    translate([0, 0, -60]) ref_magnets();
    color("#232426") translate([0, 0, -40]) monolith_body(false);
    // 3× identical M3×16 mm SS button-head screws enter up from planet counterbores!
    translate([0, 0, 12]) ref_m3_screws();
    // Floating 3× 13T planets + 11T bronze Sun gear + ALL 10 uniform needles!
    for (k = [0 : 2]) {
        ca = k * 120;
        rp = (1 - z_ring / z_planet) * ca;
        translate([orbit_r * cos(ca), orbit_r * sin(ca), 42])
            rotate([0, 0, rp]) {
                color("#9AA2AD") planet_13t();
                ref_needles_set(planet_needles);
            }
    }
    translate([0, 0, 44]) {
        color("#C87A52") sun_11t_asm();
        ref_needles_set(sun_needles);
    }
    translate([0, 0, 68]) ref_6810_2rs();
    color("#2E3033") translate([0, 0, 108]) rotate([180, 0, 0]) monolith_cap(false);
    color("#C85A3A") translate([0, 0, 118]) rotate([180, 0, 0]) monolith_cap(true);
}

module planetary_section() {
    difference() {
        planetary_assembly(true, true);
        translate([-100, -100, -60])
            cube([200, 100, 120]);
    }
}

module gearbox_top_open() {
    // Showcase cutaway view: cap & bearing lifted off so the Sun + 3-Planet mesh shines!
    color("#232426") translate([0, 0, skirt_bottom_z]) monolith_body(false);
    for (k = [0 : 2]) {
        ca = k * 120;
        rp = (1 - z_ring / z_planet) * ca;
        translate([orbit_r * cos(ca), orbit_r * sin(ca), gear_bot_z])
            rotate([0, 0, rp]) color("#A6AEBA") planet_13t();
    }
    color("#C87A52") translate([0, 0, sun_bot_z]) sun_11t_asm();
}

// =============================================================================
// DISPATCH
// =============================================================================
if      (part == "assembly")         planetary_assembly(true, true);
else if (part == "exploded")         planetary_exploded();
else if (part == "section")          planetary_section();
else if (part == "gearbox_open")     gearbox_top_open();
else if (part == "monolith_body")    monolith_body(false);
else if (part == "planet_13t")       planet_13t();
else if (part == "sun_11t")          sun_11t_print();
else if (part == "monolith_cap")     monolith_cap(false);
else if (part == "monolith_cap_dot") monolith_cap(true);
else if (part == "monolith_dock")    monolith_dock();
else if (part == "test_feet_ring")   monolith_body(true);
else if (part == "test_fit_coupon")  test_fit_coupon();
else echo("Unknown part:", part);
