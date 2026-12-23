"""Draw the header: my penguin and a planet in dots, with a few facts beside them.

    python source/header.py

The dots come from penguin-dots.json: x, y, how lit the dot is (-1 to 1), its
colour, and the part of the penguin it belongs to. They fly in, then a ripple
keeps running through them, the planet turns, and a few dots leave the laptop for it.
"""
import json
import math
import random
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE.parent / "dots"
DOTS = json.loads((HERE / "penguin-dots.json").read_text())
PIVOTS = {"head": (480, 350), "near": (450, 440), "far": (610, 440)}
PLANET = (884, 206, 66)

FACTS = [
    ("OS", "Arch Linux, btw"),
    ("Host", "Chandigarh University, CSE '29"),
    ("Kernel", "deleted it once. It was a long night."),
    ("Languages", "Java, Python, C++, SQL"),
    ("Working on", "Python backend, SQL,"),
    ("", "data structures, machine learning"),
    ("Looking for", "a summer 2027 internship"),
]
# Each colour has three shades: in shadow, plain, lit.
THEMES = {
    "dark": dict(text="#e6edf3", dim="#9198a1", key="#f0a02c", dots=dict(
        head=("#2a62a8", "#3f86d8", "#8cc0f5"), body=("#2a62a8", "#3f86d8", "#8cc0f5"), arm=("#3272c0", "#5a9fea", "#a9d2fb"),
        belly=("#d8ccb0", "#f6f3ea", "#fffdf7"), orange=("#c8410f", "#f0622b", "#ff8a54"), deep=("#93300c", "#b83c12", "#d2541f"),
        amber=("#d98516", "#f0a02c", "#ffc661"), chair=("#b03a10", "#e2521d", "#ff8450"), seat=("#a89f8b", "#d6ceba", "#f6f3ea"),
        base=("#6f6a5d", "#8d8778", "#bdb5a1"), metal=("#8a8372", "#b9b3a3", "#dcd6c6"), screen=("#ffe2a0", "#ffefc4", "#fff8e2"),
        blue=("", "#4a90e2", ""), ring=("", "#f6f3ea", ""))),
    "light": dict(text="#1f2328", dim="#59636e", key="#c8410f", dots=dict(
        head=("#0f1c33", "#17305c", "#2f6fc0"), body=("#0f1c33", "#17305c", "#2f6fc0"), arm=("#132745", "#1d3d73", "#3f86d8"),
        belly=("#b9ad92", "#d3c9b2", "#dfd7c4"), orange=("#c8410f", "#e2521d", "#f4743c"), deep=("#8a2c0a", "#b03a10", "#c8410f"),
        amber=("#dd8a14", "#f0a02c", "#f7b548"), chair=("#b03a10", "#e2521d", "#f4743c"), seat=("#8f8671", "#aaa18c", "#c0b8a4"),
        base=("#14130f", "#2b2a25", "#5a564b"), metal=("#5a564b", "#7f7866", "#a39c8a"), screen=("#f0a02c", "#f7bd55", "#f9cb75"),
        blue=("", "#2f7fd6", ""), ring=("", "#17305c", ""))),
}
STYLE = """
text{font-family:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace;white-space:pre}
.in{animation:in 2.2s cubic-bezier(.16,.8,.24,1) both}
@keyframes in{from{opacity:0;transform:translate(var(--x),var(--y))}}
.eye{animation:eye .6s ease-out 1.3s both}
@keyframes eye{from{opacity:0}}
.w{animation:w 7s ease-in-out infinite}
@keyframes w{0%,34%,100%{transform:none}12%{transform:translate(var(--a),var(--b))}23%{transform:translate(1px,2px)}}
.head{animation:head 9s ease-in-out 3s infinite}
@keyframes head{0%,50%,100%{transform:none}58%,76%{transform:rotate(-5deg)}86%{transform:rotate(2deg)}}
.near{animation:type .45s ease-in-out 2.4s infinite alternate}
.far{animation:type .45s ease-in-out 2.6s infinite alternate-reverse}
@keyframes type{from{transform:rotate(-1.4deg)}to{transform:rotate(1.4deg)}}
.lid{opacity:0;animation:lid 5s step-end 3s infinite}
@keyframes lid{0%,97%{opacity:0}94%{opacity:1}}
@media (prefers-reduced-motion:reduce){.in{animation-name:near}}
@keyframes near{from{opacity:0;transform:translate(calc(var(--x)*.2),calc(var(--y)*.2))}}
"""


