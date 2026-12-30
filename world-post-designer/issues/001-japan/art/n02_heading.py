"""Page 2: the printed heading of 1926 (NDL 981925, frame 354), its own type. python3 -I n02_heading.py <kp-354.jpg> <images>"""
import sys, numpy as np
from PIL import Image, ImageFilter
a = Image.open(sys.argv[1]).convert('L').rotate(-.35, Image.BICUBIC, center=(2635, 1300), fillcolor=235).crop((2590, 850, 2676, 1740)); K = 5
a = a.resize((a.width * K, a.height * K), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.6)); p = np.asarray(a, 'float32')
bl = lambda q, r: np.asarray(Image.fromarray(q.clip(0, 255).astype('uint8')).filter(ImageFilter.GaussianBlur(r)), 'float32')
T = np.where(bl(p, 34) < 128, np.minimum(150, bl(p, 13) + 4), 150); T = bl(T, 5); m = ((T - p) / 22 + .5).clip(0, 1)      # in the two dense characters the ink has run: cut there against the grey around, not against white
cs = m.sum(0); c = int(np.argmax(np.convolve(cs, np.ones(300), 'same'))); m[:, :max(0, c - 170)] = 0; m[:, c + 170:] = 0; xs = np.where(m.max(0) > .6)[0]; ys = np.where(m.max(1) > .6)[0]; m = m[ys[0] - 10:ys[-1] + 10, max(0, xs[0] - 10):xs[-1] + 10]
o = np.zeros((*m.shape, 4), 'uint8'); o[..., :3] = (20, 18, 17); o[..., 3] = (m * 255).astype('uint8'); Image.fromarray(o).save(sys.argv[2] + '/n02-heading.png'); print(m.shape)
