"""Page 7. The same right hand, raised to swear, in a suit sleeve: once in black, once in red. A hand made of soft solid shapes, lit from the left and drawn as lines that swell in the shade, like the T-shirt on page 13.
It is nobody's hand. 100 x 150 mm. n07_hands.py <black.svg> <red.svg>"""
import sys, math
import numpy as np
from scipy.ndimage import gaussian_filter as gf, map_coordinates as mc
from skimage import measure
W, H, q = 100.0, 150.0, 6; nx, ny = int(W * q), int(H * q); X, Y = np.meshgrid((np.arange(nx) + .5) / q, (np.arange(ny) + .5) / q); INK, RED, WHITE = '#141211', '#B5121B', '#ffffff'
def smax(a, b, k): h = np.clip(.5 + .5 * (a - b) / k, 0, 1); return b * (1 - h) + a * h + k * h * (1 - h)
def cap(P, R, zz):                                             # a limb through points: its height above the page, -9 outside
    best = np.full_like(X, -9.0)
    for (p, r0, z0), (s, r1, z1) in zip(list(zip(P, R, zz)), list(zip(P, R, zz))[1:]):
        dx, dy = s[0] - p[0], s[1] - p[1]; t = np.clip(((X - p[0]) * dx + (Y - p[1]) * dy) / (dx * dx + dy * dy), 0, 1); d = np.hypot(X - p[0] - t * dx, Y - p[1] - t * dy); r = r0 + (r1 - r0) * t; best = np.maximum(best, np.where(d < r, z0 + (z1 - z0) * t + .8 * np.sqrt(np.clip(r * r - d * d, 0, None)), -9))
    return best
# fingers up, close together: index, middle, ring, little (left to right: little on the left, for a right palm seen from the front)
F = {'little': ([(27.5, 62), (24.6, 47), (23.4, 38), (23.0, 30.6)], (5.4, 5.0, 4.7, 4.0)), 'ring': ([(38.0, 57), (36.4, 38), (35.8, 25), (35.7, 15.6)], (6.0, 5.6, 5.3, 4.5)), 'middle': ([(50.0, 55), (49.8, 34), (49.9, 20), (50.2, 9.4)], (6.4, 5.9, 5.5, 4.7)), 'index': ([(61.6, 58), (63.2, 39), (64.0, 26.4), (64.4, 17.4)], (6.2, 5.8, 5.4, 4.5))}
h = np.full_like(X, -9.0)
fing = [cap(P, R, (3.0, 2.6, 2.2, 1.4)) for P, R in F.values()]
# the palm: a slab with rounded edges, the heel of the thumb and the heel of the little finger
def slab(poly, r, z):
    d = np.full_like(X, 1e9); V = np.array(poly, float); ins = np.zeros(X.shape, bool)
    for a, b in zip(V, np.roll(V, -1, 0)):
        t = np.clip(((X - a[0]) * (b[0] - a[0]) + (Y - a[1]) * (b[1] - a[1])) / ((b - a) ** 2).sum(), 0, 1); d = np.minimum(d, np.hypot(X - a[0] - t * (b[0] - a[0]), Y - a[1] - t * (b[1] - a[1]))); ins ^= ((a[1] > Y) != (b[1] > Y)) & (X < (b[0] - a[0]) * (Y - a[1]) / (b[1] - a[1] + 1e-9) + a[0])
    e = np.where(ins, r + 0 * d, np.clip(r - d, 0, None)); return np.where(ins | (d < r), z + .8 * np.sqrt(np.clip(r * r - np.where(ins, np.clip(r - np.minimum(d, r) * 0 - r, 0, r), d) ** 2, 0, None)) * 1.0, -9)
palm = slab([(29.5, 61), (39, 58), (50, 57), (60, 60), (63.4, 74), (60.5, 88), (55, 98), (35, 98), (29.6, 86), (27.6, 72)], 6.0, 1.6)
bump = lambda cx, cy, a, b, r, z: z * np.exp(-(((X - cx) * math.cos(r) + (Y - cy) * math.sin(r)) / a) ** 2 - ((-(X - cx) * math.sin(r) + (Y - cy) * math.cos(r)) / b) ** 2)
palm = palm + (palm > -8) * (bump(57.5, 85, 9.5, 14, .30, 3.4) + bump(33.5, 86, 7.5, 14, -.1, 2.0) + bump(47, 66, 20, 4.4, .02, 1.3) - bump(45, 80, 8, 10, 0, 1.8))
thumb = cap([(61, 88), (70.5, 74), (77.6, 62.6), (81.4, 53.4)], (8.4, 7.4, 6.2, 5.0), (2.0, 2.6, 2.6, 1.8)); wrist = cap([(45.4, 96), (45.4, 118)], (15.0, 14.4), (-4.0, -4.2))
h = palm
for f in fing: h = np.where((f > -8) & (h > -8), smax(f, h, 1.3), np.maximum(f, h))
h = np.where((thumb > -8) & (h > -8), smax(thumb, h, 2.2), np.maximum(thumb, h)); h = np.where((wrist > -8) & (h > -8), smax(wrist, h, 2.4), np.maximum(wrist, h))
ins = gf((h > -8).astype(float), .38 * q) > .5; h = np.where(ins & (h < -8), -3.0, h); w = gf(ins.astype(float), .9 * q) + 1e-6; hs = np.where(ins, gf(np.where(ins, h, 0), .9 * q) / w, 0)
rng = np.random.default_rng(2)
def tone_of(hh, m, k=1.0):
    gy, gx = np.gradient(np.where(m, hh, -2.0) if k else hh, 1 / q); n = 1 / np.sqrt(1 + gx ** 2 + gy ** 2); L = np.array([-.60, -.42, .68]); l = (-gx * L[0] - gy * L[1] + L[2]) * n; occ = np.clip((gf(np.where(m, hh, 0), 2.6 * q) - hh) / 3.2, 0, .5); return np.clip((.90 - l) / .95, 0, 1) ** 1.05 + occ
