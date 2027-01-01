# Bill of Materials (BOM) — Horology 54 mm Planetary WDT (`HORO—01`)

Complete sourcing, filament, printed-part, and tool checklist for building the **Horology 54 mm Planetary WDT** tailored to the **Breville Barista Express (`BES870XL`, stock 2-cup `24.0 mm` deep basket)**.

> **Note on Amazon links:** Links below are **pre-filtered Amazon.com search URLs** using exact engineering specifications so they never go stale or 404 when third-party sellers rotate ASINs. Verify the **Check Before Buying** column on the listing before adding to cart.

---

## 1. Required Off-the-Shelf (OTS) Hardware (Amazon)

| # | Qty | Part | Exact Specification | Check Before Buying | Est. Cost | Amazon Link |
| :-: | :-: | :--- | :--- | :--- | ---: | :--- |
| 1 | **`1`** | **Main Bearing** | `6810-2RS` deep groove ball bearing (`50 × 65 × 7 mm`) | Must be **`2RS` rubber-sealed** (keeps coffee fines out), **ID `50 mm`, OD `65 mm`, width `7 mm`** | ~$8–$14 | [Search Amazon →](https://www.amazon.com/s?k=6810-2RS+bearing+50x65x7mm) |
| 2 | **`3`** | **Planet Retention Screws** | **`M3 × 16 mm` ISO 7380** stainless button-head socket cap (`M3-0.50`, `2.0 mm` hex) | **Button-head ONLY** (`1.65 mm` tall, `Ø5.7 mm` max head) — **NOT** tall DIN 912 socket head (`3.0 mm`)! | ~$6–$8 | [Search Amazon →](https://www.amazon.com/s?k=M3+x+16mm+ISO+7380+button+head+socket+cap+screws+stainless+steel) |
| 3 | **`1`** | **Center Sun Axle Pin** | `Ø3 × 16 mm` (`h6`) 304 stainless steel dowel pin | True **metric `3.0 mm`** (NOT imperial `1/8"` = `3.175 mm`); length `16 mm` | ~$7–$9 | [Search Amazon →](https://www.amazon.com/s?k=3mm+x+16mm+304+stainless+steel+dowel+pins) |
| 4 | **`8`** | **Rim Magnets** | `Ø6 × 3 mm` **N52** neodymium disc magnets (Ni-Cu-Ni) | Confirm **N52 grade** (not N35) and **actual caliper thickness** (`2.7–3.0 mm`) before gluing | ~$8–$12 | [Search Amazon →](https://www.amazon.com/s?k=6x3mm+N52+neodymium+disc+magnets) |
| 5 | **`10`** | **WDT Wire Needles** | `0.35 mm × 40 mm` 304 SS espresso WDT replacement needles (cut to `29.8 mm`) | Standard **`10`-pack** covers a full build (`10` used — buy `20` for spares); **rounded factory tip** on one end; `0.35 mm` dia | ~$5–$9 | [Search Amazon →](https://www.amazon.com/s?k=0.35mm+espresso+WDT+replacement+needles+40mm) |

**Hardware Subtotal (pack prices):** **~$34–$52** *(each pack yields multiple spare screws, pins, and magnets — per-build hardware value is roughly ~$10–$14).*

> **Alternative needles & cutter warning:** If `40 mm` WDT refill packs are low stock, `0.35 mm` 304 stainless acupuncture needles or `0.35 mm` nozzle cleaning needles work if long enough to yield a `29.8 mm` straight segment. **Hardened spring wire will notch soft electronic flush cutters** — use a hardened cable cutter or cheap dedicated sacrificial cutter, wear eye protection, and safely dispose of sharp offcuts.

---

## 2. Adhesives, Lubricants & Consumables

| Status | Item | Spec / Recommendation | Purpose | Est. Cost | Amazon Link |
| :--- | :--- | :--- | :--- | ---: | :--- |
| **Required** | **CA Super Glue Gel** | Thick/gel cyanoacrylate (e.g., Gorilla Super Glue Gel `20 g`) | Permanently retains all **`8×` N52 discs** in vertical flutes (seat `0.10 mm` recessed); optional speck on loose needles | ~$5–$7 | [Search Amazon →](https://www.amazon.com/s?k=Gorilla+Super+Glue+Gel+20g) |
| Optional | **Food-Safe Silicone Grease** | NSF H1 silicone O-ring grease (e.g., Super Lube `93003` `3 oz`) | Tiny film inside the four `Ø3.35 mm` running bores (`3×` planets + `1×` Sun) for silky spin | ~$8–$12 | [Search Amazon →](https://www.amazon.com/s?k=Super+Lube+93003+food+grade+silicone+grease) |
| Optional | **PTFE Tape / Thread Retainer** | Standard plumber's PTFE tape (or clear nail polish) | Gentle friction on `M3×16` threads inside PETG after backing off `½ turn` — **avoid direct liquid Loctite on PETG** | ~$2–$4 | [Search Amazon →](https://www.amazon.com/s?k=PTFE+thread+seal+tape) |
| Optional | **Flush Wire Cutters** | Hardened cable cutter or dedicated sacrificial cutter | Cleanly clips all `10` stainless needles to `29.8 mm` from the **blunt/crimped end** | ~$7–$12 | [Search Amazon →](https://www.amazon.com/s?k=hardened+cable+cutters+micro+wire) |

---

## 3. 3D Printing Filament (Bambu Lab P2S + AMS 2 Pro)

Estimated printed mass assumes `0.4 mm` hardened steel nozzle, `Arachne`, `4` wall loops, `5` top / `5` bottom layers, and `20%` gyroid infill (`~61%` effective fill across `219.0 cm³` tool + dock).

| Role | Material | Color / Finish | Est. Usage | Amazon Link |
| :--- | :--- | :--- | ---: | :--- |
| Primary body, cap, dock | **PETG (matte)** | Matte Charcoal / Obsidian Black | `~128 g` | [Search Amazon →](https://www.amazon.com/s?k=matte+black+PETG+filament+1.75mm) |
| Planet gears (`3× 13T`) | **PETG (matte)** | Slate Gray *(or match primary black)* | `~5 g` | [Search Amazon →](https://www.amazon.com/s?k=matte+gray+PETG+filament+1.75mm) |
| Sun gear (`11T`) + AMS crown dot | **PETG** | Terracotta / Burnt Orange / Copper-Bronze | `~1 g` | [Search Amazon →](https://www.amazon.com/s?k=terracotta+copper+PETG+filament+1.75mm) |
| Zero-gap support interface | **PLA** | Any dry PLA *(AMS interface layer only)* | `<2 g` | [Search Amazon →](https://www.amazon.com/s?k=PLA+filament+1.75mm+basic) |
| Calibration prints (`06` + `07`) | **PLA or PETG** | Scrap / matching dry filament (`~27 min`) | `~48 g` | — |

---

## 4. Printed Parts List (`parts/` & `plates/`)

| Part ID | Name | Qty | CAD Envelope (mm) | Solid Vol. (`cm³`) | Orientation | Supports | Files |
| :---: | :--- | :---: | :--- | ---: | :--- | :--- | :--- |
| `01` | Monolith body (`37T` ring) | `1` | `Ø82.0 × 32.9` | `82.36` | Right-side-up (`0.16 mm`) | **PLA zero-gap** under ledges `Z=6.0`, `10.5`, `19.3` | [STEP](parts/01_monolith_body.step) · [STL](parts/01_monolith_body.stl) |
| `02` | Planet gear (`13T`, `3× @ 120°`) | **`3`** | `Ø22.8 × 10.2` | `2.62` ea | Right-side-up (`0.12 mm`, random seam) | None | [STEP](parts/02_planet_13t.step) · [STL](parts/02_planet_13t.stl) |
| `03` | Sun gear (`11T`, `4.36×`) | `1` | `Ø15.3 × 10.35` | `0.76` | **Upside-down (`0.12 mm`, random seam)** | None | [STEP](parts/03_sun_11t.step) · [STL](parts/03_sun_11t.stl) |
| `04` | Monolith cap (`120` flutes) | `1` | `Ø82.0 × 16.3` | `61.48` | **Hero face down (`0.16 mm`)** | None | [STEP](parts/04_monolith_cap.step) · [STL](parts/04_monolith_cap.stl) |
| `04b` | Flush AMS index dot | `1` | `Ø4.1 × 0.8` | `0.01` | Merged w/ `04` (face down) | None | [STEP](parts/04b_monolith_cap_dot.step) · [STL](parts/04b_monolith_cap_dot.stl) |
| `05` | Monolith storage dock | `1` | `Ø82.0 × 23.0` | `66.57` | Right-side-up (`0.16 mm`) | None | [STEP](parts/05_monolith_dock.step) · [STL](parts/05_monolith_dock.stl) |
| `06` | Calibration: 3-ear PF ring | `1` | `Ø82.0 × 12.5` | `24.51` | Right-side-up | None | [STEP](parts/06_test_feet_ring.step) · [STL](parts/06_test_feet_ring.stl) |
| `07` | Calibration: fit test coupon | `1` | `150.0 × 74.0 × 7.0` | `53.76` | Flat on bed | None | [STEP](parts/07_test_fit_coupon.step) · [STL](parts/07_test_fit_coupon.stl) |

- **Tool total:** `6` printed parts (`5` unique STLs incl. merged dot) · `152.5 cm³` (`~93 g` printed)
- **Full build w/ dock:** `219.0 cm³` (`~133 g` printed) — [`plates/horology_p2s_plate_all.step`](plates/horology_p2s_plate_all.step)
- **Calibration plate:** [`plates/horology_calibration_plate.step`](plates/horology_calibration_plate.step)

---

## 5. Needle Cut Schedule (Single Uniform Length)

All **`10`** needles share **one identical cut length** so you can batch-cut with a simple tape stop on a ruler:

| Carrier | Layout | Needles / Gear | Cut Length | Seated Depth | Protrusion Below Basket Rim |
| :--- | :--- | :---: | ---: | ---: | ---: |
| `3×` Planet `13T` (`02`) | `3× @ 120°`, `r = 10.45 mm` | `3` (`9` total) | **`29.8 mm`** | `3.2 mm` | `22.0 mm` (`2.0 mm` above floor) |
| `1×` Sun `11T` (`03`) | `r = 1.00 mm` (`0°`) — sweeps dead center | `1` (`1` total) | **`29.8 mm`** | `3.2 mm` | `22.0 mm` (`2.0 mm` above floor) |

*Clip from the **blunt/crimped end** so the factory-rounded tip faces down into the espresso puck. **Optional dual-depth tweak (zero CAD change):** trim 2–3 needles to `~25–26 mm` (`17–18 mm` drop) in the exact same sockets to gently rake the upper bed. If any socket prints slightly loose, add a subtle **`~2°` kink** in the top `3 mm` of wire for glue-free, pull-out-replaceable friction lock.*

---

## 6. Tools Needed on the Workbench

- `2.0 mm` hex key (Allen wrench) for `ISO 7380 M3×16` button-head screws
- Digital calipers (verify magnet thickness `2.7–3.0 mm`, dowel `3.0 mm`, and `6810-2RS` press fits)
- Micro flush wire cutters + safety glasses (clipping `0.35 mm` spring wire)
- Paper towels + isopropyl alcohol (wipe excess CA glue & finger oils)
- Optional: `0.4 mm` nozzle needle (deburr tiny bottom seams inside needle bores)
