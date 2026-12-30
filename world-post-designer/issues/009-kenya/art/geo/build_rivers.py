"""Issue 009: approximate courses for the rivers Natural Earth's 1:10m file leaves out (Athi-Galana, Tsavo, Mara, Turkwel,
Kerio), and the railway of 1901, from GeoNames points (CC BY 4.0).
Method: GeoNames gives a stream the position of its mouth, so the mouths of a river's tributaries lie strung along the river.
The path that hops along them with the smallest sum of squared hops follows the valley. Good to a few kilometres: enough for a
wall map at 1:2,700,000, and the map says "courses approximate".
Args: KE.txt out.geojson"""
import sys, json, heapq, math
import numpy as np
from scipy.spatial import cKDTree
src, out = sys.argv[1:3]
S = []
for l in open(src, encoding='utf-8'):
    r = l.rstrip('\n').split('\t')
    if r[7] in ('STM', 'STMI', 'STMX', 'STMM', 'FLLS', 'FORD', 'BDG', 'RPDS'):
        S.append((float(r[5]), float(r[4]), float(r[16]) if r[16] not in ('', '-9999') else np.nan, r[1]))
XY = np.array([(a, b) for a, b, *_ in S]); H = np.array([s[2] for s in S])
def path(points, corridor):
    """points: anchors (lon, lat) from source to mouth; corridor: half-width in degrees round the anchor polyline."""
    P = np.array(points)
    def dseg(p):
        d = 9
        for a, b in zip(P[:-1], P[1:]):
            t = np.clip(np.dot(p - a, b - a) / np.dot(b - a, b - a), 0, 1); d = min(d, np.hypot(*(p - a - t * (b - a))))
        return d
    keep = [i for i, p in enumerate(XY) if dseg(p) < corridor]
    N = np.vstack([XY[keep], P]); h = np.r_[H[keep], [np.nan] * len(P)]; T = cKDTree(N); n0 = len(keep)
    res = []
    for k in range(len(P) - 1):
        s, g = n0 + k, n0 + k + 1
        dist, prev, q = {s: 0}, {}, [(0, s)]
        while q:
            d, u = heapq.heappop(q)
            if u == g: break
            if d > dist[u]: continue
            for v in T.query_ball_point(N[u], 1.2):
                if v == u: continue
                L = np.hypot(*(N[v] - N[u])); c = L ** 1.8
                if not (np.isnan(h[u]) or np.isnan(h[v])) and h[v] > h[u] + 40: c *= 1 + (h[v] - h[u]) / 60      # rivers run down
                if d + c < dist.get(v, 1e9): dist[v] = d + c; prev[v] = u; heapq.heappush(q, (d + c, v))
        seg = [g]
        while seg[-1] != s: seg.append(prev[seg[-1]])
        res += [tuple(N[i]) for i in seg[::-1]][(1 if res else 0):]
    # one pass of corner cutting, so the line reads as water and not as wire
    for _ in range(2):
        c = [res[0]]
        for a, b in zip(res[:-1], res[1:]):
            c += [(a[0]*.75 + b[0]*.25, a[1]*.75 + b[1]*.25), (a[0]*.25 + b[0]*.75, a[1]*.25 + b[1]*.75)]
        res = c + [res[-1]]
    return res
R = {
 'Athi': ([(36.978, -1.456), (37.157, -1.200), (37.253, -1.077), (37.85, -1.55), (38.05, -1.95), (38.5193, -2.9768)], 0.22),
 'Galana': ([(38.5193, -2.9768), (38.6952, -3.0403), (39.3, -3.05), (40.1458, -3.1662)], 0.16),
 'Tsavo': ([(37.72, -3.05), (38.4585, -2.9978), (38.5193, -2.9768)], 0.10),
 'Mara': ([(35.60, -0.75), (35.35, -1.02), (35.035, -1.225), (35.02, -1.545)], 0.12),
 'Turkwel': ([(34.75, 1.35), (35.30, 1.95), (35.60, 3.12), (36.1661, 3.0577)], 0.16),
 'Kerio': ([(35.636, 0.477), (35.75, 1.2), (36.0, 2.0), (36.1721, 2.9897)], 0.16),
}
F = []
for nm, (pts, w) in R.items():
    p = path(pts, w); F.append({'type': 'Feature', 'properties': {'name': nm, 'kind': 'river'}, 'geometry': {'type': 'LineString', 'coordinates': p}}); print(nm, len(p))
RAIL = [(39.66, -4.055), (39.5498, -3.9643), (39.4746, -3.8626), (39.3853, -3.8123), (39.2637, -3.7947), (39.0302, -3.7233), (38.5561, -3.3961), (38.4585, -2.9978),
        (38.1669, -2.6899), (37.9663, -2.4094), (37.8187, -2.2781), (37.5917, -2.1579), (37.4720, -2.0803), (37.3721, -2.0204), (37.2567, -1.9576), (37.1624, -1.9001),
        (37.1505, -1.8122), (37.1320, -1.7395), (36.9783, -1.4563), (36.8281, -1.2920), (36.6421, -1.1136), (36.6187, -1.0097), (36.5833, -0.9167), (36.4326, -0.7138),
        (36.3185, -0.5040), (36.1565, -0.4894), (36.0723, -0.3072), (35.9445, -0.3302), (35.7319, -0.2485), (35.6932, -0.1607), (35.5936, -0.1655), (35.4674, -0.1998),
        (35.3431, -0.2047), (35.2656, -0.1811), (35.1965, -0.1582), (35.1167, -0.1000), (35.0482, -0.0773), (34.7617, -0.1022)]
F.append({'type': 'Feature', 'properties': {'name': 'Uganda Railway, Mombasa to Port Florence (Kisumu), 1896-1901, through its stations', 'kind': 'rail'}, 'geometry': {'type': 'LineString', 'coordinates': RAIL}})
json.dump({'type': 'FeatureCollection', 'features': F}, open(out, 'w'))
