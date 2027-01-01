"""Page 11: "A Bazar in Seendhiya's Camp", J. A. Atkinson, frontispiece of T. D. Broughton, Letters Written in a Mahratta Camp, 1813 (Wellcome Collection b22011389, Public Domain Mark), set upright and square; the yellow of the scan lifted to the paper's own cream, the same for every part of the sheet. Usage: python3 -P art/n11_camp.py <out folder> <scan>"""
import sys; from PIL import Image; import numpy as np
im = Image.open(sys.argv[2]).convert('RGB').rotate(-90, expand=True); W, H = 3254, 1990
q = [(315, 532), (291, 2514), (3535, 2553), (3566, 566)]  # tl bl br tr, just inside the frame line
im = im.transform((W, H), Image.QUAD, [c for p in q for c in p], Image.BICUBIC)
a = np.asarray(im).astype(float) * np.array([1.02, 1.045, 1.30]); im = Image.fromarray(np.clip(a, 0, 252).astype('uint8'))
T = 400; w = round((H - T) * 312 / 228); im.crop((0, T, w, H)).save(sys.argv[1] + '/n11-camp.jpg', quality=92, subsampling=0, dpi=(177, 177)); print(w, H)
