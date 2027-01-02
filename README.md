<div align="center">

<sub><code>HORO—01</code> &nbsp;·&nbsp; 54 MM PLANETARY EDITION &nbsp;·&nbsp; INDUSTRIAL DESIGN CASE STUDY</sub>

# Horology 54 mm Planetary WDT

A seamless, magnetic planetary puck-distribution tool tailored to the Breville Barista Express (`BES870XL`).<br>
True `37T / 13T / 11T` epicyclic gearbox, **`99.4%` coverage (`100.0%` perimeter, `0.0 mm` dead center) in 5 turns** with **`10` uniform needles**, **`3×` `M3×16` screws**, and an **integral printed Sun axle** (zero dowel pin!).

<br>

<img src="docs/images/hero_01_espresso_bar.jpg" alt="Horology 54 mm Planetary WDT seated on a brushed stainless Breville 54 mm portafilter" width="100%">

<sub>Fig. 1 — Matte obsidian PETG with a single flush terracotta AMS index dot, seated magnetically on a stock Breville 54 mm portafilter.</sub>

</div>

<br>

| | |
| :--- | :--- |
| **Dimensions** | `Ø82.0 × 42.7 mm` tool · `Ø82.0 × 61.7 mm` docked column |
| **Material** | Matte PETG (`152.5 cm³` / `~93 g` tool · `219.1 cm³` / `~134 g` with dock) |
| **Gearbox** | `37T` fixed ring · `3× 13T` identical planets · `11T` Sun (`4.36×` speed) |
| **Coverage** | **`99.0% / 98.8%`** (3T) · **`99.3% / 99.8%`** (4T) · **`99.4% / 100.0%`** (**5T**, `0.0 mm` dead center) |
| **Needles** | **`10× 0.35 × 29.8 mm`** identical cuts (`3×`/planet @ `120°` + `1×` Sun @ `r = 1.00 mm`) |
| **Parts** | `6` printed parts (`5` unique STLs) + **`4` Amazon OTS hardware SKUs** |
| **Assembly** | Bottom-up captive: `8×` N52 magnets (CA) · `3× M3×16` planet screws · **integral `Ø4.0` Sun axle** |
| **Supports** | None on gears, cap & dock · PLA zero-gap interface only under rim shelf |
| **Printer** | Bambu Lab P2S + AMS 2 Pro · `0.4 mm` hardened steel nozzle · Textured PEI |
| **Files** | [`BOM.md`](BOM.md) · [`solidcraft/`](solidcraft/) · [`plates/`](plates/) · [`parts/`](parts/) · [`cad/`](cad/) |

---

## 01 — Brief

Handheld WDT tools are inconsistent, and most geared alternatives either miss the basket perimeter, bind on cheap printed pins, or require clumsy bayonet twist-locks that spill grounds on the counter.

The goal was a calm, monolithic desk object—free of visible fasteners or waist seams—that snaps magnetically onto the stock Breville 54 mm rim, locks against rotation with three solid ear feet, and sweeps **`99.3%` total / `99.8%` perimeter** of the puck floor (including dead center!) in just four effortless turns of the crown.

<br>

<p align="center">
  <img src="docs/images/tech_cross_section.png" alt="True-to-scale CAD cross-section showing magnet flutes, bottom-up planet clearance, 3x M3x16 retention, and integral Ø4.0 Sun axle" width="100%">
  <br><sub>Fig. 2 — Verified Section A–A cross-section showing vertical magnet flutes, `3×` `ISO 7380-1 M3×16` planet screws, and the Detail A integral `Ø4.0 × 7.5 mm` Sun axle with `10th` center-sweeping needle.</sub>
</p>

---

## 02 — Approach

Three decisions shaped everything else.

