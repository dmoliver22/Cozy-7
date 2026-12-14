"""A hurling pitch to the GAA playing rules: 130–145 m by 80–90 m, drawn at 140 by 85, with the goal in elevation.
Default 100.7 x 55 mm; env SIZE=WxH.  python3 -I hurling_pitch.py out.svg"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
W, H, o = start('100.7x55')
t = lambda *a, **k: text(o, *a, **k)
L, Wd = 140.0, 85.0
PX, PY, PW = 5.0, 9.5, 58.0
S = PW / L; PH = Wd * S                              # mm per metre; pitch height
o.append(f'<rect x="{PX}" y="{PY}" width="{PW}" height="{PH:.2f}" fill="{SAND}" stroke="{INK}" stroke-width="0.45"/>')
def X(mfrom_left): return PX + mfrom_left * S
def Y(mfrom_top): return PY + mfrom_top * S
mid = Y(Wd / 2)
for d in (13, 20, 45, 65):
    for x in (X(d), X(L - d)):
        o.append(f'<line x1="{x:.2f}" y1="{PY}" x2="{x:.2f}" y2="{PY+PH:.2f}" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<line x1="{X(L/2):.2f}" y1="{PY}" x2="{X(L/2):.2f}" y2="{PY+PH:.2f}" stroke="{INK}" stroke-width="0.3" stroke-dasharray="1 0.8"/>')
for end in (0, 1):
    sx = 1 if end == 0 else -1
    x0 = X(0) if end == 0 else X(L)
    # large rectangle 19 x 13 m, small rectangle 4.5 x 14 m
    for depth, width in ((19, 13), (4.5, 14)):
        xa = min(x0, x0 + sx * depth * S)
        o.append(f'<rect x="{xa:.2f}" y="{mid - width*S/2:.2f}" width="{depth*S:.2f}" height="{width*S:.2f}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
    # the arc: 13 m radius from the middle of the 20 m line, drawn outside it
    cx = x0 + sx * 20 * S; r = 13 * S
    o.append(f'<path d="M{cx:.2f},{mid - r:.2f} A{r:.2f},{r:.2f} 0 0 {1 if end==0 else 0} {cx:.2f},{mid + r:.2f}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
    # the goal: posts 6.5 m apart with a shallow net drawn behind the end line
    gx = x0 - sx * 1.2
    o.append(f'<rect x="{min(x0, gx):.2f}" y="{mid - 3.25*S:.2f}" width="1.2" height="{6.5*S:.2f}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
    for yy in (mid - 3.25 * S, mid + 3.25 * S):
        o.append(f'<circle cx="{x0:.2f}" cy="{yy:.2f}" r="0.45" fill="{INK}"/>')
# the line distances, in red, along the bottom of the left half
for d, lab in ((13, '13'), (20, '20'), (45, '45'), (65, '65')):
    t(X(d), PY + PH - 1.0, lab, 1.7, 'middle', 'Oswald', 500, RED)
t(X(L / 2) + 1.2, PY + PH - 1.0, 'metres from each end line', 1.6, 'start', italic=True, fill=SOFT)
# the length and width
o.append(f'<path d="M{PX},{PY-2.2:.2f} H{PX+PW} M{PX},{PY-3.0:.2f} v1.6 M{PX+PW},{PY-3.0:.2f} v1.6" fill="none" stroke="{RED}" stroke-width="0.3"/>')
t(PX + PW / 2, PY - 3.2, '130 TO 145 METRES LONG', 2.0, 'middle', 'Oswald', 500, RED, ls=0.5)
xw = PX + PW + 2.4
o.append(f'<path d="M{xw:.2f},{PY} V{PY+PH:.2f} M{xw-0.8:.2f},{PY} h1.6 M{xw-0.8:.2f},{PY+PH:.2f} h1.6" fill="none" stroke="{RED}" stroke-width="0.3"/>')
t(xw + 1.2, mid, '80 TO 90 M WIDE', 2.0, 'middle', 'Oswald', 500, RED, ls=0.5, rotate=-90)
# labels inside the pitch
t(X(L / 2), Y(12), 'LARGE RECTANGLE 19 × 13 M · SMALL RECTANGLE 14 × 4.5 M', 1.7, 'middle', 'Oswald', 500, INK, ls=0.3)
o.append(f'<line x1="{X(L/2)-14:.2f}" y1="{Y(13.2):.2f}" x2="{X(17):.2f}" y2="{mid - 6.5*S - 0.4:.2f}" stroke="{INK}" stroke-width="0.2"/>')
t(X(L / 2), Y(Wd - 9), 'THE ARC: 13 M FROM THE MIDDLE OF THE 20 M LINE', 1.7, 'middle', 'Oswald', 500, INK, ls=0.3)
o.append(f'<line x1="{X(L/2)-12:.2f}" y1="{Y(Wd-10.3):.2f}" x2="{X(31.5):.2f}" y2="{mid + 6*S:.2f}" stroke="{INK}" stroke-width="0.2"/>')
t(X(L / 2) + 1.2, mid - 1.0, 'halfway', 1.6, 'start', italic=True, fill=SOFT)
# the goal in elevation, right
GX0, GX1, GB = 73.5, 94.0, 37.0
s2 = (GX1 - GX0) / 6.5                             # mm per metre in the elevation
bar = GB - 2.5 * s2; topy = GB - 7 * s2
t((GX0 + GX1) / 2, 8.6, 'THE GOAL', 2.4, 'middle', 'Oswald', 500, INK, ls=0.8)
o.append(f'<path d="M{GX0},{GB} V{topy:.2f} M{GX1},{GB} V{topy:.2f} M{GX0},{bar:.2f} H{GX1}" fill="none" stroke="{INK}" stroke-width="0.7"/>')
# net, lightly
for k in range(1, 8):
    x = GX0 + (GX1 - GX0) * k / 8
    o.append(f'<line x1="{x:.2f}" y1="{bar:.2f}" x2="{x:.2f}" y2="{GB}" stroke="{PALE}" stroke-width="0.2"/>')
for k in range(1, 4):
    y = bar + (GB - bar) * k / 4
    o.append(f'<line x1="{GX0}" y1="{y:.2f}" x2="{GX1}" y2="{y:.2f}" stroke="{PALE}" stroke-width="0.2"/>')
o.append(f'<line x1="{GX0-3}" y1="{GB}" x2="{GX1+3}" y2="{GB}" stroke="{INK}" stroke-width="0.3"/>')
# a player of 1.8 m with a hurley, for scale, standing in the goal
px = GX0 + 3.6; ph = 1.8 * s2
o.append(f'<circle cx="{px:.2f}" cy="{GB-ph+0.7:.2f}" r="0.7" fill="none" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<path d="M{px:.2f},{GB-ph+1.4:.2f} v{ph*0.42:.2f} M{px:.2f},{GB-ph*0.58:.2f} l-1.0,{ph*0.58:.2f} M{px:.2f},{GB-ph*0.58:.2f} l1.0,{ph*0.58:.2f} M{px:.2f},{GB-ph+2.2:.2f} l1.6,0.9 l1.2,-1.4" fill="none" stroke="{INK}" stroke-width="0.3"/>')
t((GX0 + GX1) / 2, bar - 1.4, 'OVER THE BAR: ONE POINT', 1.6, 'middle', 'Oswald', 500, RED, ls=0.2)
t((GX0 + GX1) / 2 + 2.0, GB - 1.4, 'UNDER IT: A GOAL, THREE', 1.6, 'middle', 'Oswald', 500, RED, ls=0.2)
# dimensions of the goal
o.append(f'<path d="M{GX0},{topy-2.0:.2f} H{GX1} M{GX0},{topy-2.6:.2f} v1.2 M{GX1},{topy-2.6:.2f} v1.2" fill="none" stroke="{INK}" stroke-width="0.25"/>')
t((GX0 + GX1) / 2, topy - 2.8, '6.5 m between the posts', 1.7, 'middle', italic=True, fill=SOFT)
o.append(f'<path d="M{GX1+2.2:.2f},{GB} V{topy:.2f} M{GX1+1.6:.2f},{GB} h1.2 M{GX1+1.6:.2f},{topy:.2f} h1.2" fill="none" stroke="{INK}" stroke-width="0.25"/>')
t(GX1 + 3.6, (topy + GB) / 2, 'posts at least 7 m high', 1.6, 'middle', italic=True, fill=SOFT, rotate=-90)
o.append(f'<path d="M{GX0-2.2:.2f},{GB} V{bar:.2f} M{GX0-2.8:.2f},{GB} h1.2 M{GX0-2.8:.2f},{bar:.2f} h1.2" fill="none" stroke="{INK}" stroke-width="0.25"/>')
t(GX0 - 3.4, (bar + GB) / 2, 'bar 2.5 m', 1.6, 'middle', italic=True, fill=SOFT, rotate=-90)
# scale bar and the note
bx, by = PX, H - 4.0
for i in range(2):
    o.append(f'<rect x="{bx+i*20*S:.2f}" y="{by}" width="{20*S:.2f}" height="1.0" fill="{INK if i==0 else "#fff"}" stroke="{INK}" stroke-width="0.25"/>')
    t(bx + i * 20 * S, by - 1.1, str(i * 20), 1.7, 'middle', 'Oswald')
t(bx + 40 * S, by - 1.1, '40 metres', 1.7, 'middle', 'Oswald')
t(W - 4, H - 2.4, 'After the GAA Official Guide, Part 2, rules 1.2 to 1.5. The plan is drawn at 140 by 85 m.', 1.6, 'end', italic=True, fill=PALE)
finish(o, sys.argv[1], 'pitch')
