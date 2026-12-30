"""Issue 009 page 11: seven folders standing one behind the other, their tabs stepping across the page, each tab with the date of
the document in it. The words are set over the drawing by pages/p11.mjs; the heights H7 are shared with it by hand.
A drawing of folders, not a facsimile of any document. Usage: p11_file.py out.svg (SIZE=312x314)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, INK, RED, SOFT, PALE, SAND, CRUMB
W, H, o = start('312x314'); del o[2]
TAB = 7.5; H7 = [30, 44, 75, 33, 33, 34, 57.5]
DATES = ['DECEMBER 1953', 'IN THE EMERGENCY', '4 JUNE 1956', '4 MARCH 1959', '1961', 'JULY 2012', '6 JUNE 2013']
tw = 58; step = (W - tw - 0.6) / 6
y = TAB
for i, (h, d) in enumerate(zip(H7, DATES)):
    red = i in (1, 6); f = {1: RED, 6: INK}.get(i, SAND if i % 2 == 0 else CRUMB); s = f if red else PALE
    x = 0.3 + i * step; b = H - 0.3
    o.append(f'<path d="M0.3,{y} H{x:.2f} l2.6,{-TAB+1.2} q0.5,-1 1.6,-1 H{x+tw-4.2:.2f} q1.1,0 1.6,1 l2.6,{TAB-1.2} H{W-0.3} V{b} H0.3 Z" fill="{f}" stroke="{s}" stroke-width="0.4" stroke-linejoin="round"/>')
    c = '#fff' if red else INK
    text(o, x + 5.2, y - 1.4, str(i + 1), 5.6, 'start', 'Oswald', 700, '#fff' if red else RED)
    text(o, x + 10.4, y - 1.6, d, 3.7, 'start', 'Oswald', 600, c, ls=0.4)
    y += h
print('bottom', y, 'of', H); finish(o, sys.argv[1], 'file')
