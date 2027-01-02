"""Page 2: MS Ethiopian 3 (Wellcome Collection, Public Domain Mark), the whole scroll at its real size, 1,195 x 72 mm, cut into three lengths between lines of writing.
The black background of the scan and the museum's white mounts at both ends are made white, so that the edge of the skin is the edge of the picture; the lights are opened for newsprint. Nothing else is changed.
Also the changed name, enlarged. Scans: b23978090_0002 to _0005 at 1575 px wide (368 dpi at real size)."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd
D = '/tmp/claude-0/s/504754327388/scratchpad/ethiopia/dl-M/'; out = sys.argv[1]
a = np.concatenate([np.asarray(Image.open(D + f'ms3_q{i}.jpg').convert('RGB')) for i in '2345'], 0)
H, W = a.shape[:2]; PX = 17310 / 1195          # pixels per millimetre: the skin is 17,310 px long, the catalogue says 1,195 mm
f = a.astype(float); lum = f.max(2)
skin = nd.uniform_filter(lum, 7) > 52
# the museum's mounts: bright and nearly without colour
mount = (nd.uniform_filter(f.min(2), 9) > 150) & (nd.uniform_filter(f.max(2) - f.min(2), 9) < 70)
mount[2000:H - 1700] = False; mount[400:2000] = False
lab, n = nd.label(mount); big = nd.sum(mount, lab, range(1, n + 1)); mount = np.isin(lab, [i + 1 for i, v in enumerate(big) if v > 4000])
mount = nd.binary_dilation(mount, iterations=9)
skin &= ~mount; skin[:118] = False
skin = nd.binary_closing(skin, iterations=8); skin = nd.binary_opening(skin, iterations=8)
lab, n = nd.label(skin); big = nd.sum(skin, lab, range(1, n + 1)); skin = lab == 1 + int(np.argmax(big)); skin = nd.binary_fill_holes(skin)
skin = nd.binary_erosion(skin, iterations=2)
m = nd.gaussian_filter(skin.astype(float), 1.1)
b = np.clip((f / 255 - .05) / .80, 0, 1) ** .92 * 255
b = b * m[..., None] + 255 * (1 - m[..., None])
ys = np.where(skin.any(1))[0]; print('skin rows', ys.min(), ys.max(), 'mm', (ys.max() - ys.min()) / PX)
xs = np.arange(W) - W / 2
cuts = [lambda x: ys.min() - 5 + 0 * x, lambda x: 5546 + 0 * x, lambda x: 11490 + .06 * (x + W / 2 - 810), lambda x: ys.max() + 5 + 0 * x]
Y = np.arange(H)[:, None]
for i in range(3):
    c0, c1 = cuts[i](xs), cuts[i + 1](xs); in_ = (Y >= c0) & (Y < c1); k = skin & in_
    x0, x1 = np.where(k.any(0))[0][[0, -1]]; y0, y1 = np.where(k.any(1))[0][[0, -1]]
    p = np.where(in_[..., None], b, 255)[y0:y1 + 1, x0:x1 + 1]
    im = Image.fromarray(p.clip(0, 255).astype('uint8')); w, h = im.size
    print(f'e02-{i+1}', 'mm', round(w / PX, 2), round(h / PX, 2), 'x0 mm', round(x0 / PX, 1)); s = 300 / 25.4 / PX
    im.resize((round(w * s), round(h * s)), Image.LANCZOS).save(f'{out}/e02-{i+1}.jpg', quality=88)
# the changed name and the first name, each 1086 x 217 px of the full scan, for twice the real size (75 x 15 mm)
for k, name in ((1, 'e02-name'), (2, 'e02-first')):
    g = np.asarray(Image.open(D + f'ms3_n{k}.jpg').convert('RGB'), float) / 255; g = np.clip((g - .04) / .80, 0, 1) ** .92
    Image.fromarray((g * 255).astype('uint8')).save(f'{out}/{name}.jpg', quality=92); print(name, g.shape)
