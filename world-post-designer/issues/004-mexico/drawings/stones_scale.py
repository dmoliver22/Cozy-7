"""Page 4: the three great stones found under the Zócalo, drawn to one scale beside a person.
Sun Stone 3.58 m across (MNA catalogue), about 24 t; Coyolxauhqui 3.25 m at most, 3.04 m at least, about 8 t (Arqueología Mexicana);
Coatlicue about 2.5 m tall, 1.30 m wide (León y Gama 2.557 m, INAH width 130 cm). Sources: research_notes/verify-p4-p5.md.
The faces are simplified: the Sun Stone's rings, rays and centre, a plain disc for Coyolxauhqui, an outline for Coatlicue.
python3 stones_scale.py out.svg   (SIZE=101.33x54 by default, millimetres)"""
import sys, math
from common import INK, RED, SOFT, PALE, SAND, start, text, P, finish

W, H, o = start('101.33x54')
LAB = 'Oswald'
s = 8.5                        # millimetres per metre
gy = 40.0                      # ground line
o.append(f'<line x1="2.5" y1="{gy}" x2="{W-2.5:.2f}" y2="{gy}" stroke="{INK}" stroke-width="0.35"/>')

def labels(x, name, l2, l3):
    text(o, x, gy + 4.3, name, 2.5, anchor='middle', fam=LAB, weight=600, ls=0.2)
    text(o, x, gy + 7.4, l2, 2.3, anchor='middle')
    text(o, x, gy + 10.3, l3, 2.3, anchor='middle', fill=SOFT, italic=True)

# Coatlicue: an outline, 1.3 m wide and 2.5 m tall
cw, ch, cx = 1.3 * s, 2.5 * s, 12.5
shape = [(-0.42, 0), (-0.42, 0.05), (-0.35, 0.08), (-0.39, 0.45), (-0.5, 0.53), (-0.5, 0.66), (-0.40, 0.70), (-0.42, 0.86),
         (-0.38, 0.95), (-0.2, 1.0), (-0.03, 0.95), (0, 0.91), (0.03, 0.95), (0.2, 1.0), (0.38, 0.95), (0.42, 0.86),
         (0.40, 0.70), (0.5, 0.66), (0.5, 0.53), (0.39, 0.45), (0.35, 0.08), (0.42, 0.05), (0.42, 0)]
pt = lambda u, v: (cx + u * cw, gy - v * ch)
o.append(f'<polygon points="{P([pt(u, v) for u, v in shape])}" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
o.append(f'<line x1="{pt(-0.39, 0.45)[0]:.2f}" y1="{pt(0, 0.45)[1]:.2f}" x2="{pt(0.39, 0.45)[0]:.2f}" y2="{pt(0, 0.45)[1]:.2f}" stroke="{SOFT}" stroke-width="0.25"/>')
o.append(f'<path d="M{pt(-0.36, 0.74)[0]:.2f},{pt(0, 0.74)[1]:.2f} Q{cx:.2f},{pt(0, 0.56)[1]:.2f} {pt(0.36, 0.74)[0]:.2f},{pt(0, 0.74)[1]:.2f}" fill="none" stroke="{SOFT}" stroke-width="0.25"/>')
for k in range(-3, 4):                                  # the woven skirt
    u = k * 0.11
    o.append(f'<line x1="{pt(u - 0.06, 0.43)[0]:.2f}" y1="{pt(0, 0.43)[1]:.2f}" x2="{pt(u + 0.06, 0.12)[0]:.2f}" y2="{pt(0, 0.12)[1]:.2f}" stroke="{PALE}" stroke-width="0.25"/>')
labels(cx, 'COATLICUE', 'about 2.5 m tall', 'found August 1790')

# a person, 1.7 m
px, ph = 24.5, 1.7 * s
hr = 0.11 * s
o.append(f'<circle cx="{px}" cy="{gy - ph + hr:.2f}" r="{hr:.2f}" fill="{INK}"/>')
body = [(px - 1.6, gy - ph + 2 * hr + 0.4), (px + 1.6, gy - ph + 2 * hr + 0.4), (px + 1.7, gy - ph * 0.48), (px + 0.9, gy - ph * 0.48),
        (px + 0.8, gy), (px + 0.15, gy), (px, gy - ph * 0.40), (px - 0.15, gy), (px - 0.8, gy), (px - 0.9, gy - ph * 0.48), (px - 1.7, gy - ph * 0.48)]
o.append(f'<polygon points="{P(body)}" fill="{INK}"/>')
text(o, px, gy - ph - 1.2, '1.7 m', 2.2, anchor='middle', fill=SOFT)

# the Sun Stone, 3.58 m across
r = 3.58 * s / 2
sx, sy = 46.6, gy - r
o.append(f'<circle cx="{sx}" cy="{sy:.2f}" r="{r:.2f}" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
for f, w in ((0.86, 0.3), (0.62, 0.3), (0.50, 0.25), (0.30, 0.3)):
    o.append(f'<circle cx="{sx}" cy="{sy:.2f}" r="{r * f:.2f}" fill="none" stroke="{INK}" stroke-width="{w}"/>')
for k in range(8):                                      # the eight great rays
    a = math.radians(k * 45 - 90)
    tip = (sx + r * 0.86 * math.cos(a), sy + r * 0.86 * math.sin(a))
    b1 = (sx + r * 0.62 * math.cos(a - 0.2), sy + r * 0.62 * math.sin(a - 0.2))
    b2 = (sx + r * 0.62 * math.cos(a + 0.2), sy + r * 0.62 * math.sin(a + 0.2))
    o.append(f'<polygon points="{P([b1, tip, b2])}" fill="{PALE}" stroke="{INK}" stroke-width="0.25"/>')
for k in range(20):                                     # the twenty day signs
    a = math.radians(k * 18 - 90)
    o.append(f'<line x1="{sx + r * 0.50 * math.cos(a):.2f}" y1="{sy + r * 0.50 * math.sin(a):.2f}" x2="{sx + r * 0.62 * math.cos(a):.2f}" y2="{sy + r * 0.62 * math.sin(a):.2f}" stroke="{SOFT}" stroke-width="0.2"/>')
for k in range(4):                                      # the four panels round the face
    a = math.radians(k * 90 + 45)
    qx, qy, q = sx + r * 0.22 * math.cos(a), sy + r * 0.22 * math.sin(a), r * 0.07
    o.append(f'<rect x="{qx - q:.2f}" y="{qy - q:.2f}" width="{2 * q:.2f}" height="{2 * q:.2f}" fill="none" stroke="{INK}" stroke-width="0.25"/>')
o.append(f'<circle cx="{sx}" cy="{sy:.2f}" r="{r * 0.12:.2f}" fill="{RED}"/>')
labels(sx, 'SUN STONE', '3.6 m across, about 24 t', 'found December 1790')

# Coyolxauhqui, 3.25 by 3.04 m
rx, ry = 3.25 * s / 2, 3.04 * s / 2
kx, ky = W - 5 - rx, gy - ry
o.append(f'<ellipse cx="{kx:.2f}" cy="{ky:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
o.append(f'<ellipse cx="{kx:.2f}" cy="{ky:.2f}" rx="{rx - 1.0:.2f}" ry="{ry - 1.0:.2f}" fill="none" stroke="{SOFT}" stroke-width="0.2"/>')
labels(kx, 'COYOLXAUHQUI', '3.25 m across, about 8 t', 'found February 1978')

finish(o, sys.argv[1], 'stones_scale')
