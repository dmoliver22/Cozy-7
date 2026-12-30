"""Page 6. South Island, Lake Turkana, from the International Space Station: NASA iss072e421838, 3 January 2025 (public domain),
turned 90 degrees anticlockwise, cropped, and graded to black and white with the lake taken nearly to black. North is up and to the right, about 40 degrees
clockwise from the top; Ferguson Gulf (where the hat came ashore) is almost straight up the page. n06_island.py <iss072_orig.jpg> <out.jpg> [dpi]"""
import sys
import numpy as np
from PIL import Image, ImageFilter
Image.MAX_IMAGE_PIXELS = None
src, out = sys.argv[1], sys.argv[2]; dpi = int(sys.argv[3]) if len(sys.argv) > 3 else 225
im = Image.open(src).convert('RGB').rotate(90, expand=True)                       # 2768 x 4928
W, H = round(312 / 25.4 * dpi), round(447 / 25.4 * dpi)
w = im.width; h = round(w * 447 / 312); im = im.crop((0, 0, w, h)); print('crop', w, h, 'dpi', w / 312 * 25.4)
im = im.resize((W, H), Image.LANCZOS)
a = np.asarray(im).astype(np.float32) / 255
r, g, b = a[..., 0], a[..., 1], a[..., 2]
water = np.clip(((b + g) / 2 - r) * 9 + .1, 0, 1)                                 # teal water against red land
water = np.asarray(Image.fromarray((water * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6)), np.float32) / 255
l = .5 * r + .4 * g + .1 * b
lo = np.asarray(Image.fromarray((l * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(dpi * .5)), np.float32) / 255
l = np.clip(.40 + (l - lo) * 2.5 + (lo - .36) * 1.1, 0, 1)                        # local contrast, so that the land keeps its bones
l = l * (1 - water) + water * (.055 + .02 * l)
y = np.linspace(0, 447, H)[:, None]; x = np.linspace(0, 312, W)[None, :]
top = 1 / (1 + np.exp((y - 52) / 9))                                            # dark behind the headline, and behind the last line, bottom left
bot = 1 / (1 + np.exp(-(y - 292) / 15))
k = (1 - .84 * top) * (1 - .72 * bot)
l = l * k
ink, cream = np.array([20, 18, 17.]), np.array([250, 244, 230.])
p = ink + (cream - ink) * (l[..., None] ** 1.05)
p += np.random.default_rng(9).normal(0, 1.6, (H, W, 1))
Image.fromarray(np.clip(p, 0, 255).astype(np.uint8)).save(out, quality=88, dpi=(dpi, dpi))
