"""Page 6, step 1: two arms round a wire recorder, and a fiddle (an erhu) with its bow on the table in front, as smooth 3-D forms (signed distances), lit from one side. No face is shown. n06_man.py [width px] -> man_tone.npy, man_z.npy, man_tone.png in the current directory"""
import numpy as np, sys, multiprocessing as mp
from scipy.ndimage import gaussian_filter as gf, map_coordinates
S = int(sys.argv[1]) if len(sys.argv) > 1 else 624
W, H = 312.0, 206.0; nx, ny = S, int(S * H / W); mm = W / nx
X, Y = np.meshgrid((np.arange(nx) + .5) * mm, (np.arange(ny) + .5) * mm)
U = 56.0; CX, CY = 156, -20; x = (X - CX) / U; vy = (Y - CY) / U
TL = np.radians(24); ct, st = np.cos(TL), np.sin(TL)          # we look down on him a little
def sc(z): return vy * ct + z * st * -1, vy * st + z * ct      # view -> scene (y down, z towards us)
def smin(p, q, k): h = np.clip(.5 + .5 * (q - p) / k, 0, 1); return q * (1 - h) + p * h - k * h * (1 - h)
def smax(p, q, k): return -smin(-p, -q, k)
def cap(p3, p, q, r1, r2):
    X_, Y_, Z_ = p3; p = np.array(p, float); b = np.array(q, float) - p; bb = b @ b
    t = np.clip(((X_ - p[0]) * b[0] + (Y_ - p[1]) * b[1] + (Z_ - p[2]) * b[2]) / bb, 0, 1)
    return np.sqrt((X_ - p[0] - t * b[0])**2 + (Y_ - p[1] - t * b[1])**2 + (Z_ - p[2] - t * b[2])**2) - (r1 + (r2 - r1) * t)
def ell(p3, c, r):
    u, v, w = p3[0] - c[0], p3[1] - c[1], p3[2] - c[2]
    k0 = np.sqrt((u / r[0])**2 + (v / r[1])**2 + (w / r[2])**2); k1 = np.sqrt((u / r[0]**2)**2 + (v / r[1]**2)**2 + (w / r[2]**2)**2) + 1e-9
    return k0 * (k0 - 1) / k1
def box(p3, c, h, r):
    q = [np.abs(p3[i] - c[i]) - h[i] + r for i in range(3)]
    return np.sqrt(sum(np.maximum(a, 0)**2 for a in q)) + np.minimum(np.maximum(np.maximum(q[0], q[1]), q[2]), 0) - r
def cyl(p3, c, r, h):                                         # axis upright
    d = np.hypot(p3[0] - c[0], p3[2] - c[2]) - r; e = np.abs(p3[1] - c[1]) - h
    return np.minimum(np.maximum(d, e), 0) + np.hypot(np.maximum(d, 0), np.maximum(e, 0)) - .012
# the fiddle lies along the table, its drum to the right, its two pegs pointing away from us. FY, FZ: height and depth of the neck
FY, FZ = 2.36, 2.52; DX = 1.98
def neck(z):
    y, zz = sc(z); p = (x, y, zz)
    d = cap(p, (-2.42, FY, FZ), (DX + .1, FY, FZ), .040, .058)
    d = np.minimum(d, cap(p, (-2.42, FY, FZ), (-2.62, FY - .035, FZ - .10), .055, .030))                                   # the head of the neck, bent back
    for px in (-1.98, -1.66): d = np.minimum(d, cap(p, (px, FY, FZ + .10), (px, FY, FZ - .80), .034, .062)); d = np.minimum(d, ell(p, (px, FY, FZ - .80), (.075, .075, .15)))   # the pegs
    return np.minimum(d, box(p, (DX + .36, FY, FZ - .28), (.05, .30, .42), .04))                                            # the foot under the drum
def drum(z):
    y, zz = sc(z); a = np.arctan2(y - FY, x - DX); r = np.hypot(x - DX, y - FY); k = np.pi / 3; six = r * np.cos((a % k) - k / 2)
    d = six - .345; e = np.abs(zz - (FZ - .28)) - .46
    return np.minimum(np.maximum(d, e), 0) + np.hypot(np.maximum(d, 0), np.maximum(e, 0)) - .02
def strings(z):
    y, zz = sc(z); p = (x, y, zz); d = np.full_like(x, 9.)
    for q in (-.026, .026): d = np.minimum(d, cap(p, (-1.98 if q < 0 else -1.66, FY + q, FZ + .11), (DX, FY + q, FZ + .245), .0075, .0075)); d = np.minimum(d, cap(p, (DX, FY + q, FZ + .245), (DX + .34, FY + q, FZ + .20), .0075, .0075))
    d = np.minimum(d, box(p, (DX, FY, FZ + .215), (.018, .075, .03), .01))                                                  # the bridge
    return np.minimum(d, cap(p, (-.98, FY - .06, FZ + .06), (-.98, FY + .06, FZ + .06), .02, .02))                          # the loop that ties the strings to the neck
