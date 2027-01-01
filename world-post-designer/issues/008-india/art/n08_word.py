"""The word adhiyau ("let him study") and the dot that turns it into amdhiyau ("let him be blinded"), as outlines. Font: Rozha One, Indian Type Foundry, SIL Open Font License 1.1.
Usage: python3 -P art/n08_word.py <rozha-one-devanagari.woff2> <out.json>"""
import sys, json, uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import io
f = TTFont(sys.argv[1]); f.flavor = None; b = io.BytesIO(); f.save(b); face = hb.Face(b.getvalue()); font = hb.Font(face); gs = f.getGlyphSet(); order = f.getGlyphOrder()
def shape(t):
    buf = hb.Buffer(); buf.add_str(t); buf.guess_segment_properties(); hb.shape(font, buf); x = 0; out = []
    for i, p in zip(buf.glyph_infos, buf.glyph_positions): out.append((order[i.codepoint], x + p.x_offset, p.y_offset, i.cluster)); x += p.x_advance
    return out
w = '\u0905\u0902\u0927\u0940\u092f\u0909'; G = shape(w); print(G, [g[0] for g in shape('\u0905\u0927\u0940\u092f\u0909')])
word, dot, bb = [], [], BoundsPen(gs)
for n, x, y, c in G:
    p = SVGPathPen(gs); gs[n].draw(TransformPen(p, (1, 0, 0, -1, x, -y))); gs[n].draw(TransformPen(bb, (1, 0, 0, -1, x, -y)))
    (dot if 'nusvara' in n.lower() or n in ('uni0902',) else word).append(p.getCommands())
json.dump({'word': word, 'dot': dot, 'box': bb.bounds}, open(sys.argv[2], 'w')); print(len(word), len(dot), bb.bounds)
