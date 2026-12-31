"""Page 14: a tall glass of khushaf at its real size, raisins and dried apricots in the sweet water they were boiled in, with a spoon. python3 -P art/n14_glass.py images      writes n14-glass.svg, 92 x 212 mm"""
import sys, math, random
out = sys.argv[1]; W, H = 92, 212; INK, CREAM, RED = '#141211', '#faf4e6', '#B5121B'; R = random.Random(41)
CX, TOP, BOT, RT, RB = 43, 62, 208, 39, 31.5                 # glass: axis, rim, foot, half widths
LEV, IN = 80, 195                                            # level of the drink, inside of the thick foot
hw = lambda y: RT + (RB - RT) * (y - TOP) / (BOT - TOP)
L = []
def blob(cx, cy, rx, ry, rot, n=14, j=.09):
    p = []
    for i in range(n):
        a = i * math.tau / n; k = 1 + R.uniform(-j, j); x, y = rx * k * math.cos(a), ry * k * math.sin(a); c, s = math.cos(rot), math.sin(rot); p.append((cx + x * c - y * s, cy + x * s + y * c))
    d = ''
    for i in range(n):
        a, b = p[i], p[(i + 1) % n]; m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        d += (f'M{(p[-1][0]+a[0])/2:.2f} {(p[-1][1]+a[1])/2:.2f}' if i == 0 else '') + f'Q{a[0]:.2f} {a[1]:.2f} {m[0]:.2f} {m[1]:.2f}'
    return d + 'Z'
def raisin(x, y, s, rot):
    L.append(f'<path d="{blob(x, y, 5.1*s, 3.5*s, rot, 11, .1)}" fill="{INK}"/>')
    g = f'<g transform="translate({x:.2f} {y:.2f}) rotate({math.degrees(rot):.0f}) scale({s:.2f})" fill="none" stroke="{CREAM}" stroke-width=".38" stroke-linecap="round">'
    L.append(g + '<path d="M-3 -.9C-1.4 -1.9 .8 -1.6 2.7 -.6"/><path d="M-2.6 1C-1 .2 .9 1.7 2.9 .9"/><path d="M-.9 2.1C0 1.7 .8 2.3 1.6 2"/></g>')
def apricot(x, y, s, rot):
    g = f'<g transform="translate({x:.2f} {y:.2f}) rotate({math.degrees(rot):.0f}) scale({s:.2f})">'
    L.append(g + f'<path d="M-9.4 1.2C-9.6 -4.6 -5.4 -7.6 0 -7.5C5.6 -7.4 9.7 -4.2 9.3 1.4C9 5.6 4.6 7 -.4 6.8C-5.4 6.6 -9.2 5.2 -9.4 1.2Z" fill="{CREAM}" stroke="{INK}" stroke-width=".55"/>'
             f'<path d="M-6.6 .9C-6.4 -2.9 -3.4 -4.7 .2 -4.5C3.8 -4.3 6.4 -2.4 6.2 .8C5.6 3.6 2.8 4.3 -.3 4.2C-3.6 4.1 -6.2 3.4 -6.6 .9Z" fill="none" stroke="{INK}" stroke-width=".4"/><path d="M-3.4 .2C-2 -1.8 1.4 -2 3.2 -.2" fill="none" stroke="{INK}" stroke-width=".4" stroke-linecap="round"/></g>')
# drink
a, b = hw(LEV) - 2.2, hw(IN) - 2.2
drink = f'M{CX-a:.2f} {LEV}L{CX-b:.2f} {IN-3}Q{CX-b:.2f} {IN} {CX-b+3:.2f} {IN}L{CX+b-3:.2f} {IN}Q{CX+b:.2f} {IN} {CX+b:.2f} {IN-3}L{CX+a:.2f} {LEV}Z'
# the far half of the rim, and the spoon behind the drink's surface
L.append(f'<path d="M{CX-RT} {TOP}L{CX-RB} {BOT-3}Q{CX-RB} {BOT} {CX-RB+3} {BOT}L{CX+RB-3} {BOT}Q{CX+RB} {BOT} {CX+RB} {BOT-3}L{CX+RT} {TOP}Z" fill="#ffffff"/>')
L.append(f'<ellipse cx="{CX}" cy="{TOP}" rx="{RT}" ry="6.4" fill="#ffffff" stroke="{INK}" stroke-width="1"/>')
L.append(f'<path d="{drink}" fill="{RED}"/><ellipse cx="{CX}" cy="{LEV}" rx="{a:.2f}" ry="5.6" fill="#ffffff"/><ellipse cx="{CX}" cy="{LEV}" rx="{a:.2f}" ry="5.6" fill="{RED}"/><path d="M{CX-a+3:.1f} {LEV+.6}A{a-3:.2f} 4.2 0 0 1 {CX+a-9:.1f} {LEV-2.6}" fill="none" stroke="{CREAM}" stroke-width=".5" stroke-linecap="round"/>')
# fruit: placed from the bottom up, never through one another
P = []
def free(x, y, r): return all((x - p[0]) ** 2 + (y - p[1]) ** 2 > (r + p[2]) ** 2 for p in P) and abs(x - CX) + r < hw(y) - 2.6 and LEV + 8 + r < y + 2 < IN - r + 2.4
_x, _y = 30 / math.hypot(30, 126), -126 / math.hypot(30, 126)
P += [(CX + 14 + _x * k, 128 + _y * k, r, None) for k, r in ((-7, 8), (-15, 9.4), (-23, 8), (6, 2.5), (14, 2), (22, 2), (30, 2), (38, 2))]      # keep the spoon clear
for kind, r, n in (('a', 8.3, 9), ('r', 4.5, 60)):
    for _ in range(9000):
        if n == 0: break
        y = IN - 4 - (IN - LEV - 14) * R.random() ** 1.35; x = CX + R.uniform(-1, 1) * hw(y)
        if free(x, y, r): P.append((x, y, r, kind)); n -= 1
