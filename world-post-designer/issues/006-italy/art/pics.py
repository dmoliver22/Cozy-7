"""Old prints and press pictures, cut and turned into the paper's two inks. Nothing is retouched beyond what is said here.
python3 -I art/pics.py <folder of the downloads> images"""
import sys, numpy as np
from PIL import Image, ImageFilter
Image.MAX_IMAGE_PIXELS = None
SRC, OUT = sys.argv[1], sys.argv[2]; only = sys.argv[3:]
INK, CREAM, WHITE = (np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float) for h in ('#141211', '#faf4e6', '#ffffff'))
def duo(g, lo, hi, light=CREAM, dark=INK, gamma=1.0): v = np.clip((np.asarray(g, float) - lo) / (hi - lo), 0, 1) ** gamma; return Image.fromarray((dark + (light - dark) * v[..., None]).astype(np.uint8))
def save(im, name, q=88): im.save(f'{OUT}/{name}.jpg', quality=q, dpi=(200, 200)); print(name, im.size)
def want(n): return not only or n in only
# page 4: the two portraits printed side by side in Mundo Argentino, 21 November 1934, p. 70; enlarged twice, the screen of the old print left as it is
if want('n04'):
    a = Image.open(f'{SRC}/dl-X/ma_0068.jpg').convert('L')
    for name, box, ang in (('n04-prison', (1456, 1458, 2054, 2072), -.35), ('n04-passport', (2140, 820, 2734, 1430), -.5)):
        c = a.crop(box); c = c.resize((c.width * 2, c.height * 2), Image.LANCZOS); save(duo(c, 62, 205), name, 86)
# page 5: the frontispiece of the Novella, Florence 1820 (Getty copy); the lines only, without the stains of the paper
if want('n05'):
    g = Image.open(f'{SRC}/dl-X/grasso6.jpg').convert('L').crop((350, 640, 3060, 3470)); f = np.asarray(g, float)
    small = g.resize((g.width // 8, g.height // 8), Image.BOX); bg = small.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(7)).resize(g.size, Image.BICUBIC)      # the paper, without the lines
    n = Image.fromarray(np.clip(f / np.maximum(np.asarray(bg, float), 90) * 235, 0, 255).astype(np.uint8)); n = n.resize((n.width * 5 // 4, n.height * 5 // 4), Image.LANCZOS)
    from scipy import ndimage as nd      # dust: anything small that stands alone, away from the drawing, goes
    a = np.asarray(n).astype(float); ink = a < 150; lab, k = nd.label(nd.binary_dilation(ink, iterations=9)); size = nd.sum(ink, lab, range(k + 1)); alone = (size < 1500)[lab] & (lab > 0); a[alone | (lab == 0)] = 255; a = a[:int(a.shape[0] * .968)]
    save(duo(a, 84, 184, WHITE), 'n05-grasso', 86)
# page 6: the right edge of the old print of the execution (Wellcome Collection 1999i, CC BY 4.0)
if want('n06'):
    a = Image.open(f'{SRC}/dl-D/w_1999i.jpg').convert('L'); c = a.crop((5170, 110, 6790, 5010)); c = c.resize((int(c.width * .78), int(c.height * .78)), Image.LANCZOS); save(duo(c, 48, 206, WHITE), 'n06-column')
# page 10: the strike of the errand girls, L'Illustrazione Italiana, 6 July 1902, pp. 8-10 (Internet Archive); photographs "fot. Treves", drawings R. Salvadori; enlarged, the screen of the old print left as it is
if want('n10'):
    def page(n):
        g = Image.open(f'{SRC}/dl-E/ill27/RAV0070589_1902_00027_0{n}.jpg').convert('RGB').split()[1]; f = np.asarray(g, float); bg = np.asarray(g.resize((g.width // 12, g.height // 12), Image.BOX).filter(ImageFilter.MaxFilter(41)).filter(ImageFilter.GaussianBlur(14)).resize(g.size, Image.BICUBIC), float)
        return Image.fromarray(np.clip(f / bg * 240, 0, 255).astype(np.uint8))
    P = {n: page(n) for n in ('08', '09', '10')}
    for name, n, box, k, lo, hi, ga in (('n10-breakfast', '08', (231, 1368, 1091, 1988), 2.6, 26, 226, .92), ('n10-general', '09', (151, 1191, 505, 1932), 2.4, 20, 215, .92), ('n10-corporal', '08', (1149, 1375, 1545, 2005), 2.4, 24, 220, .92), ('n10-ring', '09', (136, 182, 974, 792), 2.2, 22, 226, .92), ('n10-fight', '10', (112, 1088, 812, 1998), 2.0, 30, 236, 1.0), ('n10-box', '08', (265, 228, 850, 1130), 2.0, 30, 236, 1.0), ('n10-rest', '08', (945, 205, 1548, 1128), 2.0, 30, 236, 1.0)):
        c = P[n].crop(box); c = c.resize((int(c.width * k), int(c.height * k)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2, 60, 2)); save(duo(c, lo, hi, WHITE, gamma=ga), name, 87)
