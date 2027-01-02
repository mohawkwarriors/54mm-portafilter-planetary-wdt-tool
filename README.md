<div align="center">

<sub><code>HORO—01</code> &nbsp;·&nbsp; 54 MM PLANETARY WDT &nbsp;·&nbsp; MECHANICAL &amp; INDUSTRIAL DESIGN</sub>

# Horology 54 mm Planetary WDT

Magnetic epicyclic puck-distribution tool for the Breville Barista Express (`BES870XL`), designed for single-handed operation, zero visible fasteners, and repeatable `0.0 mm` dead-center coverage in five turns.

<sub><b>Status:</b> CAD &amp; kinematic simulation complete (CadQuery · OpenSCAD · SolidCraft) &nbsp;·&nbsp; Pending physical calibration print</sub>

<br>

<img src="docs/images/hero_01_espresso_bar.jpg" alt="Horology 54 mm Planetary WDT seated magnetically on a stock Breville 54 mm portafilter" width="100%">

<sub>Fig. 1 — Matte obsidian PETG with a flush terracotta AMS index dot, seated magnetically on a stock Breville 54 mm (`BES870XL`) portafilter.</sub>

</div>

<br>

<!-- ═══════════════════════════════════════════════════════════════════════ -->
<!-- AT-A-GLANCE SNAPSHOT (30-SECOND HIRING MANAGER / REVIEWER SUMMARY)     -->
<!-- ═══════════════════════════════════════════════════════════════════════ -->

| | |
| :--- | :--- |
| **Envelope & Mass** | `Ø82.0 × 42.7 mm` tool (`~93 g`) · `Ø82.0 × 61.7 mm` docked (`~134 g`) |
| **Mechanism** | `37T` fixed ring · `3× 13T` planets · `11T` Sun (`4.36×` crown speed, `m = 1.20 mm`) |
| **Coverage (5T)** | `99.4%` total · `100.0%` outer `5 mm` perimeter · `0.0 mm` dead center (`10× 29.8 mm` wire) |
| **Part Count** | `6` printed parts (`5` unique STLs) + `4` OTS hardware SKUs · no dowel pins, no glue on gears |
| **DFM & Audit** | `8/8` watertight solids · `0` unintended SolidCraft interferences (`42` pairs checked) |
| **Target Printer** | Bambu Lab P2S + AMS 2 Pro · `0.4 mm` hardened steel nozzle · Textured PEI · Matte PETG |

<table>
  <tr>
    <td width="50%">
      <img src="docs/images/hero_02_docked_profile.jpg" alt="Docked Horology WDT vertical column on oiled walnut" width="100%">
      <br><sub>Fig. 2 — Docked <code>61.7 mm</code> silhouette: dock seam, <code>0.8 mm</code> shadow gap, <code>120</code> vertical micro-knurl flutes.</sub>
    </td>
    <td width="50%">
      <img src="docs/images/hero_03_gearbox_macro.jpg" alt="Macro view into the open 37T / 3x13T / 11T planetary gearbox" width="100%">
      <br><sub>Fig. 3 — Open <code>37T / 3×13T / 11T</code> involute train with matte obsidian ring, slate planets, and terracotta Sun gear.</sub>
    </td>
  </tr>
</table>

<p align="center">
  <sub>
    <a href="#01--problem--constraints">Problem</a> &nbsp;·&nbsp;
    <a href="#02--architecture--decision-trees">Decision Trees</a> &nbsp;·&nbsp;
    <a href="#03--engineering-trade-off-matrix">Trade-Offs</a> &nbsp;·&nbsp;
    <a href="#04--performance--dfm-verification">Verification</a> &nbsp;·&nbsp;
    <a href="#05--assembly-overview">Assembly</a> &nbsp;·&nbsp;
    <a href="#06--print-profile-files--reproducibility">Files</a> &nbsp;·&nbsp;
    <a href="ASSEMBLY.md">ASSEMBLY.md</a> &nbsp;·&nbsp;
    <a href="BOM.md">BOM.md</a>
  </sub>
</p>

---

## 01 — Problem &amp; Constraints

