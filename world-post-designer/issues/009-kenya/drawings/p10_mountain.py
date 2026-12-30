"""Issue 009 page 10: a mountain by night with two routes on it. The mountain is the paper's own, made of numbers and cut to five tones like a
woodcut; it is not a survey, and the caption says so. Left route: Benuzzi, Balletto and Barsotti, 24 January to 10 February 1943 (No Picnic on
Mount Kenya, 1953: pp. 48-50, 157-159, 172, 203-207). Right route: Kisoi Munyao, early 1959 and December 1963 (Fullerton, 2007).
No flag is drawn. Usage: p10_mountain.py out.svg (SIZE=312x152)."""
import base64, io, math, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL
W, H, o = start('312x152'); del o[2]
NX, NY = int(W * 8), 1500
rnd = np.random.default_rng(1963)
kx = np.fft.rfftfreq(NX, 3.12 / NX)[None, :]; ky = np.fft.fftfreq(NY, 2.2 / NY)[:, None]; K = np.hypot(kx, ky) + 1e-9
def noise(f, w=0.45):                                         # noise in one band of sizes (f waves to the unit), the same in all directions
    g = np.fft.irfft2(np.fft.rfft2(rnd.standard_normal((NY, NX))) * np.exp(-(np.log(K / f) / w) ** 2), (NY, NX)); return g / g.std()
X = np.linspace(-1.56, 1.56, NX)[None, :]; Y = np.linspace(1.0, -1.0, NY)[:, None]      # Y: 1 is near, -1 is far
r = np.hypot(X, Y * 1.1)
def cone(x0, y0, h, w, p=1.0): return h * np.exp(-(np.hypot(X - x0, (Y - y0) * 1.1) / w) ** p)
Z = 0.40 * np.exp(-(r / 0.72) ** 1.35) + 0.10 * np.exp(-(r / 1.4) ** 2)
ridge = sum(m * (1 - np.abs(np.tanh(noise(f)))) for f, m in ((1.6, 1.0), (3.4, 0.62), (7.5, 0.30), (17, 0.11), (38, 0.035)))
ridge = (ridge - ridge.mean()) / ridge.std()
massif = (cone(0.045, 0.0, 0.47, 0.15, 1.15) + cone(-0.095, 0.02, 0.30, 0.11, 1.15) + cone(-0.37, 0.0, 0.25, 0.13, 1.1) + cone(0.36, -0.05, 0.17, 0.15, 1.15)
          + cone(-0.24, 0.0, 0.13, 0.12, 1.2) + cone(0.21, 0.05, 0.16, 0.12, 1.2) + cone(-0.62, 0.02, 0.08, 0.14, 1.2) + cone(0.58, 0.0, 0.08, 0.16, 1.2))
Z += massif * 0.92 + ridge * 0.044 * np.clip((Z + massif) / 0.36, 0.15, 1.3)
gy, gx = np.gradient(Z, 2.2 / NY, 3.12 / NX)
n = np.sqrt(gx**2 + gy**2 + 1); light = (0.62 * gx + 0.05 * gy + 0.55) / n                 # light from the left
S = Z * 124 + (1 - Y) * 0.5 * 30 - 7                                                       # height on the paper, mm
C = np.maximum.accumulate(S, axis=0)
px = 8; Hp = int(H * px); out = np.zeros((Hp, NX, 3), np.uint8)
rgb = lambda c: tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
T = np.array([rgb(c) for c in (INK, SOFT, PALE, CLAY, '#ffffff')], np.uint8); out[:] = T[0]
hh = (Hp - np.arange(Hp)) / px
grain = noise(160) * 0.022
for i in range(NX):
    k = np.searchsorted(C[:, i], hh); ok = k < NY; kk = k[ok]
    l = light[kk, i] + grain[kk, i]; z = Z[kk, i]
    snow = np.clip((z - 0.40) / 0.16, 0, 1)
    v = l + 0.22 * snow - 0.42 * np.clip((0.27 - z) / 0.14, 0, 1)                          # brighter with snow, dark in the forest
    q = np.digitize(v, (0.13, 0.27, 0.42, 0.60)); col = np.full((Hp, 3), T[0], np.uint8); col[ok] = T[q]; col[ok & (hh < C[0, i] + 0.2)] = T[0]; out[:, i] = col
