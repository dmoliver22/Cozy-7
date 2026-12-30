"""Issue 008 · page 6: how the Sanskrit word for "empty" became both "zero" and "cipher". From Skeat, Etymological Dictionary
(CIPHER: "Arab. sifr ... lit. 'an empty thing' ... (A translation of Skt. śūnyam ...) Cipher is a doublet of zero"; ZERO: "the old
Latin treatises on arithmetic wrote zephyrum for Arab. sifr, which became, in Italian, zefiro, and (by contraction) zero"), with
Leonardo of Pisa's "zephirum" (Liber abbaci, 1202) and Smith & Karpinski (1911) pp. 55–59. Usage: p06_word.py out.svg."""
import sys
from common import *

W, H, o = start('101.33x78')
o[2] = ''
def word(x, y, lang, w, gloss=None):
    text(o, x, y - 5.6, lang, 2.7, 'middle', fam='Oswald', weight=600, fill=SOFT, ls=0.4)
    text(o, x, y, w, 6.2, 'middle', italic=True)
    if gloss: text(o, x + 10.5, y - 0.2, gloss, 3.2, 'start', fill=SOFT)
def down(x, y0, y1):
    o.append(f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1 - 1.4}" stroke="{PALE}" stroke-width="0.5"/><polygon points="{x - 1.1},{y1 - 1.9} {x + 1.1},{y1 - 1.9} {x},{y1}" fill="{PALE}"/>')
M, A, B = W / 2, 24.0, W - 24.0
text(o, 0.3, 4.0, 'ONE WORD FOR “EMPTY”, BORROWED TWICE', 3.4, 'start', fam='Oswald', weight=700, fill=RED, ls=0.4)
word(M, 17.0, 'SANSKRIT', 'śūnya', '“empty”'); down(M, 19.6, 23.8)
word(M, 33.0, 'ARABIC', 'sifr', '“empty”')
o.append(f'<path d="M{A},38.6 L{A},36.6 L{B},36.6 L{B},38.6" fill="none" stroke="{PALE}" stroke-width="0.5"/>')
for x in (A, B): down(x, 36.6, 41.0)
word(A, 50.0, 'LATIN, 1202', 'zephirum'); word(B, 50.0, 'SPANISH', 'cifra')
for x in (A, B): down(x, 52.4, 55.6)
word(A, 64.4, 'ITALIAN', 'zefiro'); word(B, 64.4, 'OLD FRENCH', 'cifre')
text(o, A, 73.6, 'zero', 7.0, 'middle', fam='Oswald', weight=700, fill=RED); text(o, B, 73.6, 'cipher', 7.0, 'middle', fam='Oswald', weight=700, fill=RED)
text(o, 0.3, H - 0.5, 'After Skeat’s Etymological Dictionary. Drawing: The World Post', 2.5, 'start', fill=SOFT)
finish(o, sys.argv[1], 'p06_word')