# the hair of the bow of an erhu runs between its two strings, so the bow can never be put down apart from the fiddle: it lies along the neck
B0, B1 = (-2.30, FY + .07, FZ + .50), (1.44, FY + .015, FZ + .17)
def bow(z):
    y, zz = sc(z); p = (x, y, zz); d = np.full_like(x, 9.); P = []
    for i in range(13): t = i / 12; P.append([B0[k] + (B1[k] - B0[k]) * t for k in range(3)]); P[-1][2] += .30 * min(1, np.sin(np.pi * t) * 1.9)
    for a, b in zip(P, P[1:]): d = np.minimum(d, cap(p, a, b, .034, .034))
    return np.minimum(d, box(p, (B0[0] + .14, B0[1], B0[2] + .06), (.16, .045, .07), .02))
def hair(z):
    y, zz = sc(z); t = np.clip((x - B0[0]) / (B1[0] - B0[0]), 0, 1); d = np.maximum(np.abs(x - (B0[0] + B1[0]) / 2) - (B1[0] - B0[0]) / 2, np.maximum(np.abs(y - (B0[1] + (B1[1] - B0[1]) * t)) - .014, np.abs(zz - (B0[2] + (B1[2] - B0[2]) * t)) - .05)); return d
def gown(z):
    y, zz = sc(z); p = (x, y, zz); s = (np.abs(x), y, zz)
    d = cap(s, (0.0, 0.72, -0.55), (1.30, 0.98, -0.50), .62, .56)                       # shoulders
    d = smin(d, box(p, (0, 2.2, -.75), (1.55, 1.6, .55), .4), .3)
    d = smin(d, cap(s, (1.42, 1.02, -0.45), (2.12, 2.02, 0.34), .54, .47), .22)         # upper arms
    d = smin(d, cap(s, (2.12, 2.02, 0.34), (1.10, 1.86, 1.52), .46, .40), .16)          # sleeves, coming round the front
    d = smin(d, cap(p, (0, 0.30, -0.42), (0, 0.55, -0.42), .50, .56), .08)              # collar
    return d
def cuff(z):
    y, zz = sc(z); s = (np.abs(x), y, zz); d = cap(s, (1.22, 1.88, 1.47), (0.98, 1.845, 1.60), .425, .43); return smax(d, -cap(s, (1.05, 1.85, 1.56), (0.5, 1.80, 1.8), .33, .34), .03)
def hands(z):
    y, zz = sc(z); d = np.full_like(x, 9.)
    for q, dy in ((-1, 0.0), (1, 0.17)):
        s = (q * x, y - dy, zz); h = cap(s, (1.10, 1.86, 1.56), (0.62, 1.80, 1.70), .17, .20)
        h = smin(h, ell(s, (0.60, 1.79, 1.72), (0.27, 0.24, 0.13)), .10)
        for k, (yy, l, r) in enumerate(((1.585, .40, .058), (1.72, .50, .062), (1.855, .47, .060), (1.98, .36, .052))):
            x0 = 0.42 - .02 * abs(k - 1); f1 = cap(s, (x0, yy, 1.79), (x0 - l * .5, yy + .02 * (k - 1), 1.83), r, r * .98); f2 = cap(s, (x0 - l * .5, yy + .02 * (k - 1), 1.83), (x0 - l, yy + .045 * (k - 1), 1.78), r * .98, r * .82)
            h = smin(h, smin(f1, f2, .025), .022)
        h = smin(h, cap(s, (0.72, 1.64, 1.75), (0.44, 1.42, 1.79), .078, .062), .06)     # thumb
        d = np.minimum(d, h)
    return d
MC = (0, 1.62, 0.92); MH = (1.62, 0.86, 0.70)
def case(z):
    y, zz = sc(z); p = (x, y, zz); d = box(p, MC, MH, .09)
    d = np.maximum(d, -(np.abs(y - 1.02) - .014))                                        # the line where the lid closes
    return d
def spool(z):
    y, zz = sc(z); d = np.full_like(x, 9.)
    for q in (-1, 1):
        c = (q * .86, MC[1] - MH[1] - .02, 1.02); p = (x, y, zz)
        d = np.minimum(d, cyl(p, (c[0], c[1] - .03, c[2]), .50, .02)); d = np.minimum(d, cyl(p, (c[0], c[1] - .13, c[2]), .34, .09)); d = np.minimum(d, cyl(p, (c[0], c[1] - .22, c[2]), .50, .02)); d = np.minimum(d, cyl(p, (c[0], c[1] - .28, c[2]), .10, .06))
    return d
def table(z):
    y, zz = sc(z); return y - (MC[1] + MH[1] + .01)
F = [neck, drum, strings, bow, hair, table, gown, cuff, hands, case, spool]
def march(f, top=4.6, n=150):
    z = np.full_like(x, top)
    for _ in range(n): z = np.maximum(z - np.clip(f(z), -.2, .5) * .82, -3.0)
    return np.where(np.abs(f(z)) < .03, z, -3.0)
