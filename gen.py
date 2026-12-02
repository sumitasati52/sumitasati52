#!/usr/bin/env python3
"""
Sumit Asati - profile README asset generator.

Run:  python gen.py
Writes every SVG used by README.md into ./assets/

Everything is self-hosted and animated with plain SVG (SMIL + CSS), so the
README never depends on a third-party image service. Edit the config block
below, re-run the script, commit the new files in assets/.
"""
import html
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "assets"
OUT.mkdir(exist_ok=True)

# =====================================================================
#  CONFIG - edit freely, then run `python gen.py`
# =====================================================================
NAME = "SUMIT ASATI"
TAGLINE = "PYTHON DEVELOPER  \u00b7  DATA ENTHUSIAST"
TYPING_LINES = [
    "Hi, I'm Sumit Asati",
    "Python Developer | Data Enthusiast",
    "Turning messy data into clean visuals",
    "Building Streamlit apps & dashboards",
    "Always learning, always shipping",
]

# (label, category-color-key, tower height). Height = how often I reach for it.
SKYLINE = [
    ("Python", "lang", 255), ("Jupyter", "lang", 205), ("C", "lang", 150), ("C++", "lang", 170),
    ("NumPy", "data", 195), ("Pandas", "data", 225),
    ("Matplotlib", "viz", 170), ("Plotly", "viz", 160), ("Streamlit", "viz", 185),
    ("Git", "tool", 140), ("GitHub", "tool", 150),
]

# rows of the 2D capability stack: (title, color key, [chips], dashed?)
STACK = [
    ("LANGUAGES", "lang", ["Python", "C", "C++", "Jupyter Notebook"], False),
    ("DATA & ANALYSIS", "data", ["NumPy", "Pandas", "Data Cleaning", "EDA"], False),
    ("VISUALIZATION & APPS", "viz", ["Matplotlib", "Plotly", "Streamlit"], False),
    ("WORKFLOW", "tool", ["Git", "GitHub", "GitHub Actions", "VS Code"], False),
    ("LEARNING NEXT", "learn", ["Machine Learning", "Advanced Python", "DSA", "System Design"], True),
]

# three orbits for the galaxy: (orbit title, color key, [nodes])
GALAXY = [
    ("LANGUAGES", "lang", ["Python", "C", "C++"]),
    ("DATA & VISUALS", "data", ["NumPy", "Pandas", "Matplotlib", "Plotly"]),
    ("APPS & WORKFLOW", "tool", ["Streamlit", "Jupyter", "Git", "GitHub"]),
]

# roadmap: (title, subtitle, status)  status: done | now | next
ROADMAP = [
    ("Python Core", "syntax \u00b7 OOP \u00b7 files", "done"),
    ("Data Analysis", "NumPy \u00b7 Pandas", "done"),
    ("Visualize & Ship", "Plotly \u00b7 Streamlit", "done"),
    ("Machine Learning", "models \u00b7 evaluation", "now"),
    ("DSA & Systems", "C++ \u00b7 design basics", "next"),
]

# trophy cabinet - snapshot values, update whenever you like
TROPHIES = [
    ("45", "COMMITS", "total commits", "lang"),
    ("19", "DAY STREAK", "longest streak", "viz"),
    ("51", "CONTRIBUTIONS", "since Dec 2025", "data"),
    ("3", "LANGUAGES", "Python \u00b7 C \u00b7 C++", "tool"),
    ("5", "DATA TOOLS", "NumPy \u00b7 Pandas \u00b7 +3", "learn"),
]

# what's being shipped: (title, stack, status, color key, icon)
SHIPPING = [
    ("Data Dashboards", "Streamlit \u00b7 Plotly \u00b7 Pandas", "ACTIVE", "tool", "bars"),
    ("Notebook Experiments", "Jupyter \u00b7 NumPy \u00b7 Matplotlib", "ACTIVE", "tool", "book"),
    ("Problem Solving", "C \u00b7 C++ \u00b7 Python", "ONGOING", "learn", "code"),
    ("Machine Learning Path", "Python \u00b7 ML fundamentals", "LEARNING", "data", "nodes"),
]

PIXEL_WORD = "SUMIT ASATI"
FOOTER_TEXT = "Built with curiosity  \u00b7  Powered by Python  \u00b7  Thanks for visiting"

# =====================================================================
#  Palette + helpers
# =====================================================================
BG0, BG1 = "#0b0b16", "#16112e"
PANEL, LINE = "#0f0f1f", "#2a2548"
PURPLE, VIOLET, CYAN = "#bf94ff", "#7c3aed", "#22d3ee"
PINK, GREEN, AMBER = "#f472b6", "#34d399", "#fbbf24"
TEXT, MUTED = "#e5e7eb", "#9ca3af"
COL = {"lang": PURPLE, "data": CYAN, "viz": PINK, "tool": GREEN, "learn": AMBER}

FONT = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', 'DejaVu Sans Mono', monospace"
SANS = "'Segoe UI', system-ui, -apple-system, 'Helvetica Neue', Arial, sans-serif"


def esc(s):
    return html.escape(str(s), quote=True)


def _rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _hex(r, g, b):
    return "#%02x%02x%02x" % (round(r), round(g), round(b))


def mix(a, b, t):
    ra, rb = _rgb(a), _rgb(b)
    return _hex(*[x + (y - x) * t for x, y in zip(ra, rb)])


def lighten(c, t):
    return mix(c, "#ffffff", t)


def darken(c, t):
    return mix(c, "#000000", t)


def wrap(w, h, body, defs="", css="", label=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">\n'
        f"<defs>{defs}</defs>\n<style>{css}</style>\n{body}\n</svg>\n"
    )


def save(name, svg):
    (OUT / name).write_text(svg, encoding="utf-8")
    print(f"  wrote assets/{name:<16} {len(svg) / 1024:6.1f} KB")


def timeline(events, total):
    """Build discrete SMIL values/keyTimes strings from [(t, value), ...]."""
    ev = []
    for t, v in sorted(events, key=lambda e: e[0]):
        if ev and abs(ev[-1][0] - t) < 1e-6:
            ev[-1] = (t, v)
        else:
            ev.append((t, v))
    if ev[0][0] > 0:
        ev.insert(0, (0, ev[0][1]))
    if ev[-1][0] < total:
        ev.append((total, ev[-1][1]))
    kts = ";".join(f"{min(t / total, 1):.5f}" for t, _ in ev)
    vals = ";".join(str(v) for _, v in ev)
    return vals, kts


