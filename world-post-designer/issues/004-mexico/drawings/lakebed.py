"""Page 5: what the old lake bed does, in three panels down a tall column. Not to scale.
1. The Angel of Independence: nine steps in 1910, fourteen added as the street sank (en.wikipedia, read directly; NASA PIA26709).
2. Why the ground goes down: water pumped from the sand and gravel, the clay above draining and settling, not springing back
   (Chaussard et al. 2021, "almost fully irreversible"); nearly 40 cm a year in the east of the city, 2014-2020 (Cigna & Tapete 2021).
3. 1985: about 60% of the buildings that collapsed or were badly damaged had 6 to 15 storeys; the 44-storey Torre Latinoamericana,
   on 200 piles about 35 m down, came through almost undamaged (NOAA NCEI image records, event 13).
python3 lakebed.py out.svg   (SIZE=101.33x421 by default, millimetres)"""
import sys
from common import INK, RED, SOFT, PALE, SAND, CRUMB, start, text, P, finish

W, H, o = start('101.33x421')
LAB = 'Oswald'
CLAY = '#e6dcc6'; GRAVEL = '#d3cbbb'

def title(y, s, n):
    o.append(f'<rect x="0.3" y="{y:.2f}" width="{W-0.6:.2f}" height="9" fill="{INK}"/>')
    text(o, 4, y + 6.3, n, 3.6, fam=LAB, weight=600, fill=RED)
    text(o, 10, y + 6.3, s, 3.4, fam=LAB, weight=600, ls=0.25, fill='#fff')
def lines(x, y, rows, size=2.75, lead=3.5, **kw):
    for i, r in enumerate(rows):
        text(o, x, y + i * lead, r, size, **kw)