top = np.array([C[-1, int((x + 0.5) * px) if x < W - 1 else NX - 1] for x in range(int(W))])
bio = io.BytesIO(); Image.fromarray(out).resize((int(W * 11.9), int(H * 11.9)), Image.LANCZOS).save(bio, 'PNG')
o.append(f'<image x="0" y="0" width="{W}" height="{H}" preserveAspectRatio="none" href="data:image/png;base64,{base64.b64encode(bio.getvalue()).decode()}"/>')
def sky(x): return H - top[int(max(0, min(W - 1, x)))]
pk = {k: (x, sky(x)) for k, x in {'B': max(range(152, 172), key=lambda x: top[x]), 'N': max(range(140, 152), key=lambda x: top[x]), 'L': max(range(108, 126), key=lambda x: top[x])}.items()}
print({k: (v[0], round(v[1], 1)) for k, v in pk.items()})
import random; q = random.Random(12)
for _ in range(150):
    x, y = q.uniform(2, W - 2), q.uniform(2, 100)
    if y < sky(x) - 4 and not (y < 50 and (x < 132 or x > 204)): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{q.choice((0.16, 0.2, 0.2, 0.3)):.2f}" fill="#fff"/>')
def route(pts, dash=None):
    from itertools import pairwise
    d = f'M{pts[0][0]:.1f},{pts[0][1]:.1f}'
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(0, i-1)], pts[i], pts[i+1], pts[min(len(pts)-1, i+2)]
        d += f' C{p1[0]+(p2[0]-p0[0])/6:.1f},{p1[1]+(p2[1]-p0[1])/6:.1f} {p2[0]-(p3[0]-p1[0])/6:.1f},{p2[1]-(p3[1]-p1[1])/6:.1f} {p2[0]:.1f},{p2[1]:.1f}'
    o.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="2.6"/><path d="{d}" fill="none" stroke="{RED}" stroke-width="1.4"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>')
def dot(x, y, r=1.9): o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{RED}" stroke="#fff" stroke-width="0.6"/>')
def tag(x, y, a, b, anchor='start', w=None):
    from typeset import width
    w = max(width(a, 3.3, 'Oswald', 700) + 0.2 * len(a), max(width(t, 3.4) for t in b)) + 4; h = 6.6 + 4.2 * len(b); x0 = x if anchor == 'start' else x - w
    o.append(f'<rect x="{x0:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="#fff"/>')
    text(o, x0 + 2, y + 4.6, a, 3.3, 'start', 'Oswald', 700, RED, ls=0.2)
    for i, t in enumerate(b): text(o, x0 + 2, y + 9.0 + 4.2 * i, t, 3.4)
L, N, B = pk['L'], pk['N'], pk['B']
route([(20, H - 14), (44, H - 22), (66, H - 38), (84, H - 48), (100, H - 62), (L[0] - 1, L[1] + 3)])
route([(292, H - 14), (262, H - 24), (238, H - 40), (214, H - 52), (190, H - 70), (174, H - 88), (B[0] + 2, B[1] + 4)])
dot(20, H - 14); dot(L[0] - 1, L[1] + 3); dot(292, H - 14); dot(B[0] + 1.6, B[1] + 4)
if os.environ.get('TAGS', '1') == '1':
    tag(4, H - 47, '24 JANUARY 1943', ['12.05 p.m.: out of the camp', 'by the garden gate.', '10 February: back in, by night'])
    tag(L[0] - 5, L[1] - 7, '6 FEBRUARY 1943', ['10.05 a.m.: Point Lenana'], 'end')
    o.append(f'<path d="M{B[0]+4:.1f},{B[1]+4:.1f} H203 V52" fill="none" stroke="#fff" stroke-width="0.4"/>')
    tag(199, 50, 'EARLY 1959', ['Batian, the highest point:', 'a T-shirt on a bamboo pole'])
    tag(199, 65, 'DECEMBER 1963', ['The top of the mountain:', 'the new flag of Kenya'])
finish(o, sys.argv[1], 'mountain')
