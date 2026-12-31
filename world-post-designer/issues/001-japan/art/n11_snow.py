"""Page 11: the ninety frames of the snow book of 1832 in their order (NDL 2536975, public domain): 86 crystals, one note, three empty frames,
set round one of them, the forty-second (caught on 12 March 1830), white on black and six frames wide. Fourteen columns, nine rows, a hole of six by six.
python3 -I n11_snow.py <dl-S> <images>      each file cNN.jpg is one page's grid (2 columns x 3 rows) with 40 px round it; read right column first"""
import sys, numpy as np
from scipy import ndimage as nd
from PIL import Image, ImageFilter
D, O = sys.argv[1:3]; CW, CH = 640, 597; INK = np.array((20, 18, 17), 'float32'); cells = []
for p in range(1, 16):
    a = Image.open(f'{D}/c{p:02d}.jpg').convert('L'); w, h = (a.width - 80) / 2, (a.height - 80) / 3
    for c in (1, 0):
        for r in range(3): cells.append(a.crop((round(40 + c * w), round(40 + r * h), round(40 + (c + 1) * w), round(40 + (r + 1) * h))).resize((CW, CH), Image.LANCZOS))
print(len(cells)); NC, NR, HC, HR, HN = 14, 9, 4, 1, 6                                    # columns, rows; the hole begins at column 4, row 1 and takes 6 x 6
SLOT = [(r, c) for r in range(NR) for c in range(NC) if not (HR <= r < HR + HN and HC <= c < HC + HN)]; assert len(SLOT) == 90
from PIL import ImageDraw                                                                # paper to white, line to ink; his note in red; the page edges between the cells go
W = np.zeros((CH, CW), 'float32'); W[40:560, 40:572] = 1
out = np.zeros((CH * NR, CW * NC), 'float32')
for i, a in enumerate(cells):
    g = np.asarray(a.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.9)), 'float32'); t = np.clip((178 - g) / 46, 0, 1) * (W if i not in (38, 40, 50) else np.where(np.arange(CW) < 550, W, 0))
    r, c = SLOT[i]; out[r * CH:(r + 1) * CH, c * CW:(c + 1) * CW] = t
def date(i):                                                                            # a date stands beside three frames, to the right, before its flakes; our rows run left to right, so it goes to the left of them
    p, q = i // 6, i % 6; a = Image.open(f'{D}/c{p + 1:02d}.jpg').convert('L'); w, h = (a.width - 80) / 2, (a.height - 80) / 3; c, r = 1 - q // 3, q % 3
    b = a.crop((round(40 + (c + .86) * w), round(40 + (r - .06) * h), round(40 + (c + .986) * w), round(40 + (r + 1.0) * h))); b = b.resize((round(b.width * CW / w), round(b.height * CH / h)), Image.LANCZOS)
    g = np.asarray(b.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.9)), 'float32'); t = np.clip((178 - g) / 46, 0, 1)
    l, n = nd.label(t > .3, np.ones((3, 3)))
    for k, (ys, xs) in enumerate(nd.find_objects(l), 1):                                # the printed frame of the page round it goes
        hh, ww = ys.stop - ys.start, xs.stop - xs.start
        if (ww > 40 and hh < 30 and (ys.start < 80 or ys.stop > t.shape[0] - 80)) or (ww < 16 and hh > 60) or (xs.start < 3 and ww < 9) or (xs.stop > t.shape[1] - 2 and ww < 9): t[ys, xs][l[ys, xs] == k] = 0
    if i == 50: t[:, int(t.shape[1] * .90):] = 0                                         # the page's own frame runs close to this one
    for end in (range(t.shape[0]), range(t.shape[0] - 1, -1, -1)):                     # and its bar above and below
        on = False
        for y in end:
            f = (t[y] > .3).mean(); on = on or f > .75; 
            if on and f < .3: break
            if not on and f > 0 and i != 50: break
            if on: t[y] = 0
            if abs(y - end[0]) > 60: break
    m = t.max(1) > .3; yy = np.nonzero(m)[0]; xx = np.nonzero(t.max(0) > .3)[0]; b = Image.fromarray((t[yy[0]:yy[-1] + 1, xx[0]:xx[-1] + 1] * 255).astype('uint8')); s = 476 / b.height; print(i, b.size, round(s, 2)); return b.resize((min(56, round(b.width * s)), 476), Image.LANCZOS)
