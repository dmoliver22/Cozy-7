"""A cutting from the Translation of the Peking Gazette (Shanghai, 1881-83), on torn cream paper, with lines underscored in red.
python3 -I art/gazette.py src.png out.png seed y0,x0,x1 [y0,x0,x1 ...]   (underlines in pixels of the source)"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
src, out, seed = sys.argv[1:4]; marks = [tuple(map(int, a.split(','))) for a in sys.argv[4:]]
rng = np.random.default_rng(int(seed)); im = Image.open(src).convert('L')
w, h = im.size; K, P = max(3, round(2150 / w)), round(46 * w / 700)      # K: enlargement; P: margin of paper; small scans are enlarged more
W, H = (w + 2 * P) * K, (h + 2 * P) * K
t = im.resize((w * K, h * K), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.36 * K))
t = t.point(lambda v: max(0, min(255, int((v - 105) * 5))))                 # crisp again after the enlargement
ink = Image.new('L', (W, H), 255); ink.paste(t, (P * K, P * K))
def edge(n, amp):                                                            # a torn edge: a slow wander and a fine tooth
    def noise(step, a):
        k = rng.uniform(-a, a, n // step + 3); return np.interp(np.arange(n), np.arange(len(k)) * step, k)
    return noise(170, amp) + noise(38, amp * .35) + noise(9, amp * .13)
a = np.zeros((H, W), np.uint8); yy, xx = np.mgrid[0:H, 0:W]; A = 33; M = 51
L, R, T, B = M + edge(H, A), W - M + edge(H, A), M + edge(W, A), H - M + edge(W, A)
a[(xx > L[:, None]) & (xx < R[:, None]) & (yy > T[None]) & (yy < B[None])] = 255
mask = Image.fromarray(a).filter(ImageFilter.GaussianBlur(1.0))
page = Image.new('RGB', (W, H), '#faf4e6'); page.paste(Image.new('RGB', (W, H), '#141211'), (0, 0), ink.point(lambda v: 255 - v))
d = ImageDraw.Draw(page)
for y, x0, x1 in marks:
    xs = np.arange((x0 + P) * K, (x1 + P) * K, 6); wob = np.interp(xs, np.linspace(xs[0], xs[-1], 9), rng.uniform(-4.8, 4.8, 9))
    pts = [(int(x), int((y + P) * K + v)) for x, v in zip(xs, wob)]
    d.line(pts, fill='#B5121B', width=10, joint='curve')
    for p in (pts[0], pts[-1]): d.ellipse([p[0] - 5, p[1] - 5, p[0] + 5, p[1] + 5], fill='#B5121B')
page.putalpha(mask); page.save(out, optimize=True); print(out, page.size)
