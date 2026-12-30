"""Page 2: the false name, struck out, and the boy's own, 王樹汶. python3 -P art/n02_names.py images/n02-names.svg"""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0] or '.')
from brush import glyph
INK, RED = '#141211', '#B5121B'; W, H = 312, 130
from fontTools.svgLib.path import parse_path
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
def wen():
    """The brush font has no 汶, so it is put together from its own parts: the water of 汝 (its last three strokes) and 文, narrowed."""
    out, bb = SVGPathPen(None, ntos=lambda v: ('%.1f' % v).rstrip('0').rstrip('.')), BoundsPen(None)
    water = ''.join('M' + c for c in glyph('汝')[0].split('M')[1:][2:]); body = glyph('文')[0]
    for d, T in ((water, (1, 0, 0, 1.04, 6, -4)), (body, (.80, 0, 0, 1.0, 262, 6))):
        for pen in (out, bb): parse_path(d, TransformPen(pen, T))
    return out.getCommands(), bb.bounds
def row(t, x, y, h, w, fill):                                   # characters set by their ink: h high, w wide in all
    g = [wen() if c == '汶' else glyph(c) for c in t]; s = min(h / max(b[3] - b[1] for _, b in g), (w - 4 * (len(g) - 1)) / sum(b[2] - b[0] for _, b in g)); o = ''
    top = min(b[1] for _, b in g); gap = (w - s * sum(b[2] - b[0] for _, b in g)) / (len(g) - 1)
    for d, b in g:
        o += f'<path transform="translate({x - b[0] * s:.2f} {y + (h - (b[3] - b[1]) * s) / 2 - b[1] * s:.2f}) scale({s:.5f})" fill="{fill}" d="{d}"/>'; x += (b[2] - b[0]) * s + gap
    return o
body = row('胡體安', 0, 0, 25, 72, INK)
body += f'<path transform="scale(.735)" d="M1 21.7C22 17.8 44 19.8 62 16.4C76 13.8 88 14.6 101 11.6C102.4 11.5 102.6 13.4 101.2 13.9C88 17.6 77 17.2 63 20.2C44 24 22 22.6 2 25.8C.2 26 -.4 22 1 21.7Z" fill="{RED}"/>'
body += row('王樹汶', .5, 30, 99.5, 311, INK)
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{body}</svg>')
