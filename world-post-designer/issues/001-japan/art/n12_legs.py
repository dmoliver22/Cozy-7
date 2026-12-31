"""Page 12: the road to Ise from the height of a dog. Walkers from Ise sangu meisho zue, vol. 4, 1797 (National Diet Library, pid 2555628, frame 6): paper to white, line to ink, one uncut piece.
python3 -I art/n12_legs.py <legs.jpg> images"""
import sys
import numpy as np
from scipy import ndimage
from PIL import Image, ImageFilter
a = Image.open(sys.argv[1]).convert('L'); Z = 3; print(a.size)
bg = np.asarray(a.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(24)).resize((a.width*Z, a.height*Z), Image.BICUBIC), 'float32')
g = np.asarray(a.resize((a.width*Z, a.height*Z), Image.LANCZOS).filter(ImageFilter.GaussianBlur(3)), 'float32') / bg
t = np.clip((.70 - g) / .12 + .5, 0, 1); K = np.array((20, 18, 17)); x = K + (255 - K) * (1 - t[..., None])
im = Image.fromarray(x.clip(0, 255).astype('uint8'))
if len(sys.argv) > 3: x0, y0, x1, y1 = (int(v)*Z for v in sys.argv[3].split(',')); im = im.crop((x0, y0, x1, y1))
a = np.asarray(im).copy(); ink = a[..., 0] < 150; lab, n = ndimage.label(ink); size = np.bincount(lab.ravel()); far = ndimage.distance_transform_edt(~np.isin(lab, np.nonzero(size > 1500)[0][1:]))
for i, s in enumerate(ndimage.find_objects(lab), 1):                                  # specks of dirt that stand alone
    if size[i] < 1500 and far[s][lab[s] == i].min() > 70: p = tuple(slice(max(0, v.start - 9), v.stop + 9) for v in s); a[p] = 255
im = Image.fromarray(a); im = im.resize((3700, round(im.height*3700/im.width)), Image.LANCZOS); im.quantize(24, dither=Image.Dither.NONE).save(sys.argv[2] + '/n12-legs.png', optimize=True); print(im.size, round(im.width/im.height, 4))
