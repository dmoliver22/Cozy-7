"""The divers' photograph, Western Mail (Perth), 6 April 1907, p. 26 (National Library of Australia, nla.news-article37395446), in the paper's own ink. python3 -I art/n16_men.py <divers_native.png> <out.jpg>"""
import sys, numpy as np
from PIL import Image
g = Image.open(sys.argv[1]).convert('L').crop((8, 8, 776, 574)); a = np.asarray(g, float) / 255; I, C = np.array((20, 18, 17.)), np.array((250, 244, 230.))
Image.fromarray((I + (C - I) * a[..., None]).astype('uint8')).save(sys.argv[2], quality=94); print(g.size)
