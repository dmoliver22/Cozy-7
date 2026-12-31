"""Trace the lettering on the cover of one of Sölvi Helgason's manuscripts (National Library of Iceland): the body of the letters and their
outline apart, because he used two colours too. python3 -P n02_letters.py <picture>  -> images/n02-name.svg"""
import sys, os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from skimage.measure import find_contours, approximate_polygon
H = os.path.dirname(os.path.abspath(__file__)); K = 6
im = Image.open(sys.argv[1]).convert('RGB').crop((60, 42, 576, 356)); W, Hh = im.size
b = np.asarray(im.resize((W * K, Hh * K), Image.BICUBIC)).astype(float)
R, G, B = [gaussian_filter(b[..., i], 2.0) for i in range(3)]
lum = (R + G + B) / 3; paper = gaussian_filter(lum, 200) + 22
green = gaussian_filter((G - B), 3)                            # the paper is blue, the letters are green
dark = paper - lum                                             # the outline is the darkest thing on the sheet
print('paper G-B', np.percentile(green, 20), 'letters', np.percentile(green, 97), 'dark', np.percentile(dark, [5, 50, 90, 97]))
def trace(field, level, least, hole=0):
    out = []
    for c in find_contours(field, level):
        a = .5 * np.sum(c[:-1, 1] * c[1:, 0] - c[1:, 1] * c[:-1, 0]) / K / K
        cy, cx = c.mean(0) / K
        if abs(a) < least or cy > 300 or cx > 509 or cy < 4 or (abs(a) < 30 and cy > 288): continue
        p = approximate_polygon(c, .8)[:-1] / K
        out.append('M' + 'L'.join('%.2f %.2f' % (x, y) for y, x in p) + 'Z')
    return ''.join(out)
lo, hi = np.percentile(green, 20), np.percentile(green, 97)
body = np.maximum((green - lo) / (hi - lo) * 2, (dark - 30) / 14)   # either green enough or dark enough
fill, line = trace(body, 1.0, 14), trace(dark, 62, 2)
open(H + '/../images/n02-name.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="2 4 510 304"><path d="{fill}" fill="#B5121B" fill-rule="evenodd"/><path d="{line}" fill="#141211" fill-rule="evenodd"/></svg>'); print(W, Hh, len(fill), len(line))
