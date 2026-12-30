"""Page 14: Masaoka Shiki, old book plate (National Diet Library, Portraits 0329_1, public domain), cut out and printed in the issue's coarse dots, ink on white.
python3 -I n14_shiki.py <shiki1.jpg> <out.png> [dpi]     frame 150 x 154 mm"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
src, out = sys.argv[1:3]; dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 300
W, H = 150.0, 154.0; X0, Y0, PW = 140, 40, 448; PH = PW * H / W; PITCH = .78; K = np.array((20, 18, 17), 'float32')
OUT = [(152,672),(166,632),(181,592),(191,557),(187,541),(206,515),(236,490),(249,450),(262,404),(268,398),(240,388),(214,387),(194,383),(180,372),(172,347),(166,326),(165,309),(169,300),(157,289),(155,280),(163,271),(159,256),(161,240),(176,228),(190,211),(200,194),(198,175),(192,160),(206,129),(224,103),(251,77),(285,60),(320,52),(360,52),(400,61),(435,79),(462,104),(480,135),(488,170),(486,205),(477,240),(461,271),(441,302),(451,326),(461,356),(471,371),(500,385),(530,410),(550,440),(574,479),(590,503),(603,520),(603,684),(152,684)]
im = Image.open(src).convert('L'); S = 4; m = Image.new('L', (im.width * S, im.height * S), 0); ImageDraw.Draw(m).polygon([(x * S, y * S) for x, y in OUT], fill=255); m = m.filter(ImageFilter.GaussianBlur(9)).point(lambda v: max(0, min(255, (v - 118) * 14)))
w, h = round(W / 25.4 * dpi), round(H / 25.4 * dpi); box = (X0, Y0, X0 + PW, Y0 + PH); print(box, im.size)
im = Image.fromarray(np.pad(np.asarray(im)[:670, :588], ((0, 60), (0, 40)), mode='edge')); mm = Image.new('L', (im.width * S, im.height * S), 0); mm.paste(m, (0, 0))
g = np.asarray(im.filter(ImageFilter.GaussianBlur(1.5)).resize((w, h), Image.BICUBIC, box=box), 'float32'); mk = np.asarray(mm.resize((w, h), Image.BICUBIC, box=tuple(v * S for v in box)), 'float32') / 255
t = ((g - 58) / (196 - 58)).clip(0, 1) ** .86; y = np.arange(h, dtype='float32')[:, None] / dpi * 25.4; x = np.arange(w, dtype='float32')[None, :] / dpi * 25.4
a = np.deg2rad(45); u = (x * np.cos(a) + y * np.sin(a)) / PITCH; v = (y * np.cos(a) - x * np.sin(a)) / PITCH; s = (np.cos(2 * np.pi * u) + np.cos(2 * np.pi * v)) / 4 + .5
d = (1 - t) * .97 + .03; ink = ((d * 1.06 - .03 - (1 - s)) * 5 + .5).clip(0, 1); ink[t <= .01] = 1
ink = ink * mk; o = (255 + (K - 255) * ink[..., None]).clip(0, 255).astype('uint8')
Image.fromarray(o).quantize(32, dither=Image.NONE).save(out, dpi=(dpi, dpi), optimize=True); print(w, h)
