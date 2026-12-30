"""Page 15: the board for Pong hau k'i (Culin, Korean Games, 1895, fig. 104: a square, both diagonals, one side missing), and the boy with the dog from p. 58 of Headland's
Chinese Mother Goose Rhymes (1900), turned from brown to the paper's own ink and printed upside down, because it is the answer to a riddle. python3 -I art/n15_small.py <mg62.jpg> <images dir>"""
import sys, numpy as np
from PIL import Image, ImageFilter
src, out = sys.argv[1:3]; INK, CREAM, RED = (20, 18, 17), (250, 244, 230), (181, 18, 27)
im = Image.open(src).convert('RGB').crop((291, 2072, 881, 2850)); g = np.asarray(im, float)[..., 2]          # the blue channel: brown ink is darkest there
g = np.asarray(Image.fromarray(g.astype('uint8')).filter(ImageFilter.GaussianBlur(1.5)), float); lo, hi = np.percentile(g, (1, 97)); t = np.clip((g - lo) / (hi - lo), 0, 1); t = t ** 1.06
rgb = np.array(INK) + (np.array(CREAM) - INK) * t[..., None]; Image.fromarray(rgb.astype('uint8')).rotate(180).save(out + '/n15-dog.jpg', quality=93, dpi=(300, 300)); print(im.size)
S = 100; a, b = 15, 85; hx = lambda c: '#%02x%02x%02x' % c; c = 50; P = {'tl': (a, a), 'tr': (b, a), 'bl': (a, b), 'br': (b, b), 'm': (c, c)}
L = [('tl', 'tr'), ('tl', 'bl'), ('tr', 'br'), ('tl', 'br'), ('tr', 'bl')]
o = [f'<path d="M{P[p][0]} {P[p][1]}L{P[q][0]} {P[q][1]}" stroke="{hx(INK)}" stroke-width="2.6" stroke-linecap="round"/>' for p, q in L]
for k, (x, y) in P.items():
    f = {'t': RED, 'b': INK, 'm': CREAM}[k[0]]; o.append(f'<circle cx="{x}" cy="{y}" r="13.6" fill="{hx(CREAM)}"/><circle cx="{x}" cy="{y}" r="12.4" fill="{hx(f)}" stroke="{hx(INK)}" stroke-width="{2.6 if k == "m" else .9}"/>')
    if k != 'm': o.append(f'<circle cx="{x}" cy="{y}" r="10.6" fill="none" stroke="{hx(CREAM)}" stroke-width=".7"/>')
open(out + '/n15-board.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="1.2 1.2 97.6 97.6" width="{S}mm" height="{S}mm" fill="none">{"".join(o)}</svg>')
