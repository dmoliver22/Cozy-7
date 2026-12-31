"""Pages 4 and 5: the gate cut to the height of the page, and the governor with the prisoners who kneel. python3 -I n04_cut.py <dir with n04_gate_*.png and ink13.png> <images dir>"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
D, O = sys.argv[1:3]; INK = (20, 18, 17)
for k in 'LR': Image.open(f'{D}/n04_gate_{k}.png').crop((0, 0, 2640, 2510)).save(f'{O}/n04-gate-{k}.png')
a = Image.open(f'{D}/ink13.png'); s = a.width / 1154                      # places below: pixels of a view at twice 1154 wide, corner at (60, 780)
MAN = [(285,112),(395,112),(397,285),(488,255),(532,258),(532,302),(524,330),(524,742),(484,742),(484,430),(440,415),(385,420),(378,480),(435,590),(420,650),(385,655),(428,756),(340,756),(300,660),(240,665),(215,770),(140,797),(172,700),(172,665),(122,620),(165,545),(118,480),(165,505),(175,470),(205,440),(225,400),(170,370),(180,290),(240,230),(288,210)]
THREE = [(630,770),(735,590),(890,520),(940,488),(1020,488),(1045,560),(1085,620),(1112,760),(1112,832),(990,905),(850,925),(850,1056),(650,1056)]
def cut(poly):                                                                             # only the man with the staff, and the three who kneel
    m = Image.new('L', a.size, 0); ImageDraw.Draw(m).polygon([((60 + x / 2) * s, (780 + y / 2) * s) for x, y in poly], fill=255); return np.minimum(np.asarray(a), np.asarray(m))
box = lambda x0, y0, x1, y1: (slice(int((780 + y0 / 2) * s), int((780 + y1 / 2) * s)), slice(int((60 + x0 / 2) * s), int((60 + x1 / 2) * s)))
m1 = cut(MAN)[box(116, 108, 540, 800)]; m2 = cut(THREE)[box(625, 484, 1116, 1060)]          # set side by side, on one floor
h, w = m1.shape[0], m1.shape[1] + m2.shape[1] + int(12 * s / 2); al = np.zeros((h, w), 'uint8'); al[:, :m1.shape[1]] = m1; al[h - m2.shape[0]:, w - m2.shape[1]:] = m2
al = Image.fromarray(al).resize((al.shape[1] * 2, al.shape[0] * 2), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.6)); al = (np.clip((np.asarray(al, 'float32') / 255 - .20) / .16, 0, 1) * 255).astype('uint8')     # the worn lines of 1661 made whole and a little stronger
rgb = np.zeros((*al.shape, 4), 'uint8'); rgb[..., :3] = INK; rgb[..., 3] = al; Image.fromarray(rgb).save(f'{O}/n04-governor.png'); print(al.shape)
