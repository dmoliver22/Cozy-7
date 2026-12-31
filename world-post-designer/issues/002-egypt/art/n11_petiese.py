"""Page 11: column 2 of Petiese's petition (Papyrus Rylands 9), from the photograph in F. Ll. Griffith, Catalogue of the Demotic Papyri in the John Rylands Library, vol. I (1909), plate XXIV (public domain).
The scan is pure black and white, so the fibres of the reed look like ink. Strokes thicker than a fibre stay ink, everything thinner and every stain wider than a stroke becomes a pale tone; line 3 is red.
python3 -P art/n11_petiese.py art/src/ryl9-col2.png images [--rows]"""
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
src, out = sys.argv[1:3]
a = np.asarray(Image.open(src).convert('L')) < 128
disk = lambda r: (lambda y, x: x * x + y * y <= r * r)(*np.ogrid[-r:r + 1, -r:r + 1])
d = nd.uniform_filter(a.astype('float32'), 7)                                     # how black it is round about: fibres are never solid
core = nd.binary_opening(d > .80, disk(4)); near = nd.binary_dilation(core, disk(6)); ink = (d > .52) & near
for _ in range(5): ink = nd.binary_dilation(ink, disk(2)) & (d > .60) | ink
wide = nd.uniform_filter(a.astype('float32'), 61); stain = nd.binary_dilation(nd.binary_opening(ink, disk(19)), disk(8)) | (wide > .74)      # broader than any stroke, or black all round
stain |= nd.binary_opening(nd.binary_closing(ink, np.ones((25, 1))), np.ones((230, 9)))                                                      # cracks that run down through the lines
ink &= ~stain; ink = nd.binary_opening(ink, disk(2)); lab, n = nd.label(ink); size = np.bincount(lab.ravel()); ink = (size > 330)[lab] & ink
sheet = nd.binary_fill_holes(nd.binary_closing(np.pad(nd.uniform_filter(a.astype('float32'), 41) > .075, 60), disk(22)))[60:-60, 60:-60]
hole = nd.uniform_filter(a.astype('float32'), 15) < .004; hole = nd.binary_opening(hole, disk(9)); lh, m = nd.label(hole); sh = np.bincount(lh.ravel()); hole = nd.binary_dilation((sh > 5200)[lh] & hole, disk(6))
sheet &= ~hole; lab, n = nd.label(sheet); size = np.bincount(lab.ravel()); size[0] = 0; sheet = lab == size.argmax()
if '--rows' in sys.argv:
    p = nd.gaussian_filter1d(ink[:, 400:3400].sum(1).astype(float), 14); print([i for i in range(20, len(p) - 20) if p[i] == p[i - 20:i + 21].max() and p[i] > 120])
INK, RED, CREAM = np.array((20, 18, 17.)), np.array((181, 18, 27.)), np.array((250, 244, 230.))
soft = np.asarray(Image.fromarray((a * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2)), 'float32') / 255
rgb = CREAM * .955 - (CREAM - INK) * (.13 * soft + .17 * nd.gaussian_filter((stain & (d > .5)).astype('float32'), 2))[..., None]
s = np.asarray(Image.fromarray((ink * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.3)), 'float32') / 255; s = ((s - .3) / .4).clip(0, 1)
col = np.broadcast_to(INK, rgb.shape).copy()
ROWS = [float(v) for v in open(src.replace('.png', '-rows.txt')).read().split()]
H, W = a.shape; x = np.arange(W)
for r in (3,):
    y0, y1 = (ROWS[r - 1] + ROWS[r - 2]) / 2 + 4, (ROWS[r - 1] + ROWS[r]) / 2 + 4; col[int(y0):int(y1)] = RED
rgb = rgb * (1 - s[..., None]) + col * s[..., None]
al = np.asarray(Image.fromarray((sheet * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(3)), 'float32'); al = ((al - 90) / 75).clip(0, 1) * 255
im = Image.fromarray(np.dstack([rgb, al]).clip(0, 255).astype('uint8'), 'RGBA'); b = im.getchannel('A').getbbox(); im = im.crop(b); print('box', b, im.size, 'rows as part of the height', [round((v - b[1]) / im.height, 4) for v in ROWS])
im.quantize(200, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(out + '/n11-petiese.png', dpi=(360, 360), optimize=True)                # a small palette: the file is a quarter of the size
