"""Sunrise, in three colours, as if the whole panel were a Flipper Zero's screen."""
import math
import random
from kit import ART, W, svg, text

PX = 5                 # one screen pixel
GW, SEA, GH = 200, 74, 106
H = GH * PX
INK, ORANGE, LIGHT = '#170C04', '#FF8200', '#FFC46B'
BAYER = [[0, 32, 8, 40, 2, 34, 10, 42], [48, 16, 56, 24, 50, 18, 58, 26], [12, 44, 4, 36, 14, 46, 6, 38], [60, 28, 52, 20, 62, 30, 54, 22],
         [3, 35, 11, 43, 1, 33, 9, 41], [51, 19, 59, 27, 49, 17, 57, 25], [15, 47, 7, 39, 13, 45, 5, 37], [63, 31, 55, 23, 61, 29, 53, 21]]

FONT = {
    'F': ['######', '######', '##....', '#####.', '#####.', '##....', '##....', '##....'],
    'L': ['##....'] * 6 + ['######'] * 2,
    'I': ['##'] * 8,
    'P': ['#####.', '######', '##..##', '##..##', '######', '#####.', '##....', '##....'],
    'E': ['######', '######', '##....', '#####.', '#####.', '##....', '######', '######'],
    'R': ['#####.', '######', '##..##', '##..##', '#####.', '######', '##..##', '##..##'],
    'N': ['##...##', '###..##', '####.##', '#######', '##.####', '##..###', '##...##', '##...##'],
    'W': ['##...##', '##...##', '##...##', '##.#.##', '#######', '#######', '###.###', '##...##'],
    'D': ['#####.', '######', '##..##', '##..##', '##..##', '##..##', '######', '#####.'],
}


def cells(points):
    """Pixels to one path, joined into runs."""
    rows = {}
    for x, y in points: rows.setdefault(y, set()).add(x)
    out = []
    for y in sorted(rows):
        xs = sorted(rows[y]); a = b = xs[0]
        for x in xs[1:] + [None]:
            if x is not None and x == b + 1: b = x; continue
            out.append(f'M{a * PX} {y * PX}h{(b - a + 1) * PX}v{PX}h-{(b - a + 1) * PX}z')
            if x is not None: a = b = x
    return ''.join(out)


def from_runs(rs):
    return ''.join(f'M{x * PX} {y * PX}h{w * PX}v{PX}h-{w * PX}z' for x, y, w in rs)


def word(s, x, y, k=2):
    out = set()
    for c in s:
        g = FONT[c]
        for j, row in enumerate(g):
            for i, v in enumerate(row):
                if v == '#':
                    out |= {(x + i * k + a, y + j * k + b) for a in range(k) for b in range(k)}
        x += (len(g[0]) + 1) * k
    return out


def dither(rng_x, rng_y, level):
    return {(x, y) for y in rng_y for x in rng_x if level(x, y) * 64 > BAYER[y % 8][x % 8] + .5}


def ring(cx, cy, r, a0, a1):
    pts = set()
    for i in range(400):
        a = math.radians(a0 + (a1 - a0) * i / 399)
        pts.add((round(cx + r * math.cos(a)), round(cy + r * math.sin(a))))
    return pts


STAR = ['....##....', '....##....', '...####...', '##########', '.########.', '..######..', '..######..', '.###..###.', '.##....##.']


def star_row(count, x, y):
    """GitHub stars as pixels, up to five of them."""
    return {(x + k * 13 + i, y + j) for k in range(min(count, 5)) for j, r in enumerate(STAR) for i, c in enumerate(r) if c == '#'}