Handheld WDT tools depend on wrist consistency, while most 3D-printed planetary designs leave an untouched perimeter or dead center, rely on binding printed pins, or use twist-lock bayonets that shift grounds on removal.

**Hard design constraints**
- **Machine envelope:** Stock Breville `54 mm` 2-cup basket (`Ø62.5 mm` rim OD, `24.0 mm` depth, `Ø51.0 mm` floor) with 3-ear bayonet lugs (`90° / 210° / 330°` nominal).
- **Printer & nozzle:** Bambu Lab P2S + AMS 2 Pro with a **ferromagnetic `0.4 mm` hardened steel nozzle** (rules out open mid-print magnet pockets without risk of nozzle extraction).
- **Serviceability:** Replaceable `0.35 mm` stainless needles without disassembling the gearbox; low SKU count sourced from standard Amazon hardware.
- **Target outcome:** `≥95%` floor and perimeter coverage in `≤5` crown turns, with no dead center at `(0, 0)` and no visible exterior fasteners or waist seams.

<br>

<p align="center">
  <img src="docs/images/hero_cross_section_realistic.jpg" alt="Realistic Blender Cycles cutaway cross-section of Horology 54 mm Planetary WDT seated on a Breville 54 mm basket" width="100%">
  <br><sub>Fig. 4 — True-to-scale CAD cutaway (<code>Y = 0.00 mm</code>) rendered in Blender Cycles: <code>6810-2RS</code> sealed bearings, vertical N52 flutes, <code>M3×16</code> planet retention, integral <code>Ø4.0 × 7.5 mm</code> Sun axle, and <code>10th</code> Sun needle stopping <code>2.0 mm</code> above the basket floor.</sub>
</p>

<details>
<summary><b>Dimensioned CAD cross-section (Section A–A, all tolerances in mm)</b></summary>

<br>

<p align="center">
  <img src="docs/images/tech_cross_section.png" alt="Dimensioned Section A-A engineering drawing with Detail A integral Sun axle tolerances" width="100%">
</p>

</details>

---

## 02 — Architecture &amp; Decision Trees

### A. Epicyclic Ratio &amp; Sun-Axle Retention
True planetary math balances radial tooth forces across three identical `120°` planets: $Z_r = Z_s + 2Z_p$ (`37 = 11 + 2×13`), $(Z_r + Z_s)/3 = 16 \in \mathbb{Z}$, and $\gcd(37, 13) = 1$.

```mermaid
flowchart TD
    A["Center Sun & planet retention"] --> B{"Need center needle\nto sweep (0, 0)?"}
    B -- "No (accept Ø5.9 mm gap)" --> C["4× identical M3×16 screws\n(planets + center Sun)"]
    B -- "Yes (0.0 mm dead center)" --> D{"Sun axle option"}
    D -- "Separate steel Ø3×16 dowel" --> E["Extra SKU + blind press risk\nin printed PETG cap"]
    D -- "Flat-printed Ø4×16 pin" --> F["Extra printed part +\nvertical assembly step"]
    D -- "Integral Ø4.0×7.5 cap pin" --> G["CHOSEN: Prints vertically\nsupport-free (0 extra SKUs);\nblind Ø4.35 Sun bore leaves\n0.40 mm barrier for r=1.00 needle"]
```

### B. Portafilter Attachment &amp; Magnet Assembly

```mermaid
flowchart TD
    A["Hands-free lock on\nBreville 54 mm rim"] --> B{"Attachment method"}
    B -- "Bayonet twist lugs" --> C["Twisting shifts grounds;\nfussy ear tolerances"]
    B -- "Magnets + 3 solid ear feet" --> D{"Magnet installation"}
    D -- "Mid-print pause pockets" --> E["Rejected: ferromagnetic\n0.4 mm hardened steel nozzle\ncan pull loose N52 discs"]
    D -- "Bottom-entry vertical flutes" --> F["CHOSEN: Slide 4 or 8× N52\nup post-print with CA gel;\n0.10 mm recessed above rim"]
```

