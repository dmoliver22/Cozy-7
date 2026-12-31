"""Page 16: a footballer's clothes of about 1920, empty, lying on the ground as he lay. Our own drawing, no badge and no team colours. python3 -P art/n16_kit.py images"""
import sys
out = sys.argv[1]; INK, CREAM = '#141211', '#faf4e6'
P = lambda d, f=CREAM, s=INK, w=.9: f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
l = lambda d, w=.55: f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
g = []
# drawn upright: neck at the top (y 0), boots at the bottom (y 200), middle x 0
g.append(P('M-13 1C-20 4 -27 6 -32 10C-41 20 -50 36 -58 52C-54 57 -48 60 -42 62C-37 53 -33 46 -28 40C-28 56 -30 74 -31 90C-20 94 -8 93 2 92C12 92 22 94 31 90C29 74 28 56 27 41C35 45 44 50 53 53C57 48 60 42 61 36C50 28 41 17 33 10C28 6 20 4 13 1C9 7 -8 8 -13 1Z'))       # jersey, one sleeve flung up
g.append(P('M-13 1C-15 0 -14 -3 -11 -4C-4 -2 5 -2 11 -4C14 -3 15 0 13 1C9 7 -8 8 -13 1Z', INK)); g.append(P('M-13 1C-16 5 -10 13 -3 17L1 8C-5 8 -10 6 -13 1ZM13 1C16 5 11 13 4 17L1 8C6 8 10 6 13 1Z'))
g.append(l('M1 9L1 33') ); g += [l(f'M{-2.6} {y}L4.6 {y+4.4}M4.6 {y}L-2.6 {y+4.4}', .7) for y in (18.6, 23.8)]; g.append(l('M1 30C-5 38 -9 34 -6 30M1 30C7 38 12 36 9 31', .7))
g.append(l('M-27 40C-26 32 -26 26 -28 20M27 41C25 33 25 26 28 20M-50 50C-47 53 -44 55 -39 57M57 40C54 44 53 47 52 50M-22 58C-14 63 -8 72 -10 84M18 52C14 62 16 74 21 84M-26 76C-21 80 -18 84 -17 90M6 66C5 74 7 80 9 86'))
g.append(P('M-26 97C-10 100 10 100 25 97C29 110 33 122 35 135C27 139 16 140 7 139C5 131 2 124 0 119C-3 126 -5 132 -7 139C-17 140 -28 139 -36 134C-33 122 -30 109 -26 97Z')); g.append(l('M-25.4 101.5C-10 104 10 104 25 101.5M0 119C0 113 0 108 1 103M-20 112C-24 120 -26 127 -26 133M17 110C22 118 24 126 24 134M-12 122C-14 128 -15 132 -15 136'))
for s, dx, lean in ((-1, -21, -5), (1, 20, 7)):       # stockings and boots
    x = dx; e = lean
    g.append(P(f'M{x-8} 143C{x-3} 145 {x+4} 145 {x+8} 143C{x+9} 152 {x+7+e*.6} 164 {x+6+e} 178C{x+2+e} 180 {x-3+e} 180 {x-6+e} 178C{x-8+e*.5} 165 {x-9} 153 {x-8} 143Z')); g.append(l(f'M{x-7.6} 148.4C{x-3} 150.4 {x+4} 150.4 {x+7.4+e*.12} 148.4M{x-7.6} 151.4C{x-3} 153.4 {x+4} 153.4 {x+7.2+e*.2} 151.4'))
    t = f'translate({x+e} 180) scale({s} 1)'
    g.append(f'<g transform="{t}">' + P('M-6.5 0C-3 -1.6 3 -1.6 6.5 0C7 5 8.5 9 13 13C18 17 23.5 19 23 24C22.8 26 21 26.5 19 26.5L-6 26.5C-8 26.5 -8.4 25 -8.2 23C-7.6 15 -7 8 -6.5 0Z', INK, INK) + P('M-3 1.4C0 .8 3 .8 5.4 1.4C5.8 5 7 9 10.5 12.4L6 15C2 11 -1.6 6 -3 1.4Z', CREAM, INK, .4) + ''.join(f'<path d="M{-1.6+i*1.9} {3.4+i*2.6}L{5.2+i*1.7} {2.8+i*2.5}" stroke="{INK}" stroke-width=".9"/>' for i in range(4)) + ''.join(f'<rect x="{a}" y="26.4" width="4" height="2.6" fill="{INK}"/>' for a in (-6, 7, 14.5)) + '</g>')
open(out + '/n16-kit.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 224 128" width="224mm" height="128mm"><g transform="translate(6 62) rotate(-86) translate(0 5)">{"".join(g)}</g></svg>')
