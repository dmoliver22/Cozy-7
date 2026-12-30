"""Tanaka Shozo, old book plate (National Diet Library, Portraits 0290_1, public domain), cut out and printed in coarse dots: ink on cream, red behind.
python3 -I n13_face.py <tanaka1.jpg> <out.png> [dpi]      frame 312 x 447 mm"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
src, out = sys.argv[1:3]; dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 300
W, H = 312.0, 447.0; X0, Y0, PW = 110, 255, 590; k = PW / W; PH = H * k; PITCH, ANG = .78, 45; INK, CREAM, RED = (20, 18, 17), (250, 244, 230), (181, 18, 27)
OUT = [(385, 297), (392, 290), (402, 284), (415, 286), (423, 298), (440, 306), (455, 318), (470, 335), (486, 348), (501, 362), (511, 378), (516, 388), (531, 389), (546, 399), (551, 412), (546, 428), (553, 440), (563, 460), (569, 485), (571, 510), (573, 540), (568, 565), (560, 582), (545, 586), (533, 584),
       (532, 594), (538, 602), (542, 610), (560, 614), (580, 628), (650, 660), (690, 685), (715, 706), (730, 730), (745, 755), (760, 805), (775, 880), (790, 930), (834, 960), (834, 1207), (0, 1207), (0, 960), (52, 900), (55, 858), (64, 838), (104, 812), (119, 780), (122, 745), (130, 725), (150, 712), (200, 710), (210, 690), (225, 668), (250, 648), (280, 630), (301, 614),
       (298, 600), (281, 582), (276, 560), (267, 540), (271, 520), (261, 500), (265, 480), (271, 460), (267, 440), (279, 420), (287, 400), (296, 390), (300, 378), (309, 366), (323, 349), (336, 332), (353, 317), (370, 305)]
im = Image.open(src).convert('L'); S = 4; m = Image.new('L', (im.width * S, im.height * S), 0); ImageDraw.Draw(m).polygon([(x * S, y * S) for x, y in OUT], fill=255); m = m.filter(ImageFilter.GaussianBlur(3))
# where the hair is loose the strands themselves decide the edge: pale strands on the dark side, dark strands on the light side
px = np.asarray(im.resize(m.size, Image.BICUBIC).filter(ImageFilter.GaussianBlur(2.4)), 'float32'); lo = np.asarray(im.resize(m.size, Image.BICUBIC).filter(ImageFilter.GaussianBlur(30)), 'float32')
soft = np.asarray(m.filter(ImageFilter.GaussianBlur(26)), 'float32') / 255; hard = np.asarray(m, 'float32') / 255; yy, xx = np.mgrid[0:m.height, 0:m.width] / S
def zone(x0, x1, y0, y1, r=12): return ((xx - x0) / r).clip(0, 1) * ((x1 - xx) / r).clip(0, 1) * ((yy - y0) / r).clip(0, 1) * ((y1 - yy) / r).clip(0, 1)
def edge(d): return np.maximum(((soft + d.clip(-.45, .45) - .56) * 9 + .5).clip(0, 1), ((soft - .74) * 9).clip(0, 1))      # and no holes inside
zl, zr = zone(225, 312, 392, 612), zone(520, 600, 380, 596)
hard = hard * (1 - zl) + edge((px - lo) / 42) * zl; hard = hard * (1 - zr) + edge((lo - px) / 42) * zr
m = Image.fromarray((hard * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.6))
w, h = round(W / 25.4 * dpi), round(H / 25.4 * dpi); box = (X0, Y0, X0 + PW, Y0 + PH)
g = np.asarray(im.filter(ImageFilter.GaussianBlur(.6)).resize((w, h), Image.BICUBIC, box=box), 'float32'); mk = np.asarray(m.resize((w, h), Image.BICUBIC, box=tuple(v * S for v in box)), 'float32') / 255
t = ((g - 62) / (206 - 62)).clip(0, 1) ** .92; y = np.arange(h, dtype='float32')[:, None] / dpi * 25.4; x = np.arange(w, dtype='float32')[None, :] / dpi * 25.4
f = ((y - 262) / 26).clip(0, 1); t = t * (1 - f)                                     # the robe goes to solid black under the words
a = np.deg2rad(ANG); u = (x * np.cos(a) + y * np.sin(a)) / PITCH; v = (y * np.cos(a) - x * np.sin(a)) / PITCH
s = (np.cos(2 * np.pi * u) + np.cos(2 * np.pi * v)) / 4 + .5                          # 1 in the middle of a dot
d = 1 - t; ink = ((d * 1.06 - .03 - (1 - s)) * 5 + .5).clip(0, 1); ink[t <= .01] = 1; ink[t >= .985] = 0
C = np.array(CREAM, 'float32'); K = np.array(INK, 'float32'); R = np.array(RED, 'float32'); mk = ((mk - .5) * 3 + .5).clip(0, 1)
o = np.empty((h, w, 3), 'uint8')
for c in range(3): man = C[c] * (1 - ink) + K[c] * ink; o[..., c] = R[c] * (1 - mk) + man * mk
Image.fromarray(o).quantize(64, dither=Image.NONE).save(out, dpi=(dpi, dpi), optimize=True); print(w, h)
