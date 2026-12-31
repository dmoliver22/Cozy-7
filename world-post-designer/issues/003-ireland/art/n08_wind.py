"""Pages 8 and 9: Ireland drawn in wind, 6-7 January 1839.
python3 -P art/n08_wind.py <geo dir> images      reads art/n08_boxes.json (the space each text takes), writes n08-wind-L.svg, n08-wind-R.svg and art/n08_places_mm.json
Every line is a streamline of a true ideal flow: the stream function is harmonic, its curves circle a low that lies above the page, and every text is an obstacle,
so the wind goes round each story as it would round a house. No coast is drawn: the lines swell where they cross land.
Land: Natural Earth 1:10m (public domain). One land, no borders."""
import json, math, sys, os
import numpy as np
from scipy.sparse import lil_matrix, csr_matrix, coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.ndimage import gaussian_filter, map_coordinates
from shapely.geometry import shape, box, Point, Polygon
from shapely.ops import unary_union
from shapely import transform, contains_xy
from skimage.measure import find_contours
G, OUT = sys.argv[1], sys.argv[2]; HERE = os.path.dirname(os.path.abspath(__file__))
INK, CREAM, RED = '#141211', '#faf4e6', '#B5121B'
W, H, Y0 = 664.0, 447.0, 18.0
CFG = json.load(open(os.path.join(HERE, 'n08_boxes.json'))); ENT = json.load(open(os.path.join(HERE, 'n08_entries.json')))
CFG['boxes'] = [ENT[k] for k in ('head', 'intro', 'pension', 'famine')] + [e['box'] for e in ENT['entries']]
LAT0, LON0, X0, YC, MMKM = CFG['lat0'], CFG['lon0'], CFG['x0'], CFG['y0'], CFG['mmkm']
def P(lat, lon): return (X0 + (lon - LON0) * 111.32 * math.cos(math.radians(53.4)) * MMKM, YC + (LAT0 - lat) * 111.2 * MMKM)
land = unary_union([shape(f['geometry']).buffer(0).intersection(box(-12, 49, 2, 60)) for f in json.load(open(f'{G}/ne_10m_admin_0_countries.geojson'))['features'] if shape(f['geometry']).intersects(box(-12, 49, 2, 60))])
L = transform(land, lambda c: np.array([P(y, x) for x, y in c]))
ireland = max((g for g in L.geoms if g.contains(Point(*P(53.4, -7.7)))), key=lambda g: g.area)
others = [g for g in L.geoms if g is not ireland]
isl = [g for g in others if P(0, -11)[0] < g.centroid.x < P(0, -5.45)[0] and g.centroid.y > P(55.6, 0)[1] and g.area > .6 and g.centroid.x < P(0,-5.6)[0]]
IRE = unary_union([ireland] + isl)
S = 1.0; PADX, PADY = 24, 14                                       # grid of 1 mm, a margin outside the frame
nx, ny = int((W + 2 * PADX) / S) + 1, int((H + 2 * PADY) / S) + 1
X = np.arange(nx) * S - PADX; Y = np.arange(ny) * S - PADY; XX, YY = np.meshgrid(X, Y)
for e in ENT['entries']:                                            # a number on the land, and the name beside it
    px, py = P(e['lat'], e['lon']); w = 5.6 + len(e['place']) * 2.55; e['at'] = [px, py]
    CFG['boxes'].append([px - 4 if e['side'] == 'r' else px + 4 - 4.2 - w, py - 3.6, w + 4.2, 7.2, 1.4])
cx, cy = CFG['low']                                                # the low, in mm, above the page
r = np.hypot(XX - cx, YY - cy); R0 = np.hypot(W / 2 - cx, H / 2 - cy)
base = R0 * np.log(r / R0)                                         # harmonic; about 1 mm of psi to 1 mm of paper in the middle
obs = np.zeros((ny, nx), int); shapes = []
for k, b in enumerate(CFG['boxes'], 1):
    x, y, w, h = b[:4]; g = box(x, y, x + w, y + h).buffer(b[4] if len(b) > 4 else 2.6, 12); shapes.append(g)
    obs[contains_xy(g, XX, YY)] = k
K = len(shapes); idx = -np.ones((ny, nx), int); free = obs == 0
free[[0, -1], :] = False; free[:, [0, -1]] = False
idx[free] = np.arange(free.sum()); n = free.sum()
rows, cols, vals = [], [], []; rhs = np.zeros(n + K)
jj, ii = np.nonzero(free); me = idx[jj, ii]
rows.append(me); cols.append(me); vals.append(np.full(n, 4.0))
for dj, di in ((1, 0), (-1, 0), (0, 1), (0, -1)):
    a, b = jj + dj, ii + di; f = free[a, b]; o = obs[a, b] > 0
    rows.append(me[f]); cols.append(idx[a, b][f]); vals.append(np.full(f.sum(), -1.0))
    rows.append(me[o]); cols.append(n + obs[a, b][o] - 1); vals.append(np.full(o.sum(), -1.0))
    e = ~f & ~o; np.add.at(rhs, me[e], base[a, b][e])
    # no circulation round an obstacle: the sum of the differences over its edge is nothing
    rows.append(n + obs[a, b][o] - 1); cols.append(me[o]); vals.append(np.full(o.sum(), -1.0))
    rows.append(n + obs[a, b][o] - 1); cols.append(n + obs[a, b][o] - 1); vals.append(np.full(o.sum(), 1.0))
A = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n + K, n + K)).tocsr()
from scipy.sparse.linalg import cg, LinearOperator, spilu
if n < 400000:
    sol = spsolve(A.tocsc(), rhs)
