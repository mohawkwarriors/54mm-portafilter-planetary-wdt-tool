"""Render 3 cohesive, Swiss-editorial SVG-to-PNG engineering decision trees for README.md.

Matches the exact visual language of docs/images/tech_cross_section.png and
docs/images/tech_sweep_coverage.png (obsidian #181A1D, slate #465C6E, vetiver #2F6F58,
terracotta #C85A3A, crisp hairlines, monospace eyebrows, generous whitespace).

Outputs (2x Retina PNGs):
  - docs/images/tech_tree_01_axle.png
  - docs/images/tech_tree_02_magnets.png
  - docs/images/tech_tree_03_needles.png
"""

import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "docs", "images")
TMP_DIR = os.path.join(ROOT, ".tmp_trees")
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(TMP_DIR, exist_ok=True)

W = 1520
H_DEFAULT = 430

STYLE = """
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  background: #FFFFFF;
  font-family: -apple-system, BlinkMacSystemFont, "Inter", "Helvetica Neue", Arial, sans-serif;
  color: #181A1D;
  overflow: hidden;
  -webkit-font-smoothing: antialiased;
}
.mono {
  font-family: ui-monospace, SFMono-Regular, "JetBrains Mono", Menlo, Monaco, monospace;
}
"""


def marker_defs():
    return """
    <defs>
      <marker id="arrMute" viewBox="0 0 10 10" refX="8.2" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
        <path d="M 1 1.5 L 8.5 5 L 1 8.5" fill="none" stroke="#9AA4B0" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
      </marker>
      <marker id="arrWin" viewBox="0 0 10 10" refX="8.2" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
        <path d="M 1 1.5 L 8.5 5 L 1 8.5" fill="none" stroke="#2F6F58" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
      </marker>
      <marker id="arrDark" viewBox="0 0 10 10" refX="8.2" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
        <path d="M 1 1.5 L 8.5 5 L 1 8.5" fill="none" stroke="#3E4752" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
      </marker>
    </defs>
    """


def header(eyebrow, title, right_note, width=W, pad=56):
    return f"""
    <text x="{pad}" y="40" class="mono" font-size="10.8" font-weight="600" fill="#68727E" letter-spacing="1.4">{eyebrow}</text>
    <text x="{pad}" y="69" font-size="22" font-weight="700" fill="#181A1D" letter-spacing="-0.35">{title}</text>
    <text x="{width - pad}" y="69" text-anchor="end" class="mono" font-size="10.8" fill="#5D6773">{right_note}</text>
    <line x1="{pad}" y1="84" x2="{width - pad}" y2="84" stroke="#181A1D" stroke-width="1.2"/>
    """


def pill(x, y, text, bg, fg, align="left", pad_x=10, h=19, fs=9.2):
    w = max(46, len(text) * (fs * 0.67) + pad_x * 2)
    rx = x if align == "left" else (x - w if align == "right" else x - w / 2)
    return f"""
    <rect x="{rx:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="{h/2:.1f}" fill="{bg}"/>
    <text x="{rx + w/2:.1f}" y="{y + h/2 + 3.1:.1f}" text-anchor="middle" class="mono" font-size="{fs}" font-weight="700" fill="{fg}" letter-spacing="0.4">{text}</text>
    """


def node_root(x, y, w, h, eyebrow, title, sub_lines):
    cx = x + w / 2
    subs = "".join(
        f'<text x="{x+20}" y="{y + 68 + i * 17}" font-size="11.5" fill="#B9C1CA">{ln}</text>'
        for i, ln in enumerate(sub_lines)
    )
    return f"""
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#181A1D"/>
    <text x="{x+20}" y="{y+26}" class="mono" font-size="9.6" font-weight="600" fill="#C85A3A" letter-spacing="1.1">{eyebrow}</text>
    <text x="{x+20}" y="{y+48}" font-size="15.2" font-weight="700" fill="#FFFFFF" letter-spacing="-0.15">{title}</text>
    {subs}
    """


