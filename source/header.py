"""Draw the header: my penguin at work, with a few facts beside it.

    python source/header.py

The feathers are tapered cuts laid along the curves of the body.
"""

import math
import random
from html import escape
from pathlib import Path

OUT = Path(__file__).parent.parent / "mascot"

FACTS = [
    ("OS", "Arch Linux, btw"),
    ("Host", "Chandigarh University, CSE '29"),
    ("Kernel", "deleted it once. It was a long night."),
    ("Languages", "Java, Python, C++, SQL"),
    ("Working on", "Python backend, SQL,"),
    ("", "data structures, machine learning"),
    ("Looking for", "a summer 2027 internship"),
]
TEXT = {
    "dark": dict(text="#e6edf3", dim="#9198a1", key="#ffc145"),
    "light": dict(text="#1f2328", dim="#59636e", key="#0d5669"),
}
COLOURS = {
    "dark": {
        "line": "#0d1117",
        "head": "#0f5c73",
        "body": "#137a8f",
        "arm": "#0f667c",
        "lit": "#9be8e0",
        "shade": "#0a3f52",
        "belly": "#fbf3df",
        "bshade": "#8fc4bf",
        "orange": "#ff6a3d",
        "deep": "#c4401d",
        "amber": "#ffc145",
        "chair": "#d9472b",
        "clit": "#ffb08a",
        "cshade": "#8f2a19",
        "metal": "#d9d3c3",
        "mshade": "#9b9584",
        "screen": "#fff3bf",
        "ring": "#fbf3df",
        "star": "#ffc145",
    },
    "light": {
        "line": "#082f3d",
        "head": "#0c4a5e",
        "body": "#11687c",
        "arm": "#0d5669",
        "lit": "#a6eee6",
        "shade": "#07303f",
        "belly": "#fff8e8",
        "bshade": "#8fc4bf",
        "orange": "#f95f31",
        "deep": "#b93a18",
        "amber": "#ffb732",
        "chair": "#d9472b",
        "clit": "#ffb394",
        "cshade": "#8f2a19",
        "metal": "#d5cfbf",
        "mshade": "#938d7c",
        "screen": "#ffefb0",
        "ring": "#082f3d",
        "star": "#f95f31",
    },
}
STYLE = """
text{font-family:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace;white-space:pre}
.head{animation:head 8s ease-in-out 1s infinite}
@keyframes head{0%,55%,100%{transform:none}62%,80%{transform:rotate(-5deg)}88%{transform:rotate(2deg)}}
.near{animation:type .45s ease-in-out infinite alternate}.far{animation:type .45s ease-in-out .2s infinite alternate-reverse}
@keyframes type{from{transform:rotate(-1.6deg)}to{transform:rotate(1.6deg)}}
.lid{opacity:0;animation:lid 5s step-end 1s infinite}@keyframes lid{0%,100%{opacity:0}94%{opacity:1}97%{opacity:0}}
.drift{animation:drift 7s ease-in-out infinite alternate}@keyframes drift{from{transform:translateY(-5px)}to{transform:translateY(6px)}}
.tw{animation:tw 4s ease-in-out infinite alternate}@keyframes tw{from{opacity:1}to{opacity:.35}}
"""

# The outlines, as SVG paths. BACK and FRONT are the two sides of the body.
BACK = [(388, 322), (318, 394), (286, 556), (338, 692)]
FRONT = [(566, 338), (660, 450), (664, 612), (590, 692)]
BODY = "M388 322C318 394 286 556 338 692H590C664 612 660 450 566 338Z"
ARM = "M412 420C372 482 398 566 476 600C540 626 606 624 650 612C668 605 664 588 645 585C574 576 520 542 500 472C486 410 432 386 412 420Z"
HEAD = "M392 366C380 330 378 298 384 258C392 186 436 142 498 142C554 142 590 174 600 220C642 226 694 240 730 264C740 271 735 281 724 281C684 278 644 278 602 282C594 314 584 334 582 360C530 400 420 410 392 366Z"
BELLY = "M590 316C520 380 474 520 506 720H720V316Z"
CHAIR_BACK = "M238 402C236 370 284 362 290 394C300 500 306 600 356 700L326 724C268 640 242 524 238 402Z"
SEAT = "M300 704C300 690 312 684 326 684H626C652 684 662 696 660 710C658 726 644 734 626 734H336C312 734 300 720 300 704Z"
CHEEK = "M446 246C488 236 510 268 517 306C523 336 546 352 576 354C552 396 470 396 444 348C428 316 426 260 446 246Z"
CHEEK2 = "M446 246C488 236 510 268 517 306C520 320 526 331 536 339C502 346 476 326 464 298C456 278 448 262 440 251Z"
FOOT = "M660 640C686 630 730 634 768 648C784 654 786 670 772 674C764 676 756 675 750 672C748 684 734 690 722 682C716 692 698 692 690 682C672 682 656 676 652 664C650 654 652 644 660 640Z"
THIGH = "M480 696C500 650 552 634 600 634C622 634 642 638 660 642C684 648 686 690 664 696Z"
FAR = "M600 420C650 456 676 530 716 578C730 598 716 610 698 604C656 590 612 560 600 510Z"


