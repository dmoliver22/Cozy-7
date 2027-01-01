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
# the free scan holds black dots and no greys: enlarged twice, its jagged edges are rounded and cut back to pure black and white, so that it prints like a woodcut (round 2 blurred the dots into greys: that looked out of focus)
m = np.pad(a[y0:y1 + 1, x0:x1 + 1].astype(float), 16); K = 2; up = nd.zoom(m, K * 2, order=1); SG = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
hard = nd.gaussian_filter(up, SG * K * 2) > .5; lab, n = nd.label(hard); size = nd.sum(hard, lab, range(1, n + 1)); hard &= np.isin(lab, 1 + np.where(size > 60)[0])
hole, n = nd.label(~hard); size = nd.sum(~hard, hole, range(1, n + 1)); hard |= np.isin(hole, 1 + np.where(size < 40)[0])
im = Image.fromarray((255 - hard * (255 - 18)).round().astype('uint8')).resize((m.shape[1] * K, m.shape[0] * K), Image.LANCZOS); print(im.size); im.save(sys.argv[1] + '/n12-rassul.png', optimize=True)
b = clean(sys.argv[3], 0); H, W = b.shape; b = b[int(H * .078):int(H * .158), int(W * .14):int(W * .86)]
lab, n = nd.label(nd.binary_dilation(b, iterations=3)); size = nd.sum(b, lab, range(1, n + 1)); b &= np.isin(lab, 1 + np.where(size > 60)[0])
ys, xs = np.where(b); b = b[max(0, ys.min() - 4):ys.max() + 4, max(0, xs.min() - 4):xs.max() + 4]; hb = nd.gaussian_filter(nd.zoom(np.pad(b.astype(float), 8), 4, order=1), 3.2) > .47; im = Image.fromarray((255 - hb * (255 - 18)).round().astype('uint8')).resize(((b.shape[1] + 16) * 2, (b.shape[0] + 16) * 2), Image.LANCZOS); print('hand', im.size); im.save(sys.argv[1] + '/n12-hand.png', optimize=True)
