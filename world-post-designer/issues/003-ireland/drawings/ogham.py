"""The ogham alphabet: four groups of five letters on a stemline, read from the bottom up, with the commonest word on the stones.
Default 101.33 x 103 mm; env SIZE=WxH.  python3 -I ogham.py out.svg"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
W, H, o = start('101.33x103')
t = lambda *a, **k: text(o, *a, **k)
groups = [('AICME BEITHE', 'strokes to the right', 'right', [('B', 'beithe'), ('L', 'luis'), ('F', 'fern'), ('S', 'sail'), ('N', 'nin')]),
          ('AICME HÚATHA', 'strokes to the left', 'left', [('H', 'úath'), ('D', 'dair'), ('T', 'tinne'), ('C', 'coll'), ('Q', 'cert')]),
          ('AICME MUINE', 'slanting across', 'across', [('M', 'muin'), ('G', 'gort'), ('NG', 'gétal'), ('Z', 'straif'), ('R', 'ruis')]),
          ('AICME AILME', 'notches across', 'notch', [('A', 'ailm'), ('O', 'onn'), ('U', 'úr'), ('E', 'edad'), ('I', 'idad')])]
stems = [15.0, 39.0, 61.0, 85.0]
TOP, BOT = 21.0, 76.0
LEN, GAP = 5.0, 1.35
def glyph(x, yc, kind, n, horizontal=False):
    """n strokes of one kind centred on (x, yc) of a vertical stem; horizontal=True rotates the whole thing for a manuscript line."""
    start_off = -(n - 1) * GAP / 2
    for k in range(n):
        off = start_off + k * GAP
        if kind == 'right':   seg = (0, off, LEN, off)
        elif kind == 'left':  seg = (-LEN, off, 0, off)
        elif kind == 'across': seg = (-LEN * 0.85, off + 1.4, LEN * 0.85, off - 1.4)
        else:                 seg = (-1.3, off, 1.3, off)
        x1, y1, x2, y2 = seg
        if horizontal:        # rotate 90 degrees clockwise: stem left-to-right, the b-side below the line
            x1, y1, x2, y2 = -y1, -x1, -y2, -x2
            x1, x2 = -x1, -x2; y1, y2 = -y1, -y2
        o.append(f'<line x1="{x+x1:.2f}" y1="{yc+y1:.2f}" x2="{x+x2:.2f}" y2="{yc+y2:.2f}" stroke="{INK}" stroke-width="0.55"/>')
for (head, sub, kind, letters), sx in zip(groups, stems):
    t(sx, 12.6, head, 2.1, 'middle', 'Oswald', 500, RED, ls=0.5)
    t(sx, 15.4, sub, 1.9, 'middle', italic=True, fill=SOFT)
    o.append(f'<line x1="{sx}" y1="{TOP-2}" x2="{sx}" y2="{BOT+1}" stroke="{INK}" stroke-width="0.7"/>')
    for i, (val, name) in enumerate(letters):
        yc = BOT - 4.2 - i * 11.6
        glyph(sx, yc, kind, i + 1)
        lx = sx + (LEN + 1.8 if kind == 'right' else 2.0 if kind == 'left' else LEN * 0.85 + 1.6 if kind == 'across' else 3.2)
        t(lx, yc + 0.9, val, 2.7, 'start', 'Oswald', 500, INK)
        t(lx + (3.0 if len(val) == 1 else 4.6), yc + 0.9, name, 2.0, 'start', italic=True, fill=SOFT)
# reading direction
o.append(f'<path d="M6.5,{BOT-2:.2f} V{TOP+2:.2f} M5.2,{TOP+3.6:.2f} L6.5,{TOP+2:.2f} L7.8,{TOP+3.6:.2f}" fill="none" stroke="{RED}" stroke-width="0.4"/>')
t(5.4, (TOP + BOT) / 2 + 2, 'READ FROM THE BOTTOM UP', 1.9, 'middle', 'Oswald', 500, RED, ls=0.5, rotate=-90)
# the commonest word, on a manuscript line
Y2 = 91.0
t(10.0, 83.0, 'MAQI, “SON OF”: THE COMMONEST WORD ON THE STONES', 2.1, 'start', 'Oswald', 500, INK, ls=0.5)
o.append(f'<line x1="10" y1="{Y2}" x2="57" y2="{Y2}" stroke="{INK}" stroke-width="0.7"/>')
word = [('across', 1, 'M'), ('notch', 1, 'A'), ('left', 5, 'Q'), ('notch', 5, 'I')]
x = 15.0
for kind, n, val in word:
    glyph(x, Y2, kind, n, horizontal=True)
    t(x, Y2 + 7.6, val, 2.4, 'middle', 'Oswald', 500, RED)
    x += 11.0
for i, line in enumerate(['On a stone the line is the pillar’s edge', 'and the reader walks round it; the', 'manuscripts laid it flat, as here.']):
    t(W - 4, 87.6 + 2.7 * i, line, 1.9, 'end', italic=True, fill=SOFT)
t(W - 4, H - 2.4, 'After McManus, A Guide to Ogam (1991). Letter values as the medieval tracts give them; the names in their Old Irish forms.', 1.65, 'end', italic=True, fill=PALE)
finish(o, sys.argv[1], 'ogham')
