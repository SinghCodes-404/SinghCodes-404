"""Draw the last year on GitHub as a night sky: one star for every day with contributions.

    python source/sky.py days.json out/

days.json is a list of [date, count]. The more a day has, the bigger its star.
The penguin flies through the brightest star of each week.
"""
import datetime
import hashlib
import json
import math
import random
import re
import sys
from pathlib import Path

from drawing import AMBER, HERE, MOODS, ORANGE, PAGE, Type, card, dotted, ground, solid, strokes

FONT = Type(HERE / "Onest.woff2")
NIGHT, CREAM, DIM = "#14130f", "#f6f3ea", "#8f8976"
FLIGHT, REST = 26, 7


def luck(text):
    return int(hashlib.sha256(text.encode()).hexdigest()[:8], 16) / 0xFFFFFFFF


def star(r, colour):
    """A ball of dots, bright in the middle."""
    if r < 4.5:
        return f'<circle r="{r * .62:.1f}" fill="{colour}"/>'
    dots, ring, gap = [(0, 0, 1.6, colour)], 1, 3.6
    while ring * gap <= r:
        d = ring * gap
        k = max(6, int(2 * math.pi * d / gap))
        for i in range(k):
            a = 2 * math.pi * (i + ring % 2 / 2) / k
            dots.append((d * math.cos(a), d * math.sin(a), max(.5, 1.75 * (1 - (d / r) ** 2 * .72)), colour))
        ring += 1
    return dotted(strokes(dots))


