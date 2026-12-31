"""Page 6: Lilian Bland beside her engine, Flight, 16 July 1910, p. 561 (left-hand photograph; photographer not named). The scan has 150 dots to the inch: 339 x 414 dots for 62 mm, enough for a newspaper screen of 85 lines and no more.
python3 -P art/n06_bland.py <page.png> images   -> n06-bland.jpg"""
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import gaussian_filter
a = np.asarray(Image.open(sys.argv[1]).convert('L').crop((86, 829, 421, 1240)), float)
rows = a.mean(1) - gaussian_filter(a.mean(1), 5); a = np.clip(a - .8*rows[:, None], 0, 255)     # the scanner's fine bands
im = Image.fromarray(a.astype('uint8')); im = im.resize((im.width*4, im.height*4), Image.BICUBIC).filter(ImageFilter.UnsharpMask(5, 70, 2))
b = np.asarray(im, float); lo, hi = np.percentile(b, (1, 98.5)); b = np.clip((b - lo)/(hi - lo), 0, 1)**.86
INK, W = np.array([20, 18, 17.]), np.array([255, 255, 255.]); out = INK + (W - INK)*b[..., None]
Image.fromarray(out.round().astype('uint8')).save(f'{sys.argv[2]}/n06-bland.jpg', quality=90, dpi=(550, 550)); print(im.size)