### C. Needle Layout &amp; Dead-Center Physics
On a `37T / 13T / 11T` train (`ORBIT_R = 14.40 mm`), reaching `(0, 0)` from a planet requires `r_needle = 14.40 mm`, which swings out to `28.80 mm` and strikes the `25.50 mm` basket wall by `3.30 mm`. Only a needle mounted on the `11T` Sun gear can sweep dead center cleanly.

```mermaid
flowchart TD
    A["Hit ≥95% coverage\nin ≤5 turns"] --> B{"Needle distribution"}
    B -- "17× unclocked (Umikot-style)" --> C["Longer wire cut & assembly;\nmore puck dragging"]
    B -- "9× clocked planets (+0/+3/+6)" --> D["98.7% / 100.0% at 5T,\nbut Ø5.9 mm dead center (~1.3%)"]
    B -- "9× clocked + 1× Sun (r=1.00)" --> E["CHOSEN: 99.4% / 100.0% at 5T;\n0.0 mm dead center;\nall 10 identical 29.8 mm cuts"]
```

---

## 03 — Engineering Trade-Off Matrix

| Subsystem | Chosen Design | Alternatives Evaluated | Primary Driver | Accepted Trade-Off |
| :--- | :--- | :--- | :--- | :--- |
| **Gearbox topology** | `37T / 3×13T / 11T` (`m = 1.20 mm`) | Single-gear carrier; smaller `m = 0.8` module | `1.88 mm` pitch thickness (`~4.7` walls on `0.4 mm` nozzle); `4.36×` Sun speed | Slightly taller `Ø82 mm` outer envelope |
| **Main bearing** | `1× 6810-2RS` (`50×65×7 mm`) | `683ZZ` planet bearings; all-printed bushing | Thin-section sealed race keeps coffee fines out and clears central chamber | `~$8–$14` single largest OTS cost item |
| **Sun axle** | Integral printed `Ø4.0 × 7.5 mm` pin | `Ø3×16` steel dowel; 4th `M3×16` screw | Zero extra SKU; unlocks Sun floor for center needle; `2.92 mm` tooth-root wall | Lower shear/wear limit than steel (mitigated by `0.60 mm` collar & silicone grease) |
| **Planet assembly** | Bottom-up `Ø52.8 mm` chamber + `3× M3×16` | Snap-fit fingers; split waist shell | Eliminates visible waist seam; `Ø51.20 mm` planet sweep clears entry by `0.80 mm/side` | Requires PLA zero-gap support interface on 3 internal body ledges |
| **Magnets** | `4` or `8×` `Ø6×3` N52 in vertical flutes | Embedded pause pockets | Safe on hardened-steel nozzles; lets user tune breakaway force (`4` vs `8`) | Requires one drop of CA gel per magnet |
| **Needle count** | `10× 0.35 × 29.8 mm` uniform cuts | `17×` mixed-length layout | One batch-cut length; fewer parts; `99.4%` coverage by 5T | Standard `10`-pack leaves `0` spares (`20`-pack recommended) |
| **Exterior finish** | Straight `Ø82 mm` cylinder + `120` flutes | Tapered grip; exposed screws | Tactile micro-knurl grip; `0.8 mm` shadow gap hides bearing seam | Slight print-time increase for fine knurl perimeter |

---

## 04 — Performance &amp; DFM Verification

### Kinematic Sweep Coverage
Simulated over the `Ø51.0 mm` Breville 2-cup floor on a `0.25 mm` raster grid (`360` steps/turn, clocked planets `+0 / +3 / +6` teeth, `1×` Sun needle at `r = 1.00 mm`).

<p align="center">
  <img src="docs/images/tech_sweep_coverage.png" alt="Sweep coverage progression at 3, 4, and 5 turns for the clocked 10-needle layout" width="100%">
  <br><sub>Fig. 5 — Coverage progression across 3, 4, and 5 crown turns (<code>r_eff = 1.00 mm</code>). Slate = 9× planet hypotrochoids; terracotta = 4.36× Sun orbit; rose = untouched pixels.</sub>
</p>