1. **Balance the forces with true epicyclic math.** Satisfying $Z_r = Z_s + 2Z_p$ (`37 = 11 + 2×13`), $(Z_r + Z_s)/3 = 16 \in \mathbb{Z}$, and $\gcd(37,13) = 1$ cancels radial load across three identical `120°` planets while spinning the bronze-accented `11T` Sun gear **`4.36×` faster** than the cap at center.
2. **Integral Sun axle + bottom-up planet access.** Planets sweep `Ø51.20 mm`—wider than the `Ø42.30 mm` ring gear tip bore—so the chamber stays open underneath (`Ø52.80 mm`) and **`3×` identical `ISO 7380-1 M3×16` button-head screws** retain the three planets from below. At center, an **integral vertical `Ø4.0 × 7.5 mm` axle** (with `0.60 mm × 45°` root collar) prints straight up off `monolith_cap` with zero supports—**eliminating the dowel pin and center screw completely** and freeing the Sun floor for a `10th` needle.
3. **Zero dead center with 10 uniform needles.** Using **`3` needles @ `120°`** on each identical planet (`r = 10.45 mm`, clocked **`+0 / +3 / +6` teeth**) plus **`1` offset Sun needle at `r = 1.00 mm`** wipes out dead center `(0, 0)` entirely—reaching **`99.4%` total / `100.0%` perimeter** in **5 turns** (`99.0% / 98.8%` in 3T, and `97.3% / 96.2%` even at strict `r_eff = 0.50 mm`!). All **`10` needles** share one **`29.8 mm` cut** from standard `40 mm` WDT wire. All `8×` N52 discs slide up vertical flutes **after printing** to clear the Bambu P2S ferromagnetic hardened steel nozzle.

---

## 03 — Form

<table>
  <tr>
    <td width="50%">
      <img src="docs/images/hero_02_docked_profile.jpg" alt="Horology WDT resting flush on its matching Ø82 mm seamless dock on oiled walnut" width="100%">
      <br><sub>Fig. 3 — Docked `61.7 mm` vertical column on walnut. Three quiet horizontal lines: dock seam, `0.8 mm` floating shadow gap, and `120` Leica-style vertical micro-knurl flutes.</sub>
    </td>
    <td width="50%">
      <img src="docs/images/hero_03_gearbox_macro.jpg" alt="Macro view into the open 37T / 3x13T / 11T epicyclic planetary gearbox" width="100%">
      <br><sub>Fig. 4 — Open planetary train: `37T` obsidian ring, three identical slate-gray `13T` planets with circular needle flanges, and the warm terracotta-bronze `11T` Sun gear (`m = 1.20 mm`, `20° PA`).</sub>
    </td>
  </tr>
</table>

**Finish.** Print the body, cap, and dock face-down or vertically in matte obsidian PETG on a textured PEI sheet to unify the surface grain and soften layer reflections. Printing `sun_11t` in terracotta or bronze PETG mirrors the single flush `Ø4.2 mm` AMS index dot on the crown.

<br>

<p align="center">
  <img src="docs/images/tech_sweep_coverage.png" alt="Sweep coverage progression at 3, 4, and 5 turns for the clocked 10-needle layout with zero dead center" width="100%">
  <br><sub>Fig. 5 — Clocked `10`-needle (`9×` planet `+0/+3/+6` teeth + `1×` Sun @ `r = 1.00 mm`) sweep across the `Ø51.0 mm` floor (`r_eff = 1.00 mm`, `0.25 mm` grid): <strong>99.0% / 98.8%</strong> (3 turns) → <strong>99.3% / 99.8%</strong> (4 turns) → <strong>99.4% / 100.0%</strong> (5 turns, <strong>0.0 mm dead center</strong>; only a ~0.95 mm hairline ring around r≈2.5 mm remains = 0.6% of floor).</sub>
</p>

---

## 04 — Details

<p align="center">
  <img src="docs/images/horology_exploded.jpg" alt="Exploded vertical studio teardown of all printed parts, 6810-2RS bearing, 3x M3x16 screws, 10 needles, and 8 magnets" width="76%">
  <br><sub>Fig. 6 — Exploded assembly from the flush terracotta AMS dot and integral-axle cap down through the planetary core, `3× M3×16` screws, `8×` N52 magnets, and matching storage dock.</sub>