def n(value):
    return f"{value:.1f}".rstrip("0").rstrip(".")


def penguin(theme):
    rng = random.Random(404)
    colours = THEMES[theme]["dots"]
    parts = {}
    for x, y, light, role, part, name in DOTS:
        shade = 2 if light > 0.3 else 0 if light < -0.3 else 1
        radius = {"screen": 4.1, "beak": 4.2, "cheek": 4.3, "cheek2": 4.3}.get(name, 4.7) + 0.5 * light
        # The ripple runs from the chair to the beak, one band of dots at a time.
        key = (round((x * 0.8 - y * 0.35) / 34), rng.randrange(3))
        px, py = PIVOTS.get(part, (0, 0))
        group = parts.setdefault(part, {}).setdefault(key, {})
        group.setdefault((colours[role][shade], round(radius * 4) / 4), []).append(f"M{n(x - px)} {n(y - py)}h0")

    def dots(part):
        out = ""
        for (band, layer), paths in sorted(parts[part].items()):
            angle, far = rng.uniform(0, math.tau), rng.uniform(90, 330)
            lift = (4, 8, 13)[layer]
            out += (f'<g class="in" style="--x:{math.cos(angle) * far:.0f}px;--y:{math.sin(angle) * far:.0f}px;'
                    f'animation-delay:{rng.random() * 0.7:.2f}s"><g class="w" style="--a:{-lift * 0.45:.0f}px;--b:-{lift}px;'
                    f'animation-delay:{2.6 + (band + 4) * 0.13 + layer * 0.07:.2f}s">'
                    + "".join(f'<path stroke="{c}" stroke-width="{n(2 * r)}" d="{"".join(d)}"/>' for (c, r), d in paths.items())
                    + "</g></g>")
        return out

    def moving(part, extra=""):
        px, py = PIVOTS[part]
        return f'<g transform="translate({px} {py})"><g class="{part}">{dots(part)}{extra}</g></g>'

    head = colours["head"][1]
    eye = ('<g class="eye"><g transform="translate(70 -130)" stroke="none"><circle r="19" fill="#fffdf7"/><circle cx="5" cy="2" r="11.500" fill="#14130f"/>'
           f'<circle cx="9.500" cy="-2" r="3.800" fill="#fffdf7"/><g class="lid"><circle r="21" fill="{head}"/>'
           '<path d="M-15 1Q0 12 15 2" stroke="#fffdf7" stroke-width="5" fill="none"/></g></g></g>')
    return dots("chair") + moving("far") + dots("body") + dots("legs") + dots("laptop") + moving("near") + moving("head", eye)


