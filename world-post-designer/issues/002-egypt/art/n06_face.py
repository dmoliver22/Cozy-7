"""Page 6: Nabawiyya Musa, for the inside of the nib. The well-known portrait of her (photographer not named, taken in Egypt in her lifetime; she died in 1951), as printed on the cover of her memoir, Tarikhi bi-qalami, Cairo 2003 (archive.org, AAlexandrina-056539). Only the photograph is used, nothing of the cover's design.
Everything that is black in the photograph is left open, so that the pen shows through; the curtain and the scratches on the coat are taken out. The face is not changed.   python3 -P art/n06_face.py art/src/musa-2003-cover.png images"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
src, out = sys.argv[1:3]; im = Image.open(src).convert('L'); W, H = im.size
MMPX, DPI, P = .236, 400, .58; S = DPI / 25.4                                       # mm on the page for a pixel of the scan; dots .58 mm apart
KEEP = [(336,70),(420,66),(490,74),(540,110),(556,170),(552,250),(545,320),(530,372),(545,430),(530,560),(500,660),(470,730),(425,790),(388,826),(372,826),(338,790),(326,740),(314,640),(318,540),(338,455),(366,436),(352,400),(338,330),(322,250),(320,170)]
m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon(KEEP, fill=255); m = m.filter(ImageFilter.GaussianBlur(5))
g = nd.gaussian_filter(np.asarray(im, 'float32'), 1.45); v = ((g - 34) / (232 - 34)).clip(0, 1) ** .95 * (np.asarray(m, 'float32') / 255)
x0, x1, y0, y1 = 300, 580, 60, 828
v = Image.fromarray((v[y0:y1, x0:x1] * 255).astype('uint8')); w, h = round((x1 - x0) * MMPX * S), round((y1 - y0) * MMPX * S); v = np.asarray(v.resize((w, h), Image.BICUBIC), 'float32') / 255
y, x = np.mgrid[0:h, 0:w].astype('float32'); p = P * S; a = np.pi / 4; u, z = (x*np.cos(a) + y*np.sin(a)) / p * 2*np.pi, (-x*np.sin(a) + y*np.cos(a)) / p * 2*np.pi
t = (np.cos(u) + np.cos(z)) / 4 + .5; s = np.sort(t[:600, :600].ravel()); c = ((v - np.interp(t, s, np.linspace(0, 1, s.size))) * p * .9 + .5).clip(0, 1) * (v > .07)
Image.fromarray(np.dstack([np.broadcast_to(np.array((250, 244, 230)), (h, w, 3)), c * 255]).astype('uint8'), 'RGBA').quantize(64, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(out + '/n06-face.png', dpi=(DPI, DPI), optimize=True)
print('face', round(w / S, 1), 'x', round(h / S, 1), 'mm')
