"""Page 3: the camel tin at its real size (15 cm long) and the police round the camel. Plate facing p. 46 of the Annual Report for the year 1939, Central Narcotics Intelligence Bureau, Cairo 1940 (archive.org); an Egyptian state publication, free.
python3 -P art/n03_tin.py art/src/cnib-1939-plate.jpg images"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
src, out = sys.argv[1:3]; im = Image.open(src).convert('L')
P = [(140,78),(160,50),(185,34),(212,29),(240,30),(262,42),(278,55),(292,82),(312,120),(332,160),(355,205),(380,250),(384,262),(375,270),(374,400),(371,700),(369,985),(376,1008),(372,1022),(364,1036),(345,1078),(322,1122),(313,1150),(290,1172),(262,1190),(235,1198),(205,1201),(170,1196),(140,1178),(116,1158),(92,1125),(72,1085),(56,1045),(44,1020),(40,1000),(42,988),(49,980),(50,700),(51,400),(52,268),(44,258),(48,240),(62,214),(85,168),(108,120),(126,88)]
K = 150 / (1201 - 29); DPI = 400; S = K * DPI / 25.4                                   # mm per pixel, then scale
t = im.crop((500, 500, 920, 1740)); w, h = round(420 * S), round(1240 * S); t = t.resize((w, h), Image.LANCZOS)
m = Image.new('L', (w * 3, h * 3), 0); ImageDraw.Draw(m).polygon([(x * S * 3, y * S * 3) for x, y in P], fill=255); m = m.resize((w, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.2))
g = np.asarray(t, 'float32'); v = ((g - 38) / (212 - 38)).clip(0, 1) ** 1.02; ink, wh = np.array((20, 18, 17)), np.array((255, 255, 255))
Image.fromarray(np.dstack([ink + (wh - ink) * v[..., None], np.asarray(m)]).astype('uint8'), 'RGBA').save(out + '/n03-tin.png', dpi=(DPI, DPI)); print('tin', round(420 * K, 2), 'x', round(1240 * K, 2), 'mm')
p = np.asarray(im.crop((1446, 1270, 2300, 1803)), 'float32'); v = ((p - np.percentile(p, .5)) / (np.percentile(p, 99.3) - np.percentile(p, .5))).clip(0, 1) ** .92
Image.fromarray((ink + (wh - ink) * v[..., None]).astype('uint8')).save(out + '/n03-police.png'); print('police', 854 / 533)
