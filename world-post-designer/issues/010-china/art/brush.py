"""Chinese characters as outlines, from two open fonts (SIL OFL 1.1): Yuji Boku (Kinuta Font Factory) and, for what it lacks, LXGW WenKai TC.
import: glyphs('胡體安') -> [(path, x0, y0, x1, y1)] in a 1000-unit em, y down, baseline at 880."""
import os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
D = os.environ.get('CN_FONTS', '/tmp/claude-0/s/504754327388/scratchpad/issue010/fonts')
F = {'boku': D + '/expo-google-fonts-yuji-boku-0.4.2/package/400Regular/YujiBoku_400Regular.ttf',
     'wen': D + '/expo-google-fonts-lxgw-wenkai-tc-0.4.3/package/700Bold/LXGWWenKaiTC_700Bold.ttf',
     'wen4': D + '/expo-google-fonts-lxgw-wenkai-tc-0.4.3/package/400Regular/LXGWWenKaiTC_400Regular.ttf',
     'song': D + '/expo-google-fonts-noto-serif-tc-0.4.5/package/900Black/NotoSerifTC_900Black.ttf'}
_c = {}
def font(k):
    if k not in _c:
        f = TTFont(F[k]); _c[k] = (f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm)
    return _c[k]
def glyph(ch, face='boku'):
    for k in (face, 'wen'):
        gs, cm, u = font(k)
        if ord(ch) in cm: break
    s = 1000 / u; g = gs[cm[ord(ch)]]; T = (s, 0, 0, -s, 0, 880)
    p = SVGPathPen(gs, ntos=lambda v: ('%.1f' % v).rstrip('0').rstrip('.')); g.draw(TransformPen(p, T))
    b = BoundsPen(gs); g.draw(TransformPen(b, T))
    return p.getCommands(), b.bounds or (0, 0, 0, 0)
def put(ch, x, y, size, fill, face='boku'):
    """one character in a square of `size` whose top left corner is x, y"""
    d, _ = glyph(ch, face); s = size / 1000
    return f'<path transform="translate({x:.2f} {y:.2f}) scale({s:.5f})" fill="{fill}" d="{d}"/>'
def column(t, x, y, size, fill, face='boku', step=1.0):
    return ''.join(put(c, x, y + i * size * step, size, fill, face) for i, c in enumerate(t))