def device(x, y):
    """A small Flipper Zero that has gone for a swim."""
    body = {(x + i, y + j) for i in range(36) for j in range(15)} - {(x, y), (x + 35, y), (x, y + 14), (x + 35, y + 14)}
    edge = {(i, j) for i, j in body if {(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)} - body}
    scr = {(x + 4 + i, y + 3 + j) for i in range(15) for j in range(8)}
    frame = {(x + 3 + i, y + 2 + j) for i in range(17) for j in range(10)} - scr
    pad = {(x + 26 + i, y + 7 + j) for i in range(-4, 5) for j in range(-4, 5) if abs(i) + abs(j) <= 5 and max(abs(i), abs(j)) <= 4}
    dot = {(x + 25 + i, y + 6 + j) for i in range(3) for j in range(3)}
    face = {(x + 8, y + 5), (x + 8, y + 6), (x + 14, y + 5), (x + 14, y + 6), (x + 9, y + 8), (x + 10, y + 9), (x + 11, y + 9), (x + 12, y + 9), (x + 13, y + 8)}
    return (f'<path d="{cells(body)}" fill="#FFF6E6"/><path d="{cells(edge | frame | pad | face)}" fill="{INK}"/>'
            f'<path d="{cells(scr - face)}" fill="{ORANGE}"/><path d="{cells(dot)}" fill="{ORANGE}"/>')