def n(value):
    return f"{value:.1f}".rstrip("0").rstrip(".")


def bez(p, t):
    a, b, c, d = p
    u = 1 - t
    return tuple(u**3 * a[i] + 3 * u * u * t * b[i] + 3 * u * t * t * c[i] + t**3 * d[i] for i in (0, 1))


def cut(pts, w, col):
    """A tapered cut along points, thickest in the middle."""
    L = []
    Rr = []
    for i, (x, y) in enumerate(pts):
        a = pts[max(0, i - 1)]
        b = pts[min(len(pts) - 1, i + 1)]
        d = math.dist(a, b) or 1
        h = w / 2 * math.sin(math.pi * i / (len(pts) - 1))
        nx, ny = -(b[1] - a[1]) / d * h, (b[0] - a[0]) / d * h
        L.append((x + nx, y + ny))
        Rr.append((x - nx, y - ny))
    return "M" + "L".join(f"{n(x)} {n(y)}" for x, y in L + Rr[::-1]) + "Z"


def feathers(edgeA, edgeB, s0, s1, rows, cols, ln, w, col, seed=4, fade=1):
    r = random.Random(seed)
    d = ""
    for c in range(cols):
        s = s0 + (s1 - s0) * c / (max(1, cols - 1))
        for k in range(rows):
            t = (k + 0.5 * (c % 2) + 0.4) / (rows + 0.5)
            L = ln * (1 - 0.6 * fade * c / cols) * (0.85 + 0.3 * r.random())
            pts = []
            for q in range(6):
                tt = min(1, max(0, t + L * (q / 5 - 0.5)))
                A, B = bez(edgeA, tt), bez(edgeB, tt)
                pts.append((A[0] + (B[0] - A[0]) * s, A[1] + (B[1] - A[1]) * s))
            d += cut(pts, w * (1 - 0.55 * fade * c / cols), col)
    return f'<path fill="{col}" d="{d}"/>'


def arcs(cx, cy, items, col):
    d = ""
    for rx, ry, a, b, w in items:
        d += cut(
            [
                (cx + rx * math.cos(math.radians(a + (b - a) * q / 9)), cy + ry * math.sin(math.radians(a + (b - a) * q / 9)))
                for q in range(10)
            ],
            w,
            col,
        )
    return f'<path fill="{col}" d="{d}"/>'