# =====================================================================
#  1. banner.svg
# =====================================================================
def banner():
    W, H = 1200, 320
    rnd = random.Random(7)
    stars = "".join(
        f'<circle cx="{rnd.randint(10, W - 10)}" cy="{rnd.randint(10, H - 10)}" r="{rnd.choice([0.8, 1, 1.4])}" fill="#fff">'
        f'<animate attributeName="opacity" values="0.1;0.85;0.1" dur="{rnd.uniform(2, 5):.1f}s" '
        f'begin="-{rnd.uniform(0, 4):.1f}s" repeatCount="indefinite"/></circle>'
        for _ in range(70)
    )

    def net(xs, flip):
        counts, cy, gap = [4, 5, 4], 152, 38
        pts = []
        for x, n in zip(xs, counts):
            pts.append([(x, cy + (i - (n - 1) / 2) * gap) for i in range(n)])
        edges, k = "", 0
        for a, b in zip(pts, pts[1:]):
            for p in a:
                for q in b:
                    edges += f'<line x1="{p[0]}" y1="{p[1]:.1f}" x2="{q[0]}" y2="{q[1]:.1f}" stroke="{PURPLE}" stroke-opacity="0.16"/>'
                    if k % 3 == 0:
                        d = rnd.uniform(0, 2)
                        edges += (
                            f'<line class="flow" style="animation-delay:-{d:.1f}s" x1="{p[0]}" y1="{p[1]:.1f}" '
                            f'x2="{q[0]}" y2="{q[1]:.1f}" stroke="{CYAN}" stroke-opacity="0.8" stroke-width="1.4"/>'
                        )
                    k += 1
        nodes = ""
        for layer in pts:
            for (x, y) in layer:
                d = rnd.uniform(0, 3)
                nodes += (
                    f'<circle cx="{x}" cy="{y:.1f}" r="5" fill="{BG0}" stroke="{PURPLE}" stroke-width="1.6">'
                    f'<animate attributeName="stroke" values="{PURPLE};{CYAN};{PURPLE}" dur="3s" begin="-{d:.1f}s" repeatCount="indefinite"/></circle>'
                )
        return edges + nodes

    bars = ""
    for i in range(51):
        x = 252 + i * 14
        d, dl = rnd.uniform(1.6, 3.4), rnd.uniform(0, 2.5)
        hgt = rnd.randint(18, 46)
        bars += f'<rect class="b" style="animation-duration:{d:.1f}s;animation-delay:-{dl:.1f}s" x="{x}" y="{302 - hgt}" width="8" height="{hgt}" rx="2" fill="url(#gbar)"/>'

    defs = f"""
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG0}"/><stop offset="0.55" stop-color="{BG1}"/><stop offset="1" stop-color="#0c1a2e"/></linearGradient>
<linearGradient id="gname" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{PURPLE}"/><stop offset="0.5" stop-color="{CYAN}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<linearGradient id="gbd" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{VIOLET}"/><stop offset="0.5" stop-color="{CYAN}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<linearGradient id="gbar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{CYAN}" stop-opacity="0.7"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0.1"/></linearGradient>
<linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CYAN}" stop-opacity="0"/><stop offset="0.5" stop-color="#fff"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></linearGradient>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#fff" stroke-opacity="0.045"/></pattern>
<filter id="glow" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>
<clipPath id="ulc"><rect x="330" y="228" width="540" height="16"/></clipPath>
<clipPath id="card"><rect width="{W}" height="{H}" rx="18"/></clipPath>
"""
    css = """
.flow{stroke-dasharray:4 14;animation:dash 2s linear infinite}
@keyframes dash{to{stroke-dashoffset:-36}}
.b{transform-box:fill-box;transform-origin:50% 100%;animation:eq 2.4s ease-in-out infinite alternate}
@keyframes eq{from{transform:scaleY(.25)}to{transform:scaleY(1)}}
"""
    body = f"""
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<rect width="{W}" height="{H}" fill="url(#grid)"/>
{stars}
{bars}
{net([58, 118, 178], False)}
{net([1142, 1082, 1022], True)}
<text x="118" y="66" text-anchor="middle" font-family="{FONT}" font-size="10" fill="{MUTED}" textLength="104">INPUT LAYER</text>
<text x="1082" y="66" text-anchor="middle" font-family="{FONT}" font-size="10" fill="{MUTED}" textLength="116">OUTPUT LAYER</text>
<text x="600" y="98" text-anchor="middle" font-family="{FONT}" font-size="14" fill="{CYAN}" fill-opacity="0.85" textLength="236" lengthAdjust="spacing">// DATA.PROFILE  v1.0</text>
<text x="600" y="170" text-anchor="middle" font-family="{FONT}" font-size="72" font-weight="800" fill="{VIOLET}" opacity="0.55" filter="url(#glow)" textLength="540" lengthAdjust="spacingAndGlyphs">{esc(NAME)}</text>
<text x="600" y="170" text-anchor="middle" font-family="{FONT}" font-size="72" font-weight="800" fill="url(#gname)" textLength="540" lengthAdjust="spacingAndGlyphs">{esc(NAME)}</text>
<text x="600" y="212" text-anchor="middle" font-family="{FONT}" font-size="20" fill="{PURPLE}" textLength="560" lengthAdjust="spacing">{esc(TAGLINE)}</text>
<rect x="330" y="235" width="540" height="2" rx="1" fill="#3a2f66"/>
<g clip-path="url(#ulc)"><rect y="233" width="150" height="6" fill="url(#sweep)"><animate attributeName="x" from="180" to="870" dur="3.2s" repeatCount="indefinite"/></rect></g>
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="url(#gbd)" stroke-width="1.6"/>
"""
    save("banner.svg", wrap(W, H, body, defs, css, f"{NAME} banner"))


# =====================================================================
#  2. divider.svg
# =====================================================================
def divider():
    W, H = 1200, 28
    defs = f"""
<linearGradient id="dl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0"/><stop offset="0.5" stop-color="{PURPLE}"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></linearGradient>
<radialGradient id="dg"><stop offset="0" stop-color="#fff"/><stop offset="0.4" stop-color="{CYAN}"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
"""
    body = f"""
<rect x="60" y="13" width="1080" height="2" rx="1" fill="url(#dl)"/>
<g transform="translate(600 14)"><rect x="-7" y="-7" width="14" height="14" fill="{BG0}" stroke="{PURPLE}" stroke-width="1.5" transform="rotate(45)"><animateTransform attributeName="transform" type="rotate" from="45" to="405" dur="12s" repeatCount="indefinite"/></rect><circle r="2.5" fill="{CYAN}"/></g>
<circle r="9" fill="url(#dg)"><animateMotion dur="7s" repeatCount="indefinite" path="M 70 14 H 1130"/></circle>
"""
    save("divider.svg", wrap(W, H, body, defs, "", "divider"))


