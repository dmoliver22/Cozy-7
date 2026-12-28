"""Page 4: the road of the lava, Etna 1669, as a numbered diagram (not a map, not to scale).
Stations from the three witnesses of 1669-70: the English merchants (Phil. Trans. 4, 1669, pp. 1028-34), the Earl of Winchilsea's
letter and printed narrative (London, 1669; the list of towns on p. 37, read on the page image) and Borelli (1670, pp. 19, 24-26).
The flow ran along under Catania's walls into the sea in April and came over them at the end of April (merchants); the castle was
ringed by lava and its moats filled (De Roberto 1907). Run: python3 p04_flow.py out.svg"""
import sys, math, random
sys.path.insert(0, __import__('os').path.dirname(__file__))
from common import INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, start, text, P, finish

W, H, o = start('101.33x192')
o[1] = f'<rect width="{W}" height="{H}" fill="{SAND}"/>'

def wrap(s, n):
    out, cur = [], ''
    for w in s.split(' '):
        if cur and len(cur) + 1 + len(w) > n: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    return out + [cur]

def smooth(pts, steps=10):
    res = []
    for i in range(len(pts) - 1):
        p0 = pts[max(i - 1, 0)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(i + 2, len(pts) - 1)]
        for k in range(steps):
            t = k / steps
            res.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    return res + [pts[-1]]

LAVA = []
def lava(pts, lw=0.3):
    LAVA.append(pts)
def flush_lava():
    # outline first (twice the width, half of it is covered), then the fills over it: one clean outer edge where shapes overlap
    for pts in LAVA: o.append(f'<polygon points="{P(pts)}" fill="{RED}" stroke="{INK}" stroke-width="0.6"/>')
    for pts in LAVA: o.append(f'<polygon points="{P(pts)}" fill="{RED}"/>')
    LAVA.clear()

def clinker(cx, cy, rx, ry, n, seed):
    random.seed(seed)
    for _ in range(n):
        a = random.uniform(0, 2 * math.pi); d = math.sqrt(random.uniform(0, 1))
        px = cx + math.cos(a) * d * rx; py = cy + math.sin(a) * d * ry; r = random.uniform(0.3, 0.6)
        pts = [(px + r * math.cos(b) * random.uniform(0.7, 1.2), py + r * math.sin(b) * random.uniform(0.7, 1.2)) for b in [i * math.pi / 3 for i in range(6)]]
        o.append(f'<polygon points="{P(pts)}" fill="{INK}"/>')

def num(x, y, n):
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.05" fill="{INK}" stroke="#fff" stroke-width="0.45"/>')
    text(o, x, y + 0.95, str(n), 2.7, 'middle', 'Oswald', 600, '#fff')

# ---- title
text(o, 3, 7.6, 'THE ROAD OF THE LAVA', 3.4, 'start', 'Oswald', 600, RED, ls=0.35)
text(o, 3, 11.8, 'Etna, 11 March to 11 July 1669, from the witnesses. A diagram, not to scale', 2.25, 'start', italic=True, fill=SOFT)
o.append(f'<line x1="2.4" y1="14.2" x2="{W - 2.4}" y2="14.2" stroke="{INK}" stroke-width="0.25"/>')

# ---- the mountain
for (x, y, r) in [(21.0, 21.2, 1.5), (22.6, 18.8, 1.9), (25.2, 17.0, 2.0)]:
    o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{GRAVEL}" stroke="{SOFT}" stroke-width="0.2"/>')
mtn = [(2, 47), (6, 42), (11, 34), (16, 27), (19, 23.6), (21, 22.8), (23.4, 23.2), (27, 27.5), (33, 33.5), (40, 39.5), (49, 46)]
o.append(f'<polygon points="{P(mtn)}" fill="{CLAY}" stroke="{INK}" stroke-width="0.3"/>')
text(o, 26.6, 22.6, 'ETNA', 2.6, 'start', 'Oswald', 600, INK, ls=0.3)
text(o, 26.6, 25.4, 'the summit', 2.0, 'start', italic=True, fill=SOFT)
# the two new hills over the mouth (the Monti Rossi)
for cx in (15.6, 21.4):
    o.append(f'<polygon points="{P([(cx - 3.0, 46.2), (cx, 41.4), (cx + 3.0, 46.2)])}" fill="{GRAVEL}" stroke="{INK}" stroke-width="0.25"/>')
