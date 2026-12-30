"""Page 10: the burnt city. From the map in Koda Shigetomo's book of 1910 (NDL 991732, frame 158, public domain), turned with north to the top;
all inside his line of the burnt area is red.   python3 -I n10_burnt.py <map_n.png> <images>"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
S, O = sys.argv[1:3]; Image.MAX_IMAGE_PIXELS = None
a = Image.open(S).convert('L'); W, H = a.size
d = ImageDraw.Draw(a)                                                    # the book's frame, legend and compass marks go; the bow of the fold too
for b in ((0, 0, W, 470), (0, 0, 130, H), (3130, 0, W, H), (0, 4225, W, H), (330, 780, 700, 1960), (100, 2960, 285, 3010)): d.rectangle(b, fill=255)
for x, y, r in ((1065, 655, 82), (378, 2205, 78), (2668, 2975, 88), (1690, 4130, 80)): d.ellipse((x - r, y - r, x + r, y + r), fill=255)
g = np.asarray(a.filter(ImageFilter.GaussianBlur(1.6))); ink = g < 140
l, n = nd.label(ink, np.ones((3, 3))); sz = np.bincount(l.ravel()); ink = ink & (sz[l] > 150)
POLY = [[(2190,540),(2250,740),(2400,980),(2590,1270),(2590,1500),(2530,1965),(2405,1965),(2400,2250),(2350,2390),(2000,2450),(1700,2475),(1370,2455),(1040,2400),(1060,2290),(1180,2050),(1190,1322),(1360,1315),(1372,1250),(1320,1000),(1355,775),(1440,760),(1470,700),(1650,700),(1700,645),(2000,645),(2015,560)],
        [(2268,2830),(2250,3040),(2225,3090),(2235,3280),(2140,3335),(2160,3850),(1560,3865),(1440,3865),(1440,3610),(1262,3530),(1240,3350),(1190,3330),(1180,2850),(1500,2830),(2250,2790)],
        [(1130,3700),(850,3690),(700,3715),(590,3700),(562,3600),(562,3300),(505,3215),(405,3195),(420,2900),(462,2590),(700,2650),(960,2690),(1045,2790),(1058,3000),(1085,3300)]]
m = Image.new('L', (W, H), 0); dm = ImageDraw.Draw(m)
for p in POLY: dm.polygon(p, fill=255)
rng = np.random.default_rng(1837); wob = nd.gaussian_filter(rng.standard_normal((H // 4 + 1, W // 4 + 1)), 5); wob = nd.zoom(wob / wob.std(), 4, order=1)[:H, :W]
burnt = nd.gaussian_filter(np.asarray(m, 'float32') / 255, 7) + wob * .10 > .5            # the edge of a fire is not a ruler's edge
lines = ink & ~nd.binary_dilation(burnt, iterations=6)
R, C, K = np.array((181, 18, 27.)), np.array((250, 244, 230.)), np.array((20, 18, 17.))
soft = lambda q, s: nd.gaussian_filter(q.astype('float32'), s)[..., None]
out = K + (C - K) * .62 * np.clip(soft(lines, 1) * 1.3, 0, 1); q = np.clip(soft(burnt, 1.5), 0, 1); out = out * (1 - q) + R * q
lab = np.clip(soft(ink & burnt, 1) * 1.35, 0, 1); out = out * (1 - lab) + K * lab
im = Image.fromarray(out.clip(0, 255).astype('uint8')).crop((290, 460, 3130, 4230)); print(im.size); im.save(O + '/n10-burnt.png')
if len(sys.argv) > 3: im.resize((im.width // 3, im.height // 3), Image.LANCZOS).save(sys.argv[3])