def sky(days, phone):
    width, height = (400, 400) if phone else (846, 400)
    left, right = (26, 352) if phone else (44, 770)
    top, bottom = (140, 312) if phone else (132, 300)
    grow = 2.4 if phone else 3.1
    count = len(days)
    place = lambda i: left + (right - left) * i / (count - 1)
    middle, swing = (top + bottom) / 2, (bottom - top) / 2
    out, spots, rng = [], [], random.Random(7)
    for i in range(150 if phone else 300):  # far away stars, only for depth
        out.append(f'<circle cx="{rng.random() * width:.0f}" cy="{rng.random() * height:.0f}" r="{.4 + .5 * rng.random():.1f}" fill="{CREAM}" opacity="{.12 + .3 * rng.random():.2f}"/>')
    out.append(dotted(ground(width * .5, height - 50, 900 if phone else 1500, width, height)))
    months = []
    for i, (date, n_) in enumerate(days):
        d = datetime.date.fromisoformat(date)
        if d.day == 1 and (not phone or d.month % 3 == 1):
            months.append((place(i), d.strftime("%b")))
        if n_:
            y = middle + swing * (.5 * math.sin(i / count * 9.2 + .6) + .5 * (2 * luck(date) - 1))
            spots.append((i, place(i), y, n_))
    weeks = {}
    for s in spots:
        w = s[0] // 7
        if w not in weeks or s[3] > weeks[w][3]:
            weeks[w] = s
    first = [(s[1], s[2]) for s in weeks.values()] or [(right, middle)]
    stops = [(first[0][0] - 130, middle)] + first
    # a smooth line through the stops
    path, lengths = f"M{stops[0][0]:.0f} {stops[0][1]:.0f}", [0]
    for a, b in zip(stops, stops[1:]):
        m = (b[0] - a[0]) / 2
        path += f"C{a[0] + m:.0f} {a[1]:.0f} {b[0] - m:.0f} {b[1]:.0f} {b[0]:.0f} {b[1]:.0f}"
        pts = [[(1 - u) ** 3 * a[k] + 3 * u * (1 - u) ** 2 * (a[k] if k else a[0] + m) + 3 * u * u * (1 - u) * (b[k] if k else b[0] - m) + u ** 3 * b[k] for k in (0, 1)] for u in [j / 12 for j in range(13)]]
        lengths.append(lengths[-1] + sum(math.dist(p, q) for p, q in zip(pts, pts[1:])))
    total, whole = lengths[-1] or 1, FLIGHT + REST
    when = lambda x: next((lengths[k] + (lengths[k + 1] - lengths[k]) * (x - stops[k][0]) / max(1, stops[k + 1][0] - stops[k][0])
                           for k in range(len(stops) - 1) if x <= stops[k + 1][0]), total) / total * FLIGHT / whole
    out.append(f'<path d="{path}" fill="none" stroke="{DIM}" stroke-width="1.1" stroke-dasharray="1 5" stroke-linecap="round" opacity=".8"/>')
    for i, x, y, n_ in sorted(spots, key=lambda s: -s[3]):
        r = min(2.6 + grow * math.sqrt(n_), 30 if phone else 38)
        colour = ORANGE if n_ >= 50 else AMBER if n_ >= 10 else CREAM
        t = min(max(when(x), .004), .97)
        lit = f'keyTimes="0;{t:.4f};{t + .012:.4f};{t + .03:.4f};1" dur="{whole}s" repeatCount="indefinite"'
        out.append(f'<g transform="translate({x:.1f} {y:.1f})"><g>{star(r, colour)}'
                   f'<animate attributeName="opacity" values=".4;.4;1;1;1" {lit}/>'
                   f'<animateTransform attributeName="transform" type="scale" values=".6;.6;1.35;1;1" {lit}/></g></g>')
    for x, name in months:
        out.append(FONT.draw(name, x - 10, height - 66, 12, 500, DIM))
    s = solid(.088 if phone else .1, -28, -98, "work")
    inner = s[s.index('<g id="chair">'):]
    drawing = inner[:inner.rindex("</g></g></g>")]
    shape = re.sub(r' id="[^"]*"', "", re.sub(r'<clipPath.*?</clipPath>', "", drawing)).replace('clip-path="url(#body-clip)"', 'display="none"')
    shape = re.sub(r'<circle[^>]*display:none[^>]*/>', "", shape)
    halo = f'<g class="halo">{shape}</g>'
    sc = .088 if phone else .1
    lx, ly = stops[-1]
    out.append(f'<g transform="translate({lx:.0f} {ly:.0f})"><animateMotion dur="{whole}s" repeatCount="indefinite" calcMode="spline" keyTimes="0;{FLIGHT / whole:.4f};1" keyPoints="0;1;1" keySplines="0 0 1 1;0 0 1 1" path="{path}"/>'
               f'<animateTransform attributeName="transform" type="translate" values="0 0;0 0" dur="{whole}s" repeatCount="indefinite"/>'
               f'<g transform="translate({-300 * sc:.1f} {-850 * sc:.1f}) scale({sc}) translate(-190 -110)">{halo}<g class="p-work">{drawing}</g></g></g>')
    sum_, active = sum(n_ for _, n_ in days), len(spots)
    if phone:
        out.append(FONT.draw("My last year on GitHub", 22, 46, 25, 800, CREAM, -.03) + FONT.draw("Every star is a day I contributed.", 22, 70, 14, 450, DIM)
                   + FONT.draw(f"{sum_:,} contributions on {active} days", 22, 91, 14, 650, AMBER))
    else:
        out.append(FONT.draw("My last year on GitHub", 36, 56, 32, 800, CREAM, -.035) + FONT.draw("Every star is a day I contributed. Busier days make bigger stars.", 36, 82, 15.5, 450, DIM))
        words = f"{sum_:,} contributions on {active} days"
        FONT.draw(words, 0, 0, 15.5, 650, AMBER)
        out.append(FONT.draw(words, 810 - FONT.end, 54, 15.5, 650, AMBER))
    css = MOODS + ".p-work #head{animation:none!important}.halo *{fill:#f6f3ea!important;stroke:#f6f3ea!important;stroke-width:34!important;stroke-linejoin:round}"
    return card(width, height, f"My last year on GitHub as a night sky: {sum_} contributions on {active} days. Every star is a day with contributions.", "".join(out), css).replace(f'fill="{PAGE}"/>', f'fill="{NIGHT}"/>', 1)


if __name__ == "__main__":
    days = json.loads(Path(sys.argv[1]).read_text())
    out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    (out / "sky.svg").write_text(sky(days, False))
    (out / "sky-phone.svg").write_text(sky(days, True))
