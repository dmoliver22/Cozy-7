"""Page 5: Galileo's Jupiter logbook, 7-15 January 1610.
The diagrams are Galileo's own, cut from Sidereus Nuncius (Venice, 1610; Smithsonian Libraries copy, not in copyright), figs 1-7,
cleaned to ink on transparent, and each lined up on Jupiter so the moons are seen to swing from side to side (the spacing within
each figure is Galileo's). Words: Edward Stafford Carlos's translation, The Sidereal Messenger (London, 1880), pp. 45-50 (PD).
Run: python3 p05_jupiter.py out.svg src/p05   (the folder holds row_j07.png ... row_j15.png, 1500 x 140 px, Jupiter at x 700, y 70)"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, start, text, P, finish

W, H, o = start('101.33x150')
o[1] = f'<rect width="{W}" height="{H}" fill="{SAND}"/>'
ROWS = os.path.abspath(sys.argv[2])

def wrap(s, n):
    out, cur = [], ''
    for w in s.split(' '):
        if cur and len(cur) + 1 + len(w) > n: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    return out + [cur]

# ---- title
text(o, 3, 7.6, 'WHAT GALILEO SAW, NIGHT BY NIGHT', 3.4, 'start', 'Oswald', 600, RED, ls=0.35)
sub = ('Jupiter and its “little stars”, 7 to 15 January 1610, in the diagrams Galileo printed, each lined up on the planet. '
       'Ori. is east, Occ. west. His words, in Carlos’s translation of 1880.')
y = 11.9
for line in wrap(sub, 92):
    text(o, 3, y, line, 2.25, 'start', italic=True, fill=SOFT); y += 3.0
o.append(f'<line x1="2.4" y1="{y - 0.9:.2f}" x2="{W - 2.4}" y2="{y - 0.9:.2f}" stroke="{INK}" stroke-width="0.25"/>')

DX, DW = 18.0, 80.0                 # where each diagram row sits
DH = DW * 140 / 1500                 # its height
JX = DX + DW * 700 / 1500            # Jupiter's column
y += 3.2
text(o, JX, y, 'JUPITER', 2.1, 'middle', 'Oswald', 500, SOFT, ls=0.3)
o.append(f'<polygon points="{P([(JX - 0.9, y + 0.8), (JX + 0.9, y + 0.8), (JX, y + 2.1)])}" fill="{SOFT}"/>')
y += 2.0

def cloud(cx, cy, w):
    # a bank of cumulus with a flat base, outlined once round the whole shape
    base = cy + 1.9
    puffs = [(-0.40, 1.35), (-0.24, 1.95), (-0.05, 2.55), (0.15, 2.15), (0.32, 1.75), (0.44, 1.2)]
    shapes = [f'<rect x="{cx - 0.46 * w:.2f}" y="{base - 1.6:.2f}" width="{0.92 * w:.2f}" height="1.6" rx="0.8"']
    shapes += [f'<circle cx="{cx + dx * w:.2f}" cy="{base - r * 0.8:.2f}" r="{r:.2f}"' for dx, r in puffs]
    for sh in shapes: o.append(sh + f' fill="{GRAVEL}" stroke="{SOFT}" stroke-width="0.5"/>')
    for sh in shapes: o.append(sh + f' fill="{GRAVEL}"/>')

nights = [
    ('7 JAN.', 'j07', '“three little stars, small but very bright, were near the planet”'),
    ('8 JAN.', 'j08', '“led by some fatality, I turned again to look … three little stars all west of Jupiter”'),
    ('9 JAN.', None, '“I therefore waited for the next night with the most intense longing”'),
    ('10 JAN.', 'j10', '“two only … the third, as I thought, being hidden by the planet”'),
    ('11 JAN.', 'j11', '“there are three stars in the heavens moving about Jupiter, as Venus and Mercury round the Sun”'),
    ('12 JAN.', 'j12', '“A third satellite … nearly touched Jupiter on the east side”'),
    ('13 JAN.', 'j13', '“For the first time four satellites were in view”'),
    ('14 JAN.', None, '“The weather was cloudy.”'),
    ('15 JAN.', 'j15', '“They were very brilliant, and not at all twinkling”'),
]
for date, img, words in nights:
    band = DH if img else DH * 0.8
    mid = y + band / 2
    text(o, 3, mid + 1.05, date, 2.9, 'start', 'Oswald', 600, RED, ls=0.2)
    if img:
        o.append(f'<image href="file://{ROWS}/row_{img}.png" x="{DX:.2f}" y="{y:.2f}" width="{DW:.2f}" height="{DH:.2f}" preserveAspectRatio="none"/>')
    else:
        cloud(JX, mid, 30)
        text(o, JX + 16.5, mid + 1.7, 'clouds', 2.3, 'start', italic=True, fill=SOFT)
    y += band + 2.4
    for line in wrap(words, 76):
        text(o, DX, y, line, 2.3, 'start', italic=True); y += 2.85
    y += 1.6
    if date != '15 JAN.':
        o.append(f'<line x1="3" y1="{y - 1.25:.2f}" x2="{W - 3}" y2="{y - 1.25:.2f}" stroke="{PALE}" stroke-width="0.18" stroke-dasharray="0.6 0.8"/>')

print('content ends at', round(y, 1), 'of', H)
finish(o, sys.argv[1], 'p05_jupiter')
