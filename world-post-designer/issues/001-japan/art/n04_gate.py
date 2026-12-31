"""The shut gate, Musashi abumi 1661 (National Diet Library 2537561, frame 16, public domain): each half squared up, clean ink, flames apart.
python3 -I n04_gate.py <ink16.png> <out dir> [preview]"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
Image.MAX_IMAGE_PIXELS = None; src, out = sys.argv[1:3]; a = Image.open(src)
INK, RED = (20, 18, 17), (181, 18, 27); W, H = 2640, 3400   # one half
HALF = {'L': [(100, 82), (2676, 57), (2700, 3428), (94, 3456)], 'R': [(2802, 46), (5404, 38), (5402, 3444), (2808, 3454)]}
def persp(q, w, h):   # output corner -> source corner
    A, b = [], []
    for (X, Y), (x, y) in zip([(0, 0), (w, 0), (w, h), (0, h)], q): A += [[X, Y, 1, 0, 0, 0, -X * x, -Y * x], [0, 0, 0, X, Y, 1, -X * y, -Y * y]]; b += [x, y]
    return np.linalg.solve(np.array(A, float), np.array(b, float))
# the book's own thin line runs along the top, black; it closes the board with the gate's name
# where the fire is, on a half drawn 800 x 1030 (the outline follows the heads, the two fish and the gate's roof); the place name stays black
FIRE = {'L': [(0, 9), (800, 9), (800, 98), (752, 103), (750, 68), (737, 36), (688, 36), (688, 105), (558, 105), (556, 50), (533, 50), (509, 62), (503, 80), (488, 84), (485, 104), (487, 118), (499, 130), (470, 160), (430, 147), (402, 133), (360, 119), (300, 108), (285, 112), (276, 121), (234, 121), (230, 109), (203, 110), (198, 120), (166, 120), (160, 110), (130, 113), (80, 108), (40, 107), (0, 111)],
        'R': [(0, 9), (800, 9), (800, 134), (750, 136), (700, 146), (670, 150), (640, 148), (590, 142), (566, 132), (540, 133), (500, 146), (465, 144), (445, 129), (420, 137), (390, 142), (340, 150), (290, 150), (250, 136), (0, 138)]}
NAME = (601, 0, 645, 96)
for k, q in HALF.items():
    im = a.transform((W, H), Image.PERSPECTIVE, persp(q, W, H), Image.BICUBIC); m = Image.new('L', (W, H), 0); dr = ImageDraw.Draw(m); dr.polygon([(x * W / 800, y * H / 1030) for x, y in FIRE[k]], fill=255); k == 'L' and dr.rectangle([v * s for v, s in zip(NAME, (W / 800, H / 1030) * 2)], fill=0)
    al = np.asarray(im); f = np.asarray(m) > 0; rgb = np.zeros((H, W, 4), 'uint8'); rgb[..., :3] = INK; rgb[f, :3] = RED; rgb[..., 3] = al
    Image.fromarray(rgb).save(f'{out}/n04_gate_{k}.png', optimize=False)
    if len(sys.argv) > 3: p = Image.new('RGB', (W, H), (250, 244, 230)); p.paste(Image.fromarray(rgb[..., :3]), mask=Image.fromarray(al)); p.resize((W // 2, H // 2), Image.LANCZOS).save(f'{sys.argv[3]}/gate_{k}.jpg', quality=85)
