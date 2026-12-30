"""Page 7. Twenty-eight pegs on a red wall, 312 x 296 mm: twenty-seven are bare, and one child's padded coat is left on the last. The coat is nobody's real one: a quilted cotton jacket with knotted buttons, as
small children wore. Height maps, lit from the upper left. n07_pegs.py out.jpg [dpi]"""
import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, distance_transform_edt as edt, map_coordinates
dpi = int(sys.argv[2]) if len(sys.argv) > 2 else 300; k = dpi / 25.4; W, H = 312., 296.; nx, ny = int(W * k), int(H * k)
RED = np.array([181, 18, 27]) / 255; CREAM = np.array([250, 244, 230]) / 255; INK = np.array([20, 18, 17]) / 255
Y, X = np.mgrid[0:ny, 0:nx].astype(np.float32); X = (X + .5) / k; Y = (Y + .5) / k; rng = np.random.default_rng(28)
L = np.array([-.52, -.62, .59]); L /= np.linalg.norm(L)
def shade(h, soft=.0):                                          # h in mm; returns lambert light and the normal's z
    if soft: h = gf(h, soft * k)
    g0, g1 = np.gradient(h, 1 / k); n = 1 / np.sqrt(1 + g0 ** 2 + g1 ** 2); return np.clip((-g1 * L[0] - g0 * L[1] + L[2]) * n, 0, 1), n
# the wall: one flat red, with a rail for each row of pegs
img = np.ones((ny, nx, 3), np.float32) * RED; lum = np.ones((ny, nx), np.float32)
ROWS = [12, 60, 108, 156]; COLS = [22 + i * 40.6 for i in range(7)]; CS = 1.92; RH = 11.
shadow = np.zeros((ny, nx), np.float32)
for y in ROWS:
    r = np.abs(Y - y) < RH / 2; img[r] = RED * .80; top = np.abs(Y - (y - RH / 2)) < .28; bot = (Y > y + RH / 2) & (Y < y + RH / 2 + 2.6)
    img[top] = RED * 1.0 + .10; img[bot] = img[bot] * (1 - .55 * np.exp(-(Y[bot] - y - RH / 2) / 1.1))[:, None]
def peg(cx, cy):                                                # a turned wooden knob seen from the front, and its long shadow down the wall
    global img
    a, b = int((cx - 9) * k), int((cy - 9) * k); c, d = int((cx + 30) * k), int((cy + 40) * k); a = max(a, 0); b = max(b, 0); s = np.s_[b:d, a:c]; x, y = X[s] - cx, Y[s] - cy
    t = np.clip((x * .50 + y * .866) / 21, 0, 1); px, py = x - t * 21 * .50, y - t * 21 * .866; dd = np.hypot(px, py); rad = 2.5 + 1.7 * np.clip((t - .72) / .2, 0, 1); sh = np.clip((rad - dd) * 1.5 / (.35 + 1.1 * t) + .5, 0, 1) * (.72 - .26 * t)
    img[s] = img[s] * (1 - sh)[..., None] + INK * .35 * sh[..., None] * .4
    r = np.hypot(x, y); R = 4.5; z = np.sqrt(np.clip(1 - (r / R) ** 2, 0, 1)); nxn, nyn = x / R, y / R; dish = np.clip(1 - (r / 2.4) ** 2, 0, 1); lam = np.clip(nxn * L[0] + nyn * L[1] + z * L[2], 0, 1); hv = np.array(L) + [0, 0, 1]; hv /= np.linalg.norm(hv); sp = np.clip(nxn * hv[0] + nyn * hv[1] + z * hv[2], 0, 1) ** 40
    v = .20 + .86 * lam; grain = .035 * np.sin(x * 4.2 + 1.1 * np.sin(y * .9 + cx) + cx * 3); col = CREAM * (v + grain)[..., None] + (sp * .25)[..., None]; m = np.clip((R - r) * k + .5, 0, 1)[..., None]; img[s] = img[s] * (1 - m) + np.clip(col, 0, 1) * m
