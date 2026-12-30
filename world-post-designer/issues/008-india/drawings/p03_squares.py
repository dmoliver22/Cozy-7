"""Issue 008 · page 3: the small drawings in the nine squares. Usage: p03_squares.py out.svg WHICH (SIZE=WxH in mm).
Sources (ledger F, read at source unless marked): hedge, Strachey 1882 pp. 219–220 ("London to Constantinople"); rocket, Dirom 1793,
glossary "Rocket" (tube about a foot long and an inch across, bamboo ten or twelve feet; over a thousand yards); goglet, Ain 22 (2½ sers of
saltpetre to 5 of water, a quarter of an hour); pillar, Fleet 1888 (23 ft 8 in; 16 in at the base, 12 in at the top); Lonar, NASA Earth
Observatory 2004 (almost 1,830 m across, about 150 m deep, rim about 20 m); chess, Murray 1913 (the 8 × 8 ashtapada, unchequered, and the
pieces); tea, Mann 1918 p. 17 (the eight lots of 10 January 1839 and "may be produced at 1s. per lb."); Tagore, Lok Sabha and Rajya Sabha
debates 1992 (V1 Q3). No animals are drawn; the person for scale is a plain figure 5 ft 8 in tall."""
import sys, math, os
from common import *

which = sys.argv[2]
W, H, o = start(os.environ.get('SIZE', '96x36'))
o[2] = ''
if os.environ.get('BG'):
    o[1] = o[1].replace('#fff', os.environ['BG'])

def person(x, base, height):
    """A plain standing figure, feet at (x, base), height in drawing units."""
    h = height; hr = h * 0.075
    o.append(f'<circle cx="{x:.2f}" cy="{base - h + hr:.2f}" r="{hr:.2f}" fill="{SOFT}"/>')
    o.append(f'<path d="M{x - h*0.11:.2f},{base - h*0.80:.2f} L{x + h*0.11:.2f},{base - h*0.80:.2f} L{x + h*0.09:.2f},{base - h*0.42:.2f} '
             f'L{x + h*0.07:.2f},{base:.2f} L{x + h*0.015:.2f},{base:.2f} L{x:.2f},{base - h*0.40:.2f} L{x - h*0.015:.2f},{base:.2f} '
             f'L{x - h*0.07:.2f},{base:.2f} L{x - h*0.09:.2f},{base - h*0.42:.2f} Z" fill="{SOFT}"/>')

if which == 'hedge':                      # 104 x 52, edge to edge of the square: the hedge and one of its guard-posts
    import random
    random.seed(11)
    base = 40.0; m = 2.55                 # mm to a foot: hedge 10 to 14 ft high (Strachey gives no height for the posts: not to scale)
    o.append(f'<rect x="0" y="{base}" width="{W}" height="{H - base}" fill="{CLAY}"/>')
    for layer, (col, lo, hi, step, sw) in enumerate(((PALE, 27, 34, 1.5, 0.35), (SOFT, 23, 30, 1.2, 0.35), (INK, 17, 26, 1.0, 0.38))):
        for i in range(-2, int(W / step) + 3):
            x = i * step + random.uniform(-0.5, 0.5); hh = random.uniform(lo, hi)
            c1, c2 = x + random.uniform(-3, 3), x + random.uniform(-5, 5)
            o.append(f'<path d="M{x:.2f},{base + 0.4:.2f} Q{c1:.2f},{base - hh*0.55:.2f} {c2:.2f},{base - hh:.2f}" fill="none" stroke="{col}" stroke-width="{sw}"/>')
            for k in range(5):
                t = random.uniform(0.15, 0.95)
                px = (1-t)**2 * x + 2*t*(1-t) * c1 + t*t * c2; py = base - (2*t*(1-t) * 0.55 + t*t) * hh
                d_ = random.choice([-1, 1])
                o.append(f'<line x1="{px:.2f}" y1="{py:.2f}" x2="{px + d_*random.uniform(1.2, 2.4):.2f}" y2="{py - random.uniform(0.3, 1.6):.2f}" stroke="{col}" stroke-width="{sw*0.75:.2f}"/>')
    gx = 80.0                             # the gate in the line, with its guard-post
    o.append(f'<rect x="{gx - 9}" y="{base - 27}" width="18" height="27" fill="{CRUMB}" stroke="{INK}" stroke-width="0.5"/>')
    o.append(f'<path d="M{gx - 11.5},{base - 27} L{gx},{base - 36.5} L{gx + 11.5},{base - 27} Z" fill="{RED}" stroke="{INK}" stroke-width="0.4"/>')
    o.append(f'<rect x="{gx - 3.6}" y="{base - 16.5}" width="7.2" height="16.5" fill="{INK}"/>')
    text(o, gx, base - 20.6, 'SALT', 3.4, 'middle', fam='Oswald', weight=700, ls=0.5)
    text(o, 4, base + 5.0, 'One hedge, 2,300 miles of customs line, 1,727 guard-posts.', 3.0, 'start', weight=600)
    text(o, 4, base + 9.2, 'Drawn from Strachey’s words, not from a plan. Drawing: The World Post', 2.5, 'start', italic=True, fill=SOFT)

