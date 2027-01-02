"""Page 4: the red cloth of Queen Mentewab's church, Dabra Sahay above Gondar, with its 380 mirrors, each one drawn (Guidi, Annales regum Iyasu II et Iyo'as, 1910-12, p. 99). And the other half of the page torn on the last page of Issue 011: James Bruce, Travels, 1790, vol. II, p. 606 (Wellcome Collection, Public Domain Mark), the printed words untouched."""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
out = sys.argv[1]; RED = '#B5121B'; N = 380
# They are set out as a rising sun, because the church's name means Mountain of the Sun: 19 rings of 20 mirrors, every second ring shifted by half a step, each ring smaller than the one outside it.
W, H, CX, CY = 226, 117, 113, 113.5; STEP = math.pi / 20; Q = (1 + .433 * STEP) / (1 - .433 * STEP)
rng = random.Random(11); items = []; n = 0; big = []
def mirror(x, y, r):
    a = rng.uniform(-.35, .35); R = r * .74; g = [circ(x, y, r, CREAM), circ(x, y, r * .87, 'none', RED, r * .075), circ(x, y, R, mix(.84))]
    c, s = math.cos(-.9 + a * .3), math.sin(-.9 + a * .3)
    def chord(d0, d1):                                        # a bar of light across the glass
        P = []
        for d, sg in ((d0, 1), (d1, -1)):
            d = max(-R * .98, min(R * .98, d)); h = math.sqrt(R * R - d * d); P += [(x - s * d + c * h * sg, y + c * d + s * h * sg), (x - s * d - c * h * sg, y + c * d - s * h * sg)]
        return P
    g.append(shape(chord(R * (-.1 + a), R * (.42 + a)), '#ffffff')); g.append(shape(chord(R * (.56 + a), R * (.68 + a)), '#ffffff')); return ''.join(g)
def star(x, y, L): return shape([(x + math.cos(t * math.pi / 4) * (L if t % 2 == 0 else L * .07), y + math.sin(t * math.pi / 4) * (L if t % 2 == 0 else L * .07)) for t in range(8)], '#ffffff') + circ(x, y, L * .12, '#ffffff')
R0 = 104.6
for k in range(19):
    r = R0 / Q ** k; m = r * STEP / 2 * .9
    for i in range(20):
        t = (i + (.25 if k % 2 else .75)) * STEP; x, y = CX + r * math.cos(t), CY - r * math.sin(t); items.append(mirror(x, y, m)); n += 1
        if k < 9: big.append((x, y, m))
assert n == N; keep = []
for g in rng.sample(big, len(big)):
    L = g[2] * 1.9
    if len(keep) < 9 and L < g[0] < W - L and L < g[1] < H - L and all(math.hypot(g[0] - q[0], g[1] - q[1]) > 30 for q in keep): keep.append(g)
for x, y, m in keep: items.append(star(x - m * .2, y - m * .2, m * 1.9))
open(out + '/e04-mirrors.svg', 'w').write(svg(W, H, items)); print(n, 'mirrors,', len(keep), 'glints; smallest', round(R0 / Q ** 18 * STEP * .9, 2), 'mm across, top at', round(CY - R0 - R0 * STEP / 2 * .9, 1))
# the torn page: from "-stinctly did" to "regent of the / kingdom"
rn = np.random.default_rng(4); A = np.asarray(Image.open('/tmp/claude-0/s/504754327388/scratchpad/ethiopia/dl-Z/bruce_0624.jpg').convert('L'), float)
x0, y0, w, h = 392, 2526, 1900, 760; g = A[y0:y0 + h, x0:x0 + w]
pp = ndi.gaussian_filter(ndi.grey_closing(ndi.zoom(g, .2, order=1), size=(17, 17)), 10); pp = ndi.zoom(pp, (h / pp.shape[0], w / pp.shape[1]), order=1)
t = np.clip((g / pp - .34) / .46, 0, 1) ** 1.15
def edge(n, amp, rough): s = ndi.gaussian_filter1d(rn.normal(size=n), 150); s = s / s.std() * amp; f = ndi.gaussian_filter1d(rn.normal(size=n), 5); return s + f / f.std() * rough
yy, xx = np.mgrid[0:h, 0:w]; top = 10 + np.abs(edge(w, 3, 2.4)); bot = h - 8 - np.abs(edge(w, 3, 1.2)); le = 7 + np.abs(edge(h, 3, 1)); ri = w - 7 - np.abs(edge(h, 3, 1))
al = ((yy > top) & (yy < bot) & (xx > le[:, None]) & (xx < ri[:, None])).astype(float); lip = al - ((yy > top + 8) & (yy < bot) & (xx > le[:, None]) & (xx < ri[:, None]))
ink, cream, red = np.array([20, 18, 17.]), np.array([250, 244, 230.]), np.array([0xB5, 0x12, 0x1B], float)
rgb = ink * (1 - t[..., None]) + cream * t[..., None]; rgb = np.where((lip > 0)[..., None] & (t[..., None] > .6), 255., rgb); al = ndi.gaussian_filter(al, .8)[..., None]
Image.fromarray((rgb * al + red * (1 - al)).clip(0, 255).astype('uint8')).save(out + '/e04-torn.jpg', quality=93); print('torn', w, h, 'at 158 mm:', round(w / 158 * 25.4), 'dpi, height', round(158 * h / w, 2))
