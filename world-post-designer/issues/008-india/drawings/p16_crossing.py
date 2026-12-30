"""Issue 008 · page 16: Malindi to Calicut, 1498. The Arabian Sea with land and no frontiers, and da Gama's crossing.
Sources: E. G. Ravenstein, A Journal of the First Voyage of Vasco da Gama (Hakluyt Society, 1898; Gutenberg #46440):
anchored off Melinde 14 April, sailed 24 April "with the pilot whom the king had given us" (pp. 40, 46); "after having seen
no land for twenty-three days, we sighted lofty mountains", Friday 18 May (p. 47); the pilot knew the mountains "above
Calecut", 20 May (pp. 47-48). Ravenstein's notes: "The African coast was kept in sight for a couple of days, after which the
vessels stood boldly across"; the land first sighted was "probably" Mount Eli (Dely), "about 16 miles to the north of
Cananor"; Melinde to Mount Eli, April 24 to May 18, 2,220 miles (his table). The course across is our sketch: the journal
gives none. Land: Natural Earth 1:10m countries (public domain), filled, with no frontiers drawn.
Usage: p16_crossing.py out.svg (SIZE=WxH in mm)."""
import json, math, os
from common import *

W, H, o = start('82x50')
o[2] = ''
NE = '/tmp/claude-0/s/504754327388/scratchpad/geo/ne_10m_admin_0_countries.geojson'

LON0, LON1, LAT1 = 36.0, 82.5, 20.5
KX = W / (LON1 - LON0)
KY = KX / math.cos(math.radians(7.0))
def pr(lat, lon): return (lon - LON0) * KX, (LAT1 - lat) * KY
LAT0 = LAT1 - H / KY

def rings():
    d = json.load(open(NE, encoding='utf-8'))
    for f in d['features']:
        g = f['geometry']
        polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
        for poly in polys:
            ring = poly[0]
            lons = [p[0] for p in ring]; lats = [p[1] for p in ring]
            if max(lons) < LON0 - 1 or min(lons) > LON1 + 1 or max(lats) < LAT0 - 1 or min(lats) > LAT1 + 1: continue
            pts, last = [], None
            for lo, la in ring:
                x, y = pr(la, lo)
                if last and abs(x - last[0]) + abs(y - last[1]) < 0.12: continue
                pts.append((x, y)); last = (x, y)
            xs = [q[0] for q in pts]; ys = [q[1] for q in pts]
            if len(pts) > 2 and (max(xs) - min(xs)) * (max(ys) - min(ys)) > 0.6: yield pts      # specks of islands left out

R = list(rings())
# coast: an ink line under the land, so frontiers between neighbours are covered by the fills and only the coast shows
for pts in R:
    o.append(f'<polygon points="{P(pts)}" fill="none" stroke="{SOFT}" stroke-width="0.5" stroke-linejoin="round"/>')
for pts in R:
    o.append(f'<polygon points="{P(pts)}" fill="{SAND}" stroke="{SAND}" stroke-width="0.22" stroke-linejoin="round"/>')

# the equator
y0 = pr(0, 0)[1]
o.append(f'<line x1="0" y1="{y0:.2f}" x2="{W:.2f}" y2="{y0:.2f}" stroke="{PALE}" stroke-width="0.25" stroke-dasharray="0.8 0.8"/>')
text(o, W - 1.4, y0 - 1.0, 'EQUATOR', 2.4, 'end', 'Oswald', 500, SOFT, ls=0.25)

malindi = pr(-3.22, 40.12)
coast2 = pr(-1.2, 41.9)          # a couple of days up the coast (sketch)
eli = pr(12.03, 75.22)            # Mount Eli (Ezhimala), the first land
calicut = pr(11.25, 75.78)

