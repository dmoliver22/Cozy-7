"""Page 13: the title of the sheet itself, "The Bon Ton Skillig List." (Harvard, Houghton Library, EB8.A100.830b), in red, cut from the library's picture of it.   python3 -P art/n13_title.py skillig.jpg images"""
import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, zoom, label, rotate, sum as ndsum
a = np.asarray(Image.open(sys.argv[1]).convert('L').crop((196, 74, 826, 158)), float)
a = rotate(a, 1.75, reshape=False, mode='nearest', order=3)
bg = gaussian_filter(a, 25); d = np.clip((bg + 14 - a)/95, 0, 1); d = zoom(d, 8, order=3); d = gaussian_filter(d, 4.2); k = np.clip((d - .40)/.10, 0, 1)
lab, n = label(k > .5); s = ndsum(k > .5, lab, range(n + 1)); k *= (s[lab] > 700)
ys, xs = np.where(k > .5); k = k[ys.min() - 12:ys.max() + 12, xs.min() - 12:xs.max() + 12][..., None]
R, C = np.array([181, 18, 27.]), np.array([250, 244, 230.]); Image.fromarray((C + (R - C)*k).round().astype('uint8')).save(f'{sys.argv[2]}/n13-title.png', optimize=True); print(k.shape, k.shape[1]/k.shape[0])