| Turns | Total Floor (`r_eff = 1.00 mm`) | Outer `5 mm` Perimeter | Strict (`r_eff = 0.50 mm`) | Dead Center `(0, 0)` |
| :---: | :---: | :---: | :---: | :---: |
| `3` | `99.0%` | `98.8%` | — | Swept |
| `4` *(recommended)* | `99.3%` | `99.8%` | — | Swept |
| `5` *(target)* | **`99.4%`** | **`100.0%`** | `97.3%` / `96.2%` | **`0.0 mm` unswept** |

*The remaining `0.6%` at 5 turns is a narrow `~0.95 mm` annulus near `r ≈ 2.5 mm` between the Sun needle's outer reach (`2.00 mm`) and the planets' inner swing (`2.95 mm`).*

### Exploded Teardown &amp; Print Orientation

<p align="center">
  <img src="docs/images/horology_exploded.jpg" alt="Exploded vertical studio teardown of all printed parts, 6810-2RS bearing, 3x M3x16 screws, 10 needles, and 8 magnets" width="74%">
  <br><sub>Fig. 6 — Complete exploded assembly from the flush terracotta AMS index dot down through the planetary core, <code>3× M3×16</code> screws, <code>8×</code> N52 magnets, and matching dock.</sub>
</p>

| Part | Qty | Envelope (mm) | Print Orientation | Supports | Engineering Rationale |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **01 Monolith body** | `1` | `Ø82.0 × 32.9` | Right-side-up (`0.16 mm`) | PLA zero-gap (`3` ledges) | Keeps `37T` ring gear & `6810-2RS` outer seat concentric |
| **02 Planet gear (`13T`)** | `3` | `Ø22.6 × 10.2` | Right-side-up (`0.12 mm`) | None | Clean teeth, recessed counterbore, `0.35 mm` flat rim outside funnels |
| **03 Sun gear (`11T`)** | `1` | `Ø15.2 × 10.35` | Upside-down (`0.12 mm`) | None | Gear face sits on PEI; `Ø5.0` boss & blind bore grow cleanly upward |
| **04 Cap + `04b` dot** | `1` | `Ø82.0 × 23.8` | Hero face down (`0.16 mm`) | None | Seamless PEI top texture; integral `Ø4.0` axle prints vertically solid |
| **05 Storage dock** | `1` | `Ø82.0 × 23.0` | Right-side-up (`0.16 mm`) | None | `16.0 mm` well clears `11.5 mm` needle overhang (`3` drain vents) |

<details>
<summary><b>Tolerance stack, cross-CAD parity &amp; SolidCraft interference audit</b></summary>

<br>

**Critical clearances &amp; fits**

| Feature / Interface | CAD Value | Margin / Result |
| :--- | :--- | :--- |
| Basket rim seat | `Ø63.00 mm` | `+0.50 mm` diametral slip over `Ø62.5 mm` IMS B62.52 rim |
| Ear slots & barrel bore | `44°` arc · `Ø66.0 mm` | Clears `22 mm` ear chord (`+3.1°`) & `~64 mm` PF barrel |
| N52 flutes (`8×`, `BCD 60.9`) | `Ø6.20 × 3.10 mm` | Est. `~6.05 mm` smooth slide; `0.90 mm` roof; `0.95 mm` inner wall |
| Bottom-up planet chamber | `Ø52.80 mm` | `+0.80 mm/side` clearance around `Ø51.20 mm` planet sweep |
| `6810-2RS` seats | `OD 65.10` · `ID 50.08` · `sh 52.4` | Light outer press; firm inner press; steel-only contact clears `2RS` seal |
| Gear backlash & overlap | `0.10 mm/flank` | `5.85 / 6.00 mm` (`97.5%`) Sun–Planet face overlap |
| `3× M3×16` planet screws | `Ø6.2×2.0` c-bore · `Ø2.65` pilot | `0.35 mm` head recess; `6.70 mm` grip (`~13.4` threads); `1.80 mm` headroom |
| Integral `Ø4.0 × 7.5 mm` axle | `0.60 mm` collar · `0.40 mm` tip ch. | `0.35 mm` above Sun; `0.20 mm` bore-floor gap; `0.40 mm` solid barrier |
| Running bores | `Ø3.35` (planet) · `Ø4.35` (Sun) | Free spin (`2.92 mm` solid wall from Sun bore to `11T` tooth roots) |
| Sun-to-planet flange gap | `Ø5.0` vs `Ø22.6` on `R = 14.4` | `0.65 mm/side` radial clearance |
| Needle spacing & rim | `r = 10.45 mm` (`120°`) | `18.10 mm` pitch; `Ø1.00 mm` entry funnel; `0.35 mm` flat rim |

