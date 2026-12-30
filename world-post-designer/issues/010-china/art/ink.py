"""Live words inside a drawing, in the paper's own faces, with their kerning: the faces are carried in the SVG. css(...) for the <style>, width(t, size, face) for the measure, line(...) for a straight line of words at an angle."""
import base64, math, os
from fontTools.ttLib import TTFont
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../fonts')
FACE = {'read': ('WPRead-400', 400, 'normal'), 'readb': ('WPRead-600', 600, 'normal'), 'readi': ('WPRead-400i', 400, 'italic'), 'poster': ('WPPoster-700', 700, 'normal'), 'label': ('WPLabel-400', 400, 'normal'), 'deck': ('WPDeck-400', 400, 'normal')}
_c = {}
def _f(k):
    if k not in _c: f = TTFont(f'{D}/{FACE[k][0]}-latin.woff2'); _c[k] = (f['hmtx'], f.getBestCmap(), f['head'].unitsPerEm)
    return _c[k]
def width(t, size, k='read'): h, c, u = _f(k); return sum(h[c.get(ord(x), c[32])][0] for x in t) * size / u
def css(*ks): return '<style>' + ''.join(f'@font-face{{font-family:"{k}";src:url(data:font/woff2;base64,{base64.b64encode(open(f"{D}/{FACE[k][0]}-latin.woff2", "rb").read()).decode()})}}' for k in ks) + 'text{font-kerning:normal}</style>'
esc = lambda t: t.replace('&', '&amp;').replace('<', '&lt;')
def line(t, x, y, size, k='read', fill='#141211', deg=0, anchor='start', extra=''): return f'<text transform="translate({x:.2f} {y:.2f}) rotate({deg:.3f})" font-family="{k}" font-size="{size:.3f}" fill="{fill}" text-anchor="{anchor}" {extra}>{esc(t)}</text>'
