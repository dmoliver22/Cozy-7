"""Page 14: the name of dish no. 606 in Bengali letters, যেমন তেমন (jemon temon, "any old how"), as outlines. Font: Tiro Bangla, Tiro Typeworks, SIL Open Font License 1.1.
Usage: python3 -P art/n14_name.py <tiro-bangla-bengali-400-normal.woff2> <out folder>"""
import sys, io, uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
f = TTFont(sys.argv[1]); f.flavor = None; b = io.BytesIO(); f.save(b); font = hb.Font(hb.Face(b.getvalue())); gs = f.getGlyphSet(); order = f.getGlyphOrder()
buf = hb.Buffer(); buf.add_str('\u09af\u09c7\u09ae\u09a8 \u09a4\u09c7\u09ae\u09a8'); buf.guess_segment_properties(); hb.shape(font, buf); x = 0; P = []; bb = BoundsPen(gs)
for i, p in zip(buf.glyph_infos, buf.glyph_positions):
    n = order[i.codepoint]; t = (1, 0, 0, -1, x + p.x_offset, -p.y_offset); print(n, end=' '); q = SVGPathPen(gs); gs[n].draw(TransformPen(q, t)); gs[n].draw(TransformPen(bb, t)); P.append(q.getCommands()); x += p.x_advance
a, c, d, e = bb.bounds; print(bb.bounds)
open(sys.argv[2] + '/n14-name.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {d-a:.0f} {e-c:.0f}" width="{(d-a)/20:.1f}" height="{(e-c)/20:.1f}"><g transform="translate({-a:.0f} {-c:.0f})">' + ''.join(f'<path d="{v}" fill="#141211"/>' for v in P if v) + '</g></svg>')
