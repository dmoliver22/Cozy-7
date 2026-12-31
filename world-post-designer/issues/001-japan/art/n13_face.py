"""Tanaka Shozo, old book plate (National Diet Library, Portraits 0290_1, public domain), cut out and printed in coarse dots: ink on cream, red behind.
python3 -I n13_face.py <tanaka1.jpg> <out.png> [dpi]      frame 312 x 447 mm"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
src, out = sys.argv[1:3]; dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 300
W, H = 312.0, 447.0; X0, Y0, PW = 110, 255, 590; k = PW / W; PH = H * k; PITCH, ANG = .78, 45; INK, CREAM, RED = (20, 18, 17), (250, 244, 230), (181, 18, 27)
v4 = lambda P: [(220 + x / 4, 250 + y / 4) for x, y in P]                                # places read off a view four times as large, corner at (220, 250)
HEAD = v4([(345,1050),(328,960),(316,880),(308,800),(304,720),(312,640),(320,560),(342,496),(375,435),(420,385),(465,350),(510,312),(560,275),(605,230),(640,195),(680,165),(720,146),(760,143),(788,163),(806,195),(850,212),(895,240),(930,275),(975,310),(1020,340),(1060,375),(1100,420),(1135,465),(1163,520),(1184,560),(1196,612),(1192,700),(1178,760),(1180,850),(1185,950),(1191,1050),(1188,1130),(1168,1200),(1165,1262),(1190,1295),(1230,1352),(1285,1440)])
ROBE = [(560, 614), (580, 628), (650, 660), (690, 685), (715, 706), (730, 730), (745, 755), (760, 805), (775, 880), (790, 930), (834, 960), (834, 1207), (0, 1207), (0, 960), (52, 900), (55, 858), (64, 838), (104, 812), (119, 780), (122, 745), (130, 725), (150, 712), (200, 710), (210, 690), (225, 668), (250, 648), (280, 630), (301, 614)] + v4([(372,1400),(392,1320),(400,1260),(385,1200),(362,1140)])
HAIR = [v4([(330,590),(285,620),(250,680),(222,745),(238,830),(208,930),(182,1030),(232,1110),(250,1200),(262,1300),(285,1400),(324,1470),(420,1460),(430,1000)]), v4([(1150,535),(1215,545),(1275,575),(1312,640),(1315,700),(1290,745),(1325,815),(1362,885),(1398,965),(1392,1040),(1365,1080),(1400,1150),(1398,1220),(1360,1290),(1300,1325),(1225,1315),(1150,1265)])]
def smooth(P, n=3):                                                                      # corners rounded off
    for _ in range(n): P = [q for a, b in zip(P, P[1:] + P[:1]) for q in ((a[0]*.75+b[0]*.25, a[1]*.75+b[1]*.25), (a[0]*.25+b[0]*.75, a[1]*.25+b[1]*.75))]
    return P
im = Image.open(src).convert('L'); S = 4
def mask(P, blur=0): m = Image.new('L', (im.width * S, im.height * S), 0); ImageDraw.Draw(m).polygon([(x * S, y * S) for x, y in smooth(P)], fill=255); return np.asarray(m.filter(ImageFilter.GaussianBlur(blur)) if blur else m, 'float32') / 255
core = mask(HEAD + ROBE, 2.2)
# loose hair: thinner and thinner dots of paper outward, and every strand that stands out from what lies behind it
px = np.asarray(im.resize((im.width * S, im.height * S), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.6)), 'float32'); lo = np.asarray(Image.fromarray(px.astype('uint8')).filter(ImageFilter.GaussianBlur(22)), 'float32')
near = np.asarray(Image.fromarray((mask(HEAD + ROBE) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(60)), 'float32') / 255
L, Rr = (mask(p, 20) for p in HAIR); hl = ((L - .35) * 1.55).clip(0, 1) * (.28 + 1.0 * near + (px - lo) / 26).clip(0, 1); l2 = np.asarray(Image.fromarray(px.astype('uint8')).filter(ImageFilter.GaussianBlur(9)), 'float32')
n2 = np.asarray(Image.fromarray((mask(HEAD) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(26)), 'float32') / 255                              # solid only close to the head
gb = lambda s: np.asarray(Image.fromarray(px.astype('uint8')).filter(ImageFilter.GaussianBlur(s)), 'float32')
strand = (gb(5.5) - gb(24)) / 13                                                      # locks, not the grain of the plate
hr = ((Rr - .46 + .16 * strand.clip(-1, 1)) * 9).clip(0, 1)                             # on this side one white mass, its edge torn by the strands
m = Image.fromarray((np.maximum(core, np.maximum(hl, hr)) * 255).astype('uint8'))
w, h = round(W / 25.4 * dpi), round(H / 25.4 * dpi); box = (X0, Y0, X0 + PW, Y0 + PH)
g = np.asarray(im.filter(ImageFilter.GaussianBlur(.6)).resize((w, h), Image.BICUBIC, box=box), 'float32'); mk = np.asarray(m.resize((w, h), Image.BICUBIC, box=tuple(v * S for v in box)), 'float32') / 255
t = ((g - 62) / (206 - 62)).clip(0, 1) ** .92; up = lambda q: np.asarray(Image.fromarray((q.clip(0, 1) * 255).astype('uint8')).resize((w, h), Image.BICUBIC, box=tuple(v * S for v in box)), 'float32') / 255
hx = up(((Rr - .2) * 4).clip(0, 1) * (1 - core)); ht = up((.87 + strand * .42).clip(.2, .96)); t = t * (1 - hx) + ht * hx                 # paper with dark strands in it, as in the beard
edge = up(((mask(HEAD, 14) * (1 - mask(HEAD, 14)) * 4) ** 1.2) * ((Rr - .02) * 9).clip(0, 1)); t = np.maximum(t, edge * .62)          # the hard shadow down the cheek, softened
y = np.arange(h, dtype='float32')[:, None] / dpi * 25.4; x = np.arange(w, dtype='float32')[None, :] / dpi * 25.4
f = ((y - 262) / 26).clip(0, 1); t = t * (1 - f)                                     # the robe goes to solid black under the words
a = np.deg2rad(ANG); u = (x * np.cos(a) + y * np.sin(a)) / PITCH; v = (y * np.cos(a) - x * np.sin(a)) / PITCH
s = (np.cos(2 * np.pi * u) + np.cos(2 * np.pi * v)) / 4 + .5                          # 1 in the middle of a dot
d = 1 - t; ink = ((d * 1.06 - .03 - (1 - s)) * 5 + .5).clip(0, 1); ink[t <= .01] = 1; ink[t >= .985] = 0
C = np.array(CREAM, 'float32'); K = np.array(INK, 'float32'); R = np.array(RED, 'float32'); mk = np.where(mk < .03, 0, 1) * np.where(mk > .97, 1, ((mk * 1.12 - .06 - s) * 5 + .5).clip(0, 1))              # paper dots between the ink dots
o = np.empty((h, w, 3), 'uint8')
for c in range(3): man = C[c] * (1 - ink) + K[c] * ink; o[..., c] = R[c] * (1 - mk) + man * mk
Image.fromarray(o).quantize(64, dither=Image.NONE).save(out, dpi=(dpi, dpi), optimize=True); print(w, h)
