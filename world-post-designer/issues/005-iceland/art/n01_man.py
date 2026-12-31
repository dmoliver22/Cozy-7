"""Front page: Sölvi Helgason's man among flowers (National Library of Iceland), traced from the library's picture into ink, red and cream.
python3 -P art/n01_man.py images   -> n01-man.svg; y Y0-Y1 of n02-man.jpg"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
from skimage import color, measure
OUT = sys.argv[1]; K = 5; X0, X1, Y0, Y1 = 5, 553, 9, 383
INK, CREAM, RED, WHITE = '#141211', '#faf4e6', '#B5121B', '#ffffff'
im = Image.open(f'{OUT}/n02-man.jpg').convert('RGB').crop((X0, Y0, X1, Y1)); W, H = im.size
im = im.resize((W * K, H * K), Image.LANCZOS)
lab = color.rgb2lab(np.asarray(im) / 255.0); L = nd.gaussian_filter(lab[..., 0], 1.5); a = nd.gaussian_filter(lab[..., 1], 2.6); b = nd.gaussian_filter(lab[..., 2], 2.6)
bg = nd.gaussian_filter(nd.percentile_filter(L[::K, ::K], 80, size=33), 8); bg = np.asarray(Image.fromarray(bg.astype('float32')).resize((W * K, H * K), Image.BICUBIC))
loc = nd.gaussian_filter(L, 26)
def paths(field, lev, amin, tol):
    f = np.pad(field, 1, constant_values=lev - 1e3); out = []
    for c in measure.find_contours(f, lev):
        if len(c) < 8: continue
        A = abs(np.sum(c[:-1, 0] * c[1:, 1] - c[1:, 0] * c[:-1, 1])) / 2 / K / K
        if A < amin: continue
        c = measure.approximate_polygon(c, tol)
        if len(c) < 4: continue
        out.append('M' + 'L'.join(f'{(x - 1) / K:.1f} {(y - 1) / K:.1f}' for y, x in c[:-1]) + 'z')
    return ''.join(out)
dark = np.maximum(46 - L, (loc - L) - 5.2)                # solid darks, and the lines that are darker than what lies round them
red = np.minimum(a - 12.5, 82 - L)
tone = np.minimum((66 - L) * .9, 9.5 - a)                     # greens and blues
# stains, folds and torn edges are not his: marks at the very edge go, and so do specks outside the face
yy, xx = np.mgrid[0:H * K, 0:W * K] / K; yy = yy + Y0; xx = xx + X0
edge = (xx < 6.5) | (yy < 12)
for f in (dark, red, tone): f[edge] = -9
for u0, v0, u1, v1 in ((0, 26, 8, 41), (139, 11, 145, 20), (299, 0, 318, 11), (337, 0, 347, 8), (243, 136, 250, 142), (310, 165, 317, 171), (274, 186, 279, 200)):    # seven specks of the paper, in millimetres of the print
    k = (xx - X0 > u0) & (xx - X0 < u1) & (yy - Y0 > v0) & (yy - Y0 < v1); dark[k] = -9; tone[k] = -9
face = (xx > 200) & (xx < 366) & (yy > 120) & (yy < 316)
def sweep(f, amin, keep=None, holes=0):
    n, k = nd.label(f > 0); size = nd.sum(np.ones_like(f), n, range(k + 1)) / K / K; small = size[n] < amin
    if keep is not None: small &= ~keep
    f[(n > 0) & small] = -1
    if holes:
        n, k = nd.label(f <= 0); size = nd.sum(np.ones_like(f), n, range(k + 1)) / K / K; f[(n > 0) & (size[n] < holes)] = 1
    return nd.gaussian_filter(np.clip(f, -6, 6), 1.2)
coat = (yy > 262) & (xx > 118) & (xx < 468) & (nd.gaussian_filter(L, 12) < 34)
dark[coat] = np.maximum(dark[coat], 6); inner = (yy > 330) & (xx > 130) & (xx < 455)
dark = sweep(dark, 7, face, 1.6); red = sweep(red, 7, None, 2); tone = sweep(tone, 24, None, 5)
n, k = nd.label(dark <= 0); size = nd.sum(np.ones_like(dark), n, range(k + 1)) / K / K; dark[(n > 0) & (size[n] < 30) & inner] = 6
fold = (xx > 274) & (xx < 288) & (yy > 118) & (yy < 226) & (nd.maximum_filter(L, 41) > 78); n, k = nd.label(dark > 0)
for i in np.unique(n[fold]):
    if i and (n == i).sum() / K / K < 14: dark[n == i] = -1
out = [f'<rect width="{W}" height="{H}" fill="{CREAM}"/>', f'<path d="{paths(tone, 0, 8, 1.5)}" fill="#d9d2c4" fill-rule="evenodd"/>', f'<path d="{paths(red, 0, 3, 1.2)}" fill="{RED}" fill-rule="evenodd"/>', f'<path d="{paths(dark, 0, .9, 1.0)}" fill="{INK}" fill-rule="evenodd"/>']
s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">' + ''.join(out) + '</svg>'
open(f'{OUT}/n01-man.svg', 'w').write(s); print(len(s) // 1024, 'KB', W, H)
