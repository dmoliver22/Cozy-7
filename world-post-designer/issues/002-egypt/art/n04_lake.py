"""Pages 4 and 5: Lake Nasser over the villages of Old Nubia, photographed from the International Space Station on 16 June 2020; NASA iss063e028234, public domain. Turned by 180 degrees; north is at the upper left.
Printed in one ink: the desert is left as blank paper, the water is solid. Where type stands, the shadows of the rocks are taken out; the shoreline is never touched.
python3 -P art/n04_lake.py art/src/iss063e028234.jpg images   -> n04-lake-L.jpg (page x 10, 322 mm wide), n04-lake-R.jpg (page x 0, 322 mm wide), 429.3 mm high"""
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
src, out = sys.argv[1:3]; im = Image.open(src).convert('RGB').rotate(180); W, H = im.size; K = W / 644.0                         # px per mm
r = np.asarray(im.split()[0], 'float32'); r = nd.gaussian_filter(r, .7); v = ((r - 30) / (116 - 30)).clip(0, 1)
dark = nd.gaussian_filter(v, 2) < .30; lab, n = nd.label(dark); size = nd.sum(dark, lab, range(1, n + 1)); water = np.isin(lab, 1 + np.where(size > 60000)[0]); near = nd.binary_dilation(water, iterations=9)
v = np.where(v > .86, 1, v / .86 * .97) ** .74                                                                             # hills lighter for newsprint
v = np.where(water, v * .25, v)
y, x = np.mgrid[0:H, 0:W].astype('float32'); xm, ym = x / K + 10, y / K + 18                                             # spread millimetres
def ramp(a, b, t): return ((t - a) / (b - a)).clip(0, 1)
z = np.maximum.reduce([ramp(196, 172, xm), ramp(246, 236, xm) * ramp(306, 296, ym), ramp(196, 170, ym) * (xm < 345), ramp(520, 502, xm) * ramp(236, 224, ym) * ramp(322, 340, xm)]); del x, y, xm, ym
soft = 1 - nd.gaussian_filter(near.astype('float32'), 4); v = v + (1 - v) * z * soft
ink = np.array((20, 18, 17), 'float32'); rgb = (ink + (255 - ink) * v[..., None]).clip(0, 255).astype('uint8'); m = Image.fromarray(rgb); print(W, H, round(H / K, 1), 'mm high')
cut = round(322 * K); m.crop((0, 0, cut, H)).save(out + '/n04-lake-L.jpg', quality=91); m.crop((cut, 0, W, H)).save(out + '/n04-lake-R.jpg', quality=91); print(cut, W - cut)
