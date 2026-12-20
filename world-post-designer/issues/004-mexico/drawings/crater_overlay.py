"""Page 13: NASA's shaded relief of the northern Yucatán (PIA03379, SRTM, NASA/JPL, public domain) with the edge of the
Chicxulub crater marked.

The picture is a crop of the full image (view-1500 px x 135-735, y 40-563.1; p13-relief.jpg beside the SVG). Positions are in
view-1500 px of the full image, which was fitted to Natural Earth coastlines as Mercator: x = x0 + s*lon, y = y0 - s*merc(lat),
s = 303.161 px per degree, x0 = 27576.091, y0 = 6836.388.
The trough was traced by eye on band-pass views of the full image. A circle fitted to the clearly visible stretch has its centre at
21.41 N, 89.53 W (about where the crater's centre is published) and a diameter of about 176 km. The solid red line runs just inside
the trough where it can be seen; the dotted line carries it on, roughly, round the fitted circle where it is too faint to see and
out under the sea.
Run: python3 crater_overlay.py out.svg  (render with render.mjs at 312 x 272 mm)."""
import sys, math
from common import start, finish, RED, INK, SOFT

W, H, o = start('312x272')
VX0, VY0 = 135, 40
K = W / 600                       # mm per view px
def m(x, y): return ((x - VX0) * K, (y - VY0) * K)
KM = K * 303.161 / (111.32 * math.cos(math.radians(21)))   # mm per km at 21 N
o.insert(2, f'<image href="p13-relief.jpg" x="0" y="0" width="{W}" height="{H}" preserveAspectRatio="none"/>')

def label(x, y, s, size=3.5, anchor='start', fam='Oswald', weight=500, fill=INK, italic=False, ls=0.25, halo=1.1):
    st = ' font-style="italic"' if italic else ''
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" font-family="{fam}" font-weight="{weight}" '
             f'fill="{fill}" letter-spacing="{ls}"{st} stroke="#fff" stroke-width="{halo}" stroke-opacity="0.85" paint-order="stroke">{s}</text>')

# --- the trough, as traced (view px), north-east to west
trace = [(664, 314), (656, 326), (646, 342), (636, 358), (626, 374), (614, 382), (602, 390), (586, 396), (570, 401), (554, 408),
         (542, 418), (534, 426), (522, 436), (510, 444), (498, 448), (470, 450), (430, 451), (390, 451), (350, 448), (326, 446)]
CX, CY, R = 434.1, 189.7, 257.4
pol = [(math.atan2(y - CY, x - CX), math.hypot(x - CX, y - CY)) for x, y in trace]
# smooth the radius a little
rs = [p[1] for p in pol]
sm = [sum(rs[max(0, i - 2):i + 3]) / len(rs[max(0, i - 2):i + 3]) for i in range(len(rs))]
IN = 8                            # the line runs this many view px inside the trough
def pt(a, r): return m(CX + (r - IN) * math.cos(a), CY + (r - IN) * math.sin(a))

solid = []
for i in range(len(pol) - 1):
    a0, a1 = pol[i][0], pol[i + 1][0]
    for j in range(6):
        t = j / 6
        solid.append(pt(a0 + (a1 - a0) * t, sm[i] + (sm[i + 1] - sm[i]) * t))
solid.append(pt(pol[-1][0], sm[-1]))

def carry(a_end, r_end, a_stop, step):
    """From one end of the solid line round to a_stop, easing the radius from r_end to the fitted circle over 25 degrees."""
    pts, a = [], a_end
    while (a - a_stop) * step < 0:
        f = min(1, abs(a - a_end) / math.radians(25)); f = f * f * (3 - 2 * f)
        pts.append(pt(a, r_end + (R - r_end) * f)); a += step
    return pts
ne = carry(pol[0][0], sm[0], math.radians(-40), -math.radians(0.5))
we = carry(pol[-1][0], sm[-1], math.radians(220), math.radians(0.5))
def path(pts): return 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in pts)
for p in (ne, we):
    o.append(f'<path d="{path(p)}" fill="none" stroke="#fff" stroke-opacity="0.75" stroke-width="1.5" stroke-dasharray="0.01 2.2"/>')
    o.append(f'<path d="{path(p)}" fill="none" stroke="{RED}" stroke-width="0.85" stroke-dasharray="0.01 2.2"/>')
