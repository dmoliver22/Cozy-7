"""Page 1: the report of Myles Joyce's trial, all in English, behind the only Irish words of his that a newspaper printed.
python3 -P art/n01_wall.py <folder with the scans h89-002.png ... h95-002.png> <proof of p1 with the three words only> images/n01-wall.png
Source: Freeman's Journal, 18 and 20 November 1882, as reprinted in T. Harrington, The Maamtrasna Massacre (Dublin 1884), appendix pp. 29-31, 33-35 (p. 32 and the top of p. 33 left out); archive.org, maamtrasnamassac00harr. Public domain.
The proof is only used as a mask: the small type stops 2 mm short of the big letters."""
import sys, numpy as np
from PIL import Image
from scipy.ndimage import binary_dilation, distance_transform_edt, label
D, PROOF, OUT = sys.argv[1:4]; R = 360 / 25.4                       # 360 dpi
W, H = 312, 300.0; X0, Y0 = 10, 106.0                                  # the picture, in mm on the page
PX = lambda mm: int(round(mm * R))
def page(p, start=None, stop=None):
    a = np.array(Image.open(f'{D}/h{p}-002.png').convert('L')) > 127
    rows = a.sum(1); a = a[230 if p != 93 else 250:, :]              # the page number goes
    if start is not None: a = a[start:]
    if stop is not None: a = a[:stop]
    cols = np.convolve(a.sum(0), np.ones(9) / 9, 'same'); on = np.nonzero(cols > .02 * a.shape[0])[0]; x0, x1 = on[0], on[-1]
    a = a[:, x0:x1 + 1]; on = np.convolve(a.sum(1), np.ones(3) / 3, 'same') > 6; e = np.flatnonzero(np.diff(np.r_[0, on.astype(int), 0])); b = [(p, q) for p, q in zip(e[::2], e[1::2]) if q - p > 14]
    wide = lambda q: np.ptp(np.nonzero(a[q[0]:q[1]].sum(0))[0])        # page numbers and printer's marks are narrow: they go
    while wide(b[0]) < 250: b.pop(0)
    while wide(b[-1]) < 250: b.pop()
    a = a[b[0][0]:b[-1][1]]
    return a
SEL = [(89, 1355, None), (90, None, None), (91, None, None), (93, 700, None), (94, None, None), (95, None, 1950)]
TINT = float(sys.argv[4]) if len(sys.argv) > 4 else .55
CW, GUT, TOP = 98, 4.0, 5.0
strips = []
for p, s, e in SEL:
    a = page(p, s, e); im = Image.fromarray((a * 255).astype('uint8')); w = PX(CW); strips.append(im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)); print(p, a.shape, 'mm high', round(strips[-1].height / R))
gap = PX(3.4); long_ = np.concatenate([np.vstack([np.array(s), np.zeros((gap if i in (0,) else PX(.9), s.width), 'uint8')]) for i, s in enumerate(strips)])
print('all', long_.shape[0] / R)
can = np.zeros((PX(H), PX(W)), 'uint8'); ch = PX(H - TOP - 3); y = 0
lines = (long_ > 90).sum(1)
COLS = [1, 2, 0]                                                       # the trial begins at the head of the middle column, where no big letter covers it
for c in range(3):
    x = PX(5 + COLS[c] * (CW + GUT)); e = min(y + ch, long_.shape[0])
    while e < long_.shape[0] and lines[e - 1] > 0: e -= 1            # never cut a line of type
    can[PX(TOP):PX(TOP) + e - y, x:x + long_.shape[1]] = long_[y:e]; y = e
print('used', y / R)
pr = Image.open(PROOF).convert('L'); s = pr.width / 332
m = np.array(pr.crop((int(X0 * s), int(Y0 * s), int((X0 + W) * s), int((Y0 + H) * s))).resize((can.shape[1] // 4, can.shape[0] // 4), Image.LANCZOS)) > 128
d = distance_transform_edt(~m) * 4 / R                              # mm from the nearest big letter
d = np.array(Image.fromarray(d.astype('float32')).resize((can.shape[1], can.shape[0]), Image.BILINEAR))
# whole small letters go or stay: no half letters at the edge of a big one
lab, n = label(can > 90); near = np.unique(lab[(d < 1.7) & (lab > 0)]); keep = np.ones(n + 1, bool); keep[near] = False; keep[0] = False
soft = np.array(Image.fromarray(((binary_dilation(keep[lab], iterations=2)) * 255).astype('uint8'))) / 255
v = can / 255 * soft
ink, cream = np.array([20, 18, 17.]), np.array([250, 244, 230.])
bx, by = PX(5 + CW + GUT), PX(TOP); bw = PX(CW); tint = np.full(v.shape, TINT, 'float32'); LH = strips[0].width / 1848
B = [273, 327.5, 381.5]; SPAN = [(.908, 1), (0, 1), (0, .238)]          # "he did / not appear to have the slightest knowledge of the language in which his trial / is being conducted": baselines, in rows of the scan below the heading
for q, (a_, b_) in zip(B, SPAN): tint[by + int((q - 40) * LH):by + int((q + 13) * LH), bx + int(a_ * bw):bx + int(b_ * bw)] = 1.0
rgb = ink + (cream - ink) * (v[..., None] * tint[..., None])
for q, (a_, b_) in zip(B, SPAN): rgb[by + int((q + 8) * LH):by + int((q + 14.5) * LH), bx + int(a_ * bw):bx + int(b_ * bw)] = (181, 18, 27)
Image.fromarray(rgb.round().astype('uint8')).save(OUT, optimize=True, dpi=(360, 360)); print(OUT, can.shape)
