"""2:49 in the morning. DashDeck, seen from the driver's side. Each GitHub star is a star in the sky."""
import math
import random
from kit import ART, W, grad, n, poly, rad, star, svg, text

H = 812
VX, VY = 500, 306        # where the road disappears
SX, SY, SW, SH = 104, 488, 792, 292   # the car's screen


def zoom_frames(name, far=11.0, near=.62, stops=16):
    """Something at distance z looks 1/z as big. Sampled so the speed stays even."""
    out = []
    for i in range(stops + 1):
        z = far * (near / far) ** (i / stops)
        t = (far - z) / (far - near) * 100
        o = min(1, (far - z) / 2.2)
        out.append(f'{t:.2f}%{{transform:scale({1 / z:.4f});opacity:{o:.2f}}}')
    return f'@keyframes {name}{{{"".join(out)}}}'


def dash_frames(name, far=11.0, near=.62, stops=16, length=.42):
    """Lane markings: the near and far end each sit where their own distance puts them."""
    out = []
    for i in range(stops + 1):
        z = far * (near / far) ** (i / stops)
        t = (far - z) / (far - near) * 100
        a, b = 210 / z, 210 / (z + length)
        out.append(f'{t:.2f}%{{transform:translateY({a:.1f}px) scale({1 / z:.4f},{(a - b) / 100:.4f});opacity:{min(1, (far - z) / 2.2):.2f}}}')
    return f'@keyframes {name}{{{"".join(out)}}}'


def aurora(rnd, base, amp, height, gid, seed, count, width):
    groups = ['', '', '', '']
    for i in range(count):
        x = -120 + i * (1240 / count) + rnd.uniform(-6, 6)
        f = lambda q: base + amp * math.sin(q / 170 + seed) + amp * .45 * math.sin(q / 71 + seed * 2.3)
        w = width * rnd.uniform(.7, 1.6)
        h = height * (.62 + .38 * math.sin(x / 120 + seed * 3)) * rnd.uniform(.75, 1.15)
        a, b = f(x), f(x + w)
        groups[rnd.randrange(4)] += f'<path d="M{n(x)} {n(a)}L{n(x + w)} {n(b)}V{n(b - h)}L{n(x)} {n(a - h)}Z" fill="url(#{gid})"/>'
    return ''.join(f'<g class="ray" style="animation-delay:-{k * 1.9 + seed:.1f}s">{g}</g>' for k, g in enumerate(groups))


FIRST = [(598, 142), (704, 190), (792, 108), (894, 178), (640, 238), (770, 240), (856, 250), (548, 206)]
SAY_FROM = 100      # until then the stars speak for themselves; from here on the count is written too


def sky_stars(count):
    rnd = random.Random(29)
    pts = FIRST[:]
    tries = 0
    while len(pts) < min(count, 90) and tries < 20000:
        tries += 1
        p = rnd.uniform(110, 930), rnd.uniform(104, 262)
        if p[0] < 545 and p[1] < 262: continue
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > 21 for q in pts): pts.append(p)
    return pts[:count]


