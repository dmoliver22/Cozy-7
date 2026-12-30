"""Page 16. The painted board from Dandan-Uiliq, D.X.4: the servant, the basket, the princess. From the plate in A. Stein, Ancient Khotan (1907), vol. II, pl. LXIII (public domain).
The printed grain of the plate is taken down and the drawn line kept; nothing is painted in. Cropped close on the two faces and the pointing hand; the broad stains are lifted to a middle grey. n16_princess.py <crop of the plate> <out.jpg>"""
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
from skimage.restoration import denoise_nl_means
im = Image.open(sys.argv[1]).convert('RGB').crop((332, 180, 1908, 936)); a = np.asarray(im).astype(np.float32) / 255
g = .20 * a[..., 0] + .45 * a[..., 1] + .35 * a[..., 2]                                    # the red-brown drawing is darkest in green and blue
w = gf(g, 46); g = g / (.35 * gf(g, 160) + .65 * np.where(w > gf(g, 160), gf(g, 160), w)) * g.mean(); lo, hi = np.percentile(g, (1.5, 99.3)); g = np.clip((g - lo) / (hi - lo), 0, 1)
s = denoise_nl_means(g, patch_size=5, patch_distance=7, h=.105, sigma=.05, fast_mode=True); s = .82 * s + .18 * gf(g, .8)
n = Image.fromarray((s * 65535).astype(np.uint16).astype(np.int32), 'I').convert('F').resize((im.width * 2, im.height * 2), Image.BICUBIC); s = np.asarray(n) / 65535
s = np.clip(s + .9 * (s - gf(s, 3.2)) + .35 * (s - gf(s, 14)), 0, 1); s = np.clip((s - .10) / .80, 0, 1); s = s * s * (3 - 2 * s) * .55 + s * .45; s = s ** .80
ink, cream = np.array([20, 18, 17.]), np.array([250, 244, 230.])
Image.fromarray((ink + (cream - ink) * s[..., None]).round().astype(np.uint8)).save(sys.argv[2], quality=90, subsampling=0, dpi=(300, 300)); print(im.size, 296 * im.height / im.width)
