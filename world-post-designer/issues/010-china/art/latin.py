"""Words as outlines, in the paper's own faces (../../../fonts, SIL OFL), for drawings that are placed as pictures. word('26', x, y, size, fill, anchor='middle', face='WPPoster-700')"""
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../fonts'); _c = {}
def font(face):
    if face not in _c:
        L = []
        for part in ('latin', 'latin-ext'):
            p = f'{D}/{face}-{part}.woff2'
            if os.path.exists(p): f = TTFont(p); L.append((f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm))
        _c[face] = L
    return _c[face]
def word(t, x, y, size, fill, anchor='middle', face='WPPoster-700', track=0, extra=''):
    out = []; w = 0
    for ch in t:
        gs, cm, u = next((F for F in font(face) if ord(ch) in F[1]), font(face)[0]); g = gs[cm[ord(ch)]]; s = size / u
        p = SVGPathPen(gs, ntos=lambda v: ('%.3f' % v).rstrip('0').rstrip('.')); g.draw(TransformPen(p, (s, 0, 0, -s, w, 0))); out.append(p.getCommands()); w += g.width * s + track
    w -= track; dx = {'start': 0, 'middle': -w / 2, 'end': -w}[anchor]
    return f'<path transform="translate({x+dx:.2f} {y:.2f})" fill="{fill}" {extra} d="{"".join(out)}"/>'
