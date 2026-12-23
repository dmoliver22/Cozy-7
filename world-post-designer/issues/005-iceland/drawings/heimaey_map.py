"""Page 2: Heimaey in 1973. The town, the harbour, the fissure, the lava and the new shore.

Traced by hand, in our own drawing, from two US Geological Survey maps (public domain):
  - USGS Open-File Report 97-724 (1997), figure 3: the town and north-east Heimaey, with the shore before the
    eruption (1971) and after it (1977), the edge of the new lava, Eldfell, Helgafell, Kirkjubær and a 500 m scale bar.
  - USGS general-interest booklet "Man against volcano" (1983), page 6: the whole island, with the eruptive fissure of
    23 January 1973 (dashed), Helgafell, Eldfell and the airfield. Fitted onto the first map through the two craters
    (scale agrees to about 1 per cent).
The locator strip uses the OSM-derived coastline (data © OpenStreetMap contributors, ODbL), clipped to Iceland.
Coordinates below are pixels of figure 3 rendered at 200 dpi (2.242 m a pixel); north is up as on both maps.
"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB

CLAY = '#e6dcc6'; GRAVEL = '#d3cbbb'
W, H, o = start('101.33x151')
o.pop(2)                                          # no outer frame: each panel draws its own
X0, Y0, X1 = 170, 250, 1560                      # frame of the main map, in figure-3 pixels
K = W / (X1 - X0)                                 # mm a pixel
MAP_H = 116.0                                     # main map height, mm
Y1 = Y0 + MAP_H / K
M_PER_PX = 2.242
def T(pts): return [((x - X0) * K, (y - Y0) * K) for x, y in pts]
def t1(x, y): return ((x - X0) * K, (y - Y0) * K)

# ---------- traced geometry (figure-3 pixels) ----------
heimaklettur = [(X0, Y0), (735, Y0), (733, 300), (725, 390), (700, 440), (672, 484), (648, 496), (612, 508), (596, 520),
                (572, 536), (548, 530), (520, 536), (498, 542), (480, 532), (450, 530), (427, 560), (400, 540), (395, 505),
                (310, 504), (280, 507), (250, 525), (225, 565), (200, 602), (X0, 624)]
ystiklettur = [(850, Y0), (860, 270), (870, 290), (845, 310), (835, 330), (850, 340), (875, 345), (895, 360), (900, 400),
               (895, 430), (905, 450), (925, 440), (940, 410), (950, 380), (955, 340), (960, 325), (968, 290), (972, Y0)]
harbour_south = [(X0, 661), (250, 659), (252, 695), (272, 715), (295, 717), (325, 705), (340, 700), (390, 712), (430, 705),
                 (470, 712), (480, 690), (500, 688), (520, 686), (540, 690), (560, 686), (594, 678)]
new_coast = [(602, 616), (628, 598), (644, 596), (652, 600), (664, 596), (680, 594), (688, 608), (702, 612), (720, 608),
             (720, 592), (728, 584), (744, 576), (768, 566), (788, 558), (800, 556), (808, 564), (820, 554), (836, 546),
             (850, 552), (854, 564), (864, 576), (874, 584), (872, 604), (890, 595), (950, 575), (1000, 552), (1015, 568),
             (1040, 552), (1065, 552), (1080, 570), (1100, 572), (1130, 590), (1150, 602), (1175, 625), (1190, 645),
             (1215, 652), (1220, 690), (1220, 720), (1202, 760), (1200, 800), (1250, 812), (1350, 835), (1440, 852),
             (1465, 872), (1480, 910), (1495, 950), (1498, 1010), (1490, 1050), (1470, 1100), (1440, 1140), (1400, 1170),
             (1360, 1200), (1330, 1230), (1310, 1260), (1300, 1300), (1305, 1340), (1315, 1370), (1345, 1390), (1370, 1402),
             (1370, 1450), (1360, 1510), (1345, 1530), (1310, 1550), (1270, 1570), (1230, 1590), (1200, 1610), (1160, 1640),
             (1120, 1660), (1080, 1680), (1050, 1700), (1020, 1718), (1000, 1714), (985, 1710), (970, 1724), (950, 1735)]
south_coast = [(950, 1735), (910, 1750), (860, 1768), (800, 1783), (740, 1800), (680, 1824), (644, 1845), (622, 1870),
               (612, Y1)]
old_coast = [(594, 678), (616, 684), (640, 690), (670, 715), (690, 755), (720, 800), (750, 825), (780, 842), (800, 850),
             (860, 885), (900, 920), (935, 958), (960, 1000), (990, 1070), (1005, 1150), (1015, 1230), (1020, 1300),
             (1024, 1343), (1035, 1400), (1045, 1450), (1045, 1510), (1035, 1570), (1015, 1630), (995, 1660), (965, 1700),
             (950, 1735)]
lava_edge = [(545, 692), (532, 700), (522, 705), (510, 710), (487, 735), (477, 750), (467, 770), (462, 785), (477, 800),
             (485, 810), (500, 815), (515, 820), (530, 825), (545, 835), (562, 850), (577, 865), (592, 885), (605, 895),
             (617, 902), (630, 910), (640, 920), (645, 937), (657, 950), (670, 952), (682, 962), (675, 975), (667, 990),
             (662, 1000), (660, 1015), (665, 1030), (660, 1070), (670, 1100), (690, 1130), (700, 1160), (710, 1185),
             (730, 1200), (750, 1220), (760, 1250), (770, 1270), (790, 1295), (810, 1320), (830, 1335), (850, 1345),
             (880, 1350), (920, 1355), (960, 1350), (1000, 1345), (1024, 1343)]
helgafell = [(560, 1390), (590, 1330), (640, 1300), (700, 1275), (750, 1280), (800, 1300), (830, 1330), (850, 1370),
             (850, 1420), (830, 1470), (800, 1510), (750, 1540), (700, 1555), (640, 1560), (590, 1555), (555, 1545),
             (520, 1510), (515, 1470), (535, 1435)]
helga_crater = (695, 1440)
eldfell_c = (885, 1180)                           # centre of the cone; the crater rim opens to the north
fissure = [(929, 964), (838, 1737)]               # from the 1983 map, fitted through the two craters
runways = [[(207, 1639), (635, 1746)], [(375, 1487), (288, 1841)]]
kirkjubaer = (842, 1012)
# The town as it stood in 1983, from the booklet map (pink), fitted the same way; the lava is drawn over it.
town_1983 = [(405, 215), (450, 212), (455, 235), (470, 250), (500, 260), (530, 258), (560, 262), (590, 250), (615, 255),
             (640, 268), (650, 300), (640, 340), (640, 410), (640, 460), (600, 445), (560, 430), (525, 430), (505, 425),
             (490, 440), (480, 480), (475, 530), (465, 560), (445, 565), (435, 580), (395, 580), (350, 592), (370, 540),
             (385, 500), (390, 465), (375, 430), (368, 400), (372, 385), (400, 385), (405, 300)]
A1, A2, B1, B2 = complex(765, 510), complex(648, 660), complex(882, 1150), complex(695, 1440)
KK = (B2 - B1) / (A2 - A1)
def from83(x, y):
    z = B1 + KK * (complex(x, y) - A1); return (z.real, z.imag)
town = [from83(*p) for p in town_1983]

# ---------- drawing ----------
o.append('<defs>')
o.append(f'<clipPath id="frame"><rect x="0" y="0" width="{W:.2f}" height="{MAP_H:.2f}"/></clipPath>')
o.append(f'<pattern id="lava" width="1.6" height="1.6" patternUnits="userSpaceOnUse"><rect width="1.6" height="1.6" fill="{SOFT}"/>'
         f'<circle cx="0.4" cy="0.5" r="0.16" fill="{PALE}"/><circle cx="1.2" cy="1.3" r="0.12" fill="{PALE}"/></pattern>')
o.append('</defs>')
o.append(f'<g clip-path="url(#frame)">')
o.append(f'<rect x="0" y="0" width="{W:.2f}" height="{MAP_H:.2f}" fill="#ffffff"/>')
# faint sea lines
for i in range(0, int(MAP_H / 2.2) + 1):
    y = 1.1 + i * 2.2
    o.append(f'<line x1="0" y1="{y:.2f}" x2="{W:.2f}" y2="{y:.2f}" stroke="{SAND}" stroke-width="0.35"/>')
# land: Heimaklettur, Ystiklettur, and the main island (left frame edge, harbour shore, new shore, south shore)
main_land = [(X0 - 20, 661)] + harbour_south + [(598, 614)] + new_coast[:-1] + south_coast + [(X0 - 20, Y1 + 20)]
for poly in (heimaklettur + [(X0 - 20, 624), (X0 - 20, Y0 - 20)], ystiklettur, main_land):
    o.append(f'<polygon points="{P(T(poly))}" fill="{SAND}" stroke="{INK}" stroke-width="0.35"/>')
# the town
o.append(f'<polygon points="{P(T(town))}" fill="{CLAY}" stroke="none"/>')
# airfield
for a, b in runways:
    (x1, y1), (x2, y2) = t1(*a), t1(*b)
    o.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{GRAVEL}" stroke-width="1.5" stroke-linecap="butt"/>')
    o.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{SOFT}" stroke-width="0.12" stroke-dasharray="0.8 0.6"/>')
# Helgafell: an old cone, drawn with hachures
hp = T(helgafell); hcx, hcy = t1(*helga_crater)
o.append(f'<polygon points="{P(hp)}" fill="{GRAVEL}" stroke="{SOFT}" stroke-width="0.25"/>')
for (x, y) in hp:
    dx, dy = x - hcx, y - hcy; L = math.hypot(dx, dy)
    o.append(f'<line x1="{hcx + dx * 0.28:.2f}" y1="{hcy + dy * 0.28:.2f}" x2="{x - dx / L * 0.4:.2f}" y2="{y - dy / L * 0.4:.2f}" stroke="{SOFT}" stroke-width="0.22"/>')
o.append(f'<circle cx="{hcx:.2f}" cy="{hcy:.2f}" r="{22 * K:.2f}" fill="none" stroke="{SOFT}" stroke-width="0.3"/>')
# the lava of 1973: over the old land east of its edge, and the new land out to the present shore
lava = lava_edge + old_coast[old_coast.index((1024, 1343)) + 1:] + list(reversed(new_coast[:-1])) + [(598, 614), (594, 678), (560, 686)]
o.append(f'<polygon points="{P(T(lava))}" fill="url(#lava)" stroke="{INK}" stroke-width="0.3"/>')
# the shore before 1973, now under the lava
oc = old_coast[:old_coast.index((1024, 1343)) + 1]
o.append(f'<polyline points="{P(T(oc))}" fill="none" stroke="#ffffff" stroke-width="0.4" stroke-dasharray="1.1 0.8"/>')
# Eldfell: the new cone, dark, with its crater open to the north
ex, ey = t1(*eldfell_c); R = 112 * K
o.append(f'<circle cx="{ex:.2f}" cy="{ey:.2f}" r="{R:.2f}" fill="{INK}"/>')
for i in range(36):
    a = i * math.tau / 36
    o.append(f'<line x1="{ex + math.cos(a) * R * 0.42:.2f}" y1="{ey + math.sin(a) * R * 0.42:.2f}" x2="{ex + math.cos(a) * R * 0.93:.2f}" y2="{ey + math.sin(a) * R * 0.93:.2f}" stroke="{SOFT}" stroke-width="0.22"/>')
cr = R * 0.34
o.append(f'<path d="M {ex - cr:.2f} {ey - cr * 0.2:.2f} A {cr:.2f} {cr:.2f} 0 1 0 {ex + cr:.2f} {ey - cr * 0.2:.2f}" fill="none" stroke="{RED}" stroke-width="0.5"/>')
# the fissure of 23 January 1973
(fx1, fy1), (fx2, fy2) = t1(*fissure[0]), t1(*fissure[1])
o.append(f'<line x1="{fx1:.2f}" y1="{fy1:.2f}" x2="{fx2:.2f}" y2="{fy2:.2f}" stroke="#ffffff" stroke-width="1.5"/>')
o.append(f'<line x1="{fx1:.2f}" y1="{fy1:.2f}" x2="{fx2:.2f}" y2="{fy2:.2f}" stroke="{RED}" stroke-width="0.9" stroke-dasharray="2.2 0.9" stroke-linecap="butt"/>')
# breakwaters and piers
for line in ([(498, 542), (506, 608), (532, 620)], [(594, 678), (598, 614)], [(390, 672), (450, 682), (470, 692), (470, 708)]):
    o.append(f'<polyline points="{P(T(line))}" fill="none" stroke="{INK}" stroke-width="0.9" stroke-linecap="butt"/>')
o.append(f'<polyline points="{P(T([(330, 702), (330, 658), (357, 658), (357, 698)]))}" fill="{SAND}" stroke="{INK}" stroke-width="0.35"/>')
# Kirkjubær, buried
kx, ky = t1(*kirkjubaer)
o.append(f'<circle cx="{kx:.2f}" cy="{ky:.2f}" r="0.75" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<circle cx="{kx:.2f}" cy="{ky:.2f}" r="0.3" fill="{INK}"/>')

# ---------- labels ----------
def lab(px, py, s, size=2.2, anchor='middle', fill=INK, weight=600, fam='Oswald', ls=0.25, **kw):
    x, y = t1(px, py); text(o, x, y, s, size=size, anchor=anchor, fam=fam, weight=weight, fill=fill, ls=ls, **kw)
def note(px, py, s, size=2.15, anchor='middle', fill=INK, **kw):
    x, y = t1(px, py); text(o, x, y, s, size=size, anchor=anchor, fill=fill, italic=True, **kw)
lab(445, 375, 'HEIMAKLETTUR', size=2.4, ls=0.5)
lab(1000, 325, 'YSTIKLETTUR', size=1.9, anchor='start', fill=SOFT)
lab(330, 610, 'HARBOUR', size=2.1, fill=SOFT, ls=0.6)
lab(1090, 470, 'HARBOUR MOUTH', size=1.9, fill=SOFT, ls=0.4)
note(1090, 500, 'the lava stopped short of it', size=2.0, fill=SOFT)
lab(330, 905, 'TOWN', size=2.6, ls=0.8)
note(330, 938, 'Vestmannaeyjar', size=2.1)
note(190, 1012, '← town centre', size=2.0, anchor='start', fill=SOFT)
lab(1010, 700, 'LAVA OF 1973', size=2.6, fill='#ffffff', ls=0.6)
note(1010, 735, 'some 400 houses lie under it', size=2.05, fill='#ffffff')
lab(1300, 930, 'NEW LAND', size=2.4, fill='#ffffff', ls=0.6)
note(1300, 965, 'the island grew', size=2.05, fill='#ffffff')
note(1300, 995, 'by about a fifth', size=2.05, fill='#ffffff')
# the old shore label, set along the white dashes
sx, sy = t1(686, 799); text(o, sx, sy, 'shore before 1973', size=1.85, anchor='middle', fill='#ffffff', italic=True, rotate=50)
(ax, ay), (bx2, by2) = t1(eldfell_c[0] + 108, eldfell_c[1] + 28), t1(1075, 1232)
o.append(f'<line x1="{ax:.2f}" y1="{ay:.2f}" x2="{bx2:.2f}" y2="{by2:.2f}" stroke="#ffffff" stroke-width="0.25"/>')
x, y = t1(1082, 1240); text(o, x, y, 'ELDFELL', size=2.4, anchor='start', fam='Oswald', weight=600, fill='#ffffff', ls=0.5)
x, y = t1(1082, 1273); text(o, x, y, 'the new volcano', size=2.0, anchor='start', fill='#ffffff', italic=True)
lab(700, 1610, 'HELGAFELL', size=2.3, ls=0.5)
note(700, 1643, 'the old volcano', size=2.0, fill=SOFT)
lab(300, 1585, 'AIRFIELD', size=1.9, fill=SOFT, ls=0.4)
x, y = t1(kirkjubaer[0] - 16, kirkjubaer[1] - 4); text(o, x, y, 'KIRKJUBÆR', size=1.85, anchor='end', fam='Oswald', weight=600, fill='#ffffff', ls=0.3)
x, y = t1(kirkjubaer[0] - 16, kirkjubaer[1] + 27); text(o, x, y, 'farm, buried', size=1.8, anchor='end', fill='#ffffff', italic=True)
# fissure label, along the line on the bare ground south of the lava
ang = math.degrees(math.atan2(fy1 - fy2, fx1 - fx2))
mx, my = t1(*(lambda u: (fissure[1][0] + (fissure[0][0] - fissure[1][0]) * u + 22, fissure[1][1] + (fissure[0][1] - fissure[1][1]) * u))(0.26))
mx += 2.3
text(o, mx, my, 'THE FISSURE, JANUARY 1973', size=1.75, anchor='middle', fam='Oswald', weight=600, fill=RED, ls=0.3, rotate=ang)
o.append('</g>')
o.append(f'<rect x="0" y="0" width="{W:.2f}" height="{MAP_H:.2f}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
# scale bar and north arrow
L500 = 500 / M_PER_PX * K; bx, by = W - L500 - 14.5, MAP_H - 4.2
o.append(f'<rect x="{bx - 1.5:.2f}" y="{by - 4.2:.2f}" width="{L500 + 15:.2f}" height="7.4" fill="#ffffff" fill-opacity="0.85"/>')
o.append(f'<rect x="{bx:.2f}" y="{by:.2f}" width="{L500 / 2:.2f}" height="0.9" fill="{INK}"/><rect x="{bx + L500 / 2:.2f}" y="{by:.2f}" width="{L500 / 2:.2f}" height="0.9" fill="#ffffff" stroke="{INK}" stroke-width="0.2"/>')
text(o, bx, by - 1.0, '0', size=1.9, fam='Oswald'); text(o, bx + L500, by - 1.0, '500 m', size=1.9, anchor='middle', fam='Oswald')
nx, ny = bx + L500 + 9, by + 1.2
o.append(f'<path d="M {nx:.2f} {ny - 4.6:.2f} L {nx + 1.3:.2f} {ny:.2f} L {nx:.2f} {ny - 1.0:.2f} L {nx - 1.3:.2f} {ny:.2f} Z" fill="{INK}"/>')
text(o, nx, ny - 5.3, 'N', size=2.0, anchor='middle', fam='Oswald', weight=600)

# ---------- locator: Heimaey, the crossing and the mainland ----------
LY0 = MAP_H + 2.5; LH = H - LY0
geo = json.load(open(os.environ.get('COAST', '/tmp/claude-0/s/504754327388/scratchpad/issue005/geo/iceland_250m.geojson')))['geometry']
lat0, lat1 = 64.02, 63.22
kmpm = (lat0 - lat1) * 110.57 / LH                # km a millimetre
lonc = -20.55; cosl = math.cos(math.radians(63.6))
def g(lon, lat): return (W / 2 + (lon - lonc) * cosl * 111.32 / kmpm, LY0 + (lat0 - lat) * 110.57 / kmpm)
o.append(f'<clipPath id="loc"><rect x="0" y="{LY0:.2f}" width="{W:.2f}" height="{LH:.2f}"/></clipPath>')
o.append(f'<g clip-path="url(#loc)"><rect x="0" y="{LY0:.2f}" width="{W:.2f}" height="{LH:.2f}" fill="#ffffff"/>')
for poly in geo['coordinates']:
    ring = poly[0]
    if max(q[1] for q in ring) < lat1 or min(q[1] for q in ring) > lat0 + 0.5: continue
    pts = [g(*q) for q in ring]
    if max(p[0] for p in pts) < -5 or min(p[0] for p in pts) > W + 5: continue
    o.append(f'<polygon points="{P(pts)}" fill="{SAND}" stroke="{INK}" stroke-width="0.25"/>')
hx, hy = g(-20.27, 63.43); tx, ty = g(-21.38, 63.856)
o.append(f'<path d="M {hx - 1.0:.2f} {hy - 1.2:.2f} Q {(hx + tx) / 2 + 2:.2f} {(hy + ty) / 2 + 3:.2f} {tx + 1.2:.2f} {ty + 1.0:.2f}" fill="none" stroke="{RED}" stroke-width="0.45" stroke-dasharray="1.2 0.8"/>')
o.append(f'<circle cx="{tx:.2f}" cy="{ty:.2f}" r="0.7" fill="{INK}"/>')
text(o, tx - 1.4, ty - 1.4, 'ÞORLÁKSHÖFN', size=1.9, anchor='end', fam='Oswald', weight=600, ls=0.3)
text(o, hx + 3.2, hy + 1.0, 'HEIMAEY', size=1.9, fam='Oswald', weight=600, ls=0.3)
sx, sy = g(-20.605, 63.303); o.append(f'<circle cx="{sx:.2f}" cy="{sy:.2f}" r="0.55" fill="{INK}"/>')
text(o, sx + 1.4, sy + 0.8, 'Surtsey, page 5', size=1.85, italic=True, fill=SOFT)
mx, my = (hx + tx) / 2 - 1.5, (hy + ty) / 2 + 3.6
text(o, mx, my, 'the crossing,', size=1.9, anchor='end', italic=True, fill=RED)
text(o, mx, my + 2.4, 'night of 23 January', size=1.9, anchor='end', italic=True, fill=RED)
cx, cy = g(-19.15, 63.86); text(o, cx, cy, 'ICELAND', size=2.6, anchor='middle', fam='Oswald', weight=600, ls=1.2, fill=SOFT)
o.append('</g>')
o.append(f'<rect x="0" y="{LY0:.2f}" width="{W:.2f}" height="{LH:.2f}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
# 20 km scale in the locator
L20 = 20 / kmpm; bx, by = W - L20 - 4, H - 3.2
o.append(f'<rect x="{bx:.2f}" y="{by:.2f}" width="{L20:.2f}" height="0.7" fill="{INK}"/>')
text(o, bx + L20 / 2, by - 0.9, '20 km', size=1.8, anchor='middle', fam='Oswald')
finish(o, sys.argv[1], 'heimaey_map')