def screen(rnd):
    """The Aurora screen, redrawn from the app's own screenshots."""
    s = [f'<rect width="{SW}" height="{SH}" rx="20" fill="#120D2B"/><rect width="{SW}" height="{SH}" rx="20" fill="url(#sc)"/>']
    glass = 'fill="#fff" fill-opacity=".09" stroke="#fff" stroke-opacity=".3" stroke-width="1"'
    # rail
    s.append(f'<rect x="8" y="8" width="52" height="276" rx="22" {glass}/>')
    s.append(text('2:49', 34, 36, 17, '#fff', 'semi', 'middle'))
    for i, c in enumerate(('#2FBF8A', '#FF7A66', '#25B45B', '#8A55F0', '#3F86FF')):
        s.append(f'<rect x="20" y="{52 + i * 38}" width="28" height="28" rx="9" fill="{c}"/>')
    s.append('<circle cx="34" cy="258" r="15" fill="url(#mic)"/><rect x="31" y="249" width="6" height="11" rx="3" fill="#fff"/>'
             '<path d="M27.500 257a6.500 6.500 0 0 0 13 0M34 263.500v3" stroke="#fff" stroke-width="1.500" fill="none" stroke-linecap="round"/>')
    # map
    s.append('<g clip-path="url(#mp)"><rect x="68" y="8" width="332" height="276" fill="#1D2530"/>'
             '<path d="M68 196L176 190L184 284H68Z" fill="#17314D"/><path d="M276 30L372 26L376 98L282 103Z" fill="#1C3A33"/>')
    roads = ''.join(f'M{60 + i * 42} 0L{84 + i * 42} 292' for i in range(9)) + ''.join(f'M60 {34 + i * 41}L410 {18 + i * 41}' for i in range(7))
    s.append(f'<path d="{roads}" stroke="#3B4757" stroke-width="5.500" fill="none"/>')
    route = 'M236 292L226 157L339 134L328 0'
    s.append(f'<path d="{route}" stroke="#1B4FA8" stroke-width="11" fill="none" stroke-linejoin="round"/>'
             f'<path d="{route}" stroke="#418CFF" stroke-width="7" fill="none" stroke-linejoin="round"/>'
             f'<path class="fl" d="{route}" stroke="#CFE2FF" stroke-width="2.500" fill="none" stroke-linejoin="round" stroke-dasharray="7 21"/>'
             f'<g class="car"><circle r="20" fill="#418CFF" opacity=".25"/><circle r="10" fill="#fff"/><circle r="7" fill="#418CFF"/></g></g>'
             '<rect x="68" y="8" width="332" height="276" rx="18" fill="none" stroke="#fff" stroke-opacity=".25"/>')
    s.append('<rect x="80" y="20" width="124" height="46" rx="15" fill="#0B1026" fill-opacity=".86"/>'
             '<path d="M96 52v-7a6 6 0 0 1 6-6h12M109 33l6 6-6 6" stroke="#fff" stroke-width="3.500" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' +
             text('300 m', 128, 50, 22, '#fff', 'semi'))
    # now playing
    s.append('<g clip-path="url(#al)"><rect x="408" y="8" width="198" height="276" fill="url(#cv)"/><circle class="sun" cx="507" cy="128" r="70" fill="url(#sn)"/>')
    s.append(''.join(f'<rect x="408" y="{y}" width="198" height="{h}" fill="#5A2456" opacity=".75"/>' for y, h in ((140, 2), (152, 3.5), (165, 5), (179, 7))))
    s.append('<path d="M408 196Q440 176 470 190T536 184T606 194V284H408Z" fill="#1D0E3C"/><rect x="408" y="170" width="198" height="114" fill="url(#cf)"/></g>')
    s.append(text('Midnight Overpass', 422, 212, 18, '#fff', 'semi') + text('Neon Harbour', 422, 229, 14, '#D9CDF5', 'med', track=.3))
    wave = 'M392 241' + ''.join('q4 -5 8 0t8 0' for _ in range(9))
    s.append(f'<g clip-path="url(#wv)"><path class="wv" d="{wave}" stroke="#fff" stroke-width="2.600" fill="none"/></g>'
             '<path d="M500 241H592" stroke="#fff" stroke-opacity=".35" stroke-width="2.600" stroke-linecap="round"/><rect x="493" y="235" width="3" height="12" rx="1.500" fill="#fff"/>'
             '<rect x="494" y="251" width="27" height="27" rx="9" fill="#fff"/><path d="M503.500 258.500v12M511.500 258.500v12" stroke="#1D0E3C" stroke-width="3.400" stroke-linecap="round"/>'
             '<path d="M446 258v13M458 258v13l-10-6.500zM569 258v13M557 258v13l10-6.500z" stroke="#fff" stroke-width="1.600" fill="#fff" stroke-linejoin="round"/>'
             '<rect x="408" y="8" width="198" height="276" rx="18" fill="none" stroke="#fff" stroke-opacity=".25"/>')
    # clock and next stop
    s.append(f'<rect x="614" y="8" width="170" height="134" rx="18" {glass}/>' + text('2:49', 628, 80, 70, '#fff', 'semi') +
             '<path d="M646 119a9 9 0 1 1-7.500-13a7.300 7.300 0 0 0 7.500 13z" fill="#C4B0FF"/>' + text('7\u00b0 Clear', 656, 120, 18, '#E7DEFF', 'semi'))
    s.append(f'<rect x="614" y="150" width="170" height="134" rx="18" {glass}/>' + text('Next stop', 630, 182, 16, '#C4B0FF', 'semi') +
             text('Harbour Kitchen', 630, 207, 20, '#fff', 'semi') +
             '<rect x="630" y="226" width="104" height="38" rx="19" fill="#fff" fill-opacity=".2"/><path d="M644 246l14-7-5 15-3-6z" fill="#fff"/>' + text('Go', 668, 252, 19, '#fff', 'semi'))
    s.append(f'<path d="M0 20A20 20 0 0 1 20 0H330L190 {SH}H20A20 20 0 0 1 0 {SH - 20}Z" fill="#fff" opacity=".028"/>')
    return ''.join(s)


