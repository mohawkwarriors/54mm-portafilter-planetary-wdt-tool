# Assembly Guide — Horology 54 mm Planetary WDT (`HORO—01`)

Illustrated step-by-step workbench manual for assembling the **Horology 54 mm Planetary WDT** for the **Breville Barista Express (`BES870XL`, stock 2-cup `24.0 mm` basket)**. For hardware sourcing and Amazon links, see [`BOM.md`](BOM.md). For engineering rationale and CAD verification, see [`README.md`](README.md).

<p align="center">
  <img src="docs/images/horology_assembly_kit.jpg" alt="Complete flat-lay assembly kit of Horology WDT on travertine workbench" width="100%">
  <br><sub>Complete kit prior to assembly: printed parts (<code>01</code>–<code>05</code>), <code>6810-2RS</code> bearing, <code>8×</code> N52 magnets, <code>3× M3×16</code> button-head screws, and <code>10×</code> cut <code>29.8 mm</code> needles.</sub>
</p>

## Bench Prep & Tools

| Required | Optional |
| :--- | :--- |
| `2.0 mm` hex key (Allen wrench) | NSF H1 food-safe silicone grease (`Super Lube 93003`) |
| Digital calipers | Standard PTFE plumber's tape (thread anti-backout) |
| Hardened wire cutters (or sacrificial cutters) + safety glasses | `0.4 mm` nozzle cleaning needle (deburr funnels) |
| CA super glue gel + paper towels + IPA | Needlenose pliers (subtle wire kink if socket is loose) |

> **Chemical & safety notes:** Do **not** apply liquid anaerobic Loctite directly to PETG (it can craze printed plastics). Hardened `0.35 mm` spring wire will notch soft electronic flush cutters — wear eye protection and dispose of sharp offcuts safely.

---

## Step-by-Step Instructions

### Step 1 — Clean prints and verify tolerances

<p align="center">
  <img src="docs/images/step_01_prep.jpg" alt="Step 1: cleaned printed parts with calibration ring and test coupon" width="78%">
</p>

1. **Remove PLA support interfaces from `01_monolith_body`:** peel the zero-gap PLA layer from all three internal ledges — ear notches (`Z = 6.0 mm`), rim shelf (`Z = 10.5 mm`), and the bottom lip of the `37T` ring gear (`Z = 19.3 mm`).
2. **Clear needle funnels:** lightly twist a `0.4 mm` nozzle needle (or spare wire tip) through all `10` bottom sockets (`9` planet + `1` Sun) to clear stray seam blobs.
3. **Confirm calibration strip (`07_test_fit_coupon`) fits** before applying glue: smooth running fit on the planet bore (`Ø3.35 mm` nom.) and Sun-axle bore (`Ø4.35 mm` nom.), snug `6810-2RS` bearing seats, and firm friction on the `0.35 mm` wire.

---

### Step 2 — Dry-test and glue the N52 magnets

<p align="center">
  <img src="docs/images/step_02_magnets.jpg" alt="Step 2: inverted body showing vertical flutes with 4 alternating N52 magnets ready to insert" width="78%">
</p>

1. **Measure real disc thickness** with calipers (many nominal `3 mm` N52 discs measure `2.7–2.9 mm`).
2. **Dry-test `4` alternating discs first** on the Breville basket to check breakaway force. If `4` holds securely without shifting the puck on lift-off, stop at `4`; otherwise install all `8`.
3. **Glue from underneath:** place one small drop of CA gel at the top of each vertical flute, push each magnet upward until it sits **`0.10 mm` recessed** above the steel rim face (prevents metal-on-metal scraping), wipe excess glue with IPA, and cure for `~10 min`.

---

### Step 3 — Pre-tap pilot bores and press the `6810-2RS` bearing

<p align="center">
  <img src="docs/images/step_03_bearing_cap.jpg" alt="Step 3: 6810-2RS bearing above monolith body seat and inverted cap with M3 screw pre-tapping one pilot bore" width="78%">
</p>

1. **Pre-tap empty:** thread one `ISO 7380-1 M3×16` screw into each of the `3` outer `Ø2.65 mm` pilot bores on `04_monolith_cap` until resistance rises, then back it completely out. This cuts clean PETG threads without pinching the gears later.
2. **Press outer race into body:** seat the `6810-2RS` evenly into the top pocket of `01_monolith_body` — push on the **outer steel race only**, never on the rubber `2RS` seal or inner race.
3. **Press cap hub into inner race:** align `04_monolith_cap` squarely and press evenly until the `Ø52.4 mm` shoulder bottoms on the inner steel race. Confirm a uniform `0.8 mm` shadow gap around the crown.

---

### Step 4 — Load and clock the planetary train (upside down)