# =====================================================================
#  3. typing.svg  (self-hosted typewriter)
# =====================================================================
def typing():
    W, H, FS = 1200, 64, 24
    CW = FS * 0.6
    DT, HOLD, GAP = 0.06, 1.9, 0.35
    wins, t = [], 0.0
    for line in TYPING_LINES:
        n = len(line)
        wins.append((t, n))
        t += n * DT + HOLD + GAP
    T = round(t, 2)
    defs, body = "", ""
    for k, (line, (s, n)) in enumerate(zip(TYPING_LINES, wins)):
        w = n * CW
        x0 = (W - w) / 2
        end = s + n * DT + HOLD
        ov, ok = timeline([(0, 0), (s, 1), (end, 0)], T)
        wv, wk = timeline([(0, 0)] + [(s + j * DT, round(j * CW, 2)) for j in range(n + 1)], T)
        cv, ck = timeline([(0, round(x0, 2))] + [(s + j * DT, round(x0 + j * CW, 2)) for j in range(n + 1)], T)
        defs += (
            f'<clipPath id="c{k}"><rect x="{x0:.2f}" y="0" width="0" height="{H}">'
            f'<animate attributeName="width" calcMode="discrete" values="{wv}" keyTimes="{wk}" dur="{T}s" repeatCount="indefinite"/></rect></clipPath>'
        )
        body += (
            f'<g opacity="0"><animate attributeName="opacity" calcMode="discrete" values="{ov}" keyTimes="{ok}" dur="{T}s" repeatCount="indefinite"/>'
            f'<g clip-path="url(#c{k})"><text x="{x0:.2f}" y="40" font-family="{FONT}" font-size="{FS}" font-weight="700" fill="url(#tg)" '
            f'textLength="{w:.2f}" lengthAdjust="spacingAndGlyphs" xml:space="preserve">{esc(line)}</text></g>'
            f'<rect y="14" width="3" height="32" rx="1.5" fill="{CYAN}"><animate attributeName="x" calcMode="discrete" values="{cv}" keyTimes="{ck}" dur="{T}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="1;0;1" dur="0.9s" repeatCount="indefinite"/></rect></g>'
        )
    defs += f'<linearGradient id="tg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{PURPLE}"/><stop offset="0.55" stop-color="{CYAN}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>'
    save("typing.svg", wrap(W, H, body, defs, "", "Typing animation"))


