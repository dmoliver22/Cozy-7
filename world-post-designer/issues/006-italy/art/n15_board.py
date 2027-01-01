"""Page 15: the letters of the board of eight picture riddles, as outlines of the paper's own headline face (svg). The squares and the things: art/n15_things.py.
python3 -P art/n15_board.py images ../../fonts/WPPoster-800-latin.woff2"""
import sys, math
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
OUT, FONT = sys.argv[1:3]; TW, TH = 78, 82; W, H = TW * 4, TH * 2
INKH, CREAMH, REDH = '#141211', '#faf4e6', '#B5121B'
def turned(cx, cy, a): ca, sa = math.cos(a), math.sin(a); return lambda x, y: (cx + x * ca - y * sa, cy + x * sa + y * ca)
# ---- the letters
f = TTFont(FONT); gs, cm = f.getGlyphSet(), f.getBestCmap(); bp = BoundsPen(gs); gs[cm[ord('H')]].draw(bp); CAP = bp.bounds[3]; items = []
def word(s, cx, base, cap, color, rot=0., gap=0.):
    k = cap / CAP; adv = [gs[cm[ord(c)]].width * k + gap for c in s]; b0 = BoundsPen(gs); gs[cm[ord(s[0])]].draw(b0); b1 = BoundsPen(gs); gs[cm[ord(s[-1])]].draw(b1); left = b0.bounds[0] * k; right = sum(adv[:-1]) + b1.bounds[2] * k; x = -(left + right) / 2; pen = SVGPathPen(gs, lambda v: f'{v:.2f}'); ca, sa = math.cos(rot), math.sin(rot)
    for c, a in zip(s, adv): gs[cm[ord(c)]].draw(TransformPen(pen, (k * ca, k * sa, k * sa, -k * ca, cx + x * ca, base + x * sa))); x += a
    items.append(f'<path d="{pen.getCommands()}" fill="{color}"/>'); return right - left
word('A', 39, 75, 40, CREAMH); word('VER', 39, 34.6, 21, CREAMH)                                       # 1
ox = TW; items.append(f'<path fill-rule="evenodd" fill="{INKH}" d="M{ox + 5} 41a34 34 0 1 0 68 0a34 34 0 1 0 -68 0ZM{ox + 15.5} 41a23.5 31.6 0 1 0 47 0a23.5 31.6 0 1 0 -47 0Z"/>'); word('TOR', ox + 39, 48.3, 14.6, INKH)   # 2
ox = TW * 2; b = 60; items.append(f'<g transform="translate({ox + 39} 41) scale(.79) translate({-ox - 44} -41)">'); items.append(f'<path fill="{CREAMH}" d="M{ox + 5} {b - 30.5}C{ox + 7} {b - 37} {ox + 10} {b - 38} {ox + 15} {b - 38}H{ox + 32.5}V{b - 31.5}H{ox + 27.4}V{b - 8}C{ox + 27.4} {b - 4.4} {ox + 28.6} {b - 3.4} {ox + 32.6} {b - 5.2}L{ox + 33} {b - 3.6}C{ox + 27} {b + 1.6} {ox + 20.6} {b + .8} {ox + 20.6} {b - 7}V{b - 31.5}H{ox + 16.6}C{ox + 16.6} {b - 18} {ox + 16} {b - 7} {ox + 13.4} {b - .2}H{ox + 7.2}C{ox + 11.6} {b - 9} {ox + 13.2} {b - 19} {ox + 13.4} {b - 31.5}C{ox + 9.6} {b - 31.5} {ox + 7.6} {b - 31.2} {ox + 6.2} {b - 29.8}Z"/>'); word('S', ox + 47, b, 38, CREAMH); word('A', ox + 72, b, 38, CREAMH); items.append('</g>')   # 3
word('I', TW * 3 + 64, 64, 45, INKH)                                                                       # 4
word('RTA', 39, TH + 75, 22, INKH)                                       # 5
t = turned(TW + 41, TH + 25, -.13); q = t(3.2, 7.4); word('SALE', q[0], q[1], 14.8, REDH, -.13); word('RNO', TW + 39, TH + 75, 22, CREAMH)   # 6
word('LO', TW * 2 + 59, TH + 31, 20, INKH); word('E', TW * 2 + 59, TH + 75, 27, INKH)                       # 7
word('P', TW * 3 + 17, TH + 41.6, 30, CREAMH); word('T', TW * 3 + 17, TH + 75, 33, CREAMH); word('ORMO', TW * 3 + 53, TH + 50, 12, CREAMH)   # 8
open(f'{OUT}/n15-letters.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{"".join(items)}</svg>')