def node_gate(x, y, w, h, eyebrow, title, sub=""):
    sub_svg = f'<text x="{x+w/2}" y="{y+h-15}" text-anchor="middle" font-size="10.8" fill="#5D6773">{sub}</text>' if sub else ""
    ty = y + h / 2 + (0 if sub else 4) - (6 if sub else 0)
    return f"""
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#F4F6F8" stroke="#8C96A2" stroke-width="1.35"/>
    <text x="{x+w/2}" y="{y+21}" text-anchor="middle" class="mono" font-size="9.2" font-weight="700" fill="#465C6E" letter-spacing="0.9">{eyebrow}</text>
    <text x="{x+w/2}" y="{ty+8:.1f}" text-anchor="middle" font-size="13.2" font-weight="700" fill="#181A1D">{title}</text>
    {sub_svg}
    """


def node_option(x, y, w, h, title, line1, line2="", badge="REJECTED", win=False, accent_dot=False):
    if win:
        fill, stroke, sw = "#F2F9F6", "#2F6F58", "1.9"
        t_col, s_col = "#14261F", "#38564B"
        b_bg, b_fg = "#DCEFE7", "#1A5B44"
    else:
        fill, stroke, sw = "#FAFBFC", "#DDE2E7", "1.1"
        t_col, s_col = "#363E47", "#68727E"
        b_bg, b_fg = "#F4E7E4", "#A4462B"

    dot_svg = ""
    tx = x + 16
    if accent_dot:
        dot_svg = f'<circle cx="{x+20}" cy="{y+23}" r="4.0" fill="#C85A3A"/>'
        tx = x + 31

    l2 = f'<text x="{x+16}" y="{y+64}" font-size="11.0" fill="{s_col}">{line2}</text>' if line2 else ""
    return f"""
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>
    {dot_svg}
    <text x="{tx}" y="{y+27}" font-size="13.0" font-weight="700" fill="{t_col}" letter-spacing="-0.1">{title}</text>
    {pill(x + w - 12, y + 12.5, badge, b_bg, b_fg, align="right", pad_x=8, h=18, fs=8.4)}
    <text x="{x+16}" y="{y+48}" font-size="11.1" fill="{s_col}">{line1}</text>
    {l2}
    """


def ortho_path(pts, color="#9AA4B0", sw="1.35", marker="arrMute", r=10, dash=""):
    """Build a crisp rounded orthogonal SVG polyline through [(x,y), ...]."""
    d = [f"M {pts[0][0]:.1f},{pts[0][1]:.1f}"]
    for i in range(1, len(pts) - 1):
        p0, p1, p2 = pts[i - 1], pts[i], pts[i + 1]
        dx1, dy1 = p1[0] - p0[0], p1[1] - p0[1]
        dx2, dy2 = p2[0] - p1[0], p2[1] - p1[1]
        l1 = max(1e-6, (dx1 * dx1 + dy1 * dy1) ** 0.5)
        l2 = max(1e-6, (dx2 * dx2 + dy2 * dy2) ** 0.5)
        cr = min(r, l1 / 2.0, l2 / 2.0)
        a = (p1[0] - dx1 / l1 * cr, p1[1] - dy1 / l1 * cr)
        b = (p1[0] + dx2 / l2 * cr, p1[1] + dy2 / l2 * cr)
        d.append(f"L {a[0]:.1f},{a[1]:.1f} Q {p1[0]:.1f},{p1[1]:.1f} {b[0]:.1f},{b[1]:.1f}")
    d.append(f"L {pts[-1][0]:.1f},{pts[-1][1]:.1f}")
    da = f'stroke-dasharray="{dash}"' if dash else ""
    mk = f'marker-end="url(#{marker})"' if marker else ""
    return f'<path d="{" ".join(d)}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {da} {mk}/>'


def edge_label(x, y, text, color="#5D6773", bg="#FFFFFF", fs=9.5):
    w = len(text) * (fs * 0.62) + 12
    return f"""
    <rect x="{x - w/2:.1f}" y="{y - 9:.1f}" width="{w:.1f}" height="17" rx="4" fill="{bg}"/>
    <text x="{x:.1f}" y="{y + 3:.1f}" text-anchor="middle" class="mono" font-size="{fs}" font-weight="600" fill="{color}">{text}</text>
    """


