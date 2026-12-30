"""Issue 009 page 6: a washing line of nine kangas. Every saying is one that Rose Marie Beck (Mombasa) or Saida Yahya-Othman (Zanzibar) recorded on a real
cloth; every pattern is the paper's own. Border (pindo), field (mji) and the saying (jina) in its panel low in the field, as on a real one. WHICH=blank: an empty one for the reader; teaser: page 1's. Usage: p06_line.py out.svg (SIZE=312x219)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, PINK
from typeset import width
W, H, o = start('312x219'); del o[2]
WH = '#fff'; N = [0]
def dots(x, y, w, h, s, r, c, half=True):
    j = 0; yy = y
    while yy <= y + h + s:
        xx = x + (s / 2 if half and j % 2 else 0)
        while xx <= x + w + s: o.append(f'<circle cx="{xx:.2f}" cy="{yy:.2f}" r="{r}" fill="{c}"/>'); xx += s
        yy += s * (0.87 if half else 1); j += 1
def star(cx, cy, R, r, n, c):
    o.append('<polygon points="' + ' '.join(f'{cx+(R if k%2==0 else r)*math.sin(math.pi*k/n):.2f},{cy-(R if k%2==0 else r)*math.cos(math.pi*k/n):.2f}' for k in range(2 * n)) + f'" fill="{c}"/>')
def rosette(cx, cy, R, c1, c2, c3, n=12):
    for k in range(n):
        a = 360 / n * k; o.append(f'<ellipse cx="{cx}" cy="{cy-R*0.62:.2f}" rx="{R*0.17:.2f}" ry="{R*0.36:.2f}" transform="rotate({a} {cx} {cy})" fill="{c1}"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R*0.30:.2f}" fill="{c2}"/><circle cx="{cx}" cy="{cy}" r="{R*0.14:.2f}" fill="{c3}"/>')
def border(kind, x, y, w, h, b, bg, c, c2):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>')
    def run(L, tr):
        n = max(4, round(L / b)); s = L / n; o.append(f'<g transform="{tr}">')
        for i in range(n):
            u = i * s; m = b
            if kind == 'teeth': o.append(f'<path d="M{u:.2f},{m} L{u+s/2:.2f},{m*0.18:.2f} L{u+s:.2f},{m} Z" fill="{c}"/><circle cx="{u:.2f}" cy="{m*0.32:.2f}" r="{m*0.12:.2f}" fill="{c2}"/>')
            elif kind == 'rings': o.append(f'<circle cx="{u+s/2:.2f}" cy="{m/2:.2f}" r="{m*0.33:.2f}" fill="{c}"/><circle cx="{u+s/2:.2f}" cy="{m/2:.2f}" r="{m*0.15:.2f}" fill="{c2}"/>')
            elif kind == 'diamond': o.append(f'<path d="M{u+s/2:.2f},{m*0.12:.2f} L{u+s*0.92:.2f},{m/2:.2f} L{u+s/2:.2f},{m*0.88:.2f} L{u+s*0.08:.2f},{m/2:.2f} Z" fill="{c}"/><circle cx="{u+s/2:.2f}" cy="{m/2:.2f}" r="{m*0.13:.2f}" fill="{c2}"/>')
            elif kind == 'waves': o.append(f'<path d="M{u:.2f},{m*0.68:.2f} q{s/4:.2f},{-m*0.62:.2f} {s/2:.2f},0 t{s/2:.2f},0" fill="none" stroke="{c}" stroke-width="{m*0.2:.2f}"/>')
            elif kind == 'bars': o.append(f'<rect x="{u+s*0.12:.2f}" y="{m*0.16:.2f}" width="{s*0.32:.2f}" height="{m*0.68:.2f}" fill="{c}"/><rect x="{u+s*0.62:.2f}" y="{m*0.34:.2f}" width="{s*0.2:.2f}" height="{m*0.32:.2f}" fill="{c2}"/>')
        o.append('</g>')
    run(w - 2 * b, f'translate({x+b} {y})'); run(w - 2 * b, f'translate({x+w-b} {y+h}) rotate(180)')
    run(h - 2 * b, f'translate({x+w} {y+b}) rotate(90)'); run(h - 2 * b, f'translate({x} {y+h-b}) rotate(-90)')
    for cx, cy in ((x + b / 2, y + b / 2), (x + w - b / 2, y + b / 2), (x + b / 2, y + h - b / 2), (x + w - b / 2, y + h - b / 2)): star(cx, cy, b * 0.40, b * 0.18, 6, c)
def cloth(x, y, w, h, say, kind, cols, field, pegs=2, pc=(CRUMB, INK), size=None):
    bg, c, c2, fbg = cols; N[0] += 1; i = N[0]; b = h * 0.135
    wave = ' '.join(f'q{-w/12:.2f},{(1.5 if k%2 else -1.5)*h/60:.2f} {-w/6:.2f},0' for k in range(6))
    d = f'M{x},{y} Q{x+w/2},{y+h*0.028:.2f} {x+w},{y} L{x+w},{y+h} {wave} Z'
    o.append(f'<clipPath id="c{i}"><path d="{d}"/></clipPath><g clip-path="url(#c{i})">')
    border(kind, x, y, w, h * 1.02, b, bg, c, c2)
    fx, fy, fw, fh = x + b, y + b, w - 2 * b, h * 1.02 - 2 * b
    o.append(f'<clipPath id="f{i}"><rect x="{fx}" y="{fy}" width="{fw}" height="{fh}"/></clipPath><g clip-path="url(#f{i})"><rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="{fbg}"/>')
    ph = h * 0.135; py = fy + fh - ph - h * 0.055
    field(fx, fy, fw, py - fy)
    o.append('</g>')
    sz = size or ph * 0.62
    while width(say, sz, 'Oswald', 700) + 0.1 * sz * len(say) > fw - 6: sz -= 0.05
    tw = width(say, sz, 'Oswald', 700) + 0.1 * sz * len(say); pw = min(fw - 1.6, tw + 6)
    o.append(f'<rect x="{x+w/2-pw/2:.2f}" y="{py:.2f}" width="{pw:.2f}" height="{ph:.2f}" fill="{pc[0]}" stroke="{pc[1]}" stroke-width="0.35"/>')
    text(o, x + w / 2, py + ph / 2 + sz * 0.36, say, sz, 'middle', 'Oswald', 600, pc[1], ls=round(0.08 * sz, 2))
    o.append(f'</g><path d="{d}" fill="none" stroke="{INK}" stroke-width="0.35"/>')
    for k in range(pegs):
        px = x + w * (0.05 + 0.90 * k / (pegs - 1)); py2 = y + h * 0.028 * (1 - (2 * (px - x) / w - 1) ** 2)
        o.append(f'<path d="M{px-1.0:.2f},{py2+4.2:.2f} v-6.6 a1.0,1.0 0 0 1 2.0,0 v6.6" fill="{CLAY}" stroke="{INK}" stroke-width="0.4"/><line x1="{px:.2f}" y1="{py2-1.2:.2f}" x2="{px:.2f}" y2="{py2+4.2:.2f}" stroke="{INK}" stroke-width="0.35"/>')
def line(y, x0=0, x1=W): o.append(f'<path d="M{x0},{y} Q{(x0+x1)/2},{y+1.4} {x1},{y}" fill="none" stroke="{INK}" stroke-width="0.6"/>')
def cap(x, w, y, eng, who, s=5.0, red=False):
    ls = eng.split('|')
    for k, l in enumerate(ls): text(o, x + w / 2, y + k * s * 1.08, l, s, 'middle', 'Fraunces', 700, RED if red else INK)
    y += len(ls) * s * 1.08 - (s * 0.05 if s < 8 else 2.6)
    for k, l in enumerate(who.split('|')): text(o, x + w / 2, y + k * 3.9, l, 3.2, 'middle', 'Newsreader', 400, SOFT, True)
# fields
def f_all(x, y, w, h):                                     # everything, and in the middle of it nothing
    dots(x + 2, y + 1.5, w, h, 5.6, 1.7, RED); cx, cy = x + w / 2, y + h / 2 + 0.6
    for r, c in ((h * 0.47, CRUMB), (h * 0.42, INK), (h * 0.36, CRUMB), (h * 0.30, RED), (h * 0.24, CRUMB)): o.append(f'<circle cx="{cx}" cy="{cy}" r="{r:.2f}" fill="{c}"/>')
    for sx in (-1, 1): rosette(cx + sx * w * 0.36, cy, h * 0.30, INK, RED, CRUMB)
def f_mama(x, y, w, h):
    rosette(x + w / 2, y + h / 2, h * 0.62, RED, INK, WH, 14)
    for sx in (-1, 1): rosette(x + w / 2 + sx * w * 0.33, y + h / 2, h * 0.32, INK, RED, WH, 8)
def f_heart(x, y, w, h):
    n = 6; s = w / n
    for k in range(n):
        cx, cy, r = x + s * (k + 0.5), y + h / 2 + (1.6 if k % 2 else -1.6), h * 0.21
        o.append(f'<path d="M{cx},{cy+r*1.5:.2f} C{cx-r*2.3:.2f},{cy:.2f} {cx-r*1.1:.2f},{cy-r*1.7:.2f} {cx},{cy-r*0.5:.2f} C{cx+r*1.1:.2f},{cy-r*1.7:.2f} {cx+r*2.3:.2f},{cy:.2f} {cx},{cy+r*1.5:.2f} Z" fill="{RED if k%2==0 else WH}"/>')
def f_star(x, y, w, h):
    import random; r = random.Random(7)
    for i in range(7):
        for j in range(3): star(x + w * (i + 0.5) / 7, y + h * (j + 0.5) / 3, h * (0.17 if (i + j) % 2 else 0.10), h * (0.07 if (i + j) % 2 else 0.04), 5, WH if (i + j) % 2 else RED)
def f_match(x, y, w, h):                                   # matches, one of them struck
    n = 13; s = w / n
    for k in range(n):
        cx = x + s * (k + 0.5); o.append(f'<line x1="{cx}" y1="{y+h*0.34:.2f}" x2="{cx}" y2="{y+h*0.92:.2f}" stroke="{WH}" stroke-width="0.9"/>')
        o.append(f'<ellipse cx="{cx}" cy="{y+h*0.28:.2f}" rx="1.0" ry="1.5" fill="{INK}"/>')
        if k == 6: o.append(f'<path d="M{cx},{y+h*0.02:.2f} C{cx+3.4:.2f},{y+h*0.22:.2f} {cx+2.2:.2f},{y+h*0.46:.2f} {cx},{y+h*0.46:.2f} C{cx-2.2:.2f},{y+h*0.46:.2f} {cx-3.4:.2f},{y+h*0.22:.2f} {cx},{y+h*0.02:.2f} Z" fill="{WH}"/>')
def f_check(x, y, w, h):
    s = h / 4
    for j in range(4):
        for i in range(int(w / s) + 1):
            if (i + j) % 2: o.append(f'<rect x="{x+i*s:.2f}" y="{y+j*s:.2f}" width="{s:.2f}" height="{s:.2f}" fill="{INK}"/>')
    dots(x + s / 2, y + s / 2, w, h - s / 2, s, s * 0.16, RED, False)
def f_house(x, y, w, h):                                   # doors, all of them shut
    n = 7; s = w / n
    for k in range(n):
        a, b2, t = x + s * k + s * 0.16, s * 0.68, y + h * 0.12
        o.append(f'<path d="M{a:.2f},{y+h*0.94:.2f} V{t+b2/2:.2f} a{b2/2:.2f},{b2/2:.2f} 0 0 1 {b2:.2f},0 V{y+h*0.94:.2f} Z" fill="{RED if k%2 else INK}"/><circle cx="{a+b2*0.76:.2f}" cy="{y+h*0.62:.2f}" r="0.5" fill="{WH}"/>')
def f_sun(x, y, w, h):                                     # a row of early suns
    n = 3; s = w / n
    for k in range(n):
        cx, cy = x + s * (k + 0.5), y + h * 0.88
        for a in range(-75, 76, 25): q = math.radians(a); o.append(f'<line x1="{cx+h*0.42*math.sin(q):.2f}" y1="{cy-h*0.42*math.cos(q):.2f}" x2="{cx+h*0.70*math.sin(q):.2f}" y2="{cy-h*0.70*math.cos(q):.2f}" stroke="{WH}" stroke-width="0.7"/>')
        o.append(f'<path d="M{cx-h*0.32:.2f},{cy:.2f} a{h*0.32:.2f},{h*0.32:.2f} 0 0 1 {h*0.64:.2f},0 Z" fill="{WH}"/>')
def f_eye(x, y, w, h):
    dots(x, y + 1, w, h, 3.1, 0.75, WH)
R = (RED, WH, INK, RED); K = (INK, WH, RED, INK)
line(5.5)
cloth(2, 6, 150, 112, 'ATAKA YOTE HUKOSA YOTE', 'teeth', (INK, CRUMB, RED, CRUMB), f_all, 4)
cloth(160, 6, 72, 47, 'NANI KAMA MAMA', 'rings', (RED, WH, INK, PINK), f_mama)
cloth(239, 6, 72, 47, 'PENZI LAKE KWANGU DAWA', 'waves', (INK, PINK, RED, INK), f_heart)
cap(160, 72, 61, 'There’s no one like a mother', 'the kind that you give as a present'); cap(239, 72, 61, 'His love is my medicine', 'Hawa, for her husband’s first wife to hear about')
line(77.5, 153)
cloth(160, 78, 72, 47, 'SI MIZIZI SI HIRIZI BALI NI BAHATI YANGU', 'bars', (CLAY, RED, INK, INK), f_star)
cloth(239, 78, 72, 47, 'KIBIRITI CHAKO KATINGISHIE KWENGINE', 'diamond', (INK, WH, RED, RED), f_match)
cap(160, 72, 133, 'It’s not witchcraft, I’m just lucky', 'Hawa again'); cap(239, 72, 133, 'Go shake your matchbox|somewhere else', 'Salama, to a friend who had stopped being one', 5.0)
cap(2, 150, 129, 'Who wants all, usually loses all', 'Ms Yasmin, to Ms Hafswa next door', 9.4, True)
line(151.5)
cloth(2, 152, 72, 47, 'HUNILISHI HUNIVISHI WALA HUNIBABAISHI', 'diamond', (RED, INK, WH, WH), f_check)
cloth(81, 152, 72, 47, 'PAKA WA JIRANI USIMKARIBISHE NDANI', 'teeth', (INK, RED, WH, SAND), f_house)
cloth(160, 152, 72, 47, 'ASUBUHI NA MAPEMA WAMESHAANZA KUSEMA', 'rings', (INK, WH, RED, RED), f_sun)
cloth(239, 152, 72, 47, 'USILOLIJUA LITAKUSUMBUA', 'waves', (RED, WH, INK, INK), f_eye)
cap(2, 72, 207, 'You neither feed me nor clothe me,|and you don’t scare me', 'Salama'); cap(81, 72, 207, 'Don’t let the neighbour’s cat|into your house', 'Salama')
cap(160, 72, 207, 'You’ve already started gossiping|so early in the morning', 'a whole wedding party: the bride’s side'); cap(239, 72, 207, 'What you don’t know|will nag at you', 'the same wedding: the groom’s side')
if os.environ.get('WHICH') == 'blank':                      # one for the reader: a border, and nothing in it
    W, H, o = 101.33, 70, [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 101.33 70" font-family="Newsreader" fill="{INK}" stroke-linecap="round" stroke-linejoin="round">', '<rect width="101.33" height="70" fill="#fff"/>']
    border('diamond', 0.3, 0.3, 100.7, 69.4, 9.2, RED, WH, INK)
    o.append(f'<rect x="9.5" y="9.5" width="82.3" height="51" fill="#fff" stroke="{INK}" stroke-width="0.5"/><rect x="15" y="43.5" width="71.3" height="11.5" fill="#fff" stroke="{INK}" stroke-width="0.5"/>')
    o.append(f'<line x1="19" y1="51.6" x2="82.3" y2="51.6" stroke="{PALE}" stroke-width="0.3"/>')
if os.environ.get('WHICH') == 'teaser':                     # page 1: a folded one, 29 x 40
    W, H, o = 29, 40, ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 29 40" font-family="Newsreader" stroke-linecap="round" stroke-linejoin="round">']
    border('waves', 0, 0, 29, 40, 4.4, INK, PINK, RED); o.append(f'<rect x="4.4" y="4.4" width="20.2" height="31.2" fill="{INK}"/>')
    for k, (cx, cy, r, c) in enumerate(((8.3, 14.4, 2.7, RED), (14.5, 11.6, 2.7, WH), (20.7, 14.4, 2.7, RED))):   # three of the six hearts on page 6
        o.append(f'<path d="M{cx},{cy+r*1.5:.2f} C{cx-r*2.3:.2f},{cy:.2f} {cx-r*1.1:.2f},{cy-r*1.7:.2f} {cx},{cy-r*0.5:.2f} C{cx+r*1.1:.2f},{cy-r*1.7:.2f} {cx+r*2.3:.2f},{cy:.2f} {cx},{cy+r*1.5:.2f} Z" fill="{c}"/>')
    o.append(f'<rect x="5.4" y="22.4" width="18.2" height="11.6" fill="{CRUMB}"/>')
    text(o, 14.5, 27.2, 'PENZI LAKE', 3.6, 'middle', 'Oswald', 600, INK, ls=0.15); text(o, 14.5, 31.7, 'KWANGU DAWA', 2.6, 'middle', 'Oswald', 600, INK, ls=0.1)
finish(o, sys.argv[1], 'washing line')
