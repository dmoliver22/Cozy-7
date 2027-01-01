"""Page 15: the inscription of the Jogimara cave, Ramgarh hill. Archaeological Survey of India, Annual Report 1903-04 (Calcutta 1906), plate XLIII b; archive.org in.ernet.dli.2015.207529, leaf 223. Two crops, nothing redrawn; and the board of the knight's poem.
Usage: python3 -P art/n15_rock.py <out> <Ramgarh-plate-XLIII-b-the-writing.png>"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *; from PIL import Image
im = Image.open(sys.argv[2]).convert('L'); print(im.size)
x0, y0, w = 860, 150, 2620; h = round(w * 186 / 312); print('rock', w, h, 'dpi', w / 312 * 25.4)
ink = im.crop((x0, y0, x0 + w, y0 + h)).point([round(0x14 + (255 - 0x14) * v / 255) for v in range(256)]); ink.save(sys.argv[1] + '/n15-rock.png', optimize=True)
x0, y0, w, h = 1030, 612, 1176, 336; s = im.crop((x0, y0, x0 + w, y0 + h)); s = s.point([round(0x14 + (255 - 0x14) * v / 255) for v in range(256)]); s.save(sys.argv[1] + '/n15-name.png', optimize=True); print('name', w, h, 'dpi', w / 150 * 25.4)
Q = 18.75; o = []
marks = {(2, 1), (1, 0), (0, 5), (3, 2)}                       # squares 8, 16, 24 and 32: heart, come, songs, love; they leave one path only
for r in range(4):
    for c in range(8): o.append(f'<rect x="{c*Q}" y="{r*Q}" width="{Q}" height="{Q}" fill="{"#B5121B" if (r, c) in marks else INK if (r + c) % 2 else mix(.9)}"/>')
o.append(f'<rect x=".3" y=".3" width="{8*Q-.6}" height="{4*Q-.6}" fill="none" stroke="{INK}" stroke-width=".6"/>')
save('n15-board', 8 * Q, 4 * Q, o)
