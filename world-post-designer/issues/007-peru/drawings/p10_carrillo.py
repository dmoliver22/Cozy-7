"""Issue 007 page 10: Carrillo's paragraph naming the "corriente del Niño", from Boletín de la Sociedad Geográfica de Lima
II (1892), p. 84 (archive.org boletndelasocied2189soci, leaf 92, BHL scan, public domain). Cropped to the paragraph; the
two red underlines are ours and the caption says so. Nothing else is changed.
Run: python3 -I p10_carrillo.py carrillo_0092_full.jpg out.png"""
import sys
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB')
X0, Y0 = 150, 1577
c = im.crop((X0, Y0, 1900, 2281))
d = ImageDraw.Draw(c)
RED = (181, 18, 27)
for x0, x1, y in ((1168, 1594, 172), (102, 566, 648)):     # "corriente del Niño" twice, under the baseline
    d.line((x0, y, x1, y), fill=RED, width=6)
c.save(out)
print(out, c.size)