# the course: up the coast, then a long curve across (our sketch)
cx, cy = pr(4.5, 60.0)
path = f'M{malindi[0]:.2f},{malindi[1]:.2f} L{coast2[0]:.2f},{coast2[1]:.2f} Q{cx:.2f},{cy:.2f} {eli[0] - 0.9:.2f},{eli[1] + 0.2:.2f}'
o.append(f'<path d="{path}" fill="none" stroke="{RED}" stroke-width="0.75" stroke-dasharray="2.0 1.2" stroke-linecap="round"/>')
o.append(f'<path d="M{eli[0] - 0.4:.2f},{eli[1] + 0.3:.2f} Q{eli[0] + 0.6:.2f},{eli[1] + 1.4:.2f} {calicut[0] - 0.3:.2f},{calicut[1]:.2f}" fill="none" stroke="{RED}" stroke-width="0.55" stroke-dasharray="1.0 0.7"/>')
# an arrowhead pointing along the curve near its middle (t = 0.55)
def qpt(t, a, b, c): return ((1 - t) ** 2 * a[0] + 2 * (1 - t) * t * b[0] + t * t * c[0], (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * b[1] + t * t * c[1])
end = (eli[0] - 0.9, eli[1] + 0.2)
p1, p2 = qpt(0.55, coast2, (cx, cy), end), qpt(0.57, coast2, (cx, cy), end)
ang = math.atan2(p2[1] - p1[1], p2[0] - p1[0])
def rot(dx, dy): return p1[0] + dx * math.cos(ang) - dy * math.sin(ang), p1[1] + dx * math.sin(ang) + dy * math.cos(ang)
o.append(f'<polygon points="{P([rot(2.2, 0), rot(-0.8, -1.4), rot(-0.8, 1.4)])}" fill="{RED}"/>')

for (x, y), r in ((malindi, 0.75), (calicut, 0.75)):
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
o.append(f'<circle cx="{eli[0]:.2f}" cy="{eli[1]:.2f}" r="0.5" fill="{RED}"/>')

# the night of 29 April, five days out: the North Star again (Ravenstein, p. 47)
sx_, sy_ = qpt(0.16, coast2, (cx, cy), end)
star = ' '.join(f'{sx_ + (1.9 if k % 2 == 0 else 0.62) * math.sin(math.radians(k * 45)):.2f},{sy_ - (1.9 if k % 2 == 0 else 0.62) * math.cos(math.radians(k * 45)):.2f}' for k in range(8))
o.append(f'<circle cx="{sx_:.2f}" cy="{sy_:.2f}" r="2.7" fill="#fff"/><polygon points="{star}" fill="{RED}"/>')
text(o, sx_ + 3.4, sy_ + 5.9, '29 April', 3.0, 'start', 'Newsreader', 400, RED, italic=True, halo=True)
text(o, sx_ + 3.4, sy_ + 9.4, 'the North Star again', 3.0, 'start', 'Newsreader', 400, INK, italic=True, halo=True)

# labels
text(o, malindi[0] + 2.0, malindi[1] + 1.2, 'MALINDI', 3.2, 'start', 'Oswald', 600, INK, ls=0.3, halo=True)
text(o, malindi[0] + 2.0, malindi[1] + 4.9, 'sailed 24 April 1498', 3.0, 'start', 'Newsreader', 400, INK, italic=True, halo=True)
o.append(f'<line x1="{calicut[0]:.2f}" y1="{calicut[1] + 1.0:.2f}" x2="{calicut[0]:.2f}" y2="{calicut[1] + 11.0:.2f}" stroke="{INK}" stroke-width="0.25"/>')
text(o, calicut[0] - 1.0, calicut[1] + 9.6, 'CALICUT', 3.2, 'end', 'Oswald', 600, INK, ls=0.3, halo=True)
text(o, calicut[0] - 1.0, calicut[1] + 13.2, '20 May', 3.0, 'end', 'Newsreader', 400, INK, italic=True, halo=True)
text(o, eli[0] - 6.0, eli[1] - 4.4, 'MOUNT ELI, THE FIRST LAND', 3.0, 'end', 'Oswald', 500, RED, ls=0.25, halo=True)
text(o, eli[0] - 6.0, eli[1] - 0.8, '18 May', 3.0, 'end', 'Newsreader', 400, RED, italic=True, halo=True)

ax, ay = pr(7.5, 41.5)
text(o, ax, ay, 'AFRICA', 3.6, 'middle', 'Oswald', 500, SOFT, ls=1.0)
ix, iy = pr(17.6, 78.6)
text(o, ix, iy, 'INDIA', 3.6, 'middle', 'Oswald', 500, SOFT, ls=1.0)
sx, sy = pr(15.6, 62.0)
text(o, sx, sy, 'Arabian Sea', 3.6, 'middle', 'Newsreader', 400, SOFT, italic=True)

# the twenty-three days, along the open sea
u1, u2 = qpt(0.24, coast2, (cx, cy), end), qpt(0.74, coast2, (cx, cy), end)
aa = math.atan2(u2[1] - u1[1], u2[0] - u1[0])
mx, my = (u1[0] + u2[0]) / 2 + 3.0 * math.sin(aa), (u1[1] + u2[1]) / 2 - 3.0 * math.cos(aa)
text(o, mx, my, '“NO LAND FOR TWENTY-THREE DAYS”', 3.0, 'middle', 'Oswald', 600, RED, ls=0.3, rotate=round(math.degrees(aa), 1))
text(o, W - 1.4, H - 2.2, 'The course across is our sketch: the journal gives none.', 2.7, 'end', 'Newsreader', 400, SOFT, italic=True)

finish(o, os.sys.argv[1], 'p16-crossing')
