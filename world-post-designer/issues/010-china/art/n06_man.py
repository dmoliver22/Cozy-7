"""Page 6, step 1: a blind man with his arms round a wire recorder, as a smooth 3-D form (signed distances), lit from one side. Nobody's likeness. n06_man.py [width px] -> man_tone.npy, man_z.npy, man_tone.png in the current directory"""
import numpy as np, sys, multiprocessing as mp
from scipy.ndimage import gaussian_filter as gf, map_coordinates
S = int(sys.argv[1]) if len(sys.argv) > 1 else 624
W, H = 312.0, 264.0; nx, ny = S, int(S * H / W); mm = W / nx
X, Y = np.meshgrid((np.arange(nx) + .5) * mm, (np.arange(ny) + .5) * mm)
U = 53.0; CX, CY = 156, 118; x = (X - CX) / U; vy = (Y - CY) / U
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
# the head: its own axes: tipped to his left, chin forward and down on the machine
HA, HP, HY = np.radians(20), np.radians(float(sys.argv[2]) if len(sys.argv) > 2 else 27), np.radians(8); HC = (0.06, -0.62, 0.30)
def hp3(p3):
    u, v, w = p3[0] - HC[0], p3[1] - HC[1], p3[2] - HC[2]
    u, v = u * np.cos(HA) + v * np.sin(HA), -u * np.sin(HA) + v * np.cos(HA)
    v, w = v * np.cos(HP) + w * np.sin(HP), -v * np.sin(HP) + w * np.cos(HP)
    u, w = u * np.cos(HY) - w * np.sin(HY), u * np.sin(HY) + w * np.cos(HY)
    return u, v, w
def head(z):
    y, zz = sc(z); p = hp3((x, y, zz)); u, v, w = p; a = np.abs(u); s = (a, v, w)
    d = ell(p, (0, -0.28, -0.06), (0.80, 0.80, 0.86))                                   # skull
    d = smin(d, ell(p, (0, 0.30, 0.14), (0.60, 0.70, 0.62)), .22)                       # face
    d = smin(d, ell(s, (0.36, 0.20, 0.50), (0.25, 0.19, 0.22)), .16)                    # cheekbones, lifted by the smile
    d = smin(d, ell(p, (0, 0.86, 0.46), (0.27, 0.20, 0.24)), .20)                       # chin
    d = smin(d, cap(s, (0.05, -0.16, 0.76), (0.42, -0.13, 0.64), .10, .09), .12)        # brow
    d = smin(d, cap(p, (0, -0.10, 0.76), (0, 0.30, 0.96), .075, .125), .10)             # nose
    d = smin(d, ell(s, (0.10, 0.34, 0.86), (0.085, 0.07, 0.10)), .06)                   # wings of the nose
    d = smax(d, -ell(p, (0, 0.56, 0.90), (0.31, 0.085, 0.17)), .05)                      # the open smile
    d = smin(d, cap(s, (0.0, 0.70, 0.74), (0.18, 0.645, 0.68), .04, .025), .06)         # lower lip
    d = smax(d, -cap(s, (0.16, 0.30, 0.86), (0.37, 0.56, 0.60), .018, .014), .06)       # the smile's two folds
    e = ell(s, (0.80, 0.06, -0.02), (0.10, 0.25, 0.17)); d = smin(d, e, .05); d = smax(d, -ell(s, (0.87, 0.05, 0.05), (0.05, 0.14, 0.09)), .04)
    d = smin(d, cap(p, (0, 0.62, -0.25), (0, 1.35, -0.50), .40, .46), .16)              # neck
    return d
def lens(z):
    y, zz = sc(z); p = hp3((x, y, zz)); s = (np.abs(p[0]), p[1], p[2]); r = np.hypot(s[0] - .325, s[1] - .035)
    return np.maximum(r - .235, np.abs(s[2] - .80 + .10 * (s[0] - .3)) - .035)
