"""Page 6: four fingers, wiped once along a white wall. Ink that runs out as the hand goes.   312 x 70 mm.   python3 -P art/n06_smear.py images"""
import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
OUT = sys.argv[1]; K = 8; W, H = 312, 70; PW, PH = W * K, H * K; r = np.random.RandomState(1630)
x = (np.arange(PW) + .5) / K; y = ((np.arange(PH) + .5) / K)[:, None]; cov = np.zeros((PH, PW))
def n1(n, s, seed): g = np.random.RandomState(seed).randn(n); g = gaussian_filter(g, s, mode='wrap'); return g / g.std()
paper = gaussian_filter(r.randn(PH, PW), 1.1); paper /= paper.std(); coarse = gaussian_filter(r.randn(PH, PW), (5, 9)); coarse /= coarse.std()
#          start, end, y at start, half width, load
F = [(17, 262, 13.5, 6.0, .95), (8, 301, 29.0, 6.9, 1.12), (13, 283, 45.0, 6.5, 1.03), (31, 214, 59.5, 5.0, .82)]
for i, (x0, x1, y0, hw, load) in enumerate(F):
    t = np.clip((x - x0) / (x1 - x0), -.2, 1.2); mid = y0 + 3.6 * np.sin(t * 2.3) - 5.5 * t ** 2 + .35 * n1(PW, 90, 10 + i)
    w = hw * (1 + .10 * np.exp(-((t - .02) / .05) ** 2) - .22 * t + .05 * n1(PW, 60, 20 + i)); v = (y - mid) / w
    head = (x - x0 - hw * .9) / (hw * 1.15); inside = np.where(x < x0 + hw * .9, v ** 2 + head ** 2, v ** 2)                     # round finger end
    edge = np.clip((1.0 - np.sqrt(inside)) * w / .55 + .12 * coarse, 0, 1)
    u = np.clip((v + 1.2) / 2.4, 0, 1) * 399                                                                                 # bristle-like lines along the stroke: skin ridges and dry paint
    lines = np.zeros((400, PW))
    for sc, a in ((1.6, .8), (5, .9), (14, .6)): g = np.random.RandomState(40 + i * 7 + int(sc)).randn(400, PW // 8 + 2); g = gaussian_filter(g, (sc, 26)); g /= g.std(); lines += a * np.repeat(g, 8, 1)[:, :PW]
    st = map_coordinates(lines, [u, np.broadcast_to(np.arange(PW), u.shape)], order=1)
    wet = load * (1 - .30 * np.clip(t, 0, 1) - .95 * np.clip(t, 0, 1) ** 2.1) + .22 * np.exp(-((t - .03) / .06) ** 2)                   # what is left on the finger
    push = .30 * np.exp(-((np.abs(v) - .86) / .13) ** 2)                                                                          # paint pressed out to the edges
    k = np.clip((wet + push - .46 + .17 * st * (.35 + 1.1 * np.clip(t, 0, 1)) + .075 * paper * (.3 + t)) / .10, 0, 1) * edge * (t < 1.02)
    tone = .90 + .10 * np.clip(push * 3, 0, 1) - .10 * np.clip(st, 0, 1.2) * np.clip(t, 0, 1); cov = np.maximum(cov, np.clip(k * tone, 0, 1))
for _ in range(26):                                                                                                                # a few drops at the start
    cx, cy, rr = r.uniform(4, 150) , r.uniform(3, 67), abs(r.randn()) * .32 + .12; iy, ix = int(cy * K), int(cx * K); free = cov[max(iy - 9, 0):iy + 9, max(ix - 9, 0):ix + 9].max() < .02
    if free: cov = np.maximum(cov, np.clip((rr - np.hypot(x - cx, y - cy)) * 6 + .5, 0, 1))
cov = gaussian_filter(cov, .6)[..., None]; ink = np.array([0x14, 0x12, 0x11]); img = 255 * (1 - cov) + ink * cov
Image.fromarray(img.round().astype('uint8')).save(f'{OUT}/n06-smear.jpg', quality=90, subsampling=0); print('n06-smear')
