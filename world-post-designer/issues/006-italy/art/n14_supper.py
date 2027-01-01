"""Page 14: Jacopo da Pontormo's supper of Monday 22 October 1554, seen from above, the size it may have been:
"a fish of eggs, 8 ounces of bread, a walnut, a dried fig and two little baked apples" (Clapp 1916, p. 307). Table and plate are ours.
python3 -P art/n14_supper.py images"""
import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, zoom
OUT = sys.argv[1]; W, H, S = 312, 172, 8
nx, ny = W * S, H * S; Y, X = np.mgrid[0:ny, 0:nx].astype('float32') / S; R = np.random.default_rng(3)
INK, CREAM, RED, WHITE = (np.array(c, 'float32') for c in ([20, 18, 17], [250, 244, 230], [181, 18, 27], [255, 255, 255]))
L = np.array([-.55, -.60, .58]); L /= np.linalg.norm(L); HV = L + np.array([0, 0, 1]); HV /= np.linalg.norm(HV)
B = lambda a, r: gaussian_filter(np.asarray(a, 'float32'), r * S, truncate=3, mode='nearest')
def noise(r, seed, sy=None): q = np.random.default_rng(seed).normal(size=(ny, nx)).astype('float32'); q = gaussian_filter(q, (r * S if sy is None else sy * S, r * S), truncate=3, mode='wrap'); return q / q.std()
mix = lambda a, b, k: a + (b - a) * np.clip(k, 0, 1)[..., None]
def shade(h): gy, gx = np.gradient(h, 1 / S); N = np.dstack([-gx, -gy, np.ones_like(h)]); N /= np.linalg.norm(N, axis=2)[..., None]; return np.clip(N @ L, 0, 1), np.clip(N @ HV, 0, 1)
def tone(v, dark, mid, hi=WHITE): return np.where((v < .8)[..., None], mix(dark, mid, v / .8), mix(mid, hi, (v - .8) / .45))
def drop(img, mask, dx, dy, r, k): sh = np.roll(np.roll(mask, int(dy * S), 0), int(dx * S), 1); return img * (1 - k * B(sh, r))[..., None]
def lay(img, col, al): return img * (1 - al[..., None]) + col * al[..., None]
# ---- the table: dark boards
g = noise(9, 1, .16) * .55 + noise(26, 2, .5) * .6 + noise(3, 3, .07) * .28; bend = 2.5 * np.sin(X / 47) + 1.5 * np.sin(X / 23 + 2)
ring = np.sin((Y + bend) * 1.15 + g * .9); board = np.floor((Y + 7) / 58.); edge = np.abs((Y + 7) / 58. - np.round((Y + 7) / 58.)) * 58
v = .165 + .030 * ring + .040 * g + .022 * np.sin(board * 2.3 + 1); v = v * (1 - .85 * np.exp(-(edge / .55) ** 2)) + .07 * np.exp(-((edge - 1.1) / .4) ** 2)
v = v * (1.28 - .55 * np.hypot((X - 120) / 300, (Y - 70) / 190)); img = mix(INK, CREAM, v)
# ---- the plate
cx, cy, PR = 108, 88, 78.5; r = np.hypot(X - cx, Y - cy); al = np.clip((PR - r) * S, 0, 1)
h = np.interp(r, [0, 48, 53, 58, 60, 74, 76.5, 78.5], [0, 0, 1.0, 4.0, 4.6, 7.2, 7.5, 6.6]); h = B(h, .5) + .10 * noise(7, 5) + .55 * np.exp(-((r - 73.6) / .7) ** 2); lam, sp = shade(h)
img = drop(img, al, 5, 7, 5, .75); col = tone(.16 + .88 * lam + .012 * noise(.5, 6), INK * 3, CREAM * .86) + 255 * (.35 * sp ** 60)[..., None]
line = np.exp(-((r - 66.5) / .55) ** 2) + np.exp(-((r - 64.4) / .28) ** 2); col = mix(col, RED * (.35 + .8 * lam)[..., None], line * .95); img = lay(img, col, al)   # one painted red line round the rim
# ---- the fish of eggs: an omelette folded long, one end pinched into a tail
t = np.linspace(0, 1, 420); ax = cx - 60 + 124 * t; ay = cy + 9 * np.sin(t * 3.5 + .25) - 7 + 2.5 * np.sin(t * 9); rot = -.20; ca, sa = np.cos(rot), np.sin(rot); ax, ay = cx + (ax - cx) * ca - (ay - cy) * sa, cy + (ax - cx) * sa + (ay - cy) * ca
Xs, Ys = X[::2, ::2], Y[::2, ::2]; best = np.full(Xs.shape, 1e9, 'float32'); ti = np.zeros(Xs.shape, 'float32'); sg = np.zeros(Xs.shape, 'float32'); tx, ty = np.gradient(ax), np.gradient(ay); tl = np.hypot(tx, ty)
for i in range(0, 420, 2):
    dx, dy = Xs - ax[i], Ys - ay[i]; q = dx * dx + dy * dy; m = q < best; best[m] = q[m]; ti[m] = t[i]; sg[m] = np.sign(tx[i] * dy - ty[i] * dx)[m]
