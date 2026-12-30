"""Page 2: the two bottles, plain, without labels: nobody wrote down what they looked like. Same screen as the cover. python3 -I n02_bottles.py <images>      frame 50 x 60 mm"""
import sys, numpy as np
from PIL import Image
dpi = 600; W, H = 50.0, 60.0; INK, PITCH = (20, 18, 17), .56; w, h = round(W / 25.4 * dpi), round(H / 25.4 * dpi)
y = (np.arange(h) + .5) / dpi * 25.4; x = (np.arange(w) + .5) / dpi * 25.4; X, Y = x[None, :], y[:, None]; a = np.pi / 4
u = (X * np.cos(a) + Y * np.sin(a)) / PITCH; v = (Y * np.cos(a) - X * np.sin(a)) / PITCH; s = (np.cos(2 * np.pi * u) + np.cos(2 * np.pi * v)) / 4 + .5
al = np.zeros((h, w))
def bottle(cx, top, P, cork):
    py, pr = np.array(P, float).T; r = np.interp(y - top, py, pr); k = np.hanning(int(4.4 / 25.4 * dpi)); k /= k.sum(); rs = np.convolve(np.pad(r, k.size, 'edge'), k, 'same')[k.size:-k.size]
    r = np.where((y - top > 6.4) & (y < H - 2.6), rs, r); n = (X - cx) / np.maximum(r[:, None], .01); ins = (np.abs(n) <= 1) & (r[:, None] > 0) & (Y < H - .3); g = lambda c, q: np.exp(-((n - c) / q) ** 2)
    L = .95 * g(-.62, .10) + .26 * g(-.45, .2) + .4 * g(.86, .07); t = Y - top
    if cork: L = np.where(t < 3.5, .78 - .6 * np.clip((n + .1) / 1.1, 0, 1), L)
    else: L = np.where(t < 2.5, .75 * (np.cos(np.arcsin(np.clip(n, -1, 1)) * 21) > .35) * np.clip((t - .9) * 3, 0, 1) * (n < .5) + .5 * g(-.4, .3) * (t < 1), L)
    L = L * np.clip((H - 1.2 - Y) / 1.5, 0, 1); lit = ((L.clip(0, 1) * 1.05 - .04 - (1 - s)) * 5 + .5).clip(0, 1); lit[L < .03] = 0; np.copyto(al, np.where(ins, 1 - lit, al))
bottle(12.5, .6, [(0, 0), (.05, 2.4), (.5, 3.1), (2.4, 3.75), (2.6, 3.8), (2.62, 2.95), (3.2, 2.95), (3.25, 3.4), (4.3, 3.4), (4.7, 3.0), (13, 3.25), (18, 4.2), (24, 7.6), (28, 9.4), (32, 9.7), (60, 9.7)], False)
bottle(37, 9.5, [(0, 0), (.05, 2.2), (.4, 2.5), (3.5, 2.3), (3.55, 3.5), (5.6, 3.5), (5.8, 2.9), (11, 3.0), (14.5, 4.4), (18.5, 8.8), (22, 10.6), (50, 10.6)], True)
o = np.zeros((h, w, 4), 'uint8'); o[..., :3] = INK; o[..., 3] = (al * 255).astype('uint8'); Image.fromarray(o).save(sys.argv[1] + '/n02-bottles.png', dpi=(dpi, dpi), optimize=True); print(w, h)
