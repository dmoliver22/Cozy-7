"""Page 6: a steel pen nib as tall as the page, one point broken off, as hers was in the examination of 1907. Drawn for the issue; millimetres.   python3 -I art/n06_nib.py images"""
import sys, math
O = sys.argv[1]; K, C, R = '#141211', '#faf4e6', '#B5121B'
W, H, cx = 112, 447, 56
def outline(tipL=(55.2, 436), brk=((74.5, 330), (68, 341), (66.5, 334), (60.5, 349), (57.2, 343))):
    L = 'M27 0 C27 26 30 46 24 74 C19 96 5 112 4 146 C3 186 21 214 32 252 C43 292 50 350 54 436'
    Rr = f'L55.6 436 L55.6 {brk[4][1]} L{brk[3][0]} {brk[3][1]} L{brk[2][0]} {brk[2][1]} L{brk[1][0]} {brk[1][1]} L{brk[0][0]} {brk[0][1]} C76 300 77 276 80 252 C91 214 109 186 108 146 C107 112 93 96 88 74 C82 46 85 26 85 0 Z'
    return L + ' ' + Rr
g = []
g.append(f'<path d="{outline()}" fill="{K}"/>')
# light along the left edge
g.append(f'<path d="M33 0 C33 27 36 48 30 77 C25 99 12.500 114 11.500 146 C11 183 27 210 38 250 C46.500 286 51 330 53 388 C47.500 330 42 288 33 254 C22.500 214 7.500 186 8 146 C8.500 113 21 98 26.500 75 C32 47 29.500 26 29.500 0 Z" fill="{C}"/>')
# the slit and its hole, where her tie ends (art/n06_face.py)
g.append(f'<path d="M55.400 246 L56.600 246 L56 346 Z" fill="{C}" stroke="{C}" stroke-width=".5"/><circle cx="56" cy="245" r="3.4" fill="{C}"/>')
# engraved rings at the top
for y in (8, 10.4): g.append(f'<path d="M33 {y} Q56 {y+5} 79 {y}" fill="none" stroke="{C}" stroke-width=".7"/>')
# the broken point, lying beside it
g.append(f'<g transform="translate(86 398) rotate(24)"><path d="M-7 -44 L-2 -34 L0 -41 L4 -27 L6.500 -36 L8 -30 C6 -8 2 16 -2.600 42 L-3.600 42 C-4.200 14 -5.500 -18 -7 -44 Z" fill="{K}"/><path d="M-4.600 -36 C-3.400 -14 -2.900 4 -2.900 26" fill="none" stroke="{C}" stroke-width=".7"/></g>')
# a blot where it broke
def blot(x, y, r, s):
    p = []
    for i in range(40):
        a = i / 40 * 2 * math.pi; q = r * (1 + .10 * math.sin(3 * a + s) + .06 * math.sin(7 * a + 2 * s)); p.append((x + q * math.cos(a), y + q * math.sin(a)))
    return 'M' + ' L'.join(f'{a:.2f} {b:.2f}' for a, b in p) + ' Z'
g.append(f'<path d="{blot(54,436,6.2,1)} {blot(41,431,1.5,2)} {blot(68,441.500,1.1,4)} {blot(36.5,440,.9,5)} {blot(63,428.500,.7,3)}" fill="{R}"/>')
open(f'{O}/n06-nib.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">{"".join(g)}</svg>')
