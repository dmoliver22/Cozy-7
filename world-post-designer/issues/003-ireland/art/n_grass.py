"""Lilian Bland's field: wheel marks in wet grass that stop. Drawn for the paper.
python3 -P art/n_grass.py images/n-grass.png [w h] mm      ink blades on nothing (transparent), 360 dpi"""
import sys, math, random
import numpy as np
from PIL import Image, ImageDraw
W, H = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else (322.0, 268.0)
SH = float(sys.argv[4]) if len(sys.argv) > 4 else 8.0; DPI = 360; SS = 2; K = DPI / 25.4 * SS
R = random.Random(1910); INK = 255
img = Image.new('L', (int(W * K), int(H * K)), 0); d = ImageDraw.Draw(img)
# camera: eye 1.5 m over the grass, horizon at the very top of the frame; f so that the near edge is 1.15 m away
EYE, F, HZ = 1.55, 262.0, -6.0           # metres, mm, mm
def proj(x, z): return W / 2 + SH + F * x / z, HZ + F * EYE / z
Zn = F * EYE / (H + 18 - HZ); Zf = 64.0
GAUGE, TYRE, END = .62, .075, 9.15 * .72 # half distance between the wheels, half width of a mark, where the marks stop (m from the eye)
def intrack(x, z):
    t = max(abs(abs(x) - GAUGE) / TYRE, 0); fade = 1 if z < END else 0
    return t, fade
blades = []
# rows from far to near, so that near blades cover far ones
z = Zf
while z > Zn * .93:
    sy = F * EYE / z; dz = z * z / (F * EYE) * max(.55, 1.15 * (1.9 / z) ** .5 * 1.7)
    dz = max(dz, z * .006)
    half = (W / 2 + 14) * z / F; n = int(2 * half / (.0150 * z ** .62))
    for _ in range(n): blades.append((z + R.uniform(-.5, .5) * dz, R.uniform(-half, half) - SH * z / F))
    z -= dz
blades.sort(reverse=True)
def blade(x, z, h, lean, w, bend):
    px, py = proj(x, z); s = F / z; hh = h * s; ww = max(.10, w * s); n = 7; L_, R_ = [], []
    for i in range(n + 1):
        t = i / n; bx = px + lean * hh * t + bend * hh * t * t; by = py - hh * t * (1 - .18 * abs(bend) * t); wt = ww * (1 - t) ** .8 / 2 + .02
        L_.append(((bx - wt) * K, (by) * K)); R_.append(((bx + wt) * K, (by) * K))
    return L_ + R_[::-1]
for z, x in blades:
    t, on = intrack(x, z); e = END + .10 * math.sin(x * 60)
    pressed = on and t < 1 + .18 * math.sin(z * 9 + x * 30) and z < e
    edge = z < e and 1 <= t < 1.75
    if pressed:
        if R.random() < .16:   # a flattened blade, lying along the mark
            px, py = proj(x, z); s = F / z; l = R.uniform(.05, .13) * s; a = R.uniform(-.5, .5)
            d.line([(px * K, py * K), ((px + l * math.sin(a) * .7) * K, (py - l * .32) * K)], fill=INK, width=max(1, int(.0028 * s * K)))
        continue
    h = R.gauss(.105, .028) * (1.12 if edge else 1); lean = R.gauss(.10, .24); side = (1 if abs(x) > GAUGE else -1) * (1 if x > 0 else -1)
    if edge: lean += .42 * side
    pts = blade(x, z, max(.03, h), lean, R.uniform(.0036, .0072), R.gauss(.1, .3))
    # a paper-white blade first now and then: the light in wet grass
    q = R.random()
    if q < .24: d.polygon(pts, fill=0)
    else: d.polygon(pts, fill=INK)
img = img.resize((img.width // SS, img.height // SS), Image.LANCZOS)
a = np.asarray(img).astype(np.float32); a = np.clip((a - 70) / 120, 0, 1) * 255
out = np.zeros(a.shape + (4,), np.uint8); out[..., :3] = (0x14, 0x12, 0x11); out[..., 3] = a.astype(np.uint8)
Image.fromarray(out, 'RGBA').save(sys.argv[1], optimize=True, dpi=(DPI, DPI)); print(len(blades), 'blades', out.shape, 'ink', round(float(a.mean() / 255), 2))
