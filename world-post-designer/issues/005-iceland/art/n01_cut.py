"""Trace Sölvi Helgason's cut paper (National Gallery of Iceland, LÍ-9424; he died in 1895) into clean outlines.
   python3 -P n01_cut.py <the picture> <out.json>      The picture itself is not kept in the repository."""
import sys, json, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from skimage.measure import find_contours, approximate_polygon
im = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)
H, W = im.shape[:2]; K = 3
g = im[..., 1] * .6 + im[..., 2] * .4                      # the mount is dark red: green and blue tell the paper from it best
g[:, :60] = g[:12] = g[-14:] = 60; g[:, -30:] = 60; g[:95] = 60; g[905:] = 60   # nothing but the cut paper
big = np.asarray(Image.fromarray(np.clip(g, 0, 255).astype('uint8')).resize((W * K, H * K), Image.LANCZOS)).astype(float)
big = gaussian_filter(big, 1.1)
bg = gaussian_filter(np.minimum(big, 130), 60)
cs = find_contours(big, 140)
out = []
for c in cs:
    a = .5 * np.sum(c[:-1, 1] * c[1:, 0] - c[1:, 1] * c[:-1, 0]) / K / K
    if abs(a) < 6: continue
    p = approximate_polygon(c, .9)[:-1] / K
    if len(p) < 3: continue
    out.append((a, [[round(float(x), 2), round(float(y), 2)] for y, x in p]))
xs = [q[0] for a, p in out for q in p]; ys = [q[1] for a, p in out for q in p]
print(len(out), sum(len(p) for a, p in out), min(xs), max(xs), min(ys), max(ys))
json.dump({'w': W, 'h': H, 'paths': [p for a, p in out]}, open(sys.argv[2], 'w'))
