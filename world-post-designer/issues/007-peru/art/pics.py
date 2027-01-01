"""Old prints, cut and cleaned for the paper. Nothing is retouched beyond what is said here.
python3 -P art/pics.py <folder of the downloads> images [names]"""
import sys, numpy as np
from PIL import Image, ImageFilter
Image.MAX_IMAGE_PIXELS = None
SRC, OUT = sys.argv[1], sys.argv[2]; only = sys.argv[3:]
INK, CREAM, WHITE, RED = (np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float) for h in ('#141211', '#faf4e6', '#ffffff', '#B5121B'))
def duo(g, lo, hi, light=CREAM, dark=INK, gamma=1.0): v = np.clip((np.asarray(g, float) - lo) / (hi - lo), 0, 1) ** gamma; return Image.fromarray((dark + (light - dark) * v[..., None]).astype(np.uint8))
def save(im, name, q=88): im.save(f'{OUT}/{name}.jpg', quality=q, dpi=(200, 200)); print(name, im.size)
HOLES = [(980, 380, 42, 96, 20), (1446, 1268, 26, 0, 80), (828, 1706, 46, 0, 110)]      # in the enlarged picture: centre, size, and from where the patch comes
def want(n): return not only or n in only
# page 3: the cover of the booklet "Leguia, 29 de Mayo 1909-1925", Lima 1925 (archive.org, legua29demayo19000unse, University of North Carolina at Chapel Hill); the upper part, its own colours, the paper lighter; the worm holes are in the original
if want('n03'):
    a = Image.open(f'{SRC}/dl-F/leguia-cover.jpg').convert('RGB'); c = a.crop((0, 24, 2640, 24 + round(2640 * 131 / 312)))
    f = np.asarray(c, float); f = np.clip((f - np.array([22, 14, 12])) * np.array([1.30, 1.34, 1.36]), 0, 255); save(Image.fromarray(f.astype(np.uint8)), 'n03-leguia', 88)
# page 2: "View in the Cemetery, Lima", wood engraving, E. G. Squier, Peru, New York 1877, p. 53 (archive.org, gri_peruincident00squi, Getty Research Institute); ink on white
if want('n02'):
    a = Image.open(f'{SRC}/dl-P/crops/06_burial_lima_cemetery.jpg').convert('L'); c = a.crop((8, 40, 1417, 40 + round(1409 * 105 / 152.5))); save(duo(c, 46, 214, WHITE), 'n02-burial', 90)
# page 4: a Carmelite nun of Lima, wood engraving, M. A. Fuentes, Lima; or, Sketches of the Capital of Peru, Paris 1866, p. 33 (archive.org, limaorsketcheso00fuenrich); enlarged twice, ink on white
if 'n04nun' in only:      # not used in the issue
    a = Image.open(f'{SRC}/dl-P/crops/10_carmelite_nun.jpg').convert('L'); a = a.resize((a.width * 2, a.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2, 120, 2)); save(duo(a, 58, 212, WHITE), 'n04-nun', 90)
# page 14: "Senora Clorinda Matto de Turner", drawn on stone by E. San Cristoval, El Peru Ilustrado no. 22, Lima, 8 October 1887, cover (archive.org, elperuilustrado1887lima); two wormholes, a pencil line and a stain in the empty paper taken out, ink on white
if want('n14'):
    a = Image.open(f'{SRC}/dl-P/crops/16_matto_de_turner.jpg').convert('L'); a = a.resize((a.width * 2, a.height * 2), Image.LANCZOS); f = np.asarray(a, float); yy, xx = np.mgrid[0:f.shape[0], 0:f.shape[1]]
    for x, y, r, dx, dy in HOLES: m = np.clip((r * 1.35 - np.hypot(xx - x, yy - y)) / (r * .35), 0, 1)[..., None][..., 0]; f = f * (1 - m) + np.roll(np.roll(f, dy, 0), dx, 1) * m
    f[:170, :640] = 255; f[:60, 900:] = 255; f[700:, :40] = 255; f[150:330, 1260:] = 255; save(duo(Image.fromarray(f[30:].astype(np.uint8)), 30, 138, WHITE), 'n14-matto', 90)
# not used: "Arequipa and the Volcano of Misti", wood engraving, E. G. Squier, Peru, New York 1877 (archive.org, peruincidentsoft00squi); the sky and the foreground cropped
if want('n04'):
    a = Image.open(f'{SRC}/dl-Z/squier_arequipa.jpg').convert('L').rotate(-90, expand=True); W, H = a.size      # the page lay on its side
    c = a.crop((490, 262, 490 + 2470, 262 + round(2470 * 142 / 312))); save(duo(c, 48, 196, WHITE), 'n04-arequipa')
# page 7: "Landing Place", aquatint by G. Maile and J. Bluck after E. E. Vidal, 1820 (archive.org, picturesqueillus00vida, Getty Research Institute); a little of the sky and the edge cropped; its own colours, the paper a little lighter
if want('n07'):
    a = Image.open(f'{SRC}/dl-Z/vidal_landing.jpg').convert('RGB').rotate(-90, expand=True); c = a.crop((306, 112, 306 + 3080, 112 + round(3080 * 226 / 312)))
    f = np.asarray(c, float); yy, xx = np.mgrid[0:f.shape[0], 0:f.shape[1]]; cx, cy = 2950, 260; m = np.clip((62 - np.hypot(xx - cx, yy - cy)) / 22, 0, 1)[..., None]; g = np.roll(f, 130, 0); f = f * (1 - m) + g * m      # one grey stain in the sky is covered with the sky beside it
    f = np.clip((f - np.array([14, 12, 10])) * np.array([1.07, 1.06, 1.10]), 0, 255); save(Image.fromarray(f.astype(np.uint8)), 'n07-landing', 86)
# page 15: the letter in numbers, M. F. Paz Soldan, Historia del Peru independiente, primer periodo, Lima 1868, p. 120 (archive.org, bub_gb_6LICAAAAYAAJ); only the block of the letter
if want('n15'):
    a = Image.open(f'{SRC}/dl-B/ps_0146.jpg').convert('L'); save(duo(a.crop((368, 676, 2152, 1768)), 60, 235, WHITE), 'n15-letter', 92)
# page 16: the writing in the Jogimara cave, photogravure, "Cave Inscriptions in Ramgarh Hill", plate XLIII b, Archaeological Survey of India, Annual Report 1903-04, Calcutta 1906 (archive.org, in.ernet.dli.2015.207529, leaf 223); the edges cropped, the grain softened a little
if want('n16'):
    a = Image.open(f'{SRC}/dl-N/asi223full.jpg').convert('L'); c = a.crop((440, 1972, 440 + 4060, 1972 + round(4060 * 138 / 312))).filter(ImageFilter.GaussianBlur(3.2)).resize((3000, round(3000 * 138 / 312)), Image.LANCZOS); save(duo(c, 12, 238, CREAM, gamma=.95), 'n16-cave', 86)
