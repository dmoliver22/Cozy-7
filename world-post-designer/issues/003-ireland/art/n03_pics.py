"""Page 3: Margaret Skinnider in boy's clothes (her book, 1917, facing p. 21) and the elephant's title page (1682), both as ink on cream.
python3 -I art/n03_pics.py <skin.zip> <mullen page png> images"""
import sys, zipfile, io
from PIL import Image, ImageFilter, ImageOps, ImageChops
INK, CREAM = (20, 18, 17), (250, 244, 230); z, m, out = sys.argv[1:4]
def duo(g, lo, hi, gamma=1.0, paper=CREAM):
    t = [max(0, min(1, (i - lo) / (hi - lo))) ** gamma for i in range(256)]
    return Image.merge('RGB', [g.point([round(INK[c] + (paper[c] - INK[c]) * v) for v in t]) for c in range(3)])
f = zipfile.ZipFile(z); im = Image.open(io.BytesIO(f.read('doingmybitforire00skin_jp2/doingmybitforire00skin_0043.jp2'))).convert('L')
im = im.crop((598, 588, 1252, 1557)); im = im.filter(ImageFilter.GaussianBlur(2.1)).resize((1308, 1938), Image.LANCZOS).filter(ImageFilter.UnsharpMask(5, 80, 2))      # from the cap to the knees: her face as large as the scan allows
print('skinnider', im.size, im.getextrema()); duo(im, 34, 226, .92).save(out + '/n03-skinnider.jpg', quality=90)
p = Image.open(m).convert('L'); print('page', p.size); bg = p.resize((p.width//8, p.height//8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(9)).resize(p.size, Image.BICUBIC)   # take the shadows of the old paper out
p = ImageChops.divide(p, bg) if hasattr(ImageChops, 'divide') else Image.frombytes('L', p.size, bytes(min(255, a * 255 // max(b, 1)) for a, b in zip(p.tobytes(), bg.tobytes())))
p = p.crop((58, 58, 1572, 2368))
duo(p, 95, 222).save(sys.argv[4] if len(sys.argv) > 4 else out + '/n03-elephant.jpg', quality=90); print('elephant', p.size)
