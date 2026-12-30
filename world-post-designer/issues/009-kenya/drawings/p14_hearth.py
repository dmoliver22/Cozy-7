"""Issue 009 page 14: a cooking pot on three stones, the answer to the riddle on its rim (Beech, 1918, no. 12). The recipe is set inside the pot and the
regulars inside the stones. Usage: p14_hearth.py out.svg (SIZE=312x335); WHICH=noon the shadow of the metre stick from above, one third of its true length; WHICH=work the prices as hours; WHICH=fares the five single fares, Mombasa to Nairobi, 1906, as tickets."""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, PINK
WHICH = os.environ.get('WHICH', 'hearth')
if WHICH == 'hearth':
    W, H, o = start('312x335'); del o[2]
    q = random.Random(12)
    # the fire, behind the stones and up the sides of the pot
    def flame(x, y, h, w, col, lean=0):
        tx = x + lean
        o.append(f'<path d="M{tx:.1f},{y-h} C{tx+0.12*w:.1f},{y-0.78*h:.1f} {x+0.62*w:.1f},{y-0.6*h:.1f} {x+0.5*w:.1f},{y-0.28*h:.1f} C{x+0.42*w:.1f},{y-0.06*h:.1f} {x+0.2*w:.1f},{y} {x},{y} '
                 f'C{x-0.3*w:.1f},{y} {x-0.6*w:.1f},{y-0.16*h:.1f} {x-0.5*w:.1f},{y-0.4*h:.1f} C{x-0.4*w:.1f},{y-0.62*h:.1f} {tx-0.16*w:.1f},{y-0.72*h:.1f} {tx:.1f},{y-h} Z" fill="{col}"/>')
    for x, m in ((18, 1), (294, -1)):                     # up the sides of the pot, from behind the outer stones
        for dx, h, w, l in ((-9, 70, 13, -3), (3, 92, 17, 3), (17, 66, 16, 5), (31, 44, 14, 5)): flame(x + dx * m, 226, h, w, RED, l * m)
        for dx, h, w, l in ((-7, 48, 6, -1), (4, 62, 8, 2), (17, 46, 7, 3)): flame(x + dx * m, 226, h, w, PINK, l * m)
    for x, m in ((102.5, 1), (209.5, -1)):
        o.append(f'<rect x="{x-12}" y="262" width="24" height="75" fill="{RED}"/>')
        for dx, h, w, l in ((-12, 104, 20, -4), (0, 150, 22, 1), (12, 116, 20, 4)): flame(x + dx * m, 330, h, w, RED, l * m)
        for dx, h, w, l in ((-2.4, 84, 5, -1), (2.4, 106, 5, 1)): flame(x + dx * m, 350, h, w, PINK, l * m)
    # the pot
    pot = 'M38,14 C14,34 0,66 0,102 C0,158 44,207 156,207 C268,207 312,158 312,102 C312,66 298,34 274,15 Z'
    o.append(f'<path d="{pot}" fill="{INK}"/>')
    o.append(f'<rect x="22" y="0" width="268" height="17" rx="8.5" fill="{INK}"/><path d="M41,17.4 Q156,18.6 271,17.4" fill="none" stroke="{SOFT}" stroke-width="0.7"/>')
    for k in range(2): o.append(f'<path d="M{24-3*k},{36+7*k} Q156,{27+7*k} {288+3*k},{36+7*k}" fill="none" stroke="{SOFT}" stroke-width="0.5" stroke-dasharray="{(0.1, 3.0, 0.1)[k]} {(2.6, 2.2, 2.6)[k]}"/>')
    # the three stones
    for i, (x0, top, seed) in enumerate(((1, 184, 3), (108, 194, 5), (215, 184, 8))):
        g = random.Random(seed); w = 96; b = 335; cx, cy, rx, ry = x0 + w / 2, (top + b) / 2, w / 2, (b - top) / 2; pts = []
        for k in range(72):
            t = 2 * math.pi * k / 72; c, s = math.cos(t), math.sin(t); n = 4.6 if s < 0 else 7
            wob = 1 + 0.010 * math.sin(3 * t + seed) + 0.007 * math.sin(5 * t + 2 * seed)
            pts.append((cx + min(rx, rx * wob) * math.copysign(abs(c) ** (2 / n), c), min(b, cy + ry * wob * math.copysign(abs(s) ** (2 / n), s))))
        d = 'M' + ' L'.join(f'{a:.2f},{e:.2f}' for a, e in pts) + ' Z'
        o.append(f'<clipPath id="s{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{SAND}" stroke="{INK}" stroke-width="1.1"/><g clip-path="url(#s{i})">')
        for _ in range(420):
            e = g.choice(('l', 'r', 't', 't', 'b')); r = abs(g.gauss(0, 2.0)); x = {'l': x0 + r, 'r': x0 + w - r}.get(e, g.uniform(x0, x0 + w)); y = {'t': top + abs(g.gauss(0, 2.6)), 'b': b - r * 0.6}.get(e, g.uniform(top, b))
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{g.uniform(0.15, 0.5):.2f}" fill="{g.choice((PALE, SOFT, PALE))}"/>')
        o.append('</g>')
    finish(o, sys.argv[1], 'hearth')