def rim(z):
    y, zz = sc(z); p = hp3((x, y, zz)); s = (np.abs(p[0]), p[1], p[2]); r = np.hypot(s[0] - .325, s[1] - .035)
    d = np.hypot(r - .245, s[2] - .80 + .10 * (s[0] - .3)) - .033
    d = np.minimum(d, cap(s, (0.0, -0.02, 0.86), (0.10, -0.01, 0.82), .026, .026))
    return np.minimum(d, cap(s, (0.56, -0.02, 0.76), (0.84, -0.06, 0.02), .024, .024))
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
        for k, (yy, l, r) in enumerate(((1.60, .40, .060), (1.72, .50, .064), (1.845, .47, .062), (1.96, .36, .054))):
            x0 = 0.42 - .02 * abs(k - 1); f1 = cap(s, (x0, yy, 1.79), (x0 - l * .5, yy + .02 * (k - 1), 1.83), r, r * .98); f2 = cap(s, (x0 - l * .5, yy + .02 * (k - 1), 1.83), (x0 - l, yy + .045 * (k - 1), 1.78), r * .98, r * .82)
            h = smin(h, smin(f1, f2, .03), .045)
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
F = [head, lens, rim, gown, cuff, hands, case, spool]
def march(f, top=3.4, n=110):
    z = np.full_like(x, top)
    for _ in range(n): z = np.maximum(z - np.clip(f(z), -.2, .5) * .82, -3.0)
    return np.where(np.abs(f(z)) < .03, z, -3.0)
def _r(i): return march(F[i])
if __name__ == '__main__':
    with mp.get_context('fork').Pool(4) as P: Z = np.stack(P.map(_r, range(len(F)), chunksize=1))
    h = Z.max(0); who = Z.argmax(0); fig = h > -2.9
    hd, ln, rm, gn, cf, hn, cs, sp = [(who == i) & fig for i in range(len(F))]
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
    y0, z0 = sc(h); u, v, w = hp3((x, y0, z0))
    hair = hd & ((v < -.58 - .10 * np.cos(u * 3.2) + .02 * w2) | ((np.abs(u) > .62) & (v < -.05) & (w < .30)))
    hm = gf(hair.astype(float), .6 / mm); mat = np.where(hd | hn, 1.12, 1.0); mat = np.where(hd, mat * (1 - hm) + (.26 + .05 * np.sin(np.arctan2(u, -v + .2) * 90 + 1.5 * w2)) * hm, mat)
    top = .500 + .02 * np.cos(u * 9); au = np.clip(np.abs(u) / .315, 0, 1); bot = .500 + .165 * (1 - au**2)**.8; mw = (np.abs(u) < .315) & (w > .2) & hd     # a wide smile: teeth above, dark below
    ins = mw & (v > top - .035 * au**2) & (v < bot); teeth = ins & (v < top + .075 * (1 - au**3)) & (np.abs(u) < .27)
    mat = np.where(ins, .10, mat); tone = np.where(teeth, 1.0 * (.55 + .45 * dif), tone); mat = np.where(teeth, 1.0, mat)
    line = gf(ins.astype(float), .35 / mm); line = np.clip(1 - np.abs(line - .5) * 2.4, 0, 1); mat = mat * (1 - .6 * line * hd)
    brow = hd & (np.abs(v + .345 - 1.1 * (np.abs(u) - .33)**2 - .06 * np.abs(u)) < .030) & (np.abs(np.abs(u) - .35) < .19) & (w > .3); mat = np.where(gf(brow.astype(float), .4 / mm) > .4, .35, mat)
    mat = np.where(gn, .46, mat); mat = np.where(cf, .92, mat); mat = np.where(cs, .78, mat); mat = np.where(sp, .95, mat); mat = np.where(rm, .2, mat)
    tone = tone * mat
    grille = cs & (np.abs(z0 - MC[2]) > MH[2] - .05) & (np.abs(y0 - 1.92) < .36) & (np.abs(x) < 1.35); tone = np.where(grille & (np.sin(y0 * 62) > .1), tone * .35, tone)
    rr = np.hypot(np.abs(x) - .86, z0 - 1.02); tone = np.where(sp & (rr < .5), tone * (.82 + .25 * np.sin(rr * 95)) + .25 * spec**8, tone)
    wire = sp & (rr < .345) & (rr > .1); tone = np.where(wire, tone, tone)
    tone = np.where(ln, .015 + .85 * ((np.abs((np.abs(u) - .325) * np.sign(u) + .55 * (v - .035) + .115) < .028) & (np.hypot(np.abs(u) - .325, v - .035) < .185) & (v < .06)), tone)
    glow = np.clip(1 - np.hypot((X - 150) / 210, (Y - 118) / 175), 0, 1)
    tone = np.where(fig, tone, .93 + .05 * glow)
    tone = np.clip(gf(tone, .15 / mm), 0, 1); np.save('man_tone.npy', tone.astype(np.float32)); np.save('man_z.npy', gf(np.where(fig, h2, back), .5 / mm).astype(np.float32)); np.save('man_fig.npy', fig)
    from PIL import Image; Image.fromarray((np.clip(tone, 0, 1)**.85 * 255).astype('uint8')).save('man_tone.png')
