"""Page 5: a bamboo walking stick with a crook, as tall as the page, split open from top to bottom. Inside lie letters, rolled and tied, and 25 gold pieces, as Martin Flad's book describes (60 Jahre in der Mission, p. 223). Our own drawing; no such stick survives that we know of.
And the engraving of the freed prisoners, Illustrated London News, 6 June 1868, p. 552 (free by age)."""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
import numpy as np
from PIL import Image
out = sys.argv[1]; RED = '#B5121B'; W, H = 50, 447; cx = 40; PALE = mix(.88); rng = random.Random(5); I = []
def rect(x0, y0, x1, y1, f=INK, s=None, w=0): return shape([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], f, s, w)
R = 7.5; T = 1.7                                                      # half width of the cane, thickness of its wall
nodes = [62, 120, 178, 232, 290, 352, 418]
def half(y):                                                          # the cane's outline swells at every joint
    return R + max(0, 1.1 - min(abs(y - n) for n in nodes) * .36)
ys = [58 + i * (424 - 58) / 600 for i in range(601)]
# the crook: one bent length of bamboo, drawn twice, dark and then pale inside it
r = 16; hook = [(cx, 66), (cx, 27)] + [(cx - r + r * math.cos(t), 27 - r * math.sin(t)) for t in [math.pi * k / 40 for k in range(1, 41)]] + [(cx - 2 * r, 38)]
I.append(f'<path d="M{" L".join(f"{x:.2f} {y:.2f}" for x, y in hook)}" fill="none" stroke="{INK}" stroke-width="{2 * R}" stroke-linejoin="round"/>')
I.append(f'<path d="M{" L".join(f"{x:.2f} {y:.2f}" for x, y in hook[:-1] + [(cx - 2 * r, 37)])}" fill="none" stroke="{PALE}" stroke-width="{2 * R - 1.7}" stroke-linejoin="round"/>')
for t in (.12, .5, .88): c, q = math.cos(math.pi * t), math.sin(math.pi * t); I += [line([(cx - r + (r - R) * c, 27 - (r - R) * q), (cx - r + (r + R) * c, 27 - (r + R) * q)], 1.1, INK)]
I.append(curve([(cx - r + (r + 3.6) * math.cos(t), 27 - (r + 3.6) * math.sin(t)) for t in [math.pi * k / 12 for k in range(2, 11)]], 1, '#ffffff'))
I.append(shape([(cx - half(y), y) for y in ys] + [(cx + half(y), y) for y in reversed(ys)], INK))
I.append(shape([(cx - half(y) + .85, y) for y in ys] + [(cx + half(y) - .85, y) for y in reversed(ys)], PALE))
I.append(rect(cx - R + .85, 54, cx + R - .85, 60.5, PALE))             # no seam where the crook meets the straight part
I.append(shape([(cx - 6.6, 424), (cx + 6.6, 424), (cx + 4.4, 446), (cx - 4.4, 446)], INK)); I.append(shape([(cx - 8.2, 419), (cx + 8.2, 419), (cx + 8.2, 425), (cx - 8.2, 425)], RED))   # the iron foot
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
spaces = [(66, 116), (124, 174), (182, 228), (236, 286), (294, 348), (356, 414)]
def coins(y0, k):
    g = []; dy = 1.58
    for i in range(k - 1, -1, -1):
        y = y0 + i * dy; x = cx + .55 * math.sin(i * 2.1); g.append(f'<path d="M{x - 4.9:.2f} {y:.2f} v{dy * .86:.2f} a4.9 1.5 0 0 0 9.8 0 v{-dy * .86:.2f} z" fill="{CREAM}" stroke="{INK}" stroke-width=".42"/>'); g.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="4.9" ry="1.5" fill="{CREAM}" stroke="{INK}" stroke-width=".42"/>')
    g.append(f'<ellipse cx="{cx}" cy="{y0}" rx="3.5" ry=".95" fill="none" stroke="{INK}" stroke-width=".35"/>'); return ''.join(g)
inside = [[roll(74, 109, 4.6, 1)], [roll(130, 146, 4.1, -3, False), roll(153, 169, 4.3, 2)], [coins(185, 25)], [roll(243, 279, 4.7, -1)], [roll(301, 319, 4.2, 3, False), roll(325, 342, 4.1, -3, False)], [roll(364, 406, 4.6, 1)]]
for i, ((a, b), g) in enumerate(zip(spaces, inside)):
    p = chamber(a, b); I.append(shape(p, INK)); I.append(clip(f'c5{i}', p, g))
for n in nodes: I.append(line([(cx - half(n), n), (cx + half(n), n)], 1.1, INK)) if n < 418 else None
I = [i for i in I if i]; open(out + '/e05-cane.svg', 'w').write(svg(W, H, I)); print('cane', W, H)
if len(sys.argv) > 3:                                                # the engraving: first and last row of the scan
    im = Image.open('/tmp/claude-0/s/504754327388/scratchpad/ethiopia/dl-B/iln_0552_crop.jpg').convert('L'); w, h = im.size
    a = np.asarray(im, float); a = np.clip((a - 22) / (232 - 22), 0, 1) ** .9
    x0, x1, y0, y1 = 70, 4700, int(sys.argv[2]), int(sys.argv[3]); a = a[y0:y1, x0:x1]; ink = np.array([20, 18, 17.])
    Image.fromarray((ink + (255 - ink) * a[..., None]).clip(0, 255).astype('uint8')).resize((int((x1 - x0) * .62), int((y1 - y0) * .62)), Image.LANCZOS).save(out + '/e05-freed.jpg', quality=88); print('engraving', x1 - x0, y1 - y0, 'proportion', (y1 - y0) / (x1 - x0))
