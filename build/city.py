"""Midnight. A year of contributions as a city: one building per day, one floor per contribution."""
import datetime as dt
import random
from kit import W, grad, measure, n, poly, rad, svg, text

H = 700
X0, Y0 = 88, 372
UX, UY = 15.9, 3.25     # one week along
VX, VY = -9.6, 7.3      # one day towards you
K = .78                 # how much of its plot a building fills


def P(w, d, z=0):
    return X0 + w * UX + d * VX, Y0 + w * UY + d * VY - z


def nice(date):
    d = dt.date.fromisoformat(date)
    return f'{d.day} {d.strftime("%B")}'


def scene(data):
    rnd = random.Random(7)
    weeks, total = data['weeks'], data['total']
    days = [(w, d['weekday'], d['count'], d['date']) for w, wk in enumerate(weeks) for d in wk]
    best = max(days, key=lambda q: q[2])
    fh = min(4.7, 296 / max(best[2], 1))

    style = ('.r{animation:r 1.5s cubic-bezier(.2,.85,.25,1) both}@keyframes r{from{transform:scaleY(0)}}'
             '.t{animation:t 5s ease-in-out infinite}@keyframes t{50%{opacity:.15}}'
             '.w{animation:w 11s steps(1) infinite}@keyframes w{0%,100%{opacity:1}38%{opacity:.25}61%{opacity:1}83%{opacity:.4}}'
             '.b{animation:b 2.2s ease-in-out infinite}@keyframes b{0%,100%{opacity:.1}45%{opacity:1}}'
             '.go{animation:go 9s linear infinite}@keyframes go{to{stroke-dashoffset:-520}}'
             '.co{animation:go 12s linear infinite reverse}'
             '.s1{transform-origin:812px 560px;animation:s 15s ease-in-out infinite alternate}'
             '.s2{transform-origin:880px 560px;animation:s 19s ease-in-out infinite alternate-reverse}'
             '@keyframes s{from{transform:rotate(-34deg)}to{transform:rotate(24deg)}}'
             '.pl{animation:pl 34s linear infinite}@keyframes pl{from{transform:translate(-60px,96px)}to{transform:translate(1080px,18px)}}'
             '.sh{stroke-dasharray:90 900;animation:sh 13s ease-in infinite}@keyframes sh{0%,86%{stroke-dashoffset:90}94%,100%{stroke-dashoffset:-420}}'
             '.in{animation:in 1.6s ease-out both}@keyframes in{from{opacity:0}}')
    defs = (grad('sky', [(0, '#04060F'), (.34, '#0A0E2A'), (.6, '#1C1648'), (.78, '#2A1A4C'), (1, '#070918')]) +
            grad('nm', [(0, '#FFFFFF'), (.42, '#CFC6FF'), (.8, '#7B62E0'), (1, '#3A2A86')]) +
            grad('bm', [(0, '#CFC6FF', 0), (1, '#E9E2FF', .30)]) +
            grad('fl', [(0, '#070918', 0), (1, '#070918')]) +
            rad('gl', [(0, '#FF9F6B', .55), (.35, '#FF5D8F', .28), (1, '#7A5CFF', 0)]) +
            rad('lm', [(0, '#FFD793', .8), (1, '#FFB45C', 0)]) + rad('bk', [(0, '#FF6B6B', .9), (1, '#FF5D6B', 0)]))

    b = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>']
    # stars, thinner towards the glow of the city
    for g in range(4):
        d = ''
        for _ in range(26):
            x, y = rnd.uniform(0, W), rnd.uniform(0, 1) ** 1.4 * 400
            r = rnd.choice((.8, .8, 1.1, 1.6))
            d += f'M{n(x - r)} {n(y)}a{r} {r} 0 1 0 {2 * r} 0a{r} {r} 0 1 0 -{2 * r} 0'
        b.append(f'<path class="t" style="animation-delay:-{g * 1.3:.1f}s;animation-duration:{4 + g * 1.7:.1f}s" d="{d}" fill="#DDE3FF" opacity=".8"/>')
    b.append('<path class="sh" d="M120 40L640 210" stroke="#fff" stroke-width="1.8" stroke-linecap="round" fill="none"/>')
    b.append('<ellipse cx="850" cy="520" rx="420" ry="270" fill="url(#gl)"/>')
    b.append('<path class="s1" d="M808 560L716 -160H908L816 560Z" fill="url(#bm)"/>'
             '<path class="s2" d="M877 560L808 -160H956L883 560Z" fill="url(#bm)"/>')
    # the name, standing behind the skyline
    size = 880 / measure('JAVALSTA', 1, 'cond')
    b.append(text('JAVALSTA', W / 2, 66 + size * .7, size, 'url(#nm)', 'cond', 'middle'))
    b.append('<g class="pl"><circle r="1.7" fill="#fff"/><circle class="b" cx="-9" cy="1.5" r="2" fill="#FF5D6B"/></g>')

    # ground, empty plots and the road
    road = [P(-8, 7.35), P(62, 7.35), P(62, 9.1), P(-8, 9.1)]
    ground = [P(-8, -1.2), P(62, -1.2), (W + 40, H), (-40, H)]
    b.append(f'<path d="{poly(ground)}" fill="#0A0C20" opacity=".92"/>')
    b.append(f'<path d="{poly(road)}" fill="#05060F"/>')
    plots = ''
    for w, d, c, _ in days:
        if not c:
            plots += poly([P(w, d), P(w + K, d), P(w + K, d + K), P(w, d + K)])
    b.append(f'<path d="{plots}" fill="#13163A" stroke="#232859" stroke-width=".7"/>')

    def lane(d, colour, dash, cls, width):
        (x1, y1), (x2, y2) = P(-8, d), P(62, d)
        return f'<path class="{cls}" d="M{n(x1)} {n(y1)}L{n(x2)} {n(y2)}" stroke="{colour}" stroke-width="{width}" stroke-dasharray="{dash}" stroke-linecap="round" fill="none"/>'
    (cx1, cy1), (cx2, cy2) = P(-8, 8.22), P(62, 8.22)
    b.append(f'<path d="M{n(cx1)} {n(cy1)}L{n(cx2)} {n(cy2)}" stroke="#3A3F78" stroke-width="1" stroke-dasharray="7 9" fill="none"/>')
    b.append(lane(7.75, '#FF5468', '9 81 9 151 9 111 9 141', 'go', 2.6))
    b.append(lane(8.72, '#FFE7B8', '11 109 11 69 11 159 11 139', 'co', 3))

    # month names on the near side of the road
    seen = None
    for w, wk in enumerate(weeks):
        m = wk[0]['date'][:7]
        if m != seen and seen is not None and 1 <= w <= 50:
            x, y = P(w + .4, 11.3)
            b.append(text(dt.date.fromisoformat(wk[0]['date']).strftime('%b'), x, y, 17, '#8D95D0', 'med', 'middle', .4))
        seen = m

    # street lamps, all the way into town
    lamps = glow = ''
    for i in range(27):
        x, y = P(-3 + i * 2.2, 7.3)
        lamps += f'M{n(x)} {n(y)}v-13h4'
        glow += f'<circle cx="{n(x + 4)}" cy="{n(y - 12)}" r="8" fill="url(#lm)"/><circle cx="{n(x + 4)}" cy="{n(y - 12)}" r="1.5" fill="#FFF0CF"/>'
    street = f'<path d="{lamps}" stroke="#4A5096" stroke-width="1.2" fill="none"/>{glow}'

    # buildings, back to front
    glass = ['#FFD08A', '#FFD08A', '#FFE9C7', '#FF9DB8', '#8FD8FF']
    for w, d, c, date in days:
        if not c:
            continue
        h = c * fh
        a, e, f, g = P(w, d), P(w + K, d), P(w + K, d + K), P(w, d + K)
        up = lambda q, z=h: (q[0], q[1] - z)
        ox, oy = (g[0] + e[0]) / 2, f[1]
        s = [f'<path d="{poly([g, f, up(f), up(g)])}" fill="#1D2158"/>',
             f'<path d="{poly([f, e, up(e), up(f)])}" fill="#11143C"/>',
             f'<path d="{poly([up(a), up(e), up(f), up(g)])}" fill="#4A4FA6"/>']
        lit = {}
        ww, hh = .17, fh * .55
        for k in range(c):
            z = k * fh + fh * .22
            for u in (.10, .41, .72):
                if rnd.random() < .66:
                    x, y = g[0] + (f[0] - g[0]) * u, g[1] + (f[1] - g[1]) * u - z
                    dx, dy = (f[0] - g[0]) * ww, (f[1] - g[1]) * ww
                    col = rnd.choice(glass), rnd.random() < .16
                    lit[col] = lit.get(col, '') + f'M{n(x)} {n(y)}l{n(dx)} {n(dy)}v-{n(hh)}l-{n(dx)}-{n(dy)}z'
            for u in (.2, .62):
                if rnd.random() < .42:
                    x, y = f[0] + (e[0] - f[0]) * u, f[1] + (e[1] - f[1]) * u - z
                    dx, dy = (e[0] - f[0]) * .2, (f[1] - e[1]) * .2
                    lit['#C98B5E', False] = lit.get(('#C98B5E', False), '') + f'M{n(x)} {n(y)}l{n(dx)}-{n(dy)}v-{n(hh)}l-{n(dx)} {n(dy)}z'
        for (col, tw), p in lit.items():
            s.append(f'<path{" class=" + chr(34) + "w" + chr(34) + " style=" + chr(34) + "animation-delay:-" + str(rnd.randint(0, 10)) + "s" + chr(34) if tw else ""} d="{p}" fill="{col}"/>')
        if c >= 19:
            tx, ty = (up(a)[0] + up(f)[0]) / 2, (up(a)[1] + up(f)[1]) / 2
            mast = 12 + c * .22
            s.append(f'<path d="M{n(tx)} {n(ty)}v-{n(mast)}" stroke="#7B82D6" stroke-width="1.4"/>'
                     f'<circle class="b" style="animation-delay:-{rnd.random() * 2:.1f}s" cx="{n(tx)}" cy="{n(ty - mast)}" r="7" fill="url(#bk)"/>'
                     f'<circle cx="{n(tx)}" cy="{n(ty - mast)}" r="1.6" fill="#FFB3B3"/>')
        b.append(f'<g class="r" style="transform-origin:{n(ox)}px {n(oy)}px;animation-delay:{.3 + w * .022 + rnd.random() * .25:.2f}s">{"".join(s)}</g>')

    b.append(street)
    # what you are looking at
    bw, bd, bc, bdate = best
    tx, ty = P(bw + K / 2, bd + K / 2, bc * fh)
    say = f'{bc} on {nice(bdate)}' if bc else ''
    lx, ly = tx - 40, max(ty + 34, 296)
    left = lx - measure(say, 23, 'cond')
    # only where it is clear of the introduction and of every other tower
    callout = bc and left > 520 and not any(
        c and left - 12 < P(w + K / 2, d + K / 2)[0] < lx + 20 and P(w, d, c * fh + (12 + c * .22 if c >= 19 else 0))[1] < ly + 14
        for w, d, c, _ in days)
    b.append(f'<g class="in" style="animation-delay:1.9s"><path d="M{n(tx - 9)} {n(ly - 6)}H{n(lx + 8)}" stroke="#FFD08A" stroke-width="1.4"/>'
             f'<circle cx="{n(tx - 9)}" cy="{n(ly - 6)}" r="3" fill="#FFD08A"/>' +
             text(say, lx, ly, 23, '#FFE3B3', 'cond', 'end') + '</g>' if callout else '')
    b.append(f'<rect y="{H - 150}" width="{W}" height="150" fill="url(#fl)"/>')
    b.append(text(f'{total:,} contributions in the last year', 60, 602, 38, '#FFFFFF', 'cond'))
    b.append(text('Every building is a day.', 60, 637, 23, '#B4BBEA', 'semi'))
    b.append(text('Every floor is a contribution.' + (f' The tallest is {say}.' if bc and not callout else ''), 60, 666, 23, '#B4BBEA', 'semi'))
    b.append(text('Android apps, custom firmware and tools', 62, 297, 24, '#DAD5FF', 'semi'))
    b.append(text('that keep your data on your own devices', 62, 326, 24, '#DAD5FF', 'semi'))
    label = (f'Javalsta. A city at midnight built from {total} contributions in the last year: every building is a day and '
             f'every floor is a contribution. ' + (f'The tallest is {say}.' if bc else ''))
    return svg(H, label, style, defs, ''.join(b), round_top=26, edge='#070918')