def scene(data):
    rnd = random.Random(11)
    repo = data['repos']['dash-deck']
    count, tag = repo['stars'], repo['release']
    T, N = 5.4, 10
    style = ('.ray{animation:ray 7.600s ease-in-out infinite}@keyframes ray{0%,100%{fill-opacity:.95}50%{fill-opacity:.3}}'
             '.a1{animation:a1 23s ease-in-out infinite alternate}@keyframes a1{from{transform:translateX(-50px)}to{transform:translateX(60px)}}'
             '.a2{animation:a1 31s ease-in-out infinite alternate-reverse}'
             f'.z{{transform-origin:{VX}px {VY}px;animation:z {T}s linear infinite both}}' + zoom_frames('z') + f'.y{{animation:y {T}s linear infinite both}}' + dash_frames('y') +
             '.st{transform-box:fill-box;transform-origin:center;animation:st 4.200s ease-in-out infinite}@keyframes st{50%{transform:scale(.78) rotate(8deg);opacity:.8}}'
             '.ha{animation:ha 4.200s ease-in-out infinite}@keyframes ha{50%{opacity:.35}}'
             '.pop{transform-box:fill-box;transform-origin:center;animation:pop .9s cubic-bezier(.2,1.6,.4,1) both}@keyframes pop{from{transform:scale(0) rotate(-90deg);opacity:0}}'
             '.ln{stroke-dasharray:1;stroke-dashoffset:0;animation:ln 2.200s 1.600s ease-out both}@keyframes ln{from{stroke-dashoffset:1}}'
             '.fl{animation:fl 1.400s linear infinite}@keyframes fl{to{stroke-dashoffset:-28}}'
             ".car{offset-path:path('M236 292L226 157L339 134L328 0');offset-rotate:0deg;animation:car 15s linear infinite}@keyframes car{from{offset-distance:4%}to{offset-distance:98%}}"
             '.sun{animation:sun 8s ease-in-out infinite alternate}@keyframes sun{to{transform:translateY(16px)}}'
             '.wv{animation:wv 1.100s linear infinite}@keyframes wv{to{transform:translateX(16px)}}'
             '.am{animation:am 6s ease-in-out infinite}@keyframes am{50%{opacity:.45}}'
             '.tw{animation:ha 5s ease-in-out infinite}')
    defs = (grad('ns', [(0, '#060A1E'), (.42, '#141A4A'), (.72, '#3B2470'), (.92, '#8A3F7E'), (1, '#E0708A')], 0, 0, 0, VY, 'u') +
            grad('g1', [(0, '#2BE0B5', 0), (.7, '#2BE0B5', .16), (1, '#7DFFDC', .62)]) +
            grad('g2', [(0, '#7A5CFF', 0), (.7, '#7A5CFF', .22), (1, '#B49BFF', .6)]) +
            grad('g3', [(0, '#FF5D8F', 0), (1, '#FF7FA8', .34)]) +
            rad('gs', [(0, '#FFE2A0', .75), (.35, '#FFC24D', .28), (1, '#FF9F43', 0)]) +
            rad('hl', [(0, '#FFF1CF', .34), (1, '#FFF1CF', 0)]) +
            grad('rd', [(0, '#2C2350'), (.3, '#15142F'), (1, '#0B0C1E')]) +
            grad('gd', [(0, '#2A1B48'), (.4, '#110F28'), (1, '#080919')]) +
            grad('ds', [(0, '#1C2147'), (.12, '#12152F'), (1, '#070918')]) +
            grad('sd', [(0, '#2BE0B5'), (.35, '#7A5CFF'), (.7, '#FF5D8F'), (1, '#FF9F43')], 0, 0, 1, 0) +
            grad('sc', [(0, '#3A1C5C', .9), (.55, '#231546', .5), (1, '#4A1F4C', .9)], 0, 0, 1, 1) +
            grad('cv', [(0, '#E0566A'), (.55, '#8E3B70'), (1, '#1D0E3C')]) + grad('cf', [(0, '#1D0E3C', 0), (.35, '#1D0E3C', .85), (1, '#160A30')]) +
            grad('sh', [(0, '#0A0C2A', .72), (.55, '#0A0C2A', .5), (1, '#0A0C2A', 0)], 0, 0, 1, 0) + grad('sn', [(0, '#FF6B68'), (1, '#FFC163')]) + grad('mic', [(0, '#FF6B9A'), (1, '#6A49E8')], 0, 0, 1, 1) +
            '<clipPath id="ws"><path d="M96 46Q500 22 904 46Q944 49 954 88L1046 500H-46L46 88Q56 49 96 46Z"/></clipPath>'
            '<clipPath id="mp"><rect x="68" y="8" width="332" height="276" rx="18"/></clipPath>'
            '<clipPath id="al"><rect x="408" y="8" width="198" height="276" rx="18"/></clipPath><clipPath id="wv"><rect x="422" y="230" width="70" height="22"/></clipPath>'
            '<clipPath id="mr"><rect x="427" y="38" width="146" height="37" rx="14"/></clipPath>')

    b = [f'<rect width="{W}" height="{H}" fill="#070918"/><g clip-path="url(#ws)"><rect width="{W}" height="{H}" fill="url(#ns)"/>']
    small = ''.join(f'M{n(rnd.uniform(0, W))} {n(rnd.uniform(40, 250))}h.01' for _ in range(90))
    b.append(f'<path class="tw" d="{small}" stroke="#DDE3FF" stroke-width="1.700" stroke-linecap="round" opacity=".7"/>')
    b.append(f'<g class="a2">{aurora(rnd, 214, 24, 170, "g2", 1.1, 38, 46)}</g><g class="a1">{aurora(rnd, 250, 20, 190, "g1", 3.6, 44, 38)}</g>'
             f'<g class="a2">{aurora(rnd, 276, 12, 90, "g3", 5.2, 22, 66)}</g>')

    # last night's city, now on the horizon behind the hills
    wk = [sum(d['count'] for d in w) for w in data['weeks']]
    top = max(max(wk), 1)
    bars = ''
    for i, c in enumerate(wk):
        if c: bars += f'M{n(318 + i * 7)} {VY}v-{n(5 + 34 * (c / top) ** .55)}h5.500V{VY}z'
    b.append(f'<path d="{bars}" fill="#2B1B52"/><path d="M0 {VY}V292Q90 262 170 284T330 290T452 300L500 {VY}L560 298Q640 280 720 290T880 268T1000 290V{VY}Z" fill="#1E1540"/>')
    b.append(f'<rect y="{VY}" width="{W}" height="220" fill="url(#gd)"/>')
    b.append(f'<path d="M{VX - 2} {VY}H{VX + 2}L{VX + 470} 520H{VX - 470}Z" fill="url(#rd)"/>'
             f'<path d="M{VX - 1.6} {VY}L{VX - 452} 520H{VX - 434}ZM{VX + 1.6} {VY}L{VX + 452} 520H{VX + 434}Z" fill="#D9DDFF" opacity=".55"/>')
    b.append(f'<ellipse cx="{VX}" cy="450" rx="330" ry="110" fill="url(#hl)"/>')
    for i in range(N):
        d = -i * T / N
        z = 11 - (i + .5) * (11 - .62) / N       # where it stands when animations are off
        lie = f'transform:translateY({210 / z:.1f}px) scale({1 / z:.3f},{(210 / z - 210 / (z + .42)) / 100:.3f})'
        posts = f'M{VX - 545} {VY + 214}v-86h12v86zM{VX + 533} {VY + 214}v-86h12v86z'
        eyes = f'M{VX - 544} {VY + 136}h10v20h-10zM{VX + 534} {VY + 136}h10v20h-10z'
        b.append(f'<g transform="translate({VX} {VY})"><path class="y" style="animation-delay:{d:.2f}s;{lie}" d="M-10 0L-9 -100H9L10 0Z" fill="#FFF3D6"/></g><g class="z" style="animation-delay:{d:.2f}s;transform:scale({1 / z:.3f})"><path d="{posts}" fill="#8E93C9"/><path d="{eyes}" fill="#FF9F43"/></g>')

    b.append(f'<rect width="620" height="{VY}" fill="url(#sh)"/>')
    # one gold star per GitHub star
    pts = sky_stars(count)
    size = 25 if count <= 8 else 15 if count <= 14 else 11 if count <= 40 else 8
    if 1 < len(pts) <= 24:
        b.append(f'<path class="ln" pathLength="1" d="M{"L".join(f"{n(x)} {n(y)}" for x, y in pts)}" stroke="#FFE2A0" stroke-opacity=".5" stroke-width="1.300" fill="none"/>')
    for i, (x, y) in enumerate(pts):
        dl = f'animation-delay:-{i * 1.37 % 4.2:.2f}s'
        b.append(f'<circle class="ha" style="{dl}" cx="{n(x)}" cy="{n(y)}" r="{size * 3.1:.0f}" fill="url(#gs)"/><g class="pop" style="animation-delay:{.5 + min(i, 20) * .28:.2f}s">'
                 f'<path class="st" style="{dl}" d="{star(x, y, size)}" fill="#FFD36B" stroke="#FFF4D2" stroke-width="1.200" stroke-linejoin="round"/></g>')
    b.append('</g>')

    # the car around it: mirror with the city in it, dash, light strip
    mini = ''.join(f'M{n(436 + i * 2.5)} 72v-{n(3 + 25 * (c / top) ** .6)}h2V72z' for i, c in enumerate(reversed(wk)) if c)
    b.append(f'<path d="M494 26h12v16h-12z" fill="#0D1024"/><rect x="421" y="33" width="158" height="47" rx="18" fill="#0D1024" stroke="#2C3263"/>'
             f'<g clip-path="url(#mr)"><rect x="427" y="38" width="146" height="37" fill="#1B1748"/><rect x="427" y="62" width="146" height="13" fill="#0D0F26"/><path d="{mini}" fill="#FFC98A"/></g>')
    b.append(f'<path d="M-10 476Q240 440 500 440T1010 476V{H}H-10Z" fill="url(#ds)"/>'
             '<path d="M-10 476Q240 440 500 440T1010 476" stroke="#5C63A8" stroke-opacity=".6" stroke-width="1.500" fill="none"/>'
             '<g class="am"><path d="M-10 489Q240 454 500 454T1010 489" stroke="url(#sd)" stroke-width="12" stroke-opacity=".16" fill="none"/>'
             '<path d="M-10 489Q240 454 500 454T1010 489" stroke="url(#sd)" stroke-width="2.600" fill="none"/></g>')
    b.append(f'<rect x="{SX - 12}" y="{SY - 12}" width="{SW + 24}" height="{SH + 24}" rx="32" fill="#04050E" stroke="#3A4078" stroke-width="1.500"/>'
             f'<g transform="translate({SX} {SY})">{screen(rnd)}</g>')

    # the words
    b.append(f'<path transform="translate(92 156) scale(.8)" d="{ART["marks"]["dash"]}" fill="#fff"/>')
    b.append(text('Android Auto for the phones', 96, 192, 25, '#F1ECFF', 'semi') + text('Google\u2019s app won\u2019t run on', 96, 221, 25, '#F1ECFF', 'semi'))
    b.append('<circle class="ha" cx="103" cy="251" r="6.500" fill="#7DFFDC"/>' + text(f'New release{", " + tag if tag else ""}', 119, 259, 25, '#A9FFE8', 'semi'))
    b.append(text(f'{count:,} stars and counting', 912, 86, 20, '#FFE2A0', 'semi', 'end') if count >= SAY_FROM else '')
    label = f'DashDeck, new release {tag}: Android Auto for the phones Google\'s app won\'t run on. Seen from the driver\'s seat at night, with {count} gold stars in the sky, one for each star on GitHub.'
    return svg(H, label, style, defs, ''.join(b), edge='#070918')