**Cross-CAD parity &amp; interference check**
- **CadQuery ↔ OpenSCAD STL volume delta:** `03_sun_11t` `+0.00%` (`0.720 cm³` vs `0.720 cm³`), `04_monolith_cap` `+0.04%` (`61.608 cm³` vs `61.583 cm³`), `07_test_fit_coupon` `-0.34%` (`53.59 cm³`).
- **SolidCraft `v0.80.0` SMLib audit:** `8/8` closed solids matching CadQuery B-Rep volumes within `-0.01%` to `+1.25%`. Across `42` intersecting pairs in `horology_54mm_assembly.sc`, `inspect.interference` reports **zero unintended overlaps** — only the `4` intentional engagements (`6810-2RS` inner-race press `35.47 mm³` and `3×` planet `M3×16` pilot bites `9.61 mm³` each).

</details>

---

## 05 — Assembly Overview

The complete illustrated **7-step bench manual** (tools, PLA support removal, magnet breakaway testing, `+0 / +3 / +6` tooth clocking, screw tensioning, batch cutting, and troubleshooting) lives in **[`ASSEMBLY.md`](ASSEMBLY.md)**. Hardware sourcing and Amazon links live in **[`BOM.md`](BOM.md)**.

<p align="center">
  <img src="docs/images/horology_assembly_kit.jpg" alt="Complete flat-lay assembly kit on travertine workbench" width="100%">
  <br><sub>Fig. 7 — Complete printed and off-the-shelf hardware kit prior to bottom-up assembly.</sub>
</p>

<table>
  <tr>
    <td width="25%"><img src="docs/images/step_02_magnets.jpg" alt="Step 2: vertical magnet flutes" width="100%"><br><sub><b>2.</b> Test 4/8 N52 discs</sub></td>
    <td width="25%"><img src="docs/images/step_04_clocking.jpg" alt="Step 4: clocked planet gears" width="100%"><br><sub><b>4.</b> Clock +0/+3/+6 teeth</sub></td>
    <td width="25%"><img src="docs/images/step_06_needles.jpg" alt="Step 6: 10 uniform needles" width="100%"><br><sub><b>6.</b> Press 10× 29.8 mm wire</sub></td>
    <td width="25%"><img src="docs/images/step_07_final.jpg" alt="Step 7: docked tool with portafilter" width="100%"><br><sub><b>7.</b> Dock &amp; PF fit check</sub></td>
  </tr>
</table>

---

## 06 — Print Profile, Files &amp; Reproducibility

Start with the calibration plate (`~27 min` in PLA) to verify ear fit and bore shrinkage before printing the full PETG build.

| Setting | Value |
| :--- | :--- |
| Nozzle / bed | `0.4 mm` hardened steel · Textured PEI |
| Layer height | `0.12 mm` (`planet_13t`, `sun_11t`) · `0.16 mm` (`body`, `cap`, `dock`) |
| Walls & pattern | `Arachne`, `4` loops · `5` top / `5` bottom · **Concentric** top/bottom on gears |
| Z-seam | **Random** on `body`, `planet_13t`, and `sun_11t` (prevents cyclic tooth snag) |
| Infill | `20%` gyroid (teeth and integral `Ø4.0` axle fill solid naturally via `4` walls) |
| Supports | Off everywhere except **PLA zero-gap interface** under the `3` internal body ledges |