text(o, 18.5, 40.0, 'Monti Rossi', 2.0, 'middle', italic=True, fill=INK)
# Nicolosi, thrown down by the earthquake: tilted houses
for hx, rot in [(27.6, -14), (30.4, 9), (33.2, -6)]:
    o.append(f'<g transform="rotate({rot} {hx:.1f} 43.6)"><rect x="{hx - 1.0:.1f}" y="42.5" width="2.0" height="1.7" fill="#fff" stroke="{INK}" stroke-width="0.2"/>'
             f'<polygon points="{P([(hx - 1.3, 42.6), (hx, 41.5), (hx + 1.3, 42.6)])}" fill="{INK}"/></g>')
text(o, 35.4, 44.6, 'Nicolosi', 2.1, 'start', italic=True, fill=INK)

# ---- the city: houses, wall, convent, castle
CITY_T, CITY_B, CITY_L, CITY_R = 108.0, 160.0, 14.0, 48.6
o.append(f'<rect x="{CITY_L}" y="{CITY_T}" width="{CITY_R - CITY_L}" height="{CITY_B - CITY_T}" fill="{CRUMB}"/>')
for gy in range(112, 158, 5):
    for gx in range(19, 47, 5):
        if 21 <= gx <= 34 and gy <= 127: continue          # the spill and the convent
        if gx <= 31 and gy >= 150: continue                # the castle
        if 26 <= gx <= 44 and 139 <= gy <= 146: continue   # the name
        o.append(f'<rect x="{gx}" y="{gy}" width="3.0" height="2.8" fill="{GRAVEL}" stroke="{SOFT}" stroke-width="0.15"/>')
# the sea
SEA = 160.0
o.append(f'<rect x="2" y="{SEA}" width="47" height="{H - SEA - 2}" fill="#fff"/>')
for k, yy in enumerate([165, 170, 175, 180, 185]):
    for x0 in range(4 + (k % 2) * 4, 46, 8):
        o.append(f'<path d="M{x0},{yy} q1,-0.9 2,0 t2,0" fill="none" stroke="{PALE}" stroke-width="0.25"/>')
text(o, 46.5, 188.0, 'THE SEA', 2.1, 'end', 'Oswald', 500, SOFT, ls=0.3)

# ---- the lava: down the mountain, piled against the walls, along the west wall into the sea, and the spill over the wall
centre = [(18.5, 46.0), (16.6, 56), (20.6, 66), (17.8, 76), (20.8, 86), (19.0, 95), (19.6, 101)]
line = smooth(centre, 12)
def width(y): return 3.0 + (y - 46) / 55 * 6.0
L_, R_ = [], []
for i, (x, y) in enumerate(line):
    x2, y2 = line[min(i + 1, len(line) - 1)]; x1, y1 = line[max(i - 1, 0)]
    dx, dy = x2 - x1, y2 - y1; Ln = math.hypot(dx, dy) or 1; nx, ny = dy / Ln, -dx / Ln
    w = width(y) / 2
    L_.append((x + nx * w, y + ny * w)); R_.append((x - nx * w, y - ny * w))
# the band joins a pool lying against the top of the wall, which turns west and runs down outside the west wall
pool = [(L_[-1][0] + 1.2, 101.2), (33.5, 101.5), (35.0, 104.0), (34.0, CITY_T)]
west = [(CITY_L, CITY_T), (CITY_L - 0.2, 130), (CITY_L - 0.4, 150), (CITY_L + 1.0, 154.0), (CITY_L + 4.6, 155.6), (CITY_L + 5.2, SEA),
        (21.0, 164), (19.5, 171), (14.5, 176.5), (8.0, 177.0), (3.6, 172.5), (3.2, 165), (4.2, 150), (3.4, 130), (4.6, 112), (8.6, 103.5),
        (R_[-1][0] - 2.0, 101.6)]
lava(L_ + pool + west + R_[::-1])   # L_ is the right-hand edge going downhill, R_ the left
# the spill over the wall, at the end of April, to the convent
lava(smooth([(24.0, CITY_T + 1.0), (23.4, 113.0), (24.6, 116.4), (28.0, 117.2), (31.6, 116.0), (32.2, 112.0), (31.4, CITY_T + 1.0)], 6))
# the spill drawn again over the wall, where it comes over the top
lava([(24.8, CITY_T - 2.4), (24.0, CITY_T + 1.4), (31.6, CITY_T + 1.4), (30.6, CITY_T - 2.4)], 0.25)
flush_lava()
# crust on the flow
for (x, y) in line[::4]:
    clinker(x, y, width(y) / 2 - 1.0, 1.0, 2, int(x * 10 + y))
