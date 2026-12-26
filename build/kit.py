"""Small drawing helpers shared by the scenes. Standard library only."""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ART = json.load(open(os.path.join(HERE, 'art.json'), encoding='utf-8'))
W = 1000
SHOWN = 846            # how wide GitHub shows a profile README on a desktop


def n(v):
    """Shortest text for a coordinate."""
    s = f'{v:.1f}'
    return s[:-2] if s.endswith('.0') else s


def measure(s, size, font='semi', track=0):
    f = ART['fonts'][font]
    w = 0
    for i, c in enumerate(s):
        w += f['g'][c][0] + (f['k'].get(s[i:i + 2], 0) if i + 1 < len(s) else 0)
    return w * size / f['upm'] + track * max(len(s) - 1, 0)


def outline(s, x, y, size, font='semi', anchor='start', track=0):
    """Text as path data, so it looks the same whatever fonts the viewer has."""
    f = ART['fonts'][font]
    k = size / f['upm']
    if anchor != 'start':
        x -= measure(s, size, font, track) * (.5 if anchor == 'middle' else 1)
    out = []
    for i, c in enumerate(s):
        adv, cmds = f['g'][c]
        for cmd in cmds:
            out.append(cmd[0] + ' '.join(n(x + v * k) if j % 2 == 0 else n(y - v * k) for j, v in enumerate(cmd[1:])))
        x += (adv + (f['k'].get(s[i:i + 2], 0) if i + 1 < len(s) else 0)) * k + track
    return ''.join(out)


def text(s, x, y, size, fill, font='semi', anchor='start', track=0, extra=''):
    return f'<path d="{outline(s, x, y, size, font, anchor, track)}" fill="{fill}"{" " + extra if extra else ""}/>'


def poly(pts):
    return 'M' + 'L'.join(f'{n(x)} {n(y)}' for x, y in pts) + 'Z'


def grad(i, stops, x1=0, y1=0, x2=0, y2=1, units=''):
    s = ''.join(f'<stop offset="{o}" stop-color="{c}"' + (f' stop-opacity="{a}"' if a != 1 else '') + '/>'
                for o, c, a in ((t + (1,))[:3] for t in stops))
    u = ' gradientUnits="userSpaceOnUse"' if units else ''
    return f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"{u}>{s}</linearGradient>'


def rad(i, stops, extra=''):
    s = ''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in stops)
    return f'<radialGradient id="{i}"{" " + extra if extra else ""}>{s}</radialGradient>'


def star(cx, cy, r, inner=.42, points=5, rot=-90):
    p = []
    for i in range(points * 2):
        a = math.radians(rot + i * 180 / points)
        q = r if i % 2 == 0 else r * inner
        p.append((cx + q * math.cos(a), cy + q * math.sin(a)))
    return poly(p)


def svg(h, label, style, defs, body, round_top=0, round_bottom=0, edge=''):
    """One panel. The corners are only rounded at the very top and bottom of the poster."""
    # a height that lands on whole pixels, so no seam shows between two panels
    tall = round(h * SHOWN / W / 4) * 4
    a, b = round_top, round_bottom
    h = round(tall * W / SHOWN, 2)
    clip = ''
    if edge:    # paint a little past the bottom, so a fraction of a pixel never lets the page through
        body += f'<rect y="{h - .6:.2f}" width="{W}" height="6" fill="{edge}"/>'
    if a or b:
        clip = (f'<clipPath id="card"><path d="M0 {a}' + (f'A{a} {a} 0 0 1 {a} 0H{W - a}A{a} {a} 0 0 1 {W} {a}' if a else f'H{W}') +
                f'V{h - b}' + (f'A{b} {b} 0 0 1 {W - b} {h}H{b}A{b} {b} 0 0 1 0 {h - b}' if b else f'V{h + 6}H0') + 'Z"/></clipPath>')
        body = f'<g clip-path="url(#card)">{body}</g>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{SHOWN}" height="{tall}" '
            f'preserveAspectRatio="xMidYMin slice" style="overflow:visible" role="img" aria-label="{label}"><title>{label}</title>'
            f'<style>{style}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
            f'<defs>{clip}{defs}</defs>{body}</svg>')
