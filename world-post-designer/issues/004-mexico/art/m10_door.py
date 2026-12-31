"""Page 10: a tenement door in Veracruz, 312 x 447 mm (page 10,18), with a card on a nail and a police whistle at true size.
python3 -P art/m10_door.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
OUT = sys.argv[1]; W, H = 312, 447; rnd = random.Random(22); o = [f'<rect width="{W}" height="{H}" fill="{RED}"/>']
def wob(x0, y0, x1, y1, amp=.5, n=60):
    a, b = rnd.uniform(0, 6), rnd.uniform(0, 6); dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy)
    return [(x0 + dx * t + -dy / L * amp * (math.sin(9 * t + a) + .5 * math.sin(23 * t + b)), y0 + dy * t + dx / L * amp * (math.sin(9 * t + a) + .5 * math.sin(23 * t + b))) for t in [i / n for i in range(n + 1)]]
planks = [0, 106.5, 205.5, 312]                                            # the gaps fall between the columns of text
for x in [4.5, 307.5]:
    for k in range(3): P = wob(x, 150 * k - 20, x, 150 * k + 120, 1.3, 90); o.append(light([swell(P, [1.0 * math.sin(math.pi * i / 90) for i in range(91)], .06)], INK))
for x in planks[1:-1]:                                                   # gaps between the planks
    P = wob(x, -2, x, H + 2, .7, 120); o.append(light([swell(P, [1.9 + .7 * math.sin(i * .21 + x) for i in range(121)], .05)], INK))
for a, b in zip(planks, planks[1:]):                                     # grain
    for k in range(11):                                                  # only above the headline: nothing runs behind the text
        x = a + (b - a) * (k + 1) / 12 + rnd.uniform(-1.5, 1.5); inner = 22 < x < 290; y0 = -4 if inner else -30; y1 = 60 if inner else rnd.uniform(60, 150); P = wob(x, y0, x + rnd.uniform(-1, 1), y1, .25 if inner else .8, 50)
        o.append(light([swell(P, [.75 * math.sin(math.pi * i / 50) for i in range(51)], .06)], INK))
    if False:
        cx, cy = (a + b) / 2 + rnd.uniform(-8, 8), rnd.uniform(195, 430)
        for r in (2.2, 4.4, 7): o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{r*.55:.1f}" ry="{r*1.5:.1f}" fill="{INK if r<3 else "none"}" stroke="{INK}" stroke-width=".5"/>')
for y, s in ((171, 1), (247.5, -1)):                                      # the cross rail, which carries the headline
    if s == 1: o.append(f'<path d="M9 171H303V247.5H9Z" fill="{RED}"/>')
    P = wob(9, y, 303, y, .5, 120); o.append(light([swell(P, [1.5 + .5 * math.sin(i * .19 + y) for i in range(121)], .05)], INK))
card = (22, 19, 268, 146); x, y, w, h = card                              # the card, on a nail, with its shadow
o.append(f'<path d="M{x+3} {y+4}h{w}v{h}h-{w}z" fill="{INK}"/><path d="M{x} {y}h{w}v{h}h-{w}z" fill="{CREAM}"/><path d="M{x+5} {y+5}h{w-10}v{h-10}h-{w-10}z" fill="none" stroke="{INK}" stroke-width="1.6"/><path d="M{x+7.6} {y+7.6}h{w-15.2}v{h-15.2}h-{w-15.2}z" fill="none" stroke="{INK}" stroke-width=".45"/>')
o.append(f'<circle cx="156" cy="{y+3.2}" r="3.4" fill="{INK}"/><circle cx="155" cy="{y+2.2}" r="1" fill="{WHITE}"/>')
open(OUT + '/m10-door.svg', 'w').write(svg(W, H, o))
# the whistle, on its own so that it can hang over the card's edge: 60 x 95 mm
w2 = []; cord = [(30 + 7 * math.sin(t * 2.6) * t - 9.6 * t, 0 + 48.5 * t) for t in [i / 40 for i in range(41)]]
w2.append(line(cord, 2.2, INK)); w2.append(line(cord, .9, CREAM))
g = f'<g transform="translate(33 68) rotate(14)">'
g += f'<path d="M-6 -13.5H27V-1.5H12.6A13.5 13.5 0 1 1 -6 -13.5Z" fill="{CREAM}" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>'
g += f'<path d="M4 -13.5L10.5 -13.5L7.6 -6.2L1.5 -7.6Z" fill="{INK}"/><path d="M20.5 -13.5V-1.5" stroke="{INK}" stroke-width="1"/><path d="M23 -13.2V-1.8" stroke="{INK}" stroke-width=".6"/>'
g += f'<path d="M-9.8 -4A10 10 0 0 0 4 9.6" fill="none" stroke="{INK}" stroke-width="1.1" stroke-linecap="round"/><path d="M-7 -2A7 7 0 0 0 2.4 6.8" fill="none" stroke="{INK}" stroke-width=".6" stroke-linecap="round"/><circle cx="-1" cy="-.4" r="2.1" fill="{INK}"/>'
g += f'<circle cx="-12.4" cy="-14.6" r="3.4" fill="none" stroke="{INK}" stroke-width="1.6"/></g>'
w2.append(g); open(OUT + '/m10-whistle.svg', 'w').write(svg(70, 90, w2))
