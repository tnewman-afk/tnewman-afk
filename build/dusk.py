"""Dusk, then night again. Cairn: notes, passwords, cards and codes fall and turn to stone."""
import math
import random
from kit import ART, W, grad, n, rad, svg, text

H = 620
T = 17
CX, GROUND = 704, 508
STONES = [(244, 70), (192, 58), (150, 49), (108, 40), (66, 32)]


def pebble(w, h, rnd):
    """A smooth, slightly uneven stone, centred on 0,0."""
    pts = []
    for i in range(10):
        a = i / 10 * math.tau
        c, s = math.cos(a), math.sin(a)
        e = .62
        x = math.copysign(abs(c) ** e, c) * w / 2 * rnd.uniform(.965, 1.02)
        y = math.copysign(abs(s) ** e, s) * h / 2 * (rnd.uniform(.93, 1.03) if s < 0 else 1)
        pts.append((x, y))
    d = ''
    for i in range(10):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % 10], pts[(i + 2) % 10]
        c1 = p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6
        c2 = p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6
        d += (f'M{n(p1[0])} {n(p1[1])}' if not i else '') + f'C{n(c1[0])} {n(c1[1])} {n(c2[0])} {n(c2[1])} {n(p2[0])} {n(p2[1])}'
    return d + 'Z'


def ridge(x, base, amp, seed):
    return base + amp * (math.sin(x / 133 + seed) + .4 * math.sin(x / 67 + seed * 2.1))


def hills(base, amp, seed):
    return 'M-60 ' + f'{H}L' + 'L'.join(f'{x} {n(ridge(x, base, amp, seed))}' for x in range(-60, W + 61, 12)) + f'V{H}Z'


def pine(x, y, s):
    d = f'M{n(x - 2 * s)} {n(y)}V{n(y - 8 * s)}'
    out = f'M{n(x - 1.6 * s)} {n(y + 6)}h{n(3.2 * s)}V{n(y - 8 * s)}h-{n(3.2 * s)}z'
    for k, (w, t, b) in enumerate(((13, 30, 6), (10.5, 41, 18), (7.5, 52, 31))):
        out += f'M{n(x)} {n(y - t * s)}L{n(x + w * s)} {n(y - b * s)}H{n(x - w * s)}Z'
    return out


def papers():
    """What goes in: a note, a password, a bank card, a login code and a key."""
    sheet = 'fill="#FFFDF6" stroke="#245C43" stroke-width="3"'
    dots = ''.join(f'<circle cx="{-42 + i * 14}" cy="0" r="4.600" fill="#245C43"/>' for i in range(7))
    return [
        f'<rect x="-52" y="-62" width="104" height="124" rx="9" {sheet}/><path d="M-34 -38h52M-34 -16h68M-34 4h60M-34 24h68M-34 44h36" stroke="#8FB39A" stroke-width="6" stroke-linecap="round"/>',
        f'<rect x="-66" y="-23" width="132" height="46" rx="23" {sheet}/>{dots}',
        '<rect x="-58" y="-37" width="116" height="74" rx="10" fill="#245C43"/><rect x="-44" y="-20" width="24" height="18" rx="4" fill="#EFC777"/><path d="M-44 16h22M-12 16h22M20 16h22" stroke="#CFE0D2" stroke-width="5" stroke-linecap="round"/>',
        f'<rect x="-56" y="-24" width="112" height="48" rx="11" {sheet}/>' + text('482 913', 0, 9, 29, '#245C43', 'cond', 'middle', 1),
        '<circle cx="-16" cy="0" r="12" fill="none" stroke="#C98F2E" stroke-width="7"/><path d="M-4 0H28M17 0V12M27 0V10" stroke="#C98F2E" stroke-width="7" stroke-linecap="round"/>',
    ]


