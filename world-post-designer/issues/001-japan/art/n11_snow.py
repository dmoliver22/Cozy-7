"""Page 11: the ninety frames of the snow book of 1832 in their order (NDL 2536975, public domain): 86 crystals, one note, three empty frames.
python3 -I n11_snow.py <dl-S> <images>      each file cNN.jpg is one page's grid (2 columns x 3 rows) with 40 px round it; read right column first"""
import sys, numpy as np
from PIL import Image, ImageFilter
D, O = sys.argv[1:3]; CW, CH = 640, 597; INK = np.array((20, 18, 17), 'float32'); cells = []
for p in range(1, 16):
    a = Image.open(f'{D}/c{p:02d}.jpg').convert('L'); w, h = (a.width - 80) / 2, (a.height - 80) / 3
    for c in (1, 0):
        for r in range(3): cells.append(a.crop((round(40 + c * w), round(40 + r * h), round(40 + (c + 1) * w), round(40 + (r + 1) * h))).resize((CW, CH), Image.LANCZOS))
print(len(cells)); G = Image.new('L', (CW * 10, CH * 9), 255)
for i, a in enumerate(cells): G.paste(a, (i % 10 * CW, i // 10 * CH))
G.save(D + '/grid.png'); g = np.asarray(G.filter(ImageFilter.GaussianBlur(.7)), 'float32'); print(np.percentile(g, [1, 5, 25, 50, 75, 95]))
from PIL import ImageDraw                                                                # paper to white, line to ink; his note in red; the page edges between the cells go
W = np.zeros((CH, CW), 'float32'); W[40:560, 40:572] = 1; D8 = W.copy(); D8[8:-8, 556:-14] = 1     # three cells carry a date beside the frame
out = np.zeros((CH * 9, CW * 10), 'float32')
for i, a in enumerate(cells):
    g = np.asarray(a.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.9)), 'float32'); t = np.clip((178 - g) / 46, 0, 1) * (D8 if i in (38, 40, 50) else W)
    out[i // 10 * CH:(i // 10 + 1) * CH, i % 10 * CW:(i % 10 + 1) * CW] = t
for i in (87, 88, 89):                                                                  # his three empty frames, their lines strengthened
    b = Image.fromarray(np.zeros((CH, CW), 'uint8')); ImageDraw.Draw(b).rectangle((66, 66, 540, 532), outline=255, width=7); y, x = i // 10 * CH, i % 10 * CW
    out[y:y + CH, x:x + CW] = np.asarray(b, 'float32') / 255
C = np.array((255, 255, 255), 'float32'); R = np.array((181, 18, 27), 'float32'); col = np.broadcast_to(INK, out.shape + (3,)).copy()
for i in (55, 87, 88, 89): col[i // 10 * CH:(i // 10 + 1) * CH, i % 10 * CW:(i % 10 + 1) * CW] = R
im = Image.fromarray((C + (col - C) * out[..., None]).clip(0, 255).astype('uint8')).resize((4300, round(4300 * CH * 9 / (CW * 10))), Image.LANCZOS)
im.quantize(64, dither=Image.Dither.NONE).save(O + '/n11-snow.png', optimize=True); print(im.size)
if len(sys.argv) > 3: im.resize((1500, round(1500 * im.height / im.width)), Image.LANCZOS).save(sys.argv[3])
