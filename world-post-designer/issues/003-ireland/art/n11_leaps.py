"""Page 11: three lines of the lament in the Gaelic type of 1892 (Last Colonel of the Irish Brigade II, p. 329), cut out, smoothed and enlarged, white on nothing.
python3 -P art/n11_leaps.py <lc346-000.png> images"""
import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, zoom, label
a = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(np.float32)
bg = gaussian_filter(a, 60); d = np.clip((bg - a) / 150, 0, 1)            # ink 1, paper 0, the shadow of the gutter taken off
reg = d[3130:3440, 480:1760]; rows = (reg > .4).sum(1)
MM = {1: 150, 2: 226, 3: 296}; cuts = [(3165, 3250), (3250, 3336), (3336, 3424)]
for i, (y0, y1) in enumerate(cuts, 1):
    c = d[y0 - 8:y1 + 8, 480:1760].copy(); lab, n = label(c > .35)
    for k in range(1, n + 1):      # what belongs to the line above or below, and dust, goes
        yy = np.nonzero(lab == k)[0]; my = yy.mean()
        if my < 10 or my > c.shape[0] - 10 or len(yy) < 14: c[lab == k] = 0
    c[gaussian_filter((lab > 0).astype(np.float32) * (c > 0), 2.5) < .02] = 0
    xs = np.nonzero((c > .4).any(0))[0]; ys = np.nonzero((c > .4).any(1))[0]; c = c[max(ys[0] - 4, 0):ys[-1] + 5, xs[0] - 4:xs[-1] + 5]
    f = MM[i] / 25.4 * 420 / c.shape[1]; z = zoom(c, f, order=3); z = gaussian_filter(z, f * .85); 
    if i == 3:       # the thin join at the top of the a in "ar" did not print: closed again, or it looks like a dot, which means something in Irish
        from PIL import ImageDraw; m = Image.new('L', (z.shape[1], z.shape[0]), 0); ImageDraw.Draw(m).polygon([(3114, 97), (3120, 90), (3129, 92), (3131, 104), (3129, 122), (3120, 126), (3109, 116)], fill=255); z = np.maximum(z, gaussian_filter(np.asarray(m) / 255., 1.2)); q = gaussian_filter(np.clip((z - .43) / .14 * .5 + .5, 0, 1), 3.0) * .86; m = np.zeros_like(z); m[84:124, 3096:3140] = 1; m = np.clip(gaussian_filter(m, 5) * 1.3, 0, 1); z = z * (1 - m) + q * m
    al = np.clip((z - .43) / .07 * .5 + .5, 0, 1)
    im = np.full(al.shape + (4,), 255, np.uint8); im[..., 3] = (al * 255).astype(np.uint8)
    Image.fromarray(im, 'RGBA').save(f'{sys.argv[2]}/n11-leap{i}.png', dpi=(420, 420), optimize=True); print(i, c.shape, im.shape, 'mm', MM[i], round(MM[i] * c.shape[0] / c.shape[1], 1))
