"""Old prints and press pictures, cut and turned into the paper's two inks. Nothing is retouched beyond what is said here.
python3 -I art/pics.py <folder of the downloads> images"""
import sys, numpy as np
from PIL import Image, ImageFilter
Image.MAX_IMAGE_PIXELS = None
SRC, OUT = sys.argv[1], sys.argv[2]; only = sys.argv[3:]
INK, CREAM, WHITE = (np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float) for h in ('#141211', '#faf4e6', '#ffffff'))
def duo(g, lo, hi, light=CREAM, dark=INK, gamma=1.0): v = np.clip((np.asarray(g, float) - lo) / (hi - lo), 0, 1) ** gamma; return Image.fromarray((dark + (light - dark) * v[..., None]).astype(np.uint8))
def save(im, name, q=88): im.save(f'{OUT}/{name}.jpg', quality=q, dpi=(200, 200)); print(name, im.size)
def lift(a):      # a hazy picture: its darkest and lightest tones go back to dark and light, the middle a little up, the colours as strong as before
    f = np.asarray(a, float); y = f @ np.array([.299, .587, .114]); lo, hi = np.percentile(y, (.6, 99.4)); t = np.clip((y - lo) / (hi - lo), 0, 1); m = .5 * t ** .78 + .5 * (3 * t ** 1.56 - 2 * t ** 2.34); n = 14 + 236 * m; return Image.fromarray(np.clip(n[..., None] + (f - y[..., None]) * np.clip(n / np.maximum(y, 24), .8, 1.7)[..., None], 0, 255).round().astype(np.uint8))
def want(n): return not only or n in only
# page 4: the two portraits printed side by side in Mundo Argentino, 21 November 1934, p. 70; enlarged twice, the screen of the old print left as it is
if want('n04'):
    a = Image.open(f'{SRC}/dl-X/ma_0068.jpg').convert('L')
    for name, box, ang in (('n04-prison', (1456, 1458, 2054, 2072), -.35), ('n04-passport', (2140, 820, 2734, 1430), -.5)):
        c = a.crop(box); c = c.resize((c.width * 2, c.height * 2), Image.LANCZOS); 
        if name == 'n04-prison':                                        # one white hole in the old print, in the hair: filled with the hair beside it
            f = np.asarray(c).copy(); h_, w_ = f.shape; cy, cx = int(.0645 * h_), int(.3525 * w_); R_ = 20; yy, xx = np.mgrid[-R_:R_ + 1, -R_:R_ + 1]; m = np.clip((R_ - np.hypot(yy, xx)) / 7, 0, 1); p_ = f[cy - R_:cy + R_ + 1, cx - R_:cx + R_ + 1].astype(float); q_ = f[cy + 24:cy + 24 + 2 * R_ + 1, cx - R_ - 14:cx + R_ + 1 - 14].astype(float); f[cy - R_:cy + R_ + 1, cx - R_:cx + R_ + 1] = (p_ * (1 - m) + q_ * m).round().astype(np.uint8); c = Image.fromarray(f)
        save(duo(c, 62, 205), name, 86)
