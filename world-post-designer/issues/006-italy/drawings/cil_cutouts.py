"""Issue 006 · page 1: cut the six inscriptions for "the wall" out of the CIL IV facsimile plates (Berlin, 1871, public domain;
archive.org inscriptionespari00zang, leaves 0331, 0333, 0337, 0355) and turn each into ink on a transparent ground.
Plates XI and XIV are printed sideways and are turned upright first. Boxes are in the 1400-px previews' coordinates.
Run: python3 -I cil_cutouts.py <dir of the four leaf JPEGs> <out dir>"""
import sys, os
from PIL import Image, ImageOps
src, out = sys.argv[1:3]
LEAF = {'XI': ('cil4_leaf0331.jpg', -90), 'XII': ('cil4_leaf0333.jpg', 0), 'XIV': ('cil4_leaf0337.jpg', -90), 'XXII': ('cil4_leaf0355.jpg', 0)}
CUTS = {  # name: plate, (x0, y0, x1, y1) in the preview, CIL IV number
    'admiror': ('XI', (705, 800, 1334, 905)),    # 2487, Plate XI no. 11
    'alliget': ('XIV', (715, 62, 1305, 282)),    # 1649, Plate XIV no. 4
    'nero': ('XIV', (565, 360, 1042, 438)),      # 2124, Plate XIV no. 6
    'vici': ('XIV', (698, 588, 905, 700)),       # 2119, Plate XIV no. 8
    'pyrrhus': ('XXII', (78, 465, 498, 592)),    # 1852, Plate XXII no. 4
    'zosimus': ('XII', (55, 185, 398, 1062)),    # 1684, Plate XII no. 2
}
# the plate's own marks inside a box (its numbers and scales), in the same preview coordinates: erased
ERASE = {'zosimus': [(300, 945, 326, 980), (298, 990, 324, 1012), (165, 1028, 380, 1062)], 'admiror': [(1150, 876, 1190, 905)], 'alliget': [(745, 62, 770, 82)], 'vici': [(760, 690, 790, 700), (875, 688, 905, 700)]}
plates = {}
for k, (f, rot) in LEAF.items():
    im = Image.open(os.path.join(src, f)).convert('L')
    plates[k] = im.rotate(rot, expand=True) if rot else im
for name, (pl, (x0, y0, x1, y1)) in CUTS.items():
    im = plates[pl]; W, H = im.size; s = max(W, H) / 1400
    c = im.crop((round(x0 * s), round(y0 * s), round(x1 * s), round(y1 * s)))
    hist = sorted(c.get_flattened_data()); bg = hist[int(len(hist) * 0.6)]          # the paper's tone
    ink = 35
    a = c.point(lambda v: 0 if v >= bg - 32 else min(255, round(255 * ((bg - 32 - v) / (bg - 32 - ink)) ** 0.7)))
    for ex0, ey0, ex1, ey1 in ERASE.get(name, []):
        a.paste(0, (round((ex0 - x0) * s), round((ey0 - y0) * s), round((ex1 - x0) * s), round((ey1 - y0) * s)))
    # a straight vertical line near either edge is the plate's frame or a column rule, not writing: drop it
    w, h = a.size; px = a.load()
    for xx in list(range(0, w // 10)) + list(range(w - w // 10, w)):
        if sum(1 for yy in range(h) if px[xx, yy] > 80) > 0.45 * h:
            for dx in range(-6, 7):
                if 0 <= xx + dx < w:
                    for yy in range(h): px[xx + dx, yy] = 0
    rgba = Image.new('RGBA', c.size, (29, 27, 24, 0)); rgba.putalpha(a)
    rgba.save(os.path.join(out, f'cil_{name}.png')); print(name, c.size, 'paper', bg)
