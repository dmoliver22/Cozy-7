"""Page 4. A ten-inch record at actual size (250 mm) on the house red. The groove goes round 108 times: 1 minute 23 seconds at 78 turns a minute
(ILAM TR164-17; our arithmetic). The label is ours, not Decca's. The lower part is the mouth of a paper sleeve, which carries the story. n04_record.py <out.jpg> [dpi]"""
import sys
import numpy as np
from PIL import Image, ImageFilter
dpi = int(sys.argv[2]) if len(sys.argv) > 2 else 300
W, H, CX, CY = 312, 447, 156, 206                                                 # mm: the picture, and the centre of the disc in it
s = dpi / 25.4; w, h = round(W * s), round(H * s)
y, x = np.mgrid[0:h, 0:w].astype(np.float32); x = x / s - CX; y = y / s - CY
r = np.hypot(x, y); t = np.arctan2(y, x)
R = 125.; r0, r1, turns = 120.5, 57., 108
red, ink, cream = np.array([181, 18, 27.]), np.array([20, 18, 17.]), np.array([250, 244, 230.])
aa = lambda d: np.clip(.5 - d * s, 0, 1)                                          # d: signed distance in mm, negative inside
pitch = (r0 - r1) / turns
ph = ((r0 - r) / pitch - (t / (2 * np.pi))) % 1                                   # position across the groove
groove = np.where((r < r0) & (r > r1), .5 + .5 * np.cos(2 * np.pi * ph), .72)
rng = np.random.default_rng(1950)
n = rng.normal(0, 1, (turns + 2)); k = np.clip(((r0 - r) / pitch - t / (2 * np.pi)).astype(int), 0, turns + 1); loud = 1 + .16 * n[k]
def sheen(a, wd): d = np.abs(((t - np.radians(a) + np.pi / 2) % np.pi) - np.pi / 2); return np.exp(-(d / np.radians(wd)) ** 2)
light = .92 * sheen(-52, 11) + .34 * sheen(-24, 7) + .20 * sheen(-84, 9) + .15 * sheen(35, 14)
v = .035 + (light * .62 + .035) * (.28 + .72 * groove) * loud
gap = (r <= r1) & (r > 50.6)                                                      # the run-out
v = np.where(gap, .05 + light * .42 * (.94 + .06 * np.cos(r * 16)), v)
v = np.where(r > r0, .06 + light * .5, v)
disc = ink + (cream - ink) * np.clip(v, 0, .8)[..., None]
lab = np.broadcast_to(cream, disc.shape).copy()
ring = aa(np.abs(r - 47.6) - .3)[..., None]; lab = lab * (1 - ring) + red * ring
lab = lab * (1 - .05 * np.clip((r - 30) / 20, 0, 1)[..., None])
m = aa(r - 50.)[..., None]; disc = disc * (1 - m) + lab * m
d = np.clip(np.hypot(x - 2, y - 4) - R, 0, None); sh = np.clip(1 - d / 16, 0, 1) ** 2 * .45                       # a soft shadow on the red
bg = red * (1 - sh[..., None])
m = aa(r - R)[..., None]; p = bg * (1 - m) + disc * m
m = aa(r - 3.6)[..., None]; p = p * (1 - m) + (red * .72) * m
EDGE = 274.                                                                       # the mouth of the cream paper sleeve, with a round notch for the thumb
Y = y + CY; notch = 21 - np.hypot(x, Y - EDGE); d = np.maximum(EDGE - Y, notch)     # positive: outside the paper
sh = np.clip(1 - np.clip(d, 0, None) / 9, 0, 1) ** 2 * .5; p = p * (1 - sh[..., None])
m = aa(d)[..., None]; fold = 1 - .10 * np.clip(1 - np.clip(-d, 0, None) / .8, 0, 1); p = p * (1 - m) + cream * fold[..., None] * m
p = p + rng.normal(0, 1.2, (h, w, 1)) * ((r < R) & (d > 0))[..., None]
Image.fromarray(np.clip(p, 0, 255).astype(np.uint8)).save(sys.argv[1], quality=90, subsampling=0, dpi=(dpi, dpi)); print(w, h)
