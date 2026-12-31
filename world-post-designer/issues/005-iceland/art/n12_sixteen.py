"""Page 12: the figure 16 three times, from the outlines of the paper's own headline letter (WP Poster 800, SIL OFL). 156 x 352 mm.
python3 -P art/n12_sixteen.py ../../fonts/WPPoster-800-latin.woff2 images"""
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
F, OUT = sys.argv[1:3]; f = TTFont(F); gs, cm = f.getGlyphSet(), f.getBestCmap(); one, six = cm[ord('1')], cm[ord('6')]
b1, b6 = BoundsPen(gs), BoundsPen(gs); gs[one].draw(b1); gs[six].draw(b6); (x0, y0, x1, y1), (u0, v0, u1, v1) = b1.bounds, b6.bounds
H, STEP = 110.0, 121.0; k = H / (v1 - v0); gap = 4.6; o = []; W = (x1 - x0 + u1 - u0) * k + gap; print(round(W, 1), 'mm wide, scale', round(k, 4))
for i in range(3):
    top = i * STEP
    for g, dx in ((one, -x0 * k), (six, (x1 - x0) * k + gap - u0 * k)):
        p = SVGPathPen(gs, ntos=lambda v: '%.2f' % v); gs[g].draw(TransformPen(p, (k, 0, 0, -k, dx, top + v1 * k))); o.append(f'<path d="{p.getCommands()}" fill="#ffffff"/>')
T = 2 * STEP + H; open(f'{OUT}/n12-sixteen.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.2f} {T:.2f}">{"".join(o)}</svg>'); print(T, W / T)
