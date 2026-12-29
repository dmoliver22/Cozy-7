"""Issue 007 page 13: page 157 of Manuel de Odriozola, Documentos históricos del Perú, vol. 1 (Lima, 1863; archive.org
documentoshisto1v2odri, leaf 175; public domain), from the sentence signed by José Antonio de Areche in Cusco on
15 May 1781. Trimmed to the paper; the two red underlines, under "para solo memoria y escarmiento de su execrable
accion" and "para que no quede memoria de tales documentos", are ours and the caption says so. Nothing else is changed.
Run: python3 -I p13_sentence.py odri_leaf0175.jpg out.png"""
import sys
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB')
X0, Y0 = 40, 20
c = im.crop((X0, Y0, 2140, 3440))
d = ImageDraw.Draw(c)
d.line((357 - X0, 2199 - Y0, 1530 - X0, 2199 - Y0), fill=(181, 18, 27), width=6)
d.line((280 - X0, 757 - Y0, 1642 - X0, 757 - Y0), fill=(181, 18, 27), width=6)   # "para solo memoria y escarmiento de su execrable accion"
c.save(out, quality=95)
print(out, c.size)