for i in (38, 40, 50):
    b = np.asarray(date(i), 'float32') / 255; r, c = SLOT[i]; y, x = r * CH + 61, c * CW + (2 if c == 0 else -30 - b.shape[1] // 2 + 12); out[y:y + b.shape[0], x:x + b.shape[1]] = np.maximum(out[y:y + b.shape[0], x:x + b.shape[1]], b)
for i in (87, 88, 89):                                                                  # his three empty frames, their lines strengthened
    b = Image.fromarray(np.zeros((CH, CW), 'uint8')); ImageDraw.Draw(b).rectangle((66, 66, 540, 532), outline=255, width=7); y, x = SLOT[i][0] * CH, SLOT[i][1] * CW
    out[y:y + CH, x:x + CW] = np.asarray(b, 'float32') / 255
C = np.array((255, 255, 255), 'float32'); R = np.array((181, 18, 27), 'float32'); col = np.broadcast_to(INK, out.shape + (3,)).copy()
for i in (55, 87, 88, 89): r, c = SLOT[i]; col[r * CH:(r + 1) * CH, c * CW:(c + 1) * CW] = R
im = Image.fromarray((C + (col - C) * out[..., None]).clip(0, 255).astype('uint8')).resize((5600, round(5600 * CH * NR / (CW * NC))), Image.LANCZOS)
# the great one: the crystal of frame 41 alone, its line smoothed at six times the size, white on black
X0, Y0, X1, Y1 = HC * CW + 48, HR * CH + 66, (HC + HN) * CW - 108, (HR + HN) * CH - 65; k = 5600 / (CW * NC); X0, Y0, X1, Y1 = (round(v * k) for v in (X0, Y0, X1, Y1))
a = cells[41].crop((128, 138, 452, 488)); g = np.asarray(a.filter(ImageFilter.GaussianBlur(.8)), 'float32'); q = np.asarray(a.filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(12)), 'float32'); d = np.clip((q - g) / q, 0, 1)
l, n = nd.label(d > .13, np.ones((3, 3))); sz = nd.sum(np.ones_like(l), l, range(1, n + 1)); keep = np.isin(l, 1 + np.nonzero(sz > 26)[0]); d = d * nd.binary_dilation(keep, iterations=2)
yy, xx = np.nonzero(keep); cy, cx = (yy.min() + yy.max()) / 2, (xx.min() + xx.max()) / 2; print('crystal', xx.min(), xx.max(), yy.min(), yy.max())
h = max(yy.max() - yy.min(), xx.max() - xx.min()) / 2 * 1.13; S2 = min(X1 - X0, Y1 - Y0); s = S2 / (2 * h); v, u = np.mgrid[0:S2, 0:S2].astype('float32'); z = nd.map_coordinates(nd.gaussian_filter(d, .9), [cy - h + v / s, cx - h + u / s], order=3, mode='constant')
z = np.clip((nd.gaussian_filter(z, s * .34) - .125) / .03, 0, 1); B = np.zeros((Y1 - Y0, X1 - X0), 'float32'); o = (X1 - X0 - S2) // 2; B[(Y1 - Y0 - S2) // 2:(Y1 - Y0 - S2) // 2 + S2, o:o + S2] = z
im.paste(Image.fromarray((INK + (np.array((250, 244, 230.)) - INK) * B[..., None]).clip(0, 255).astype('uint8')), (X0, Y0)); print('hole', X0, Y0, X1, Y1, 'of', im.size)
im.quantize(64, dither=Image.Dither.NONE).save(O + '/n11-snow.png', optimize=True)
if len(sys.argv) > 3: im.resize((1500, round(1500 * im.height / im.width)), Image.LANCZOS).save(sys.argv[3])
