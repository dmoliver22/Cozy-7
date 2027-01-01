"""Page 12: Ghulam Rassul Galwan, frontispiece of Servant of Sahibs, Heffer, Cambridge 1923 (archive.org dli.ernet.523542, leaf 6), specks of dust round the figure removed; and two lines of his handwriting (p. xviii of the 1924 printing). Usage: python3 -P art/n12_rassul.py <out> <portrait> <handwriting>"""
import sys; from PIL import Image; import numpy as np; from scipy import ndimage as nd
Image.MAX_IMAGE_PIXELS = None
def clean(f, least):
    a = np.asarray(Image.open(f).convert('L')) < 128; return a
a = clean(sys.argv[2], 0); H, W = a.shape; print(W, H)
a[int(H * .855):] = False  # the printed caption below him
near = nd.binary_dilation(a, iterations=6); lab, n = nd.label(near); size = nd.sum(a, lab, range(1, n + 1)); big = 1 + int(np.argmax(size))
body = nd.binary_dilation(lab == big, iterations=30); top = int(H * .22); hd = a[:top].copy(); cx = int(W * .525); hd[:, :cx - 270] = hd[:, cx + 290:] = False; hd[:int(H * .094)] = False; a &= body; a[:top] |= hd
ys, xs = np.where(a); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); print(x0, x1, y0, y1)
# the free scan holds black dots and no greys: the dots are blurred back into the greys they stood for, and the edge of the figure is kept
m = np.pad(a[y0:y1 + 1, x0:x1 + 1].astype(float), 16); g = .5 * nd.gaussian_filter(m, 2.2) + .5 * nd.gaussian_filter(m, 6.5); g = np.clip((g - .05) / .88, 0, 1) ** .95
im = Image.fromarray((255 - g * (255 - 18)).round().astype('uint8')); print(im.size); im.save(sys.argv[1] + '/n12-rassul.png', optimize=True)
b = clean(sys.argv[3], 0); H, W = b.shape; b = b[int(H * .078):int(H * .158), int(W * .14):int(W * .86)]
lab, n = nd.label(nd.binary_dilation(b, iterations=3)); size = nd.sum(b, lab, range(1, n + 1)); b &= np.isin(lab, 1 + np.where(size > 60)[0])
ys, xs = np.where(b); b = b[max(0, ys.min() - 4):ys.max() + 4, max(0, xs.min() - 4):xs.max() + 4]; im = Image.fromarray(np.where(b, 18, 255).astype('uint8')); print('hand', im.size); im.save(sys.argv[1] + '/n12-hand.png', optimize=True)