def planet(theme):
    """A turning globe: each dot moves on to its neighbour's place, then starts again."""
    colours = THEMES[theme]["dots"]
    cx, cy, size = PLANET
    ring, front = [], []
    rows = 11
    globe = ""
    for row in range(rows):
        lat = math.pi * ((row + 0.5) / rows - 0.5)
        around = max(3, round(rows * 2 * math.cos(lat)))
        role = "blue" if row in (0, 1, 7) else "amber" if row in (3, 8, 10) else "orange"
        for k in range(-around // 4 - 1, around // 4 + 1):
            xs, rs = [], []
            for step in range(7):
                lon = math.tau * (k + step / 6) / around
                xs.append(n(size * math.cos(lat) * math.sin(lon)))
                rs.append(n(max(0, 5.6 * math.sqrt(max(0, math.cos(lon))) * (0.72 + 0.28 * math.cos(lat)))))
            if set(rs) == {"0"}:
                continue
            globe += (f'<circle cx="{xs[0]}" cy="{n(size * math.sin(lat))}" r="{rs[0]}" fill="{colours[role][1]}">'
                      f'<animate attributeName="cx" values="{";".join(xs)}" dur="{30 / around:.2f}s" repeatCount="indefinite"/>'
                      f'<animate attributeName="r" values="{";".join(rs)}" dur="{30 / around:.2f}s" repeatCount="indefinite"/></circle>')
    # The ring: dots running round an ellipse, hidden while they are behind the globe.
    count, wide, tall = 42, 112, 27
    line = f'pathLength="{count}" stroke-dasharray="0 1" stroke="{colours["ring"][1]}" stroke-width="7.5" fill="none"'
    run = '<animate attributeName="stroke-dashoffset" from="0" to="-1" dur=".9s" repeatCount="indefinite"/>'
    path = f'd="M-{wide} 0A{wide} {tall} 0 0 0 {wide} 0A{wide} {tall} 0 0 0 -{wide} 0"'
    ring = (f'<mask id="behind" maskUnits="userSpaceOnUse" x="-140" y="-90" width="280" height="180">'
            f'<path d="M-140-90h280v180h-280z" fill="#fff"/><path d="M-{size + 5} 0A{size + 5} {size + 5} 0 0 1 {size + 5} 0z" fill="#000"/></mask>'
            f'<mask id="over" maskUnits="userSpaceOnUse" x="-140" y="-90" width="280" height="180"><path d="M-140-90h280v180h-280z" fill="#fff"/>'
            f'<path d="M-{wide} 0A{wide} {tall} 0 0 0 {wide} 0" stroke="#000" stroke-width="17" fill="none"/></mask>')
    return (ring + f'<g transform="translate({cx} {cy}) rotate(-20)" stroke-linecap="round"><g mask="url(#over)">{globe}</g>'
            f'<g mask="url(#behind)"><path {path} {line}>{run}</path></g></g>')


def loose(theme):
    """Dots that leave the laptop for the planet, and a few stars."""
    colours = THEMES[theme]["dots"]
    out = ""
    for i in range(9):
        role = ("amber", "orange", "blue")[i % 3]
        bend = 60 * math.sin(i * 2.4)
        out += (f'<circle r="{4.6 - i % 3 * 0.7:.1f}" fill="{colours[role][1]}" opacity="0">'
                f'<animateMotion path="M840 440C{890 + bend:.0f} 400 {870 - bend:.0f} 340 {884 + bend * 0.5:.0f} 280" dur="5.4s" begin="{2 + i * 0.6:.1f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.15;.8;1" dur="5.4s" begin="{2 + i * 0.6:.1f}s" repeatCount="indefinite"/></circle>')
    for x, y, r, role in ((262, 196, 5, "amber"), (332, 118, 4, "blue"), (212, 300, 5, "orange"), (640, 120, 4, "ring"), (968, 372, 4.5, "blue")):
        out += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{colours[role][1]}"/>'
    return out


def facts(x, y, theme, size, line, keys):
    c = THEMES[theme]
    out = [f'<text x="{x}" y="{y}" font-weight="700" font-size="{size + 2}">'
           f'<tspan fill="{c["key"]}">gurpreet</tspan>@<tspan fill="{c["key"]}">arch</tspan></text>',
           f'<path d="M{x} {y + 13}h{keys + 60}" stroke="{c["dim"]}" stroke-opacity=".5"/>']
    y += line + 14
    for key, value in FACTS:
        if key:
            out.append(f'<text x="{x}" y="{y}" fill="{c["key"]}" font-weight="600" font-size="{size}">{key}</text>')
        out.append(f'<text x="{x + keys}" y="{y}" font-size="{size}">{escape(value)}</text>')
        y += line
    return "".join(out)


def header(theme, phone):
    if phone:
        width, height, scale, x, y = 400, 566, .36, 63, 0
        info = facts(8, 358, theme, 13, 25, 94)
    else:
        width, height, scale, x, y = 846, 366, .405, 10, 4
        info = facts(384, 78, theme, 14, 30, 112)
    label = escape("; ".join(f"{k}: {v}" if k else v for k, v in FACTS))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
            f'role="img" aria-label="{label}"><style>{STYLE}</style><g transform="translate({x} {y}) scale({scale}) translate(-190 -84)">'
            f'{planet(theme)}{loose(theme)}<g stroke-linecap="round" fill="none">{penguin(theme)}</g></g>'
            f'<g fill="{THEMES[theme]["text"]}">{info}</g></svg>\n')


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for theme in THEMES:
        (OUT / f"wide-{theme}.svg").write_text(header(theme, False))
        (OUT / f"phone-{theme}.svg").write_text(header(theme, True))
