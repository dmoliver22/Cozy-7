"""Page 5: Galileo's finger in its case, drawn from the museum's description, not from a photograph (none is cleared for use).
Museo Galileo, inv. 2432: "Middle finger of Galileo's right hand"; stand, case and inscription about 1737; 150 x 150 x 445 mm;
"a cylindrical alabaster base, surmounted by a glass cup with gilt decorations and cover"; the object page calls the base marble,
so the page says stone. Perelli's verses are carved on the base. Proportions between base, cup and cover are not given: ours are a guess,
and the caption says the drawing follows the description. Run: python3 p05_finger.py out.svg"""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from common import INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, start, text, P, finish

W, H, o = start('36x104')
o[1] = f'<rect width="{W}" height="{H}" fill="{SAND}"/>'
del o[2]                                   # no frame: it sits inside a box
k = 90 / 445                               # 445 mm tall in all, drawn 90 mm tall
cx = W / 2
y0 = 4.0                                   # top of the cover's knob
R = 75 * k                                 # base radius (150 mm across)

def ell(x, y, rx, ry, fill, stroke=INK, sw=0.25, extra=''):
    o.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{rx:.2f}" ry="{ry:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>')

# heights (mm, real): knob 18, cover 62, cup 175, foot 25, base 165
hk, hc, hcup, hf, hb = 18 * k, 62 * k, 175 * k, 25 * k, 165 * k
y_cover = y0 + hk; y_rim = y_cover + hc; y_foot = y_rim + hcup; y_base = y_foot + hf; y_bot = y_base + hb
e = 0.13                                   # how much of each circle we see from just above

# ---- base: a stone drum
o.append(f'<path d="M{cx - R:.2f},{y_base:.2f} L{cx - R:.2f},{y_bot:.2f} A{R:.2f},{R * e:.2f} 0 0 0 {cx + R:.2f},{y_bot:.2f} L{cx + R:.2f},{y_base:.2f} Z" fill="{CRUMB}" stroke="{INK}" stroke-width="0.3"/>')
for f, col in [(0.80, GRAVEL), (0.92, CLAY)]:      # a little shading at each side of the drum
    for sgn in (-1, 1):
        x1 = cx + sgn * R * f; x2 = cx + sgn * R
        o.append(f'<path d="M{x1:.2f},{y_base + R * e * math.sqrt(1 - f * f):.2f} L{x1:.2f},{y_bot + R * e * math.sqrt(1 - f * f):.2f} L{x2:.2f},{y_bot:.2f} L{x2:.2f},{y_base:.2f} Z" fill="{col}" opacity="0.8"/>')
o.append(f'<path d="M{cx - R:.2f},{y_base:.2f} L{cx - R:.2f},{y_bot:.2f} A{R:.2f},{R * e:.2f} 0 0 0 {cx + R:.2f},{y_bot:.2f} L{cx + R:.2f},{y_base:.2f}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
for yy in (y_base + 1.6, y_bot - 1.6):              # mouldings
    o.append(f'<path d="M{cx - R:.2f},{yy:.2f} A{R:.2f},{R * e:.2f} 0 0 0 {cx + R:.2f},{yy:.2f}" fill="none" stroke="{SOFT}" stroke-width="0.2"/>')
# six carved lines of verse, as rows of little marks
import random
random.seed(7)
for i in range(6):
    yy = y_base + 6.0 + i * 3.1
    x = cx - R * 0.72
    while x < cx + R * 0.72:
        L = random.uniform(0.5, 1.9)
        if x + L > cx + R * 0.72: break
        o.append(f'<line x1="{x:.2f}" y1="{yy:.2f}" x2="{x + L:.2f}" y2="{yy:.2f}" stroke="{SOFT}" stroke-width="0.35"/>')
        x += L + random.uniform(0.45, 0.8)
ell(cx, y_base, R, R * e, CRUMB, INK, 0.3)

# ---- the gilt foot of the cup
fr = 38 * k
o.append(f'<path d="M{cx - fr:.2f},{y_base - 0.2:.2f} L{cx - fr * 0.55:.2f},{y_foot + 0.6:.2f} L{cx + fr * 0.55:.2f},{y_foot + 0.6:.2f} L{cx + fr:.2f},{y_base - 0.2:.2f} Z" fill="{CLAY}" stroke="{INK}" stroke-width="0.25"/>')
ell(cx, y_foot + 0.6, fr * 0.55, fr * 0.55 * e, CLAY, INK, 0.25)

# ---- the glass cup: tall, rounded at the bottom, straight at the top
cw = 52 * k                                 # half-width of the cup at its widest
pts = []
for i in range(41):
    t = i / 40                              # 0 at the rim, 1 at the bottom
    yy = y_rim + t * (hcup - 0.6)
    w = cw * (1.0 if t < 0.55 else math.sqrt(max(0.0, 1 - ((t - 0.55) / 0.45) ** 2)) * 0.82 + 0.18)
    pts.append((cx + w, yy))
glass = pts + [(2 * cx - x, y) for x, y in reversed(pts)]
o.append(f'<polygon points="{P(glass)}" fill="#ffffff" fill-opacity="0.55" stroke="{INK}" stroke-width="0.3"/>')

# ---- the finger, standing up inside
fy1 = y_foot - 4.4; Lf = 95 * k * 1.0; fy0 = fy1 - Lf   # about 9.5 cm long, standing on a little mount
fw = 21 * k
def at(f): return fy0 + f * Lf
finger = [(cx - fw * 0.40, at(0.05)), (cx - fw * 0.47, at(0.22)), (cx - fw * 0.44, at(0.36)), (cx - fw * 0.53, at(0.40)),
          (cx - fw * 0.49, at(0.64)), (cx - fw * 0.56, at(0.69)), (cx - fw * 0.55, fy1),
          (cx + fw * 0.55, fy1), (cx + fw * 0.57, at(0.69)), (cx + fw * 0.50, at(0.64)), (cx + fw * 0.54, at(0.40)),
          (cx + fw * 0.45, at(0.36)), (cx + fw * 0.48, at(0.22)), (cx + fw * 0.40, at(0.05))]
o.append(f'<path d="M{P(finger[:1])} L{P(finger[1:])} Q{cx:.2f},{fy0 - 0.9:.2f} {finger[0][0]:.2f},{finger[0][1]:.2f} Z" fill="{SOFT}" stroke="{INK}" stroke-width="0.25"/>')
for f in (0.38, 0.665):                       # the creases of the two joints
    yy = at(f)
    o.append(f'<path d="M{cx - fw * 0.36:.2f},{yy:.2f} Q{cx:.2f},{yy + 0.45:.2f} {cx + fw * 0.36:.2f},{yy:.2f}" fill="none" stroke="{INK}" stroke-width="0.18"/>')
o.append(f'<path d="M{cx - fw * 0.27:.2f},{at(0.07):.2f} Q{cx:.2f},{at(0.01):.2f} {cx + fw * 0.27:.2f},{at(0.07):.2f} L{cx + fw * 0.25:.2f},{at(0.2):.2f} Q{cx:.2f},{at(0.17):.2f} {cx - fw * 0.25:.2f},{at(0.2):.2f} Z" fill="{GRAVEL}" stroke="{INK}" stroke-width="0.15"/>')  # the nail
o.append(f'<rect x="{cx - fw * 0.9:.2f}" y="{fy1:.2f}" width="{fw * 1.8:.2f}" height="1.5" fill="{CLAY}" stroke="{INK}" stroke-width="0.2"/>')  # a little mount
o.append(f'<rect x="{cx - fw * 0.35:.2f}" y="{fy1 + 1.5:.2f}" width="{fw * 0.7:.2f}" height="{y_foot - fy1 - 1.5:.2f}" fill="{CLAY}" stroke="{INK}" stroke-width="0.2"/>')

# glints on the glass, drawn over the finger
o.append(f'<path d="M{cx - cw + 1.3:.2f},{y_rim + 3:.2f} L{cx - cw + 1.3:.2f},{y_rim + hcup * 0.55:.2f}" stroke="#ffffff" stroke-width="0.9" opacity="0.9"/>')
o.append(f'<path d="M{cx + cw - 1.6:.2f},{y_rim + 5:.2f} L{cx + cw - 1.6:.2f},{y_rim + hcup * 0.35:.2f}" stroke="#ffffff" stroke-width="0.5" opacity="0.9"/>')
o.append(f'<path d="M{cx - cw + 1.3:.2f},{y_rim + 3:.2f} L{cx - cw + 1.3:.2f},{y_rim + hcup * 0.55:.2f}" stroke="{PALE}" stroke-width="0.15"/>')
# gilt bands on the cup
for yy in (y_rim + 2.2, y_rim + hcup * 0.62):
    w = cw if yy < y_rim + hcup * 0.55 else cw * 0.97
    o.append(f'<path d="M{cx - w:.2f},{yy:.2f} A{w:.2f},{w * e:.2f} 0 0 0 {cx + w:.2f},{yy:.2f}" fill="none" stroke="{CLAY}" stroke-width="0.9"/>')
    o.append(f'<path d="M{cx - w:.2f},{yy:.2f} A{w:.2f},{w * e:.2f} 0 0 0 {cx + w:.2f},{yy:.2f}" fill="none" stroke="{SOFT}" stroke-width="0.15"/>')

# ---- the cover: a low dome with a gilt rim and a knob
crw = cw + 0.8
o.append(f'<path d="M{cx - crw:.2f},{y_rim:.2f} C{cx - crw:.2f},{y_cover + hc * 0.15:.2f} {cx - crw * 0.35:.2f},{y_cover:.2f} {cx:.2f},{y_cover:.2f} C{cx + crw * 0.35:.2f},{y_cover:.2f} {cx + crw:.2f},{y_cover + hc * 0.15:.2f} {cx + crw:.2f},{y_rim:.2f} Z" fill="#ffffff" fill-opacity="0.6" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<rect x="{cx - crw - 0.3:.2f}" y="{y_rim - 1.2:.2f}" width="{2 * crw + 0.6:.2f}" height="1.6" rx="0.5" fill="{CLAY}" stroke="{INK}" stroke-width="0.25"/>')
o.append(f'<path d="M{cx - 1.0:.2f},{y_cover + 0.3:.2f} L{cx - 0.6:.2f},{y0 + 1.6:.2f} L{cx + 0.6:.2f},{y0 + 1.6:.2f} L{cx + 1.0:.2f},{y_cover + 0.3:.2f} Z" fill="{CLAY}" stroke="{INK}" stroke-width="0.2"/>')
ell(cx, y0 + 1.4, 1.5, 1.5, CLAY, INK, 0.25)

# ---- the measure
mx = W - 0.8
o.append(f'<line x1="{mx:.2f}" y1="{y0 - 0.1:.2f}" x2="{mx:.2f}" y2="{y_bot:.2f}" stroke="{SOFT}" stroke-width="0.18"/>')
for yy in (y0 - 0.1, y_bot):
    o.append(f'<line x1="{mx - 0.8:.2f}" y1="{yy:.2f}" x2="{mx + 0.4:.2f}" y2="{yy:.2f}" stroke="{SOFT}" stroke-width="0.18"/>')
text(o, mx - 0.6, (y0 + y_bot) / 2, '44.5 cm', 2.1, 'middle', 'Oswald', 500, SOFT, rotate=-90, halo=SAND, hw=0.8)
text(o, cx, y_bot + 6.2, 'Drawn from the museum’s', 2.15, 'middle', italic=True, fill=SOFT)
text(o, cx, y_bot + 8.9, 'description, not from life', 2.15, 'middle', italic=True, fill=SOFT)
print('object', round(y0, 1), '-', round(y_bot, 1), 'mm; drawing ends', round(y_bot + 9.6, 1), 'of', H)
finish(o, sys.argv[1], 'p05_finger')