up = lambda a, o: zoom(a, 2, order=o)[:ny, :nx]
dist, T, Q = np.sqrt(up(best, 1).clip(0)), B(up(ti, 1), .35), up(np.sqrt(best) * sg, 1)
wob = .9 * noise(6, 7) + .5 * noise(2.2, 8); half = np.interp(T, [0, .02, .06, .14, .28, .42, .58, .72, .80, .84, .90, .96, 1], [3, 8, 15, 22.5, 27, 26, 20, 11.5, 7.0, 7.4, 14, 20, 21.5]); half = B(half, 1.0) + wob
end = np.hypot(X - ax[-1], Y - ay[-1]); tail = (T > .985); notch = 5.5 * np.exp(-(Q / 5.0) ** 2) + 1.4 * np.sin(Q * .9)
along = (X - ax[-1]) * tx[-1] / tl[-1] + (Y - ay[-1]) * ty[-1] / tl[-1]; dd = np.where(along > -notch, np.minimum(half - np.abs(Q), -along - notch), half - dist); dd = B(dd, .28); al = np.clip(dd * S * .7, 0, 1)
u = np.clip(np.abs(Q) / np.maximum(half, 1), 0, 1); thick = np.interp(T, [0, .1, .3, .6, .8, .9, 1], [5, 9, 10.5, 8.8, 5.4, 3.6, 2.4]); h = thick * np.sqrt(np.clip(1 - u ** 2.3, 0, 1)) * np.clip(dd / 4, 0, 1) ** .5
fold = -6.5 + 5 * np.sin(T * 4.2) + 1.6 * noise(5, 9); lip = np.clip((Q - fold) / 1.2, -1, 1); body = np.clip((.80 - T) / .08, 0, 1) * np.clip(T / .07, 0, 1)
h = h + 1.5 * lip * body                                                                          # the folded-over edge
h = h + np.clip((T - .74) / .1, 0, 1) * .85 * np.sin(np.arctan2(Q, 16 + 60 * (1 - T) * 0 + np.clip((T - .80) * 124, 0, 99) + 4) * 17 + .5 * wob) * np.clip(dd / 3, 0, 1)   # pinched folds of the tail
for k, tt in enumerate((.18, .33, .5, .64)): h = h - .7 * np.exp(-((T - tt - .012 * np.sin(Q * .35 + k)) / .008) ** 2) * body * np.clip(1 - np.abs(Q / half - .15) * 1.1, 0, 1)
bub = np.clip(noise(1.5, 10) - .9, 0, 2); h = h + .30 * bub + .035 * noise(.5, 11) + .62 * noise(5, 12) + .16 * noise(2.2, 16); lam, sp = shade(B(h, .20)); lam = .82 * lam + .18 * np.clip(shade(B(h, .5))[0] + .35, 0, 1)
brown = np.clip(.42 * noise(3.4, 13) + .34 * noise(.9, 14) + .30 * noise(8, 15) + .22 * noise(.35, 17) - .12, 0, 1.15) * np.clip(h / 9, .25, 1); crust = np.exp(-np.maximum(dd, 0) / .8)
col = tone(.24 + .98 * lam, INK * 2.6, CREAM); col = mix(col, (INK * 2.2 + CREAM * .30) * (.55 + .7 * lam)[..., None], .66 * brown + .30 * crust); col = col + (255 - col) * (.70 * sp ** 26 * np.clip(1 - brown, 0, 1))[..., None]
img = drop(img, al, 2.6, 3.4, 2.4, .62); img = drop(img, al, .8, 1.0, .7, .45); img = lay(img, col, al)
# ---- bread, eight ounces (about 226 grams): a small round loaf, cut with a cross
bx, by, BR = 250, 64, 48; a = np.arctan2(Y - by, X - bx); r = np.hypot(X - bx, Y - by); rad = BR + 1.5 * np.sin(2 * a + 1) + 1.0 * np.sin(3 * a) + .45 * noise(6, 20); d = rad - r; al = np.clip(d * S * .8, 0, 1); u = np.clip(r / rad, 0, 1)
h = 30 * np.sqrt(np.clip(1 - u ** 2.5, 0, 1)); cuts = np.zeros_like(h)
for ang in (.62, .62 + np.pi / 2 + .05):
    p = (X - bx) * np.cos(ang) + (Y - by) * np.sin(ang); q = -(X - bx) * np.sin(ang) + (Y - by) * np.cos(ang) + 1.6 * np.sin(p / 13); w = 5.2 * np.sqrt(np.clip(1 - (p / 41) ** 2, 0, 1)) + .01; c = np.clip(1 - (q / w) ** 2, 0, 1) * (np.abs(p) < 41); cuts = np.maximum(cuts, c)
