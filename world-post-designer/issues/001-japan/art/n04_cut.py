"""Pages 4 and 5: the gate cut to the height of the page, and the governor with the prisoners who kneel. python3 -I n04_cut.py <dir with n04_gate_*.png and ink13.png> <images dir>"""
import sys, numpy as np
from PIL import Image, ImageDraw
D, O = sys.argv[1:3]; INK = (20, 18, 17)
for k in 'LR': Image.open(f'{D}/n04_gate_{k}.png').crop((0, 0, 2640, 2510)).save(f'{O}/n04-gate-{k}.png')
a = Image.open(f'{D}/ink13.png'); s = a.width / 1154; m = Image.new('L', a.size, 0); dr = ImageDraw.Draw(m)   # only the man with the staff and the three who kneel
for p in ([(112, 1180), (112, 1000), (140, 890), (195, 835), (262, 835), (290, 905), (330, 905), (322, 1150), (285, 1180)], [(372, 1310), (372, 1150), (425, 1070), (500, 1020), (575, 1020), (612, 1110), (614, 1200), (560, 1232), (482, 1310)]): dr.polygon([(x * s, y * s) for x, y in p], fill=255)
al = np.minimum(np.asarray(a), np.asarray(m)); al = al[int(828 * s):int(1312 * s), int(108 * s):int(618 * s)]
rgb = np.zeros((*al.shape, 4), 'uint8'); rgb[..., :3] = INK; rgb[..., 3] = al; Image.fromarray(rgb).save(f'{O}/n04-governor.png'); print(al.shape)
