"""Issue 007 page 14: five wood engravings from Manuel A. Fuentes, Lima, or Sketches of the Capital of Peru (London,
Trübner, 1866; archive.org limaorsketcheso00fuenrich, NOT_IN_COPYRIGHT; Fuentes d. 1889, the engravers working in 1866).
Each is cropped from its page with a little of the paper round it; nothing else is changed.
  leaf 214, p. 126 "Indian picantera."          leaf 235, p. 145 "Chichera (chicha-seller) of the Acho."
  leaf 298, p. 196 "The lechera (milkwoman)."   leaf 299, p. 197 "Indian heladero (ice-man)."
  leaf 294, p. 194 "The biscochero (pieman)." (leaf 297, p. 195, "Baker delivering bread.", was cut and not used.)
Run: python3 -I p14_sellers.py leafdir_V4 leafdir_P14 outdir"""
import sys
from PIL import Image
v4, p14, out = sys.argv[1:4]
CROPS = {'picantera': (v4 + '/fuen_leaf0214.jpg', (770, 1270, 1697, 2597)),
         'chichera': (p14 + '/fuen_leaf0235.jpg', (537, 1519, 1537, 2919)),
         'lechera': (p14 + '/fuen_leaf0298.jpg', (750, 690, 1650, 1775)),
         'heladero': (p14 + '/fuen_leaf0299.jpg', (590, 1000, 1360, 2400)),
         'biscochero': (p14 + '/fuen_leaf0294.jpg', (800, 300, 1700, 1640))}
for name, (src, box) in CROPS.items():
    c = Image.open(src).convert('RGB').crop(box)
    c.save(f'{out}/p14_{name}.jpg', quality=95)
    print(name, c.size, round(c.size[0] / c.size[1], 3))
