"""Page 7: the iron beam that Maria threw among the soldiers, tumbling beside the stone. Called by n07_stone.py on the finished picture (an array, K pixels per mm)."""
import math, numpy as np
from scipy.ndimage import gaussian_filter
INK, CREAM, RED = (np.array(c, float) for c in ((20, 18, 17), (250, 244, 230), (181, 18, 27)))
def beam(img, K, a=(25.0, 186.0), b=(86.0, 101.0), t0=8.6, t1=6.6, seed=5):
    """a = near end, b = far end (mm); half-widths of the near and far end"""
    rnd = np.random.RandomState(seed); H, W = img.shape[:2]; x0, x1, y0, y1 = int(8 * K), int(112 * K), int(62 * K), int(200 * K); sh = (y1 - y0, x1 - x0)
    X, Y = np.meshgrid((np.arange(x0, x1) + .5) / K, (np.arange(y0, y1) + .5) / K); d = np.array(b) - np.array(a); ln = math.hypot(*d); d = d / ln; n = np.array([d[1], -d[0]]); n = n if n[0] < 0 else -n  # n points up and to the left, to the light
    wob = lambda s, amp, k: amp * np.interp(np.arange(0, 400), np.arange(0, 400, k), np.random.RandomState(s).randn(len(range(0, 400, k))))
    s = (X - a[0]) * d[0] + (Y - a[1]) * d[1]; v = (X - a[0]) * n[0] + (Y - a[1]) * n[1]; si = np.clip((s + 20) * 2.5, 0, 399); edge = lambda w: np.interp(si, np.arange(400), w)
    half = t0 + (t1 - t0) * np.clip(s / ln, 0, 1); hi = half + edge(wob(1, .22, 9)); lo = -half + edge(wob(2, .22, 8)); mid = half * .12 + edge(wob(3, .16, 11))   # two faces: the lit one and the dark one
    skew = .42; cut0 = skew * v; cut1 = ln + skew * v + edge(wob(4, .0, 9))                                                                                   # the far end is cut askew
    sm = lambda q, e=.10: np.clip(q / e + .5, 0, 1); body = sm(hi - v) * sm(v - lo) * sm(s - cut0) * sm(cut1 - s)
    # the near end: a square face seen at an angle
    f = sm(hi * .98 - v) * sm(v - lo * .98) * sm(cut0 - s) * sm(s - cut0 + 5.4 * np.sqrt(np.clip(1 - (v / half) ** 8, 0, 1)) * (1 - .25 * np.abs(v) / half))
    g = lambda sg, sd: (lambda q: q / q.std())(gaussian_filter(np.random.RandomState(sd).randn(*sh), sg * K)); dents = g(1.9, 6); dy, dx = np.gradient(dents, 1 / K); dent = np.clip(-(dx * -.55 + dy * -.7) * .55, -.3, .3); fine = g(.12, 7); streak = gaussian_filter(rnd.randn(*sh), .5 * K); streak /= streak.std()
    lit = .60 + .10 * np.sin(s * .09 + 1) + dent + .045 * fine + .05 * streak; dark = .17 + .5 * dent * .6 + .03 * fine + .02 * streak; e = np.clip((v - mid) / .5 + .5, 0, 1); val = dark + (lit - dark) * e
    val = val + .42 * np.exp(-((v - mid) / .30) ** 2) + .20 * np.exp(-((v - hi + .25) / .25) ** 2) - .10 * np.exp(-((v - lo) / .8) ** 2)
    vf = .36 + .35 * dent + .05 * fine + .04 * streak + .35 * np.exp(-((s - cut0) / .30) ** 2) + .18 * np.exp(-((v - hi * .98 + .3) / .3) ** 2); val = np.where(s < cut0, vf, val); val = np.clip(val, .02, .97)
    red = np.clip((mid - v) / half, 0, 1) * .30 * (s >= cut0); col = INK + (CREAM - INK) * val[..., None]; col = col * (1 - red[..., None]) + RED * .55 * red[..., None]; m = np.maximum(body, f)[..., None]
    img = img.copy(); img[y0:y1, x0:x1] = img[y0:y1, x0:x1] * (1 - m) + col * m; return img
if __name__ == '__main__':
    import sys; from PIL import Image
    im = Image.open(sys.argv[1]).convert('RGB'); K = im.width / 312; out = Image.fromarray(np.clip(beam(np.asarray(im, float), K), 0, 255).round().astype('uint8')); out.save(sys.argv[2], quality=90); out.crop((0, 0, im.width, int(200 * K))).resize((1248, 800)).save(sys.argv[2] + '.png')
