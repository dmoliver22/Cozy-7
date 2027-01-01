"""Page 5: Santiago de Cardenas as he drew himself in the manuscript of his book (Lima, 1760s): on a pedestal, a pair of wings in one hand, a stone in the other. Traced by us from a photograph of the page; the figure and the scroll are laid on cream so that they stand on the red, and the torn edge of the page is left away. His Latin is as he wrote it.
python3 -P art/n05_wings.py <folder of the downloads> images"""
import sys, os, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from skimage import measure
from engrave import INK, CREAM
SRC, OUT = sys.argv[1], sys.argv[2]
g = np.asarray(Image.open(f'{SRC}/dl-E/cardenas_self_max.jpg').convert('L').crop((628, 22, 1760, 1742)), float); K = 2
g = nd.zoom(nd.gaussian_filter(g, 1.3), K, order=1); H, W = g.shape
bg = nd.gaussian_filter(nd.maximum_filter(nd.gaussian_filter(g, 4), 61), 30); v = g / bg
def poly(*p): im = Image.new('L', (W, H), 0); ImageDraw.Draw(im).polygon([(x * K, y * K) for x, y in p], fill=255); return np.asarray(im) > 0
keep = poly((555, 0), (1060, 20), (1050, 130), (850, 175), (840, 330), (1095, 205), (1095, 712), (700, 900), (670, 980), (640, 1390), (735, 1490), (735, 1694), (34, 1700), (30, 1520), (100, 1440), (170, 1150), (230, 1000), (270, 860), (110, 830), (110, 640), (230, 600), (290, 330), (380, 240), (380, 80), (560, 75)) & ~poly((1018, 10), (1065, 10), (1065, 42), (1046, 36), (1018, 36)) & ~poly((575, 500), (612, 500), (612, 548), (575, 548)) & ~poly((820, 0), (1012, 0), (1012, 42), (940, 50), (820, 42)) & ~poly((592, 1312), (625, 1312), (625, 1346), (592, 1346)) & ~poly((540, 1700), (596, 1652), (640, 1622), (712, 1618), (712, 1700))      # the drawing itself, without the edges of the photograph and a blot
text = poly((640, 480), (1075, 300), (1075, 640), (640, 860)) | poly((60, 1480), (610, 1420), (700, 1530), (700, 1690), (60, 1690))
ink = np.where(text, v < .675, v < .61); soft = np.where(text, v < .78, v < .73); lab, k = nd.label(soft, np.ones((3, 3))); has = nd.maximum(ink, lab, range(k + 1)); ink = (has > 0)[lab] & soft & (lab > 0) & keep     # a faint line counts where it joins a dark one
lab, k = nd.label(ink, np.ones((3, 3))); size = nd.sum(ink, lab, range(k + 1)); ink = np.where(text, (size > 90)[lab], (size > 260)[lab]) & (lab > 0)                                       # the dust of the paper goes
ink = nd.gaussian_filter(ink.astype(float), 1.5) > .5
man = poly((487, 92), (530, 108), (556, 135), (565, 185), (560, 228), (543, 232), (530, 235), (522, 262), (520, 285), (545, 316), (560, 312), (600, 316), (660, 306), (700, 292), (722, 250), (745, 200), (742, 185), (757, 178), (762, 150), (803, 150), (803, 190), (810, 192), (800, 205), (792, 260), (775, 310), (745, 345), (700, 372), (640, 395), (590, 412), (575, 440), (560, 490), (552, 530), (575, 545), (610, 565), (590, 590), (583, 620), (575, 680), (558, 740), (550, 785), (560, 850), (545, 900), (525, 940), (520, 1000), (370, 1000), (362, 860), (365, 780), (362, 740), (358, 660), (355, 585), (330, 555), (400, 522), (390, 490), (385, 425), (370, 440), (345, 500), (325, 560), (300, 630), (293, 655), (308, 700), (303, 740), (285, 795), (240, 828), (190, 830), (145, 810), (128, 770), (135, 725), (165, 692), (205, 690), (243, 650), (250, 632), (238, 625), (245, 570), (270, 480), (300, 410), (335, 350), (390, 318), (438, 285), (438, 262), (425, 235), (402, 235), (410, 190), (413, 140), (440, 108)) & ~poly((437, 772), (474, 772), (484, 800), (479, 900), (480, 968), (408, 982), (420, 905), (438, 850))
scroll = poly((637, 485), (700, 465), (760, 425), (820, 380), (890, 335), (960, 315), (1020, 292), (1060, 260), (1075, 218), (1082, 260), (1075, 310), (1082, 370), (1062, 400), (1060, 470), (1077, 535), (1062, 610), (1060, 690), (1070, 706), (1020, 738), (980, 770), (900, 805), (870, 832), (818, 848), (745, 865), (680, 888), (612, 930), (625, 870), (635, 780), (655, 690), (655, 610), (663, 545), (650, 500))
base = poly((240, 1018), (430, 980), (520, 962), (652, 922), (628, 985), (597, 1080), (597, 1100), (570, 1118), (568, 1150), (545, 1180), (528, 1215), (552, 1228), (558, 1265), (577, 1290), (572, 1320), (525, 1388), (560, 1390), (562, 1412), (627, 1405), (615, 1425), (615, 1535), (715, 1503), (720, 1560), (725, 1690), (36, 1695), (34, 1530), (50, 1500), (100, 1485), (125, 1440), (135, 1380), (160, 1358), (190, 1345), (190, 1318), (230, 1300), (255, 1260), (258, 1230), (240, 1222), (235, 1197), (200, 1200), (183, 1185), (195, 1165), (215, 1090))
wings = poly((745, 152), (700, 150), (655, 125), (605, 90), (585, 50), (570, 8), (590, 30), (625, 52), (660, 60), (700, 85), (740, 102), (775, 92), (797, 80), (830, 95), (870, 100), (910, 66), (960, 60), (1000, 55), (1045, 40), (1000, 90), (970, 118), (920, 145), (860, 162), (820, 150), (790, 152))
body = nd.binary_dilation(man | scroll | base | wings | ink, iterations=3)
def path(m, tol):
    o = []
    for c in measure.find_contours(np.pad(nd.gaussian_filter(m.astype(float), 1.0), 1), .5):
        if len(c) < 14: continue
        c = measure.approximate_polygon(c - 1, tol); o.append('M' + 'L'.join(f'{x / K:.1f} {y / K:.1f}' for y, x in c[:-1]) + 'Z')
    return ''.join(o)
s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W // K} {H // K}"><path d="{path(body, 1.2)}" fill="{CREAM}" fill-rule="evenodd"/><path d="{path(ink, .75)}" fill="{INK}" fill-rule="evenodd"/></svg>'
open(f'{OUT}/n05-wings.svg', 'w').write(s); print(W // K, H // K, len(s) // 1024, 'KB')
