<div align="center">

<sub><code>HORO—01</code> &nbsp;·&nbsp; 54 MM PLANETARY EDITION &nbsp;·&nbsp; INDUSTRIAL DESIGN CASE STUDY</sub>

# Horology 54 mm Planetary WDT

A seamless, magnetic planetary puck-distribution tool tailored to the Breville Barista Express (`BES870XL`).<br>
True `37T / 13T / 11T` epicyclic gearbox, **`99.4%` coverage (`100.0%` perimeter) in 5 turns** with just **`10` needles**, bottom-up captive assembly.

<br>

<img src="docs/images/hero_01_espresso_bar.jpg" alt="Horology 54 mm Planetary WDT seated on a brushed stainless Breville 54 mm portafilter" width="100%">

<sub>Fig. 1 — Matte obsidian PETG with a single flush terracotta AMS index dot, seated magnetically on a stock Breville 54 mm portafilter.</sub>

</div>

<br>

| | |
| :--- | :--- |
| **Dimensions** | `Ø82.0 × 42.7 mm` tool · `Ø82.0 × 61.7 mm` docked column |
| **Material** | Matte PETG (`152.5 cm³` / `~93 g` tool · `219.0 cm³` / `~133 g` with dock) |
| **Gearbox** | `37T` fixed ring · `3× 13T` identical planets · `11T` Sun (`4.36×` speed) |
| **Coverage** | **`99.0% / 98.8%`** (3T) · **`99.3% / 99.8%`** (4T) · **`99.4% / 100.0%`** (**5T**, outer `5 mm` band) |
| **Needles** | **`10× 0.35 × 29.8 mm`** identical cuts (`3×`/planet @ `120°` + `1×` Sun) |
| **Parts** | `6` printed parts (`5` unique STLs) + `4` small Amazon OTS hardware SKUs |
| **Assembly** | Bottom-up captive: `8×` N52 magnets (CA) · `3× M3×16` screws · `1×` dowel |
| **Supports** | None on gears, cap & dock · PLA zero-gap interface only under rim shelf |
| **Printer** | Bambu Lab P2S + AMS 2 Pro · `0.4 mm` hardened steel nozzle · Textured PEI |
| **Files** | [`BOM.md`](BOM.md) · [`plates/`](plates/) · [`parts/`](parts/) · [`cad/`](cad/) (B-Rep **STEP + STL**) |

---

## 01 — Brief

Handheld WDT tools are inconsistent, and most geared alternatives either miss the basket perimeter, bind on cheap printed pins, or require clumsy bayonet twist-locks that spill grounds on the counter.

The goal was a calm, monolithic desk object—free of visible fasteners or waist seams—that snaps magnetically onto the stock Breville 54 mm rim, locks against rotation with three solid ear feet, and sweeps **>99%** of the puck floor in just four effortless turns of the crown.

<br>

<p align="center">
  <img src="docs/images/tech_cross_section.png" alt="True-to-scale CAD cross-section showing magnet flutes, bottom-up planet clearance, M3 retention, and Sun gear cradle" width="100%">
  <br><sub>Fig. 2 — Verified Section A–A cross-section showing vertical magnet flutes, M3×16 button-head retention, and the Detail A Sun gear cradle.</sub>
</p>

---

## 02 — Approach

Three decisions shaped everything else.

