"""Issue 008 · page 6: how the Sanskrit word for "empty" became both "zero" and "cipher". From Skeat, Etymological Dictionary
(CIPHER: "Arab. sifr ... lit. 'an empty thing' ... (A translation of Skt. śūnyam ...) Cipher is a doublet of zero"; ZERO: "the old
Latin treatises on arithmetic wrote zephyrum for Arab. sifr, which became, in Italian, zefiro, and (by contraction) zero"), with
Leonardo of Pisa's "zephirum" (Liber abbaci, 1202) and Smith & Karpinski (1911) pp. 55–59. Usage: p06_word.py out.svg."""
import sys
from common import *

W, H, o = start('101.33x46')
o[2] = ''


def word(x, y, lang, w, gloss=None, col=INK):
    text(o, x, y - 5.2, lang, 2.4, 'middle', fam='Oswald', weight=600, fill=SOFT, ls=0.35)
    text(o, x, y, w, 4.5, 'middle', italic=True, fill=col)
    if gloss:
        text(o, x, y + 3.8, gloss, 2.4, 'middle', fill=SOFT)


def arrow(x0, y0, x1, y1):
    o.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{PALE}" stroke-width="0.4"/>')
    import math
    a = math.atan2(y1 - y0, x1 - x0)
    for d in (2.6, -2.6):
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x1 - 1.6 * math.cos(a + d / 6):.2f}" y2="{y1 - 1.6 * math.sin(a + d / 6):.2f}" stroke="{PALE}" stroke-width="0.4"/>')


text(o, 0.3, 3.6, 'ONE WORD FOR “EMPTY”, BORROWED TWICE', 2.9, 'start', fam='Oswald', weight=700, fill=RED, ls=0.4)
Y1, Y2 = 17.0, 37.0
word(9.0, Y1, 'SANSKRIT', 'śūnya', '“empty”')
arrow(17.5, Y1 - 1.5, 23.5, Y1 - 1.5)
word(29.0, Y1, 'ARABIC', 'ṣifr', '“empty”')
arrow(34.5, Y1 - 1.5, 41.0, Y1 - 1.5)
word(52.0, Y1, 'LATIN, 1202', 'zephirum')
arrow(63.3, Y1 - 1.5, 67.6, Y1 - 1.5)
word(74.5, Y1, 'ITALIAN', 'zefiro')
arrow(82.0, Y1 - 1.5, 87.0, Y1 - 1.5)
text(o, 94.3, Y1, 'zero', 5.0, 'middle', fam='Oswald', weight=700, fill=RED)
# the second road
o.append(f'<path d="M29,{Y1 + 5.5} L29,{Y2 - 1.5} L37.5,{Y2 - 1.5}" fill="none" stroke="{PALE}" stroke-width="0.4"/>')
arrow(36.5, Y2 - 1.5, 38.5, Y2 - 1.5)
word(46, Y2, 'SPANISH', 'cifra')
arrow(53.5, Y2 - 1.5, 58.5, Y2 - 1.5)
word(66, Y2, 'OLD FRENCH', 'cifre')
arrow(73.5, Y2 - 1.5, 79.5, Y2 - 1.5)
text(o, 90.5, Y2, 'cipher', 5.0, 'middle', fam='Oswald', weight=700, fill=RED)
text(o, 0.3, 44.6, 'After Skeat’s Etymological Dictionary: “Cipher is a doublet of zero.” Drawing: The World Post', 2.2, 'start', fill=SOFT)
finish(o, sys.argv[1], 'p06_word')
