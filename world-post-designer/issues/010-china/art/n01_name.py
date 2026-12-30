"""The front: the name Hu Ti'an, 胡體安, in the brush. python3 -P n01_name.py out.svg"""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0] or '.')
from brush import glyph
INK = '#141211'; W, H, GAP = 132, 366, 8
g = [glyph(c) for c in '胡體安']
s = min((W - 1) / max(b[2] - b[0] for _, b in g), (H - 2 * GAP) / sum(b[3] - b[1] for _, b in g))
body = ''; y = 0; gap = (H - s * sum(b[3] - b[1] for _, b in g)) / 2
for d, (x0, y0, x1, y1) in g:
    x = (W - (x1 - x0) * s) / 2
    body += f'<path transform="translate({x - x0 * s:.2f} {y - y0 * s:.2f}) scale({s:.5f})" fill="{INK}" d="{d}"/>'; y += (y1 - y0) * s + gap
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{body}</svg>'); print('scale', round(s, 4), 'gap', round(gap, 1))