1. **Balance the forces with true epicyclic math.** Satisfying $Z_r = Z_s + 2Z_p$ (`37 = 11 + 2×13`), $(Z_r + Z_s)/3 = 16 \in \mathbb{Z}$, and $\gcd(37,13) = 1$ cancels radial load across three identical `120°` planets while spinning the bronze-accented `11T` Sun gear **`4.36×` faster** than the cap through the center of the puck.
2. **Design for bottom-up captive assembly.** Planets sweep `Ø51.60 mm`—wider than the `Ø42.30 mm` ring gear tip bore—so the chamber stays open underneath (`Ø52.80 mm`) and `3× M3×16` screws retain all planets cleanly from below while cradling the `11T` Sun teeth with **no screw at center**.
3. **Clocked 10-needle layout, one uniform cut.** Using **`3` needles @ `120°`** on each identical planet (`r = 10.45 mm`, `18.10 mm` spacing) and **clocking the three planets `+0 / +3 / +6` teeth** turns three redundant orbits into `9` fully interlaced hypotrochoids—reaching **`99.4%` total / `100.0%` perimeter** in **5 turns** (`99.0% / 98.8%` in 3T!) alongside `1` center Sun needle (`r = 1.00 mm`). All **`10` needles** share the exact same **`29.8 mm` cut** from standard `40 mm` WDT wire. All `8×` N52 discs slide up vertical flutes **after printing** to clear the Bambu P2S ferromagnetic hardened steel nozzle.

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
  <img src="docs/images/tech_sweep_coverage.png" alt="Sweep coverage progression at 3, 4, and 5 turns for the clocked 3x @ 120 deg (10-needle) layout" width="100%">
  <br><sub>Fig. 5 — Clocked `3× @ 120°` (`10` needles, `+0/+3/+6` teeth) sweep across the `Ø51.0 mm` floor (`r_eff = 1.00 mm`, `0.25 mm` grid): <strong>99.0% / 98.8%</strong> (3 turns) → <strong>99.3% / 99.8%</strong> (4 turns) → <strong>99.4% / 100.0%</strong> (5 turns).</sub>
</p>

---

## 04 — Details

<p align="center">
  <img src="docs/images/horology_exploded.jpg" alt="Exploded vertical studio teardown of all printed parts, 6810-2RS bearing, M3 screws, dowel pin, needles, and magnets" width="76%">
  <br><sub>Fig. 6 — Exploded assembly from the flush terracotta AMS dot down through the planetary core, `8×` N52 magnets, and matching storage dock.</sub>
</p>

| Part | Qty | Size (mm) | Print orientation | Why |
| :--- | :---: | :--- | :--- | :--- |
| **01 Monolith body** | `1×` | `Ø82.0 × 32.9` | Right-side-up | Keeps the `37T` ring gear and `6810-2RS` outer seat concentric. Needs **PLA zero-gap interface** under ear notches (`Z=6.0`), rim shelf (`Z=10.5`), and **37T ring base (`Z=19.3`)**. |
| **02 Planet gear (`13T`)** | **`3×`** | `Ø22.8 × 10.2` | Right-side-up (`0.12 mm`, random seam) | Zero supports. Clean `m = 1.20` teeth, `Ø6.2×2.0 mm` recessed M3 counterbore, and **`3` bottom needle funnels @ `120°`** (`Ø1.00 mm`, `0.20 mm` flat rim margin). |
| **03 Sun gear (`11T`)** | `1×` | `Ø15.3 × 10.35` | **Upside-down (`0.12 mm`, random seam)** | `11T` gear sits flat on Textured PEI so the smaller `Ø5.0 mm` needle flange prints straight upward with zero supports (`0.12 mm` gives 3+ solid barrier layers!). |
| **04 Monolith cap + dot** | `1×` | `Ø82.0 × 16.3` | **Hero face down** | Textures the top face seamlessly on PEI while fusing the flush `Ø4.2 mm` terracotta index dot as one AMS object. |
| **05 Monolith dock** | `1×` | `Ø82.0 × 23.0` | Right-side-up | Zero supports. `16.0 mm` deep well clears `11.5 mm` needle overhang with `3` dust-drain vents. |

<details>
<summary><b>Joinery, tolerances &amp; verification audit (20/20 PASS)</b></summary>

<br>