| Plate (`256 × 256 mm` Bambu P2S) | Footprint | Min Gap | Downloads |
| :--- | :--- | ---: | :--- |
| Full build (`6` parts + `3×` planet + dot) | `190.3 × 178.0 × 32.9 mm` | `11.2 mm` | [`STEP`](plates/horology_p2s_plate_all.step) · [`STL`](plates/horology_p2s_plate_all.stl) |
| Calibration (`06` ear ring + `07` fit strip) | `150.0 × 173.0 × 12.5 mm` | `17.0 mm` | [`STEP`](plates/horology_calibration_plate.step) · [`STL`](plates/horology_calibration_plate.stl) |

<details>
<summary><b>Individual B-Rep parts (<code>parts/</code> — 8/8 valid STEP &amp; STL solids)</b></summary>

<br>

| Part | Qty | Volume | STEP | STL | CadQuery Source |
| :--- | :---: | ---: | :--- | :--- | :--- |
| `01` Monolith body (`37T` ring) | `1` | `82.36 cm³` | [`step`](parts/01_monolith_body.step) | [`stl`](parts/01_monolith_body.stl) | [`01_monolith_body.py`](cad/01_monolith_body.py) |
| `02` Planet gear (`13T`, `3× @ 120°`) | `3` | `2.59 cm³` ea | [`step`](parts/02_planet_13t.step) | [`stl`](parts/02_planet_13t.stl) | [`02_planet_13t.py`](cad/02_planet_13t.py) |
| `03` Sun gear (`11T`, blind bore, inv.) | `1` | `0.72 cm³` | [`step`](parts/03_sun_11t.step) | [`stl`](parts/03_sun_11t.stl) | [`03_sun_11t.py`](cad/03_sun_11t.py) |
| `04` Monolith cap (integral axle) | `1` | `61.62 cm³` | [`step`](parts/04_monolith_cap.step) | [`stl`](parts/04_monolith_cap.stl) | [`04_monolith_cap.py`](cad/04_monolith_cap.py) |
| `04b` Flush terracotta AMS dot | `1` | `0.01 cm³` | [`step`](parts/04b_monolith_cap_dot.step) | [`stl`](parts/04b_monolith_cap_dot.stl) | [`04_monolith_cap.py`](cad/04_monolith_cap.py) |
| `05` Storage dock | `1` | `66.57 cm³` | [`step`](parts/05_monolith_dock.step) | [`stl`](parts/05_monolith_dock.stl) | [`05_monolith_dock.py`](cad/05_monolith_dock.py) |
| `06` Calibration: 3-ear PF ring | `1` | `24.51 cm³` | [`step`](parts/06_test_feet_ring.step) | [`stl`](parts/06_test_feet_ring.stl) | [`06_test_feet_ring.py`](cad/06_test_feet_ring.py) |
| `07` Calibration: fit strip (`Ø4.25–4.45` Sun) | `1` | `53.59 cm³` | [`step`](parts/07_test_fit_coupon.step) | [`stl`](parts/07_test_fit_coupon.stl) | [`07_test_fit_coupon.py`](cad/07_test_fit_coupon.py) |

*Mirrored in [`wdt_54mm_planetary_gearbox.scad`](wdt_54mm_planetary_gearbox.scad) with compile-time clearance assertions.*

</details>

<details>
<summary><b>Native SolidCraft CAD (<code>solidcraft/</code> — 8 parametric <code>.sc</code> parts + master assembly)</b></summary>

<br>