# page 5: the frontispiece of the Novella, Florence 1820 (Getty copy); the lines only, without the stains of the paper
if want('n05'):
    g = Image.open(f'{SRC}/dl-X/grasso6.jpg').convert('L').crop((350, 640, 3060, 3470)); f = np.asarray(g, float)
    small = g.resize((g.width // 8, g.height // 8), Image.BOX); bg = small.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(7)).resize(g.size, Image.BICUBIC)      # the paper, without the lines
    n = Image.fromarray(np.clip(f / np.maximum(np.asarray(bg, float), 90) * 235, 0, 255).astype(np.uint8)); n = n.resize((n.width * 5 // 4, n.height * 5 // 4), Image.LANCZOS)
    from scipy import ndimage as nd      # dust: anything small that stands alone, away from the drawing, goes
    a = np.asarray(n).astype(float); ink = a < 150; lab, k = nd.label(nd.binary_dilation(ink, iterations=9)); size = nd.sum(ink, lab, range(k + 1)); alone = (size < 1500)[lab] & (lab > 0); from PIL import ImageDraw; kp = Image.new('L', n.size, 0); ImageDraw.Draw(kp).polygon([((x - 350) * 1.25, (y - 640) * 1.25) for x, y in ((1180, 1180), (1225, 960), (1330, 838), (1540, 712), (1690, 685), (2010, 678), (2230, 810), (2380, 1150))], fill=255); cap = np.asarray(kp) > 0      # the dotted line of the cap is not dust
    a[(alone | (lab == 0)) & ~cap] = 255; a = a[:int(a.shape[0] * .968)]
    save(duo(a, 84, 184, WHITE), 'n05-grasso', 86)
# page 6: the right edge of the old print of the execution (Wellcome Collection 1999i, CC BY 4.0)
if want('n06'):
    a = Image.open(f'{SRC}/dl-D/w_1999i.jpg').convert('L'); c = a.crop((5170, 110, 6790, 110 + round(4900 * .9655))); c = c.resize((int(c.width * .78), int(c.height * .78)), Image.LANCZOS); save(duo(c, 48, 206, WHITE), 'n06-column')
# page 9: Gressoney-La-Trinite, photograph by the bookseller F. Casanova in his own guide, 4th edition, Turin (printed 1897 or 1898; the catalogue's 1882 is the date of a law on its back of the title); in the paper's ink
if want('n09'):
    a = Image.open(f'{SRC}/dl-X/gress77.jpg').convert('L').rotate(-90, expand=True).rotate(.3, resample=Image.BICUBIC).crop((822, 268, 3794, 2478)); a = a.resize((1500, round(a.height * 1500 / a.width)), Image.LANCZOS); save(duo(a, 42, 182, CREAM, gamma=.74), 'n09-gressoney', 87)
# page 10: La Domenica del Corriere, 29 June 1902, front page, drawn by Achille Beltrame (Google scan); the picture only, colours as printed
if want('strike') or want('c10'):      # afterwards art/deband.py takes out the last bands: never run one without the other
    a = Image.open(f'{SRC}/dl-X/dc0398.jpg').convert('RGB').crop((172, 3590, 5625, 7935)); 
    from scipy.ndimage import gaussian_filter as gf, median_filter, uniform_filter as uf   # the coloured screen of 1902 and the scanner made bands of colour, 40 to 80 px wide: the colour is smoothed inside each shape and not across its edge; the drawn line is kept
    Y, B, R = [np.asarray(c, float) for c in a.convert('YCbCr').split()]
    def inside(B, R, r, eps):                                   # guided filter: both colours together decide where an edge is
        m = lambda q: uf(q, 2 * r + 1); mb, mr = m(B), m(R); v = m(B * B) - mb * mb + m(R * R) - mr * mr; k = v ** 2 / (v ** 2 + eps ** 2); k, b, c = m(k), m((1 - k) * mb), m((1 - k) * mr); return k * B + b, k * R + c
    B, R = (gf(median_filter(c, 9), 5) for c in (B, R))
    for r, eps in ((38, 420), (38, 260), (26, 160)): B, R = inside(B, R, r, eps)
    B, R = (128 + (c - 128) * 1.14 for c in (B, R))             # what the smoothing took from the strength of the colours
    s = gf(Y, 2.6); e = np.clip((gf(np.abs(Y - gf(Y, 9)), 5) - 16) / 22, 0, 1); dark = np.clip((105 - gf(Y, 1.3)) / 55, 0, 1); k = np.clip(.15 + .5 * e + .6 * dark, 0, 1); Y = k * gf(Y, 1.1) + (1 - k) * s
    a = Image.merge('YCbCr', [Image.fromarray(np.clip(c, 0, 255).round().astype('uint8')) for c in (Y, B, R)]).convert('RGB'); a = a.resize((3000, round(a.height * 3000 / a.width)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 70, 2)); save(a, 'n10-strike', 90)
# page 10: the strike of the errand girls, L'Illustrazione Italiana, 6 July 1902, pp. 8-10 (Internet Archive); photographs "fot. Treves", drawings R. Salvadori; enlarged, the screen of the old print left as it is
if want('n10'):
    def page(n):
        g = Image.open(f'{SRC}/dl-E/ill27/RAV0070589_1902_00027_0{n}.jpg').convert('RGB').split()[1]; f = np.asarray(g, float); bg = np.asarray(g.resize((g.width // 12, g.height // 12), Image.BOX).filter(ImageFilter.MaxFilter(41)).filter(ImageFilter.GaussianBlur(14)).resize(g.size, Image.BICUBIC), float)
        return Image.fromarray(np.clip(f / bg * 240, 0, 255).astype(np.uint8))
    P = {n: page(n) for n in ('08', '09', '10')}
    for name, n, box, k, lo, hi, ga in (('n10-general', '09', (176, 1282, 505, 1748), 3.2, 16, 190, .72),):
        c = P[n].crop(box); c = c.resize((int(c.width * k), int(c.height * k)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2, 60, 2)); save(duo(c, lo, hi, WHITE, gamma=ga), name, 87)
# page 12: seven painted thanks, Wellcome Collection, London, all Public Domain Mark (ubxcptqh, pxyfqj2j, rcu67arc, wwtbhsje, vkuyhr72, r7apu9yc, szgu8wq5); colours kept, the two dark ones made a little lighter
if want('n12'):
    for name, f, box, w, ga in (('n12-latini', 'dl-X/latini_full.jpg', None, 2000, .9), ('n12-oxcart', 'dl-F/oxcart1848.jpg', None, 1000, .92), ('n12-king', 'dl-F/paladino.jpg', None, 1300, 'lift'), ('n12-birth', 'dl-F/childbirth1871.jpg', (48, 50, 2340, 1745), 1050, 1), ('n12-ernesto', 'dl-F/jagovaggi1866.jpg', (0, 20, 2232, 2400), 800, 1), ('n12-cart', 'dl-F/textilecart.jpg', (84, 88, 2322, 1462), 1000, 'lift'), ('n12-lucia', 'dl-F/manconi.jpg', 'lucia', 1000, 1)):
        a = Image.open(f'{SRC}/{f}').convert('RGB'); box = (0, round(a.height * .034), a.width, round(a.height * .034 + a.width / 1.39704)) if box == 'lucia' else box; a = a.crop(box) if box else a; a = a.resize((w, round(a.height * w / a.width)), Image.LANCZOS); save(lift(a) if ga == 'lift' else Image.fromarray((255 * (np.asarray(a, float) / 255) ** ga).round().astype(np.uint8)), name, 88)
