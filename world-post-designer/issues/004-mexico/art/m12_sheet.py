"""Page 12: sheet V of the Huexotzinco Codex (Library of Congress, public domain), colours untouched, and the red lines laid over it.
python3 -P art/m12_sheet.py <codex_full.jpg> images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from engrave import RED, WHITE
SRC, OUT = sys.argv[1], sys.argv[2]
im = Image.open(SRC).convert('RGB'); W, H = im.size; k = W / 1500
im.resize((3685, round(3685 * H / W)), Image.LANCZOS).save(OUT + '/m12-sheet.jpg', quality=90, dpi=(300, 300)); print(W, H, 312 * H / W)
rnd = random.Random(4); s = 312 / 1500
def loop(P, r=16):                                                       # a pen line drawn round things, corners rounded, a little uneven
    o = []; n = len(P)
    for i in range(n):
        a, b, c = P[i - 1], P[i], P[(i + 1) % n]; u = math.dist(a, b); v = math.dist(b, c); q = min(r, u / 2, v / 2)
        p1 = (b[0] + (a[0] - b[0]) * q / u, b[1] + (a[1] - b[1]) * q / u); p2 = (b[0] + (c[0] - b[0]) * q / v, b[1] + (c[1] - b[1]) * q / v)
        o.append(('M' if not o else 'L') + '%.2f %.2f' % (p1[0] * s, p1[1] * s) + 'Q%.2f %.2f %.2f %.2f' % (b[0] * s, b[1] * s, p2[0] * s, p2[1] * s))
    return ''.join(o) + 'Z'
people = [(706, 712), (1100, 722), (1458, 732), (1462, 900), (1486, 910), (1488, 1080), (1484, 1138), (1200, 1140), (395, 1156), (366, 1060), (372, 942), (560, 936), (700, 905)]
price = [(672, 52), (1236, 42), (1238, 276), (1010, 280), (786, 272), (784, 350), (672, 350)]
h = 312 * H / W; st = f'fill="none" stroke="{RED}" stroke-width="1.15" stroke-linejoin="round" stroke-linecap="round"'
o = [f'<path d="{loop(people)}" {st}/>', f'<path d="{loop(price)}" {st}/>', f'<path d="M{1200*s:.2f} {724*s:.2f}C{1203*s:.2f} {600*s:.2f} {1196*s:.2f} {430*s:.2f} {1201*s:.2f} {282*s:.2f}" {st}/>']
o.append(f'<path d="M{728*s:.2f} {351*s:.2f}C{726*s:.2f} {372*s:.2f} {738*s:.2f} {384*s:.2f} {772*s:.2f} {386*s:.2f}" {st}/><path d="M{756*s:.2f} {373*s:.2f}L{774*s:.2f} {386*s:.2f}L{757*s:.2f} {400*s:.2f}" {st}/>')
for x, y in ((366, 1000), (672, 200), (779, 640)): o.append(f'<circle cx="{x*s:.2f}" cy="{y*s:.2f}" r="5.2" fill="{RED}"/>')
open(OUT + '/m12-lines.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 312 {h:.2f}">{"".join(o)}</svg>')