| Feature / Joint | CAD Value | Margin / Result |
| :--- | :--- | :--- |
| Basket rim bore | `Ø63.00 mm` | `+0.50 mm` slip over `Ø62.5 mm` IMS B62.52 rim |
| PF barrel bore & ear slots | `Ø66.0 mm` · `44°` | Clears `~64 mm` barrel & `22 mm` ear chord (`+3.1°`) |
| Magnet pockets (`8×` vertical flutes) | `Ø6.20 × 3.10 mm` (`BCD 60.9`) | Est. `~6.05 mm` smooth slide · `0.90 mm` roof · `0.95 mm` inner wall |
| Planet chamber entry | `Ø52.80 mm` | Clears `Ø51.60 mm` planet sweep (`+0.60 mm/side`) |
| `6810-2RS` bearing seats | `OD 65.10` · `ID 50.08` · `sh 52.4` | Light outer press · firm inner hub press · steel-only contact (clears `2RS` seal) |
| Gear backlash & Sun-Planet mesh | `0.10 mm/flank` | `5.85 / 6.00 mm` (`97.5%`) axial overlap · `0` tooth collisions |
| `3× M3×16` planet retention | `Ø6.2×2.0` c-bore · `Ø2.65` pilot | `0.35 mm` head recess · `6.70 mm` grip (`~13.4` turns) · `1.80 mm` headroom |
| Running bores (`Sun` + `3× Planets`) | `Ø3.35 mm` | Est. `~3.20 mm` free spin vs `2.98 mm` M3 screw & `3.00 mm` dowel |
| `11T` Sun cradle (no screw) | `+0.15 mm` axial gap | `4.65 mm` radial shelf on `3×` planet flanges |
| Center dowel (`Ø3×16 mm` `h6`) | `Ø2.95` press · `6.75` blind bore | `0.20 mm` tip clearance · `0.40 mm` solid barrier above sockets |
| Cap-to-Sun / Planet axial clearance | `Z_asm = 15.90 mm` | `0.95 mm` above Sun · `1.10 mm` above planets |
| Planet needle spacing (`3× @ 120°`) | `r = 10.45 mm` | `18.10 mm` pitch (`17.10 mm` web) · `0.20 mm` flat rim outside funnel |
| Sun needle margin (`1× @ 0°`) | `r = 1.00 mm` | Sweeps dead center `(0,0)` · `0.82 mm` solid rim margin on `Ø5.0` boss |
| Mesh watertightness | `8/8` STLs | `open = 0` · `non_manifold = 0` · `zmin = 0.000` · `9/9` 3D sweeps clear |

</details>

<details>
<summary><b>Off-the-shelf hardware BOM (Amazon) — full checklist in <code>BOM.md</code></b></summary>

<br>