</p>

| Part | Qty | Size (mm) | Print orientation | Why |
| :--- | :---: | :--- | :--- | :--- |
| **01 Monolith body** | `1×` | `Ø82.0 × 32.9` | Right-side-up | Keeps the `37T` ring gear and `6810-2RS` outer seat concentric. Needs **PLA zero-gap interface** under ear notches (`Z=6.0`), rim shelf (`Z=10.5`), and **37T ring base (`Z=19.3`)**. |
| **02 Planet gear (`13T`)** | **`3×`** | `Ø22.6 × 10.2` | Right-side-up (`0.12 mm`, random seam) | Zero supports. Clean `m = 1.20` teeth, `Ø6.2×2.0 mm` recessed M3 counterbore, and **`3` bottom needle funnels @ `120°`** (`Ø1.00 mm`, `0.35 mm` flat rim margin). |
| **03 Sun gear (`11T`)** | `1×` | `Ø15.2 × 10.35` | **Upside-down (`0.12 mm`, random seam)** | `11T` gear sits flat on Textured PEI so the `Ø5.0×4.35 mm` boss prints straight up with its offset **`r = 1.00 mm` needle funnel** and blind **`Ø4.35 × 6.75 mm`** top running bore. |
| **04 Monolith cap + dot** | `1×` | `Ø82.0 × 23.8` | **Hero face down** | Textures the top face seamlessly on PEI, fuses the flush `Ø4.2 mm` terracotta index dot, and grows the **integral `Ø4.0 × 7.5 mm` Sun axle** straight up (support-free!). |
| **05 Monolith dock** | `1×` | `Ø82.0 × 23.0` | Right-side-up | Zero supports. `16.0 mm` deep well clears `11.5 mm` needle overhang with `3` dust-drain vents. |

<details>
<summary><b>Joinery, tolerances &amp; verification audit</b></summary>

<br>

| Feature / Joint | CAD Value | Margin / Result |
| :--- | :--- | :--- |
| Basket rim bore | `Ø63.00 mm` | `+0.50 mm` slip over `Ø62.5 mm` IMS B62.52 rim |
| PF barrel bore & ear slots | `Ø66.0 mm` · `44°` | Clears `~64 mm` barrel & `22 mm` ear chord (`+3.1°`) |
| Magnet pockets (`8×` vertical flutes) | `Ø6.20 × 3.10 mm` (`BCD 60.9`) | Est. `~6.05 mm` smooth slide · `0.90 mm` roof · `0.95 mm` inner wall |
| Planet chamber entry | `Ø52.80 mm` | Clears `Ø51.20 mm` planet sweep (`+0.80 mm/side`) |
| `6810-2RS` bearing seats | `OD 65.10` · `ID 50.08` · `sh 52.4` | Light outer press · firm inner hub press · steel-only contact (clears `2RS` seal) |
| Gear backlash & Sun-Planet mesh | `0.10 mm/flank` | `5.85 / 6.00 mm` (`97.5%`) axial overlap · `0` tooth collisions |
| `3× M3×16` planet screws | `Ø6.2×2.0` c-bore · `Ø2.65` pilot | `0.35 mm` head recess · `6.70 mm` grip (`~13.4` turns) · `1.80 mm` headroom |
| Integral `Ø4.0 × 7.5 mm` Sun axle | `0.60 mm` root collar · `0.40 mm` tip ch. | `0.35 mm` collar clear above Sun · `0.20 mm` tip gap · `0.40 mm` solid barrier |
| Running bores (`3× Planets` / `Sun`) | `Ø3.35` through / `Ø4.35 × 6.75` blind | Smooth free spin (`2.92 mm` solid wall to `11T` tooth roots!) |
| Cap-to-Sun / Planet axial clearance | `Z_asm = 15.90 mm` | `0.95 mm` above Sun · `1.10 mm` above planets |
| Planet needle spacing (`3× @ 120°`) | `r = 10.45 mm` | `18.10 mm` pitch (`17.10 mm` web) · `0.35 mm` flat rim outside funnel |
| Sun needle (`1×` @ `r = 1.00 mm`) | `Ø5.0` flange · `Ø1.00` funnel | `0.65 mm/side` clear to planet flanges · **sweeps dead center `(0, 0)`!** |
| Mesh watertightness | `8/8` STLs + `8/8` `.sc` | Closed B-Rep solids · `zmin = 0.000` · `0` unintended SolidCraft interferences |

