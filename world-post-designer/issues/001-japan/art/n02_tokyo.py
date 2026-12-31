"""Page 2: Tokyo in September 1923. Photograph from Daishinsai shashin gaho, no. 1, Osaka Asahi Shimbun, 1923 (National Diet Library, pid 987150, frame 11; marked public domain).
Straightened, the line of the book's fold taken out, the grey of the paper taken out. Nothing else is touched.
python3 -I n02_tokyo.py <tokyo.jpg> <images>      frame 312 x 116 mm"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
S, O = sys.argv[1:3]; im = Image.open(S).convert('L'); a = np.asarray(im, 'float32'); H, W = a.shape
def top(x): c = a[4:70, x - 3:x + 4].mean(1); return 4 + int(np.argmin(c))                      # the ruled line above the picture
P = [(x, top(x)) for x in list(range(150, 1560, 90)) + list(range(1720, 3200, 90))]; print(P)
halves = []
for lo, hi in ((0, 1636), (1637, W)):
    q = np.array([p for p in P if lo < p[0] < hi], float); m = np.median(q[:, 1]); q = q[abs(q[:, 1] - m) < 14]; k, b = np.polyfit(q[:, 0], q[:, 1], 1); print('slope', round(k, 5), 'at fold', round(k * 1636 + b, 1))
    yy, xx = np.mgrid[0:H, lo:hi].astype('float32'); halves.append(nd.map_coordinates(a, [yy + k * xx + b - 26, xx - k * (yy - 26)], order=3, mode='nearest'))
L, R = halves; c, f = 9, 12; L, R = L[:, :-c], R[:, c - 1:]                                         # the fold goes (nine pixels each side) and the halves meet in a short cross-fade
k = np.linspace(0, 1, f)[None]; g = np.concatenate([L[:, :-f], L[:, -f:] * (1 - k) + R[:, :f] * k, R[:, f:]], 1); W = g.shape[1]
x0, x1 = 40, W - 34; h = round((x1 - x0) * 116 / 312); y0 = 42; g = g[y0:y0 + h, x0:x1]; print(g.shape, 'dpi', round((x1 - x0) / 312 * 25.4))
t = np.clip((g - 22) / (208 - 22), 0, 1) ** .92; ink, paper = np.array((20, 18, 17.)), np.array((250, 244, 230.)); out = ink + (paper - ink) * t[..., None]
Image.fromarray(out.clip(0, 255).astype('uint8')).save(O + '/n02-tokyo.jpg', quality=93, subsampling=0)
