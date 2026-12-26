"""Broad daylight. OneConnect: a photo, a line of text and a song hop between three devices."""
from kit import ART, W, grad, svg, text

H = 520
PAPER, INK, MID, SOFT, GREEN = '#F3F4EF', '#1A1A18', '#8B8C84', '#DDDFD6', '#2E9E50'
T = 11
A = 'M866 214C820 96 730 60 640 118'      # phone to monitor
B = 'M520 236C430 262 330 262 262 330'    # monitor to laptop
C = 'M330 440C500 512 720 500 858 372'    # laptop to phone


def hop(k, path, a, b):
    """A parcel that travels between a% and b% of the loop, and the line it draws."""
    return (f".p{k}{{opacity:0;offset-path:path('{path}');offset-rotate:0deg;animation:p{k} {T}s cubic-bezier(.45,0,.35,1) infinite}}"
            f'@keyframes p{k}{{0%,{a}%{{offset-distance:0%;opacity:0;transform:scale(.5)}}{a + 3}%{{opacity:1;transform:scale(1.08)}}{b - 3}%{{opacity:1;transform:scale(1)}}{b}%,100%{{offset-distance:100%;opacity:0;transform:scale(.55)}}}}'
            f'.l{k}{{stroke-dasharray:1;stroke-dashoffset:1;animation:l{k} {T}s cubic-bezier(.45,0,.35,1) infinite}}'
            f'@keyframes l{k}{{0%,{a}%{{stroke-dashoffset:1;opacity:1}}{b}%{{stroke-dashoffset:0;opacity:1}}{b + 6}%,100%{{stroke-dashoffset:0;opacity:0}}}}')


def shown(k, a, end=95):
    return f'.o{k}{{animation:o{k} {T}s ease-out infinite}}@keyframes o{k}{{0%,{a}%{{opacity:0}}{a + 3}%,{end}%{{opacity:1}}{end + 3}%,100%{{opacity:0}}}}'


def photo(x, y, w, h, r):
    return (f'<g transform="translate({x} {y}) scale({w / 100} {h / 70})"><rect width="100" height="70" rx="{r}" fill="#CFE8D2"/>'
            f'<circle cx="70" cy="22" r="9" fill="#FFF7DC"/><path d="M0 58L30 26L50 48L66 34L100 62V{70 - r}a{r} {r} 0 0 1-{r} {r}H{r}a{r} {r} 0 0 1-{r}-{r}z" fill="{GREEN}"/>'
            f'<path d="M50 48L66 34L100 62V{70 - r}a{r} {r} 0 0 1-{r} {r}H72z" fill="#1F7A3B"/></g>')


NOTE = 'M-5 9V-9L8 -12V6M-5 9a4.500 3.500 0 1 1-1-3M8 6a4.500 3.500 0 1 1-1-3'