| Qty | Item | Spec | Amazon Link | Est. Cost |
| :---: | :--- | :--- | :--- | ---: |
| `1` | Main bearing | `6810-2RS` (`50×65×7 mm`) · rubber-sealed, light press | [Search Amazon →](https://www.amazon.com/s?k=6810-2RS+bearing+50x65x7mm) | ~$8–$14 |
| `3` | Button-head screws | **`M3 × 16 mm` ISO 7380** (`2.0 mm` hex — *NOT tall DIN 912 socket head!*) | [Search Amazon →](https://www.amazon.com/s?k=M3+x+16mm+ISO+7380+button+head+socket+cap+screws+stainless+steel) | ~$6–$8 |
| `1` | Dowel pin | `Ø3 × 16 mm` (`h6`) 304 SS · center Sun axle | [Search Amazon →](https://www.amazon.com/s?k=3mm+x+16mm+304+stainless+steel+dowel+pins) | ~$7–$9 |
| `8` | Disc magnets | `Ø6 × 3 mm` N52 · vertical flutes + CA glue | [Search Amazon →](https://www.amazon.com/s?k=6x3mm+N52+neodymium+disc+magnets) | ~$8–$12 |
| `10` | WDT wire | `0.35 × 29.8 mm` · **all 10 identical cuts** (`10`-pack works; `20+` for spares) | [Search Amazon →](https://www.amazon.com/s?k=0.35mm+espresso+WDT+replacement+needles+40mm) | ~$5–$9 |

Also on hand: [CA super glue gel](https://www.amazon.com/s?k=Gorilla+Super+Glue+Gel+20g) (mandatory for the `8×` magnets — measure real magnet thickness with calipers first and seat `0.10 mm` recessed if discs run `2.7–2.9 mm`), optional [food-safe silicone grease (`Super Lube 93003`)](https://www.amazon.com/s?k=Super+Lube+93003+food+grade+silicone+grease) for the four `Ø3.35 mm` bores, optional `0.4 mm` nozzle needle to clear tiny bore seams, and optional [PTFE tape](https://www.amazon.com/s?k=PTFE+thread+seal+tape) or clear nail polish on the M3 threads. See [`BOM.md`](BOM.md) for the complete bill of materials including filament, tools, and printed part volumes. *(Avoid direct liquid anaerobic Loctite on printed plastics. Use hardened cable cutters or sacrificial flush cutters—spring wire notches soft jaws—and clip from the blunt end so the factory rounded tip faces down; wear eye protection.)*

</details>

---

## 05 — Assembly

<p align="center">
  <img src="docs/images/horology_assembly_kit.jpg" alt="Complete flat-lay assembly kit of Horology WDT on travertine workbench showing 3-hole planet gears and empty magnet flutes" width="100%">
  <br><sub>Fig. 7 — Complete printed and OTS hardware layout before bottom-up assembly. Note the `3`-hole `120°` pattern on the inverted `planet_13t` gear, single Sun funnel, `10` identical needles, and empty magnet flutes.</sub>
</p>

1. **Test & seat the magnets.** Dry-insert **`4` alternating** `Ø6×3 mm` N52 discs first to test magnetic breakaway on your basket—if you prefer softer lift-off without jolting the puck, glue only those `4`; otherwise slide all `8` straight up the vertical flutes with **one drop of CA gel** behind each. Confirm they sit `0.10 mm` recessed above the steel rim face and wipe away excess glue.
2. **Pre-tap & fit the crown.** Before mounting the cap, **thread an `M3×16` screw into each of the `3` outer pilot bores once empty** until resistance rises, then back out (cuts clean PETG threads without pinching gears). Light-press the `6810-2RS` bearing evenly into the top seat of `monolith_body`, press the single `Ø3×16 mm` dowel pin into the **center** `Ø2.95 mm` blind bore of `monolith_cap`, then press the `Ø50.08 mm` cap hub into the inner steel race of the `6810-2RS`.
3. **Load & clock the planetary train (upside down).** Flip the housing over. Lightly grease the four `Ø3.35 mm` running bores. Drop `sun_11t` onto the center dowel (`11T` teeth facing into the ring cavity), then slide all **`3×` identical `planet_13t`** gears straight down through the `Ø52.8 mm` chamber. **Clock the planets `+0 / +3 / +6` teeth** (looking from below: align Planet 0 with one needle pointing straight **OUT**, Planet 1 rotated **`~20°` CW** of outward, and Planet 2 rotated **`~37°` CW**—even `±1` tooth off still exceeds **`98.1%` total / `95.2%` perimeter**!).
4. **Fasten & add the `10` needles.** Install `3× M3×16 mm` **ISO 7380 button-head** screws from underneath: snug gently until a planet starts to drag, then **back off `½ turn` (`~0.25–0.30 mm` spin play)**. Spin the crown to confirm smooth `4.36×` Sun whirl, then press all **`10× 29.8 mm`** needles into the bottom funnels (`3×`/planet @ `120°` + `1×` Sun). *(If a bore feels slightly loose, put a subtle **`~2°` kink** in the top `3 mm` of wire for glue-free, pull-out-replaceable retention. Optional dual-depth tweak: cut 2–3 needles to `~25–26 mm` in the same sockets to rake the upper bed.)*

*All 10 needles remain pull-out replaceable from underneath without disassembling the gearbox.*

---

## 06 — Print &amp; Files

Start with the two calibration prints (`~27 min` total in PLA) before printing the full PETG build.

| Setting | Value |
| :--- | :--- |
| Nozzle / bed | `0.4 mm` hardened steel · Textured PEI |
| Layer height | `0.12 mm` (`planet_13t`, **`sun_11t`**) · `0.16 mm` (`body`, `cap`, `dock`) |
| Walls & patterns | `Arachne`, `4` loops · `5` top / `5` bottom · **Concentric** top/bottom on gears |
| Z-seam | **Random** on `monolith_body`, `planet_13t` & `sun_11t` (prevents periodic tooth snagging) |
| Infill | `20%` gyroid (`100%` concentric on gear teeth naturally via `4` walls) |
| Supports | Off everywhere except **PLA zero-gap support interface** inside `monolith_body` under **all 3 ledges**: ear notches (`Z=6.0`), rim shelf (`Z=10.5`), and `37T` ring gear base (`Z=19.3`) |
| Filament | Dry matte obsidian PETG + terracotta/bronze PETG accent |

**Ready-to-slice plates (`256 × 256 mm` Bambu Lab P2S).** Import `.step` into Bambu Studio, OrcaSlicer, Fusion 360, or SolidCraft to keep curves exact; use `.stl` as a fallback.

| Plate | Bed footprint | Min gap | File |
| :--- | :--- | ---: | :--- |
| Full build (all 6 parts + 3× planet + dot) | `190.4 × 178.0 × 32.9 mm` | `11.2 mm` | [`horology_p2s_plate_all.step`](plates/horology_p2s_plate_all.step) · [`.stl`](plates/horology_p2s_plate_all.stl) |
| Calibration (`test_feet_ring` + `test_fit_coupon`) | `150.0 × 173.0 × 12.5 mm` | `17.0 mm` | [`horology_calibration_plate.step`](plates/horology_calibration_plate.step) · [`.stl`](plates/horology_calibration_plate.stl) |

<details>
<summary><b>Individual parts (`parts/` — native B-Rep STEP + STL, all 8/8 valid solids)</b></summary>

<br>

| Part | Qty | Volume | STEP (Fusion / SolidCraft) | STL | Source |
| :--- | :---: | ---: | :--- | :--- | :--- |
| 01 Monolith body (`37T` ring) | `1×` | `82.36 cm³` | [`step`](parts/01_monolith_body.step) | [`stl`](parts/01_monolith_body.stl) | [`01_monolith_body.py`](cad/01_monolith_body.py) |
| 02 Planet gear (`13T`, `3× @ 120°`) | `3×` | `2.62 cm³` ea | [`step`](parts/02_planet_13t.step) | [`stl`](parts/02_planet_13t.stl) | [`02_planet_13t.py`](cad/02_planet_13t.py) |
| 03 Sun gear (`11T`, `1× @ 1.00`, inv.) | `1×` | `0.76 cm³` | [`step`](parts/03_sun_11t.step) | [`stl`](parts/03_sun_11t.stl) | [`03_sun_11t.py`](cad/03_sun_11t.py) |
| 04 Monolith cap (`120` knurls) | `1×` | `61.48 cm³` | [`step`](parts/04_monolith_cap.step) | [`stl`](parts/04_monolith_cap.stl) | [`04_monolith_cap.py`](cad/04_monolith_cap.py) |
| 04b AMS flush terracotta dot | `1×` | `0.01 cm³` | [`step`](parts/04b_monolith_cap_dot.step) | [`stl`](parts/04b_monolith_cap_dot.stl) | [`04_monolith_cap.py`](cad/04_monolith_cap.py) |
| 05 Monolith storage dock | `1×` | `66.57 cm³` | [`step`](parts/05_monolith_dock.step) | [`stl`](parts/05_monolith_dock.stl) | [`05_monolith_dock.py`](cad/05_monolith_dock.py) |
| 06 Calibration: PF 3-ear fit ring | `1×` | `24.51 cm³` | [`step`](parts/06_test_feet_ring.step) | [`stl`](parts/06_test_feet_ring.stl) | [`06_test_feet_ring.py`](cad/06_test_feet_ring.py) |
| 07 Calibration: fit test strip | `1×` | `53.76 cm³` | [`step`](parts/07_test_fit_coupon.step) | [`stl`](parts/07_test_fit_coupon.stl) | [`07_test_fit_coupon.py`](cad/07_test_fit_coupon.py) |

*OpenCascade B-Rep volume matches [`wdt_54mm_planetary_gearbox.scad`](wdt_54mm_planetary_gearbox.scad) within `-0.02%` to `+0.19%`. All 16/16 analytical interference & bottom-up insertion sweeps = `0.000000 mm³`.*

</details>

<details>
<summary><b>Native SolidCraft CAD (<code>solidcraft/</code> — 8 parametric <code>.sc</code> parts + master assembly w/ ISO hardware)</b></summary>

<br>

Built natively with **SolidCraft `v0.80.0`** (`gear.insert` involute profiles, native `ISO 15` / `ISO 7380-1` / `ISO 8734` hardware, named parameters, PBR appearances, saved `Exploded_Teardown` view, and SMLib interference audit). All 8/8 solids are closed and match CadQuery B-Rep volumes within `-0.01%` to `+1.32%`.

| File | Volume (vs CadQuery) | Contents | Preview |
| :--- | ---: | :--- | :--- |
| [`horology_54mm_assembly.sc`](solidcraft/horology_54mm_assembly.sc) | `2.2 MB` | Full assembly (`+0/+3/+6` clocked), `6810-2RS`, `3× M3×16`, `Ø3×16` dowel, `8× N52`, `10×` needles, dock, `Exploded_Teardown` | [iso](solidcraft/previews/horology_54mm_assembly.png) · [bottom](solidcraft/previews/horology_54mm_assembly_bottom.png) · [section](solidcraft/previews/horology_54mm_section.png) |
| [`01_monolith_body.sc`](solidcraft/01_monolith_body.sc) | `82.41 cm³` (`+0.07%`) | Seamless `Ø82×32.9` body + native `37T` internal ring | [iso](solidcraft/previews/01_monolith_body.png) |
| [`02_planet_13t.sc`](solidcraft/02_planet_13t.sc) | `2.63 cm³` (`+0.49%`) | `13T` planet (`3× @ 120°` sockets, counterbore) | [iso](solidcraft/previews/02_planet_13t.png) |
| [`03_sun_11t.sc`](solidcraft/03_sun_11t.sc) | `0.77 cm³` (`+1.32%`) | `11T` Sun (`1× @ r=1.00 mm`, print orientation) | [iso](solidcraft/previews/03_sun_11t.png) |
| [`04_monolith_cap.sc`](solidcraft/04_monolith_cap.sc) | `61.47 cm³` (`-0.01%`) | Crown w/ `120×` Leica flutes & `Ø2.65` pilot bores | [iso](solidcraft/previews/04_monolith_cap.png) |
| [`04b_monolith_cap_dot.sc`](solidcraft/04b_monolith_cap_dot.sc) | `0.01 cm³` | Flush terracotta AMS index dot | — |
| [`05_monolith_dock.sc`](solidcraft/05_monolith_dock.sc) | `66.57 cm³` (`-0.01%`) | Storage dock w/ `Ø54` needle well & drain vents | [iso](solidcraft/previews/05_monolith_dock.png) |
| [`06_test_feet_ring.sc`](solidcraft/06_test_feet_ring.sc) | `24.51 cm³` (`-0.00%`) | PF 3-ear calibration fit ring | — |
| [`07_test_fit_coupon.sc`](solidcraft/07_test_fit_coupon.sc) | `53.76 cm³` (`-0.00%`) | Tolerance calibration strip | [iso](solidcraft/previews/07_test_fit_coupon.png) |

*SMLib `inspect.interference` across `40` intersecting pairs reports **zero** unintended gear, housing, magnet, or needle overlaps—only the 5 intentional mechanical engagements (`6810-2RS` inner-race press `35.47 mm³`, `3× M3×16` self-tapping pilot bite `9.61 mm³` ea, and `Ø3×16` dowel press `1.80 mm³`).*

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
