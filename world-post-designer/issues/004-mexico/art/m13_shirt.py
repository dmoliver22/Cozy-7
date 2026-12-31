"""Page 13: the president's shirt, folded, with no number in the collar. 312 x 447 mm (page 10,18). python3 -P art/m13_shirt.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
OUT = sys.argv[1]; W, H = 312, 447; rnd = random.Random(3); o = [f'<rect width="{W}" height="{H}" fill="{INK}"/>']
C = 156
def p(s, fill, sw=0, col=INK, extra=''): return f'<path d="{s}" fill="{fill}"' + (f' stroke="{col}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"' if sw else '') + f' {extra}/>'
# the body, folded square, running off the foot of the page
o.append(p(f'M{C-46} 103C{C-92} 110 26 122 17 131C10 138 11 150 11 168L12 {H}H300L301 168C301 150 302 138 295 131C286 122 {C+92} 110 {C+46} 103Z', WHITE))
# fold lines of the sleeves behind and of the shoulders
for s in (-1, 1):
    o.append(light([swell([(C + s * (138 - 3 * math.sin(t * 3)), 140 + t * 300) for t in [i / 80 for i in range(81)]], [.9 * math.sin(math.pi * (i + .5) / 81) ** .5 for i in range(81)], .05)], INK))
    for k, (a, b) in enumerate(((50, 26), (62, 40), (74, 50))): o.append(light([swell([(C + s * (a + 60 * t), 112 + k * 1.5 + b * t * t * .5 + 6 * t) for t in [i / 40 for i in range(41)]], [.8 * math.sin(math.pi * (i + .5) / 41) for i in range(41)], .05)], INK))
# the inside of the neck, dark, and the band where the number should be
o.append(p(f'M{C-52} 97C{C-48} 74 {C-28} 67 {C} 67S{C+48} 74 {C+52} 97C{C+40} 118 {C+16} 130 {C} 137C{C-16} 130 {C-40} 118 {C-52} 97Z', INK))
o.append(p(f'M{C-52} 95C{C-46} 74 {C-26} 68 {C} 68S{C+46} 74 {C+52} 95C{C+47} 101 {C+42} 104 {C+38} 105C{C+34} 92 {C+18} 89 {C} 89S{C-34} 92 {C-38} 105C{C-42} 104 {C-47} 101 {C-52} 95Z', CREAM, 1.1))
for k in range(-1, 2, 2): o.append(f'<path d="M{C-40} {95 if k<0 else 80}C{C-30} {77 if k<0 else 75} {C+30} {77 if k<0 else 75} {C+40} {95 if k<0 else 80}" fill="none" stroke="{INK}" stroke-width=".4" stroke-dasharray="1.4 1.1" opacity="{0 if k>0 else 1}"/>')
# the square where the number was unpicked: loose red threads
for x in range(-9, 10, 3):
    for y in (74.6, 85.4):
        if rnd.random() < .8: o.append(line([(C + x - .9, y + rnd.uniform(-.4, .4)), (C + x + .9, y + rnd.uniform(-.4, .4))], 1.15, RED))
for y in (77.5, 80, 82.6):
    for x in (-10.6, 10.6):
        if rnd.random() < .8: o.append(line([(C + x, y - .9), (C + x + rnd.uniform(-.3, .3), y + .9)], 1.15, RED))
o.append(line([(C + 9, 85.4), (C + 11, 88), (C + 9.4, 91), (C + 12, 94)], 1.0, RED))
# from the note to the collar
o.append(line([(C + 72, 75), (C + 60, 74.4), (C + 48, 75.2), (C + 41.5, 77.6)], .7, CREAM)); o.append(line([(C + 41.5, 77.6), (C + 30, 79.6), (C + 13.5, 80)], .7, RED))
# the front strip with its buttons
o.append(p(f'M{C-7} 141V{H}H{C+7}V141L{C} 136Z', WHITE)); o.append(line([(C - 7, 134), (C - 7, H)], .8)); o.append(line([(C + 7, 134), (C + 7, H)], .8))
for x in (-5.2, 5.2): o.append(f'<path d="M{C+x} 140V{H}" stroke="{INK}" stroke-width=".35" stroke-dasharray="1.7 1.3"/>')
for y in (160, 222, 284, 346, 408):
    o.append(f'<circle cx="{C}" cy="{y}" r="3.7" fill="{CREAM}" stroke="{INK}" stroke-width=".9"/><circle cx="{C}" cy="{y}" r="2.5" fill="none" stroke="{INK}" stroke-width=".3"/>')
    for a, b in ((-.8, -.8), (.8, -.8), (-.8, .8), (.8, .8)): o.append(f'<circle cx="{C+a}" cy="{y+b}" r=".38" fill="{INK}"/>')
    o.append(line([(C - .8, y - .8), (C + .8, y + .8)], .35)); o.append(line([(C + .8, y - .8), (C - .8, y + .8)], .35))
# the two wings of the collar
for s in (-1, 1):
    q = lambda x: C + s * x
    o.append(p(f'M{q(53)} 94C{q(44)} 108 {q(20)} 124 {q(0.6)} 137C{q(6)} 146 {q(17)} 160 {q(26)} 168C{q(42)} 156 {q(58)} 134 {q(66)} 113C{q(63)} 105 {q(58)} 98 {q(53)} 94Z', WHITE, 1.5))
    o.append(f'<path d="M{q(54)} 99C{q(47)} 111 {q(24)} 127 {q(6)} 138.5C{q(11)} 146 {q(19)} 156.5 {q(26.6)} 163.5C{q(40)} 153 {q(54.5)} 133 {q(62)} 114" fill="none" stroke="{INK}" stroke-width=".4" stroke-dasharray="1.7 1.3"/>')
    for k in range(5): o.append(light([swell([(q(50 - 6 * k - 10 * t), 103 + 5.4 * k + 10 * t + 2 * t * t) for t in [i / 20 for i in range(21)]], [.8 * math.sin(math.pi * (i + .5) / 21) for i in range(21)], .05)], INK))
open(OUT + '/m13-shirt.svg', 'w').write(svg(W, H, o))