psi = base.copy(); psi[free] = sol[:n]
for k in range(1, K + 1): psi[obs == k] = sol[n + k - 1]
gy, gx = np.gradient(psi, S); speed = np.hypot(gx, gy)
STEP = CFG.get('step', 2.3)
mask = contains_xy(IRE, XX, YY).astype(float)
# finer mask for the swell
fs = 4; Xf = np.arange((nx - 1) * fs + 1) * S / fs - PADX; Yf = np.arange((ny - 1) * fs + 1) * S / fs - PADY
XXf, YYf = np.meshgrid(Xf, Yf); M = gaussian_filter(contains_xy(IRE, XXf, YYf).astype(np.float32), CFG.get('soft', .55) * fs)
hard = unary_union(shapes).buffer(-.35); frame = box(0, 0, W, H)
def smp(a, x, y, f=1): return map_coordinates(a, [(np.asarray(y) + PADY) / S * f, (np.asarray(x) + PADX) / S * f], order=1, mode='nearest')
SEA, LAND = CFG.get('sea', .14), CFG.get('land', .5)
rng = np.random.default_rng(6)
paths = []; lo, hi = psi.min(), psi.max()
for m, v in enumerate(np.arange(math.floor(lo / STEP) * STEP, hi, STEP)):
    for c in find_contours(psi, v):
        x, y = c[:, 1] * S - PADX, c[:, 0] * S - PADY
        if len(x) < 12: continue
        d = np.concatenate([[0], np.cumsum(np.hypot(np.diff(x), np.diff(y)))])
        if d[-1] < 14: continue
        t = np.arange(0, d[-1], .8); x, y = np.interp(t, d, x), np.interp(t, d, y)
        x, y = [np.concatenate([[q[0]], np.convolve(q, [.25, .5, .25], 'valid'), [q[-1]]]) for q in (x, y)]
        s = np.maximum(smp(speed, x, y), .12); gap = np.minimum(STEP / s, STEP * 1.7)
        land_ = np.clip(smp(M, x, y, fs), 0, 1); land_ = land_ * land_ * (3 - 2 * land_)
        # gusts: the thin lines over the sea breathe, and a few give out
        g = .5 + .5 * np.sin(t * .021 + rng.uniform(0, 6.3)) * np.sin(t * .0083 + rng.uniform(0, 6.3))
        w = gap * (SEA * (.55 + .9 * g) + (LAND - SEA * .9) * land_); w = np.clip(w, .25, 2.6)
        need = np.where(gap >= CFG.get('open', .98), 1, np.where(gap >= CFG.get('open', .98) / 2, 2, 4))      # where the lines crowd, every second one stops: newsprint fills in
        ins = (m % need != 0) | contains_xy(hard, x, y) | (x < -1) | (x > W + 1) | (y < -1) | (y > H + 1)
        tx, ty = np.gradient(x), np.gradient(y); q = np.hypot(tx, ty) + 1e-9; nxn, nyn = -ty / q, tx / q
        run = []
        for i in range(len(x) + 1):
            if i < len(x) and not ins[i]: run.append(i); continue
            if len(run) > 14:
                a = np.array(run); k = len(a); taper = np.ones(k); e = min(12, k // 3)
                if x[a[0]] > 0.5 and x[a[0]] < W - .5: taper[:e] = np.linspace(.15, 1, e)
                if x[a[-1]] > .5 and x[a[-1]] < W - .5: taper[-e:] = np.minimum(taper[-e:], np.linspace(1, .15, e))
                ww = w[a] * taper / 2
                up = np.c_[x[a] + nxn[a] * ww, y[a] + nyn[a] * ww]; dn = np.c_[x[a] - nxn[a] * ww, y[a] - nyn[a] * ww][::-1]
                paths.append(np.r_[up, dn])
            run = []
def svg(x0, w=322):
    o = []
    for p in paths:
        if p[:, 0].max() < x0 - 1 or p[:, 0].min() > x0 + w + 1: continue
        g = Polygon(p); g = (g if g.is_valid else g.buffer(0)).intersection(box(x0, 0, x0 + w, H)).simplify(.03)
        for h in ([g] if g.geom_type == 'Polygon' else getattr(g, 'geoms', [])):
            if h.geom_type != 'Polygon' or h.area < .3: continue
            for ringc in [h.exterior] + list(h.interiors):
                o.append('M' + 'L'.join(f'{a - x0:.2f} {b:.2f}' for a, b in ringc.coords) + 'Z')
    dots = ''.join(f'<circle cx="{e["at"][0] - x0:.2f}" cy="{e["at"][1]:.2f}" r="3.7" fill="{RED}"/>' for e in ENT['entries'] if x0 - 5 < e['at'][0] < x0 + w + 5)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 447" width="{w}mm" height="447mm"><path fill="{CREAM}" fill-rule="evenodd" d="{"".join(o)}"/>{dots}</svg>'
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for s, x0 in (('L', 10), ('R', 332)): open(f'{OUT}/n08-wind-{s}.svg', 'w').write(svg(x0))
    json.dump({e['place']: [round(a, 1) for a in e['at']] for e in ENT['entries']}, open(os.path.join(HERE, 'n08_places_mm.json'), 'w'), indent=0)
    print(len(paths), 'lines;', K, 'obstacles; Ireland', [round(v) for v in IRE.bounds], {s: os.path.getsize(f'{OUT}/n08-wind-{s}.svg') // 1024 for s in 'LR'}, 'K')
