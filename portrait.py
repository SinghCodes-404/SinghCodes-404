"""Turn a picture into an animated SVG header: dots on the left, facts on the right.

    python portrait.py photo.png out/
    python portrait.py --glow logo.png out/

Needs Pillow and numpy. If the picture has a transparent background,
only the subject gets dots. --glow keeps bright parts as big dots in
the light theme too, for things that shine.
"""
import random
import sys
from html import escape
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps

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
    "dark": dict(text="#e6edf3", dim="#9198a1", key="#7ee2b8", dots="#e6edf3"),
    "light": dict(text="#1f2328", dim="#59636e", key="#0a7a55", dots="#1f2328"),
}
COLS = 116      # dots across the picture
WIDTH = 352     # width of the picture on the page
STEP = 4        # distance between dots, before scaling to WIDTH
LEVELS = 9      # number of dot sizes
GROUPS = 64     # dots in one group move together when the picture assembles


def dots(picture, cols, theme, glow):
    """Return (x, y, size) for every dot, size from 1 to LEVELS."""
    picture = picture.convert("LA")
    rows = round(cols * picture.height / picture.width)
    light, alpha = picture.split()
    light = ImageOps.autocontrast(light, cutoff=1, mask=alpha)
    light = np.asarray(light.resize((cols, rows), Image.LANCZOS)) / 255
    alpha = np.asarray(alpha.resize((cols, rows), Image.LANCZOS)) / 255
    # On a dark page dots are light, on a light page dots are ink.
    amount = light if glow or theme == "dark" else 1 - light
    amount = (0.07 + 0.93 * amount) * (alpha > 0.5)
    size = np.ceil(np.sqrt(amount) * LEVELS).astype(int)
    return [(x, y, size[y, x]) for y, x in np.argwhere(size > 0)], rows


def draw_dots(points):
    rng = random.Random(404)
    groups = [{} for _ in range(GROUPS)]
    for x, y, size in points:
        groups[rng.randrange(GROUPS)].setdefault(size, []).append((x, y))
    out = []
    for group in groups:
        dx, dy = rng.gauss(0, 60), rng.gauss(0, 60)
        style = f"--x:{dx:.0f}px;--y:{dy:.0f}px;animation-delay:{rng.random() * .7:.2f}s"
        out.append(f'<g class="d" style="{style}">')
        for size, pts in sorted(group.items()):
            path = "".join(f"M{x * STEP} {y * STEP}h0" for x, y in pts)
            width = STEP * 0.98 * size / LEVELS
            out.append(f'<path d="{path}" stroke-width="{width:.2f}"/>')
        out.append("</g>")
    return "".join(out)


def facts(x, y, theme, size, line, keys):
    c = THEMES[theme]
    out = [f'<text x="{x}" y="{y}" font-weight="700" font-size="{size + 2}">'
           f'<tspan fill="{c["key"]}">gurpreet</tspan>@<tspan fill="{c["key"]}">arch</tspan></text>',
           f'<path d="M{x} {y + 13}h{keys + 60}" stroke="{c["dim"]}" stroke-opacity=".5"/>']
    y += line + 14
    for key, value in FACTS:
        if key:
            out.append(f'<text x="{x}" y="{y}" fill="{c["key"]}" font-weight="600">{key}</text>')
        out.append(f'<text x="{x + keys}" y="{y}">{escape(value)}</text>')
        y += line
    return "".join(out)


def build(picture, theme, phone, glow):
    points, rows = dots(picture, COLS, theme, glow)
    c = THEMES[theme]
    scale = WIDTH / (COLS * STEP)
    pw, ph = WIDTH, round(rows * STEP * scale)
    if phone:
        width, height = 400, ph + 262
        art, info = ((width - pw) // 2, 8), facts(8, ph + 44, theme, 13, 25, 94)
    else:
        width, height = 846, max(ph + 20, 290)
        art, info = (6, (height - ph) // 2), facts(pw + 34, height // 2 - 112, theme, 14, 30, 112)
    label = "; ".join(f"{k}: {v}" if k else v for k, v in FACTS)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{escape(label)}">
<style>
text{{font-family:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace;font-size:{13 if phone else 14}px;white-space:pre}}
.d{{animation:in 1.5s cubic-bezier(.2,.8,.2,1) both}}
@keyframes in{{from{{opacity:0;transform:translate(var(--x),var(--y))}}}}
@media (prefers-reduced-motion:reduce){{.d{{animation:none}}}}
</style>
<g transform="translate({art[0]} {art[1]}) scale({scale:.4f})" stroke="{c["dots"]}" stroke-linecap="round" fill="none">{draw_dots(points)}</g>
<g fill="{c["text"]}">{info}</g>
</svg>
'''


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--glow"]
    glow = "--glow" in sys.argv
    picture, out = Image.open(args[0]), Path(args[1])
    out.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        for phone in (False, True):
            name = f"{'phone' if phone else 'wide'}-{theme}.svg"
            (out / name).write_text(build(picture, theme, phone, glow))
