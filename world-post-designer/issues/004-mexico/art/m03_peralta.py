"""Page 3: Angela Peralta, from her own album of songs, Mexico City 1875 (public domain).
python3 -P art/m03_peralta.py <the scanned leaf, archive.org item b10644908, image 10, full size> images/m03-peralta.jpg
Only this is done to it: cropped, turned to grey, and the tint of the old paper taken out, so that the paper is white and the ink is black. Nothing in the face is touched."""
import sys
import numpy as np
from PIL import Image, ImageFilter
i = Image.open(sys.argv[1]).convert('RGB'); w, h = i.size
c = i.crop((int(w * .19), int(h * .16), int(w * .84), int(h * .82))).convert('L')
g = np.asarray(c).astype(float); H, W = g.shape
y, x = np.mgrid[0:H, 0:W]; e = ((x - W * .487) / (W * .356)) ** 2 + ((y - H * .496) / (H * .372)) ** 2     # the oval of the drawing
ink = np.clip((g - 38) / (204 - 38), 0, 1); ink = ink ** .92                                                 # inside: paper white at the brightest of the face
rim = np.clip((g - 60) / (186 - 60), 0, 1)                                                                   # outside: the tint goes, the twigs and the name stay
t = np.clip((e - .985) / .03, 0, 1); o = ink * (1 - t) + rim * t
im = Image.fromarray((o * 255).astype('uint8')).crop((int(W * .038), int(H * .046), int(W * .944), int(H * .938))); im = im.resize((1640, round(1640 * im.height / im.width)), Image.LANCZOS)
im.save(sys.argv[2], quality=92, dpi=(300, 300)); print(im.size)