def _r(i): return march(F[i])
if __name__ == '__main__':
    with mp.get_context('fork').Pool(4) as P: Z = np.stack(P.map(_r, range(len(F)), chunksize=1))
    h = Z.max(0); who = Z.argmax(0); fig = h > -2.9
    nk, dr, sg, bw, hr, tb, gn, cf, hn, cs, sp = [(who == i) & fig for i in range(len(F))]
    rng = np.random.default_rng(1950)
    def noise(sig):
        n = gf(rng.standard_normal((ny, nx)), sig / mm); return n / n.std()
    # folds of the padded gown
    w1, w2 = noise(16), noise(7); cloth = gn | cf
    def crease(p, q): t = (p / (2 * np.pi)) % 1; return np.where(t < q, t / q, (1 - t) / (1 - q))
    a = np.arctan2(vy - 1.0, np.abs(x) - 2.3); r = np.hypot(vy - 1.0, np.abs(x) - 2.3)
    fold = .9 * crease(r * 8.5 + w1 * 1.0, .78) + .45 * crease(r * 17 + a * 2 + w2 * .8, .74) - .7
    bm = np.clip(gf(cloth.astype(float), 3 / mm) * 2 - 1, 0, 1)
    h2 = h + np.where(gn, .10 * gf(fold, .5 / mm) * bm, 0)
    back = -1.6; hh = np.where(fig, h2, back); hs = gf(hh, .32 / mm); gy, gx = np.gradient(hs, mm / U)
    nz = 1 / np.sqrt(1 + gx**2 + gy**2); n = np.stack([-gx * nz, -gy * nz, nz])
    L = np.array([-.60, -.58, .55]); L /= np.linalg.norm(L); dif = np.clip((n * L[:, None, None]).sum(0), 0, 1)
    iy, ix = np.mgrid[0:ny, 0:nx].astype(np.float32); sh = np.ones_like(hs); sl = L[2] / np.hypot(L[0], L[1]); ux, uy = L[:2] / np.hypot(L[0], L[1])
    for k in range(1, 60):
        t = k * 1.3; q = map_coordinates(hs, [iy + uy * t / mm, ix + ux * t / mm], order=1, mode='nearest'); sh = np.minimum(sh, np.clip(1 - (q - hs - t / U * sl) * 6, 0, 1))
    ao = np.clip(1 - 1.1 * np.clip(gf(hs, 5 / mm) - hs, 0, 1), .25, 1) * np.clip(1 - .7 * np.clip(gf(hs, 14 / mm) - hs, 0, 1), .3, 1)
    spec = np.clip((n * np.array([-.36, -.34, .87])[:, None, None]).sum(0), 0, 1)
    tone = (.17 + .95 * dif * (.18 + .82 * sh)) * ao
    y0, z0 = sc(h); mat = np.where(hn, 1.12, 1.0)
    skin = dr & (z0 > FZ + .175); q1, q2 = (x - DX) * 11 + (y0 - FY) * 6, (x - DX) * 11 - (y0 - FY) * 6; scale = np.abs(((q1 + .5) % 1) - .5) + np.abs(((q2 + .5) % 1) - .5); rd = np.hypot(x - DX, y0 - FY)
    mat = np.where(nk, .34, mat); mat = np.where(dr, .40, mat); mat = np.where(skin, .62 + .50 * (scale > .42) + .16 * w2 * .3, mat); mat = np.where(sg, 1.3, mat); mat = np.where(bw, .80, mat); mat = np.where(hr, 1.05 + .15 * np.sin(z0 * 260), mat)
    mat = np.where(tb, .84 + .035 * np.sin(z0 * 26 + 2.2 * np.sin(x * .9) + w1 * .5), mat)
    mat = np.where(gn, .46, mat); mat = np.where(cf, .92, mat); mat = np.where(cs, .78, mat); mat = np.where(sp, .95, mat);
    tone = tone * mat
    grille = cs & (np.abs(z0 - MC[2]) > MH[2] - .05) & (np.abs(y0 - 1.86) < .44) & (np.abs(x) < 1.35); tone = np.where(grille & (np.sin(y0 * 62) > .1), tone * .35, tone)
    rr = np.hypot(np.abs(x) - .86, z0 - 1.02); tone = np.where(sp & (rr < .5), tone * (.82 + .25 * np.sin(rr * 95)) + .25 * spec**8, tone)
    glow = np.clip(1 - np.hypot((X - 150) / 210, (Y - 90) / 175), 0, 1)
    tone = np.where(fig, tone, .93 + .05 * glow)
    tone = np.clip(gf(tone, .15 / mm), 0, 1); np.save('man_tone.npy', tone.astype(np.float32)); np.save('man_z.npy', gf(np.where(fig, h2, back), .5 / mm).astype(np.float32)); np.save('man_fig.npy', fig)
    from PIL import Image; Image.fromarray((np.clip(tone, 0, 1)**.85 * 255).astype('uint8')).save('man_tone.png')