elif which == 'rocket':                   # edge to edge: the rocket bounds across its square
    base = H - 11.0; ft = 1.95            # rocket and man to one scale: 1 ft = 1.95 mm; the bounds are a sketch
    o.append(f'<rect x="0" y="{base}" width="{W}" height="{H - base}" fill="{CLAY}"/>')
    o.append(f'<line x1="0" y1="{base}" x2="{W}" y2="{base}" stroke="{INK}" stroke-width="0.4"/>')
    hops = ((15.0, 60.0, 24.5), (60.0, 84.0, 12.0), (84.0, 97.0, 5.0))
    def hop(k, t):
        a, b, h = hops[k]; return a + (b - a) * t, base - 4 * h * t * (1 - t)
    for k in range(3):
        o.append(f'<polyline points="{P([hop(k, i / 30) for i in range(31)])}" fill="none" stroke="{RED}" stroke-width="0.45" stroke-dasharray="1.5,1.0"/>')
    for x in (60.0, 84.0, 97.0):           # dust where it strikes
        for dx, dy in ((-3.0, -1.6), (-1.4, -2.8), (1.4, -2.8), (3.0, -1.6)):
            o.append(f'<line x1="{x + dx * 0.45:.2f}" y1="{base + dy * 0.45:.2f}" x2="{x + dx:.2f}" y2="{base + dy:.2f}" stroke="{SOFT}" stroke-width="0.35"/>')
    hx, hy = hop(0, 0.66); a = math.radians(25)   # the head, just over the top of the first bound
    ux, uy = math.cos(a), math.sin(a)
    def q(d, off=0.0): return hx - ux * d - uy * off, hy - uy * d + ux * off
    tail, neck = q(12 * ft), q(1 * ft)
    o.append(f'<line x1="{tail[0]:.2f}" y1="{tail[1]:.2f}" x2="{neck[0]:.2f}" y2="{neck[1]:.2f}" stroke="{PALE}" stroke-width="0.9"/>')
    o.append(f'<polygon points="{P([q(ft, 0.75), q(0.2, 0.75), q(-1.1), q(0.2, -0.75), q(ft, -0.75)])}" fill="{INK}"/>')
    for off, d in ((0.45, 5.0), (0.0, 7.2), (-0.45, 5.0)):
        x1, y1 = q(ft + 0.3, off); x2, y2 = q(ft + d, off * 3.2)
        o.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{RED}" stroke-width="0.5"/>')
    text(o, hx + 3.0, hy - 1.0, 'iron tube, 1 ft', 3.1, 'start', halo=True)
    text(o, tail[0] - 1.6, tail[1] - 1.4, 'bamboo, 10 to 12 ft', 3.1, 'middle', fill=SOFT, italic=True, halo=True)
    person(8.5, base, 5.67 * ft)
    text(o, 4.0, base - 16.6, 'a man,', 2.9, 'start', fill=SOFT); text(o, 4.0, base - 13.0, '5 ft 8 in', 2.9, 'start', fill=SOFT)
    text(o, 4.0, base + 4.9, 'Rocket and man to one scale. The bounds are a sketch.', 3.2, 'start', weight=700)
    text(o, 4.0, base + 8.7, 'After Dirom’s description of 1793. Drawing: The World Post', 2.6, 'start', italic=True, fill=SOFT)