def scene(data):
    rnd = random.Random(3)
    stars = data['repos']['Flipper-Renewed']['stars']
    frames = ART['dolphin']
    T, F = 6.4, .095
    step = F / T * 100
    style = (f'.f{{opacity:0;animation:f {T}s steps(1) infinite}}@keyframes f{{0%{{opacity:1}}{step:.3f}%,100%{{opacity:0}}}}'
             '.w1{animation:wv 6s steps(24) infinite}.w2{animation:wv 9s steps(24) infinite reverse}.w3{animation:wv 13s steps(24) infinite}'
             f'@keyframes wv{{to{{transform:translateX(-{24 * PX}px)}}}}'
             f'.bob{{animation:bob 3.2s steps(1) infinite}}@keyframes bob{{0%,100%{{transform:none}}25%{{transform:translateY({PX}px)}}50%{{transform:translateY({2 * PX}px)}}75%{{transform:translateY({PX}px)}}}}'
             '.ra{opacity:0;animation:ra 3.2s steps(1) infinite}@keyframes ra{0%{opacity:1}45%,100%{opacity:0}}'
             '@media (prefers-reduced-motion:reduce){.still,.ra{opacity:1!important}}'
             '.gl{animation:gl 1.8s steps(1) infinite}@keyframes gl{0%{opacity:1}50%{opacity:.15}}')
    b = [f'<rect width="{W}" height="{H}" fill="{ORANGE}"/><g shape-rendering="crispEdges">']
    sx, sy, sr = 154, 70, 38
    dist = lambda x, y: math.hypot(x - sx, y - sy)
    halo = dither(range(GW), range(14, SEA), lambda x, y: 0 if dist(x, y) < sr else max(0, .95 - (dist(x, y) - sr) / 30))
    b.append(f'<path d="{cells(halo)}" fill="{LIGHT}"/>')
    disc = {(x, y) for x in range(GW) for y in range(SEA) if dist(x, y) < sr and y not in (56, 61, 62, 66, 67, 68, 71, 72, 73)}
    b.append(f'<path d="{cells(disc)}" fill="#FFE3AE"/>')
    # night leaves from the top
    night = dither(range(GW), range(0, 22), lambda x, y: 1.05 - y / 20)
    b.append(f'<path d="{cells(night)}" fill="#070918"/>')

    title = word('FLIPPER', 11, 24) | word('RENEWED', 11, 43)
    b.append(f'<path d="{cells(title)}" fill="{INK}"/>')

    # signal from the device
    waves = ''.join(f'<path class="ra" style="animation-delay:{i * .32:.2f}s" d="{cells(ring(42, 84, r, -32, 32))}" fill="{ORANGE}"/>' for i, r in enumerate((7, 11, 15)))

    # the leap
    for i, f in enumerate(frames):
        d = f'style="animation-delay:{.6 + i * F:.3f}s"'
        b.append(f'<g class="f{" still" if i == 8 else ""}" {d}><path d="{from_runs(f["ink"])}" fill="{INK}"/><path d="{from_runs(f["light"])}" fill="{LIGHT}"/></g>')
    for t0, x0 in ((.6 + 1 * F, 122), (.6 + (len(frames) - 3) * F, 192)):
        for k in range(5):
            spray = set()
            for j in range(-6, 7):
                yy = SEA - round((3 + k * 3.4) * (1 - abs(j) / 8)) + (k * k) // 2 + abs(j) % 2
                if yy < SEA: spray.add((x0 + round(j * (1 + k * .55)), yy))
            if spray: b.append(f'<g class="f" style="animation-delay:{t0 + k * F:.3f}s"><path d="{cells(spray)}" fill="{INK}"/></g>')

    # the sea
    b.append(f'<rect y="{SEA * PX}" width="{W}" height="{H - SEA * PX - 3}" fill="{INK}"/>')
    shine = [{(sx + dx, y) for dx in range(-hw + rnd.randint(-3, 3), hw + rnd.randint(-3, 3))} for y, hw in ((76, 30), (79, 24), (82, 27), (85, 17), (88, 20), (91, 11), (94, 7))]
    for i, s in enumerate(shine):
        b.append(f'<path class="gl" style="animation-delay:-{i * .41:.2f}s" d="{cells(s)}" fill="{(LIGHT, ORANGE)[i % 2]}"/>')
    crest = [(0, 2), (1, 1), (2, 0), (3, 0), (4, 0), (5, 1), (6, 2), (7, 3), (8, 3), (9, 3), (10, 3), (11, 3), (5, 0), (6, 1), (4, 2), (3, 3)]
    calm = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (11, 1), (12, 1), (13, 1), (14, 1)]

    def row(shape, y, period, off=0):
        return cells({(x * period + a + off, y + c) for x in range(-1, GW // period + 4) for a, c in shape})
    b.append(f'<g class="w1"><path d="{row(crest, 73, 12)}" fill="{INK}"/><path d="{row([(a, c) for a, c in crest if c < 3], 76, 24, 5)}" fill="{ORANGE}"/></g>')
    b.append(f'<g class="w2"><path d="{row(calm, 83, 24)}" fill="{ORANGE}"/></g>')
    b.append(f'<rect x="{46 * PX}" y="{77 * PX}" width="{(52 + 13 * min(stars, 5)) * PX}" height="{15 * PX}" fill="{INK}"/><g class="bob">{device(10, 78)}{waves}</g>')
    b.append(f'<g class="w3"><path d="{row(calm, 90, 24, 9)}" fill="{ORANGE}"/></g>')
    # foam into daylight
    foam = dither(range(GW), range(92, GH), lambda x, y: (y - 91) / 12.5 + .10 * math.sin(x / 7))
    b.append(f'<path d="{cells(foam)}" fill="#F3F4EF"/><rect y="{H - PX}" width="{W}" height="{PX}" fill="#F3F4EF"/></g>')

    b.append(text('Custom firmware for Flipper Zero, with', 55, 329, 22, INK, 'semi') +
             text('DuckyScript 3 and 2,000+ IR remotes', 55, 356, 22, INK, 'semi'))
    b.append(text('New, in beta', 322, 434, 26, '#FFE3AE', 'semi'))
    if stars:
        b.append(f'<path shape-rendering="crispEdges" d="{cells(star_row(stars, 97, 80))}" fill="#FFC46B"/>')
    label = 'Flipper Renewed, newly released and in beta: custom firmware for Flipper Zero with DuckyScript 3, over 2,000 infrared remotes and Battery Doctor. A pixel dolphin leaps across an orange sunrise while a Flipper Zero floats on the sea.'
    return svg(H, label, style, '', ''.join(b), edge='#F3F4EF')