# ---------------------------------------------------------------- 1. the Angel
title(0.3, 'THE ANGEL AND THE STREET', '1')
cx = 40.0
base_y = 104.0                  # the monument's base: it does not move
step_h, step_w = 1.45, 1.6      # each step drawn
s1910 = base_y + 9 * step_h      # street in 1910
snow = s1910 + 14 * step_h       # street now
# pedestal and column
ped_w, ped_top = 34.0, base_y - 24.0
o.append(f'<rect x="{cx - ped_w/2:.2f}" y="{ped_top:.2f}" width="{ped_w:.2f}" height="{base_y - ped_top:.2f}" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
o.append(f'<rect x="{cx - ped_w/2 + 3:.2f}" y="{ped_top - 4:.2f}" width="{ped_w - 6:.2f}" height="4" fill="{SAND}" stroke="{INK}" stroke-width="0.35"/>')
col_w, col_top = 7.0, 27.0
o.append(f'<rect x="{cx - col_w/2:.2f}" y="{col_top:.2f}" width="{col_w:.2f}" height="{ped_top - 4 - col_top:.2f}" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
for k in range(1, 9):           # drums of the column
    yy = col_top + k * (ped_top - 4 - col_top) / 9
    o.append(f'<line x1="{cx - col_w/2:.2f}" y1="{yy:.2f}" x2="{cx + col_w/2:.2f}" y2="{yy:.2f}" stroke="{PALE}" stroke-width="0.25"/>')
o.append(f'<rect x="{cx - 5.5:.2f}" y="{col_top - 3:.2f}" width="11" height="3" fill="{SAND}" stroke="{INK}" stroke-width="0.35"/>')
# the Victory: a small gold-less figure with spread wings, in ink
vy = col_top - 3
o.append(f'<path d="M{cx - 0.4:.2f},{vy - 6.2:.2f} C{cx - 2.5:.2f},{vy - 8:.2f} {cx - 4.5:.2f},{vy - 11:.2f} {cx - 4.2:.2f},{vy - 14:.2f} C{cx - 3.2:.2f},{vy - 11.5:.2f} {cx - 1.8:.2f},{vy - 9.5:.2f} {cx - 0.2:.2f},{vy - 8.2:.2f} Z" fill="{INK}"/>')
o.append(f'<path d="M{cx + 0.4:.2f},{vy - 6.2:.2f} C{cx + 2.5:.2f},{vy - 8:.2f} {cx + 4.5:.2f},{vy - 11:.2f} {cx + 4.2:.2f},{vy - 14:.2f} C{cx + 3.2:.2f},{vy - 11.5:.2f} {cx + 1.8:.2f},{vy - 9.5:.2f} {cx + 0.2:.2f},{vy - 8.2:.2f} Z" fill="{INK}"/>')
o.append(f'<path d="M{cx - 1.5:.2f},{vy:.2f} L{cx - 0.7:.2f},{vy - 7.2:.2f} L{cx + 0.7:.2f},{vy - 7.2:.2f} L{cx + 1.5:.2f},{vy:.2f} Z" fill="{INK}"/>')
o.append(f'<circle cx="{cx:.2f}" cy="{vy - 8.2:.2f}" r="0.85" fill="{INK}"/>')
o.append(f'<line x1="{cx + 0.6:.2f}" y1="{vy - 7.0:.2f}" x2="{cx + 1.6:.2f}" y2="{vy - 11.6:.2f}" stroke="{INK}" stroke-width="0.4"/>')
o.append(f'<circle cx="{cx + 1.75:.2f}" cy="{vy - 12.4:.2f}" r="0.8" fill="none" stroke="{INK}" stroke-width="0.35"/>')
# the steps: nine of 1910 in sand, fourteen added in red
for i in range(23):
    y0 = base_y + i * step_h
    half = ped_w / 2 + 1.5 + i * step_w * 0.5
    fill, st = (SAND, INK) if i < 9 else ('#f2d7d3', RED)
    o.append(f'<rect x="{cx - half:.2f}" y="{y0:.2f}" width="{2 * half:.2f}" height="{step_h:.2f}" fill="{fill}" stroke="{st}" stroke-width="0.22"/>')
# street levels
o.append(f'<line x1="3" y1="{s1910:.2f}" x2="{W - 3:.2f}" y2="{s1910:.2f}" stroke="{SOFT}" stroke-width="0.3" stroke-dasharray="1.2 0.9"/>')
o.append(f'<rect x="0.3" y="{snow:.2f}" width="{W - 0.6:.2f}" height="5" fill="{PALE}"/>')
o.append(f'<line x1="0.3" y1="{snow:.2f}" x2="{W - 0.3:.2f}" y2="{snow:.2f}" stroke="{INK}" stroke-width="0.4"/>')
text(o, W - 3, s1910 - 1.0, 'the street in 1910', 2.6, anchor='end', fill=SOFT, italic=True)
text(o, W - 3, snow + 3.6, 'the street now', 2.6, anchor='end', italic=True)
# labels
lines(61, 36, ['The Angel of', 'Independence,', 'unveiled on', '16 September 1910.', 'The monument has', 'hardly moved.', 'The street has.'], 2.75)
lines(61, 84, ['In 1910 nine steps', 'led up to its base.'], 2.75)
lines(61, 95, ['Fourteen more', 'have been added', 'as the street', 'sank around it.'], 2.75, fill=RED)

# ---------------------------------------------------------------- 2. the clay
p2 = 146.0
title(p2, 'WHY THE GROUND GOES DOWN', '2')
g0 = p2 + 30.0                   # ground today
clay_b = g0 + 50.0               # bottom of the clay
grav_b = clay_b + 26.0           # bottom of the sand and gravel
o.append(f'<rect x="0.3" y="{g0:.2f}" width="{W - 0.6:.2f}" height="{clay_b - g0:.2f}" fill="{CLAY}"/>')
o.append(f'<rect x="0.3" y="{clay_b:.2f}" width="{W - 0.6:.2f}" height="{grav_b - clay_b:.2f}" fill="{GRAVEL}"/>')
import random
random.seed(4)
for _ in range(150):             # gravel
    gx, gyy = random.uniform(2, W - 2), random.uniform(clay_b + 1.2, grav_b - 1.2)
    o.append(f'<circle cx="{gx:.2f}" cy="{gyy:.2f}" r="{random.uniform(0.25, 0.6):.2f}" fill="none" stroke="{SOFT}" stroke-width="0.18"/>')
for k in range(9):               # the clay's layering
    yy = g0 + 5 + k * 5
    o.append(f'<path d="M2,{yy:.2f} q12,-1.2 24,0 t24,0 t24,0 t24,0" fill="none" stroke="#c9bc9f" stroke-width="0.25"/>')
o.append(f'<line x1="0.3" y1="{g0:.2f}" x2="{W - 0.3:.2f}" y2="{g0:.2f}" stroke="{INK}" stroke-width="0.4"/>')
o.append(f'<line x1="0.3" y1="{clay_b:.2f}" x2="{W - 0.3:.2f}" y2="{clay_b:.2f}" stroke="{SOFT}" stroke-width="0.3"/>')
o.append(f'<line x1="0.3" y1="{grav_b:.2f}" x2="{W - 0.3:.2f}" y2="{grav_b:.2f}" stroke="{SOFT}" stroke-width="0.3"/>')
# the old ground level and the houses that went down with it
o.append(f'<line x1="3" y1="{g0 - 6:.2f}" x2="64" y2="{g0 - 6:.2f}" stroke="{SOFT}" stroke-width="0.3" stroke-dasharray="1.2 0.9"/>')
lines(3, g0 - 11.0, ['the ground,', 'years ago'], 2.6, lead=3.2, fill=SOFT, italic=True)
for hx, hw, hh in ((22, 11, 9), (36, 9, 12), (48, 13, 8)):
    o.append(f'<rect x="{hx}" y="{g0 - hh:.2f}" width="{hw}" height="{hh}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
    o.append(f'<polygon points="{P([(hx - 0.8, g0 - hh), (hx + hw / 2, g0 - hh - 3.2), (hx + hw + 0.8, g0 - hh)])}" fill="{SAND}" stroke="{INK}" stroke-width="0.35"/>')
    for wx in range(int(hx) + 2, int(hx + hw) - 2, 4):
        o.append(f'<rect x="{wx}" y="{g0 - hh + 2.5:.2f}" width="1.8" height="2" fill="{PALE}"/>')
# the well
wx = 80.0
o.append(f'<rect x="{wx - 0.9:.2f}" y="{g0 - 7:.2f}" width="1.8" height="{grav_b - 3 - (g0 - 7):.2f}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
o.append(f'<rect x="{wx - 4:.2f}" y="{g0 - 11:.2f}" width="8" height="4.5" fill="{SAND}" stroke="{INK}" stroke-width="0.35"/>')
o.append(f'<path d="M{wx + 4:.2f},{g0 - 9:.2f} h6 v4" fill="none" stroke="{INK}" stroke-width="0.6"/>')
o.append(f'<path d="M{wx + 10:.2f},{g0 - 4.2:.2f} l-1,-1.6 h2 Z" fill="{INK}"/>')
text(o, wx, g0 - 13.5, 'a well', 2.6, anchor='middle', italic=True)
for yy in (clay_b + 8, clay_b + 17):          # water drawn into the well
    o.append(f'<path d="M{wx - 14:.2f},{yy:.2f} H{wx - 2.4:.2f}" stroke="{RED}" stroke-width="0.4"/>')
    o.append(f'<path d="M{wx - 2.2:.2f},{yy:.2f} l-1.6,-0.9 v1.8 Z" fill="{RED}"/>')
# water seeping down out of the clay
for sx in (12, 30, 48, 64):
    for k in range(3):
        yy = g0 + 12 + k * 11
        o.append(f'<path d="M{sx},{yy:.2f} v5" stroke="{RED}" stroke-width="0.35"/>')
        o.append(f'<path d="M{sx},{yy + 5.8:.2f} l-0.8,-1.4 h1.6 Z" fill="{RED}"/>')
# labels in the layers
o.append(f'<rect x="3" y="{g0 + 2.5:.2f}" width="40" height="9.2" fill="{CLAY}"/>')
lines(4, g0 + 6, ['LAKE CLAY', 'soft, and soaked like a sponge'], 2.6, lead=3.4, fam='Newsreader')
o.append(f'<rect x="3" y="{clay_b + 2.5:.2f}" width="34" height="9.4" fill="{GRAVEL}"/>')
lines(4, clay_b + 6, ['SAND AND GRAVEL', 'holding water'], 2.6, lead=3.4)
lines(4, grav_b + 7, ['Pumping water out of the sand and gravel', 'lets water seep down out of the clay above,',
                      'and the clay settles. Unlike a sponge, it does', 'not swell again: the height the ground loses',
                      'is lost for good.'], 2.75)
o.append(f'<rect x="3" y="{grav_b + 25:.2f}" width="{W - 6:.2f}" height="15" fill="{SAND}" stroke="{RED}" stroke-width="0.35"/>')
text(o, 6, grav_b + 33.7, 'NEARLY 40 cm', 5.2, fam=LAB, weight=600, fill=RED)
lines(42, grav_b + 30.6, ['a year in the east of the city,', 'measured by radar satellites,', '2014 to 2020'], 2.6, lead=3.2)

# ---------------------------------------------------------------- 3. 1985
p3 = 298.0
title(p3, 'WHY 1985 HIT THE MIDDLE-SIZED BUILDINGS', '3')
g3 = p3 + 64.0                   # ground
firm = g3 + 20.0                 # firm layer
o.append(f'<rect x="0.3" y="{g3:.2f}" width="{W - 0.6:.2f}" height="{firm - g3:.2f}" fill="{CLAY}"/>')
o.append(f'<rect x="0.3" y="{firm:.2f}" width="{W - 0.6:.2f}" height="8" fill="{GRAVEL}"/>')
for k in range(4):               # the shaking in the clay
    yy = g3 + 4 + k * 5
    o.append(f'<path d="M2,{yy:.2f} q4,-1.6 8,0 t8,0 t8,0 t8,0 t8,0 t8,0 t8,0 t8,0 t8,0 t8,0 t8,0 t8,0" fill="none" stroke="{SOFT}" stroke-width="0.25"/>')
o.append(f'<line x1="0.3" y1="{g3:.2f}" x2="{W - 0.3:.2f}" y2="{g3:.2f}" stroke="{INK}" stroke-width="0.4"/>')
o.append(f'<line x1="0.3" y1="{firm:.2f}" x2="{W - 0.3:.2f}" y2="{firm:.2f}" stroke="{SOFT}" stroke-width="0.3"/>')
text(o, W - 3, firm + 5.6, 'firm ground', 2.6, anchor='end', italic=True)
def block(x, w, floors, fh, fill, stroke, lean=0.0):
    top = g3 - floors * fh
    pts = [(x, g3), (x + lean, top), (x + w + lean, top), (x + w, g3)]
    o.append(f'<polygon points="{P(pts)}" fill="{fill}" stroke="{stroke}" stroke-width="0.4"/>')
    for k in range(1, floors):
        yy = g3 - k * fh; f = k / floors
        o.append(f'<line x1="{x + lean * f:.2f}" y1="{yy:.2f}" x2="{x + w + lean * f:.2f}" y2="{yy:.2f}" stroke="{PALE}" stroke-width="0.2"/>')
    return top
# low and old
block(5, 13, 3, 3.2, '#fff', INK)
lines(3, g3 - 14.5, ['low and old:'], 2.5, fill=SOFT, italic=True)
lines(3, g3 - 11.6, ['mostly stood'], 2.5, fill=SOFT, italic=True)
# middle-sized: swaying
top = block(30, 13, 10, 2.6, '#f2d7d3', RED, lean=2.6)
for d in (-1, 1):
    o.append(f'<path d="M{30 + 6.5 + d * 10:.2f},{top + 4:.2f} q{d * 2.4},6 0,12" fill="none" stroke="{RED}" stroke-width="0.3"/>')
lines(23, top - 10.5, ['6 to 15 storeys:', 'they swayed in time', 'with the ground'], 2.5, lead=3.0, fill=RED)
# the tower on its piles
tx, tw = 64, 11
top = block(tx, tw, 44, 1.2, '#fff', INK)
for k in range(5):
    px = tx + 1 + k * (tw - 2) / 4
    o.append(f'<line x1="{px:.2f}" y1="{g3:.2f}" x2="{px:.2f}" y2="{firm + 1.5:.2f}" stroke="{INK}" stroke-width="0.35"/>')
lines(79, top + 4, ['44 storeys,', 'on 200 piles', 'about 35 m', 'down to firm', 'ground:', 'almost', 'undamaged'], 2.5, lead=3.0)
lines(4, firm + 14, ['Of the buildings that collapsed or were badly', 'damaged, about 60 per cent had between six and',
                     'fifteen storeys. The tower is the Torre', 'Latinoamericana; it had come through an', 'earthquake in 1957 too.'], 2.75)

finish(o, sys.argv[1], 'lakebed')