dark = np.clip(tone_of(hs, ins) + .10, .10, 1)
def contour(F_, lev=0.0, tol=.08):
    s = ''
    for c in measure.find_contours(np.pad(F_, 1, constant_values=-5.), lev):
        if len(c) < 40: continue
        c = measure.approximate_polygon(c, tol * q); s += 'M' + ' '.join(f'{(p[1] - .5) / q:.2f},{(p[0] - .5) / q:.2f}' for p in c) + 'Z'
    return s
def threads(field, m, dk, pitch):                              # the engraver's lines
    P = []; mf = gf(m.astype(float), .5)
    for lev in np.arange(field[m].min() - pitch, field[m].max() + pitch, pitch):
        for c in measure.find_contours(field, lev):
            c = c[::3]
            if len(c) < 6: continue
            yy, xx = c[:, 0], c[:, 1]; w_ = pitch * .90 * mc(dk, [yy, xx], order=1); w_ = np.where((mc(mf, [yy, xx], order=1) > .55) & (w_ > .08), w_, 0); tx, ty = np.gradient(xx), np.gradient(yy); l = np.hypot(tx, ty) + 1e-6; i = 0
            while i < len(w_):
                if w_[i] <= 0: i += 1; continue
                j = i
                while j < len(w_) and w_[j] > 0: j += 1
                if j - i > 3:
                    e = np.minimum(1, np.minimum(np.arange(j - i) + .3, np.arange(j - i)[::-1] + .3) / 3); g = w_[i:j] * e / 2; ax, ay = (xx[i:j] + .5) / q, (yy[i:j] + .5) / q; nxn, nyn = -ty[i:j] / l[i:j], tx[i:j] / l[i:j]
                    P.append('M' + ' '.join(f'{u:.2f},{v:.2f}' for u, v in zip(ax + nxn * g, ay + nyn * g)) + ' L' + ' '.join(f'{u:.2f},{v:.2f}' for u, v in zip((ax - nxn * g)[::-1], (ay - nyn * g)[::-1])) + 'Z')
                i = j
    return ''.join(P)
EDGE = contour(gf(ins.astype(float), .30 * q) - .5)
def draw(col, out):
    o = []; a = o.append; ln = lambda p, w_: a(f'<path d="{p}" fill="none" stroke="{col}" stroke-width="{w_}" stroke-linecap="round" stroke-linejoin="round"/>')
    a(f'<path d="{EDGE}" fill="{WHITE}"/><path d="{threads(Y + .62 * hs, ins, dark, 1.18)}" fill="{col}"/>')
    # the creases of the palm and of the fingers
    for p, w_ in (('M66.4,71C60,68 54,68 48,71C43,74 38,75 31.4,72', .75), ('M67,76C59,74 52,79 49.6,88C48.8,92 48.6,95 48.8,99', .85), ('M64,65.4C58,63 47,63.4 40,65.6', .45),
                  ('M58.2,38.2C61,39.4 65.6,39.4 68.6,38', .5), ('M59.2,26.6C61.6,27.6 66,27.6 68.8,26.4', .45), ('M44.4,33.6C47,34.8 52.4,34.8 55.2,33.6', .5), ('M44.8,20.6C47.4,21.6 52.4,21.6 55,20.6', .45), ('M31.2,37.8C33.6,39 39,39 41.6,37.8', .5), ('M31,25.2C33.4,26.2 38.2,26.2 40.6,25.2', .45), ('M20.2,47.4C22.2,48.4 27,48.2 29,47', .5), ('M19.2,38.2C21.2,39.2 25.6,39 27.6,38', .45), ('M72.6,60.6C74.8,62.6 79,64.6 82.6,64.8', .5)): ln(p, w_)
    ln(EDGE, .85)
    # the shirt cuff, and the sleeve of a suit
    a(f'<path d="M27.6,110 C38,113.4 54,113.4 64.4,109.4 L66.4,123 C54,127.4 37,127.4 25.4,123.4 Z" fill="{WHITE}" stroke="{col}" stroke-width=".85" stroke-linejoin="round"/>'); ln('M28.4,113.4C39,116.6 54,116.6 64.6,112.8', .35)
    a(f'<path d="M22.6,119.6 C36,124.6 57,124.6 70.6,118.8 L77.4,151 L13.6,151 Z" fill="{col}" stroke="{col}" stroke-width=".85"/>')
    for x, y in ((66.8, 126.6), (68.2, 133.2), (69.6, 139.8)): a(f'<circle cx="{x}" cy="{y}" r="1.75" fill="none" stroke="{WHITE}" stroke-width=".55"/><circle cx="{x}" cy="{y}" r=".4" fill="{WHITE}"/>')
    ln('', 0); a(f'<path d="M61.6,122.8L68,151M22,124C36,128.6 56,128.6 62.4,126.6" fill="none" stroke="{WHITE}" stroke-width=".5"/>')
    open(out, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:g}mm" height="{H:g}mm" viewBox="0 0 {W:g} {H:g}">' + ''.join(x for x in o if 'd=""' not in x) + '</svg>')
draw(INK, sys.argv[1]); draw(RED, sys.argv[2])