clinker(9.0, 130, 2.6, 18, 22, 5); clinker(24, 104, 7, 1.6, 10, 6); clinker(11.5, 170, 5.5, 3.5, 14, 7)
# the wall, drawn over the lava where it piles against it
o.append(f'<rect x="{CITY_L}" y="{CITY_T - 1.2}" width="{CITY_R - CITY_L}" height="2.4" fill="{PALE}" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<rect x="{CITY_L}" y="{CITY_T - 1.2}" width="2.4" height="{CITY_B - CITY_T + 1.2}" fill="{PALE}" stroke="{INK}" stroke-width="0.3"/>')
for cx in [16.5 + 3 * i for i in range(11)]:
    o.append(f'<rect x="{cx}" y="{CITY_T - 2.3}" width="1.3" height="1.1" fill="{PALE}" stroke="{INK}" stroke-width="0.18"/>')
# the Benedictine convent
o.append(f'<rect x="22.6" y="118.2" width="10.8" height="7.6" fill="#fff" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<rect x="24.4" y="119.8" width="7.2" height="4.4" fill="{GRAVEL}" stroke="{INK}" stroke-width="0.2"/>')
text(o, 28.0, 129.2, 'BENEDICTINE', 1.75, 'middle', 'Oswald', 500, INK, ls=0.2, halo=CRUMB)
text(o, 28.0, 131.5, 'CONVENT', 1.75, 'middle', 'Oswald', 500, INK, ls=0.2, halo=CRUMB)
# the castle, ringed by the lava at the shore
o.append(f'<rect x="17.2" y="151.6" width="5.2" height="5.2" fill="{PALE}" stroke="{INK}" stroke-width="0.3"/>')
for (tx, ty) in [(17.2, 151.6), (22.4, 151.6), (17.2, 156.8), (22.4, 156.8)]:
    o.append(f'<circle cx="{tx}" cy="{ty}" r="0.9" fill="{PALE}" stroke="{INK}" stroke-width="0.25"/>')
text(o, 24.6, 155.4, 'the castle', 2.0, 'start', italic=True, fill=INK, halo=CRUMB)
text(o, 37.5, 143.9, 'CATANIA', 2.9, 'middle', 'Oswald', 600, INK, ls=0.4, halo=CRUMB)
text(o, 46.6, 104.0, 'the walls', 2.0, 'end', italic=True, fill=INK)
# Malpasso, and Pappalardo's cut on the western side of the flow near it
text(o, 21.6, 58.0, 'Malpasso', 2.1, 'start', italic=True, fill=INK)
bx, by = 15.2, 61.0
o.append(f'<path d="M{bx},{by} C{bx - 3},{by + 0.6} {bx - 6},{by + 2.4} {bx - 8.6},{by + 5.0}" fill="none" stroke="{RED}" stroke-width="0.9"/>')
o.append(f'<polygon points="{P([(bx - 10.2, by + 6.6), (bx - 9.6, by + 3.6), (bx - 7.4, by + 5.6)])}" fill="{RED}"/>')
text(o, 2.6, 72.4, 'Pappalardo’s', 2.1, 'start', italic=True, fill=INK)
text(o, 2.6, 75.0, 'cut', 2.1, 'start', italic=True, fill=INK)
# the vineyard riding on the lava (4 April)
o.append(f'<ellipse cx="19.8" cy="70.2" rx="2.4" ry="1.4" fill="{CLAY}" stroke="{INK}" stroke-width="0.25"/>')
for vx in (18.4, 19.8, 21.2):
    o.append(f'<line x1="{vx}" y1="69.4" x2="{vx}" y2="71.0" stroke="{INK}" stroke-width="0.25" stroke-dasharray="0.3 0.35"/>')