P = [p for p in P if p[3]] + [(CX - 20, LEV + .6, 5, 'r'), (CX + 2, LEV + 1.2, 5, 'r'), (CX - 9, LEV + 2.2, 5, 'r')]
SP = lambda t: (CX + 14 + 30 * t, 128 - 126 * t)              # spoon: bowl in the drink, handle over the rim
def spoon():
    (x0, y0), (x1, y1) = SP(0), SP(1); ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
    ln = math.hypot(x1 - x0, y1 - y0)
    L.append(f'<g transform="translate({x0:.2f} {y0:.2f}) rotate({ang:.2f})"><path d="M-2 0C-2 -1.5 6 -1.7 14 -1.4L{ln-16:.1f} -1.7C{ln-9:.1f} -2.2 {ln-5:.1f} -4 {ln-1:.1f} -3.2C{ln+2:.1f} -2.4 {ln+2:.1f} 2.4 {ln-1:.1f} 3.2C{ln-5:.1f} 4 {ln-9:.1f} 2.2 {ln-16:.1f} 1.7L14 1.4C6 1.7 -2 1.5 -2 0Z" fill="{CREAM}" stroke="{INK}" stroke-width=".8" stroke-linejoin="round"/>'
             f'<path d="M-29 0C-29 -6.4 -20 -9.6 -11 -8.2C-4.6 -7.2 -1.5 -2.2 .5 0C-1.5 2.2 -4.6 7.2 -11 8.2C-20 9.6 -29 6.4 -29 0Z" fill="{CREAM}" stroke="{INK}" stroke-width=".8"/><path d="M-25.5 0C-25.5 -4 -18.5 -6.4 -12 -5.4C-7.6 -4.6 -5 -1.8 -4 0C-5 1.8 -7.6 4.6 -12 5.4C-18.5 6.4 -25.5 4 -25.5 0Z" fill="none" stroke="{INK}" stroke-width=".45"/></g>')
S0 = L; spoon()
for x, y, r, k in sorted(P, key=lambda p: p[1]):
    (apricot if k == 'a' else raisin)(x, y, R.uniform(.92, 1.06), R.uniform(-.9, .9) if k == 'a' else R.uniform(0, 3.1))
apricot(CX + 14 - _x * 13, 128 - _y * 13, .72, -.5)
# the glass itself: sides, thick foot, near half of the rim, two lights
L.append(f'<path d="M{CX-RT} {TOP}L{CX-RB} {BOT-3}Q{CX-RB} {BOT} {CX-RB+3} {BOT}L{CX+RB-3} {BOT}Q{CX+RB} {BOT} {CX+RB} {BOT-3}L{CX+RT} {TOP}" fill="none" stroke="{INK}" stroke-width="1.1" stroke-linejoin="round"/>')
L.append(f'<path d="M{CX-RT} {TOP}A{RT} 6.4 0 0 0 {CX+RT} {TOP}" fill="none" stroke="{INK}" stroke-width="1"/>')
L.append(f'<path d="M{CX-RB+5} {IN+4.6}Q{CX} {IN+8} {CX+RB-5} {IN+4.6}" fill="none" stroke="{INK}" stroke-width=".6" stroke-linecap="round"/>')
L.append(f'<path d="M{CX-RT+6.4} {LEV+11}L{CX-RB+4.2} {IN-26}" stroke="{CREAM}" stroke-width="2.1" stroke-linecap="round"/><path d="M{CX-RB+4} {IN-20}L{CX-RB+3.7} {IN-13}" stroke="{CREAM}" stroke-width="2.1" stroke-linecap="round"/>')
open(out + '/n14-glass.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">{"".join(L)}</svg>'); print(len(P), 'pieces of fruit')
