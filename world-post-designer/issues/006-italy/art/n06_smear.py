"""Page 6: four fingers, put down on a white wall (the ridges of the skin show in the first touch) and wiped along it once. Ink that runs out as the hand goes.   312 x 70 mm.   python3 -P art/n06_smear.py images"""
import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates
OUT = sys.argv[1]; K = 8; W, H = 312, 70; PW, PH = W * K, H * K; r = np.random.RandomState(1630)
x = (np.arange(PW) + .5) / K; y = ((np.arange(PH) + .5) / K)[:, None]; cov = np.zeros((PH, PW))
def n1(n, s, seed): g = np.random.RandomState(seed).randn(n); g = gaussian_filter(g, s, mode='wrap'); return g / g.std()
paper = gaussian_filter(r.randn(PH, PW), 1.1); paper /= paper.std(); coarse = gaussian_filter(r.randn(PH, PW), (5, 9)); coarse /= coarse.std()
#          start, end, y at start, half width, load, lean of the fingertip
F = [(23, 246, 13.0, 5.6, .93, -.10), (9, 300, 28.8, 6.5, 1.10, -.03), (14, 281, 44.4, 6.1, 1.02, .04), (37, 205, 58.8, 4.7, .84, .12)]
for i, (x0, x1, y0, hw, load, lean) in enumerate(F):
    t = np.clip((x - x0) / (x1 - x0), -.2, 1.2); s_ = (x - x0) / hw
    mid = y0 + (4.4 - .7 * i) * np.sin(t * 2.5) - (9.0 - 1.6 * i) * t ** 2 + .30 * n1(PW, 90, 10 + i)                               # the hand swings a little
    pad = .93 * np.exp(-(np.clip(s_ - 1.5, 0, None) / 3.5) ** 2)                                                                 # the finger goes down hardly wider than it wipes: no knobs
    w = hw * np.maximum(pad, .84 * (1 - .24 * np.clip(t, 0, 1) + .06 * n1(PW, 60, 20 + i))); v = (y - mid) / w
    hx = (x - x0 - hw * 1.15) / (hw * 1.15); inside = np.where(x < x0 + hw * 1.15, v ** 2 + np.abs(hx) ** 2.4, v ** 2)                       # round finger end
    edge = np.clip((1.0 - np.sqrt(inside)) * w / .5 + .12 * coarse, 0, 1)
    u = np.clip((v + 1.2) / 2.4, 0, 1) * 399                                                                                       # lines along the stroke: skin ridges and drying ink
    lines = np.zeros((400, PW))
    for sc, a in ((1.6, .8), (5, .9), (14, .6)): g = np.random.RandomState(40 + i * 7 + int(sc)).randn(400, PW // 8 + 2); g = gaussian_filter(g, (sc, 26)); g /= g.std(); lines += a * np.repeat(g, 8, 1)[:, :PW]
    st = map_coordinates(lines, [u, np.broadcast_to(np.arange(PW), u.shape)], order=1)
    wet = load * (1 - .30 * np.clip(t, 0, 1) - .95 * np.clip(t, 0, 1) ** 2.1)                                                      # what is left on the finger
    push = .30 * np.exp(-((np.abs(v) - .86) / .13) ** 2)                                                                          # ink pressed out to the edges
    k = np.clip((wet + push - .46 + .17 * st * (.35 + 1.1 * np.clip(t, 0, 1)) + .075 * paper * (.3 + t)) / .10, 0, 1) * edge * (t < 1.02)
    # the first touch: a whorl, its centre a little behind the tip; the ridges are drawn off as the finger starts to move
    cx, cy = x0 + hw * 1.55, y0 + lean * hw; dx, dy = x - cx, (y - mid) + lean * hw; rho = np.hypot(dx * .78, dy * 1.12) + .22 * hw * np.sin(2 * np.arctan2(dy, dx) + i) * .5; ang = np.arctan2(dy, dx)
    ridge = np.cos(2 * np.pi * (rho / .98 + ang / (2 * np.pi)) + .55 * coarse); show = .36 * np.clip((hw * 2.6 - (x - x0)) / (hw * 1.1), 0, 1); worn = np.clip(.5 + .5 * ridge + .10 * paper + .18 * (1 - np.abs(v)), 0, 1)
    k = k * (1 - show * (1 - np.clip((worn - .22) / .30, 0, 1)) * np.clip((.97 - np.sqrt(inside)) / .07, 0, 1))
    tone = .92 + .08 * np.clip(push * 3, 0, 1) - .10 * np.clip(st, 0, 1.2) * np.clip(t, 0, 1); cov = np.maximum(cov, np.clip(k * tone, 0, 1))
for _ in range(14):                                                                                                                # a few drops at the start
    cx, cy, rr = r.uniform(4, 150) , r.uniform(3, 67), abs(r.randn()) * .32 + .12; iy, ix = int(cy * K), int(cx * K); free = cov[max(iy - 9, 0):iy + 9, max(ix - 9, 0):ix + 9].max() < .02
    if free: cov = np.maximum(cov, np.clip((rr - np.hypot(x - cx, y - cy)) * 6 + .5, 0, 1))
cov = gaussian_filter(cov, .6)[..., None]; ink = np.array([0x14, 0x12, 0x11]); img = 255 * (1 - cov) + ink * cov
Image.fromarray(img.round().astype('uint8')).save(f'{OUT}/n06-smear.jpg', quality=90, subsampling=0); print('n06-smear')
