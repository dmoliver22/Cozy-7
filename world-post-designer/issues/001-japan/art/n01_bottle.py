"""The front: one bottle, in ink on cream, light in coarse dots (the same screen as page 13). Its shape is ours: nobody wrote down what the two bottles looked like.
python3 -I n01_bottle.py <out.png> [dpi]      frame 312 x 384.5 mm"""
import sys, numpy as np
from PIL import Image
out = sys.argv[1]; dpi = int(sys.argv[2]) if len(sys.argv) > 2 else 300
W, H = 312.0, 384.5; CX = 160.0; INK, CREAM, RED = (20, 18, 17), (250, 244, 230), (181, 18, 27); PITCH = .78
LABEL = (262.0, 322.0)
w, h = round(W / 25.4 * dpi), round(H / 25.4 * dpi); y = (np.arange(h) + .5) / dpi * 25.4; x = (np.arange(w) + .5) / dpi * 25.4
# profile: (y mm in the frame, half width mm), smooth between
CAP = 24.6
P = [(8.4, 0), (8.5, 17), (8.9, 22.5), (9.8, 26.4), (11.2, 28.6), (13.5, 30), (17, 31.4), (21, 33.6), (24, 35.6), (26.15, 36), (26.2, 27.8), (31, 27.6), (31.1, 29.6), (32.6, 31.6), (39, 31.8), (41.5, 30.6), (43, 28.6), (60, 28.4), (100, 29.6), (130, 32), (146, 36), (160, 43.5), (172, 54), (184, 67), (196, 79.5), (208, 89), (220, 94.6), (234, 97), (260, 97.4), (390, 97.4)]
py, pr = np.array(P).T; r = np.interp(y, py, pr); ks = np.ones(int(2.2 / 25.4 * dpi)); ks /= ks.size; kb = np.hanning(int(34 / 25.4 * dpi)); kb /= kb.sum()
rs = np.convolve(np.pad(r, ks.size, 'edge'), ks, 'same')[ks.size:-ks.size]; rb = np.convolve(np.pad(np.interp(y, py, pr), kb.size, 'edge'), kb, 'same')[kb.size:-kb.size]; f = np.clip((y - 62) / 20, 0, 1); r = np.where(y > 45, rs * (1 - f) + rb * f, np.where(((y > 9.6) & (y < 25)) | ((y > 32.2) & (y < 45)), rs, r)); r[y < 8.4] = 0; r[y > H - 1] = r[y < H - 1][-1]
n = (x[None, :] - CX) / np.maximum(r[:, None], .01); th = np.arcsin(np.clip(n, -1, 1)); flute = np.cos(21 * th + .5); edge = CAP + .95 * flute * np.clip((.97 - np.abs(n)) / .12, 0, 1)                                  # a crown cork: 21 teeth, half of them seen
neck = np.abs(x[None, :] - CX) <= 27.8
inside = (np.abs(n) <= 1) & (r[:, None] > 0) & ~((y[:, None] > edge) & (y[:, None] < 26.5) & ~neck)
def g(c, s): return np.exp(-((n - c) / s) ** 2)
Y = y[:, None]; body = np.clip((Y - 150) / 60, 0, 1)
L = .95 * g(-.66, .075 + .02 * (1 - body)) + .30 * g(-.50, .16) + .42 * g(.90, .05) + .10 * g(.55, .25)
cap = (Y < edge) & (Y < 26.25); up = np.clip((Y - 12.5) / 8, 0, 1)
dome = .62 * g(-.52, .20) * np.clip((Y - 8.6) / 1.6, 0, 1) + .22 * g(.62, .10); teeth = (flute > .15) * (.30 + .62 * g(-.45, .34)) * np.clip((flute - .15) * 3, 0, 1)
L = np.where(cap, dome * (1 - up) + teeth * up, np.where(Y < 26.25, 0, L))
L *= 1 - np.clip(1.06 * np.clip((Y - 316) / 9, 0, 1) * np.clip((374 - Y) / 14, 0, 1), 0, 1)                         # dark glass behind the words
L *= np.where((Y > 146) & (Y < 214), 1.12, 1); L = np.where((Y >= 26.25) & (Y < 31), L * .25, L)
a = np.pi / 4; X = x[None, :]; u = (X * np.cos(a) + Y * np.sin(a)) / PITCH; v = (Y * np.cos(a) - X * np.sin(a)) / PITCH
s = (np.cos(2 * np.pi * u) + np.cos(2 * np.pi * v)) / 4 + .5; lit = ((L.clip(0, 1) * 1.05 - .04 - (1 - s)) * 5 + .5).clip(0, 1); lit[L < .03] = 0
C, K, R = (np.array(c, 'float32') for c in (CREAM, INK, RED)); lab = (Y >= LABEL[0]) & (Y <= LABEL[1]); line = lab & ((np.abs(Y - LABEL[0] - 3) < .45) | (np.abs(Y - LABEL[1] + 3) < .45))
shade = np.clip((np.abs(n) - .80) / .2, 0, 1) ** 1.5 * .75; ds = ((shade * 1.05 - .03 - (1 - s)) * 5 + .5).clip(0, 1); ds[shade < .03] = 0
o = np.empty((h, w, 3), 'uint8')
for c in range(3):
    glass = K[c] * (1 - lit) + C[c] * lit; paper = np.where(line, C[c], R[c]); paper = paper * (1 - ds) + K[c] * ds
    o[..., c] = np.where(inside, np.where(lab, paper, glass), C[c])
Image.fromarray(o).quantize(64, dither=Image.NONE).save(out, dpi=(dpi, dpi), optimize=True); print(w, h)
