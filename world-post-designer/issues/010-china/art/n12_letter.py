"""Page 12. Miwnay's letter, opened, and as it was found, folded and tied.
From plates CLVII and CLIII of A. Stein, Serindia, vol. IV (Oxford, 1921), public domain. n12_letter.py <plate_0164.jpg> <plate_0159.jpg> <letter.png> <packet.png>"""
import sys
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter as gf, label, binary_dilation
from skimage import measure
INK, CREAM = '#141211', np.array([250, 244, 230.])
# ---- the letter itself: the photograph, cut out along the edge of the old paper. The holes in it were backed when it was mended
from scipy.ndimage import binary_fill_holes, binary_closing, binary_opening
g = Image.open(sys.argv[1]).convert('L').crop((190, 250, 2690, 1810)); a = np.asarray(g).astype(np.float32) / 255; a[:40] = 1; a[:, :42] = 1; a[1490:, 2350:] = 1                # the plate's own numbers, and a speck
m = gf(a, 5) < .935; m = binary_closing(np.pad(m, 80), iterations=34)[80:-80, 80:-80]; lb, n = label(m); size = np.bincount(lb.ravel()); size[0] = 0; m = binary_fill_holes(lb == size.argmax()); m = binary_opening(m, iterations=9)
ys, xs = np.where(m); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; a, m = a[y0:y1, x0:x1], m[y0:y1, x0:x1]; al = np.clip((gf(m.astype(np.float32), 1.6) - .42) / .2, 0, 1)
t = np.clip((a - .16) / (.93 - .16), 0, 1); ink = np.clip((gf(a, 30) - a - .10) / .22, 0, 1); t = t ** .82 * (1 - .55 * ink); dark = np.array([20, 18, 17.]); rgb = dark + (CREAM - dark) * np.clip(t, 0, 1)[..., None]
pad = 46; sh = np.roll(gf(np.pad(al, pad), 11), (14, 9), (0, 1)) * .6; al, rgb = np.pad(al, pad), np.pad(rgb, ((pad, pad), (pad, pad), (0, 0)), mode='edge'); oa = al + sh * (1 - al); col = (rgb * al[..., None] + dark * (sh * (1 - al))[..., None]) / np.maximum(oa, 1e-4)[..., None]
o = Image.fromarray(np.dstack([np.clip(col, 0, 255), oa * 255]).round().astype(np.uint8), 'RGBA'); o.save(sys.argv[3], optimize=True); print('letter', o.size, 'shape', round(o.height / o.width, 4), 'mm at 200 DPI', round(o.width / 200 * 25.4, 1))
# ---- the packet, cut out of the plate by hand. 1 px of the plate = 0.1044 mm: the plate is at six sevenths of life
p = Image.open(sys.argv[2]).convert('L').crop((330, 1650, 1650, 2030)); K = 2
E = [(17,180),(17,120),(21,84),(33,59),(52,46),(90,42),(150,38),(200,34),(260,30),(330,27),(420,26),(500,25),(560,27),(600,29),(630,26),(650,22),(668,22),(690,30),(720,24),(760,22),(809,25),(812,13),(822,8),(831,15),(826,26),(870,24),(900,28),(960,30),(1000,36),(1040,42),(1058,45),(1066,36),(1080,38),(1092,46),(1120,46),(1152,49),(1164,37),(1160,22),(1180,13),(1220,10),(1232,22),(1250,40),(1263,62),(1257,80),(1259,120),(1261,162),(1255,205),(1240,232),(1222,250),(1190,260),(1160,268),(1110,290),(1060,300),(1010,306),(960,314),(910,318),(860,317),(810,313),(760,308),(700,313),(672,318),
     (700,323),(760,328),(797,331),(832,341),(870,343),(900,338),(911,344),(905,352),(860,354),(820,351),(780,342),(700,335),(648,328),(625,327),(590,332),(560,334),(500,331),(450,333),(400,335),(300,339),(200,343),(130,347),(80,348),(55,341),(38,319),(26,280),(20,230)]
big = p.resize((p.width * K, p.height * K), Image.LANCZOS); al = Image.new('L', big.size); ImageDraw.Draw(al).polygon([(x * K, y * K) for x, y in E], fill=255); al = gf(np.asarray(al).astype(np.float32) / 255, 1.3)
a = np.asarray(big).astype(np.float32) / 255; a = gf(a, .8); a = a / (gf(a * al, 90) / np.maximum(gf(al, 90), .02)) * .74; t = np.clip((a - .15) / (.86 - .15), 0, 1); t = t ** .80; dark = np.array([20, 18, 17.]); rgb = dark + (CREAM - dark) * t[..., None]
pad = 40; sh = gf(np.pad(al, pad), 9); sh = np.roll(sh, (12, 7), (0, 1)) * .62; al, t3 = np.pad(al, pad), np.pad(rgb, ((pad, pad), (pad, pad), (0, 0)), mode='edge'); out_a = al + sh * (1 - al); col = (t3 * al[..., None] + dark * (sh * (1 - al))[..., None]) / np.maximum(out_a, 1e-4)[..., None]
o = Image.fromarray(np.dstack([np.clip(col, 0, 255), out_a * 255]).round().astype(np.uint8), 'RGBA'); o.save(sys.argv[4], optimize=True); mm = .1044 / K; print('packet', o.size, 'px', round(o.width * mm, 1), 'x', round(o.height * mm, 1), 'mm with its margin')
