"""Page 6, step 2: the picture as ONE unbroken line, 91 metres long (half of five minutes of recording wire at 24 inches a second), laid back and forth. It swells where the picture is dark, and bends over the forms.
n06_line.py tone.npy z.npy out.svg"""
import sys, numpy as np
from scipy.ndimage import zoom, map_coordinates, gaussian_filter as gf
T = np.load(sys.argv[1]); Z = np.load(sys.argv[2]); W, H = 312.0, 206.0; GOAL = 91440.0; EDGE = 1.0
ny, nx = T.shape; mm = W / nx; f = lambda v: ('%.2f' % v).rstrip('0').rstrip('.')
f3 = lambda v: ('%.3f' % v).rstrip('0').rstrip('.')
Z = np.clip(Z, -1.6, 3) + 1.6; Z = gf(Z, 1.2 / mm); K = 1.5                                   # bend: how far a line rises where the form comes towards us, mm per unit
xs = np.arange(EDGE, W - EDGE + .01, .5)
def rows(n):
    p = (H - 2 * EDGE) / (n - 1); L = 0; R = []
    for i in range(n):
        y = EDGE + i * p; z = map_coordinates(Z, [np.full_like(xs, y / mm), xs / mm], order=1, mode='nearest')
        yy = np.clip(y - K * z + K * .25, .35, H - .35); R.append(yy); L += np.hypot(np.diff(xs), np.diff(yy)).sum() + (p * np.pi / 2 if i < n - 1 else 0)
    return p, R, L
lo, hi = 200, 640
while hi - lo > 1:
    m = (lo + hi) // 2
    if rows(m)[2] > GOAL: hi = m
    else: lo = m
n = lo; p, R, L = rows(n)
def rdp(pts, e):
    keep = np.zeros(len(pts), bool); keep[[0, -1]] = True; st = [(0, len(pts) - 1)]
    while st:
        a, b = st.pop()
        if b - a < 2: continue
        x0, y0 = pts[a]; x1, y1 = pts[b]; q = pts[a + 1:b]; d = np.abs(q[:, 1] - (y0 + (y1 - y0) * (q[:, 0] - x0) / (x1 - x0))); k = d.argmax()
        if d[k] > e: k += a + 1; keep[k] = True; st += [(a, k), (k, b)]
    return pts[keep]
o = []; gap0 = p
for i, yy in enumerate(R):
    t = map_coordinates(T, [yy / mm, xs / mm], order=1, mode='nearest')
    up = np.minimum(np.diff(np.vstack([R[max(i - 1, 0)], yy]), axis=0)[0], p * 1.6) if i else np.full_like(yy, p)
    g = np.clip(np.where(up > .05, up, p), .35, 1.5)                                            # the local distance between lines, so that a slope keeps its tone
    w = np.clip((1 - np.clip(t, 0, 1)**.80) * 1.0 * g, .11, max(.05, 1) * g * .96)
    w = np.convolve(np.pad(w, 1, mode='edge'), [.25, .5, .25], 'valid')
    top = rdp(np.stack([xs, yy - w / 2], 1), .018); bot = rdp(np.stack([xs, yy + w / 2], 1), .018)[::-1]
    o.append('M' + 'L'.join(f'{f3(a)},{f3(b)}' for a, b in np.vstack([top, bot])) + 'z')
ends = []
for i in range(n - 1):
    k = -1 if i % 2 == 0 else 0; x = xs[k]; y0, y1 = R[i][k], R[i + 1][k]; r = abs(y1 - y0) / 2; ends.append(f'M{f3(x)},{f3(y0)}A{f3(r)},{f3(r)} 0 0 {1 if k else 0} {f3(x)},{f3(y1)}')
k = -1 if (n - 1) % 2 == 0 else 0; tail = GOAL - L
open(sys.argv[3], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:g} {H:g}" width="{W:g}mm" height="{H:g}mm"><path fill="#141211" d="{"".join(o)}"/><path fill="none" stroke="#141211" stroke-width=".1" d="{"".join(ends)}"/></svg>')
print(n, 'passes, pitch', round(p, 3), 'mm; length', round(L / 1000, 2), 'm; left over', round(tail), 'mm; ends', 'right' if k else 'left', '; bytes', sum(map(len, o)))
