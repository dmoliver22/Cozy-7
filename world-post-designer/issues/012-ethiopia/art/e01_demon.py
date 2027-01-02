"""Page 1: the captured demon of MS Ethiopian 23 (Wellcome Collection, Public Domain Mark), cropped close. Region fetched at full size: pct:28,33.6,38.6,6.4 of b24726047_0001.jp2. Colours are the manuscript's own; the lights are opened a little for newsprint."""
import sys
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
SRC = '/tmp/claude-0/s/504754327388/scratchpad/ethiopia/dl-M/dem_big.jpg'
W, H = float(sys.argv[2]) if len(sys.argv) > 2 else 312, float(sys.argv[3]) if len(sys.argv) > 3 else 312
im = Image.open(SRC).convert('RGB'); print(im.size)
X0, Y0, w = 20, 860, 2770      # crop, in source pixels: both upper eyes at the top, both lower eyes at the foot
h = round(w * H / W); im = im.crop((X0, Y0, X0 + w, Y0 + h))
a = np.asarray(im, float) / 255; a = np.clip((a - .03) / .88, 0, 1)
Image.fromarray((a * 255).astype('uint8')).save(sys.argv[1] + '/e01-demon.jpg', quality=90); print(w, h, 'dpi', round(w / W * 25.4))
