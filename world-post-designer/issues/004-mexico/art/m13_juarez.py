# Page 13: Benito Juarez, charcoal portrait by Ramon Casas (1866-1932), printed in Justo Sierra, Juarez: su obra y su tiempo (Barcelona and Mexico, 1905-06), plate facing p. 26.
# Scan: archive.org item jurezsuobraysu00sier (University of Toronto), leaf 39. Public domain: published 1905, artist died 1932.
# We cut the figure out of its shaded background, printed the charcoal in ink over red, and left the paper of the face and the shirt light. Nothing is drawn in or altered.
# usage: python3 -P art/m13_juarez.py <leaf 39 jpg> <out dir>
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, grey_erosion
INK, RED, CREAM = [np.array(c, float) for c in ((20, 18, 17), (181, 18, 27), (250, 244, 230))]
src = Image.open(sys.argv[1]).convert('L')
W, H = 312, 240                       # the panel, mm
Q = 8                                 # px per mm out
FW = 252                              # width of the figure (1522 source px), mm
HX, HY = 214, 14                      # where the crown of the head goes, mm
k = 1522 / FW                         # source px per mm
ox, oy = 1137 - HX * k, 688 - HY * k  # source coordinates of the panel's corner
def h(pts): return [(820 + x, 640 + y) for x, y in pts]
def b(pts): return [(340 + x / .75, 1300 + y / .75) for x, y in pts]
HEAD = h([(124, 640), (108, 592), (90, 545), (74, 490), (65, 430), (64, 395), (69, 365), (77, 345), (76, 318), (72, 309), (60, 303), (66, 296), (79, 285), (80, 255), (86, 210), (103, 163), (130, 122), (170, 88), (215, 64), (270, 50), (330, 47), (390, 57), (440, 78), (482, 107), (518, 148), (543, 190), (558, 235), (564, 290), (562, 330), (577, 343), (586, 365), (580, 402), (562, 442), (547, 482), (532, 506), (512, 514), (490, 506), (476, 548), (462, 580)])
COAT = b([(420, 8), (330, 58), (232, 112), (206, 96), (176, 112), (132, 168), (98, 222), (60, 290), (20, 350), (-10, 420), (-10, 900), (1190, 900), (1190, 420), (1150, 330), (1118, 250), (1086, 180), (1046, 108), (1000, 82), (935, 68), (868, 68), (800, 36), (745, 4), (712, -45), (690, -70), (470, -40)])
FACE = HEAD + b([(700, -20), (690, 12), (566, 70), (466, 26)])
SHIRT = b([(461, 1), (484, 15), (529, 35), (560, 58), (567, 43), (615, 8), (660, -21), (699, -46), (704, -20), (690, 25), (650, 60), (660, 128), (640, 172), (604, 250), (566, 322), (528, 386), (508, 352), (480, 260), (464, 190), (466, 60)])
def mask(polys, blur):
    m = Image.new('L', (W * Q * 2, H * Q * 2), 0); d = ImageDraw.Draw(m)
    for p in polys: d.polygon([((x - ox) / k * Q * 2, (y - oy) / k * Q * 2) for x, y in p], fill=255)
    return gaussian_filter(np.asarray(m.resize((W * Q, H * Q), Image.LANCZOS), float) / 255, blur)
g = src.transform((W * Q, H * Q), Image.AFFINE, (k / Q, 0, ox, 0, k / Q, oy), Image.BICUBIC)
L = np.asarray(g, float)
body, face, shirt = mask([HEAD, COAT], 2.2), mask([FACE], 1.6), mask([SHIRT], 1.2)
light = gaussian_filter(grey_erosion(np.clip(face + shirt, 0, 1), size=(9, 9)), 1.2)
top = 196 + 22 * shirt                                    # the paper's own tone in face and shirt
d = np.clip((top - L) / (top - 46), 0, 1)
d = np.where(light > .5, d ** 1.02, np.clip(d * 1.12, 0, 1) ** .86)   # the coat a little fuller than the face
# the coat fades out to the sides and at the foot as Casas let it
yy, xx = np.mgrid[0:H * Q, 0:W * Q] / Q
d = d * body * np.clip((xx - 82) / 22, 0, 1)
paper = CREAM * (1 - shirt[..., None]) + np.array([255, 255, 255.]) * shirt[..., None]
base = RED * (1 - light[..., None]) + paper * light[..., None]
out = base * (1 - d[..., None]) + INK * d[..., None]
Image.fromarray(np.clip(out, 0, 255).astype('uint8')).save(sys.argv[2] + '/m13-juarez.jpg', quality=88, dpi=(Q * 25.4, Q * 25.4), subsampling=0)
print('collar at mm', [(round((x - ox) / k, 1), round((y - oy) / k, 1)) for x, y in b([(500, 24), (528, 250)])], 'source dpi', round(k * 25.4))