def penguin(theme):
    c = COLOURS[theme]
    ln = c["line"]
    dark = theme == "dark"

    def shape(id, d, fill, inside="", sw=9, line=ln):
        return (
            f'<clipPath id="{id}"><path d="{d}"/></clipPath><path d="{d}" fill="{fill}"/><g clip-path="url(#{id})" fill="none">{inside}</g>'
            + (f'<path d="{d}" fill="none" stroke="{line}" stroke-width="{sw}" stroke-linejoin="round"/>' if sw else "")
        )

    # stars and planet
    st = [(742, 112, 5), (914, 330, 6), (262, 196, 6), (332, 118, 4), (212, 300, 6)]

    def star(x, y, r, i):
        q = r * 2.3
        return f'<path transform="translate({x} {y})" d="M0-{n(q)}Q{n(q*.12)}-{n(q*.12)} {n(q)} 0Q{n(q*.12)} {n(q*.12)} 0 {n(q)}Q-{n(q*.12)} {n(q*.12)}-{n(q)} 0Q-{n(q*.12)}-{n(q*.12)} 0-{n(q)}Z" fill="{c["star"] if i%2 else c["orange"]}"/>'

    stars = "".join(f'<g class="tw" style="animation-delay:-{i*1.3:.1f}s">{star(*s,i)}</g>' for i, s in enumerate(st))
    pin = arcs(0, 0, [(46, 46, 5, 95, 9), (34, 34, 0, 100, 8), (22, 22, 0, 95, 6)], c["deep"]) + arcs(
        0, 0, [(44, 44, 180, 265, 7), (33, 33, 190, 250, 5)], c["amber"]
    )
    planet = (
        f'<g transform="translate(818 186)"><g class="drift"><g transform="rotate(-20)"><path d="M-94 0A94 25 0 0 1 94 0" stroke="{c["ring"]}" stroke-width="8" fill="none"/>'
        f'<clipPath id="pl"><circle r="52"/></clipPath><circle r="52" fill="{c["orange"]}"/><g clip-path="url(#pl)" fill="none">{pin}</g>'
        f'<path d="M-94 0A94 25 0 0 0 94 0" stroke="{"#0d1117" if dark else "#fff"}" stroke-width="22" fill="none"/><path d="M-94 0A94 25 0 0 0 94 0" stroke="{c["ring"]}" stroke-width="8" fill="none"/></g></g></g>'
    )
    # chair
    bc = c["cshade"]
    legs = [(268, 872, 894), (672, 872, 894), (378, 890, 914), (562, 890, 914)]
    base = (
        f'<path d="M454 724h32v92h-32z" fill="{bc}"/><path d="M462 736v66" stroke="{c["chair"]}" stroke-width="6"/><path d="M440 798h60l10 28H430z" fill="{bc}"/>'
        + f'<path d="'
        + "".join(f"M470 814L{x} {a}V{b-4}" for x, a, b in legs)
        + f'" stroke="{bc}" stroke-width="20" stroke-linejoin="round" fill="none"/>'
        + f'<path d="'
        + "".join(
            f"M{470+(x-470)*.14:.0f} {814+(a-814)*.14-5:.0f}L{470+(x-470)*.94:.0f} {814+(a-814)*.94-5:.0f}" for x, a, b in legs
        )
        + f'" stroke="{c["chair"]}" stroke-width="5" stroke-linecap="round" fill="none"/>'
        + "".join(
            f'<circle cx="{x}" cy="{b}" r="21" fill="{bc}"/><circle cx="{x}" cy="{b}" r="9" fill="{c["clit"]}"/>'
            for x, a, b in legs
        )
    )
    A = [(238, 402), (242, 524), (268, 640), (326, 724)]
    B = [(290, 394), (298, 480), (308, 600), (356, 700)]
    ib = feathers(A, B, 0.3, 0.75, 7, 2, 0.1, 8, c["clit"], fade=0)
    iS = f'<path fill="{c["clit"]}" d="{"".join(cut([(x+q*9,700+q*1) for q in range(6)],7,"")for x in range(322,620,62))}"/><path d="M320 722H640" stroke="{c["cshade"]}" stroke-width="9" stroke-linecap="round"/>'
    chair = (
        base
        + shape("cb", CHAIR_BACK, c["chair"], ib)
        + shape("cs", SEAT, c["chair"], iS)
        + (f'<path d="M454 733h32v14h-32z" fill="{bc}"/>' if dark else "")
    )
    # body
    bel = f'<path d="{BELLY}" fill="{c["belly"]}"/>'
    bel += f'<path d="M592 316C556 352 530 392 516 440L532 424L542 440L556 418L568 434L582 408L596 424L640 400V316Z" fill="{c["amber"]}"/>'
    bel += feathers(
        [(560, 440), (530, 500), (520, 600), (520, 690)],
        [(640, 440), (665, 500), (665, 600), (620, 690)],
        0.35,
        0.95,
        6,
        3,
        0.09,
        6,
        c["bshade"],
        fade=0,
    )
    bod = feathers(BACK, FRONT, 0.07, 0.42, 9, 6, 0.095, 11, c["lit"])
    body = shape("bd", BODY, c["body"], bod + bel)
    fa = f'<path fill="{c["lit"]}" d="{cut([(628+q*9,462+q*15) for q in range(8)],9,"")}{cut([(618+q*9,500+q*11) for q in range(7)],6,"")}"/>'
    far = shape("fa", FAR, c["arm"], fa, sw=8)
    th = f'<path fill="{c["lit"]}" d="{"".join(cut([(x+q*5,y-q*.8) for q in range(7)],8,"") for x,y in((520,672),(562,656),(560,682),(606,672)))}"/>'
    toes = f'<path d="M700 655L746 664M694 667L718 674" stroke="{c["deep"]}" stroke-width="6" stroke-linecap="round"/>'
    legsS = (
        f'<path d="{FOOT}" fill="{c["deep"]}" transform="translate(34 -16)"/>'
        + shape("th", THIGH, c["arm"], th, sw=8)
        + shape("ft", FOOT, c["orange"], sw=6)
        + toes
    )
    lap = (
        f'<path d="M560 612L628 590H806L748 612V630H568C562 630 560 624 560 612Z" fill="{c["metal"]}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>'
        f'<path d="M604 604H764M620 598H776" stroke="{c["mshade"]}" stroke-width="3.5" stroke-dasharray="11 4"/><path d="M566 616H746V627H570Z" fill="{c["mshade"]}"/>'
        f'<path d="M748 620L806 592L864 432C866 424 860 420 852 423L812 438C806 440 803 444 801 450Z" fill="{c["mshade"]}" stroke="{ln}" stroke-width="8" stroke-linejoin="round"/>'
        f'<path d="M762 597L797 580L844 445L814 456Z" fill="{c["screen"]}"/>'
        f'<path class="code" d="M816 474l12-4M811 490l17-6M805 507l9-3M799 525l17-6M793 543l12-4M787 561l15-6" stroke="{c["orange"]}" stroke-width="5" stroke-linecap="round" stroke-dasharray="1" pathLength="1"/>'
    )
    O = [(412, 420), (360, 500), (420, 620), (650, 612)]
    I = [(470, 404), (500, 500), (540, 580), (645, 588)]
    ar = feathers(O, I, 0.2, 0.72, 8, 3, 0.1, 10, c["lit"])
    arm = (f'<path d="{ARM}" fill="none" stroke="{ln}" stroke-width="24" stroke-linejoin="round" clip-path="url(#bd)"/>') + shape(
        "ar", ARM, c["arm"], ar, sw=8
    )
    hd = (
        arcs(496, 256, [(98, 98, 170, 292, 11), (82, 82, 178, 286, 9), (66, 66, 190, 278, 7), (50, 50, 205, 268, 5)], c["lit"])
        + f'<path fill="{c["lit"]}" d="{cut([(612+q*13,234+q*3.6) for q in range(8)],6,"")}"/>'
    )
    beak = f'<path d="M606 257C646 257 692 262 730 270C736 276 732 281 724 281C684 278 644 278 602 282Z" fill="{c["orange"]}"/>'
    cheek = f'<path d="{CHEEK}" fill="{c["amber"]}"/><path d="{CHEEK2}" fill="{c["orange"]}"/>'
    cheek += arcs(520, 250, [(82, 122, 100, 165, 6), (66, 104, 104, 160, 5)], c["belly"])
    head = (
        shape("hd", HEAD, c["head"], hd, sw=0)
        + f'<path d="M392 366C420 410 530 400 582 360" fill="none" stroke="{ln}" stroke-width="8" stroke-linecap="round"/>'
        + beak
        + cheek
        + f'<circle cx="550" cy="220" r="20" fill="#fffdf7"/><circle cx="555" cy="222" r="12" fill="#14130f"/><circle cx="560" cy="217.500" r="4" fill="#fffdf7"/>'
        f'<path d="M526 210C540 204 560 203 576 207V194H526Z" fill="{c["head"]}"/><g class="lid"><circle cx="550" cy="220" r="23" fill="{c["head"]}"/><path d="M533 220Q550 233 567 221" stroke="{c['lit']}" stroke-width="5" stroke-linecap="round" fill="none"/></g>'
    )

    def mv(css, x, y, s):
        return f'<g transform="translate({x} {y})"><g class="{css}"><g transform="translate({-x} {-y})">{s}</g></g></g>'

    return f'{stars}{planet}{chair}{mv("far",610,440,far)}{body}{legsS}{lap}{mv("near",450,440,arm)}{mv("head",480,350,head)}'