elif which == 'ice':
    o.append('<g transform="translate(-3.5,-1) scale(1.36)">')
    cx = 22.0; base = 29.0
    # basin
    o.append(f'<path d="M{cx - 17},{base - 12} Q{cx - 16},{base} {cx},{base} Q{cx + 16},{base} {cx + 17},{base - 12} Z" fill="{CLAY}" stroke="{INK}" stroke-width="0.4"/>')
    o.append(f'<ellipse cx="{cx}" cy="{base - 12}" rx="17" ry="2.6" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
    # goglet: round body, long neck, sealed
    o.append(f'<path d="M{cx - 1.6},{base - 27} L{cx - 1.6},{base - 20.5} Q{cx - 8},{base - 19} {cx - 7.5},{base - 13.5} Q{cx - 6},{base - 8.5} {cx},{base - 8.5} '
             f'Q{cx + 6},{base - 8.5} {cx + 7.5},{base - 13.5} Q{cx + 8},{base - 19} {cx + 1.6},{base - 20.5} L{cx + 1.6},{base - 27} Z" fill="{CRUMB}" stroke="{INK}" stroke-width="0.45"/>')
    o.append(f'<rect x="{cx - 2.2}" y="{base - 28.6}" width="4.4" height="1.8" rx="0.5" fill="{RED}"/>')
    o.append(f'<path d="M{cx + 9},{base - 24} q 4,2 2,6" fill="none" stroke="{SOFT}" stroke-width="0.4"/>')
    o.append(f'<path d="M{cx + 10.6},{base - 18.6} l 0.6,-1.8 l 1.3,1.4 z" fill="{SOFT}"/>')
    o.append('</g>')
    tx = 56
    for i, ln in enumerate(['2½ parts saltpetre', 'to 5 parts water.', 'Stir the sealed flask', 'in it for a quarter', 'of an hour.']):
        text(o, tx, 10 + i * 5.0, ln, 3.5, 'start', italic=(i > 1))
    text(o, tx, 10 + 5 * 5.0 + 1.2, 'Recipe: the Ain-i-Akbari', 2.7, 'start', fill=SOFT)

elif which == 'pillar':                   # edge to edge: the pillar in the rain. 1 ft = 1.7 mm
    import random
    random.seed(415)
    ft = 1.7; base = H - 7.6; cx = 32.0
    h = (23 + 8 / 12) * ft; rb = 16 / 12 * ft / 2; rt = 12 / 12 * ft / 2
    for _ in range(170):                  # the rain, clear of the words
        x, y = random.uniform(1, W + 2), random.uniform(0.5, base - 3.5)
        if 46 < x < 96 and 9 < y < 34 or 10 < x < 26 and base - h / 2 - 5 < y < base - h / 2 + 2: continue
        o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{x - 0.9:.2f}" y2="{y + 3.1:.2f}" stroke="{PALE}" stroke-width="0.28"/>')
    o.append(f'<rect x="0" y="{base}" width="{W}" height="{H - base}" fill="{CLAY}"/>')
    o.append(f'<line x1="0" y1="{base}" x2="{W}" y2="{base}" stroke="{INK}" stroke-width="0.4"/>')
    o.append(f'<path d="M{cx - rb:.2f},{base} L{cx - rt:.2f},{base - h + 2.4:.2f} L{cx - rt - 0.6:.2f},{base - h + 1.4:.2f} '
             f'Q{cx},{base - h - 0.6:.2f} {cx + rt + 0.6:.2f},{base - h + 1.4:.2f} L{cx + rt:.2f},{base - h + 2.4:.2f} L{cx + rb:.2f},{base} Z" fill="{INK}"/>')
    person(cx + 9, base, 5.67 * ft)
    o.append(f'<line x1="{cx - 6}" y1="{base}" x2="{cx - 6}" y2="{base - h:.2f}" stroke="{RED}" stroke-width="0.3"/>')
    for yy in (base, base - h):
        o.append(f'<line x1="{cx - 7}" y1="{yy:.2f}" x2="{cx - 5}" y2="{yy:.2f}" stroke="{RED}" stroke-width="0.3"/>')
    text(o, cx - 7.5, base - h / 2 + 1, '23 ft 8 in', 3.1, 'end', fill=RED)
    for i, ln in enumerate(['16 inches across at the foot,', '12 at the top.', 'Solid iron, with the', 'inscription cut into it.']):
        text(o, 50, 15.5 + i * 4.8, ln, 3.4, 'start', italic=(i > 1))
    text(o, 4.0, base + 4.9, 'Measurements: J. F. Fleet, 1888. The figure is 5 ft 8 in tall.', 2.6, 'start', italic=True, fill=SOFT)

elif which == 'lonar':                    # edge to edge, at true scale: 1,830 m across, 150 m deep, rim 20 m. 1 m = 0.045 mm
    s = 0.045; cx = W / 2; top = 17.0
    rim = 20 * s; d = 150 * s; r = 915 * s
    pts = []
    for i in range(0, 121):
        x = -r * 1.3 + i * (2.6 * r / 120)
        if abs(x) <= r: y = top + rim + d * (1 - (x / r) ** 2) ** 1.6 * 1.0
        else: y = top + rim * math.exp(-((abs(x) - r) / (0.18 * r)) ** 2)
        pts.append((cx + x, y))
    lake = [(px, py) for px, py in pts if py >= top + rim + d * 0.55]
    o.append(f'<path d="M{pts[0][0]:.2f},{H + 1} L{P(pts)} L{pts[-1][0]:.2f},{H + 1} Z" fill="{CLAY}" stroke="{INK}" stroke-width="0.4"/>')
    if lake:
        o.append(f'<path d="M{lake[0][0]:.2f},{lake[0][1]:.2f} L{P(lake)} Z" fill="{PALE}" stroke="none"/>')
        o.append(f'<line x1="{lake[0][0]:.2f}" y1="{lake[0][1]:.2f}" x2="{lake[-1][0]:.2f}" y2="{lake[-1][1]:.2f}" stroke="{INK}" stroke-width="0.3"/>')
    o.append(f'<line x1="{cx - r:.2f}" y1="{top - 4}" x2="{cx + r:.2f}" y2="{top - 4}" stroke="{RED}" stroke-width="0.35"/>')
    for xx in (cx - r, cx + r):
        o.append(f'<line x1="{xx:.2f}" y1="{top - 5}" x2="{xx:.2f}" y2="{top - 3}" stroke="{RED}" stroke-width="0.35"/>')
    text(o, cx, top - 5.8, 'about 1,830 metres', 4.0, 'middle', fill=RED)
    text(o, cx, top + rim + d + 6.0, 'floor of the crater, about 150 metres down', 3.3, 'middle', fill=INK)
    text(o, 4.0, H - 6.1, 'At true scale: the crater is twelve times wider than it is deep.', 3.05, 'start', weight=700)
    text(o, 4.0, H - 2.3, 'Measurements: NASA, 2004. Drawing: The World Post', 2.6, 'start', italic=True, fill=SOFT)

elif which == 'chess':
    n = 8; sq = 7.0; x0 = 0.4; y0 = 0.8
    o.append(f'<rect x="{x0}" y="{y0}" width="{n*sq}" height="{n*sq}" fill="{CRUMB}" stroke="{INK}" stroke-width="0.7"/>')
    for i in range(1, n):
        o.append(f'<line x1="{x0 + i*sq}" y1="{y0}" x2="{x0 + i*sq}" y2="{y0 + n*sq}" stroke="{INK}" stroke-width="0.3"/>')
        o.append(f'<line x1="{x0}" y1="{y0 + i*sq}" x2="{x0 + n*sq}" y2="{y0 + i*sq}" stroke="{INK}" stroke-width="0.3"/>')
    tx = x0 + n * sq + 5
    text(o, tx, 5.4, 'THE PIECES', 3.4, 'start', fam='Oswald', weight=700, fill=RED, ls=0.4)
    rows = [('raja', 'king'), ('mantri', 'counsellor'), ('naga', 'elephant'), ('turaga', 'horse'), ('ratha', 'chariot'), ('padati', 'foot soldier')]
    for i, (a, b) in enumerate(rows):
        text(o, tx, 11.4 + i * 5.0, a, 3.5, 'start', italic=True); text(o, tx + 14, 11.4 + i * 5.0, b, 3.5, 'start')
    for k, ln in enumerate(('The ashtapada: eight', 'squares by eight, all one', 'colour. Names from a', 'Sanskrit text quoted by', 'H. J. R. Murray, 1913.')):
        text(o, tx, 41.8 + k * 3.7, ln, 2.8, 'start', italic=True, fill=SOFT)

elif which == 'tea':
    lots = [21, 20, 16, 24, 25, 27.5, 28.5, 34]
    x0, base, bw, gap = 1.0, H - 7.0, 9.6, 2.35
    sc = (base - 10.5) / 34
    text(o, 0, 3.4, 'EIGHT LOTS OF ASSAM TEA', 3.4, 'start', fam='Oswald', weight=700, fill=RED, ls=0.4)
    text(o, 0, 7.6, 'shillings a pound, London, 10 January 1839', 3.0, 'start', italic=True)
    for i, v in enumerate(lots):
        x = x0 + i * (bw + gap)
        o.append(f'<rect x="{x:.2f}" y="{base - v*sc:.2f}" width="{bw}" height="{v*sc:.2f}" fill="{RED if i == 7 else INK}"/>')
        lab = f'{int(v)}s' if v == int(v) else f'{int(v)}s 6d'
        text(o, x + bw / 2, base - v * sc + 4.6, lab, 3.3, 'middle', fam='Oswald', weight=600, fill='#fff')
        o.append(f'<rect x="{x:.2f}" y="{base - sc:.2f}" width="{bw}" height="{sc:.2f}" fill="{CLAY}"/>')
    o.append(f'<line x1="0" y1="{base}" x2="{W}" y2="{base}" stroke="{INK}" stroke-width="0.4"/>')
    text(o, 0, base + 4.6, 'The pale foot of each bar is 1s: what it could be made for.', 3.0, 'start', italic=True)

elif which == 'tagore':
    y = 13.0; xa, xb, xc = 2.0, 54.0, 94.0
    o.append(f'<rect x="{xb:.2f}" y="{y - 2.2}" width="{xc - xb:.2f}" height="4.4" fill="{PINK}"/>')
    o.append(f'<line x1="{xa}" y1="{y}" x2="{xc}" y2="{y}" stroke="{INK}" stroke-width="0.5"/>')
    bx = (xa + xb) / 2
    o.append(f'<rect x="{bx - 1.6:.2f}" y="{y - 2}" width="3.2" height="4" fill="#fff"/>')
    for d in (-1.2, 1.2):
        o.append(f'<line x1="{bx + d - 0.8:.2f}" y1="{y + 2:.2f}" x2="{bx + d + 0.8:.2f}" y2="{y - 2:.2f}" stroke="{INK}" stroke-width="0.4"/>')
    for xx, lab, sub, col, anc in [(xa, '1941', 'Tagore dies', INK, 'start'), (xb, 'END OF 1991', 'fifty years up', INK, 'middle'), (xc, 'END OF 2001', 'sixty years up', RED, 'end')]:
        o.append(f'<circle cx="{xx:.2f}" cy="{y}" r="1.3" fill="{col}"/>')
        text(o, xx, y - 4.2, lab, 3.3, anc, fam='Oswald', weight=600, fill=col)
        text(o, xx, y + 6.0, sub, 3.0, anc, italic=True, fill=SOFT)
    text(o, (xa + xb) / 2, y - 4.2, '+50 years', 3.0, 'middle', fill=SOFT)
    text(o, W / 2, y + 13.4, '28 December 1991: with three days to go,', 3.0, 'middle', fill=RED)
    text(o, W / 2, y + 17.6, 'ten years are added, for every author', 3.0, 'middle', fill=RED)

finish(o, sys.argv[1], 'p03_' + which)
