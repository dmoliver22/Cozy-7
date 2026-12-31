"""Pages 1 and 2: the photograph with the president cut out, and the president alone, printed exactly behind the hole and turned round, so that he is the right way about when page 1 is held up to the light.
Source: Muhammad Naguib, Kuntu ra'isan li-Misr (1984), p. 397, picture 3, "President Naguib during his tour of the port of Alexandria", 1952-54, photographer unknown; public domain in Egypt (photograph older than 25 years at the law of 1954/2002).
The scan is a dither of black specks: it is blurred back to grey and screened again with larger round dots.   python3 -P art/n01_hole.py art/src/naguib-p397.jpg images"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
src, out = sys.argv[1:3]
OX, OY, X0, Y0, X1, Y1 = 280, 1330, 20, 60, 1560, 1124                 # the window in the scan; then the crop inside it
W_MM = 312.0; H_MM = W_MM * (Y1 - Y0) / (X1 - X0); DPI = 300; S = DPI / 25.4; PITCH = .92                    # size on the page
im = Image.open(src).convert('L').crop((OX, OY, OX + 1680, OY + 1230)).filter(ImageFilter.GaussianBlur(3.1))
MAN = [(556,204),(566,183),(592,169),(630,160),(668,158),(704,165),(742,182),(780,210),(808,243),(827,278),(833,306),(821,327),(800,338),(787,343),(776,358),(777,384),(772,410),(759,434),(742,446),(737,468),(762,488),(800,503),(836,533),(866,574),(884,622),(894,680),(904,738),(920,790),(944,840),(964,886),(979,932),(990,982),(999,1014),(1004,1052),(1000,1104),(930,1092),(860,1078),(800,1064),(742,1048),(735,1000),(719,960),(709,915),(640,895),(560,880),(500,872),(456,862),(440,810),(425,760),(412,715),(407,682),(378,678),(310,675),(250,684),(214,684),(180,670),(150,645),(128,615),(118,580),(125,554),(145,529),(180,497),(203,468),(240,449),(290,431),(340,407),(380,387),(408,364),(428,335),(445,310),(470,289),(500,264),(530,245),(548,240)]
GAP = [(570,394),(577,420),(582,460),(545,470),(500,466),(462,475),(430,491),(392,509),(362,520),(386,490),(412,462),(446,442),(490,435),(530,424),(554,410)]
def smooth(P, n=8):
    P = np.array(P, float); r = []
    for i in range(len(P)):
        a, b, c, d = P[i-1], P[i], P[(i+1) % len(P)], P[(i+2) % len(P)]
        for t in np.linspace(0, 1, n, endpoint=False): r.append(.5 * (2*b + (c-a)*t + (2*a-5*b+4*c-d)*t*t + (3*b-a-3*c+d)*t**3))
    return [tuple(v) for v in r]
w, h = round(W_MM * S), round(H_MM * S); k = w / (X1 - X0)
m = Image.new('L', (w * 2, h * 2), 0); dr = ImageDraw.Draw(m); q = lambda P: [((x - X0) * k * 2, (y - Y0) * k * 2) for x, y in smooth(P)]
dr.polygon(q(MAN), fill=255); dr.polygon(q(GAP), fill=0); mask = np.asarray(m.resize((w, h), Image.LANCZOS), 'float32') / 255
g = np.asarray(im.crop((X0, Y0, X1, Y1)).resize((w, h), Image.BICUBIC), 'float32')
def tone(g, lo, hi, gamma): return ((g - lo) / (hi - lo)).clip(0, 1) ** gamma
def screen(v, ang=45):                                               # v: lightness 0..1 -> cover of ink 0..1, round dots
    y, x = np.mgrid[0:h, 0:w].astype('float32'); p = PITCH * S; a = np.radians(ang); u, z = (x*np.cos(a) + y*np.sin(a)) / p * 2*np.pi, (-x*np.sin(a) + y*np.cos(a)) / p * 2*np.pi
    t = (np.cos(u) + np.cos(z)) / 4 + .5; rank = np.argsort(np.argsort(np.linspace(0, 1, 9)))        # spot function 0..1
    s = np.sort(t[: int(p * 20), : int(p * 20)].ravel()); cdf = np.interp(t, s, np.linspace(0, 1, s.size))
    return ((cdf - v) * p * .9 + .5).clip(0, 1)
lo, hi = np.percentile(g, 1.5), np.percentile(g, 98.5)
ink = np.array((20, 18, 17), 'float32')
c = screen(tone(g, lo, hi, .82)) * (1 - mask)
rgb = np.empty((h, w, 3), 'float32'); rgb[:] = ink; white = mask[..., None]; rgb = rgb * (1 - white) + 255 * white; al = np.maximum(c, mask)
Image.fromarray(np.dstack([rgb, al * 255]).clip(0, 255).astype('uint8'), 'RGBA').save(out + '/n01-cut.png', dpi=(DPI, DPI))
# trapping: the man is 1.4 mm fuller than the hole all round, so that a small shift between the two sides of the sheet shows no white rim; the rim carries on his own tones
from scipy import ndimage as nd
gm = g[mask > .9]; far, (iy, ix) = nd.distance_transform_edt(mask < .5, return_indices=True); g = g[iy, ix]; mask = np.clip(1.4 * S - far + .5, 0, 1); mask = np.maximum(mask, nd.gaussian_filter(mask, 6) > .5).astype('float32')
c2 = screen(tone(g, np.percentile(gm, .6), np.percentile(gm, 96), .8)) * mask                                           # his own tones, a little fuller
edge = mask - np.asarray(Image.fromarray((mask * 255).astype('uint8')).filter(ImageFilter.MinFilter(5)), 'float32') / 255; c2 = np.maximum(c2, edge.clip(0, 1) * .95)
man = np.dstack([np.broadcast_to(ink, (h, w, 3)), c2 * 255]).clip(0, 255).astype('uint8')[:, ::-1]
Image.fromarray(man, 'RGBA').save(out + '/n02-man.png', dpi=(DPI, DPI)); Image.fromarray((mask * 255).astype('uint8')).save('/tmp/claude-0/s/504754327388/scratchpad/egypt/mask.png')
print('size on the page', W_MM, round(H_MM, 1), (w, h))