def scene(data):
    style = (hop(1, A, 4, 20) + hop(2, B, 34, 50) + hop(3, C, 64, 80) + shown(1, 19) + shown(3, 79) +
             f'.ty{{transform-box:fill-box;transform-origin:left;animation:ty {T}s steps(18) infinite}}@keyframes ty{{0%,50%{{transform:scaleX(0)}}60%,95%{{transform:scaleX(1)}}96%,100%{{transform:scaleX(0)}}}}'
             '.sunny{animation:sy 16s ease-in-out infinite alternate}@keyframes sy{from{transform:translateX(-14px);opacity:.75}to{transform:translateX(26px);opacity:1}}'
             '.lf{transform-origin:440px 530px;animation:lf 7s ease-in-out infinite alternate}@keyframes lf{from{transform:rotate(-2.2deg)}to{transform:rotate(2.6deg)}}'
             '.cu{animation:cu 1.1s steps(1) infinite}@keyframes cu{50%{opacity:0}}'
             '.eq{transform-box:fill-box;transform-origin:bottom;animation:eq .9s ease-in-out infinite alternate}@keyframes eq{from{transform:scaleY(.2)}}'
             f'.f1{{transform-box:fill-box;transform-origin:center;animation:fl {T}s ease-out infinite}}@keyframes fl{{0%,1%,8%,100%{{transform:none}}4%{{transform:scale(1.13)}}}}'
             '.dot{animation:dot 2s ease-in-out infinite}@keyframes dot{50%{opacity:.25}}'
             '.ds{animation:dsh 2.4s linear infinite}@keyframes dsh{to{stroke-dashoffset:-22}}')
    defs = grad('out', [(0, PAPER, 0), (.85, PAPER)]) + '<pattern id="grid" width="25" height="25" patternUnits="userSpaceOnUse"><circle cx="12.500" cy="12.500" r="1.200" fill="#1A1A18" opacity=".13"/></pattern>'
    b = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/><rect width="{W}" height="{H}" fill="url(#grid)"/>']
    # sun through a window, and a branch moving outside it
    panes = ''
    for i in range(3):
        for j in range(2):
            x, y = 396 + i * 138 - j * 92, -20 + j * 262
            panes += f'M{x} {y}h118l-84 240h-118z'
    b.append(f'<path class="sunny" d="{panes}" fill="#fff"/>')
    leaves = ''
    for i in range(13):
        px, py = 470 + i * 27, 505 - i * 23 + (i % 3) * 3
        for side in (-1, 1):
            leaves += f'<path transform="translate({px} {py}) rotate({-40 + side * (52 - i)}) scale({1.15 - i * .05:.2f})" d="M0 0Q22 -17 52 0Q22 17 0 0Z"/>'
    b.append(f'<g class="lf" fill="{INK}" opacity=".055"><path d="M440 530Q600 420 830 216" stroke="{INK}" stroke-width="5" fill="none"/>{leaves}</g>')
    b.append(f'<rect y="{H - 90}" width="{W}" height="96" fill="url(#out)"/>')
    for x, y, rx in ((638, 312, 150), (212, 474, 190), (902, 430, 74)):
        b.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="9" fill="{INK}" opacity=".1"/>')
    # links: always on standby, then drawn in green as something crosses
    for k, p in enumerate((A, B, C), 1):
        b.append(f'<path class="ds" d="{p}" stroke="{MID}" stroke-width="3" stroke-dasharray="1 10" stroke-linecap="round" fill="none"/>'
                 f'<path class="l{k}" pathLength="1" d="{p}" stroke="{GREEN}" stroke-width="5" stroke-linecap="round" fill="none"/>')
    line = f'stroke="{INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
    # monitor
    b.append(f'<path d="M638 272v34M584 309h108" {line} fill="none"/><rect x="494" y="92" width="288" height="180" rx="16" fill="#fff" {line}/>'
             f'<rect x="512" y="110" width="84" height="11" rx="5.500" fill="{INK}"/><rect x="512" y="138" width="60" height="9" rx="4.500" fill="{SOFT}"/>'
             f'<rect x="512" y="156" width="74" height="9" rx="4.500" fill="{SOFT}"/><rect x="512" y="174" width="50" height="9" rx="4.500" fill="{SOFT}"/>'
             f'<rect x="512" y="222" width="74" height="30" rx="9" fill="#E3F2E5"/><path d="M526 237h34M526 244h22" stroke="{GREEN}" stroke-width="3.500" stroke-linecap="round"/>'
             f'<rect x="610" y="111" width="152" height="106" rx="12" fill="none" stroke="{SOFT}" stroke-width="3" stroke-dasharray="7 8"/><g class="o1">{photo(610, 111, 152, 106.4, 8)}</g><rect x="610" y="229" width="96" height="9" rx="4.500" fill="{SOFT}"/><rect x="610" y="245" width="58" height="9" rx="4.500" fill="{SOFT}"/>')
    # laptop
    b.append(f'<path d="M102 328h220a12 12 0 0 1 12 12v116H90V340a12 12 0 0 1 12-12z" fill="{INK}" {line}/><path d="M56 462h312" stroke="{INK}" stroke-width="13" stroke-linecap="round"/>'
             f'<path d="M114 356l11 10-11 10" stroke="#5BB974" stroke-width="4.500" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<rect class="ty" x="138" y="361" width="150" height="10" rx="5" fill="{PAPER}"/><rect x="114" y="392" width="112" height="9" rx="4.500" fill="#4A4B45"/>'
             f'<rect x="114" y="412" width="74" height="9" rx="4.500" fill="#4A4B45"/><rect class="cu" x="114" y="430" width="9" height="13" fill="#5BB974"/>')
    # phone
    b.append(f'<rect x="846" y="196" width="112" height="228" rx="24" fill="#fff" {line}/><path d="M889 212h26" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
             f'<g class="f1">{photo(862, 229, 80, 56, 9)}</g><rect x="862" y="292" width="37" height="30" rx="7" fill="{SOFT}"/><rect x="905" y="292" width="37" height="30" rx="7" fill="{SOFT}"/>'
             f'<rect x="862" y="334" width="80" height="70" rx="13" fill="{SOFT}"/><g class="o3"><rect x="862" y="334" width="80" height="70" rx="13" fill="{INK}"/>')
    for i in range(6):
        b.append(f'<rect class="eq" style="animation-delay:-{(i * .37) % .9:.2f}s;animation-duration:{.7 + (i % 3) * .17:.2f}s" x="{874 + i * 10}" y="350" width="5.500" height="38" rx="2.700" fill="{("#5BB974", PAPER)[i % 2]}"/>')
    b.append('</g>')
    # parcels
    card = f'fill="#fff" stroke="{INK}" stroke-width="4"'
    b.append(f'<g class="p1"><rect x="-34" y="-26" width="68" height="52" rx="10" {card}/>{photo(-27, -18.9, 54, 37.8, 9)}</g>')
    b.append(f'<g class="p2"><rect x="-38" y="-23" width="76" height="46" rx="10" {card}/><path d="M-24 -7h48M-24 6h30" stroke="{GREEN}" stroke-width="5.500" stroke-linecap="round"/></g>')
    b.append(f'<g class="p3"><circle r="27" {card}/><path d="{NOTE}" stroke="{GREEN}" stroke-width="4" fill="{GREEN}" fill-opacity=".9" stroke-linecap="round" stroke-linejoin="round"/></g>')
    # the words
    b.append(f'<path transform="translate(56 128) scale(.66)" d="{ART["marks"]["one"]}" fill="{INK}" stroke="{INK}" stroke-width="3.400" stroke-linejoin="round"/>')
    b.append(text('Files, clipboard, media and more,', 60, 172, 23, '#3C3D38', 'semi') + text('straight between your own devices', 60, 200, 23, '#3C3D38', 'semi'))
    b.append(f'<circle class="dot" cx="67" cy="237" r="6.500" fill="{GREEN}"/>' + text('In development testing', 84, 245, 23, '#1F7A3B', 'semi'))
    label = 'OneConnect, in development testing: files, clipboard, media and more, straight between your own devices. A photo flies from a phone to a monitor, text is copied to a laptop, and a song moves back to the phone.'
    return svg(H, label, style, defs, ''.join(b), edge='#F3F4EF')