# =====================================================================
#  4. about.svg  (terminal + avatar card)
# =====================================================================
def about():
    W, H = 1200, 420
    entries = [
        ("whoami", "sumit_asati"),
        ("cat role.txt", "Python Developer & Data Enthusiast"),
        ("cat focus.txt", "Data Analysis \u00b7 Visualization \u00b7 Streamlit Apps"),
        ("cat languages.txt", "Python \u00b7 C \u00b7 C++"),
        ("cat learning.txt", "Machine Learning \u00b7 Advanced Python \u00b7 System Design"),
        ("cat fun_fact.txt", "I turn messy data into clean, interactive visuals"),
    ]
    CYCLE = 15.0
    css = "@keyframes spin{to{transform:rotate(360deg)}}\n"
    rows = ""
    for i, (cmd, out) in enumerate(entries):
        s = (0.7 + i * 0.95) / CYCLE * 100
        e = s + 2.2
        css += (
            f"@keyframes e{i}{{0%,{s:.2f}%{{opacity:0;transform:translateX(-8px)}}{e:.2f}%,90%{{opacity:1;transform:none}}96%,100%{{opacity:0;transform:none}}}}\n"
            f".e{i}{{animation:e{i} {CYCLE}s ease-out infinite}}\n"
        )
        y = 92 + i * 47
        rows += (
            f'<g class="e{i}" opacity="0"><text x="64" y="{y}" font-family="{FONT}" font-size="16"><tspan fill="{GREEN}">$</tspan><tspan fill="{PURPLE}" dx="10">{esc(cmd)}</tspan></text>'
            f'<text x="64" y="{y + 22}" font-family="{FONT}" font-size="16" fill="{TEXT}">{esc(out)}</text></g>'
        )
    cursor_y = 92 + len(entries) * 47
    defs = f"""
<linearGradient id="gav" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PURPLE}"/><stop offset="0.5" stop-color="{CYAN}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<linearGradient id="gtxt" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{PURPLE}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>
<radialGradient id="gcore" cx="50%" cy="40%" r="70%"><stop offset="0" stop-color="#241a4a"/><stop offset="1" stop-color="{BG0}"/></radialGradient>
"""
    # right-hand profile card
    cx, cy = 995, 150
    chips = [("Python", PURPLE), ("Data", CYAN), ("Streamlit", PINK), ("C / C++", GREEN)]
    chip_svg = ""
    for i, (t, c) in enumerate(chips):
        w = len(t) * 9 + 30
        x = 836 + (i % 2) * 160
        y = 292 + (i // 2) * 44
        chip_svg += (
            f'<rect x="{x}" y="{y}" width="{w}" height="32" rx="16" fill="{c}" fill-opacity="0.1" stroke="{c}" stroke-opacity="0.6"/>'
            f'<text x="{x + w / 2}" y="{y + 21}" text-anchor="middle" font-family="{FONT}" font-size="14" fill="{c}">{esc(t)}</text>'
        )
    body = f"""
<rect x="30" y="30" width="760" height="360" rx="14" fill="#0a0a16" stroke="{LINE}"/>
<path d="M30 44a14 14 0 0 1 14-14h732a14 14 0 0 1 14 14v24H30z" fill="#15122b"/>
<circle cx="58" cy="49" r="6" fill="#ff5f56"/><circle cx="80" cy="49" r="6" fill="#ffbd2e"/><circle cx="102" cy="49" r="6" fill="#27c93f"/>
<text x="410" y="54" text-anchor="middle" font-family="{FONT}" font-size="13" fill="{MUTED}">sumit@github: ~/about</text>
{rows}
<text x="64" y="{cursor_y}" font-family="{FONT}" font-size="16"><tspan fill="{GREEN}">$</tspan></text>
<rect x="84" y="{cursor_y - 14}" width="9" height="18" fill="{CYAN}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>

<rect x="820" y="30" width="350" height="360" rx="14" fill="{PANEL}" stroke="{LINE}"/>
<circle cx="{cx}" cy="{cy}" r="78" fill="{VIOLET}" opacity="0.12"><animate attributeName="r" values="74;84;74" dur="4s" repeatCount="indefinite"/></circle>
<circle cx="{cx}" cy="{cy}" r="62" fill="url(#gcore)"/>
<circle cx="{cx}" cy="{cy}" r="62" fill="none" stroke="url(#gav)" stroke-width="3" stroke-dasharray="120 270" stroke-linecap="round"><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="6s" repeatCount="indefinite"/></circle>
<circle cx="{cx}" cy="{cy}" r="74" fill="none" stroke="{CYAN}" stroke-opacity="0.35" stroke-dasharray="2 8"><animateTransform attributeName="transform" type="rotate" from="360 {cx} {cy}" to="0 {cx} {cy}" dur="18s" repeatCount="indefinite"/></circle>
<circle r="4" fill="{PINK}"><animateMotion dur="9s" repeatCount="indefinite" path="M {cx + 74} {cy} A 74 74 0 1 1 {cx - 74} {cy} A 74 74 0 1 1 {cx + 74} {cy}"/></circle>
<text x="{cx}" y="{cy + 16}" text-anchor="middle" font-family="{FONT}" font-size="46" font-weight="800" fill="url(#gav)">SA</text>
<text x="{cx}" y="248" text-anchor="middle" font-family="{SANS}" font-size="20" font-weight="700" fill="{TEXT}">Sumit Asati</text>
<circle cx="878" cy="272" r="4.5" fill="{GREEN}"><animate attributeName="opacity" values="1;0.25;1" dur="1.6s" repeatCount="indefinite"/></circle>
<text x="892" y="277" font-family="{FONT}" font-size="13" fill="{GREEN}">open to collaborate</text>
{chip_svg}
"""
    save("about.svg", wrap(W, H, body, defs, css, "About Sumit"))


# =====================================================================
#  5. skyline.svg  (isometric 3D skill towers)
# =====================================================================
def skyline():
    W, H = 1200, 500
    base, bw, bd = 392, 36, 18
    n = len(SKYLINE)
    pitch = (W - 180) / (n - 1)
    CYCLE = 11.0
    css = f"""
.t{{transform-box:fill-box;transform-origin:50% 100%;animation:rise {CYCLE}s cubic-bezier(.2,.8,.2,1) infinite}}
@keyframes rise{{0%{{transform:scaleY(0)}}11%,92%{{transform:scaleY(1)}}98%,100%{{transform:scaleY(0)}}}}
.lb{{animation:lab {CYCLE}s ease-out infinite}}
@keyframes lab{{0%,9%{{opacity:0}}16%,90%{{opacity:1}}96%,100%{{opacity:0}}}}
.fl{{animation:float 3.6s ease-in-out infinite alternate}}
@keyframes float{{from{{transform:translateY(0)}}to{{transform:translateY(-5px)}}}}
"""
    grid = ""
    for c in range(-600, 1800, 64):
        grid += f'<line x1="{c - 300}" y1="{base - 150 + 18}" x2="{c + 300}" y2="{base + 150 + 18}"/>'
        grid += f'<line x1="{c + 300}" y1="{base - 150 + 18}" x2="{c - 300}" y2="{base + 150 + 18}"/>'
    towers, labels = "", ""
    for i, (label, cat, h) in enumerate(SKYLINE):
        cx = 90 + i * pitch
        c = COL[cat]
        top, left, right = lighten(c, 0.35), darken(c, 0.25), darken(c, 0.55)
        delay = f"animation-delay:{i * 0.12:.2f}s"
        towers += (
            f'<ellipse cx="{cx:.1f}" cy="{base + bd}" rx="{bw + 14}" ry="{bd + 6}" fill="{c}" opacity="0.10"/>'
            f'<g class="t" style="{delay}">'
            f'<polygon points="{cx - bw:.1f},{base - h} {cx:.1f},{base - h + bd} {cx:.1f},{base + bd} {cx - bw:.1f},{base}" fill="{left}"/>'
            f'<polygon points="{cx + bw:.1f},{base - h} {cx:.1f},{base - h + bd} {cx:.1f},{base + bd} {cx + bw:.1f},{base}" fill="{right}"/>'
            f'<polygon points="{cx:.1f},{base - h - bd} {cx + bw:.1f},{base - h} {cx:.1f},{base - h + bd} {cx - bw:.1f},{base - h}" fill="{top}"/>'
            f'<path d="M{cx - bw:.1f} {base - h}L{cx:.1f} {base - h + bd}L{cx + bw:.1f} {base - h}M{cx:.1f} {base - h + bd}V{base + bd}" stroke="#fff" stroke-opacity="0.25" fill="none"/>'
            f"</g>"
        )
        # window lights on the left face
        for r in range(int(h // 34)):
            wy = base - 22 - r * 34
            if wy < base - h + 14:
                break
            towers += (
                f'<rect x="{cx - bw + 9:.1f}" y="{wy + 4}" width="6" height="8" fill="#fff" opacity="0.0" class="lb" style="{delay}">'
                f'<animate attributeName="opacity" values="0;0.7;0.15;0.7;0" dur="{3 + (i + r) % 4}s" begin="-{(i * 3 + r) % 5}s" repeatCount="indefinite"/></rect>'
            )
        labels += (
            f'<g class="lb" style="{delay}"><g class="fl" style="animation-delay:-{i * 0.4:.1f}s">'
            f'<text x="{cx:.1f}" y="{base - h - bd - 16}" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="700" fill="{c}">{esc(label)}</text>'
            f'<line x1="{cx:.1f}" y1="{base - h - bd - 9}" x2="{cx:.1f}" y2="{base - h - bd - 3}" stroke="{c}" stroke-opacity="0.6"/></g></g>'
        )
    legend = ""
    for j, (t, k) in enumerate([("Languages", "lang"), ("Data", "data"), ("Visualization & apps", "viz"), ("Workflow", "tool")]):
        x = [250, 410, 560, 810][j]
        legend += f'<rect x="{x}" y="462" width="12" height="12" rx="3" fill="{COL[k]}"/><text x="{x + 20}" y="472" font-family="{FONT}" font-size="13" fill="{MUTED}">{esc(t)}</text>'
    defs = f"""
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG0}"/><stop offset="1" stop-color="#160f33"/></linearGradient>
<clipPath id="floor"><rect x="0" y="{base - 40}" width="{W}" height="140"/></clipPath>
<clipPath id="card2"><rect width="{W}" height="{H}" rx="18"/></clipPath>
"""
    rnd = random.Random(3)
    stars = "".join(
        f'<circle cx="{rnd.randint(20, W - 20)}" cy="{rnd.randint(16, 170)}" r="{rnd.choice([0.8, 1.1, 1.5])}" fill="#fff"><animate attributeName="opacity" values="0.1;0.8;0.1" dur="{rnd.uniform(2, 5):.1f}s" begin="-{rnd.uniform(0, 4):.1f}s" repeatCount="indefinite"/></circle>'
        for _ in range(45)
    )
    body = f"""
<g clip-path="url(#card2)">
<rect width="{W}" height="{H}" fill="url(#sky)"/>
{stars}
<g clip-path="url(#floor)" stroke="{PURPLE}" stroke-opacity="0.16">{grid}</g>
{towers}
{labels}
<text x="40" y="52" font-family="{FONT}" font-size="14" font-weight="700" fill="{PURPLE}" letter-spacing="3">ISOMETRIC SKILL SKYLINE</text>
<text x="40" y="74" font-family="{FONT}" font-size="12" fill="{MUTED}">tower height = how often I reach for it (vibes, not a benchmark)</text>
{legend}
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="{LINE}" stroke-width="1.5"/>
"""
    save("skyline.svg", wrap(W, H, body, defs, css, "Isometric 3D skill skyline"))


# =====================================================================
#  6. stack.svg  (2D capability stack)
# =====================================================================
def stack():
    W = 1200
    row_h, top = 82, 78
    H = top + len(STACK) * row_h + 20
    CYCLE = 12.0
    css = ""
    body = ""
    k = 0
    for r, (title, key, chips, dashed) in enumerate(STACK):
        c = COL[key]
        y = top + r * row_h
        body += (
            f'<rect x="30" y="{y}" width="1140" height="{row_h - 14}" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
            f'<rect x="30" y="{y}" width="6" height="{row_h - 14}" rx="3" fill="{c}"/>'
            f'<text x="58" y="{y + 40}" font-family="{FONT}" font-size="14" font-weight="700" fill="{c}" letter-spacing="2">{esc(title)}</text>'
            f'<text x="1146" y="{y + 50}" text-anchor="end" font-family="{FONT}" font-size="34" font-weight="800" fill="{c}" fill-opacity="0.16">{len(chips):02d}</text>'
        )
        x = 290
        for chip in chips:
            w = len(chip) * 9.2 + 36
            s = (0.4 + k * 0.13) / CYCLE * 100
            css += (
                f"@keyframes k{k}{{0%,{s:.2f}%{{opacity:0;transform:translateY(10px)}}{s + 2.5:.2f}%,92%{{opacity:1;transform:none}}98%,100%{{opacity:0;transform:none}}}}"
                f".k{k}{{animation:k{k} {CYCLE}s ease-out infinite}}\n"
            )
            dash = ' stroke-dasharray="5 4"' if dashed else ""
            body += (
                f'<g class="k{k}" opacity="0"><rect x="{x}" y="{y + 12}" width="{w:.1f}" height="40" rx="20" fill="{c}" fill-opacity="0.10" stroke="{c}" stroke-opacity="0.7"{dash}/>'
                f'<circle cx="{x + 18}" cy="{y + 32}" r="4" fill="{c}"/>'
                f'<text x="{x + 32}" y="{y + 37}" font-family="{FONT}" font-size="15" fill="{TEXT}">{esc(chip)}</text></g>'
            )
            x += w + 14
            k += 1
    body += (
        f'<text x="30" y="40" font-family="{FONT}" font-size="14" font-weight="700" fill="{PURPLE}" letter-spacing="3">CAPABILITY STACK</text>'
        f'<text x="30" y="60" font-family="{FONT}" font-size="12" fill="{MUTED}">the tools I build with, and what I am learning next</text>'
    )
    save("stack.svg", wrap(W, H, body, "", css, "Capability stack"))


# =====================================================================
#  7. galaxy.svg  (pseudo-3D orbiting skills)
# =====================================================================
def galaxy():
    W, H = 1200, 520
    cx, cy = 600, 262
    orbits = [(215, 74, 26, 1), (340, 116, 40, -1), (465, 158, 58, 1)]
    rnd = random.Random(11)
    stars = "".join(
        f'<circle cx="{rnd.randint(14, W - 14)}" cy="{rnd.randint(14, H - 14)}" r="{rnd.choice([0.8, 1.1, 1.6])}" fill="#fff"><animate attributeName="opacity" values="0.1;0.9;0.1" dur="{rnd.uniform(2, 6):.1f}s" begin="-{rnd.uniform(0, 5):.1f}s" repeatCount="indefinite"/></circle>'
        for _ in range(90)
    )
    rings, nodes = "", ""
    for (rx, ry, dur, direction), (title, key, items) in zip(orbits, GALAXY):
        c = COL[key]
        rings += (
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{c}" stroke-opacity="0.5" stroke-dasharray="3 7"/>'
        )
        sweep = 1 if direction > 0 else 0
        path = (
            f"M {cx + rx} {cy} A {rx} {ry} 0 1 {sweep} {cx - rx} {cy} A {rx} {ry} 0 1 {sweep} {cx + rx} {cy}"
        )
        # screen y grows downward: clockwise (sweep=1) goes right -> bottom(front) -> left -> top(back)
        if direction > 0:
            scale_vals = "1;1.3;1;0.68;1"
            op_vals = "1;1;1;0.5;1"
        else:  # counter-clockwise: right -> top(back) -> left -> bottom(front)
            scale_vals = "1;0.68;1;1.3;1"
            op_vals = "1;0.5;1;1;1"
        for i, label in enumerate(items):
            phase = -dur * i / len(items)
            w = len(label) * 8.6 + 26
            nodes += (
                f'<g><animateMotion dur="{dur}s" begin="{phase:.2f}s" repeatCount="indefinite" path="{path}"/>'
                f'<g><animateTransform attributeName="transform" type="scale" values="{scale_vals}" keyTimes="0;0.25;0.5;0.75;1" dur="{dur}s" begin="{phase:.2f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="opacity" values="{op_vals}" keyTimes="0;0.25;0.5;0.75;1" dur="{dur}s" begin="{phase:.2f}s" repeatCount="indefinite"/>'
                f'<rect x="{-w / 2:.1f}" y="-16" width="{w:.1f}" height="32" rx="16" fill="{BG0}" stroke="{c}" stroke-width="1.5"/>'
                f'<rect x="{-w / 2:.1f}" y="-16" width="{w:.1f}" height="32" rx="16" fill="{c}" fill-opacity="0.14"/>'
                f'<text y="5" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="700" fill="{c}">{esc(label)}</text></g></g>'
            )
    legend = ""
    lx = [330, 540, 760]
    for j, (title, key, _items) in enumerate(GALAXY):
        legend += f'<circle cx="{lx[j]}" cy="496" r="5" fill="{COL[key]}"/><text x="{lx[j] + 14}" y="500" font-family="{FONT}" font-size="12" fill="{MUTED}" letter-spacing="2">{j + 1}. {esc(title)}</text>'
    defs = f"""
<radialGradient id="bgx" cx="50%" cy="50%" r="70%"><stop offset="0" stop-color="#1c1340"/><stop offset="0.6" stop-color="{BG1}"/><stop offset="1" stop-color="{BG0}"/></radialGradient>
<radialGradient id="core" cx="50%" cy="45%" r="60%"><stop offset="0" stop-color="#fff"/><stop offset="0.25" stop-color="{PURPLE}"/><stop offset="0.7" stop-color="{VIOLET}"/><stop offset="1" stop-color="#2a1065"/></radialGradient>
<radialGradient id="halo"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0.65"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
<clipPath id="card3"><rect width="{W}" height="{H}" rx="18"/></clipPath>
"""
    body = f"""
<g clip-path="url(#card3)">
<rect width="{W}" height="{H}" fill="url(#bgx)"/>
{stars}
{rings}
<circle cx="{cx}" cy="{cy}" r="90" fill="url(#halo)"><animate attributeName="r" values="82;98;82" dur="4.5s" repeatCount="indefinite"/></circle>
{nodes}
<circle cx="{cx}" cy="{cy}" r="40" fill="url(#core)"/>
<text x="{cx}" y="{cy - 2}" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="800" fill="#fff" letter-spacing="2">SUMIT</text>
<text x="{cx}" y="{cy + 14}" text-anchor="middle" font-family="{FONT}" font-size="10" fill="#e9ddff" letter-spacing="3">CORE</text>
<text x="40" y="52" font-family="{FONT}" font-size="14" font-weight="700" fill="{PURPLE}" letter-spacing="3">SKILL GALAXY</text>
{legend}
</g>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="none" stroke="{LINE}" stroke-width="1.5"/>
"""
    save("galaxy.svg", wrap(W, H, body, defs, "", "Orbiting skill galaxy"))


# =====================================================================
#  8. roadmap.svg
# =====================================================================
def roadmap():
    W, H = 1200, 350
    n = len(ROADMAP)
    xs = [120 + i * ((W - 240) / (n - 1)) for i in range(n)]
    ys = [218 if i % 2 == 0 else 142 for i in range(n)]
    d = f"M 40 {ys[0]}"
    px, py = 40, ys[0]
    for x, y in zip(xs, ys):
        mid = (px + x) / 2
        d += f" C {mid:.1f} {py} {mid:.1f} {y} {x:.1f} {y}"
        px, py = x, y
    d += f" C {px + 60} {py} {W - 60} {py} {W - 40} {py}"
    now_i = next((i for i, r in enumerate(ROADMAP) if r[2] == "now"), n - 1)
    nodes = ""
    for i, ((title, sub, st), x, y) in enumerate(zip(ROADMAP, xs, ys)):
        up = y == ys[1]
        ty = y - 74 if up else y + 62
        if st == "done":
            c, fill = GREEN, f'<circle cx="{x:.1f}" cy="{y}" r="15" fill="{GREEN}" fill-opacity="0.18" stroke="{GREEN}" stroke-width="2"/><path d="M{x - 6:.1f} {y}l4.5 5 8-9.5" fill="none" stroke="{GREEN}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
        elif st == "now":
            c, fill = CYAN, (
                f'<circle cx="{x:.1f}" cy="{y}" r="15" fill="none" stroke="{CYAN}" stroke-width="2"><animate attributeName="r" values="15;32;15" dur="2.2s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.8;0;0.8" dur="2.2s" repeatCount="indefinite"/></circle>'
                f'<circle cx="{x:.1f}" cy="{y}" r="15" fill="{CYAN}" fill-opacity="0.22" stroke="{CYAN}" stroke-width="2"/><circle cx="{x:.1f}" cy="{y}" r="6" fill="{CYAN}"/>'
            )
        else:
            c, fill = MUTED, f'<circle cx="{x:.1f}" cy="{y}" r="15" fill="{BG0}" stroke="{MUTED}" stroke-width="2" stroke-dasharray="4 4"/><circle cx="{x:.1f}" cy="{y}" r="3" fill="{MUTED}"/>'
        tag = {"done": "DONE", "now": "NOW", "next": "NEXT"}[st]
        nodes += (
            fill
            + f'<text x="{x:.1f}" y="{ty}" text-anchor="middle" font-family="{FONT}" font-size="10" fill="{c}" letter-spacing="3">{tag}</text>'
            + f'<text x="{x:.1f}" y="{ty + 20}" text-anchor="middle" font-family="{FONT}" font-size="17" font-weight="700" fill="{TEXT}">{esc(title)}</text>'
            + f'<text x="{x:.1f}" y="{ty + 38}" text-anchor="middle" font-family="{FONT}" font-size="12" fill="{MUTED}">{esc(sub)}</text>'
        )
    defs = f"""
<linearGradient id="road" gradientUnits="userSpaceOnUse" x1="40" y1="0" x2="{W - 40}" y2="0"><stop offset="0" stop-color="{GREEN}"/><stop offset="{now_i / (n - 1):.2f}" stop-color="{CYAN}"/><stop offset="{min(now_i / (n - 1) + 0.02, 1):.2f}" stop-color="#4b4570"/><stop offset="1" stop-color="#4b4570"/></linearGradient>
<radialGradient id="rg"><stop offset="0" stop-color="#fff"/><stop offset="0.35" stop-color="{CYAN}"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
"""
    body = f"""
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="{PANEL}" stroke="{LINE}" stroke-width="1.5"/>
<text x="40" y="48" font-family="{FONT}" font-size="14" font-weight="700" fill="{PURPLE}" letter-spacing="3">LEARNING ROADMAP</text>
<path d="{d}" fill="none" stroke="#1d1a38" stroke-width="8" stroke-linecap="round"/>
<path d="{d}" fill="none" stroke="url(#road)" stroke-width="3" stroke-linecap="round" stroke-dasharray="1 0"/>
{nodes}
<circle r="11" fill="url(#rg)"><animateMotion dur="9s" repeatCount="indefinite" path="{d}"/></circle>
"""
    save("roadmap.svg", wrap(W, H, body, defs, "", "Learning roadmap"))


# =====================================================================
#  9. trophies.svg
# =====================================================================
def trophies():
    W, H = 1200, 330
    n = len(TROPHIES)
    cw, gap = 214, 16
    x0 = (W - (n * cw + (n - 1) * gap)) / 2
    defs = f"""
<symbol id="cup" viewBox="0 0 64 64">
<path d="M18 8H46V26C46 36 40 42 32 42C24 42 18 36 18 26Z" fill="currentColor"/>
<path d="M18 14H9V22C9 28 13 31 19 32M46 14H55V22C55 28 51 31 45 32" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="29" y="42" width="6" height="9" fill="currentColor"/>
<rect x="19" y="51" width="26" height="7" rx="2.5" fill="currentColor"/>
<path d="M24 12V26" stroke="#fff" stroke-opacity="0.45" stroke-width="3" stroke-linecap="round"/>
</symbol>
<linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
"""
    body = f"""
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="{PANEL}" stroke="{LINE}" stroke-width="1.5"/>
<text x="40" y="46" font-family="{FONT}" font-size="14" font-weight="700" fill="{PURPLE}" letter-spacing="3">TROPHY CABINET</text>
"""
    for i, (val, title, sub, key) in enumerate(TROPHIES):
        c = COL[key]
        x = x0 + i * (cw + gap)
        y = 72
        h = 218
        defs += f'<clipPath id="tc{i}"><rect x="{x:.1f}" y="{y}" width="{cw}" height="{h}" rx="14"/></clipPath>'
        body += (
            f'<g><rect x="{x:.1f}" y="{y}" width="{cw}" height="{h}" rx="14" fill="{BG0}" stroke="{c}" stroke-opacity="0.55"/>'
            f'<rect x="{x:.1f}" y="{y}" width="{cw}" height="{h}" rx="14" fill="{c}" fill-opacity="0.05"/>'
            f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -4;0 0" dur="{3.2 + i * 0.35:.2f}s" repeatCount="indefinite"/>'
            f'<use href="#cup" x="{x + cw / 2 - 30:.1f}" y="{y + 18}" width="60" height="60" color="{c}"/></g>'
            f'<text x="{x + cw / 2:.1f}" y="{y + 126}" text-anchor="middle" font-family="{FONT}" font-size="40" font-weight="800" fill="{TEXT}">{esc(val)}</text>'
            f'<text x="{x + cw / 2:.1f}" y="{y + 154}" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="700" fill="{c}" letter-spacing="2">{esc(title)}</text>'
            f'<text x="{x + cw / 2:.1f}" y="{y + 180}" text-anchor="middle" font-family="{FONT}" font-size="12" fill="{MUTED}">{esc(sub)}</text>'
            f'<g clip-path="url(#tc{i})"><rect y="{y}" width="70" height="{h}" fill="url(#shine)" transform="skewX(-18)">'
            f'<animate attributeName="x" values="{x - 160:.1f};{x + cw + 120:.1f};{x + cw + 120:.1f}" keyTimes="0;0.35;1" dur="6s" begin="{i * 0.8:.1f}s" repeatCount="indefinite"/></rect></g></g>'
        )
    save("trophies.svg", wrap(W, H, body, defs, "", "Trophy cabinet"))


# =====================================================================
#  10. shipping.svg
# =====================================================================
def _icon(kind, x, y, c):
    if kind == "bars":
        return "".join(
            f'<rect x="{x + 6 + i * 12}" y="{y + 38 - h}" width="8" height="{h}" rx="2" fill="{c}"><animate attributeName="height" values="{h};{h + 8};{h}" dur="{1.6 + i * 0.3}s" repeatCount="indefinite"/><animate attributeName="y" values="{y + 38 - h};{y + 38 - h - 8};{y + 38 - h}" dur="{1.6 + i * 0.3}s" repeatCount="indefinite"/></rect>'
            for i, h in enumerate([14, 26, 20])
        )
    if kind == "book":
        return (
            f'<rect x="{x + 8}" y="{y + 4}" width="34" height="38" rx="4" fill="none" stroke="{c}" stroke-width="2.4"/>'
            f'<path d="M{x + 16} {y + 15}H{x + 34}M{x + 16} {y + 23}H{x + 34}M{x + 16} {y + 31}H{x + 28}" stroke="{c}" stroke-width="2.4" stroke-linecap="round"/>'
        )
    if kind == "code":
        return (
            f'<path d="M{x + 16} {y + 10}L{x + 6} {y + 23}L{x + 16} {y + 36}M{x + 34} {y + 10}L{x + 44} {y + 23}L{x + 34} {y + 36}" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M{x + 29} {y + 8}L{x + 21} {y + 38}" stroke="{c}" stroke-width="3" stroke-linecap="round"/>'
        )
    pts = [(10, 12), (10, 34), (25, 23), (40, 12), (40, 34)]
    links = [(0, 2), (1, 2), (2, 3), (2, 4)]
    s = "".join(f'<line x1="{x + pts[a][0]}" y1="{y + pts[a][1]}" x2="{x + pts[b][0]}" y2="{y + pts[b][1]}" stroke="{c}" stroke-opacity="0.7" stroke-width="2"/>' for a, b in links)
    s += "".join(f'<circle cx="{x + px}" cy="{y + py}" r="5" fill="{c}"><animate attributeName="r" values="4;6.5;4" dur="{1.8 + i * 0.25}s" repeatCount="indefinite"/></circle>' for i, (px, py) in enumerate(pts))
    return s


def shipping():
    W, H = 1200, 440
    cw, ch = 555, 150
    body = f"""
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="{PANEL}" stroke="{LINE}" stroke-width="1.5"/>
<text x="40" y="48" font-family="{FONT}" font-size="14" font-weight="700" fill="{PURPLE}" letter-spacing="3">CURRENTLY SHIPPING</text>
<circle cx="{W - 134}" cy="43" r="4.5" fill="{GREEN}"><animate attributeName="opacity" values="1;0.2;1" dur="1.5s" repeatCount="indefinite"/></circle>
<text x="{W - 38}" y="48" text-anchor="end" font-family="{FONT}" font-size="12" fill="{GREEN}">in progress</text>
"""
    defs = f'<linearGradient id="shim" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
    for i, (title, stk, status, key, icon) in enumerate(SHIPPING):
        c = COL[key]
        x = 30 + (i % 2) * (cw + 30)
        y = 76 + (i // 2) * (ch + 22)
        pw = len(status) * 9 + 28
        defs += f'<clipPath id="pb{i}"><rect x="{x + 28}" y="{y + 114}" width="{cw - 56}" height="6" rx="3"/></clipPath>'
        body += (
            f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="14" fill="{BG0}" stroke="{c}" stroke-opacity="0.45"/>'
            f'<rect x="{x + 24}" y="{y + 24}" width="64" height="64" rx="14" fill="{c}" fill-opacity="0.12" stroke="{c}" stroke-opacity="0.5"/>'
            f'{_icon(icon, x + 31, y + 31, c)}'
            f'<text x="{x + 108}" y="{y + 50}" font-family="{FONT}" font-size="21" font-weight="800" fill="{TEXT}">{esc(title)}</text>'
            f'<text x="{x + 108}" y="{y + 78}" font-family="{FONT}" font-size="14" fill="{MUTED}">{esc(stk)}</text>'
            f'<rect x="{x + cw - pw - 22}" y="{y + 24}" width="{pw}" height="26" rx="13" fill="{c}" fill-opacity="0.14" stroke="{c}" stroke-opacity="0.7"/>'
            f'<circle cx="{x + cw - pw - 22 + 14}" cy="{y + 37}" r="3.5" fill="{c}"><animate attributeName="opacity" values="1;0.2;1" dur="1.4s" repeatCount="indefinite"/></circle>'
            f'<text x="{x + cw - pw - 22 + 24}" y="{y + 42}" font-family="{FONT}" font-size="11" font-weight="700" fill="{c}" letter-spacing="1.5">{status}</text>'
            f'<rect x="{x + 28}" y="{y + 114}" width="{cw - 56}" height="6" rx="3" fill="#1d1a38"/>'
            f'<g clip-path="url(#pb{i})"><rect x="{x + 28}" y="{y + 114}" width="{(cw - 56) * 0.35:.0f}" height="6" rx="3" fill="{c}" opacity="0.85">'
            f'<animate attributeName="x" values="{x + 28 - 200};{x + cw - 28}" dur="{2.6 + i * 0.4:.1f}s" repeatCount="indefinite"/></rect></g>'
        )
    save("shipping.svg", wrap(W, H, body, defs, "", "Currently shipping"))


# =====================================================================
#  11. pixel-name.svg
# =====================================================================
GLYPHS = {
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "V": ["#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."],
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "H": ["#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#.#.#", "#..##", "#...#", "#...#"],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "C": [".####", "#....", "#....", "#....", "#....", "#....", ".####"],
    "G": [".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."],
    "K": ["#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"],
    "Y": ["#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."],
    "W": ["#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
    "J": ["..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
}


def pixel_name():
    word = PIXEL_WORD.upper()
    cols = []
    for ch in word:
        if ch == " ":
            cols.append(None)
        else:
            cols.append(GLYPHS[ch])
    total_cols = sum(3 if g is None else 6 for g in cols) - 1
    W = 1200
    pitch = (W - 100) // total_cols
    blk = pitch - 3
    H = 7 * pitch + 78
    x_off = (W - total_cols * pitch) / 2
    rects = ""
    col = 0
    for g in cols:
        if g is None:
            col += 3
            continue
        for r, row in enumerate(g):
            for c, v in enumerate(row):
                if v == "#":
                    gx = col + c
                    rects += (
                        f'<rect class="p" style="animation-delay:{gx * 0.06:.2f}s" x="{x_off + gx * pitch:.1f}" y="{18 + r * pitch}" '
                        f'width="{blk}" height="{blk}" rx="3" fill="url(#pg)"/>'
                    )
        col += 6
    defs = f"""
<linearGradient id="pg" gradientUnits="userSpaceOnUse" x1="{x_off:.0f}" y1="0" x2="{W - x_off:.0f}" y2="0"><stop offset="0" stop-color="{PURPLE}"/><stop offset="0.5" stop-color="{CYAN}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
"""
    css = """
.p{transform-box:fill-box;transform-origin:center;animation:wave 3.6s ease-in-out infinite}
@keyframes wave{0%,100%{opacity:.42;transform:scale(.86)}45%{opacity:1;transform:scale(1)}}
"""
    body = (
        rects
        + f'<text x="{W / 2}" y="{H - 22}" text-anchor="middle" font-family="{FONT}" font-size="13" fill="{MUTED}" letter-spacing="4">// THANKS FOR STOPPING BY</text>'
    )
    save("pixel-name.svg", wrap(W, H, body, defs, css, f"{PIXEL_WORD} in pixel blocks"))


# =====================================================================
#  12. footer.svg
# =====================================================================
def footer():
    W, H = 1200, 170
    P = 400

    def wave(y0, amp, phase, shift_dur, color, op):
        d = f"M {-P - phase} {y0}"
        x = -P - phase
        up = True
        while x < W + P:
            d += f" Q {x + P / 4:.0f} {y0 - 2 * amp if up else y0 + 2 * amp} {x + P / 2:.0f} {y0}"
            x += P / 2
            up = not up
        d += f" L {x} {H} L {-P - phase} {H} Z"
        return (
            f'<path d="{d}" fill="{color}" fill-opacity="{op}">'
            f'<animateTransform attributeName="transform" type="translate" from="0 0" to="{P} 0" dur="{shift_dur}s" repeatCount="indefinite"/></path>'
        )

    defs = f"""
<linearGradient id="fw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{VIOLET}"/><stop offset="0.5" stop-color="{CYAN}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<linearGradient id="fbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG0}" stop-opacity="0"/><stop offset="1" stop-color="#1a1040"/></linearGradient>
"""
    body = (
        f'<rect width="{W}" height="{H}" fill="url(#fbg)"/>'
        + wave(70, 14, 0, 14, "url(#fw)", 0.22)
        + wave(86, 11, 130, 10, "url(#fw)", 0.32)
        + wave(102, 8, 260, 7, "url(#fw)", 0.55)
        + f'<text x="600" y="132" text-anchor="middle" font-family="{FONT}" font-size="15" font-weight="700" fill="#fff" letter-spacing="1">{esc(FOOTER_TEXT)}</text>'
        + f'<text x="600" y="154" text-anchor="middle" font-family="{FONT}" font-size="11" fill="#d9ccff" fill-opacity="0.8" letter-spacing="3">\u00a9 SUMIT ASATI</text>'
    )
    save("footer.svg", wrap(W, H, body, defs, "", "Footer waves"))


if __name__ == "__main__":
    print("Generating assets...")
    banner()
    divider()
    typing()
    about()
    skyline()
    stack()
    galaxy()
    roadmap()
    trophies()
    shipping()
    pixel_name()
    footer()
    print("Done.")
