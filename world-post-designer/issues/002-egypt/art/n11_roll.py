"""Page 11: the first four columns of Petiese's petition (Papyrus Rylands 9), as one strip that reads from right to left. F. Ll. Griffith, Catalogue of the Demotic Papyri in the John Rylands Library, vol. I (1909), plates XXIII to XXVI (public domain; scan of the University of Michigan, archive.org 0981732.0001.001.umich.edu).
The plates were scanned in pure black and white. Made smaller, the fine specks turn back into the greys of the reed. The brown bands of the joins are lightened a little; line 3 of column 2 is printed in red. The columns stand a little apart, because the plates do.
python3 -P art/n11_roll.py art/src/ryl9 images"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
Image.MAX_IMAGE_PIXELS = None
src, out = sys.argv[1:3]; W_MM, GAP, DPI = 312.0, 1.6, 400; S = DPI / 25.4
INK, RED, REED = np.array((20, 18, 17.)), np.array((181, 18, 27.)), np.array((226, 218, 201.))
raw = []
for n in (4, 3, 2, 1):
    a = np.asarray(Image.open(f'{src}/col{n}.png').convert('L'), 'float32')[790:4700, 1500:6900] < 128
    d = nd.gaussian_filter(a.astype('float32'), 17)[::4, ::4] > .02; disk = (lambda y, x: x * x + y * y <= 225)(*np.ogrid[-15:16, -15:16]); d = nd.binary_closing(np.pad(d, 40), disk)[40:-40, 40:-40]; d = nd.gaussian_filter(nd.binary_opening(d, np.ones((9, 9))).astype('float32'), 4) > .55; lab, m = nd.label(d); size = np.bincount(lab.ravel()); size[0] = 0
    keep = np.isin(lab, np.where(size > 9000)[0]); r, c = np.where(keep.any(1))[0], np.where(keep.any(0))[0]; y0, y1, x0, x1 = r[0] * 4, r[-1] * 4 + 4, c[0] * 4, c[-1] * 4 + 4
    k = np.kron(keep, np.ones((4, 4), bool))[: a.shape[0], : a.shape[1]]; raw.append((n, a[y0:y1, x0:x1], k[y0:y1, x0:x1])); print(n, (y0, y1, x0, x1))
k = (W_MM - GAP * 3) * S / sum(r[1].shape[1] for r in raw); H = round(max(r[1].shape[0] for r in raw) * k) + 2; W = round(W_MM * S); sheet = np.zeros((H, W, 4)); x = 0
for n, a, m in raw:
    w, h = round(a.shape[1] * k), round(a.shape[0] * k); f = lambda q: np.asarray(Image.fromarray((q * 255).astype('uint8')).resize((w, h), Image.LANCZOS), 'float32') / 255
    d, al = f(a), f(m); back = nd.gaussian_filter(d, .75 * S); d = (d - .62 * back).clip(0, 1) / (1 - .62 * back).clip(.3, 1)                       # what is dark all round is the reed or a stain, not a stroke
    t = ((d - .30) / (.74 - .30)).clip(0, 1) ** 1.1; tone = .10 * d.clip(0, 1) + .08 * back.clip(0, 1) + .82 * t
    col = np.broadcast_to(INK, (h, w, 3)).copy()
    if n == 2: rows = .1722 - .003, .2119 - .003; col[round(rows[0] * h):round(rows[1] * h), round(.04 * w):round(.975 * w)] = RED; print('line 3: y', round((rows[0] + rows[1]) / 2 * h / S, 1), 'mm, x', round(x / S, 1), 'to', round((x + w) / S, 1))
    g = REED * (1 - .10 * back.clip(0, 1))[..., None]; sheet[:h, x:x + w, :3] = g * (1 - tone[..., None]) + col * tone[..., None]; sheet[:h, x:x + w, 3] = ((al - .4) / .3).clip(0, 1) * 255; x += w + round(GAP * S)
im = Image.fromarray(sheet[:, :W].clip(0, 255).astype('uint8'), 'RGBA'); im.quantize(160, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(out + '/n11-roll.png', dpi=(DPI, DPI), optimize=True); print('strip', W_MM, 'x', round(H / S, 1), 'mm')
