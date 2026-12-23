"""Draw the two moving pictures on this page: the header and the link to my site.

    pip install fonttools brotli
    python source/header.py Onest.woff2

The penguin is a list of dots (penguin-dots.json). Each part of it is its own
group, so the head and arms can move. The words are turned into shapes, because
GitHub doesn't load fonts inside pictures.
"""
import json
import math
import random
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = Path(__file__).parent
OUT = HERE.parent / "header"
PENGUIN = json.loads((HERE / "penguin-dots.json").read_text())

PAGE, INK, SOFT = "#f6f3ea", "#14130f", "#5d584b"
ORANGE, AMBER, BLUE = "#e2521d", "#f0a02c", "#2f6fc0"
ROLE = ["AI engineering, ML systems", "and software development"]
FACTS = [
    ("Studying", ["Computer science at", "Chandigarh University, class of 2029"]),
    ("Looking for", ["A software development internship,", "summer 2027"]),
    ("Running", ["Arch Linux. Deleted the kernel once.", "It was a long night."]),
]
MOVES = """
.fly{animation:fly 1.5s cubic-bezier(.2,.8,.2,1) both}
@keyframes fly{from{opacity:0;transform:translate(var(--x),var(--y))}}
.head{animation:head 7s ease-in-out 2s 6}
@keyframes head{0%,55%,100%{transform:none}62%,80%{transform:rotate(-5deg)}88%{transform:rotate(2deg)}}
.near{animation:type .5s ease-in-out 2s 84 alternate}
.far{animation:type .5s ease-in-out 2.25s 84 alternate-reverse}
@keyframes type{from{transform:rotate(-1.6deg)}to{transform:rotate(1.6deg)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


class Type:
    def __init__(self, path):
        self.path, self.cuts = path, {}

    def cut(self, weight):
        if weight not in self.cuts:
            font = instantiateVariableFont(TTFont(self.path), {"wght": weight})
            self.cuts[weight] = font, font.getGlyphSet(), font.getBestCmap()
        return self.cuts[weight]

    def draw(self, words, x, y, size, weight, colour, tight=0.0):
        font, glyphs, cmap = self.cut(weight)
        scale = size / font["head"].unitsPerEm
        pen = SVGPathPen(glyphs, ntos=lambda n: f"{n:.1f}".rstrip("0").rstrip("."))
        for letter in words:
            glyph = glyphs[cmap[ord(letter)]]
            glyph.draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
            x += glyph.width * scale + tight * size
        self.end = x
        return f'<path fill="{colour}" d="{pen.getCommands()}"/>'


def n(value):
    return f"{value:.1f}".rstrip("0").rstrip(".")


def strokes(dots):
    """Dots as zero-length round lines, one path for each colour and size."""
    paths = {}
    for x, y, r, colour in dots:
        paths.setdefault((colour, round(r * 5) / 5), []).append(f"M{n(x)} {n(y)}h0")
    return "".join(f'<path stroke="{c}" stroke-width="{n(2 * r)}" d="{"".join(p)}"/>'
                   for (c, r), p in paths.items())


def penguin(spread=170, pieces=7):
    rng = random.Random(404)
    colours = [INK, ORANGE, AMBER]
    parts = {name: [] for name in PENGUIN["parts"]}
    for x, y, r, colour, part in PENGUIN["dots"]:
        parts[PENGUIN["parts"][part]].append((x, y, r, colours[colour]))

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


def ground(cx, top, radius, width, height):
    """The top of a planet, cut open so its layers show."""
    dots, depth, layer = [], 0, 0
    while top + depth < height + 60:
        r = radius - depth
        colour = INK if depth < 21 else BLUE if depth < 43 else AMBER if depth < 65 else ORANGE
        count = int(2 * math.pi * r / 7.4)
        for i in range(count):
            a = 2 * math.pi * (i + layer % 2 / 2) / count
            x, y = cx + r * math.sin(a), top + radius - r * math.cos(a)
            if -4 < x < width + 4 and y < height + 4:
                dots.append((x, y, 2.9 if depth < 21 else 2.6, colour))
        depth += 7.2
        layer += 1
    return strokes(dots)


def facts(font, x, y, size, line, gap):
    out = []
    for label, rows in FACTS:
        out.append(font.draw(label, x, y, size, 700, INK))
        for row in rows:
            out.append(font.draw(row, x + gap, y, size, 450, SOFT))
            y += line
        y += line * .45
    return "".join(out)


def svg(width, height, label, inside, css=MOVES):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" '
            f'height="{height}" role="img" aria-label="{label}"><style>{css}</style>'
            f'<clipPath id="card"><rect width="{width}" height="{height}" rx="14"/></clipPath>'
            f'<g clip-path="url(#card)"><rect width="{width}" height="{height}" fill="{PAGE}"/>{inside}</g></svg>\n')


def dotted(inside, transform=""):
    return f'<g fill="none" stroke-linecap="round" transform="{transform}">{inside}</g>'


def header(font, phone):
    if phone:
        width, height, scale = 400, 630, .275
        px, top, left = 112, 582, 24
        words = (font.draw("Gurpreet", left, 74, 60, 800, INK, -.045)
                 + font.draw("Singh", left, 128, 60, 800, INK, -.045)
                 + "".join(font.draw(r, left, 166 + 23 * i, 18, 650, INK) for i, r in enumerate(ROLE))
                 + facts(font, left, 226, 13.5, 19, 88))
    else:
        width, height, scale = 846, 420, .385
        px, top, left = 510, 366, 36
        words = (font.draw("Gurpreet", left, 92, 70, 800, INK, -.045)
                 + font.draw("Singh", left, 155, 70, 800, INK, -.045)
                 + "".join(font.draw(r, left, 198 + 25 * i, 20, 650, INK) for i, r in enumerate(ROLE))
                 + facts(font, left, 268, 14.5, 20, 96))
    wheels = 934  # lowest point of the chair, in the penguin's own units
    centre = px + (470 - 190) * scale
    return svg(width, height, "Gurpreet Singh. " + " ".join(ROLE) + ".",
               dotted(ground(centre, top, 620 if not phone else 420, width, height))
               + dotted(penguin(), f"translate({px} {top - 3 - wheels * scale:.1f}) scale({scale}) translate(-190 0)")
               + words)


def body(path):
    """The solid penguin without its stars and planet, for places too small for dots."""
    drawing = path.read_text()
    return drawing[drawing.index(">", drawing.index("<svg")) + 1:drawing.rindex("</svg>")]


def visit(font, phone):
    """A strip that links to my site. The penguin flies in on its chair and hovers."""
    if phone:
        width, height, scale, x, y, small, big, left = 400, 132, .115, 296, 16, 14, 17, 24
    else:
        width, height, scale, x, y, small, big, left = 846, 132, .125, 690, 10, 16, 25, 36
    css = """