<p align="center">
  <img src="docs/images/step_04_clocking.jpg" alt="Step 4: top-down underside view showing Sun gear on integral axle and 3 clocked planet gears marked with reference dots" width="78%">
</p>

1. Flip the assembled housing and cap **upside down** on a flat mat.
2. *(Optional)* Brush a light film of food-safe silicone grease into the `Ø4.35 mm` Sun blind bore and three `Ø3.35 mm` planet bores. Keep grease out of the needle sockets.
3. **Seat `sun_11t` first** onto the integral `Ø4.0 × 7.5 mm` cap axle with the `Ø5.0 mm` needle boss facing upward.
4. **Drop in all `3×` `planet_13t` gears** through the `Ø52.8 mm` chamber so they mesh simultaneously with the `37T` ring and `11T` Sun.
5. **Clock the planets `+0 / +3 / +6` teeth** (looking straight down at the underside; terracotta dots mark the first needle socket):
   - **Planet 0 (`+0` teeth):** needle hole pointing straight **outward** radially from center.
   - **Planet 1 (`+3` teeth):** rotated **`~20°` CW** of straight outward (~3 teeth off Planet 0).
   - **Planet 2 (`+6` teeth):** rotated **`~37°` CW** of straight outward (~6 teeth off Planet 0).
   - *(Tolerance: `±1` tooth still exceeds `98%` total and `96%` perimeter coverage.)*

---

### Step 5 — Fasten the `3× M3×16` planet screws

<p align="center">
  <img src="docs/images/step_05_screws.jpg" alt="Step 5: two M3x16 screws seated in planet counterbores and third hovering above the remaining planet" width="78%">
</p>

1. Drop the `3× ISO 7380-1 M3×16 mm` button-head screws into the recessed `Ø6.2 × 2.0 mm` counterbores. *(Optional: one thin wrap of PTFE tape on the thread tip to resist backing out.)*
2. Snug each screw gently with the `2.0 mm` hex key until light axial drag begins, then **back off `½ turn`** (`~0.25–0.30 mm` running play). Confirm each head sits `0.35 mm` recessed inside its planet flange.
3. **Spin test before installing needles:** hold the body and turn the crown. All `3` planets should orbit smoothly while the `11T` Sun rotates at `4.36×` crown speed without tight spots or clicking.

---

### Step 6 — Batch-cut and install the `10×` needles

<p align="center">
  <img src="docs/images/step_06_needles.jpg" alt="Step 6: ten uniform 29.8 mm WDT needles pressed into planet and Sun sockets with steel parts dish nearby" width="78%">
</p>

1. Mark a **`29.8 mm` tape stop** on a ruler. Wearing eye protection, cut all `10` stainless `0.35 mm` needles from the **blunt/crimped end** so the factory-rounded tip points downward into the espresso puck.
2. Press `3` needles into each `planet_13t` (`9` total) and `1` into the offset `r = 1.00 mm` socket on `sun_11t` (`10` total). Seat each `3.2 mm` deep (`22.0 mm` below rim, `2.0 mm` above basket floor).
3. **Loose socket?** Pull the wire out, add a subtle `~2°` kink in the top `3 mm` with pliers, and re-insert for glue-free, pull-out-replaceable retention.
4. *(Optional dual-depth tweak — zero CAD change: trim `2–3` outer needles to `~25–26 mm` to rake the upper puck layer.)*

---

### Step 7 — First run and dock check

<p align="center">
  <img src="docs/images/step_07_final.jpg" alt="Step 7: finished Horology WDT seated in matching dock beside realistic Breville 54 mm portafilter" width="78%">
</p>

1. Place the tool into `05_monolith_dock` and confirm all `10` tips clear the well floor (`4.5 mm` margin) with the skirt resting flush.
2. Seat magnetically onto the stock Breville `54 mm` portafilter. Verify the `3` anti-rotation feet straddle the ears without lifting the rim, then rotate **`4–5` full turns** (tracked via the flush terracotta crown dot).

---

## Quick Troubleshooting

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| One tight spot per revolution | Z-seam bump on gear teeth | Re-slice `body`, `planet_13t`, and `sun_11t` with **Random** Z-seam; lightly run a hobby knife/needle file on high spots |
| Planet drags axially | `M3×16` slightly over-tightened | Back off an extra `¼–½ turn` |
| Sun drags on integral axle | Under-clearance or elephant's foot on axle root | Lightly scrape collar seam; re-test `Ø4.25–4.45` bores on `07_test_fit_coupon` and add tiny film of silicone grease |
| Puck jolts on lift-off | Too much magnet force | Use `4` alternating N52 discs instead of `8` |
| Needle pulls out in grounds | Oversized socket bore | Add a subtle `~2°` kink in the top `3 mm` of wire, or re-print planets with `0.05 mm` smaller bore |

*All `10` needles remain pull-out replaceable from underneath without opening the gearbox.*