h = h - 4.6 * B(cuts, .6) + 2.0 * np.exp(-((B(cuts, .8) - .25) / .16) ** 2) * (u < .9) + .16 * noise(1.6, 21) + .05 * noise(.4, 22) + .8 * noise(8, 23); crumb = B(cuts, .5); h = h + crumb * .30 * noise(.7, 24); lam, sp = shade(B(h, .16)); lam = .85 * lam + .15 * (1 - .6 * u)
flour = np.clip(.62 + .30 * noise(3.2, 25) + .22 * noise(.9, 28) + .16 * noise(.25, 26) + .25 * np.cos(r * .62), 0, 1) * np.clip(1.15 - u ** 3, 0, 1) * (1 - crumb); base = mix(INK * 2.2 + CREAM * .16, CREAM * .98, .80 * flour + .95 * crumb); crack = 0 * u
col = base * (.20 + 1.05 * lam)[..., None] * (1 - crack)[..., None]; img = drop(img, al, 7, 9, 6, .8); img = drop(img, al, 1.5, 2, 1.2, .6); img = lay(img, np.clip(col, 0, 255), al)
# ---- a walnut
bx, by = 203, 140; th = .5; p = (X - bx) * np.cos(th) + (Y - by) * np.sin(th); q = -(X - bx) * np.sin(th) + (Y - by) * np.cos(th); u = np.sqrt((p / (19.0 + .02 * p)) ** 2 + (q / 15.6) ** 2); u = u - .05 * np.exp(-((p - 18) / 3) ** 2) * np.exp(-(q / 3) ** 2); al = np.clip((1 - u) * 17 * S * .8, 0, 1)
h = 15 * np.sqrt(np.clip(1 - u ** 2, 0, 1)); seam = np.exp(-(q / 1.5) ** 2); h = h + 1.5 * seam - 1.3 * np.exp(-(q / .28) ** 2) - .8 * np.exp(-((np.abs(q) - 2.6) / .7) ** 2)
wv = np.sin(1.25 * np.abs(q) + .9 * np.sin(p * .33 + 1.3 * noise(3.5, 31)) + 1.1 * noise(3.0, 32)) + .5 * np.sin(.62 * p + 1.6 * noise(2.5, 30)); h = h + .55 * wv * (1 - seam) * np.clip((1 - u) * 5, 0, 1) + .16 * noise(1.0, 33); lam, sp = shade(B(h, .13))
col = (INK * 1.4 + CREAM * .70) * (.16 + 1.15 * lam)[..., None] + 255 * (.12 * sp ** 20)[..., None]; img = drop(img, al, 4, 5, 3, .8); img = drop(img, al, 1, 1.3, .8, .6); img = lay(img, np.clip(col, 0, 255), al)
# ---- a dried fig, flat and wrinkled, dusted with its own sugar
bx, by = 244.5, 139; a = np.arctan2(Y - by, X - bx); r = np.hypot(X - bx, Y - by); neck = np.exp(-((np.angle(np.exp(1j * (a + 1.9)))) / .30) ** 2); rad = 18.5 + 1.2 * np.sin(3 * a + 1) + 5.5 * neck + .5 * noise(3, 40); u = np.clip(r / rad, 0, 1); al = np.clip((rad - r) * S * .8, 0, 1)
wr = np.sin(a * 19 + 1.1 * noise(3, 41) + r * .07) * np.clip(r / 9, 0, 1) * np.clip((1.02 - u) * 3, 0, 1); h = 8.0 * (1 - u ** 3.6) + .62 * wr + .45 * noise(1.6, 42) - 3.0 * np.exp(-(np.hypot(X - bx - 2, Y - by - 3) / 2.1) ** 2); lam, sp = shade(B(h, .15))
bloom = np.clip(.42 + .4 * noise(1.5, 43) + .22 * noise(.35, 44), 0, 1); col = mix(INK * 2.3 + CREAM * .16, CREAM * .92, .80 * bloom) * (.16 + 1.14 * lam)[..., None]; img = drop(img, al, 3, 4, 2.4, .8); img = lay(img, np.clip(col, 0, 255), al)
# ---- two little baked apples, skins split and shining
def apple(bx, by, R0, seed, ang):
    global img
    a = np.arctan2(Y - by, X - bx); r = np.hypot(X - bx, Y - by); rad = R0 + .7 * np.sin(5 * a + seed) + .6 * np.sin(2 * a + seed) + .25 * noise(3, seed); u = np.clip(r / rad, 0, 1); al = np.clip((rad - r) * S * .8, 0, 1)
    h = R0 * .86 * np.sqrt(np.clip(1 - u ** 2.1, 0, 1)) - 8.5 * np.exp(-(r / 5.2) ** 2); h = h + .55 * np.sin(a * 23 + 1.5 * noise(4, seed + 1)) * np.clip(r / 8, 0, 1) * np.clip(1.1 - u, 0, 1) + .30 * noise(1.3, seed + 2)
    p = (X - bx) * np.cos(ang) + (Y - by) * np.sin(ang); q = -(X - bx) * np.sin(ang) + (Y - by) * np.cos(ang); s = np.clip(1 - ((q + 1.4 * np.sin(p / 3.5)) / (1.8 * np.sqrt(np.clip(1 - ((p - 12) / 9.5) ** 2, 0, 1)) + .01)) ** 2, 0, 1) * (np.abs(p - 12) < 9.5); s = B(s, .2); h = h - 1.2 * s
    lam, sp = shade(B(h, .16)); streak = np.clip(.5 + .33 * np.sin(a * 31 + 2 * noise(5, seed + 3)) + .25 * noise(1.5, seed + 4), 0, 1); base = mix(RED * .62, RED * 1.12, streak); base = mix(base, CREAM * .9, .95 * s); base = mix(base, INK * 1.5, .75 * np.exp(-(r / 4.6) ** 2))
    v_ = .14 + 1.12 * lam; col = base * v_[..., None]; col = col + (255 - col) * (.85 * sp ** 46 + .16 * sp ** 9 * lam)[..., None]; img = drop(img, al, 5, 6, 3.4, .8); img = drop(img, al, 1, 1.4, .9, .6); img = lay(img, np.clip(col, 0, 255), al)
    sx, sy = np.cos(ang + 2.3), np.sin(ang + 2.3); p = (X - bx) * sx + (Y - by) * sy; q = -(X - bx) * sy + (Y - by) * sx + .05 * p * p * .6; st = np.clip((.95 + .09 * np.maximum(p - 6, 0) - np.abs(q)) * S, 0, 1) * (p > -1) * (p < 10.5); img = lay(img, mix(INK, CREAM * .6, .5 - q * .42), st)
apple(288, 136, 21.5, 60, .5); apple(197, 25, 20.5, 70, 2.2)
img = img + R.normal(size=(ny, nx, 1)) * 1.6
Image.fromarray(np.clip(img, 0, 255).round().astype('uint8')).save(f'{OUT}/n14-supper.jpg', quality=90, dpi=(203.2, 203.2))
