#!/usr/bin/env python3
"""Build the README visuals in assets/readme/.

    python3 scripts/build_readme_assets.py
        writes hero.svg (animated 12-car local) and deploy-line.svg

    python3 scripts/build_readme_assets.py --screens index-390.png upcoming-390.png
        also writes screens.png from two full-page captures of the built site
        (headless Chrome, 390 px wide, device scale 2, after scrolling so reveals fire)

The coach order, stripes and crowd levels come from the Smart Coach mockup in upcoming.html.
"""
import argparse
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "readme")

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

BLUE = "#1A428A"    # m-Indicator blue used across the site
RED = "#C10000"     # m-Indicator red
LIVERY = "#9b108e"  # EMU livery in the upcoming.html coach mockup
INK = "#0f172a"
CROWD = {"high": "#e03131", "med": "#f59f00", "low": "#2f9e44"}

# (label, stripe, crowd) for coaches 1..12, as in upcoming.html
COACHES = [
    ("Gen", "div", "high"), ("Ladies", "ladies", "med"), ("Gen", None, "high"),
    ("First", "fc", "low"), ("Ladies", "ladies", "med"), ("Lug", None, "low"),
    ("Gen", None, "high"), ("L-First", "fc", "med"), ("Lug", None, "high"),
    ("Gen", None, "med"), ("First", "fc", "high"), ("Gen", None, "med"),
]
BEST = 4


def coach(k, x, y, label, stripe, crowd):
    w, h = 86, 56
    best = k == BEST
    parts = [
        f'<path d="M0 6 Q0 0 6 0 H{w-6} Q{w} 0 {w} 6 V{h} H0 Z" fill="#f1f3f5" stroke="#adb5bd" stroke-width="1"/>',
        f'<rect x="0" y="{int(h*0.55)}" width="{w}" height="{h-int(h*0.55)}" fill="{LIVERY}"/>',
    ]
    if stripe == "fc":
        parts.append(f'<rect x="3" y="3" width="{w-6}" height="6" fill="url(#fc)"/>')
    elif stripe == "ladies":
        parts.append(f'<rect x="3" y="3" width="{w-6}" height="6" fill="url(#ladies)"/>')
    elif stripe == "div":
        parts.append(f'<rect x="{w/2-12}" y="3" width="24" height="5" rx="2.5" fill="#fcc419"/>')
    for wx in (5, w - 13):
        parts.append(f'<rect x="{wx}" y="13" width="8" height="10" rx="1.5" fill="#212529" stroke="#ced4da"/>')
    for dx in (19, 37.5, 56):
        parts.append(f'<rect x="{dx}" y="12" width="11" height="{h-14}" fill="#ced4da" stroke="#868e96" stroke-width="1"/>'
                     f'<rect x="{dx+3.5}" y="16" width="4" height="7" fill="#212529"/>')
    if k in (1, 12):  # driving cabs at both ends of the rake
        cx = w - 5 if k == 1 else 1
        parts.append(f'<rect x="{cx}" y="10" width="4" height="16" fill="#212529"/>')
    for bx in (8, w - 30):
        parts.append(f'<rect x="{bx}" y="{h}" width="22" height="5" fill="#343a40"/>'
                     f'<circle cx="{bx+5}" cy="{h+7}" r="4" fill="#343a40"/><circle cx="{bx+17}" cy="{h+7}" r="4" fill="#343a40"/>')
    body = "".join(parts)
    if best:
        plain = f'<text class="plain" x="{w/2}" y="-14" text-anchor="middle" font-size="18" font-weight="600" fill="#475569">{label}</text>'
        tag = (f'<g class="hl"><rect x="{w/2-31}" y="-38" width="62" height="28" rx="14" fill="{CROWD["low"]}"/>'
               f'<text x="{w/2}" y="-18" text-anchor="middle" font-size="18" font-weight="700" fill="#ffffff">{label}</text>'
               f'<rect x="-3" y="-3" width="{w+6}" height="{h+6}" rx="8" fill="none" stroke="{CROWD["low"]}" stroke-width="3"/></g>')
        body = f'<g class="lift">{plain}{tag}{body}</g>'
    else:
        body = (f'<text x="{w/2}" y="-14" text-anchor="middle" font-size="18" font-weight="600" fill="#475569">{label}</text>'
                + body)
    bar = f'<rect class="crowd" x="{w/2-30}" y="{h+28}" width="60" height="6" rx="3" fill="{CROWD[crowd]}"/>'
    return f'<g transform="translate({x} {y})">{body}{bar}</g>'


