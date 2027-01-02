"""Pages 6-7: Araya Abebe and Masako Kuroda, drawn as telegraph wires. Every line runs from the left edge of page 6 to the right edge of page 7 without a break, and swells where the picture is dark. One wire is red.
From two newspaper photographs of 1934, as reproduced by A. Costantino, Modern Asian Studies, 2025 (CC BY 4.0), figures 2 and 3. Nothing is added to either face: the thickness of a line is the darkness of the photograph at that place."""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
S = '/tmp/claude-0/s/504754327388/scratchpad/ethiopia/dl-E/img/'; out = sys.argv[1]; RED = '#B5121B'
W, H, P = 644, float(sys.argv[2]) if len(sys.argv) > 2 else 165., 1.24; STEP = .45
DARK = np.zeros((int(H / .15), int(W / .15)))                                  # 0 white .. 1 black, at 0.15 mm
def place(a, mm, x, y):                                                          # a: darkness array, mm per pixel, top left corner in mm
    b = nd.zoom(a, mm / .15, order=1); x0, y0 = int(x / .15), int(y / .15); Y0, X0 = max(0, y0), max(0, x0); h = min(DARK.shape[0], y0 + b.shape[0]) - Y0; w = min(DARK.shape[1], x0 + b.shape[1]) - X0
    DARK[Y0:Y0 + h, X0:X0 + w] = np.maximum(DARK[Y0:Y0 + h, X0:X0 + w], b[Y0 - y0:Y0 - y0 + h, X0 - x0:X0 - x0 + w])
def mask(size, pts, soft): m = Image.new('L', size, 0); ImageDraw.Draw(m).polygon(smooth(pts, 12), fill=255); return nd.gaussian_filter(np.asarray(m, float) / 255, soft)
# Araya
a = np.asarray(Image.open(S + 'ora-002.jpg').convert('L'), float); a = nd.gaussian_filter(a, .7); d = np.clip((198 - a) / (198 - 88), 0, 1) ** 1.12
m = mask((475, 979), [(228, 156), (212, 122), (207, 92), (213, 68), (232, 51), (262, 43), (287, 49), (301, 66), (304, 90), (300, 108), (299, 135), (294, 152), (284, 166), (287, 178), (322, 189), (334, 210), (350, 245), (362, 275), (372, 320), (372, 420), (120, 420), (138, 330), (148, 262), (155, 222), (170, 195), (205, 177), (228, 168)], 1.2)
d *= m; y1 = 250; fade = np.clip((y1 - np.arange(979)) / 38, 0, 1)[:, None] ** .8; d = d * fade
ma = .80; place(d[32:262, 100:400], ma, float(sys.argv[3]) if len(sys.argv) > 3 else 108, 0)
# Masako
b = np.asarray(Image.open(S + 'ora-003.jpg').convert('L'), float); b = nd.gaussian_filter(b, 2.3); e = np.clip((222 - b) / (222 - 52), 0, 1) ** 1.08
q = mask((475, 997), [(118, 152), (122, 122), (140, 100), (147, 66), (165, 32), (196, 8), (230, 1), (262, 13), (290, 20), (316, 46), (334, 80), (342, 118), (344, 160), (338, 196), (318, 222), (306, 234), (296, 255), (290, 272), (312, 302), (360, 330), (400, 370), (425, 410), (440, 470), (440, 640), (10, 640), (10, 470), (14, 392), (52, 352), (100, 318), (140, 288), (158, 262), (166, 246), (160, 222), (140, 196), (124, 176)], 1.6)
e *= q; y2 = 432; fade = np.clip((y2 - np.arange(997)) / 62, 0, 1)[:, None] ** .8; e = e * fade
mb = .385; x2 = float(sys.argv[4]) if len(sys.argv) > 4 else 356; yb = float(sys.argv[5]) if len(sys.argv) > 5 else 2
place(e[0:450, 0:475], mb, x2, yb)
DARK = nd.gaussian_filter(DARK, (P * .32 / .15, .35 / .15))
# the supper photograph, from Heruy's own book of 1932 (scan 163, Fesseha Atlaw collection): only the tone is set right, the tear stays
s = Image.open('/tmp/claude-0/s/504754327388/scratchpad/ethiopia/dl-E/heruy_0163_crop.jpg').convert('L').rotate(.5, resample=Image.BICUBIC, fillcolor=255); sw, sh = s.size; s = s.crop((62, 62, 1962, 1352)); g = np.asarray(s, float); g = np.clip((g - 40) / (226 - 40), 0, 1) ** .88; ink = np.array([20, 18, 17.])
Image.fromarray((ink + (255 - ink) * g[..., None]).clip(0, 255).astype('uint8')).save(out + '/e07-supper.jpg', quality=90); print('supper', s.size, round(s.size[0] / 205 * 25.4), 'dpi at 205 mm, height', round(205 * s.size[1] / s.size[0], 1))
n = int(H / P); red = int(sys.argv[6]) if len(sys.argv) > 6 else 74; THIN = .22; pages = ([], []); xs = np.arange(0, W + .01, STEP)
for i in range(n):
    y = (i + .5) * P; row = DARK[min(DARK.shape[0] - 1, int(y / .15))]; t = np.interp(xs, np.arange(DARK.shape[1]) * .15, row); th = THIN + (P * .93 - THIN) * t; th[t < .03] = THIN
    for k, (lo, hi) in enumerate(((0, 322), (322, 644))):
        s = (xs >= lo - .01) & (xs <= hi + .01); X, TH = xs[s] - lo, th[s].copy(); X = np.concatenate([[0], X, [322]]); TH = np.concatenate([[TH[0]], TH, [TH[-1]]])
        keep = [0] + [j for j in range(1, len(X) - 1) if abs(TH[j] - TH[j - 1]) > .004 or abs(TH[j + 1] - TH[j]) > .004] + [len(X) - 1]
        up = ' '.join(f'{X[j]:.2f} {y - TH[j] / 2:.3f}' for j in keep); dn = ' '.join(f'{X[j]:.2f} {y + TH[j] / 2:.3f}' for j in reversed(keep))
        pages[k].append(f'<path d="M{up} {dn}z" fill="{RED if i == red else INK}"/>')
for k, name in enumerate(('e06-wire-left', 'e07-wire-right')): open(f'{out}/{name}.svg', 'w').write(svg(322, H, pages[k]))
print(n, 'wires; red at', round((red + .5) * P, 1), 'mm; files', [os.path.getsize(f'{out}/{f}.svg') // 1000 for f in ('e06-wire-left', 'e07-wire-right')], 'kB')
fx = (float(sys.argv[3]) if len(sys.argv) > 3 else 108) + (300 - 100) * ma; gx = x2 + 158 * mb; print('edge of his face', round(fx), 'edge of her face', round(gx), 'apart', round(gx - fx), 'mm')
