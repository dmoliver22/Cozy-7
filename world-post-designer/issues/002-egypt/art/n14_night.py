"""Page 14: one burning coin falls the whole height of the night on to the drum of the man who wakes Cairo. The drum (baz) is drawn at its real size, Lane says six or seven inches across, here 165 mm, and runs out of the picture. python3 -P art/n14_night.py images"""
import sys, math
out = sys.argv[1]; W, H = 112, 447; INK, CREAM, RED = '#141211', '#faf4e6', '#B5121B'; cx, cy, r = 46, 452, 82.5
L = [f'<clipPath id="k"><rect width="{W}" height="{H}"/></clipPath><rect width="{W}" height="{H}" fill="{INK}"/><g clip-path="url(#k)">']
L.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{CREAM}"/><circle cx="{cx}" cy="{cy}" r="{r-4.6}" fill="none" stroke="{INK}" stroke-width="1.1"/><circle cx="{cx}" cy="{cy}" r="{r-7.2}" fill="none" stroke="{INK}" stroke-width=".35"/>')
for i in range(48):
    a = i * math.tau / 48; L.append(f'<circle cx="{cx+(r-2.3)*math.cos(a):.2f}" cy="{cy+(r-2.3)*math.sin(a):.2f}" r=".95" fill="{INK}"/>')
f = lambda k: f'M0 {2.3*k:.2f}C{-3.4*k:.2f} {2.1*k:.2f} {-3.5*k:.2f} {-1.8*k:.2f} {-1.9*k:.2f} {-4.4*k:.2f}C{-1.6*k:.2f} {-2.6*k:.2f} {-.7*k:.2f} {-2.6*k:.2f} {-.5*k:.2f} {-4.6*k:.2f}C{-.3*k:.2f} {-7.2*k:.2f} {.9*k:.2f} {-8.8*k:.2f} {.4*k:.2f} {-12*k:.2f}C{3.2*k:.2f} {-9*k:.2f} {4.6*k:.2f} {-5*k:.2f} {3.7*k:.2f} {-1.4*k:.2f}C{3.1*k:.2f} {1*k:.2f} {1.8*k:.2f} {2.2*k:.2f} 0 {2.3*k:.2f}Z'
x, y, s = 98.5, 354, 3.0
L.append(f'<path d="M{x+1.1} {y-12*s+.4}C{x+2.6} {y-150} {x+2.4} {y-260} {x+.6} 0" stroke="{RED}" stroke-width=".9" fill="none"/><path d="M{x-2.4} {y-60}V{y-104}M{x+4.6} {y-84}V{y-150}M{x-2.2} {y-190}V{y-214}" stroke="{RED}" stroke-width=".45" stroke-linecap="round"/>')
L.append(f'<g transform="translate({x} {y})"><path d="{f(s)}" fill="{RED}"/><path transform="translate(.2 {.5*s})" d="{f(s*.5)}" fill="{CREAM}"/><ellipse cx="0" cy="{1.2*s}" rx="{1.75*s}" ry="{1.2*s}" fill="{CREAM}" stroke="{INK}" stroke-width=".5"/></g></g>')
open(out + '/n14-night.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">{"".join(L)}</svg>')