elif WHICH == 'fares':
    W, H, o = start('80x31.6'); del o[2]; o[1] = f'<rect width="{W}" height="{H}" fill="{SAND}"/>'
    def ticket(x, y, w, h, kind, rs, an, fill, ink, big=7.6):
        r = 1.5                                            # a card ticket, with a bite out of each side
        o.append(f'<path d="M{x},{y} H{x+w} V{y+h/2-r} A{r},{r} 0 0 0 {x+w},{y+h/2+r} V{y+h} H{x} V{y+h/2+r} A{r},{r} 0 0 0 {x},{y+h/2-r} Z" fill="{fill}" stroke="{INK}" stroke-width="0.35"/>')
        text(o, x + w / 2, y + 4.7, kind.upper(), 2.9, 'middle', 'Oswald', 600, ink, ls=0.25)
        text(o, x + w / 2, y + 10.4, f'{rs}', big * 0.75, 'middle', 'Fraunces', 700, ink)
        text(o, x + w / 2, y + 13.7, f'rupees {an} annas', 2.6, 'middle', 'Newsreader', 400, ink)
    for i, a in enumerate((('First class', 61, 5), ('Second class', 30, 11), ('Inter class', 20, 7))): ticket(0.3 + 26.95 * i, 0.3, 25.5, 14.8, *a, CRUMB, INK)
    ticket(0.3, 16.5, 25.5, 14.8, 'Third class', 10, 4, CRUMB, INK); ticket(27.25, 16.5, 52.45, 14.8, 'Horse or mule, in a horse box', 81, 12, RED, '#fff')
    finish(o, sys.argv[1], 'fares')
elif WHICH == 'noon':
    # the shadow alone, seen from straight above, at a third of its real length; the red dot is the top of the stick
    W, H, o = start('80x35'); del o[2]; o[1] = f'<rect width="{W}" height="{H}" fill="{SAND}"/>'
    S = 10 / 3; w = 4.4
    for i, (d, sh) in enumerate((('1 Sept', 16.9), ('15 Sept', 7.6), ('23 Sept', 2.1), ('26 Sept', 0.1))):
        y = 4.2 + i * 8.7; x = 14.5; L = sh * S
        text(o, 0, y + 1.3, d, 3.5, 'start', 'Oswald', 600, INK)
        if L > 1: o.append(f'<rect x="{x}" y="{y-w/2}" width="{L:.2f}" height="{w}" fill="{INK}"/>')
        o.append(f'<circle cx="{x}" cy="{y}" r="{w/2+0.35:.2f}" fill="{RED}"/>')
        lab = f'{round(sh)} centimetres' if i == 1 else f'{round(sh)} cm' if sh > 1 else 'one millimetre'
        if L > 40: text(o, x + L - 2, y + 1.25, lab, 3.4, 'end', 'Newsreader', 600, '#fff')
        else: text(o, x + max(L, w / 2) + 2, y + 1.25, lab, 3.4, 'start', 'Newsreader', 600, RED if i == 3 else INK)
    finish(o, sys.argv[1], 'noon')
else:
    W, H, o = start('80x56'); del o[2]; o[1] = f'<rect width="{W}" height="{H}" fill="{SAND}"/>'
    WAGE = 161.34; items = (('Sugar, 1 kilo', 162.74, '162.74'), ('Maize flour, 2 kilos', 173.25, '173.25'), ('Paraffin, 1 litre', 220.88, '220.88'), ('Mombasa by train', 1500, '1,500')); k = 80 / (1500 / WAGE)
    for i, (nm, sh, lab) in enumerate(items):
        y = 3.6 + 14.2 * i; hrs = sh / WAGE; mins = round(hrs * 60); t = f'{mins//60} h {mins%60:02d} min'
        text(o, 0, y, nm, 3.2, 'start', 'Newsreader', 400, INK); text(o, 50, y, lab, 3.2, 'end', 'Newsreader', 400, INK); text(o, 80, y, t, 3.2, 'end', 'Oswald', 600, RED)
        o.append(f'<rect x="0" y="{y+1.7:.2f}" width="{hrs*k:.2f}" height="4.4" fill="{RED if i < 3 else INK}"/>')
        for h in range(1, int(hrs) + 1):
            if h * k < hrs * k - 0.3: o.append(f'<line x1="{h*k:.2f}" y1="{y+1.7:.2f}" x2="{h*k:.2f}" y2="{y+6.1:.2f}" stroke="{SAND}" stroke-width="0.45" stroke-linecap="butt"/>')
    finish(o, sys.argv[1], 'work')
