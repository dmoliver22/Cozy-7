"""Newgrange in section, east to west and to scale: the passage floor rises, the doorway is blind to the low sun, the roof-box is not.
The entrance half of the mound is shown; it continues westward. Default 101.33 x 52 mm; env SIZE=WxH.  python3 -I newgrange_section.py out.svg"""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
W, H, o = start('101.33x52')
t = lambda *a, **k: text(o, *a, **k)
GY = 40.0; S = 2.0                                   # ground line; mm per metre, both ways
XE = 84.0                                            # the entrance (east)
XBRK = 7.0                                           # where the drawing breaks the mound off
def surf(d):                                         # height of the mound d metres in from the entrance: a 3 m facade, then a dome
    return 3.0 + 9.0 * math.sin(math.pi / 2 * min(d, 40.0) / 40.0)
prof = [(XE - d * S, GY - surf(d) * S) for d in [i * 0.5 for i in range(0, int((XE - XBRK) / S * 2) + 1)]]
prof = [p for p in prof if p[0] >= XBRK]
brk = [(XBRK, prof[-1][1])]
zig = []
yb, ytop = GY, prof[-1][1]
n = 9
for i in range(n + 1):
    y = ytop + (yb - ytop) * i / n
    zig.append((XBRK + (1.2 if i % 2 else -0.4), y))
