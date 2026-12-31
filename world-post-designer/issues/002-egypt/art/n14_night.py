"""Page 14: burning coins fall past the dark houses towards the drum of the man who wakes Cairo. The drum (baz) is drawn at its real size: Lane says six or seven inches across; here 165 mm. python3 -P art/n14_night.py images"""
import sys, math, random
out = sys.argv[1]; W, H = 312, 272; INK, CREAM, RED = '#141211', '#faf4e6', '#B5121B'; R = random.Random(27); L = [f'<rect width="{W}" height="{H}" fill="{INK}"/>']
cx, cy, r = 223, 184, 82.5
def flame(x, y, s, tilt):                           # a twist of paper on fire: the flame streams upward, the coin is the pale disc
    f = lambda k: f'M0 {2.3*k:.2f}C{-3.4*k:.2f} {2.1*k:.2f} {-3.5*k:.2f} {-1.8*k:.2f} {-1.9*k:.2f} {-4.4*k:.2f}C{-1.6*k:.2f} {-2.6*k:.2f} {-.7*k:.2f} {-2.6*k:.2f} {-.5*k:.2f} {-4.6*k:.2f}C{-.3*k:.2f} {-7.2*k:.2f} {.9*k:.2f} {-8.8*k:.2f} {.4*k:.2f} {-12*k:.2f}C{3.2*k:.2f} {-9*k:.2f} {4.6*k:.2f} {-3.4*k:.2f} {3.3*k:.2f} {-.2*k:.2f}C{2.7*k:.2f} {1.4*k:.2f} {1.5*k:.2f} {2.3*k:.2f} 0 {2.3*k:.2f}Z'
    L.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({tilt:.0f})"><path d="{f(s)}" fill="{RED}"/><path transform="translate(.2 {.5*s:.2f})" d="{f(s*.5)}" fill="{CREAM}"/><ellipse cx="0" cy="{1.2*s:.2f}" rx="{1.75*s:.2f}" ry="{1.2*s:.2f}" fill="{CREAM}"/></g>')
def trail(x, y, l, a, w):
    L.append(f'<path d="M{x:.1f} {y:.1f}l{math.sin(a)*l:.1f} {-l:.1f}" stroke="{RED}" stroke-width="{w}" stroke-linecap="round" fill="none"/>')
# the drum: rim, skin, cords
L.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{CREAM}"/><circle cx="{cx}" cy="{cy}" r="{r-4.6}" fill="none" stroke="{INK}" stroke-width="1.1"/><circle cx="{cx}" cy="{cy}" r="{r-7.2}" fill="none" stroke="{INK}" stroke-width=".35"/>')
for i in range(48):
    a = i * math.tau / 48; L.append(f'<circle cx="{cx+(r-2.3)*math.cos(a):.2f}" cy="{cy+(r-2.3)*math.sin(a):.2f}" r=".95" fill="{INK}"/>')
for x, y, s, t in ((283, 34, 2.0, 9), (301, 78, 1.5, 12), (128, 150, 1.7, -10), (232, 148, 3.3, 7), (196, 212, 2.2, -14), (264, 214, 1.7, 12)):
    if y < 100: trail(x + 1.6 * s, y - 13.4 * s, y - 13.4 * s - (1 if y < 60 else 14), .1, .5)
    flame(x, y, s, t)
open(out + '/n14-night.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">{"".join(L)}</svg>')