| File | Size / Vol. (Δ vs CQ) | Contents | Previews |
| :--- | ---: | :--- | :--- |
| [`horology_54mm_assembly.sc`](solidcraft/horology_54mm_assembly.sc) | `2.1 MB` | Full clocked assembly, `6810-2RS`, `3× M3×16`, `8× N52`, `10×` needles, dock, `Exploded_Teardown` | [iso](solidcraft/previews/horology_54mm_assembly.png) · [bottom](solidcraft/previews/horology_54mm_assembly_bottom.png) · [section](solidcraft/previews/horology_54mm_section.png) |
| [`01_monolith_body.sc`](solidcraft/01_monolith_body.sc) | `82.41 cm³` (`+0.07%`) | Body + native `37T` ring | [iso](solidcraft/previews/01_monolith_body.png) |
| [`02_planet_13t.sc`](solidcraft/02_planet_13t.sc) | `2.60 cm³` (`+0.50%`) | `13T` planet + c-bore + `3×` sockets | [iso](solidcraft/previews/02_planet_13t.png) |
| [`03_sun_11t.sc`](solidcraft/03_sun_11t.sc) | `0.73 cm³` (`+1.25%`) | `11T` Sun + blind bore + `r = 1.00` socket | [iso](solidcraft/previews/03_sun_11t.png) |
| [`04_monolith_cap.sc`](solidcraft/04_monolith_cap.sc) | `61.63 cm³` (`+0.01%`) | Crown + `120×` flutes + integral `Ø4.0` axle | [iso](solidcraft/previews/04_monolith_cap.png) |
| [`04b_monolith_cap_dot.sc`](solidcraft/04b_monolith_cap_dot.sc) | `0.01 cm³` | Flush terracotta index dot | — |
| [`05_monolith_dock.sc`](solidcraft/05_monolith_dock.sc) | `66.57 cm³` (`-0.01%`) | Dock + needle well + vents | [iso](solidcraft/previews/05_monolith_dock.png) |
| [`06_test_feet_ring.sc`](solidcraft/06_test_feet_ring.sc) | `24.51 cm³` (`-0.00%`) | PF 3-ear fit ring | — |
| [`07_test_fit_coupon.sc`](solidcraft/07_test_fit_coupon.sc) | `53.59 cm³` (`-0.00%`) | Tolerance strip (`Ø4.25–4.45` Sun bores) | [iso](solidcraft/previews/07_test_fit_coupon.png) |

</details>

<details>
<summary><b>Regenerate from parametric source &amp; repository layout</b></summary>

<br>

```bash
python3 cad/build_all.py
python3 scripts/build_solidcraft.py
blender --background --python scripts/render_blender.py -- all
blender --background --python scripts/render_assembly_and_cutaway.py -- all
```

```text
54mm-portafilter-planetary-wdt-tool/
├── ASSEMBLY.md                             illustrated 7-step bench manual & troubleshooting
├── BOM.md                                  Amazon OTS hardware, filament mass & cut schedule
├── parameters.csv                          single-source-of-truth dimensions & tolerances
├── cad/                                    modular CadQuery B-Rep generators (build_all.py)
├── parts/                                  8 exported STEP + STL individual solids
├── plates/                                 Bambu Lab P2S build & calibration plates
├── solidcraft/                             native SolidCraft .sc parts, assembly & previews/
├── scripts/build_solidcraft.py             SolidCraft v0.80.0 builder & interference audit
├── scripts/render_blender.py               Cycles hero, docked, macro, exploded & kit renders
├── scripts/render_assembly_and_cutaway.py  Cycles boolean cutaway & 7 assembly step renders
├── stl/                                    OpenSCAD reference watertight STLs
├── wdt_54mm_planetary_gearbox.scad         OpenSCAD mirror w/ compile-time assertions
└── docs/images/                            real-CAD Cycles renders & vector diagrams
```

</details>

---

## 07 — Known Limitations &amp; Next Validation Steps

- **Catalog portafilter geometry:** Ear angles (`90° / 210° / 330°`), chord (`22 mm`), and rim OD (`62.5 mm`) follow published IMS B62.52 / Breville specs. Caliper verification on a physical `BES870XL` portafilter via `06_test_feet_ring` is required before locking final tolerances.
- **Nozzle-specific bore calibration:** `Ø0.55 mm` needle sockets, `Ø2.65 mm` `M3` pilots, `Ø3.35 mm` planet bores, and `Ø4.35 mm` Sun blind bore must be confirmed on `07_test_fit_coupon` for individual PETG shrinkage.
- **Long-term wear on printed Sun axle:** The integral `Ø4.0 mm` PETG pin trades steel durability for zero extra SKUs. Post-print cycle testing will verify creep and backlash stability under dry vs. silicone-greased operation.
