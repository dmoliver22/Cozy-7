"""Issue 006 · page 2 · the Bay of Naples from the space station, turned north-up, with the admiral's course drawn on it.
Base: NASA photograph iss067e010622 (ISS Expedition 67, 12 April 2022; public domain), resampled north-up over 13.98–14.60 E,
40.645–40.865 N by scratchpad scripts bay_fit.py and bay_northup.py, which fit the Natural Earth coast to the photo's shoreline
(median miss under 2 px). Places: Herculaneum's excavation pit and Vesuvius's crater are visible in the photo and sit where the fit puts
them; Pompeii and Stabiae (the Varano villas) are placed by coordinates. The course is our sketch from Pliny's letter VI.16, which names
no course: Misenum, towards the shore below the mountain, turned by the shallows and the falling stones, then with the wind to Stabiae.
Run: BASE=<bay_base.png> python3 p02_bay.py out.svg ; render.mjs out.svg 206.67 109.16 out.png"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import INK, RED, SOFT, CRUMB, text, finish

BASE = os.environ['BASE']; OUT = sys.argv[1]
LON0, LON1, LAT0, LAT1 = 13.98, 14.60, 40.645, 40.865
KX = 111.32 * math.cos(math.radians(40.7)); KY = 110.57
WKM, HKM = (LON1 - LON0) * KX, (LAT1 - LAT0) * KY
W = 206.67; H = round(W * HKM / WKM, 2); MM = W / WKM          # mm per km
def at(lat, lon): return ((lon - LON0) * KX * MM, (LAT1 - lat) * KY * MM)

o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Newsreader" fill="{INK}" stroke-linecap="round" stroke-linejoin="round">',
     f'<image x="0" y="0" width="{W}" height="{H}" preserveAspectRatio="none" href="file://{BASE}"/>']

def label(x, y, s, size=3.1, anchor='start', fill='#fff', halo=INK, weight=500, ls=0.35, fam='Oswald', italic=False, hw=0.7):
    text(o, x, y, s, size, anchor, fam, weight, fill, italic=italic, ls=ls, halo=halo, hw=hw)
def dot(x, y, r=1.0):
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r + 0.35:.2f}" fill="{INK}"/><circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="#fff"/>')

mis = at(40.7870, 14.0830); her = at(40.8060, 14.3480); pom = at(40.7490, 14.4850); sta = at(40.7040, 14.4930)
ves = (1877 / 2616 * W, 223 / 2616 * W)       # the crater, as it shows in the photograph

# the course: a smooth curve through our sketch points
pts = [mis, at(40.768, 14.150), at(40.762, 14.250), at(40.772, 14.330), at(40.752, 14.383), at(40.722, 14.430), (sta[0] - 2.2, sta[1] - 0.6)]
def catmull(p, n=14):
    p = [p[0]] + p + [p[-1]]; out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for j in range(n):
            t = j / n; t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2 + (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3) for k in (0, 1)))
    out.append(p[-2]); return out
c = catmull(pts)
d = 'M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in c)
o.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="1.5" stroke-opacity="0.85"/>')
o.append(f'<path d="{d}" fill="none" stroke="{RED}" stroke-width="0.85" stroke-dasharray="2.4 1.3"/>')
(xa, ya), (xb, yb) = c[-3], c[-1]; ang = math.atan2(yb - ya, xb - xa)
def rot(dx, dy): return (xb + dx * math.cos(ang) - dy * math.sin(ang), yb + dx * math.sin(ang) + dy * math.cos(ang))
o.append(f'<polygon points="{" ".join(f"{x:.2f},{y:.2f}" for x, y in (rot(1.2, 0), rot(-2.4, -1.6), rot(-2.4, 1.6)))}" fill="{RED}" stroke="#fff" stroke-width="0.3"/>')
# where he was turned away from the shore
tx, ty = at(40.772, 14.330)
o.append(f'<g stroke="{RED}" stroke-width="0.7"><line x1="{tx - 1.4:.2f}" y1="{ty - 1.4:.2f}" x2="{tx + 1.4:.2f}" y2="{ty + 1.4:.2f}"/><line x1="{tx - 1.4:.2f}" y1="{ty + 1.4:.2f}" x2="{tx + 1.4:.2f}" y2="{ty - 1.4:.2f}"/></g>')
label(tx - 1.5, ty - 7.4, 'Shallows and falling stones', 2.6, 'end', fam='Newsreader', weight=500, ls=0, italic=True)
label(tx - 1.5, ty - 4.1, 'bar the shore: he turns south', 2.6, 'end', fam='Newsreader', weight=500, ls=0, italic=True)
label(at(40.760, 14.140)[0], at(40.760, 14.140)[1] + 7.5, 'THE ADMIRAL’S COURSE, AS THE LETTER TELLS IT', 2.5, 'start', fill='#fff', ls=0.4)

# places
dot(*mis); label(mis[0] - 0.5, mis[1] + 5.2, 'MISENUM', 3.4, 'middle'); label(mis[0] - 0.5, mis[1] + 8.6, 'the fleet’s base; the nephew stays', 2.5, 'middle', fam='Newsreader', weight=500, ls=0, italic=True)
dot(*her); label(her[0] - 2.0, her[1] - 2.4, 'HERCULANEUM', 3.1, 'end')
dot(*pom); label(pom[0] + 2.2, pom[1] + 1.1, 'POMPEII', 3.1, 'start')
dot(*sta); label(sta[0] + 2.2, sta[1] + 1.1, 'STABIAE', 3.1, 'start'); label(sta[0] + 2.2, sta[1] + 4.4, 'he dies on the shore', 2.5, 'start', fam='Newsreader', weight=500, ls=0, italic=True)
label(ves[0] + 4.5, ves[1] + 1.2, 'VESUVIUS', 3.4, 'start')
o.append(f'<line x1="{ves[0] + 1.6:.2f}" y1="{ves[1] + 0.2:.2f}" x2="{ves[0] + 4.0:.2f}" y2="{ves[1] + 0.2:.2f}" stroke="#fff" stroke-width="0.35"/>')
nx, ny = at(40.845, 14.255); label(nx, ny, 'NEAPOLIS', 2.8, 'middle', fill=CRUMB, ls=0.5); label(nx, ny + 3.0, 'Naples', 2.4, 'middle', fill=CRUMB, fam='Newsreader', weight=500, ls=0, italic=True)
bx, by = at(40.70, 14.22); label(bx, by, 'THE BAY OF NAPLES', 3.0, 'middle', fill=CRUMB, ls=1.2, halo=None)
label(10.0, 57.5, 'Procida', 2.5, 'middle', fill=CRUMB, fam='Newsreader', weight=500, ls=0, italic=True)

# north arrow and scale
ax, ay = W - 6.0, H - 15.0
o.append(f'<polygon points="{ax:.2f},{ay - 4.5:.2f} {ax + 1.6:.2f},{ay + 0.8:.2f} {ax:.2f},{ay - 0.4:.2f} {ax - 1.6:.2f},{ay + 0.8:.2f}" fill="#fff" stroke="{INK}" stroke-width="0.25"/>')
label(ax, ay - 5.6, 'N', 2.6, 'middle')
L = 10 * MM; sx, sy = W - 12.0 - L, H - 5.0
o.append(f'<rect x="{sx - 0.4:.2f}" y="{sy - 1.0:.2f}" width="{L + 0.8:.2f}" height="2.0" fill="{INK}"/>')
o.append(f'<rect x="{sx:.2f}" y="{sy - 0.6:.2f}" width="{L / 2:.2f}" height="1.2" fill="#fff"/><rect x="{sx + L / 2:.2f}" y="{sy - 0.6:.2f}" width="{L / 2:.2f}" height="1.2" fill="{INK}"/>')
label(sx, sy - 2.2, '0', 2.3, 'middle'); label(sx + L, sy - 2.2, '10 KM', 2.3, 'middle')

finish(o, OUT, 'p02_bay')
print('H', H)