</details>

<details>
<summary><b>Off-the-shelf hardware BOM (Amazon) — full checklist in <code>BOM.md</code></b></summary>

<br>

| Qty | Item | Spec | Amazon Link | Est. Cost |
| :---: | :--- | :--- | :--- | ---: |
| `1` | Main bearing | `6810-2RS` (`50×65×7 mm`) · rubber-sealed, light press | [Search Amazon →](https://www.amazon.com/s?k=6810-2RS+bearing+50x65x7mm) | ~$8–$14 |
| `3` | Button-head screws | **`M3 × 16 mm` ISO 7380-1** (`2.0 mm` hex — *planets only; NOT tall DIN 912!*) | [Search Amazon →](https://www.amazon.com/s?k=M3+x+16mm+ISO+7380+button+head+socket+cap+screws+stainless+steel) | ~$6–$8 |
| `8` | Disc magnets | `Ø6 × 3 mm` N52 · vertical flutes + CA glue | [Search Amazon →](https://www.amazon.com/s?k=6x3mm+N52+neodymium+disc+magnets) | ~$8–$12 |
| `10` | WDT wire | `0.35 × 29.8 mm` · **all 10 identical cuts** (`20`-pack recommended for spares) | [Search Amazon →](https://www.amazon.com/s?k=0.35mm+espresso+WDT+replacement+needles+40mm) | ~$5–$9 |

Also on hand: [CA super glue gel](https://www.amazon.com/s?k=Gorilla+Super+Glue+Gel+20g) (mandatory for the `8×` magnets — measure real magnet thickness with calipers first and seat `0.10 mm` recessed if discs run `2.7–2.9 mm`), optional [food-safe silicone grease (`Super Lube 93003`)](https://www.amazon.com/s?k=Super+Lube+93003+food+grade+silicone+grease) for the `3× Ø3.35 mm` planet bores and `Ø4.35 mm` Sun blind bore, optional `0.4 mm` nozzle needle to clear tiny bore seams, and optional [PTFE tape](https://www.amazon.com/s?k=PTFE+thread+seal+tape) or clear nail polish on the M3 threads. See [`BOM.md`](BOM.md) for the complete bill of materials including filament, tools, and printed part volumes. *(Avoid direct liquid anaerobic Loctite on printed plastics. Use hardened cable cutters or sacrificial flush cutters—spring wire notches soft jaws—and clip from the blunt end so the factory rounded tip faces down; wear eye protection.)*

</details>

---

## 05 — Assembly

<p align="center">
  <img src="docs/images/horology_assembly_kit.jpg" alt="Complete flat-lay assembly kit of Horology WDT on travertine workbench showing 3-hole planet gears, Sun gear with offset needle socket, 3x M3x16 screws, and 10 needles" width="100%">
  <br><sub>Fig. 7 — Complete printed and OTS hardware layout before bottom-up assembly. Note the `3`-hole `120°` pattern on the inverted `planet_13t` gear, offset `r = 1.00 mm` needle socket on `sun_11t`, `3× M3×16` screws, `10` uniform needles, and empty magnet flutes.</sub>
</p>

**Tools & bench prep:** `2.0 mm` hex key, digital calipers, **hardened** wire cutters (or sacrificial cutters) + safety glasses, CA super glue gel, paper towels + IPA, and optional food-safe silicone grease (`Super Lube 93003`) & PTFE tape. *(Do **not** use liquid anaerobic Loctite directly on PETG.)*

### Step 1 — Clean prints & verify tolerances
1. **Remove PLA supports from `01_monolith_body`:** peel the zero-gap PLA interface cleanly from all three internal ledges—ear notches (`Z=6.0`), rim shelf (`Z=10.5`), and the bottom lip of the **`37T` ring gear (`Z=19.3`)**.
2. **Deburr bores:** lightly twist a `0.4 mm` nozzle needle (or tip of a spare WDT wire) through each of the `10` bottom needle funnels (`9` planet + `1` Sun) to clear any stray seam blob.
3. **Check `07_test_fit_coupon` results** before gluing anything: confirm smooth slip on your winning planet bore (`Ø3.35` nom.), **`Ø4.0` Sun-axle bore (`Ø4.35` nom.)**, `6810-2RS` bearing seats, and firm friction on the `0.35 mm` wire.

### Step 2 — Test & glue the N52 magnets
1. **Measure real disc thickness** with calipers (many "3 mm" N52 magnets measure `2.7–2.9 mm`).
2. **Dry-test `4` alternating discs first** on your Breville basket to check magnetic breakaway feel. If `4` holds securely without jolting the puck on lift-off, stop at `4`; otherwise use all `8`.
3. **Glue from underneath:** add **one small drop of CA gel** inside the top of each vertical flute, push each magnet straight up until it sits **`0.10 mm` recessed** above the steel rim face (flush-or-recessed prevents metal-on-metal scraping), and immediately wipe excess glue with IPA. Let cure fully (`~10 min`).

### Step 3 — Pre-tap pilots & seat the `6810-2RS` bearing
1. **Pre-tap empty:** before installing the cap, thread one `ISO 7380-1 M3×16` screw into each of the **`3` outer `Ø2.65 mm` pilot bores** on `04_monolith_cap` until torque rises, then back it completely out. This cuts crisp PETG threads without pinching the gears later.
2. **Press outer race into body:** seat the `6810-2RS` evenly into the top pocket of `01_monolith_body` (push on the **outer steel race only**, never the rubber seal or inner race).
3. **Press cap hub into inner race:** align `04_monolith_cap` squarely over the bearing and press evenly until the `Ø52.4 mm` shoulder bottoms cleanly on the inner steel race—confirm a crisp **`0.8 mm` floating shadow gap** all around the crown.

### Step 4 — Load & clock the planetary train (upside down)
1. Flip the assembled housing + cap **upside down** on a flat mat.
2. *(Optional)* Brush a tiny film of food-safe silicone grease into the **`Ø4.35 mm` Sun blind bore** and all three **`Ø3.35 mm` planet bores** (avoid getting grease on the needle sockets).
3. **Seat `sun_11t` first:** drop the terracotta `11T` Sun gear straight onto the **integral `Ø4.0 × 7.5 mm` cap axle** with the `Ø5.0 mm` needle boss facing UP toward you.
4. **Drop in `3×` `planet_13t` gears** straight down through the `Ø52.8 mm` bottom chamber so they mesh simultaneously with the `37T` ring and `11T` Sun.
5. **Clock the planets `+0 / +3 / +6` teeth** (looking straight down at the underside):
   - **Planet 0 (`+0` teeth):** align one needle hole pointing straight **OUT** radially from center.
   - **Planet 1 (`+3` teeth):** rotate **`~20°` CW** of straight outward (about `3` teeth off Planet 0).
   - **Planet 2 (`+6` teeth):** rotate **`~37°` CW** of straight outward (about `6` teeth off Planet 0).
   - *(Don't stress perfection—even `±1` tooth off still exceeds `98%` total / `96%` perimeter coverage.)*

### Step 5 — Retain planets with `3× M3×16` screws
1. Drop the **`3× ISO 7380-1 M3×16 mm` button-head screws** into the recessed `Ø6.2×2.0 mm` counterbores. *(Optional: wrap `1` thin strip of PTFE tape on the thread tip for gentle anti-backout friction.)*
2. Tighten each screw gently with the `2.0 mm` hex key just until you feel slight drag on that planet, then **back off `½ turn`** (`~0.25–0.30 mm` axial spin play). Confirm heads sit **`0.35 mm` recessed** flush beneath the planet flange.
3. **Test spin right now:** hold the body and turn the crown—all `3` planets should orbit smoothly and the center `11T` Sun should whirl at **`4.36×`** speed with zero clicking or tight spots.

### Step 6 — Batch-cut & press in the `10×` needles
1. **Wear eye protection.** Mark a **`29.8 mm` tape stop** on a ruler and clip all **`10` stainless `0.35 mm` needles** from the **blunt/crimped end** so the **factory-rounded tip points down** into the espresso puck. *(All `10` are identical!)*
2. Press **`3` needles into each `planet_13t` (`9` total)** and **`1` needle into the offset `r = 1.00 mm` socket on `sun_11t`** (`10` total), seating each **`3.2 mm` deep** (`22.0 mm` hanging below the rim, stopping `2.0 mm` above the basket floor).
3. **If a socket feels loose:** pull the wire back out, put a subtle **`~2°` kink** in the top `3 mm` with pliers, and re-insert for glue-free, pull-out-replaceable retention.
4. *(Optional dual-depth tweak — zero CAD change: trim `2–3` needles to `~25–26 mm` to lightly rake the upper puck layer.)*

### Step 7 — First run & dock check
- Place the tool gently into **`05_monolith_dock`**—confirm all `10` needle tips clear the well floor (`4.5 mm` safety margin) and the rim rests flush.
- On your Breville 54 mm portafilter, confirm the `3` anti-rotation feet straddle the ears without lifting the rim, then rotate **`4–5` full turns** (track with the flush terracotta index dot!).

*All `10` needles stay pull-out replaceable from underneath without opening the gearbox.*

---

## 06 — Print &amp; Files

Start with the two calibration prints (`~27 min` total in PLA) before printing the full PETG build.

| Setting | Value |
| :--- | :--- |
| Nozzle / bed | `0.4 mm` hardened steel · Textured PEI |
| Layer height | `0.12 mm` (`planet_13t`, **`sun_11t`**) · `0.16 mm` (`body`, `cap`, `dock`) |
| Walls & patterns | `Arachne`, `4` loops · `5` top / `5` bottom · **Concentric** top/bottom on gears |
| Z-seam | **Random** on `monolith_body`, `planet_13t` & `sun_11t` (prevents periodic tooth snagging) |
| Infill | `20%` gyroid (`100%` concentric on gear teeth and integral `Ø4.0` axle naturally via `4` walls) |
| Supports | Off everywhere except **PLA zero-gap support interface** inside `monolith_body` under **all 3 ledges**: ear notches (`Z=6.0`), rim shelf (`Z=10.5`), and `37T` ring gear base (`Z=19.3`) |
| Filament | Dry matte obsidian PETG + terracotta/bronze PETG accent |

**Ready-to-slice plates (`256 × 256 mm` Bambu Lab P2S).** Import `.step` into Bambu Studio, OrcaSlicer, Fusion 360, or SolidCraft to keep curves exact; use `.stl` as a fallback.

| Plate | Bed footprint | Min gap | File |
| :--- | :--- | ---: | :--- |
| Full build (all 6 parts + 3× planet + dot) | `190.3 × 178.0 × 32.9 mm` | `11.2 mm` | [`horology_p2s_plate_all.step`](plates/horology_p2s_plate_all.step) · [`.stl`](plates/horology_p2s_plate_all.stl) |
| Calibration (`test_feet_ring` + `test_fit_coupon`) | `150.0 × 173.0 × 12.5 mm` | `17.0 mm` | [`horology_calibration_plate.step`](plates/horology_calibration_plate.step) · [`.stl`](plates/horology_calibration_plate.stl) |

<details>
<summary><b>Individual parts (`parts/` — native B-Rep STEP + STL, all 8/8 valid solids)</b></summary>

<br>

| Part | Qty | Volume | STEP (Fusion / SolidCraft) | STL | Source |
| :--- | :---: | ---: | :--- | :--- | :--- |
| 01 Monolith body (`37T` ring) | `1×` | `82.36 cm³` | [`step`](parts/01_monolith_body.step) | [`stl`](parts/01_monolith_body.stl) | [`01_monolith_body.py`](cad/01_monolith_body.py) |
| 02 Planet gear (`13T`, `3× @ 120°`) | `3×` | `2.59 cm³` ea | [`step`](parts/02_planet_13t.step) | [`stl`](parts/02_planet_13t.stl) | [`02_planet_13t.py`](cad/02_planet_13t.py) |
| 03 Sun gear (`11T`, blind bore, inv.) | `1×` | `0.72 cm³` | [`step`](parts/03_sun_11t.step) | [`stl`](parts/03_sun_11t.stl) | [`03_sun_11t.py`](cad/03_sun_11t.py) |
| 04 Monolith cap (`120` knurls, integral axle) | `1×` | `61.62 cm³` | [`step`](parts/04_monolith_cap.step) | [`stl`](parts/04_monolith_cap.stl) | [`04_monolith_cap.py`](cad/04_monolith_cap.py) |
| 04b AMS flush terracotta dot | `1×` | `0.01 cm³` | [`step`](parts/04b_monolith_cap_dot.step) | [`stl`](parts/04b_monolith_cap_dot.stl) | [`04_monolith_cap.py`](cad/04_monolith_cap.py) |
| 05 Monolith storage dock | `1×` | `66.57 cm³` | [`step`](parts/05_monolith_dock.step) | [`stl`](parts/05_monolith_dock.stl) | [`05_monolith_dock.py`](cad/05_monolith_dock.py) |
| 06 Calibration: PF 3-ear fit ring | `1×` | `24.51 cm³` | [`step`](parts/06_test_feet_ring.step) | [`stl`](parts/06_test_feet_ring.stl) | [`06_test_feet_ring.py`](cad/06_test_feet_ring.py) |
| 07 Calibration: fit test strip (`Ø4.25–4.45` Sun) | `1×` | `53.59 cm³` | [`step`](parts/07_test_fit_coupon.step) | [`stl`](parts/07_test_fit_coupon.stl) | [`07_test_fit_coupon.py`](cad/07_test_fit_coupon.py) |

*Mirrored identically in [`wdt_54mm_planetary_gearbox.scad`](wdt_54mm_planetary_gearbox.scad) (`+0.00%` Sun / `+0.04%` Cap STL delta) with all compile-time clearance assertions passing.*

</details>

<details>
<summary><b>Native SolidCraft CAD (<code>solidcraft/</code> — 8 parametric <code>.sc</code> parts + master assembly w/ ISO hardware)</b></summary>

<br>

Built natively with **SolidCraft `v0.80.0`** (`gear.insert` involute profiles, native `ISO 15` / `ISO 7380-1` hardware, named parameters, PBR appearances, saved `Exploded_Teardown` view, and SMLib interference audit). All 8/8 solids are closed and match CadQuery B-Rep volumes within `-0.01%` to `+1.25%`.

| File | Volume (vs CadQuery) | Contents | Preview |
| :--- | ---: | :--- | :--- |
| [`horology_54mm_assembly.sc`](solidcraft/horology_54mm_assembly.sc) | `2.1 MB` | Full assembly (`+0/+3/+6` clocked), `6810-2RS`, **`3× M3×16`**, `8× N52`, **`10×` needles**, dock, `Exploded_Teardown` | [iso](solidcraft/previews/horology_54mm_assembly.png) · [bottom](solidcraft/previews/horology_54mm_assembly_bottom.png) · [section](solidcraft/previews/horology_54mm_section.png) |
| [`01_monolith_body.sc`](solidcraft/01_monolith_body.sc) | `82.41 cm³` (`+0.07%`) | Seamless `Ø82×32.9` body + native `37T` internal ring | [iso](solidcraft/previews/01_monolith_body.png) |
| [`02_planet_13t.sc`](solidcraft/02_planet_13t.sc) | `2.60 cm³` (`+0.50%`) | `13T` planet (`Ø22.6`, `3× @ 120°` sockets, counterbore) | [iso](solidcraft/previews/02_planet_13t.png) |
| [`03_sun_11t.sc`](solidcraft/03_sun_11t.sc) | `0.73 cm³` (`+1.25%`) | `11T` Sun (`Ø5.0` boss, blind bore, `r = 1.00 mm` socket, inv.) | [iso](solidcraft/previews/03_sun_11t.png) |
| [`04_monolith_cap.sc`](solidcraft/04_monolith_cap.sc) | `61.63 cm³` (`+0.01%`) | Crown w/ `120×` flutes, **integral `Ø4.0×7.5` axle** & `3× Ø2.65` pilots | [iso](solidcraft/previews/04_monolith_cap.png) |
| [`04b_monolith_cap_dot.sc`](solidcraft/04b_monolith_cap_dot.sc) | `0.01 cm³` | Flush terracotta AMS index dot | — |
| [`05_monolith_dock.sc`](solidcraft/05_monolith_dock.sc) | `66.57 cm³` (`-0.01%`) | Storage dock w/ `Ø54` needle well & drain vents | [iso](solidcraft/previews/05_monolith_dock.png) |
| [`06_test_feet_ring.sc`](solidcraft/06_test_feet_ring.sc) | `24.51 cm³` (`-0.00%`) | PF 3-ear calibration fit ring | — |
| [`07_test_fit_coupon.sc`](solidcraft/07_test_fit_coupon.sc) | `53.59 cm³` (`-0.00%`) | Tolerance calibration strip (`Ø4.25–4.45` Sun axle bores) | [iso](solidcraft/previews/07_test_fit_coupon.png) |

*SMLib `inspect.interference` across `42` intersecting pairs reports **zero** unintended gear, axle, housing, magnet, or needle overlaps—only the 4 intentional mechanical engagements (`6810-2RS` inner-race press `35.47 mm³` and `3×` planet `M3×16` pilot bites `9.61 mm³` ea).*

</details>

<details>
<summary><b>Regenerate from parametric source</b></summary>

<br>

Primary B-Rep CAD lives in modular **CadQuery** scripts under [`cad/`](cad/) (shared constants in [`cad/params.py`](cad/params.py), mirrored in [`parameters.csv`](parameters.csv)), mirrored natively in **SolidCraft** via [`scripts/build_solidcraft.py`](scripts/build_solidcraft.py). The original single-file OpenSCAD reference is kept in [`wdt_54mm_planetary_gearbox.scad`](wdt_54mm_planetary_gearbox.scad).

```bash
python3 cad/build_all.py
python3 scripts/build_solidcraft.py
blender --background --python scripts/render_blender.py -- all
```

```text
54mm-portafilter-planetary-wdt-tool/
├── BOM.md                            complete bill of materials w/ Amazon links & filament usage
├── cad/                              modular CadQuery source (1 script/part + build_all.py)
├── parts/                            8 individual B-Rep STEP + STL parts
├── plates/                           Bambu P2S full build + calibration plates (STEP + STL)
├── solidcraft/                       8 native SolidCraft .sc parts + master assembly + previews/
├── scripts/build_solidcraft.py       SolidCraft v0.80.0 parametric builder & interference audit
├── scripts/render_blender.py         headless Blender 4.0 Cycles renderer (real STLs, zero AI)
├── stl/                              OpenSCAD fallback watertight STLs
├── wdt_54mm_planetary_gearbox.scad   OpenSCAD reference assembly
├── parameters.csv                    key dimensions & tolerances
└── docs/images/                      Blender Cycles CAD renders & technical drawings
```

</details>