#stars,#planet{display:none}
.in{animation:in 2.4s cubic-bezier(.2,.75,.2,1) both}
@keyframes in{from{transform:translate(-%dpx,46px) rotate(9deg)}}
.hover{animation:hover 3.2s ease-in-out 2.4s 14 alternate}
@keyframes hover{to{transform:translateY(-7px) rotate(-2deg)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
""" % (x + 130)
    chair = body(HERE / "penguin.svg")
    words = (font.draw("See the projects move on my site", left, 60, small, 450, SOFT)
             + font.draw("gurpreetsingh-dev.vercel.app", left, 60 + big * 1.25, big, 750, INK, -.02))
    return svg(width, height, "See the projects move on my site, gurpreetsingh-dev.vercel.app",
               words + f'<g transform="translate({x} {y})"><g class="in"><g class="hover">'
               f'<g transform="scale({scale}) translate(-190 -80)">{chair}</g></g></g></g>', css)


if __name__ == "__main__":
    font = Type(sys.argv[1])
    OUT.mkdir(exist_ok=True)
    (OUT / "wide.svg").write_text(header(font, False))
    (OUT / "phone.svg").write_text(header(font, True))
    (OUT / "site-wide.svg").write_text(visit(font, False))
    (OUT / "site-phone.svg").write_text(visit(font, True))