def hero():
    W, H = 1200, 470
    w, gap, right = 86, 7, 1158
    y = 318
    coaches, couplers = [], []
    for k, (label, stripe, crowd) in enumerate(COACHES, start=1):
        x = right - k * w - (k - 1) * gap
        coaches.append(coach(k, x, y, label, stripe, crowd))
        if k > 1:
            couplers.append(f'<rect x="{x+w}" y="{y+24}" width="{gap}" height="10" fill="#495057"/>')
    best_cx = right - BEST * w - (BEST - 1) * gap + w / 2
    style = f"""
    .train {{ animation: run 8s infinite; }}
    .crowd {{ animation: crowd 8s infinite; }}
    .lift {{ animation: lift 8s infinite; transform: translateY(-10px); }}
    .card {{ animation: card 8s infinite; }}
    .hl {{ animation: hl 8s infinite; }}
    .plain {{ animation: plain 8s infinite; opacity: 0; }}
    @keyframes hl {{ 0%, 31% {{ opacity: 0; }} 38%, 80% {{ opacity: 1; }} 84%, 100% {{ opacity: 0; }} }}
    @keyframes plain {{ 0%, 31% {{ opacity: 1; }} 38%, 80% {{ opacity: 0; }} 84%, 100% {{ opacity: 1; }} }}
    @keyframes run {{
      0% {{ transform: translateX(-1240px); animation-timing-function: cubic-bezier(0.2, 0.7, 0.3, 1); }}
      22% {{ transform: translateX(0); }}
      82% {{ transform: translateX(0); animation-timing-function: cubic-bezier(0.5, 0, 0.9, 0.4); }}
      96%, 100% {{ transform: translateX(1240px); }}
    }}
    @keyframes crowd {{ 0%, 24% {{ opacity: 0; }} 31%, 80% {{ opacity: 1; }} 84%, 100% {{ opacity: 0; }} }}
    @keyframes lift {{
      0%, 31% {{ transform: translateY(0); }}
      38%, 80% {{ transform: translateY(-10px); }}
      84%, 100% {{ transform: translateY(0); }}
    }}
    @keyframes card {{
      0%, 36% {{ opacity: 0; transform: translateY(8px); }}
      43%, 80% {{ opacity: 1; transform: translateY(0); }}
      84%, 100% {{ opacity: 0; transform: translateY(0); }}
    }}
    @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
    """
    legend = []
    lx = 64
    legend.append(f'<text x="{lx}" y="452" font-size="18" fill="#475569">Crowd per coach</text>')
    lx += 160
    for name, key in (("high", "high"), ("medium", "med"), ("low", "low")):
        legend.append(f'<rect x="{lx}" y="440" width="30" height="6" rx="3" fill="{CROWD[key]}"/>'
                      f'<text x="{lx+38}" y="452" font-size="18" fill="#475569">{name}</text>')
        lx += 38 + len(name) * 10 + 34
    legend.append(f'<text x="1136" y="452" text-anchor="end" font-size="18" fill="#475569">Coach order and crowd levels from upcoming.html</text>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
  <title id="t">M-Indicator 2.0</title>
  <desc id="d">A mobile-first redesign of the m-Indicator website with a 2.0 concept page, top 10 at the M-Indicator AI Hackathon. A 12-car Mumbai local pulls in, each coach shows a crowd level, and coach 4, first class with low crowd, is marked as the coach to board.</desc>
  <style>{style}</style>
  <defs>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="24"/></clipPath>
    <pattern id="fc" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="8" height="16" fill="#c92a2a"/><rect x="8" width="8" height="16" fill="#fcc419"/>
    </pattern>
    <pattern id="ladies" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="8" height="16" fill="#2b8a3e"/><rect x="8" width="8" height="16" fill="#fcc419"/>
    </pattern>
  </defs>
  <rect width="{W}" height="{H}" rx="24" fill="#e8edf3"/>

  <g id="title-block" font-family="{SANS}">
    <text x="64" y="118" font-size="72" font-weight="800" letter-spacing="-1.5" fill="{BLUE}">M-Indicator 2.0</text>
    <text x="64" y="166" font-size="25" fill="#1f2937">A mobile-first redesign of the m-Indicator site</text>
    <text x="64" y="199" font-size="25" fill="#1f2937">for Mumbai commuters, plus a 2.0 concept page.</text>
    <rect x="64" y="222" width="352" height="38" rx="19" fill="#ffffff" stroke="{RED}" stroke-width="2"/>
    <text x="240" y="248" text-anchor="middle" font-size="20" font-weight="700" fill="{RED}">Top 10 · M-Indicator AI Hackathon</text>
  </g>

  <g class="card" font-family="{SANS}">
    <rect x="744" y="44" width="400" height="176" rx="18" fill="{BLUE}"/>
    <text x="772" y="82" font-size="18" fill="#c3cfe6">Smart Coach, from the 2.0 page</text>
    <text x="772" y="124" font-size="34" font-weight="800" fill="#ffffff">Board coach 4</text>
    <text x="772" y="160" font-size="22" fill="#e6ecf7">First class · low crowd</text>
    <text x="772" y="194" font-size="20" fill="#c3cfe6">Lines up with the bridge stairs</text>
    <path d="M{best_cx} 220 V262" stroke="{BLUE}" stroke-width="3"/>
    <path d="M{best_cx-8} 256 L{best_cx} 268 L{best_cx+8} 256 Z" fill="{BLUE}"/>
  </g>

  <g clip-path="url(#frame)">
    <rect x="0" y="385" width="{W}" height="5" fill="#4a5568"/>
    <g class="train" font-family="{SANS}">
      {''.join(couplers)}
      {''.join(coaches)}
    </g>
  </g>

  <g id="legend" font-family="{SANS}">
    {''.join(legend)}
  </g>
</svg>
"""


def deploy_line():
    W, H = 1200, 230
    stops = [
        ("8 HTML pages", "plus src/ and public/"),
        ("vite build", "base /M-indicator-2.0/"),
        ("dist/", "hashed JS and CSS"),
        ("deploy.yml", "on push to main"),
        ("GitHub Pages", "shubham-sahu.me"),
    ]
    x0, x1, y = 150, 1050, 112
    step = (x1 - x0) / (len(stops) - 1)
    out = []
    for i, (name, note) in enumerate(stops):
        x = x0 + i * step
        last = i == len(stops) - 1
        r = 15 if last else 12
        fill = LIVERY if last else "#ffffff"
        out.append(f'<circle cx="{x:.0f}" cy="{y}" r="{r}" fill="{fill}" stroke="{LIVERY}" stroke-width="6"/>')
        out.append(f'<text x="{x:.0f}" y="{y-36}" text-anchor="middle" font-size="24" font-weight="700" fill="{INK}">{name}</text>')
        out.append(f'<text x="{x:.0f}" y="{y+50}" text-anchor="middle" font-size="18" fill="#475569">{note}</text>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
  <title id="t">Build and deploy line</title>
  <desc id="d">Drawn like a local train route strip: the 8 HTML pages go through vite build with base /M-indicator-2.0/, into dist/, then the deploy.yml workflow publishes them to GitHub Pages at shubham-sahu.me on every push to main.</desc>
  <rect width="{W}" height="{H}" rx="20" fill="#f6f7f9"/>
  <g font-family="{SANS}">
    <rect x="{x0}" y="{y-5}" width="{x1-x0}" height="10" rx="5" fill="{LIVERY}"/>
    {''.join(out)}
    <text x="600" y="206" text-anchor="middle" font-size="18" fill="#475569">Node 20 · npm install · npm run build · upload dist/ · deploy</text>
  </g>
</svg>
"""


def screens(index_png, upcoming_png):
    from PIL import Image, ImageDraw

    a, b = Image.open(index_png).convert("RGB"), Image.open(upcoming_png).convert("RGB")
    # full-resolution crops (390 px page at device scale 2 = 780 px wide)
    crops = [a.crop((0, 3020, 780, 4700)),   # home: transit feature grid
             b.crop((0, 3150, 780, 4830)),   # 2.0: AI Commute Copilot
             b.crop((0, 7040, 780, 8720))]   # 2.0: Smart Disruption Engine
    cw, gap = 700, 75
    ch = round(crops[0].height * cw / crops[0].width)
    W, H = 3 * cw + 4 * gap, ch + 2 * gap
    board = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bg = Image.new("RGBA", (W, H), BLUE)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, W - 1, H - 1), radius=40, fill=255)
    board.paste(bg, (0, 0), mask)
    for i, c in enumerate(crops):
        c = c.resize((cw, ch), Image.LANCZOS)
        m = Image.new("L", (cw, ch), 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, cw - 1, ch - 1), radius=34, fill=255)
        board.paste(c, (gap + i * (cw + gap), gap), m)
    board = board.resize((W * 2 // 3, H * 2 // 3), Image.LANCZOS)
    board.save(os.path.join(OUT, "screens.png"), optimize=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--screens", nargs=2, metavar=("INDEX_PNG", "UPCOMING_PNG"))
    args = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    for name, svg in (("hero.svg", hero()), ("deploy-line.svg", deploy_line())):
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(svg)
    if args.screens:
        screens(*args.screens)


if __name__ == "__main__":
    main()
