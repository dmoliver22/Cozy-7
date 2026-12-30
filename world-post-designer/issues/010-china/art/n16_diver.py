"""The back page: the diver from Claude Marquet's wash drawing "The Rescue of Varischetti", Punch (Melbourne), 4 April 1907 (National Library of Australia, nla.news-page20531721; published 1907, Marquet died in 1920),
cut again as an engraving for black paper: cream lines of one pitch that swell with the light. The corner of the drawing in which the miner's hand appears is left dark, because the back page does not tell the ending.
python3 -I art/n16_diver.py <diver.png> <out.png>"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
src, out = sys.argv[1:3]; INK, CREAM = np.array((20, 18, 17.)), np.array((250, 244, 230.))
g = np.asarray(Image.open(src).convert('L'), float); g = g[4:976, 2:650]; H, W = g.shape
for y in (632, 633, 634, 635, 636, 733, 734, 735, 736, 737):                                                          # two scratches on the film
    y -= 4; a, b = g[y - 4], g[y + 4]; row = g[y]; m = row > np.maximum(a, b) + 6; row[m] = ((a + b) / 2)[m]
g = nd.gaussian_filter(g, .9); lo, hi = np.percentile(g, (2, 98.5)); t = np.clip((g - lo) / (hi - lo), 0, 1)
blur = nd.gaussian_filter(t, 26); t = np.clip(t + .85 * (t - nd.gaussian_filter(t, 5)) + .22 * (t - blur), 0, 1)       # a little more bite in the edges
yy, xx = np.mgrid[0:H, 0:W].astype(float)
def soft(d, a, b): return np.clip((d - a) / (b - a), 0, 1) ** 1.3
hand = 1 - np.exp(-(((xx - 170) / 262) ** 2 + ((yy + 30) / 172) ** 2) ** 2.2)                                         # the dark corner
edge = soft(xx, 0, 70) * soft(W - xx, 0, 55) * soft(H - yy, 0, 90) * soft(yy, 0, 26)
t = t * hand * edge
MM = 184; DPI = 500; px = DPI / 25.4; w = int(MM * px); h = int(w * H / W); P = .60 * px                              # the lines: one every 0.6 mm
Y, X = np.mgrid[0:h, 0:w].astype(np.float32); s = W / w; tone = nd.zoom(t, (h / H, w / W), order=1)[:h, :w]; tone = np.pad(tone, ((0, h - tone.shape[0]), (0, w - tone.shape[1])), mode='edge')
form = nd.zoom(nd.gaussian_filter(t, 9), (h / H, w / W), order=1)[:h, :w]; form = np.pad(form, ((0, h - form.shape[0]), (0, w - form.shape[1])), mode='edge')
ph = Y + .16 * X + form * P * 5.2 + np.sin(X / w * 9) * P * .8                                                          # the lines bend a little over what is light
d = np.abs(((ph / P) % 1) - .5) * 2; v = np.clip((tone - .07) / .93, 0, 1) ** .92; lim = np.where(tone < .075, -1, .07 + v * 1.0)
aa = 1.6 / P; k = np.clip((lim - d) / aa + .5, 0, 1)
lv = (k * 7).round().astype(np.uint8); im = Image.fromarray(lv, 'P'); pal = []
for i in range(8): pal += [int(round(c)) for c in INK + (CREAM - INK) * i / 7]
im.putpalette(pal + [0] * (768 - len(pal))); im.save(out, optimize=True, bits=3, dpi=(DPI, DPI)); print(im.size, MM, round(MM * H / W, 2))
