"""Page 13: Louis Le Breton, Pecheurs de tripang a la baie Raffles, lithograph printed in two tones, Paris 1846 (Dumont d'Urville, Atlas pittoresque, plate 115; National Library of Australia, nla.obj-136472267).
Cropped inside the printed frame; the lights opened a little for newsprint, nothing painted in or out."""
import sys
import numpy as np
from PIL import Image
im = Image.open('/tmp/claude-0/s/504754327388/scratchpad/australia/dl-R/tripang-nla.jpg').convert('RGB')
k = im.size[0] / 1800; x0, x1, y1 = 40, 1753, 1086; h = (x1 - x0) * 184 / 312
im = im.crop([round(v * k) for v in (x0, y1 - h, x1, y1)])
a = np.asarray(im, float) / 255
a = np.clip((a - .06) / .86, 0, 1) ** 1.02
Image.fromarray((a * 255).astype('uint8')).save(sys.argv[1] + '/k13-boat.jpg', quality=92); print(im.size, 'dpi', round(im.size[0] / 312 * 25.4))