def scene(data):
    rnd = random.Random(21)
    style = ('.sun{animation:sun 12s ease-in-out infinite alternate}@keyframes sun{to{transform:translateY(14px)}}'
             '.m1{animation:m 21s ease-in-out infinite alternate}.m2{animation:m 29s ease-in-out infinite alternate-reverse}@keyframes m{from{transform:translateX(-46px)}to{transform:translateX(46px)}}'
             '.bd{animation:bd 30s linear infinite}@keyframes bd{from{transform:translate(1080px,150px)}to{transform:translate(-160px,70px)}}'
             '.wg{transform-box:fill-box;transform-origin:center;animation:wg 1.100s ease-in-out infinite alternate}@keyframes wg{to{transform:scaleY(.45)}}'
             f'.lk{{animation:lk {T}s ease-in-out infinite}}@keyframes lk{{0%,54%{{opacity:0}}60%,90%{{opacity:1}}94%,100%{{opacity:0}}}}'
             f'.rg{{transform-box:fill-box;transform-origin:center;opacity:0;animation:rg {T}s ease-out infinite}}@keyframes rg{{0%,56%{{opacity:0;transform:scale(.3)}}58%{{opacity:.8}}72%,100%{{opacity:0;transform:scale(1.7)}}}}')
    y = GROUND
    spots = []
    for i, (w, h) in enumerate(STONES):
        spots.append((CX + (0, -7, 6, -4, 3)[i], y - h / 2 + 3))
        y -= h - 5
        a = 3 + i * 10                       # lands at a+7 per cent
        r = (-24, 19, -28, 22, -30)[i]
        style += (f'.c{i}{{opacity:0;animation:c{i} {T}s infinite}}@keyframes c{i}{{0%,{a}%{{opacity:0;transform:translate({(-60, 74, -40, 60, -30)[i]}px,-{int(spots[i][1]) + 70}px) rotate({r}deg);animation-timing-function:cubic-bezier(.5,0,.9,.6)}}'
                  f'{a + .1}%{{opacity:1}}{a + 7}%{{opacity:1;transform:none}}{a + 8.6}%,100%{{opacity:0;transform:scale(1.02,.7)}}}}'
                  f'.s{i}{{transform-box:fill-box;transform-origin:50% 100%;animation:s{i} {T}s infinite}}@keyframes s{i}{{0%,{a + 6.6}%{{opacity:0;transform:scale(.86,1.16)}}{a + 7.6}%{{opacity:1;transform:scale(1.06,.86)}}{a + 9}%{{transform:scale(.985,1.04)}}{a + 10.4}%,92%{{opacity:1;transform:none}}97%,100%{{opacity:0;transform:translateY(16px)}}}}')
    flies = ''
    for i in range(16):
        x, yy, d = rnd.uniform(30, 970), rnd.uniform(500, 600), rnd.uniform(5, 9)
        flies += f'<g class="ff" style="animation-duration:{d:.1f}s;animation-delay:-{rnd.uniform(0, 9):.1f}s"><circle cx="{n(x)}" cy="{n(yy)}" r="9" fill="url(#fg)"/><circle cx="{n(x)}" cy="{n(yy)}" r="1.700" fill="#FFF3C4"/></g>'
    style += '.ff{animation:ff 7s ease-in-out infinite}@keyframes ff{0%,100%{opacity:0;transform:translate(0,14px)}50%{opacity:1;transform:translate(16px,-22px)}}'
    defs = (grad('dk', [(0, '#F3F4EF'), (.2, '#F6EBD2'), (.42, '#F3CF9A'), (.62, '#E7A27A'), (1, '#B77A78')], 0, 0, 0, 440, 'u') +
            rad('sg', [(0, '#FFF3CF', .95), (.4, '#FFDF9E', .5), (1, '#FFD08A', 0)]) + rad('fg', [(0, '#FFE58A', .85), (1, '#FFE58A', 0)]) +
            grad('so', [(0, '#5E9A7A'), (.3, '#3B7A5B'), (1, '#173D2C')]) + grad('fr', [(0, '#17392B'), (.45, '#0C2119'), (1, '#070918')]) +
            grad('mi', [(0, '#F7E3C0', 0), (.5, '#F7E3C0', .5), (1, '#F7E3C0', 0)]))
    b = [f'<rect width="{W}" height="{H}" fill="url(#dk)"/>',
         f'<g class="sun"><circle cx="{CX}" cy="262" r="250" fill="url(#sg)"/><circle cx="{CX}" cy="262" r="96" fill="#FFF0C6"/></g>',
         f'<path d="{hills(372, 22, .6)}" fill="#A9BCA2"/><rect class="m1" x="-60" y="352" width="1120" height="70" fill="url(#mi)"/>',
         f'<path d="{hills(416, 17, 2.2)}" fill="#6F967D"/><rect class="m2" x="-60" y="396" width="1120" height="64" fill="url(#mi)" opacity=".7"/>']
    trees = ''.join(pine(x, ridge(x, 454, 11, 4.4) + 3, rnd.uniform(.7, 1.25)) for x in [rnd.uniform(0, 500) for _ in range(17)] + [rnd.uniform(860, 1000) for _ in range(7)])
    b.append(f'<path d="{hills(454, 11, 4.4)}" fill="#3A6A53"/><path d="{trees}" fill="#2E5A46"/>')
    wing = 'M-15 -5Q-7 -11 0 0Q7 -11 15 -5'
    b.append('<g class="bd">' + ''.join(f'<g transform="translate({x} {yy}) scale({s})"><path class="wg" style="animation-delay:-{d}s" d="{wing}" fill="none" stroke="#245C43" stroke-width="3" stroke-linecap="round"/></g>'
                                        for x, yy, s, d in ((0, 0, 1, 0), (38, 17, .8, .4), (74, 4, .7, .8), (52, -20, .62, .2))) + '</g>')
    b.append(f'<path d="M-10 512Q170 474 380 498T704 500T1010 486V{H}H-10Z" fill="url(#fr)"/>')
    b.append(f'<path d="M430 {H}C520 584 470 556 556 540S628 520 640 510" stroke="#EFC777" stroke-opacity=".3" stroke-width="5" stroke-dasharray="1 13" stroke-linecap="round" fill="none"/>')
    b.append(f'<ellipse cx="{CX}" cy="{GROUND + 3}" rx="150" ry="10" fill="#07140E" opacity=".55"/>')
    b.append(f'<circle class="rg" cx="{CX}" cy="{n(spots[2][1])}" r="160" fill="none" stroke="#FFF3CF" stroke-width="3"/>')
    for i, (w, h) in enumerate(STONES):
        x, yy = spots[i]
        shine = f'<path d="M{n(-w * .3)} {n(-h * .29)}Q{n(-w * .02)} {n(-h * .41)} {n(w * .24)} {n(-h * .31)}" stroke="#FFF1CC" stroke-opacity=".6" stroke-width="2.600" stroke-linecap="round" fill="none"/>'
        b.append(f'<g transform="translate({n(x)} {n(yy)})"><g class="s{i}"><path d="{pebble(w, h, rnd)}" fill="url(#so)"/>{shine}</g></g>')
    lx, ly = spots[0]
    b.append(f'<g class="lk" transform="translate({n(lx)} {n(ly + 3)})"><path d="M-8 -3v-6a8 8 0 0 1 16 0v6" stroke="#FFE9B5" stroke-width="4" fill="none"/><rect x="-13" y="-4" width="26" height="20" rx="5" fill="#FFE9B5"/><circle cy="5" r="3" fill="#245C43"/></g>')
    for i, p in enumerate(papers()):
        b.append(f'<g transform="translate({n(spots[i][0])} {n(spots[i][1])})"><g class="c{i}">{p}</g></g>')
    b.append(flies)
    b.append(f'<path transform="translate(54 164) scale(1.02)" d="{ART["marks"]["cairn"]}" fill="#1F5239"/>')
    b.append(text('Notes and passwords, encrypted', 60, 212, 23, '#33443A', 'semi') + text('on your devices and nowhere else', 60, 240, 23, '#33443A', 'semi'))
    b.append('<circle cx="67" cy="277" r="6.500" fill="#1F5239"/>' + text('In development testing', 84, 285, 23, '#1F5239', 'semi'))
    label = 'Cairn, in development testing: notes and passwords, encrypted on your devices and nowhere else. At dusk a note, a password, a bank card, a login code and a key fall one by one and become a stack of stones.'
    return svg(H, label, style, defs, ''.join(b), round_bottom=26)