o.append(f'<path d="{path(solid)}" fill="none" stroke="#fff" stroke-opacity="0.75" stroke-width="1.5"/>')
o.append(f'<path d="{path(solid)}" fill="none" stroke="{RED}" stroke-width="0.6"/>')

# the trough's label, inside the ring
x, y = m(505, 372)
label(x, y, 'THE EDGE OF THE CRATER', 4.4, 'middle', weight=600, fill=RED, ls=0.35)
label(x, y + 4.6, 'a trough 3 to 5 metres deep and about 5 km wide', 3.5, 'middle', 'Newsreader', 400, INK, True, 0)
label(x, y + 8.6, 'that runs just outside this line', 3.5, 'middle', 'Newsreader', 400, INK, True, 0)

# --- the middle of the crater (the fitted centre), the borehole and the sea
cx, cy = m(CX, CY)
o.append(f'<path d="M{cx - 2.2:.2f},{cy:.2f} h4.4 M{cx:.2f},{cy - 2.2:.2f} v4.4" stroke="#fff" stroke-width="1.4"/>')
o.append(f'<path d="M{cx - 2.2:.2f},{cy:.2f} h4.4 M{cx:.2f},{cy - 2.2:.2f} v4.4" stroke="{RED}" stroke-width="0.55"/>')
label(cx + 3.6, cy + 1.2, 'THE MIDDLE OF THE CRATER', 3.2, 'start', weight=500, fill=RED)

bx, by = m(306.8, 176.1)        # Expedition 364, site M0077, 21.45 N 89.95 W
o.append(f'<circle cx="{bx:.2f}" cy="{by:.2f}" r="1.9" fill="#fff"/><circle cx="{bx:.2f}" cy="{by:.2f}" r="1.35" fill="{RED}"/>')
label(bx - 3, by - 1.2, 'THE 2016 BOREHOLE', 3.5, 'end', weight=600, fill=RED)
label(bx - 3, by + 3.2, 'cores from 506 to 1,335 metres', 3.3, 'end', 'Newsreader', 400, INK, True, 0)
label(bx - 3, by + 6.9, 'below the seabed', 3.3, 'end', 'Newsreader', 400, INK, True, 0)

x, y = m(434, 96)
label(x, y, 'GULF OF MEXICO', 4.6, 'middle', 'Newsreader', 400, SOFT, True, 1.6)
label(x, y + 6.2, 'The northern half of the crater lies under the sea', 3.6, 'middle', 'Newsreader', 400, INK, True, 0)

# --- places (Natural Earth / gazetteer positions, mapped through the fit)
def town(vx, vy, name, dx, dy, anchor):
    x, y = m(vx, vy)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.25" fill="#fff"/><circle cx="{x:.2f}" cy="{y:.2f}" r="0.8" fill="{INK}"/>')
    label(x + dx, y + dy, name, 3.5, anchor, weight=500)
town(405.9, 333.2, 'MÉRIDA', 2.4, 1.2, 'start')
town(393.5, 230.5, 'PROGRESO', -2.2, 4.4, 'end')
town(410.8, 227.2, 'CHICXULUB PUERTO', 2.2, 4.4, 'start')
town(171.0, 368.6, 'CELESTÚN', 2.4, 1.2, 'start')

# --- scale bar, on the high ground at bottom right
L = 50 * KM
sx, sy = W - 12 - L, H - 10
o.append(f'<rect x="{sx - 3:.2f}" y="{sy - 7.5:.2f}" width="{L + 6:.2f}" height="11" rx="0.8" fill="#fff" fill-opacity="0.85"/>')
for i in range(5):
    o.append(f'<rect x="{sx + i * L / 5:.2f}" y="{sy - 1.2:.2f}" width="{L / 5:.2f}" height="1.2" fill="{INK if i % 2 == 0 else "#fff"}" stroke="{INK}" stroke-width="0.2"/>')
for v in (0, 25, 50):
    label(sx + v / 50 * L, sy - 2.4, f'{v}' + (' KM' if v == 50 else ''), 3, 'middle', weight=500, halo=0)
label(sx + L / 2, sy + 2.9, 'north is at the top', 2.8, 'middle', 'Newsreader', 400, SOFT, True, 0, halo=0)

finish(o, sys.argv[1], 'crater_overlay')