# ---- numbered stations on the drawing
for (x, y, n) in [(23.4, 48.6, 1), (13.0, 56.4, 2), (24.6, 71.0, 3), (15.2, 85.0, 4), (9.0, 122.0, 5), (27.8, 113.0, 6),
                  (35.2, 122.0, 7), (30.2, 103.2, 8), (9.6, 173.0, 9)]:
    num(x, y, n)

# ---- the key
KX = 53.0
o.append(f'<line x1="{KX - 2.2}" y1="17" x2="{KX - 2.2}" y2="{H - 4}" stroke="{PALE}" stroke-width="0.25"/>')
stations = [
    ('11 MARCH', 'The mountain splits open above Nicolosi, and two new hills, the Monti Rossi, grow over the mouth.'),
    ('12 MARCH', 'The town of Malpasso is filled and buried within twenty hours.'),
    ('4 APRIL', 'The Jesuits’ vineyard is carried off on the lava, hill and all.'),
    ('5 APRIL', 'A short mile from the city, it creeps “a furlong a day”.'),
    ('APRIL', 'It runs on under the city walls and out into the sea.'),
    ('END OF APRIL', 'It piles up level with the walls and pours over in several places.'),
    ('4 MAY', 'Its fury ends against the great Benedictine convent.'),
    ('MID-MAY', 'Lava as high as the walls rings three quarters of the city.'),
    ('11 JULY', 'Turned by banks of rubble, it has built a headland a mile round in the sea. The eruption ends.'),
]
y = 21.0
for i, (date, s) in enumerate(stations, 1):
    num(KX + 1.4, y - 0.9, i)
    text(o, KX + 4.8, y, date, 2.5, 'start', 'Oswald', 600, RED, ls=0.25)
    for j, ln in enumerate(wrap(s, 37)):
        text(o, KX + 4.8, y + 3.2 + j * 2.95, ln, 2.4, 'start', fill=INK)
    y += 3.2 + 2.95 * (len(wrap(s, 37)) - 1) + 6.0
# towns lost, from Winchilsea's printed list of 1669 (p. 37), his spellings
y += 1.0
o.append(f'<line x1="{KX}" y1="{y - 3.4}" x2="{W - 2.4}" y2="{y - 3.4}" stroke="{INK}" stroke-width="0.25"/>')
text(o, KX, y, 'LOST, WITH ALL THEIR LANDS', 2.4, 'start', 'Oswald', 600, RED, ls=0.25)
text(o, KX, y + 3.0, 'From Winchilsea’s printed list, 1669', 2.1, 'start', italic=True, fill=SOFT)
names = ['La Guardia', 'Malpasso', 'Campo Rotundo', 'La Potielli', 'St. Antonino', 'St. Pietro', 'Mostorbianco', 'Montpileri',
         'La Annunciata', 'Falicchi', 'Placchi']
lines, cur = [], ''
for k, nm in enumerate(names):
    piece = nm.replace(' ', '\u00a0') + (' ·' if k < len(names) - 1 else '')
    if cur and len(cur) + 1 + len(piece) > 37: lines.append(cur); cur = piece
    else: cur = (cur + ' ' + piece).strip()
lines.append(cur)
for j, ln in enumerate(lines):
    text(o, KX, y + 6.4 + j * 2.95, ln, 2.4, 'start', italic=True, fill=INK)
yy = y + 6.4 + len(lines) * 2.95 + 1.4
for j, ln in enumerate(wrap('Nicolosi was “wholly Ruin’d” by the earthquake before the lava came.', 37)):
    text(o, KX, yy + j * 2.95, ln, 2.3, 'start', italic=True, fill=SOFT)
yy += 2 * 2.95 + 6.0
o.append(f'<line x1="{KX}" y1="{yy - 3.4}" x2="{W - 2.4}" y2="{yy - 3.4}" stroke="{INK}" stroke-width="0.25"/>')
text(o, KX, yy, 'THE WITNESSES', 2.4, 'start', 'Oswald', 600, RED, ls=0.25)
src = 'English merchants living in Sicily, 1669; the Earl of Winchilsea, 1669; G.\u00a0A.\u00a0Borelli of Messina, 1670.'
for j, ln in enumerate(wrap(src, 38)):
    text(o, KX, yy + 3.2 + j * 2.85, ln, 2.25, 'start', italic=True, fill=SOFT)
print('key ends at', round(yy + 3.2 + len(wrap(src, 38)) * 2.85, 1))

finish(o, sys.argv[1], 'p04_flow')
