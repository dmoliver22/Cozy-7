"""The bone chart of 1818 (Wellcome Collection, L0038857, public domain) as pure ink: threshold against the local paper tone, then outlines.
python3 -P art/n03_bones.py bones-front.jpg images/n03-bones.svg <colour>"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
from skimage import measure, morphology as mo
im = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float)
Y0, Y1, X0, X1 = 262, 2836, 352, 2024
a = im[Y0:Y1, X0:X1]
bg = nd.percentile_filter(nd.zoom(a, .1, order=1), 80, size=13); bg = nd.zoom(nd.gaussian_filter(bg, 3), (a.shape[0] / bg.shape[0], a.shape[1] / bg.shape[1]), order=1)
k = a / bg; k = nd.zoom(k, 2, order=3); k = nd.gaussian_filter(k, 1.5)
ink = k < .66
def runs(m, axis, n):      # the printed frame: straight runs longer than n
    return nd.binary_dilation(nd.binary_opening(m, np.ones((n, 1) if axis == 0 else (1, n))), np.ones((9, 9)))
H2, W2 = ink.shape; fr = np.zeros_like(ink); e = 150
fr[:, :e] = runs(ink[:, :e], 0, 90); fr[:, -e:] = runs(ink[:, -e:], 0, 90)
k = np.where(fr, 1.0, k); k[int(.78 * H2):, :150] = 1.0
R = lambda x0, x1, y0, y1: k.__setitem__((slice(int(y0 * H2), int(y1 * H2)), slice(int(x0 * W2), int(x1 * W2))), 1.0)
R(0, .022, .15, .47); R(.03, .065, .82, .88); R(.985, 1, 0, .5); R(.99, 1, .68, .75); R(.9855, 1, .5, .6)
ink = k < .66
lab, n = nd.label(ink); sz = nd.sum(ink, lab, range(1, n + 1)); small = np.isin(lab, 1 + np.where(sz < 70)[0]); k = np.where(small, 1.0, k)
pad = np.pad(k, 2, constant_values=1.0); d = []; m = 0
for c in measure.find_contours(pad, .66):
    if len(c) < 8: continue
    c = measure.approximate_polygon(c, .55); m += len(c)
    d.append('M' + 'L'.join(f'{(x-2)/2:.1f} {(y-2)/2:.1f}' for y, x in c[:-1]) + 'Z')
h, w = a.shape
open(sys.argv[2], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><path fill="{sys.argv[3]}" fill-rule="evenodd" d="{"".join(d)}"/></svg>'); print(w, h, w / h, len(d), m)
