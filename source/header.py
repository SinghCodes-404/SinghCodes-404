"""Draw the header: my penguin in dots, with a few facts beside it.

    python source/header.py

The penguin is a list of dots (penguin-dots.json). Each part of it is its own
group, so the head and arms can move.
"""
import json
import random
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
OUT = HERE.parent / "penguin"
PENGUIN = json.loads((HERE / "penguin-dots.json").read_text())

FACTS = [
    ("OS", "Arch Linux, btw"),
    ("Host", "Chandigarh University, CSE '29"),
    ("Kernel", "deleted it once. It was a long night."),
    ("Languages", "Java, Python, C++, SQL"),
    ("Working on", "Python backend, SQL,"),
    ("", "data structures, machine learning"),
    ("Looking for", "a summer 2027 internship"),
]
THEMES = {
    "dark": dict(text="#e6edf3", dim="#9198a1", key="#ffb638", dots=dict(
        head="#3558d6", body="#5b8cff", arm="#3558d6", far="#2b47a8", belly="#f4f1e8", orange="#ff6b35", deep="#c94a1c", amber="#ffb638",
        chair="#38b2a3", base="#23786f", lap="#aeb9c7", screen="#ffe9a8", ring="#c9b6ff", white="#ffffff", black="#14130f")),
    "light": dict(text="#1f2328", dim="#59636e", key="#1f3f9e", dots=dict(
        head="#1b2f7a", body="#4673dc", arm="#1b2f7a", far="#15265f", belly="#dbe3f1", orange="#ee5622", deep="#b8430f", amber="#f5a31a",
        chair="#1f9486", base="#14655c", lap="#6b7686", screen="#ffd766", ring="#8a6fd6", white="#ffffff", black="#14130f")),
}
STYLE = """
text{font-family:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace;white-space:pre}
.fly{animation:fly 1.5s cubic-bezier(.2,.8,.2,1) both}
@keyframes fly{from{opacity:0;transform:translate(var(--x),var(--y))}}
.head{animation:head 8s ease-in-out 2s infinite}
@keyframes head{0%,55%,100%{transform:none}62%,80%{transform:rotate(-5deg)}88%{transform:rotate(2deg)}}
.near{animation:type .45s ease-in-out 2s infinite alternate}
.far{animation:type .45s ease-in-out 2.2s infinite alternate-reverse}
@keyframes type{from{transform:rotate(-1.6deg)}to{transform:rotate(1.6deg)}}
@media (prefers-reduced-motion:reduce){.fly{animation:none}}
"""


def n(value):
    return f"{value:.1f}".rstrip("0").rstrip(".")


def strokes(dots):
    """Dots as zero-length round lines, one path for each colour and size."""
    paths = {}
    for x, y, r, colour in dots:
        paths.setdefault((colour, round(r * 5) / 5), []).append(f"M{n(x)} {n(y)}h0")
    return "".join(f'<path stroke="{c}" stroke-width="{n(2 * r)}" d="{"".join(p)}"/>'
                   for (c, r), p in paths.items())


def penguin(colours, spread=170, pieces=7):
    rng = random.Random(404)
    parts = {name: [] for name in PENGUIN["parts"]}
    for x, y, r, colour, part in PENGUIN["dots"]:
        parts[part].append((x, y, r, colours[colour]))

    def part(name, pivot=(0, 0)):
        groups = [[] for _ in range(1 if name == "eyes" else pieces)]
        for x, y, r, c in parts[name]:
            rng.choice(groups).append((x - pivot[0], y - pivot[1], r, c))
        return "".join(
            f'<g class="fly" style="--x:{rng.gauss(0, spread):.0f}px;--y:{rng.gauss(0, spread):.0f}px;'
            f'animation-delay:{rng.random() * .6:.2f}s">{strokes(g)}</g>' for g in groups if g)

    def moving(css, names):
        px, py = PENGUIN["pivots"][names[0]]
        inside = "".join(part(name, (px, py)) for name in names)
        return f'<g transform="translate({px} {py})"><g class="{css}">{inside}</g></g>'

    return (part("stars") + part("planet") + part("chair") + moving("far", ["arm-far"])
            + part("body") + part("legs") + part("laptop") + moving("near", ["arm-near"])
            + moving("head", ["head", "eyes"]))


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
            f'role="img" aria-label="{label}"><style>{STYLE}</style>'
            f'<g transform="translate({x} {y}) scale({scale}) translate(-190 -84)" stroke-linecap="round" fill="none">{penguin(THEMES[theme]["dots"])}</g>'
            f'<g fill="{THEMES[theme]["text"]}">{info}</g></svg>\n')


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for theme in THEMES:
        (OUT / f"wide-{theme}.svg").write_text(header(theme, False))
        (OUT / f"phone-{theme}.svg").write_text(header(theme, True))