for y in ROWS:
    for x in COLS:
        if not (y == ROWS[-1] and x == COLS[-1]): peg(x, y)
# the coat, hung by the loop at its neck: 42 x 53 of its own units, each CS millimetres on the page
cx, cy = COLS[-1], ROWS[-1]; kk = max(k * CS, 11.8) * 1.0; bw, bh = 47., 62.; mx, my = int(bw * kk), int(bh * kk); y, x = np.mgrid[0:my, 0:mx].astype(np.float32); x = (x + .5) / kk - bw / 2; y = (y + .5) / kk - 3.
wob = gf(rng.standard_normal((my, mx)), 3.2 * kk); wob /= wob.std(); wob2 = gf(rng.standard_normal((my, mx)), (4.5 * kk, 1.5 * kk)); wob2 /= wob2.std(); xw = x + .28 * wob; yw = y + .20 * wob2
def poly(P, q=None):                                            # signed distance-like mask from a closed smooth outline
    from PIL import ImageDraw
    im = Image.new('L', (mx, my)); pts = np.array(P, float); n = len(pts); out = []
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        for t in np.linspace(0, 1, 14, endpoint=False): out.append(.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    ImageDraw.Draw(im).polygon([((a + bw / 2) * kk, (b + 3) * kk) for a, b in out], fill=255); m = np.asarray(im) > 127
    m = map_coordinates(m.astype(np.float32), [np.clip((yw + 3) * kk, 0, my - 1), np.clip((xw + bw / 2) * kk, 0, mx - 1)], order=1) > .5; return m, edt(m) / kk
def puff(d, r): return r * np.sqrt(np.clip(1 - (1 - np.clip(d / r, 0, 1)) ** 2, 0, 1))
def quilt(u, sp, amp): q = np.abs(((u / sp) % 1) - .5) * 2; return amp * np.sqrt(np.clip(1 - q ** 2.6, 0, 1)), q
col = np.zeros((my, mx, 3), np.float32); al = np.zeros((my, mx), np.float32); hh = np.zeros((my, mx), np.float32)
body = [(-5.2, 4.6), (-9.4, 6.4), (-13.2, 9.4), (-13.0, 18), (-13.4, 32), (-14.4, 45), (-13.2, 51.2), (-6, 52.4), (0, 52.0), (7, 52.6), (13.4, 51.0), (14.2, 44), (13.2, 30), (12.8, 18), (13.0, 9.6), (9.2, 6.2), (5.2, 4.6), (0, 6.6)]
slL = [(-9.6, 6.6), (-13.6, 8.6), (-16.4, 13.4), (-18.4, 22), (-19.8, 31), (-20.4, 38.4), (-17.2, 40.0), (-13.0, 39.4), (-11.8, 31), (-10.6, 21), (-9.2, 13)]
slR = [(9.4, 6.6), (13.4, 8.6), (16.2, 13.2), (18.6, 21), (20.2, 30), (21.0, 37.2), (17.8, 39.2), (13.4, 38.8), (12.0, 30), (10.6, 21), (9.2, 13)]
collar = [(-5.8, 5.6), (-5.0, 1.8), (-2.2, .7), (0, .4), (2.4, .7), (5.0, 1.8), (5.8, 5.6), (3, 7.8), (.6, 9.2), (-2.6, 7.9)]
def flowers(x, y):                                              # printed cotton: little red blossoms and black leaves
    m = np.zeros(x.shape + (2,), np.float32); sx, sy = 5.1, 5.6; r_ = np.floor(y / sy)
    xx = x + (r_ % 2) * sx / 2; u = (xx / sx) % 1 * sx - sx / 2; v = (y / sy) % 1 * sy - sy / 2; ang = np.arctan2(v, u) + r_ * 1.7 + np.floor(xx / sx) * 2.3; rr = np.hypot(u, v)
    m[..., 0] = np.clip((1.02 + .30 * np.cos(5 * ang) - rr) * 7 + .5, 0, 1) * (1 - np.clip((.34 - rr) * 9 + .5, 0, 1)); a2 = np.arctan2(v - 1.55, u - 1.25); q = np.hypot((u - 1.25) * .8 + (v - 1.55) * .6, ((v - 1.55) * .8 - (u - 1.25) * .6) * 2.3); q2 = np.hypot((u + 1.45) * .8 - (v - 1.35) * .6, ((v - 1.35) * .8 + (u + 1.45) * .6) * 2.3)
    m[..., 1] = np.clip((.78 - np.minimum(q, q2)) * 7 + .5, 0, 1); return m
weave = gf(rng.standard_normal((my, mx)), .05 * kk); weave /= weave.std()
def part(P, axis, sp, base, r, over=.0, plain=None):
    global col, al, hh
    m, d = poly(P); u = xw * axis[0] + yw * axis[1]; v = -xw * axis[1] + yw * axis[0]; q, qq = quilt(u + .12 * wob, sp, .95); cr = .22 * wob2 * np.exp(-((d - 2) / 5) ** 2); h = base + puff(d, r) + q * np.clip(d / 1.6, 0, 1) + cr + .10 * wob
    puck = .10 * np.sin(v * 5.2 + 2.2 * np.sin(u * 2.1)) * np.exp(-(1 - qq) / .16); h = h + puck * np.clip(d / 1.6, 0, 1); l, n = shade(h, .10); fl = flowers(u + 31, v + 17); c = np.ones_like(col) * CREAM
    if plain is not None: c = np.ones_like(col) * plain
    else: c = c * (1 - fl[..., :1]) + np.array([.72, .075, .10]) * fl[..., :1]; c = c * (1 - fl[..., 1:]) + (INK * 1.3) * fl[..., 1:]
    st = np.exp(-((1 - qq) / .055) ** 2) * (np.sin(v * 7.5) > -.15); c = c * (1 - .35 * st * (plain is None))[..., None]; occ = np.clip(d / 1.1, 0, 1) ** .5; cast = 1 - .62 * np.clip(gf(np.roll(np.roll(hh * 0 + al, 0, 0), 0, 1), .1), 0, 1) * 0
    sh = (.30 + .92 * l) * (.52 + .48 * occ) * (1 + .030 * weave); e = np.clip(gf(m.astype(np.float32), .045 * kk) * 2 - .5, 0, 1)
    if over: drop = gf(np.roll(np.roll(m.astype(np.float32), int(.9 * kk), 0), int(.7 * kk), 1), .8 * kk); col = col * (1 - over * drop)[..., None]
    col = col * (1 - e[..., None]) + np.clip(c * sh[..., None], 0, 1) * e[..., None]; al = np.maximum(al, e); hh = np.where(m, h, hh)
part([(-3.8, 1.6), (3.8, 1.6), (4.4, 6), (0, 8.4), (-4.4, 6)], (1, 0), 40, 0, 1.4, plain=np.array([.30, .05, .06]))      # the lining, seen inside the collar
part(slR, (.985, -.17), 3.1, 0, 3.0); part(slL, (.985, .17), 3.1, 0, 3.0); part(body, (1, .0), 3.5, 1.2, 3.4, over=.55)
part(collar, (1, 0), 40, 2.6, 1.3, over=.45, plain=INK * 1.7)
part([(-20.9, 36.6), (-12.6, 36.4), (-12.6, 39.8), (-17, 40.6), (-21.0, 39.2)], (1, 0), 40, 1, 1.2, plain=INK * 1.7); part([(13.0, 35.6), (21.4, 35.0), (21.6, 38.0), (17.6, 39.8), (13.0, 39.2)], (1, 0), 40, 1, 1.2, plain=INK * 1.7)      # cuffs
# the front edge, and five knotted buttons
g = np.exp(-((xw - .9) / .20) ** 2) * (yw > 8.4) * (yw < 52) * al; col *= (1 - .72 * g)[..., None]; g = np.exp(-((xw - 1.45) / .30) ** 2) * (yw > 8.4) * (yw < 52) * al; col = np.clip(col + (.10 * g)[..., None], 0, 1)
for by in (10.6, 19.4, 28.4, 37.4, 46.2):
    dr = np.maximum(np.abs(xw - .9) - 3.9, 0); bar = np.hypot(dr, yw - by); kn = np.hypot(xw - .9, yw - by); sd = np.hypot(np.maximum(np.abs(xw - 1.4) - 3.9, 0), yw - by - .6); col *= (1 - .45 * np.clip(1.5 - sd, 0, 1))[..., None]
    for d_, r_ in ((bar, .62), (kn, 1.35)):
        z = np.sqrt(np.clip(1 - (d_ / r_) ** 2, 0, 1)); m = np.clip((r_ - d_) * kk + .5, 0, 1)[..., None]; g0, g1 = np.gradient(z * r_, 1 / kk); n = 1 / np.sqrt(1 + g0 ** 2 + g1 ** 2); l = np.clip((-g1 * L[0] - g0 * L[1] + L[2]) * n, 0, 1); col = col * (1 - m) + np.clip(INK * (.7 + 2.0 * l)[..., None] + (.22 * l ** 14)[..., None], 0, 1) * m
# set it on the wall: its shadow, the coat, the loop, the knob in front
def put(a_, res):
    n_ = (int(bw * CS * k), int(bh * CS * k)); return np.asarray(Image.fromarray(a_.astype(np.float32)).resize(n_, res))
A = put(al, Image.LANCZOS); C = np.stack([put(col[..., i], Image.LANCZOS) for i in range(3)], -1); ox, oy = int((cx - bw * CS / 2) * k), int((cy - 1.2) * k); A = np.clip(A, 0, 1)
F = np.zeros((ny, nx), np.float32); y1, x1 = min(ny, oy + A.shape[0]), min(nx, ox + A.shape[1]); F[oy:y1, ox:x1] = A[:y1 - oy, :x1 - ox]
for dx, dy, s, o in ((3.2, 5.2, 2.2, .55), (7, 11.5, 5.5, .30)):
    G_ = np.zeros_like(F); a_, b_ = int(dy * k), int(dx * k); G_[a_:, b_:] = F[:-a_, :-b_]; sh = np.clip(gf(G_, s * k), 0, 1); img *= (1 - o * sh)[..., None]
lp = np.abs(np.hypot((X - cx) / 1.0, (Y - cy - 2.2) / 1.5) - 4.6); m = (np.clip((.6 - lp) * k + .5, 0, 1) * (Y < cy + 7.6))[..., None]; img = img * (1 - m) + INK * m
img[oy:y1, ox:x1] = img[oy:y1, ox:x1] * (1 - A[:y1 - oy, :x1 - ox, None]) + np.clip(C, 0, 1)[:y1 - oy, :x1 - ox] * A[:y1 - oy, :x1 - ox, None]
keep = shadow; r = np.hypot(X - cx, Y - cy + 1.0); R = 4.5; z = np.sqrt(np.clip(1 - (r / R) ** 2, 0, 1)); lam = np.clip((X - cx) / R * L[0] + (Y - cy + 1) / R * L[1] + z * L[2], 0, 1); m = np.clip((R - r) * k + .5, 0, 1)[..., None]; img = img * (1 - m) + np.clip(CREAM * (.20 + .86 * lam)[..., None], 0, 1) * m
Image.fromarray((np.clip(img, 0, 1) * 255 + .5).astype('uint8')).save(sys.argv[1], quality=92, dpi=(dpi, dpi)); print(nx, ny)
