"""Page 5: a bamboo walking stick, as tall as the page, split open from top to bottom. Inside lie letters, rolled and tied, and 25 gold pieces, as Martin Flad's book describes (60 Jahre in der Mission, p. 223). Our own drawing; no such stick survives that we know of.
And the engraving of the freed prisoners, Illustrated London News, 6 June 1868, p. 552 (free by age)."""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
import numpy as np
from PIL import Image
out = sys.argv[1]; RED = '#B5121B'; W, H = 30, 447; cx = 15; rng = random.Random(5); I = []
def rect(x0, y0, x1, y1, f=INK, s=None, w=0): return shape([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], f, s, w)
R = 10.6; T = 2.3                                                      # half width of the cane, thickness of its wall
nodes = [34, 101, 166, 226, 289, 352, 412]
def half(y):                                                          # the cane's outline swells at every joint
    return R + max(0, 1.5 - min(abs(y - n) for n in nodes) * .42) + .35 * math.sin(y * .05)
ys = [34 + i * (412 - 34) / 600 for i in range(601)]
I.append(shape([(cx - half(y), y) for y in ys] + [(cx + half(y), y) for y in reversed(ys)], INK))
I.append(shape(smooth([(cx - 11.5, 34), (cx - 13, 24), (cx - 10.5, 11), (cx, 5.5), (cx + 10.5, 11), (cx + 13, 24), (cx + 11.5, 34)], 10), INK))   # the knob
I.append(shape([(cx - 11.6, 35), (cx + 11.6, 35), (cx + 11.6, 38), (cx - 11.6, 38)], RED))
I.append(curve([(cx - 9, 25), (cx - 7.4, 15), (cx - 1, 10)], 1.1, CREAM))
I.append(shape([(cx - 9.4, 411), (cx + 9.4, 411), (cx + 5.6, 444), (cx - 5.6, 444)], INK)); I.append(shape([(cx - 9.3, 416), (cx + 9.3, 416), (cx + 9, 418.6), (cx - 9, 418.6)], CREAM))   # the iron foot
def chamber(y0, y1): r = R - T; return smooth([(cx - r, y0 + 5), (cx - r * .72, y0 + 1.4), (cx, y0), (cx + r * .72, y0 + 1.4), (cx + r, y0 + 5), (cx + r, (y0 + y1) / 2), (cx + r, y1 - 5), (cx + r * .72, y1 - 1.4), (cx, y1), (cx - r * .72, y1 - 1.4), (cx - r, y1 - 5), (cx - r, (y0 + y1) / 2)], 10)
def roll(y0, y1, w, tilt=0, tie=True, n=0):                            # a letter rolled up: two curled ends, a few lines of writing showing
    g = []; x0, x1 = cx - w, cx + w
    g.append(rect(x0, y0, x1, y1, '#ffffff', INK, .5))
    for e in (y0, y1): g.append(f'<ellipse cx="{cx}" cy="{e}" rx="{w}" ry="1.7" fill="#ffffff" stroke="{INK}" stroke-width=".5"/>')
    g.append(curve([(cx - w * .55, y0 + .1), (cx - .2, y0 - .7), (cx + w * .5, y0), (cx, y0 + .75), (cx - w * .25, y0 + .2)], .45))
    edge = x1 - w * .42; g.append(line([(edge, y0 + 1.6), (edge, y1 + 1.6)], .45))
    y = y0 + 5.5
    while y < y1 - 2:                                                 # the writing, unreadable on purpose
        x = x0 + 1.2; seg = []
        while x < edge - 1.2: seg.append((x, y + rng.uniform(-.55, .55))); x += .62
        cut = rng.randrange(len(seg) // 2, len(seg) + 1)
        if abs(y - (y0 + y1) / 2) > 3.4 or not tie: g.append(curve(seg[:cut], .42, mix(.22), 4))
        y += 2.5
    if tie:
        m = (y0 + y1) / 2; g.append(rect(x0 - .3, m - 1, x1 + .3, m + 1, RED)); g.append(curve([(cx - 1, m), (cx - 4, m - 3.4), (cx - 5, m - .6), (cx - 1, m)], .9, RED)); g.append(curve([(cx - 1, m), (cx + 2, m - 3.6), (cx + 3.4, m - .8), (cx - 1, m)], .9, RED)); g.append(curve([(cx - 1, m), (cx - 2.4, m + 3), (cx - 3.4, m + 5)], .8, RED)); g.append(curve([(cx - 1, m), (cx + .6, m + 3), (cx + .4, m + 5.4)], .8, RED))
    return f'<g transform="rotate({tilt} {cx} {(y0 + y1) / 2})">{"".join(g)}</g>'
spaces = [(41, 97.5), (104.5, 162.5), (169.5, 222.5), (229.5, 285.5), (292.5, 348.5), (355.5, 408.5)]
def coins(y0, k):
    g = []; dy = 1.82
    for i in range(k - 1, -1, -1):
        y = y0 + i * dy; x = cx + .55 * math.sin(i * 2.1); g.append(f'<path d="M{x - 6.6:.2f} {y:.2f} v{dy * .86:.2f} a6.6 1.9 0 0 0 13.2 0 v{-dy * .86:.2f} z" fill="{CREAM}" stroke="{INK}" stroke-width=".42"/>'); g.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="6.6" ry="1.9" fill="{CREAM}" stroke="{INK}" stroke-width=".42"/>')
    g.append(f'<ellipse cx="{cx}" cy="{y0}" rx="4.9" ry="1.25" fill="none" stroke="{INK}" stroke-width=".35"/>'); return ''.join(g)
inside = [[roll(51, 90, 6.4, 1.5)], [roll(110, 130, 5.6, -5, False), roll(137, 156, 6, 3)], [coins(173.2, 25)], [roll(238, 278, 6.6, -1.5)], [roll(299, 318, 5.8, 4, False), roll(325, 343, 5.6, -4, False)], [roll(363, 401, 6.2, 1)]]
for i, ((a, b), g) in enumerate(zip(spaces, inside)):
    p = chamber(a, b); I.append(shape(p, mix(.62))); I.append(clip(f'c5{i}', p, [shape([(cx - 9, a - 2), (cx - 4.6, a - 2), (cx - 4.6, b + 2), (cx - 9, b + 2)], mix(.45))] + g))
for n in nodes: I.append(line([(cx - half(n) + .6, n + .2), (cx + half(n) - .6, n + .2)], .7, CREAM)) if 34 < n < 412 else None
I = [i for i in I if i]; open(out + '/e05-cane.svg', 'w').write(svg(W, H, I)); print('cane', W, H)
# two more hiding places: a sandal with a letter between its soles, and a letter sewn into a leather case on a cord
def writing(x0, x1, y0, n, dy=2.3, w=.42):
    g = []
    for j in range(n):
        x = x0; seg = []; e = x1 - rng.uniform(0, (x1 - x0) * .4)
        while x < e: seg.append((x, y0 + j * dy + rng.uniform(-.5, .5))); x += .62
        g.append(curve(seg, w, mix(.22), 4))
    return ''.join(g)
S = []
def sole(dx, dy): return [(x + dx, y + dy) for x, y in smooth([(9, 6), (17, 3), (24, 7), (25.5, 18), (23, 30), (22.5, 41), (23, 51), (18, 57.5), (12, 55), (9.5, 46), (8.5, 34), (5.5, 20)], 12)]
S.append(shape(sole(6.5, 0), INK)); S.append(shape(sole(6.5, 0), 'none', INK, .6))
S.append('<g transform="rotate(7 22 30)">' + rect(14, 10, 30, 47, '#ffffff', INK, .5) + writing(16, 28.5, 14, 14, 2.3) + '</g>')
S.append(shape(sole(-1, 2), mix(.5), INK, .7)); S.append(shape([(a + (14.5 - a) * .11, b + (32 - b) * .07) for a, b in sole(-1, 2)], 'none', CREAM, .45, ' stroke-dasharray="1.5 1.1"'))
S += [curve([(6, 27), (8, 17), (13.5, 11), (15, 10.5)], 2.4, INK), curve([(22.5, 27), (20.5, 17), (15.6, 11), (15, 10.5)], 2.4, INK), curve([(7.6, 41), (10, 34.5), (15, 32.5), (20, 34.5), (22, 41)], 2.4, INK), circ(15, 10.6, 1.5, RED)]
S += [curve([(50, -2), (51, 12), (57, 22), (66, 26.5)], 1.3, INK), curve([(84, -2), (82, 12), (76, 22), (67, 26.5)], 1.3, INK)]
S.append(shape([(56, 27), (77, 27), (77, 54), (56, 54)], INK)); S.append(shape([(54.8, 25), (78.2, 25), (78.2, 30.5), (54.8, 30.5)], RED))
S.append(shape([(57.4, 32), (75.6, 32), (75.6, 52.6), (57.4, 52.6)], 'none', CREAM, .45, ' stroke-dasharray="1.5 1.1"'))
S += [line([(60, 35), (73, 50)], .8, CREAM), line([(73, 35), (60, 50)], .8, CREAM), circ(66.5, 42.5, 3.1, RED, CREAM, .6)]
S.append('<g transform="rotate(-6 66 20)">' + rect(60, 13.5, 73.5, 26, '#ffffff', INK, .5) + writing(61.5, 72.5, 16, 4, 2.2) + '</g>'); S.append(shape([(54.8, 25), (78.2, 25), (78.2, 30.5), (54.8, 30.5)], RED))
open(out + '/e05-hiding.svg', 'w').write(svg(88, 60, S)); print('hiding 88 60')
im = Image.open('/tmp/claude-0/s/504754327388/scratchpad/ethiopia/dl-B/iln_0552_crop.jpg').convert('L'); w, h = im.size
a = np.asarray(im, float); a = np.clip((a - 22) / (232 - 22), 0, 1) ** .9
x0, x1, y0, y1 = 70, 4700, int(sys.argv[2]), int(sys.argv[3]); a = a[y0:y1, x0:x1]; ink = np.array([20, 18, 17.])
Image.fromarray((ink + (255 - ink) * a[..., None]).clip(0, 255).astype('uint8')).resize((int((x1 - x0) * .62), int((y1 - y0) * .62)), Image.LANCZOS).save(out + '/e05-freed.jpg', quality=88); print('engraving', x1 - x0, y1 - y0, 'proportion', (y1 - y0) / (x1 - x0))