def render_html_to_png(name, html_body, height=H_DEFAULT):
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
    body {{ width: {W}px; height: {height}px; }}
    {STYLE}
    </style></head><body>{html_body}</body></html>"""
    hp = os.path.join(TMP_DIR, f"{name}.html")
    out = os.path.join(OUT_DIR, f"{name}.png")
    with open(hp, "w") as f:
        f.write(html)
    r = subprocess.run([
        "google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox",
        "--hide-scrollbars", "--force-device-scale-factor=2",
        f"--window-size={W},{height}",
        f"--screenshot={out}", f"file://{hp}",
    ], capture_output=True, text=True)
    sz = os.path.getsize(out) if os.path.exists(out) else 0
    print(f"[{name}] rc={r.returncode} size={sz//1024} KB -> {out}")


# -----------------------------------------------------------------------------
# TREE A — Sun-Axle & Gearbox Retention
# -----------------------------------------------------------------------------
def tree_01_axle():
    h = 440
    svg = [marker_defs(), header(
        "HORO—01  ·  DECISION TREE A  ·  RETENTION & AXLE",
        "Sun-Axle & Gearbox Retention Architecture",
        "Goal: 0.0 mm dead center + minimum OTS SKU count",
    )]

    # Col 1: Root (x=56..296)
    svg.append(node_root(56, 198, 244, 114, "PROBLEM", "Retain 3×13T & 11T Sun", [
        "Bottom-up Ø52.8 mm chamber",
        "Zero exterior fasteners / seam",
    ]))

    # Col 2: Gate 1 (x=366..610)
    svg.append(ortho_path([(300, 255), (362, 255)], "#3E4752", "1.5", "arrDark"))
    svg.append(node_gate(366, 208, 244, 94, "GATE 01", "Sweep dead center?", "r = 0.00 mm inside Ø51.0 mm floor"))

    # Upper branch from Gate 1 -> Option 1 (4× M3×16)
    svg.append(ortho_path([(488, 208), (488, 146), (1054, 146)], "#9AA4B0", "1.35", "arrMute"))
    svg.append(edge_label(660, 146, "NO  ·  ACCEPT Ø5.9 MM GAP", "#7D5A50"))

    # Lower branch from Gate 1 -> Gate 2 (x=690..930)
    svg.append(ortho_path([(610, 255), (686, 255)], "#2F6F58", "1.85", "arrWin"))
    svg.append(edge_label(648, 236, "YES", "#1A5B44"))
    svg.append(node_gate(690, 212, 240, 86, "GATE 02", "Sun axle method?", "Must clear r = 1.00 mm needle"))

    # Col 4: 4 Option Cards (x=1058..1464, w=406)
    # 1. 4× M3×16 (y=108..184)
    svg.append(node_option(1058, 108, 406, 76,
        "4× identical M3×16 screws",
        "Blocks Sun floor center — leaves Ø5.9 mm unswept core (~1.3%).",
        "Used in earlier rev; superseded to hit 0.0 mm dead center.",
        badge="REJECTED", win=False))

    # 2. Steel Ø3×16 dowel (y=198..274)
    svg.append(ortho_path([(930, 236), (1054, 236)], "#9AA4B0", "1.35", "arrMute"))
    svg.append(node_option(1058, 198, 406, 76,
        "Separate steel Ø3×16 dowel pin",
        "Adds 1 extra OTS SKU and requires blind press into PETG cap.",
        "Higher assembly risk if bore prints slightly tight or loose.",
        badge="REJECTED", win=False))

    # 3. Flat-printed Ø4×16 pin (y=288..364)
    svg.append(ortho_path([(930, 268), (994, 268), (994, 326), (1054, 326)], "#9AA4B0", "1.35", "arrMute"))
    svg.append(node_option(1058, 288, 406, 76,
        "Flat-printed Ø4×16 removable pin",
        "Stronger along layer lines, but adds an extra printed part.",
        "Still needs a tight blind socket inside monolith_cap.",
        badge="RUNNER-UP", win=False))

    # 4. Integral Ø4.0×7.5 cap pin (y=378..460 -> adjust height? Let's bump h to 480)
    svg.append(ortho_path([(930, 286), (972, 286), (972, 418), (1054, 418)], "#2F6F58", "1.95", "arrWin"))
    svg.append(node_option(1058, 378, 406, 80,
        "Integral Ø4.0 × 7.5 mm cap axle",
        "Prints vertically support-free; 0 extra parts or OTS SKUs.",
        "0.60 mm collar · 0.40 mm barrier above r = 1.00 mm Sun needle.",
        badge="SELECTED", win=True, accent_dot=True))

    svg.append(f'<text x="56" y="468" class="mono" font-size="10.0" fill="#68727E">Note: 3× outer ISO 7380-1 M3×16 button-head screws retain planets from below (6.70 mm PETG grip · 1.80 mm pilot headroom).</text>')
    render_html_to_png("tech_tree_01_axle", f'<svg width="{W}" height="492" viewBox="0 0 {W} 492">{"".join(svg)}</svg>', height=492)


# -----------------------------------------------------------------------------
# TREE B — Portafilter Attachment & Magnet Assembly
# -----------------------------------------------------------------------------
def tree_02_magnets():
    h = 398
    svg = [marker_defs(), header(
        "HORO—01  ·  DECISION TREE B  ·  ATTACHMENT & DFM",
        "Portafilter Locking & Magnet Seating Strategy",
        "Constraint: Bambu Lab P2S ferromagnetic 0.4 mm hardened steel nozzle",
    )]

    # Col 1: Root
    svg.append(node_root(56, 178, 250, 114, "REQUIREMENT", "Hands-Free Rim Lock", [
        "Hold handle flat on table;",
        "spin crown without tipping",
    ]))

    # Col 2: Gate 1
    svg.append(ortho_path([(306, 235), (374, 235)], "#3E4752", "1.5", "arrDark"))
    svg.append(node_gate(378, 188, 244, 94, "GATE 01", "Attachment style?", "Must not disturb espresso puck"))

    # Upper reject: Twist bayonet
    svg.append(ortho_path([(500, 188), (500, 146), (1054, 146)], "#9AA4B0", "1.35", "arrMute"))
    svg.append(edge_label(686, 146, "MECHANICAL TWIST", "#7D5A50"))
    svg.append(node_option(1058, 108, 406, 76,
        "Bayonet twist-lock lugs",
        "Twisting on and off jostles grounds and spills fines on counter.",
        "Tightly sensitive to portafilter ear thickness variation.",
        badge="REJECTED", win=False))

    # Lower path -> Gate 2: Magnet insertion
    svg.append(ortho_path([(622, 235), (694, 235)], "#2F6F58", "1.85", "arrWin"))
    svg.append(edge_label(658, 216, "MAGNETIC", "#1A5B44"))
    svg.append(node_gate(698, 192, 244, 86, "GATE 02", "Insert N52 discs?", "8× Ø6×3 mm · BCD 60.9 mm"))

    # Middle reject: Mid-print pause pockets
    svg.append(ortho_path([(942, 224), (1054, 224)], "#9AA4B0", "1.35", "arrMute"))
    svg.append(node_option(1058, 198, 406, 76,
        "Embedded mid-print pause pockets",
        "Ferromagnetic hardened-steel nozzle can pull loose N52 discs.",
        "Also locks magnet strength permanently inside body print.",
        badge="REJECTED", win=False))

    # Winning bottom path: Vertical flutes
    svg.append(ortho_path([(942, 256), (994, 256), (994, 326), (1054, 326)], "#2F6F58", "1.95", "arrWin"))
    svg.append(node_option(1058, 288, 406, 78,
        "Post-print vertical flutes + CA gel",
        "Zero nozzle hazard; user dry-tests 4 vs 8 discs for breakaway feel.",
        "0.10 mm recessed above steel rim · 3 solid ear feet block torque.",
        badge="SELECTED", win=True))

    svg.append(f'<text x="56" y="382" class="mono" font-size="10.0" fill="#68727E">Note: Magnets carry vertical hold only; 3 solid 120° anti-rotation feet straddle PF ears (44° arc, +3.1° margin) to react crown torque.</text>')
    render_html_to_png("tech_tree_02_magnets", f'<svg width="{W}" height="{h}" viewBox="0 0 {W} {h}">{"".join(svg)}</svg>', height=h)


# -----------------------------------------------------------------------------
# TREE C — Needle Layout & Dead-Center Physics
# -----------------------------------------------------------------------------
def tree_03_needles():
    h = 414
    svg = [marker_defs(), header(
        "HORO—01  ·  DECISION TREE C  ·  COVERAGE PHYSICS",
        "Needle Layout & Dead-Center Elimination",
        "Target: ≥95% total & perimeter coverage in ≤5 turns · Ø51.0 mm floor",
    )]

    # Col 1: Root
    svg.append(node_root(56, 178, 250, 114, "PHYSICS CONSTRAINT", "Why Planets Miss (0, 0)", [
        "ORBIT_R = 14.40 mm → reaching",
        "center swings out to R = 28.80 mm",
        "(crashes 3.30 mm past R=25.5 wall)",
    ]))

    # Col 2: Gate 1
    svg.append(ortho_path([(306, 235), (366, 235)], "#3E4752", "1.5", "arrDark"))
    svg.append(node_gate(370, 188, 230, 94, "GATE 01", "Optimize needle count?", "Minimize drag + single cut length"))

    # Top reject: 17× unclocked
    svg.append(ortho_path([(485, 188), (485, 146), (1054, 146)], "#9AA4B0", "1.35", "arrMute"))
    svg.append(edge_label(686, 146, "17× UNCLOCKED", "#7D5A50"))
    svg.append(node_option(1058, 108, 406, 76,
        "17× needles (Umikot-style baseline)",
        "41% more wire cuts, higher puck drag, and mixed cut lengths.",
        "Redundant overlapping tracks when planets share identical phase.",
        badge="REJECTED", win=False))

    # Continue -> Gate 2: Sun needle?
    svg.append(ortho_path([(600, 235), (702, 235)], "#2F6F58", "1.85", "arrWin"))
    svg.append(edge_label(651, 214, "+0 / +3 / +6", "#1A5B44", fs=9.0))
    svg.append(node_gate(706, 192, 236, 86, "GATE 02", "Add 11T Sun needle?", "Only gear able to sweep (0, 0)"))

    # Middle reject: 9× clocked only
    svg.append(ortho_path([(942, 224), (1054, 224)], "#9AA4B0", "1.35", "arrMute"))
    svg.append(node_option(1058, 198, 406, 76,
        "9× clocked planets only (no Sun)",
        "Reaches 98.7% / 100.0% at 5T with 1 spare in a 10-pack.",
        "Leaves a Ø5.9 mm unswept core (~1.3% of basket floor).",
        badge="REJECTED", win=False))

    # Winning bottom: 9× clocked + 1× Sun @ r = 1.00 mm
    svg.append(ortho_path([(942, 256), (994, 256), (994, 326), (1054, 326)], "#2F6F58", "1.95", "arrWin"))
    svg.append(node_option(1058, 288, 406, 80,
        "9× clocked + 1× Sun (r = 1.00 mm)",
        "99.4% total · 100.0% perim at 5T · 0.0 mm dead center.",
        "All 10 identical 29.8 mm cuts · 97.3% / 96.2% at strict r_eff=0.50.",
        badge="SELECTED", win=True, accent_dot=True))

    svg.append(f'<text x="56" y="396" class="mono" font-size="10.0" fill="#68727E">Result: Only a ~0.95 mm hairline ring near r ≈ 2.5 mm remains unswept (0.6% of floor area) at r_eff = 1.00 mm, 0.25 mm raster grid.</text>')
    render_html_to_png("tech_tree_03_needles", f'<svg width="{W}" height="{h}" viewBox="0 0 {W} {h}">{"".join(svg)}</svg>', height=h)


def main():
    tree_01_axle()
    tree_02_magnets()
    tree_03_needles()


if __name__ == "__main__":
    main()
