"""Page 13: the priest at the cell on Skellig Michael (National Library of Ireland on The Commons, no known copyright restrictions; images/p11-skellig.jpg), with the grey sky taken away and the straight left edge cut like a cliff. Nothing else is changed.
python3 -P art/n13_hut.py images/p11-skellig.jpg images/n13-hut.jpg     98 x 110 mm"""
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import gaussian_filter, label, binary_closing, binary_fill_holes
a = Image.open(sys.argv[1]).convert('L'); n = np.asarray(a).astype(float); H, W = n.shape
s = gaussian_filter(n, 1.2); L, k = label(s > 150); sky = np.isin(L, list(set(L[3][L[3] > 0]))); sky[:3] = True; sky[:, :12] |= np.arange(H)[:, None] < 430
yy, xx = np.mgrid[-7:8, -7:8]; rock = binary_fill_holes(binary_closing(np.pad(~sky, 20, mode='edge'), (xx**2 + yy**2) < 50))[20:-20, 20:-20]; rock[:60] = False
L, k = label(rock); rock = L == np.argmax(np.bincount(L.ravel())[1:]) + 1
lo, hi = np.percentile(n[rock], (1, 99)); g = np.clip((n - lo)/(hi - lo), 0, 1); g = np.clip((g - .5)*1.12 + .5, 0, 1)
R = np.random.default_rng(7); ys = np.arange(H); e = np.interp(ys, [0, 430, 520, 640, 760, 900, 1040, 1180, 1290, H], [0, 0, 26, 20, 54, 40, 78, 66, 104, 108]) + gaussian_filter(R.normal(0, 1, H), 9)*34 + gaussian_filter(R.normal(0, 1, H), 2.5)*7
rock &= np.arange(W)[None, :] >= np.where(ys > 440, e, 0)[:, None]          # the straight left edge of the picture cut as a cliff
f = gaussian_filter(rock.astype(float), .9); o = g*f + (1 - f); im = Image.fromarray((o*250 + 5*(1 - f)).clip(0, 255).astype('uint8'))
im = im.crop((0, 70, W, H)); im = im.filter(ImageFilter.UnsharpMask(2, 80, 2)); im.save(sys.argv[2], quality=90); print(im.size)