o.append(f'<path d="M{XE:.2f},{GY} L{P(prof)} L{P(zig)} Z" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
o.append(f'<line x1="{XBRK-1.5}" y1="{GY}" x2="{W-0.3}" y2="{GY}" stroke="{INK}" stroke-width="0.35"/>')
# the passage and chamber
XC = XE - 19 * S                                     # the chamber threshold, 19 m in
XB = XC - 6.5 * S                                    # the back of the chamber
FC = GY - 2 * S                                      # the chamber floor, about 2 m above the entrance floor
lintel_u, lintel_t = GY - 1.6 * S, GY - 2.1 * S      # the doorway lintel
sill, rb_top = GY - 2.45 * S, GY - 2.9 * S           # the roof-box slit (drawn a little taller than its 25 cm)
vault_top = FC - 6 * S
left = [(XB, FC)]
n = 9; apex_x = XB + 6.0
for i in range(1, n + 1):
    y = FC - (FC - vault_top) * i / n
    left += [(left[-1][0], y), (XB + (apex_x - XB) * (i / n) ** 1.3, y)]
roof_at_c = FC - 3.4 * S
right = []
m = 6
for i in range(1, m + 1):
    y = vault_top + (roof_at_c - vault_top) * i / m
    right += [(apex_x + (XC - apex_x) * ((i - 1) / m) ** 1.2, y), (apex_x + (XC - apex_x) * (i / m) ** 1.2, y)]
# the passage roof: capstones stepping down from the chamber to the first slab, which carries the roof-box
steps = []
k = 7
for i in range(k + 1):
    x = XC + (XE - 2.0 - XC) * i / k
    y = roof_at_c + (sill - roof_at_c) * i / k
    steps += [(x, y)] if i == 0 else [(x, steps[-1][1]), (x, y)]
interior = [(XE, GY), (XC, FC), (XB, FC)] + left[1:] + right + steps + [(XE, sill), (XE, rb_top)] if False else None
# build the outline: floor in, up the vault, back along the roof, through the roof-box, down the doorway
outline = [(XE, GY), (XC, FC), (XB, FC)] + left[1:] + right + [(XC, roof_at_c)] + steps[1:] + [(XE, sill), (XE, lintel_t), (XE - 2.0, lintel_t), (XE - 2.0, lintel_u), (XE, lintel_u)]
o.append(f'<path d="M{P(outline)} Z" fill="#fff" stroke="{INK}" stroke-width="0.4"/>')
o.append(f'<rect x="{XE-2.0:.2f}" y="{lintel_t:.2f}" width="2.0" height="{lintel_u-lintel_t:.2f}" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
# the roof-box: its slit between the first capstone and the carved lintel above it
o.append(f'<rect x="{XE-2.0:.2f}" y="{rb_top:.2f}" width="2.0" height="{sill-rb_top:.2f}" fill="#fff" stroke="{INK}" stroke-width="0.4"/>')
o.append(f'<rect x="{XE-2.6:.2f}" y="{rb_top-0.9:.2f}" width="2.9" height="0.9" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
for j in range(3):
    x0 = XE - 2.4 + j * 0.9
    o.append(f'<path d="M{x0:.2f},{rb_top-0.2:.2f} l0.4,-0.5 l0.4,0.5" fill="none" stroke="{INK}" stroke-width="0.2"/>')
# orthostats along the passage, lightly
for j in range(1, 17):
    x = XE - j * 2.2; fy = GY - (GY - FC) * (XE - x) / (XE - XC)
    o.append(f'<line x1="{x:.2f}" y1="{fy:.2f}" x2="{x:.2f}" y2="{fy-2.2:.2f}" stroke="{PALE}" stroke-width="0.35"/>')
# the entrance stone and its spirals
o.append(f'<rect x="{XE+0.8:.2f}" y="{GY-1.25*S:.2f}" width="{3.2*S*0.7:.2f}" height="{1.25*S:.2f}" rx="0.8" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
for cx in (XE + 1.9, XE + 3.4):
    o.append(f'<path d="M{cx:.2f},{GY-1.3:.2f} a0.5,0.5 0 1 1 0.5,0.5 a0.9,0.9 0 1 1 -1.0,-0.9" fill="none" stroke="{INK}" stroke-width="0.2"/>')
# the horizon hill to the east and the sun just up
o.append(f'<path d="M{XE+5.5:.2f},{GY} C{XE+9:.2f},{GY-2.0:.2f} {W-5:.2f},{GY-3.6:.2f} {W-0.3:.2f},{GY-4.4:.2f} V{GY} Z" fill="{SAND}" stroke="none"/>')
sun = (96.8, 34.2)
o.append(f'<circle cx="{sun[0]}" cy="{sun[1]}" r="2.2" fill="#fff" stroke="{RED}" stroke-width="0.4"/>')
o.append(f'<path d="M{XE+5.5:.2f},{GY} C{XE+9:.2f},{GY-2.0:.2f} {W-5:.2f},{GY-3.6:.2f} {W-0.3:.2f},{GY-4.4:.2f}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
# the beam: in through the slit, along the passage above the floor, to the back of the chamber
slot_c = (sill + rb_top) / 2
slope = (sun[1] - slot_c) / (sun[0] - XE)
def beam_y(x): return slot_c - slope * (x - XE)
x_end = XB + 0.8
o.append(f'<line x1="{sun[0]-2.2:.2f}" y1="{beam_y(sun[0]-2.2):.2f}" x2="{x_end:.2f}" y2="{beam_y(x_end):.2f}" stroke="{RED}" stroke-width="0.5" stroke-dasharray="1.2 0.7"/>')
o.append(f'<circle cx="{x_end:.2f}" cy="{beam_y(x_end):.2f}" r="0.6" fill="{RED}"/>')
# a ray at the same angle through the doorway meets the rising floor a few metres in
door_c = GY - 0.8 * S
def ray_y(x): return door_c - slope * (x - XE)
d = (GY - door_c) / ((GY - FC) / (XE - XC) - slope)
xr = XE - d
o.append(f'<line x1="{XE+8.5:.2f}" y1="{ray_y(XE+8.5):.2f}" x2="{xr:.2f}" y2="{ray_y(xr):.2f}" stroke="{PALE}" stroke-width="0.5" stroke-dasharray="0.5 0.7"/>')
o.append(f'<path d="M{xr-0.7:.2f},{ray_y(xr)-0.7:.2f} l1.4,1.4 M{xr-0.7:.2f},{ray_y(xr)+0.7:.2f} l1.4,-1.4" stroke="{SOFT}" stroke-width="0.4"/>')
# the passage dimension, below ground
o.append(f'<path d="M{XC:.2f},{GY+1.4:.2f} v1.2 M{XE:.2f},{GY+1.4:.2f} v1.2 M{XC:.2f},{GY+2.0:.2f} H{XE:.2f}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
# labels
t(sun[0] - 1.5, 26.6, 'SUNRISE', 2.1, 'middle', 'Oswald', 500, RED, ls=0.5)
t(sun[0] - 1.5, 29.2, 'MIDWINTER', 2.1, 'middle', 'Oswald', 500, RED, ls=0.5)
t(80.0, 18.0, 'THE ROOF-BOX', 2.1, 'middle', 'Oswald', 500, RED, ls=0.5)
t(80.0, 20.6, 'a slit above the door, 1 m wide and 25 cm high', 1.8, 'middle', italic=True, fill=SOFT)
o.append(f'<line x1="81.5" y1="21.6" x2="{XE-1.0:.2f}" y2="{rb_top-1.2:.2f}" stroke="{RED}" stroke-width="0.3"/>')
t(XE + 6.0, GY - 0.6, 'DOORWAY', 1.8, 'start', 'Oswald', 500, INK, ls=0.4)
t(57.0, GY + 5.0, 'PASSAGE: 19 M LONG, FLOOR RISING ABOUT 2 M', 1.9, 'middle', 'Oswald', 500, INK, ls=0.3)
t(XB - 2.0, 24.0, 'CHAMBER', 2.1, 'end', 'Oswald', 500, INK, ls=0.5)
t(XB - 2.0, 26.6, 'a corbelled vault 6 m', 1.9, 'end', italic=True, fill=SOFT)
t(XB - 2.0, 29.2, 'high, dark for all but', 1.9, 'end', italic=True, fill=SOFT)
t(XB - 2.0, 31.8, 'a few mornings a year', 1.9, 'end', italic=True, fill=SOFT)
t(XBRK + 3, 10.5, 'THE MOUND: ABOUT 85 M ACROSS AND 12 M HIGH, FACED WITH WHITE QUARTZ', 1.9, 'start', 'Oswald', 500, INK, ls=0.3)
t(XBRK + 3, 13.1, 'the drawing breaks it off here; it runs on another 50 m to the west', 1.8, 'start', italic=True, fill=SOFT)
t(92.0, 45.0, 'through the doorway,', 1.8, 'middle', italic=True, fill=SOFT)
t(92.0, 47.4, 'the light stops here', 1.8, 'middle', italic=True, fill=SOFT)
o.append(f'<line x1="{xr+0.6:.2f}" y1="{ray_y(xr)+0.8:.2f}" x2="87.0" y2="43.6" stroke="{SOFT}" stroke-width="0.25"/>')
bx, by = 9.0, H - 4.0
for i in range(2):
    o.append(f'<rect x="{bx+i*5*S:.2f}" y="{by}" width="{5*S:.2f}" height="1.0" fill="{INK if i==0 else "#fff"}" stroke="{INK}" stroke-width="0.25"/>')
    t(bx + i * 5 * S, by - 1.1, str(i * 5), 1.8, 'middle', 'Oswald')
t(bx + 10 * S, by - 1.1, '10 metres', 1.8, 'middle', 'Oswald')
t(W - 4, H - 2.4, 'East–west section to scale, after O’Kelly (1982). Drawn for this issue.', 1.7, 'end', italic=True, fill=PALE)
finish(o, sys.argv[1], 'newgrange')
