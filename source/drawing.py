"""Drawing helpers shared by the pictures on this page.

Words become shapes, because GitHub doesn't load fonts inside pictures.
The font is Onest (SIL Open Font License).
"""
import json
import math
import random
import re
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

HERE = Path(__file__).parent
PENGUIN = json.loads((HERE / "penguin-dots.json").read_text())

PAGE, INK, SOFT = "#f6f3ea", "#14130f", "#5d584b"
ORANGE, AMBER, BLUE, GREEN = "#e2521d", "#f0a02c", "#2f6fc0", "#7fb685"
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


def dotted(inside, transform=""):
    return f'<g fill="none" stroke-linecap="round" transform="{transform}">{inside}</g>'


class Mono(Type):
    def cut(self, weight):
        if 0 not in self.cuts:
            f = TTFont(self.path); self.cuts[0] = f, f.getGlyphSet(), f.getBestCmap()
        return self.cuts[0]

def solid(scale, x, y, mood="", t=1, stars=False):
    s = (HERE / "penguin.svg").read_text()
    s = s[s.index('<g id="stars">'):s.rindex("</svg>")]
    if not stars:
        s = s[s.index('<g id="chair">'):]
    if mood == "panic":
        s = re.sub(r'(<path id="screen"[^>]*fill=")[^"]*', r'\1' + ORANGE, s)
        s = re.sub(r'<path id="brow"[^>]*/>', '', s)
        s = s.replace('cx="555" cy="222" r="11"', 'cx="552" cy="220" r="7"').replace('cx="559.500" cy="218.500" r="3.600"','cx="554" cy="218" r="2"')
    if mood == "sad":
        s = re.sub(r'(<path id="screen"[^>]*fill=")[^"]*', r'\1' + "#3b382f", s)
        s = re.sub(r'<path id="brow"[^>]*/>', '<path id="brow" d="M526 214C540 208 560 210 576 218V194H526Z" fill="#14130f"/>', s)
    return (f'<g transform="translate({x} {y}) scale({scale})"><g class="p-{mood}" style="--t:{t:.2f}s"><g transform="translate(-190 -110)">{s}</g></g></g>')

MOODS = """
#head{transform-origin:480px 350px}#arm-near{transform-origin:450px 440px}#arm-far{transform-origin:610px 440px}
.p-work #arm-near{animation:t .34s ease-in-out infinite alternate}.p-work #arm-far{animation:t .34s ease-in-out .17s infinite alternate}
@keyframes t{from{transform:rotate(-2deg)}to{transform:rotate(2.5deg)}}
.p-work #head{animation:nod 6s ease-in-out infinite}@keyframes nod{0%,60%,100%{transform:none}70%,88%{transform:rotate(-6deg)}}
.p-panic #head{animation:shake .5s ease-in-out var(--t) 5 alternate}@keyframes shake{from{transform:rotate(-7deg)}to{transform:rotate(7deg)}}
.p-panic #head{transform:rotate(-5deg)}
.p-sad #head{transform:rotate(17deg);animation:sink 1.4s ease-in var(--t) both}@keyframes sink{from{transform:none}to{transform:rotate(17deg)}}
.p-happy{animation:spin 1.5s cubic-bezier(.3,.1,.2,1) var(--t) 3;transform-origin:280px 0}@keyframes spin{0%{transform:scaleX(1)}50%{transform:scaleX(-1)}100%{transform:scaleX(1)}}
"""

def card(width, height, label, inside, css):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{label}">'
            f'<style>{css}</style><clipPath id="card"><rect width="{width}" height="{height}" rx="14"/></clipPath>'
            f'<g clip-path="url(#card)"><rect width="{width}" height="{height}" fill="{PAGE}"/>{inside}</g></svg>\n')

def wrap(text, limit):
    rows, row = [], ""
    for w in text.split():
        if len(row) + len(w) + 1 > limit and row: rows.append(row); row = w
        else: row = (row + " " + w).strip()
    return rows + [row]
