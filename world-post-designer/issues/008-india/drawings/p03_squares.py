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

if which == 'hedge':
    base = 22.0
    o.append(f'<rect x="0" y="{base}" width="{W}" height="2.2" fill="{CLAY}"/>')
    import random
    random.seed(7)
    for i in range(int(W / 1.2)):
        x = i * 1.2 + random.uniform(-0.4, 0.4)
        hh = random.uniform(9, 14)
        o.append(f'<path d="M{x:.2f},{base:.2f} Q{x + random.uniform(-2, 2):.2f},{base - hh*0.6:.2f} {x + random.uniform(-3, 3):.2f},{base - hh:.2f}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
        for k in range(3):
            yy = base - random.uniform(2, hh)
            o.append(f'<line x1="{x:.2f}" y1="{yy:.2f}" x2="{x + random.choice([-1.6, 1.6]):.2f}" y2="{yy - 1.0:.2f}" stroke="{INK}" stroke-width="0.25"/>')
    for gx in (14, 50, 86):
        o.append(f'<rect x="{gx - 2.2}" y="{base - 13}" width="4.4" height="13" fill="{CRUMB}" stroke="{INK}" stroke-width="0.35"/>')
        o.append(f'<path d="M{gx - 3.2},{base - 13} L{gx},{base - 16.2} L{gx + 3.2},{base - 13} Z" fill="{RED}"/>')
    text(o, W / 2, base + 7.2, '“If put down in Europe, it would have stretched from London to Constantinople.”', 2.6, 'middle', italic=True)
    text(o, W / 2, base + 11.0, 'Sir John Strachey, 1882, of the line at over 1,500 miles. Drawing: The World Post', 2.2, 'middle', fill=SOFT)

elif which == 'rocket':
    # scale: 1 ft = 4.5 mm
    ft = 4.5; base = 28.0; x0 = 6
    bam = 11 * ft
    o.append(f'<line x1="{x0}" y1="{base - 9}" x2="{x0 + bam}" y2="{base - 9}" stroke="{GRAVEL}" stroke-width="1.1"/>')
    for k in range(1, 6):
        o.append(f'<line x1="{x0 + k*bam/6:.2f}" y1="{base - 9.7}" x2="{x0 + k*bam/6:.2f}" y2="{base - 8.3}" stroke="{SOFT}" stroke-width="0.3"/>')
    o.append(f'<rect x="{x0 + bam - 0.5}" y="{base - 9 - ft/24}" width="{ft}" height="{ft/12 + 0.6}" fill="{INK}"/>')
    o.append(f'<path d="M{x0 + bam + ft - 0.5},{base - 9 - 0.6} L{x0 + bam + ft + 1.6},{base - 9} L{x0 + bam + ft - 0.5},{base - 9 + 0.6} Z" fill="{INK}"/>')
    text(o, x0 + bam + ft / 2, base - 12.2, 'iron tube, 1 ft', 2.4, 'middle', fill=INK)
    text(o, x0 + bam / 2, base - 11.5, 'bamboo, 10 to 12 ft', 2.4, 'middle', fill=SOFT, italic=True)
    person(x0 + bam + ft + 12, base, 5.67 * ft)
    o.append(f'<line x1="0" y1="{base}" x2="{W}" y2="{base}" stroke="{PALE}" stroke-width="0.3"/>')
    text(o, x0 + bam + ft + 16, base - 14, 'a man,', 2.3, 'start', fill=SOFT)
    text(o, x0 + bam + ft + 16, base - 10.8, '5 ft 8 in', 2.3, 'start', fill=SOFT)
    text(o, 0.5, base + 6.0, 'To scale, from the 1793 description. Range: “upwards of a thousand yards”.', 2.4, 'start', italic=True, fill=SOFT)

elif which == 'ice':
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
    tx = 46
    for i, ln in enumerate(['2½ parts saltpetre', 'to 5 parts water.', 'Stir the sealed flask', 'in it for a quarter', 'of an hour.']):
        text(o, tx, 8 + i * 4.3, ln, 3.0, 'start', italic=(i > 1))
    text(o, tx, 8 + 5 * 4.3 + 1.2, 'The recipe from the Ain-i-Akbari', 2.3, 'start', fill=SOFT)

elif which == 'pillar':
    # scale: 1 ft = 1.25 mm
    ft = 1.25; base = H - 3.0; cx = 30.0
    h = (23 + 8 / 12) * ft; rb = 16 / 12 * ft / 2; rt = 12 / 12 * ft / 2
    o.append(f'<line x1="2" y1="{base}" x2="{W - 2}" y2="{base}" stroke="{PALE}" stroke-width="0.3"/>')
    o.append(f'<path d="M{cx - rb:.2f},{base} L{cx - rt:.2f},{base - h + 2.4:.2f} L{cx - rt - 0.6:.2f},{base - h + 1.4:.2f} '
             f'Q{cx},{base - h - 0.6:.2f} {cx + rt + 0.6:.2f},{base - h + 1.4:.2f} L{cx + rt:.2f},{base - h + 2.4:.2f} L{cx + rb:.2f},{base} Z" fill="{INK}"/>')
    person(cx + 7, base, 5.67 * ft)
    o.append(f'<line x1="{cx - 6}" y1="{base}" x2="{cx - 6}" y2="{base - h:.2f}" stroke="{RED}" stroke-width="0.3"/>')
    for yy in (base, base - h):
        o.append(f'<line x1="{cx - 7}" y1="{yy:.2f}" x2="{cx - 5}" y2="{yy:.2f}" stroke="{RED}" stroke-width="0.3"/>')
    text(o, cx - 7.5, base - h / 2 + 1, '23 ft 8 in', 2.5, 'end', fill=RED)
    tx = 48
    for i, ln in enumerate(['16 inches across at the foot,', '12 at the top.', 'Solid iron, with the', 'inscription cut into it.']):
        text(o, tx, 10 + i * 4.2, ln, 2.9, 'start', italic=(i > 1))
    text(o, tx, 10 + 4 * 4.2 + 1.0, 'Fleet, 1888. Figure 5 ft 8 in, to scale.', 2.3, 'start', fill=SOFT)

elif which == 'lonar':
    # true scale: 1,830 m across, 150 m deep, rim 20 m. 1 m = 0.045 mm
    s = 0.045; cx = W / 2; top = 12.0
    rim = 20 * s; d = 150 * s; r = 915 * s
    pts = []
    for i in range(0, 121):
        x = -r * 1.25 + i * (2.5 * r / 120)
        if abs(x) <= r:
            y = top + rim + d * (1 - (x / r) ** 2) ** 1.6 * 1.0
        else:
            y = top + rim * math.exp(-((abs(x) - r) / (0.18 * r)) ** 2)
        pts.append((cx + x, y))
    lake = [(px, py) for px, py in pts if py >= top + rim + d * 0.55]
    o.append(f'<path d="M{pts[0][0]:.2f},{H - 8} L{P(pts)} L{pts[-1][0]:.2f},{H - 8} Z" fill="{CLAY}" stroke="{INK}" stroke-width="0.4"/>')
    if lake:
        o.append(f'<path d="M{lake[0][0]:.2f},{lake[0][1]:.2f} L{P(lake)} Z" fill="{GRAVEL}" stroke="none"/>')
        o.append(f'<line x1="{lake[0][0]:.2f}" y1="{lake[0][1]:.2f}" x2="{lake[-1][0]:.2f}" y2="{lake[-1][1]:.2f}" stroke="{INK}" stroke-width="0.3"/>')
    o.append(f'<line x1="{cx - r:.2f}" y1="{top - 4}" x2="{cx + r:.2f}" y2="{top - 4}" stroke="{RED}" stroke-width="0.3"/>')
    for xx in (cx - r, cx + r):
        o.append(f'<line x1="{xx:.2f}" y1="{top - 5}" x2="{xx:.2f}" y2="{top - 3}" stroke="{RED}" stroke-width="0.3"/>')
    text(o, cx, top - 5.4, 'about 1,830 metres', 2.6, 'middle', fill=RED)
    text(o, cx + r * 0.18, top + rim + d + 4.2, 'lake floor, about 150 m down', 2.4, 'start', fill=INK)
    text(o, cx, H - 3.2, 'Drawn to true scale: the crater is twelve times wider than it is deep.', 2.4, 'middle', italic=True, fill=SOFT)

elif which == 'chess':
    n = 8; sq = 3.4; x0 = 4.0; y0 = 3.0
    o.append(f'<rect x="{x0}" y="{y0}" width="{n*sq}" height="{n*sq}" fill="{CRUMB}" stroke="{INK}" stroke-width="0.5"/>')
    for i in range(1, n):
        o.append(f'<line x1="{x0 + i*sq}" y1="{y0}" x2="{x0 + i*sq}" y2="{y0 + n*sq}" stroke="{INK}" stroke-width="0.25"/>')
        o.append(f'<line x1="{x0}" y1="{y0 + i*sq}" x2="{x0 + n*sq}" y2="{y0 + i*sq}" stroke="{INK}" stroke-width="0.25"/>')
    tx = x0 + n * sq + 6
    text(o, tx, 6.2, 'THE PIECES', 2.6, 'start', fam='Oswald', weight=700, fill=RED, ls=0.3)
    rows = [('raja', 'king'), ('mantri', 'counsellor'), ('naga', 'elephant'), ('turaga', 'horse'), ('ratha', 'chariot'), ('padati', 'foot soldier')]
    for i, (a, b) in enumerate(rows):
        text(o, tx, 11 + i * 3.7, a, 2.8, 'start', italic=True)
        text(o, tx + 13, 11 + i * 3.7, b, 2.8, 'start', fill=SOFT)
    text(o, tx, 11 + 6 * 3.7 + 0.8, 'Names from a Sanskrit text quoted by Murray, 1913.', 2.2, 'start', fill=SOFT)

elif which == 'tea':
    lots = [('S', 21), ('S', 20), ('S', 16), ('P', 24), ('P', 25), ('P', 27.5), ('P', 28.5), ('P', 34)]
    x0, base, bw, gap = 10.0, H - 7.5, 6.2, 1.8
    sc = (base - 6) / 34
    for v in (10, 20, 30):
        o.append(f'<line x1="{x0 - 1}" y1="{base - v*sc:.2f}" x2="{x0 + 8*(bw+gap):.2f}" y2="{base - v*sc:.2f}" stroke="{GRAVEL}" stroke-width="0.2"/>')
        text(o, x0 - 2, base - v * sc + 0.9, f'{v}s', 2.3, 'end', fill=SOFT)
    for i, (k, v) in enumerate(lots):
        x = x0 + i * (bw + gap)
        o.append(f'<rect x="{x:.2f}" y="{base - v*sc:.2f}" width="{bw}" height="{v*sc:.2f}" fill="{RED if i == 7 else INK}"/>')
        lab = f'{int(v)}s' if v == int(v) else f'{int(v)}s 6d'
        text(o, x + bw / 2, base - v * sc - 1.0, lab, 2.2, 'middle', fill=INK)
    o.append(f'<line x1="{x0 - 1}" y1="{base - 1*sc:.2f}" x2="{x0 + 8*(bw+gap):.2f}" y2="{base - 1*sc:.2f}" stroke="{RED}" stroke-width="0.35" stroke-dasharray="1,0.7"/>')
    o.append(f'<line x1="{x0 - 1}" y1="{base}" x2="{x0 + 8*(bw+gap):.2f}" y2="{base}" stroke="{INK}" stroke-width="0.3"/>')
    text(o, x0 + 1.5 * (bw + gap), base + 3.3, 'souchong', 2.3, 'middle', fill=SOFT, italic=True)
    text(o, x0 + 5.5 * (bw + gap), base + 3.3, 'pekoe', 2.3, 'middle', fill=SOFT, italic=True)
    text(o, x0 + 8 * (bw + gap) + 1, base - 1 * sc + 0.8, '← 1s: what it could', 2.3, 'start', fill=RED)
    text(o, x0 + 8 * (bw + gap) + 3.6, base - 1 * sc + 3.8, 'be made for', 2.3, 'start', fill=RED)
    text(o, x0 + 8 * (bw + gap) + 1, 8, 'Price a pound,', 2.4, 'start', fill=INK)
    text(o, x0 + 8 * (bw + gap) + 1, 11.2, 'London, 10 Jan', 2.4, 'start', fill=INK)
    text(o, x0 + 8 * (bw + gap) + 1, 14.4, '1839, all 8 lots', 2.4, 'start', fill=INK)

elif which == 'tagore':
    y = 17.0; xa, xb, xc = 8.0, 56.0, 88.0
    o.append(f'<rect x="{xb:.2f}" y="{y - 2.2}" width="{xc - xb:.2f}" height="4.4" fill="{PINK}"/>')
    o.append(f'<line x1="{xa}" y1="{y}" x2="{xc}" y2="{y}" stroke="{INK}" stroke-width="0.5"/>')
    bx = (xa + xb) / 2
    o.append(f'<rect x="{bx - 1.6:.2f}" y="{y - 2}" width="3.2" height="4" fill="#fff"/>')
    for d in (-1.2, 1.2):
        o.append(f'<line x1="{bx + d - 0.8:.2f}" y1="{y + 2:.2f}" x2="{bx + d + 0.8:.2f}" y2="{y - 2:.2f}" stroke="{INK}" stroke-width="0.4"/>')
    for xx, lab, sub, col, anc in [(xa, '1941', 'Tagore dies', INK, 'start'), (xb, 'END OF 1991', 'fifty years up', INK, 'middle'), (xc, 'END OF 2001', 'sixty years up', RED, 'end')]:
        o.append(f'<circle cx="{xx:.2f}" cy="{y}" r="1.3" fill="{col}"/>')
        text(o, xx, y - 4.2, lab, 2.8, anc, fam='Oswald', weight=600, fill=col)
        text(o, xx, y + 5.8, sub, 2.6, anc, italic=True, fill=SOFT)
    text(o, (xa + xb) / 2, y - 4.2, '+50 years', 2.6, 'middle', fill=SOFT)
    text(o, xb - 1, y + 12.4, '28 December 1991: with three days to go, an ordinance', 2.5, 'middle', fill=RED)
    text(o, xb - 1, y + 16.0, 'adds ten years, for every author. Not to scale.', 2.5, 'middle', fill=RED)

finish(o, sys.argv[1], 'p03_' + which)