def facts(x, y, theme, size, line, keys):
    c = TEXT[theme]
    out = [
        f'<text x="{x}" y="{y}" font-weight="700" font-size="{size + 2}">'
        f'<tspan fill="{c["key"]}">gurpreet</tspan>@<tspan fill="{c["key"]}">arch</tspan></text>',
        f'<path d="M{x} {y + 13}h{keys + 60}" stroke="{c["dim"]}" stroke-opacity=".5"/>',
    ]
    y += line + 14
    for key, value in FACTS:
        if key:
            out.append(f'<text x="{x}" y="{y}" fill="{c["key"]}" font-weight="600" font-size="{size}">{key}</text>')
        out.append(f'<text x="{x + keys}" y="{y}" font-size="{size}">{escape(value)}</text>')
        y += line
    return "".join(out)


def header(theme, phone):
    if phone:
        width, height, scale, x, y = 400, 566, 0.36, 63, 0
        info = facts(8, 358, theme, 13, 25, 94)
    else:
        width, height, scale, x, y = 846, 366, 0.405, 10, 4
        info = facts(384, 78, theme, 14, 30, 112)
    label = escape("; ".join(f"{k}: {v}" if k else v for k, v in FACTS))
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
        f'role="img" aria-label="{label}"><style>{STYLE}</style>'
        f'<g transform="translate({x} {y}) scale({scale}) translate(-190 -84)">{penguin(theme)}</g>'
        f'<g fill="{TEXT[theme]["text"]}">{info}</g></svg>\n'
    )


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for theme in COLOURS:
        (OUT / f"wide-{theme}.svg").write_text(header(theme, False))
        (OUT / f"phone-{theme}.svg").write_text(header(theme, True))
