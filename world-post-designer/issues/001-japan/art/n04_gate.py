"""The shut gate, Musashi abumi 1661 (National Diet Library 2537561, frame 16, public domain): each half squared up, clean ink, flames apart.
python3 -I n04_gate.py <ink16.png> <out dir> [preview]"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
Image.MAX_IMAGE_PIXELS = None; src, out = sys.argv[1:3]; a = Image.open(src)
INK, RED = (20, 18, 17), (181, 18, 27); W, H = 2640, 3400   # one half
HALF = {'L': [(100, 104), (2676, 84), (2700, 3428), (94, 3456)], 'R': [(2802, 74), (5404, 60), (5402, 3444), (2808, 3454)]}
def persp(q, w, h):   # output corner -> source corner
    A, b = [], []
    for (X, Y), (x, y) in zip([(0, 0), (w, 0), (w, h), (0, h)], q): A += [[X, Y, 1, 0, 0, 0, -X * x, -Y * x], [0, 0, 0, X, Y, 1, -X * y, -Y * y]]; b += [x, y]
    return np.linalg.solve(np.array(A, float), np.array(b, float))
# where the fire is, on a half drawn 800 x 1030 (the outline follows the heads, the two fish and the gate's roof); the place name stays black
FIRE = {'L': [(0, 0), (800, 0), (800, 90), (752, 95), (750, 60), (737, 36), (688, 34), (690, 90), (704, 103), (549, 101), (549, 48), (482, 46), (488, 102), (526, 112), (470, 160), (430, 140), (402, 126), (360, 112), (300, 103), (230, 101), (203, 102), (198, 113), (166, 113), (160, 102), (130, 106), (80, 101), (40, 100), (0, 104)],
        'R': [(0, 0), (800, 0), (800, 126), (750, 128), (700, 138), (670, 142), (640, 140), (590, 134), (566, 124), (540, 125), (500, 138), (465, 136), (445, 121), (420, 129), (390, 134), (340, 142), (290, 142), (250, 128), (0, 130)]}
NAME = (603, 0, 643, 88)
for k, q in HALF.items():
    im = a.transform((W, H), Image.PERSPECTIVE, persp(q, W, H), Image.BICUBIC); m = Image.new('L', (W, H), 0); dr = ImageDraw.Draw(m); dr.polygon([(x * W / 800, y * H / 1030) for x, y in FIRE[k]], fill=255); k == 'L' and dr.rectangle([v * s for v, s in zip(NAME, (W / 800, H / 1030) * 2)], fill=0)
    al = np.asarray(im); f = np.asarray(m) > 0; rgb = np.zeros((H, W, 4), 'uint8'); rgb[..., :3] = INK; rgb[f, :3] = RED; rgb[..., 3] = al
    Image.fromarray(rgb).save(f'{out}/n04_gate_{k}.png', optimize=False)
    if len(sys.argv) > 3: p = Image.new('RGB', (W, H), (250, 244, 230)); p.paste(Image.fromarray(rgb[..., :3]), mask=Image.fromarray(al)); p.resize((W // 2, H // 2), Image.LANCZOS).save(f'{sys.argv[3]}/gate_{k}.jpg', quality=85)
