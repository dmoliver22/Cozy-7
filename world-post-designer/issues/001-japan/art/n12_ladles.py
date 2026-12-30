"""The ladles at the north gate, 1830 (NDL 1239779, frame 286): clean line. python3 -I n12_ladles.py <ladles.jpg> <images>"""
import sys, numpy as np
from PIL import Image, ImageFilter
a = Image.open(sys.argv[1]).convert('L'); K = 2; a = a.resize((a.width * K, a.height * K), Image.LANCZOS); p = np.asarray(a.filter(ImageFilter.GaussianBlur(1.3)), 'float32'); bg = np.asarray(a.resize((a.width // 40, a.height // 40)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(4)).resize(a.size, Image.BICUBIC), 'float32')
m = ((bg - p - 62) / 34 + .5).clip(0, 1); cols = m.mean(0); rows = m.mean(1); xs = np.where(cols > .55)[0]; ys = np.where(rows > .55)[0]; print(m.shape, xs[:3], xs[-3:], ys[:3], ys[-3:])
m = m[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1] if len(xs) and len(ys) else m
o = np.zeros((*m.shape, 4), 'uint8'); o[..., :3] = (20, 18, 17); o[..., 3] = (m * 255).astype('uint8'); Image.fromarray(o).save(sys.argv[2] + '/n12-ladles.png'); print(m.shape)
