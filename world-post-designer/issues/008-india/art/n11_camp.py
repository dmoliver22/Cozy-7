"""Page 11: "A Bazar in Seendhiya's Camp", J. A. Atkinson, frontispiece of T. D. Broughton, Letters Written in a Mahratta Camp, 1813 (Wellcome Collection b22011389, Public Domain Mark), set upright and square; the yellow of the scan lifted to the paper's own cream, the same for every part of the sheet. Usage: python3 -P art/n11_camp.py <out folder> <scan>"""
import sys; from PIL import Image; import numpy as np
def clean(im):  # seven brown spots of old damp in the sky; nothing drawn is touched
    a = np.asarray(im).astype(float).copy(); yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
    for x, y in ((247, 76), (625, 156), (663, 225), (1449, 236), (2003, 275), (1972, 355), (1082, 372)):
        q = (slice(y - 30, y + 31), slice(x - 30, x + 31)); r = np.hypot(yy[q] - y, xx[q] - x); ring = (r > 13) & (r < 24); med = np.median(a[q][ring], axis=0); k = np.clip((14 - r) / 4, 0, 1)[..., None]
        rng = np.random.default_rng(x); noise = a[q][ring][rng.integers(0, ring.sum(), r.shape)] - med; a[q] = a[q] * (1 - k) + (med + noise * .6) * k
    return Image.fromarray(np.clip(a, 0, 255).round().astype('uint8'))
im = Image.open(sys.argv[2]).convert('RGB').rotate(-90, expand=True); W, H = 3254, 1990
q = [(315, 532), (291, 2514), (3535, 2553), (3566, 566)]  # tl bl br tr, just inside the frame line
im = im.transform((W, H), Image.QUAD, [c for p in q for c in p], Image.BICUBIC)
a = np.asarray(im).astype(float) * np.array([1.02, 1.045, 1.30]); im = Image.fromarray(np.clip(a, 0, 252).astype('uint8'))
T = 400; w = round((H - T) * 312 / 228); im = clean(im.crop((0, T, w, H))); im.save(sys.argv[1] + '/n11-camp.jpg', quality=92, subsampling=0, dpi=(177, 177)); print(w, H)
