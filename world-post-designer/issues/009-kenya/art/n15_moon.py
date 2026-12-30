"""Page 15. The full Moon: NASA Goddard Space Flight Center, GSFC_20171208_Archive_e001861, made from Lunar Reconnaissance Orbiter data (public domain).
Turned a quarter turn, because from Kenya, on the equator, a full Moon comes up lying on its side: north is to the left when you face the east.
Greyscale, on the page's ink. n15_moon.py <fullmoon.jpg> <out.jpg> [mm] [dpi]"""
import sys
import numpy as np
from PIL import Image
im = Image.open(sys.argv[1]).convert('L').rotate(90); mm = float(sys.argv[3]) if len(sys.argv) > 3 else 180; dpi = int(sys.argv[4]) if len(sys.argv) > 4 else 300
a = np.asarray(im).astype(np.float32) / 255; ys, xs = np.where(a > .12); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); print(x0, x1, y0, y1)
p = 14; im = im.crop((x0 - p, y0 - p, x1 + p, y1 + p)); n = round(mm / 25.4 * dpi); im = im.resize((n, n), Image.LANCZOS); a = np.asarray(im).astype(np.float32) / 255
a = np.clip((a - .04) / .90, 0, 1) ** .92
ink, cream = np.array([20, 18, 17.]), np.array([250, 244, 230.])
Image.fromarray((ink + (cream - ink) * a[..., None]).clip(0, 255).astype(np.uint8)).save(sys.argv[2], quality=90, dpi=(dpi, dpi))
