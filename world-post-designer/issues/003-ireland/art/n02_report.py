"""Page 2: two passages of the printed report of the trial, enlarged, the key words underlined in red.
python3 -P art/n02_report.py <h94-002.png> images
T. Harrington, The Maamtrasna Massacre (Dublin 1884), appendix p. 34, "Abridged from the Freeman of November 20"; archive.org, maamtrasnamassac00harr. Public domain."""
import sys, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, rotate, zoom, label
SRC, OUT = sys.argv[1:3]
a = (np.array(Image.open(SRC).convert('L')) > 127).astype('float32')
def crop(first, last, x0=290, x1=2262, up=3):
    """first, last: a row inside the first and the last line of the passage; the page is set straight, then cut in the white between the lines"""
    p = 130; b = a[first - p:last + p, x0:x1]
    best = max(np.arange(-1, 1.01, .05), key=lambda g: np.var(rotate(b, g, reshape=False, order=1).sum(1))); b = rotate(b, best, reshape=False, order=1); print('turned', round(best, 2))
    lab, n = label(b > .5); s = np.bincount(lab.ravel()); b = np.where((s[lab] < 24) & (lab > 0), 0, b)        # specks go
    r = b.sum(1); on = np.r_[0, (r > 25).astype(int), 0]; e = np.flatnonzero(np.diff(on)); rows = [(i, j) for i, j in zip(e[::2], e[1::2]) if j - i > 12]
    top = min(rows, key=lambda q: abs(sum(q) / 2 - p)); bot = min(rows, key=lambda q: abs(sum(q) / 2 - p - last + first))
    b = b[top[0] - 12:bot[1] + 21]; lab, n = label(b > .3); e = np.unique(np.r_[lab[:2].ravel(), lab[-2:].ravel()]); b = np.where(np.isin(lab, e[e > 0]), 0, b)
    b = zoom(b, up, order=1); b = gaussian_filter(b, .9 * up / 2)
    return np.clip((b - .5) * 5 + .5, 0, 1)
def save(k, name, lines=()):
    im = Image.fromarray((k * 255).astype('uint8')); h, w = k.shape
    rgb = np.zeros((h, w, 4), 'uint8'); rgb[..., :3] = (20, 18, 17); rgb[..., 3] = np.array(im)
    o = Image.fromarray(rgb); d = Image.new('RGBA', (w, h), (0, 0, 0, 0)); g = ImageDraw.Draw(d)
    for x0, y0, x1, y1, t in lines:
        n = 160; xs = np.linspace(x0, x1, n); ys = np.linspace(y0, y1, n) + 2.4 * np.sin(np.linspace(0, 5, n)); t_ = t * (1 + .18 * np.sin(np.linspace(1, 9, n)))
        g.polygon([(x, y - q / 2) for x, y, q in zip(xs, ys, t_)] + [(x, y + q / 2) for x, y, q in list(zip(xs, ys, t_))[::-1]], fill=(181, 18, 27, 255))
    d.alpha_composite(o); r = np.nonzero(np.array(d)[..., 3].sum(1))[0]; c = np.nonzero(np.array(d)[..., 3].sum(0))[0]
    d = d.crop((max(c[0] - 6, 0), max(r[0] - 6, 0), c[-1] + 6, r[-1] + 6)); d.save(f'{OUT}/{name}.png', optimize=True); print(name, d.size, round(d.width / d.height, 3))
if __name__ == '__main__':
    save(crop(1744, 2124), 'n02-asked', [tuple(map(float, q.split(','))) for q in sys.argv[3:]])
    save(crop(3144, 3266), 'n02-guilty')
