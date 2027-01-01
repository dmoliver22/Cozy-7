"""Takes the screen interference (level bands, about 42 pixels apart) out of the 1902 front page. Only what is level, wide and repeats at that distance is removed; the drawing stays.
python3 -P art/deband.py in.jpg out.jpg"""
import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, gaussian_filter1d as g1
from skimage import color
a = np.asarray(Image.open(sys.argv[1]).convert('RGB')) / 255.; L = color.rgb2lab(a); H, W = L.shape[:2]; y = np.arange(H)[:, None]
lum = L[..., 0]; busy = gf(np.abs(lum - gf(lum, 6)), 14); calm = np.clip((15 - busy) / 9, 0, 1); light = np.clip((gf(lum, 18) - 30) / 22, 0, 1)
w = np.clip((560 - y) / 160, 0, 1) * light; w = np.maximum(w, np.clip((y - H * .60) / 120, 0, 1) * light * calm); w = gf(w, 8)
for c, gain in ((0, .85), (1, 1.15), (2, 1.15)):
    x = L[..., c]; d = 22 if c == 0 else 11
    m = np.clip(x - g1(x, 30, 0), -d, d)                                    # without the strong lines of the drawing
    for _ in range(2):                                                     # a band: level (wide blur along x), period about 42 (difference of two blurs along y)
        r = g1(m, 26 if c == 0 else 18, 1); b = g1(r, 5, 0) - g1(r, 19, 0); m = m - b * w; x = x - gain * b * w
    L[..., c] = x
for c in (1, 2): L[..., c] = L[..., c] * (1 - .35 * w) + gf(L[..., c], 9) * .35 * w
Image.fromarray((np.clip(color.lab2rgb(L), 0, 1) * 255).round().astype('uint8')).save(sys.argv[2], quality=91, subsampling=0)
