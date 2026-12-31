"""Page 2: Naguib and Nasser, "In President Naguib's house, offering a cigarette to the late Gamal Abdel Nasser, 1954" (Naguib, Kuntu ra'isan li-Misr, 1984, p. 400, picture 2); public domain in Egypt. Screened again.
python3 -P art/n02_two.py art/src/naguib-p400.jpg images"""
import sys, numpy as np
from PIL import Image, ImageFilter
src, out = sys.argv[1:3]
im = Image.open(src).convert('L').filter(ImageFilter.GaussianBlur(3)); quad = ((322, 1290), (296 + 20, 2452), (1360, 2466), (1384, 1312))       # corners: top left, bottom left, bottom right, top right
W_MM, H_MM, DPI = 96.0, 104.0, 300; S = DPI / 25.4; w, h = round(W_MM * S), round(H_MM * S); p = .74 * S
im = im.transform((w, h), Image.QUAD, [v for q in quad for v in q], Image.BICUBIC); g = np.asarray(im, 'float32')
v = ((g - np.percentile(g, 1)) / (np.percentile(g, 98) - np.percentile(g, 1))).clip(0, 1) ** .8
y, x = np.mgrid[0:h, 0:w].astype('float32'); a = np.pi / 4; u, z = (x*np.cos(a) + y*np.sin(a)) / p * 2*np.pi, (-x*np.sin(a) + y*np.cos(a)) / p * 2*np.pi
t = (np.cos(u) + np.cos(z)) / 4 + .5; s = np.sort(t[:400, :400].ravel()); c = ((np.interp(t, s, np.linspace(0, 1, s.size)) - v) * p * .9 + .5).clip(0, 1)
Image.fromarray((255 - c[..., None] * (255 - np.array((20, 18, 17)))).astype('uint8')).save(out + '/n02-two.png', dpi=(DPI, DPI)); im.save('/tmp/claude-0/s/504754327388/scratchpad/egypt/h23.png')
