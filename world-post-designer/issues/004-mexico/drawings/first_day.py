"""Page 2: how fast Parícutin grew, from the heights in USGS Bulletin 965-D (pp. 386-387, 389).
Left: the first week as a timetable. Right: the cone drawn to scale at four moments, nested, beside a church tower (75 ft = 23 m).
python3 -I first_day.py out.svg   (SIZE=312x60 by default, millimetres)"""
import sys
from common import INK, RED, SOFT, PALE, SAND, start, text, P, finish

W, H, o = start('312x60')
LAB = 'Oswald'
# timetable
text(o, 4, 7, 'HOW FAST IT GREW', 3.0, fam=LAB, weight=600, ls=0.3)
rows = [('Sat 20 Feb, 4 p.m.', 'the ground swells 2 to 2½ m', False),
        ('midnight', '6 m', False),
        ('Sun 21 Feb, 4 a.m.', '8 m', False),
        ('8 a.m.', '10 to 12 m (Pulido’s estimate)', True),
        ('10 a.m.', '25 m (an estimate)', False),
        ('1 p.m.', '30 m, 70 m across (an estimate)', True),
        ('that afternoon', 'about 50 m (an estimate)', True),
        ('Fri 26 Feb', '167 m, measured', True)]
y = 13.5
for when, what, drawn in rows:
    text(o, 4, y, when, 2.7, weight=600)
    text(o, 34, y, what, 2.7, fill=INK if drawn else SOFT)
    y += 5.6
text(o, 4, y + 0.4, 'The heights in black are drawn at right.', 2.4, italic=True, fill=SOFT)

# the cones, to scale, nested on one ground line
s = 0.21                       # millimetres per metre
cx, gy = 172, 52               # centre of the vent, ground line
o.append(f'<line x1="76" y1="{gy}" x2="{W-4}" y2="{gy}" stroke="{INK}" stroke-width="0.35"/>')
cones = [(167, 730, 90), (50, 160, 14), (30, 70, 8), (11, 35, 3)]   # height, base, crater (m); early bases from a 32-degree slope
for i, (h, b, c) in enumerate(cones):
    top, half, ch = gy - h * s, b * s / 2, c * s / 2
    pts = [(cx - half, gy), (cx - ch, top), (cx + ch, top), (cx + half, gy)]
    o.append(f'<polygon points="{P(pts)}" fill="{SAND if i == 0 else "none"}" stroke="{INK if i == 0 else RED}" stroke-width="{0.4 if i == 0 else 0.3}"/>')
# the big cone's label, left of its peak
pk = gy - 167 * s
o.append(f'<line x1="{cx - 10.5:.2f}" y1="{pk:.2f}" x2="{cx - 16:.2f}" y2="{pk:.2f}" stroke="{SOFT}" stroke-width="0.2"/>')
text(o, cx - 17, pk + 0.8, '167 m on 26 February', 2.7, anchor='end')
# the first day's cones, labelled inside the big one, to the right
for h, lab, ly in [(50, 'about 50 m, Sunday p.m.', gy - 10.6), (30, '30 m, 1 p.m. Sunday', gy - 6.4), (11, '10 to 12 m, 8 a.m. Sunday', gy - 2.2)]:
    ax = cx + 1.2; ay = gy - h * s
    o.append(f'<polyline points="{P([(ax, ay), (cx + 21, ly - 0.7), (cx + 22, ly - 0.7)])}" fill="none" stroke="{RED}" stroke-width="0.18"/>')
    text(o, cx + 22.5, ly, lab, 2.5, fill=RED)
# the church tower of San Juan, 23 m, for scale, outside the cone
tx = W - 18; th = 23 * s; tw = 5 * s
o.append(f'<rect x="{tx - tw/2:.2f}" y="{gy - th:.2f}" width="{tw:.2f}" height="{th:.2f}" fill="{INK}"/>')
o.append(f'<polygon points="{P([(tx - tw/2, gy - th), (tx, gy - th - 1.2), (tx + tw/2, gy - th)])}" fill="{INK}"/>')
text(o, tx, gy - th - 6.6, 'San Juan’s', 2.45, anchor='middle', fill=SOFT)
text(o, tx, gy - th - 3.4, 'church tower, 23 m', 2.45, anchor='middle', fill=SOFT)
# scale bar, top right
sb = 100 * s; sy = 9
o.append(f'<line x1="{W-4-sb:.2f}" y1="{sy}" x2="{W-4}" y2="{sy}" stroke="{INK}" stroke-width="0.35"/>')
for xx in (W - 4 - sb, W - 4):
    o.append(f'<line x1="{xx:.2f}" y1="{sy-1}" x2="{xx:.2f}" y2="{sy+1}" stroke="{INK}" stroke-width="0.35"/>')
text(o, W - 4 - sb / 2, sy + 3.8, '100 metres', 2.45, anchor='middle', fill=SOFT)
text(o, 76, gy + 5.6, 'The cone drawn to scale, from the side. On 26 February its base was 730 metres across.', 2.4, italic=True, fill=SOFT)
finish(o, sys.argv[1], 'first_day')
