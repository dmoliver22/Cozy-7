"""Page 10: the line-up. Ötzi's height and the things he carried, stood against a height chart at one-tenth of life size.
Drawn from the South Tyrol Museum of Archaeology's own descriptions and measurements (iceman.it, read 29 Dec 2026), not traced
from any photograph of the objects:
- the-body: "about 1.60 m tall" and about 50 kg in life; the mummy 1.54 m and about 13 kg; age "around 46"; 2001 X-ray, flint
  arrowhead "in his left shoulder", "a 2 cm entry wound ... in his back".
- equipment: yew stave 1.82 m, unfinished; axe blade 99.7% copper, "trapezoidal", copper from ore mined in South Tuscany, yew knee
  haft approx. 60 cm, fixed into the fork with birch tar and leather straps; birch-bark containers 15-18 cm across, approx. 20 cm
  high, stitched with lime bast, one held maple leaves and charcoal; dagger 13 cm, flint blade (Trentino), ash handle, sheath 12 cm
  of lime bast with a leather eyelet; retoucheur 12 cm, lime wood with an antler core, sharpened like a pencil.
The figure stands for his height only; it is not a portrait. The shapes are simplified; the blade's length is not given and is ours.
Run: python3 p10_lineup.py out.svg"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, start, text, P, finish

W, H, o = start('312x214')
del o[2]                                   # no frame: the page's rule does that job
FY = 205.0                                 # the floor
def y(cm): return FY - cm                  # 1:10, so a centimetre in life is a millimetre here
L0, R0 = 11.0, W - 2.0                     # the chart's extent

# ---- the height chart: a line every 10 cm, heavier every 50
for cm in range(10, 201, 10):
    heavy = cm % 50 == 0
    o.append(f'<line x1="{L0}" y1="{y(cm):.2f}" x2="{R0}" y2="{y(cm):.2f}" stroke="{SOFT if heavy else PALE}" stroke-width="{0.3 if heavy else 0.15}"/>')
for cm in (50, 100, 150, 200):
    text(o, L0 - 1.2, y(cm) + 1.0, f'{cm / 100:g} m', size=2.6, anchor='end', fam='Oswald', weight=500, fill=SOFT)
o.append(f'<line x1="{L0}" y1="{FY}" x2="{R0}" y2="{FY}" stroke="{INK}" stroke-width="0.45"/>')
text(o, L0 - 1.2, FY + 1.0, '0', size=2.6, anchor='end', fam='Oswald', weight=500, fill=SOFT)

# ---- title, top left
text(o, L0 + 2, 11.0, 'THE LINE-UP', size=5.2, fam='Oswald', weight=600, ls=0.25, halo='#fff', hw=1.6)
text(o, L0 + 37, 11.0, 'One-tenth of life size: a millimetre on the page is a centimetre in life.', size=2.8, italic=True, fill=SOFT, halo='#fff', hw=2.0)
for i, s in enumerate(['Left out, because the museum gives no sizes for them:', 'his quiver, with twelve unfinished shafts and two',
                       'finished arrows; his backpack; his clothes.']):
    text(o, R0 - 1, y(76) + i * 3.1, s, size=2.6, anchor='end', italic=True, fill=SOFT, halo='#fff', hw=2.0)

def smooth(pts, closed=True):
    """Catmull-Rom through the points, as cubic Beziers."""
    n = len(pts); d = f'M{pts[0][0]:.2f},{pts[0][1]:.2f}'
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = pts[(i - 1) % n] if closed or i > 0 else pts[0]; p1 = pts[i]; p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if closed or i + 2 < n else pts[-1]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f' C{c1[0]:.2f},{c1[1]:.2f} {c2[0]:.2f},{c2[1]:.2f} {p2[0]:.2f},{p2[1]:.2f}'
    return d + (' Z' if closed else '')

def label(x, top, lines, name_fill=INK, anchor='start', lead=3.05):
    """A name in Oswald, then lines in Newsreader. top is the baseline of the name, in canvas mm."""
    text(o, x, top, lines[0], size=2.75, anchor=anchor, fam='Oswald', weight=600, fill=name_fill, ls=0.12, halo='#fff', hw=2.0)
    for i, s in enumerate(lines[1:]):
        text(o, x, top + 3.3 + i * lead, s, size=2.6, anchor=anchor, halo='#fff', hw=2.0)

def leader(pts, col=SOFT):
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{col}" stroke-width="0.18"/>')

def label_above(xl, top_h, last_h, lines, anchor='middle', xt=None):
    """A leader from just above an object (top_h, in cm of height) up to just under a label whose last line sits at last_h."""
    leader([(xl, y(top_h + 1.6)), (xl, y(last_h - 2.0))])
    name_h = last_h + 3.3 + (len(lines) - 2) * 3.05
    label(xl if xt is None else xt, y(name_h), lines, anchor=anchor)

# ---- the bow stave, 1.82 m
BX = 22.0
half = [(0.55, 0), (1.05, 30), (1.4, 70), (1.5, 91), (1.4, 112), (1.05, 152), (0.5, 182)]
right = [(BX + w, y(h)) for w, h in half]; left = [(BX - w, y(h)) for w, h in reversed(half)]
o.append(f'<polygon points="{P(right + left)}" fill="{CLAY}" stroke="{INK}" stroke-width="0.25"/>')
o.append(f'<line x1="{BX + 0.2}" y1="{y(8)}" x2="{BX - 0.1}" y2="{y(175)}" stroke="{SOFT}" stroke-width="0.12"/>')
label(BX + 4.0, y(186.0), ['BOW STAVE', 'Yew, 1.82 metres, still being shaped.', 'It was taller than he was.'])

# ---- the man, 1.60 m, seen from behind
MX = 52.0
hp = [(0, 160), (4.6, 159.0), (7.0, 155.5), (7.6, 150), (7.0, 144), (5.4, 140.2), (4.8, 137.2), (8.5, 135.0), (15.5, 133.6),
      (19.6, 131.0), (21.2, 125.5), (21.8, 114), (22.3, 101), (22.6, 88), (22.8, 79), (23.2, 71), (22.2, 63.8), (20.3, 63.4), (19.7, 70),
      (19.5, 79), (19.2, 90), (18.6, 100), (17.6, 111), (16.4, 117.5), (15.4, 109), (14.2, 99), (15.6, 90), (16.0, 80), (15.0, 66), (13.3, 52),
      (12.4, 45), (12.6, 36), (11.2, 22), (10.3, 9), (12.6, 3.0), (12.2, 0.4), (5.0, 0.4), (4.0, 3.4), (4.1, 10), (3.7, 24),
      (3.4, 38), (3.0, 52), (2.4, 66), (1.0, 76.5)]
outline = [(MX + dx, y(h)) for dx, h in hp] + [(MX - dx, y(h)) for dx, h in reversed(hp[1:])]
o.append(f'<path d="{smooth(outline)}" fill="{GRAVEL}" stroke="{INK}" stroke-width="0.3"/>')
# his height, and the mummy's
o.append(f'<line x1="{MX + 4}" y1="{y(160)}" x2="{MX + 17}" y2="{y(160)}" stroke="{INK}" stroke-width="0.2" stroke-dasharray="0.8 0.6"/>')
label(MX + 18.5, y(160) + 0.9, ['HIM, SEEN FROM BEHIND', 'About 1.60 metres and 50 kilograms', 'in life, and about 46 years old.',
                                 'The mummy now measures 1.54 metres', 'and weighs about 13 kilograms.'])
# the arrowhead, in his left shoulder (his left is our left: we see his back)
AX, AH = MX - 13.2, 127.0
o.append(f'<circle cx="{AX:.2f}" cy="{y(AH):.2f}" r="2.3" fill="none" stroke="{RED}" stroke-width="0.3"/>')
o.append(f'<circle cx="{AX:.2f}" cy="{y(AH):.2f}" r="0.75" fill="{RED}"/>')
leader([(AX - 1.0, y(AH) - 2.1), (AX - 4.2, y(AH) - 9.0), (AX - 4.2, y(163.6))], RED)
label(AX - 4.2 - 0.0, y(172.6), ['THE ARROWHEAD', 'Found by X-ray in 2001, in his left', 'shoulder. It went in through his back.'], name_fill=RED)

# ---- the axe: yew knee haft about 60 cm, copper blade fixed in the fork
AXX = 112.0
o.append(f'<path d="M{AXX},{y(0.6)} L{AXX},{y(49)} Q{AXX},{y(57.5)} {AXX + 8.0},{y(57.5)}" fill="none" stroke="{INK}" stroke-width="2.9"/>')
o.append(f'<path d="M{AXX},{y(0.6)} L{AXX},{y(49)} Q{AXX},{y(57.5)} {AXX + 8.0},{y(57.5)}" fill="none" stroke="{CLAY}" stroke-width="2.3"/>')
o.append(f'<line x1="{AXX - 0.2}" y1="{y(4)}" x2="{AXX - 0.1}" y2="{y(46)}" stroke="{SOFT}" stroke-width="0.12"/>')
bx0 = AXX + 6.6                                   # the blade: a trapezoid, its edge forward
o.append(f'<polygon points="{P([(bx0, y(56.0)), (bx0 + 9.4, y(54.9)), (bx0 + 9.4, y(60.1)), (bx0, y(59.0))])}" fill="{SOFT}" stroke="{INK}" stroke-width="0.25"/>')
for dx in (0.0, 0.8, 1.6):                        # the leather binding round the fork
    o.append(f'<line x1="{bx0 - 0.9 + dx:.2f}" y1="{y(55.6):.2f}" x2="{bx0 - 0.3 + dx:.2f}" y2="{y(59.4):.2f}" stroke="{INK}" stroke-width="0.3"/>')
label_above(AXX + 9.5, 60.1, 70.0, ['AXE', 'Blade of copper, 99.7 per cent pure,', 'from ore mined in southern Tuscany;',
                           'handle of yew, about 60 centimetres.', 'The only one of its kind found whole.'])

# ---- the fire-carrier: birch bark, 15-18 cm across, about 20 cm high
CX0, CW, CH, RY = 160.0, 17.0, 20.0, 1.7
cx = CX0 + CW / 2
o.append(f'<path d="M{CX0},{y(CH)} L{CX0},{FY - RY * 0.15:.2f} A{CW / 2},{RY} 0 0 0 {CX0 + CW},{FY - RY * 0.15:.2f} L{CX0 + CW},{y(CH)} Z" fill="{SAND}" stroke="{INK}" stroke-width="0.25"/>')
o.append(f'<ellipse cx="{cx}" cy="{y(CH)}" rx="{CW / 2}" ry="{RY}" fill="{CLAY}" stroke="{INK}" stroke-width="0.25"/>')
for i in range(9):                                # the bark's little dark dashes
    yy = y(3 + i * 2.0); xs = CX0 + 2 + (i * 5.3) % 12
    o.append(f'<line x1="{xs:.2f}" y1="{yy:.2f}" x2="{xs + 2.2:.2f}" y2="{yy:.2f}" stroke="{SOFT}" stroke-width="0.25"/>')
for i in range(8):                                # the seam, stitched with lime bast
    yy = y(2.0 + i * 2.3)
    o.append(f'<path d="M{CX0 + 12.4:.2f},{yy - 0.6:.2f} L{CX0 + 13.6:.2f},{yy + 0.6:.2f} M{CX0 + 13.6:.2f},{yy - 0.6:.2f} L{CX0 + 12.4:.2f},{yy + 0.6:.2f}" stroke="{INK}" stroke-width="0.13"/>')
label_above(cx, CH + 1.7, 50.0, ['FIRE-CARRIER', 'Birch bark sewn with lime bast,', '15 to 18 cm across. One held',
                    'maple leaves and charcoal: embers', 'wrapped in leaves, to make a fire.'])

# ---- the dagger, 13 cm: flint blade, ash handle; and its sheath of lime bast, 12 cm
DX = 212.0
o.append(f'<rect x="{DX - 0.85}" y="{y(8.0)}" width="1.7" height="8.0" rx="0.4" fill="{CLAY}" stroke="{INK}" stroke-width="0.2"/>')
o.append(f'<polygon points="{P([(DX - 1.0, y(8.0)), (DX + 1.0, y(8.0)), (DX + 0.15, y(13.0)), (DX - 0.15, y(13.0))])}" fill="{GRAVEL}" stroke="{INK}" stroke-width="0.2"/>')
o.append(f'<line x1="{DX - 0.9}" y1="{y(8.6)}" x2="{DX + 0.9}" y2="{y(8.6)}" stroke="{INK}" stroke-width="0.25"/>')
SX = 217.5
sh = [(SX - 1.7, y(12)), (SX + 1.7, y(12)), (SX + 1.5, y(2.5)), (SX, y(0.4)), (SX - 1.5, y(2.5))]
o.append(f'<polygon points="{P(sh)}" fill="{SAND}" stroke="{INK}" stroke-width="0.2"/>')
for k in range(1, 6):
    o.append(f'<line x1="{SX - 1.65:.2f}" y1="{y(12 - k * 1.9):.2f}" x2="{SX + 1.6:.2f}" y2="{y(12 - k * 1.9 - 0.8):.2f}" stroke="{SOFT}" stroke-width="0.12"/>')
o.append(f'<ellipse cx="{SX + 2.3}" cy="{y(8.5)}" rx="0.7" ry="0.9" fill="none" stroke="{INK}" stroke-width="0.2"/>')
label_above(DX + 2.6, 13.0, 32.0, ['DAGGER AND SHEATH', 'A flint blade from Trentino', 'in a handle of ash, 13 cm;',
                         'the sheath of lime bast.'])

# ---- the retoucheur, 12 cm: lime wood, sharpened like a pencil, with an antler point
RX = 258.0
o.append(f'<rect x="{RX - 0.7}" y="{y(10.0)}" width="1.4" height="10.0" fill="{CLAY}" stroke="{INK}" stroke-width="0.2"/>')
o.append(f'<polygon points="{P([(RX - 0.7, y(10.0)), (RX + 0.7, y(10.0)), (RX + 0.22, y(11.4)), (RX - 0.22, y(11.4))])}" fill="{CLAY}" stroke="{INK}" stroke-width="0.2"/>')
o.append(f'<polygon points="{P([(RX - 0.22, y(11.4)), (RX + 0.22, y(11.4)), (RX, y(12.0))])}" fill="{INK}"/>')
label_above(RX, 12.0, 22.0, ['RETOUCHEUR', 'Lime wood round an antler point,', '12 cm, sharpened like a pencil:', 'for working flint.'])

# ---- the file, pinned up in the empty top right
KX0, KY0, KW = 166.0, 5.0, 141.0
rows = [('FOUND', ['19 September 1991, 3,210 metres up on the Tisenjoch pass,', '92.56 metres inside Italy']),
        ('FOUND BY', ['Erika and Helmut Simon, walkers on holiday from Germany']),
        ('DIED', ['More than 5,300 years ago, in early summer']),
        ('AGE', ['About 46']),
        ('HEIGHT, WEIGHT', ['About 1.60 metres and 50 kilograms. Shoes: continental size 38']),
        ('HAIR, EYES', ['Dark and medium-long, worn loose; probably a beard. Brown eyes']),
        ('BLOOD GROUP', ['O positive']),
        ('MARKS', ['61 tattoos, all lines or crosses. A gap between his upper front', 'teeth. Old breaks in his nose and several ribs']),
        ('HEALTH', ['Worn joints; lungs blackened by smoke; whipworm; two fleas in', 'his clothes; the oldest known case of Lyme disease']),
        ('LAST MEAL', ['Ibex and deer meat, fattier than usual; einkorn wheat; a little', 'bracken, which is poisonous']),
        ('INJURIES', ['A deep cut on the right hand, a few days old, never healed.', 'A severe head injury']),
        ('CAUSE OF DEATH', ['An arrow in the left shoulder. It cut the artery under the', 'collarbone, and he bled to death within minutes']),
        ('TAKEN FROM HIM', ['Nothing that anyone knows of. His copper axe was left behind']),
        ('ATTACKER', ['Unknown'])]
LBL, VX, LH, PADT = 2.3, KX0 + 31.0, 3.05, 2.35
yy = KY0 + 12.5
body = []
for name, vals in rows:
    body.append((yy, name, vals)); yy += PADT + 2.0 + (len(vals) - 1) * LH + 1.75
KH = yy - KY0 + 3.0
o.append(f'<rect x="{KX0 + 0.9}" y="{KY0 + 0.9}" width="{KW}" height="{KH:.2f}" fill="{PALE}" opacity="0.55"/>')
o.append(f'<rect x="{KX0}" y="{KY0}" width="{KW}" height="{KH:.2f}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
o.append(f'<rect x="{KX0}" y="{KY0}" width="{KW}" height="9.0" fill="{INK}"/>')
text(o, KX0 + 3.0, KY0 + 6.4, 'THE FILE', size=4.0, fam='Oswald', weight=600, fill='#fff', ls=0.3)
text(o, KX0 + KW - 3.0, KY0 + 6.2, 'THE MAN IN THE ICE · FROM THE MUSEUM’S FINDINGS', size=2.3, anchor='end', fam='Oswald', weight=500, fill='#fff', ls=0.2)
o.append(f'<line x1="{VX - 2.5}" y1="{KY0 + 9.0}" x2="{VX - 2.5}" y2="{KY0 + KH:.2f}" stroke="{PALE}" stroke-width="0.2"/>')
for i, (ry, name, vals) in enumerate(body):
    if i:
        o.append(f'<line x1="{KX0 + 2}" y1="{ry - PADT - 1.15:.2f}" x2="{KX0 + KW - 2}" y2="{ry - PADT - 1.15:.2f}" stroke="{PALE}" stroke-width="0.18"/>')
    text(o, KX0 + 3.0, ry, name, size=LBL, fam='Oswald', weight=500, fill=SOFT, ls=0.15)
    for j, v in enumerate(vals):
        text(o, VX, ry + j * LH, v, size=2.6, fill=RED if name == 'CAUSE OF DEATH' else INK)
# the stamp
sx, sy = KX0 + KW - 27.0, KY0 + KH - 8.2
o.append(f'<g transform="rotate(-11 {sx:.2f} {sy:.2f})" opacity="0.88">'
         f'<rect x="{sx - 19:.2f}" y="{sy - 5.2:.2f}" width="38" height="9.6" fill="none" stroke="{RED}" stroke-width="0.7"/>'
         f'<rect x="{sx - 18:.2f}" y="{sy - 4.2:.2f}" width="36" height="7.6" fill="none" stroke="{RED}" stroke-width="0.25"/></g>')
text(o, sx, sy + 2.1, 'UNSOLVED', size=6.0, anchor='middle', fam='Oswald', weight=600, fill=RED, ls=0.9, rotate=-11)
print('card height', round(KH, 1), 'bottom at height', round(FY - (KY0 + KH), 1), 'cm')
finish(o, sys.argv[1], 'p10 line-up')
