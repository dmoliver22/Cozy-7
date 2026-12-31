"""Page 16: the twenty people of the Huexotzinco Codex, sheet 1 (1531; Library of Congress), their ink alone, on cream.   python3 -P art/n16_twenty.py codex_full.jpg images   -> n16-men.png, n16-women.png"""
import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
im = Image.open(sys.argv[1]).convert('RGB'); s = im.size[0] / 2165; INK, CREAM = np.array([20, 18, 17.]), np.array([250, 244, 230.])
def strip(box, poly, wmm, name, dpi=420):
    c = im.crop(tuple(int(v*s) for v in box)); a = np.asarray(c, float)
    # ink is dark in every channel; the paper is taken away by a wide local maximum
    g = a[..., 0]*.5 + a[..., 1]*.4 + a[..., 2]*.1; bg = nd.gaussian_filter(nd.percentile_filter(g[::6, ::6], 82, size=21), 6); bg = np.asarray(Image.fromarray(bg.astype('float32')).resize(c.size, Image.BICUBIC)); d = np.clip(1 - g/bg, 0, 1)
    k = np.clip((d - .36)/.24, 0, 1)
    from PIL import ImageDraw
    m = Image.new('L', c.size, 0); ImageDraw.Draw(m).polygon([((x - box[0])*s, (y - box[1])*s) for x, y in poly], fill=255); k *= np.asarray(m)/255
    lab, n = nd.label(k > .35); size = nd.sum(k > .35, lab, range(n + 1)); keep = size[lab] > 260; near = nd.binary_dilation(keep, iterations=26); keep |= (size[lab] > 34) & near & (k > .35); keep = nd.binary_dilation(keep, iterations=3); k *= keep
    W = int(wmm/25.4*dpi); H = round(W*c.size[1]/c.size[0]); K = np.asarray(Image.fromarray((k*255).astype('uint8')).resize((W, H), Image.LANCZOS), float)/255; K = np.clip((K - .28)/.44, 0, 1)[..., None]
    Image.fromarray((CREAM*(1 - K) + INK*K).round().astype('uint8')).save(f'{sys.argv[2]}/{name}.png', dpi=(dpi, dpi), optimize=True); print(name, W, H, 'mm', wmm, round(wmm*H/W, 1))
strip((1024, 1030, 2100, 1300), [(1024, 1030), (2100, 1030), (2100, 1300), (1024, 1300)], 300, 'n16-men')
strip((526, 1318, 2140, 1668), [(534.4, 1417), (572, 1417), (572, 1372), (640, 1318), (2140, 1318), (2140, 1668), (549, 1668), (548, 1617), (538.6, 1488), (535.8, 1447)], 300, 'n16-women')
