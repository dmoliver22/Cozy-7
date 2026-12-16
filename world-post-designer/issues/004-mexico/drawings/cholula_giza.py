"""Page 3: the pyramid at Cholula beside the Great Pyramid of Giza, side views drawn to one scale.
Cholula: about 400 m a side at the base, about 65 m high (INAH; research_notes/verify-p3-setB.md), drawn as the hill it now is,
with the church of Los Remedios on top. Giza: 230 m a side, about 139 m high today (146 m when built).
python3 cholula_giza.py out.svg   (SIZE=101.33x30 by default, millimetres)"""
import sys
from common import INK, RED, SOFT, PALE, SAND, start, text, P, finish

W, H, o = start('101.33x30')
LAB = 'Oswald'
s = 0.130                      # millimetres per metre
gy = 21.0                      # ground line
x0 = 4.5                       # left foot of Cholula
o.append(f'<line x1="2.5" y1="{gy}" x2="{W-2.5:.2f}" y2="{gy}" stroke="{INK}" stroke-width="0.35"/>')

# Cholula, the hill: a broad mound, flat on top, 400 m across, 65 m high
b, h = 400 * s, 65 * s
L, R, top = x0, x0 + b, gy - h
hill = (f'M{L:.2f},{gy} C{L + b*0.10:.2f},{gy - h*0.10:.2f} {L + b*0.16:.2f},{top + h*0.30:.2f} {L + b*0.30:.2f},{top + h*0.06:.2f} '
        f'L{L + b*0.70:.2f},{top + h*0.06:.2f} C{L + b*0.84:.2f},{top + h*0.30:.2f} {L + b*0.90:.2f},{gy - h*0.10:.2f} {R:.2f},{gy} Z')
o.append(f'<path d="{hill}" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
# the church on top: nave, dome and bell tower, about 20 m tall at this scale
cx, ct = L + b * 0.5, top + h * 0.06
nave = [(cx - 2.6, ct), (cx - 2.6, ct - 1.5), (cx + 2.4, ct - 1.5), (cx + 2.4, ct)]
o.append(f'<polygon points="{P(nave)}" fill="{INK}"/>')
o.append(f'<path d="M{cx + 0.4:.2f},{ct - 1.5:.2f} a0.9,0.9 0 0 1 1.8,0 Z" fill="{INK}"/>')          # the dome
o.append(f'<rect x="{cx + 1.15:.2f}" y="{ct - 3.0:.2f}" width="0.3" height="0.7" fill="{INK}"/>')     # its lantern
o.append(f'<rect x="{cx - 2.6:.2f}" y="{ct - 3.1:.2f}" width="0.9" height="1.7" fill="{INK}"/>')      # the bell tower
o.append(f'<polygon points="{P([(cx - 2.65, ct - 3.1), (cx - 2.15, ct - 3.9), (cx - 1.65, ct - 3.1)])}" fill="{INK}"/>')
# its dimensions
o.append(f'<line x1="{L:.2f}" y1="{gy + 1.6}" x2="{R:.2f}" y2="{gy + 1.6}" stroke="{RED}" stroke-width="0.25"/>')
for xx in (L, R):
    o.append(f'<line x1="{xx:.2f}" y1="{gy + 0.9}" x2="{xx:.2f}" y2="{gy + 2.3}" stroke="{RED}" stroke-width="0.25"/>')
text(o, L + b / 2, gy + 5.0, 'CHOLULA', 2.6, anchor='middle', fam=LAB, weight=600, ls=0.25)
text(o, L + b / 2, gy + 8.0, 'about 400 m across, about 65 m high', 2.4, anchor='middle')

# Giza: a true pyramid, 230 m a side, 139 m high
gb, gh = 230 * s, 139 * s
gL = W - 4.5 - gb
gx = gL + gb / 2
o.append(f'<polygon points="{P([(gL, gy), (gx, gy - gh), (gL + gb, gy)])}" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
o.append(f'<line x1="{gL:.2f}" y1="{gy + 1.6}" x2="{gL + gb:.2f}" y2="{gy + 1.6}" stroke="{RED}" stroke-width="0.25"/>')
for xx in (gL, gL + gb):
    o.append(f'<line x1="{xx:.2f}" y1="{gy + 0.9}" x2="{xx:.2f}" y2="{gy + 2.3}" stroke="{RED}" stroke-width="0.25"/>')
text(o, gx, gy + 5.0, 'GIZA', 2.6, anchor='middle', fam=LAB, weight=600, ls=0.25)
text(o, gx, gy + 8.0, '230 m across, 139 m high', 2.4, anchor='middle')

# a scale bar, top left
sb = 100 * s
o.append(f'<line x1="4.5" y1="4.0" x2="{4.5 + sb:.2f}" y2="4.0" stroke="{SOFT}" stroke-width="0.3"/>')
for xx in (4.5, 4.5 + sb):
    o.append(f'<line x1="{xx:.2f}" y1="3.2" x2="{xx:.2f}" y2="4.8" stroke="{SOFT}" stroke-width="0.3"/>')
text(o, 4.5 + sb + 1.5, 4.9, '100 m', 2.4, fill=SOFT)

finish(o, sys.argv[1], 'cholula_giza')
