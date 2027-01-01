"""Page 14: eight suppers of Jacopo da Pontormo, each on a plate, as he wrote them down in 1555. Seen from above; flat, like the brooms on page 13. 312 x 220 mm.
Cells of 78 x 73 mm; the two by two at the top left stay free for the headline. The figs are fifty, counted. python3 -P art/n14_plates.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
OUT = sys.argv[1]; W, H = 312.0, 220.0; CW, RH, R = 78.0, 73.0, 25.0; o = []
def mix(k): return '#%02x%02x%02x' % tuple(round(a + (b - a) * k) for a, b in zip((0x14, 0x12, 0x11), (0xfa, 0xf4, 0xe6)))
def redmix(k): return '#%02x%02x%02x' % tuple(round(a + (b - a) * k) for a, b in zip((0x14, 0x12, 0x11), (0xB5, 0x12, 0x1B)))
def circ(x, y, r, f, s=None, w=0): return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{f}"' + (f' stroke="{s}" stroke-width="{w}"' if s else '') + '/>'
def smooth(pts, k=10, closed=True):
    n = len(pts); out = []
    for i in range(n if closed else n - 1):
        a, b, c, e = (pts[(i - 1) % n] if closed or i else pts[0]), pts[i], pts[(i + 1) % n], (pts[(i + 2) % n] if closed or i + 2 < n else pts[-1])
        for j in range(k):
            t = j / k; out.append(tuple(.5 * (2 * b[q] + (c[q] - a[q]) * t + (2 * a[q] - 5 * b[q] + 4 * c[q] - e[q]) * t * t + (3 * b[q] - a[q] - 3 * c[q] + e[q]) * t ** 3) for q in (0, 1)))
    return out
def put(items, x, y, ang=0, s=1): return f'<g transform="translate({x:.2f} {y:.2f}) rotate({ang:.1f}) scale({s:.3f})">{"".join(items)}</g>'
def plate(cx, cy):
    g = [circ(cx, cy, R, CREAM), circ(cx, cy, R - 1.1, 'none', RED, .55), circ(cx, cy, 18.6, mix(.93)), circ(cx, cy, 18.6, 'none', mix(.70), .45)]
    g.append(line([(cx + 17.1 * math.cos(a), cy + 17.1 * math.sin(a)) for a in [math.pi * (1.06 + .40 * i / 20) for i in range(21)]], .5, mix(.62))); return ''.join(g)
def shade(items, dx=.9, dy=1.1): return f'<g transform="translate({dx} {dy})" opacity=".22">{"".join(items)}</g>'
def egg(yolk=True):                                                                          # half a boiled egg
    e = smooth([(0, -5.3), (3.3, -2.6), (4.0, 1.2), (2.6, 4.2), (0, 5.0), (-2.6, 4.2), (-4.0, 1.2), (-3.3, -2.6)]); return [shade([shape(e, INK)]), shape(e, WHITE, INK, .45), circ(0, .9, 2.35, RED), light([d(smooth([(-1.3, .2), (-.5, -.8), (.3, -1.0), (-.4, -.1), (-1.0, .9)], 6))], WHITE)]
def bread(r, seed=1, n=8):                                                                   # a torn piece of a round loaf: crust outside, crumb inside
    q = random.Random(seed); a0, a1 = math.radians(-140), math.radians(-28); arc = [(r * math.cos(a0 + (a1 - a0) * i / 24), r * math.sin(a0 + (a1 - a0) * i / 24)) for i in range(25)]; inner = [(p[0] * .87, p[1] * .87) for p in arc]
    tear = [(arc[-1][0] * (1 - i / n) + q.uniform(-.7, .7), arc[-1][1] * (1 - i / n) + q.uniform(-.7, .7)) for i in range(1, n)] + [(0, 0)] + [(arc[0][0] * i / n + q.uniform(-.7, .7), arc[0][1] * i / n + q.uniform(-.7, .7)) for i in range(1, n)]
    g = [shade([shape(arc + tear, INK)]), shape(arc + tear, mix(.30), INK, .4), shape(inner + [(p[0] * .93, p[1] * .96 - .3) for p in tear], mix(.84))]
    for _ in range(26):
        t, k = q.uniform(a0 + .12, a1 - .12), q.uniform(.22, .80) * r; g.append(f'<ellipse cx="{k * math.cos(t):.2f}" cy="{k * math.sin(t):.2f}" rx="{q.uniform(.25, .75):.2f}" ry="{q.uniform(.2, .5):.2f}" fill="{mix(.62)}"/>')
    return g
def spear(L, seed):                                                                          # one stalk of asparagus, tip up
    q = random.Random(seed); w = 1.25; b = q.uniform(-.8, .8); ax = lambda t: b * math.sin(math.pi * t)
    L_ = [(-w * (1 - .12 * t) + ax(t), -L * .74 * t) for t in [i / 8 for i in range(9)]]; R_ = [(w * (1 - .12 * t) + ax(t), -L * .74 * t) for t in [i / 8 for i in range(9)]]; y = -L * .74
    tip = smooth([(-w * .9, y), (-w * 1.45, y - L * .09), (-w * .95, y - L * .18), (0, y - L * .27), (w * .95, y - L * .18), (w * 1.45, y - L * .09), (w * .9, y)], 8, False); body = L_ + tip + R_[::-1]; g = [shape(body, mix(.20), CREAM, .35)]
    g.append(light([swell([(-.55 + ax(t), -L * .74 * t) for t in [i / 14 for i in range(15)]], [.42] * 15)], mix(.62)))
    for k, t in enumerate((.20, .40, .58)): yy = -L * .74 * t; g.append(shape([(-.8 + ax(t), yy + .9), (.9 + ax(t), yy + .5), (.1 + ax(t), yy - 1.8)], mix(.48)))
    for r_ in range(4): yy = y - L * (.03 + .05 * r_); hw = w * (1.25 - .22 * r_); g += [shape([(-hw, yy + .6), (-.05, yy + .9), (-hw * .45, yy - 1.5)], mix(.52)), shape([(hw, yy + .6), (.05, yy + .9), (hw * .45, yy - 1.5)], mix(.38))]
    return g
def cell(c, r): return CW * c + CW / 2, RH * r + 5.5 + R
def ring(n, ro, amp, seed, k=3, m=120):                                                     # a wavy leaf edge
    q = random.Random(seed); ph = [q.uniform(0, 6.28) for _ in range(4)]; return [((ro + amp * (.55 * math.sin(n * a + ph[0]) + .30 * math.sin((n * 2 + 1) * a + ph[1]) + .18 * math.sin((n * 3 + 2) * a + ph[2]))) * math.cos(a), (ro + amp * (.55 * math.sin(n * a + ph[0]) + .30 * math.sin((n * 2 + 1) * a + ph[1]) + .18 * math.sin((n * 3 + 2) * a + ph[2]))) * math.sin(a)) for a in [6.28319 * i / m for i in range(m)]]
# 1. Friday 5 April: a pound of bread, asparagus and eggs
x, y = cell(2, 0); o.append(plate(x, y)); o.append(put(bread(13.5, 3), x + 8.6, y + 2.0, 24)); st = [put(spear(27 + (i * 7 % 5) * .7, 20 + i), -8.3 + 2.55 * i + 1.1, 0, -6 + 2.0 * i) for i in range(7)]; tie = [line([(-9.2, -8.6), (0, -7.5), (9.4, -8.6)], 1.9, INK), line([(-9.2, -8.6), (0, -7.5), (9.4, -8.6)], 1.3, RED), line([(-9.0, -10.8), (0, -9.7), (9.2, -10.8)], 1.9, INK), line([(-9.0, -10.8), (0, -9.7), (9.2, -10.8)], 1.3, RED)]
o.append(put(st + tie, x - 2.6, y + 13.0, -19, .94)); o.append(put(egg(), x + 8.4, y + 11.6, 28, .95)); o.append(put(egg(), x + 14.4, y + 5.2, 62, .90))
# 2. Sunday 7 April: certain marvellous pancakes
x, y = cell(3, 0); o.append(plate(x, y))
def lace(rmax, a0, a1, seed, n): q = random.Random(seed); return ''.join(f'<ellipse cx="{r_ * math.cos(a):.2f}" cy="{r_ * math.sin(a):.2f}" rx="{s_ * 1.2:.2f}" ry="{s_:.2f}" fill="{mix(c_)}" transform="rotate({q.uniform(0, 180):.0f} {r_ * math.cos(a):.2f} {r_ * math.sin(a):.2f})"/>' for r_, a, s_, c_ in ((rmax * math.sqrt(q.uniform(.02, .86)), q.uniform(a0, a1), q.uniform(.18, .85), q.choice((.40, .48, .56))) for _ in range(n)))
e = ring(5, 15.4, .5, 7); o.append(put([shade([shape(e, INK)]), shape(e, mix(.84), mix(.30), .7), lace(14.6, 0, 6.283, 5, 80)], x - 1.6, y - 2.2))
def fan(r, seed, span=88):                                                                   # one folded in four
    q = random.Random(seed); g = []
    for k, (rr, tn) in enumerate(((r, .60), (r * .955, .88), (r * .91, .66), (r * .865, .90))):
        arc = [(0, 0)] + [((rr + .22 * math.sin(9 * i / 24 + seed + k)) * math.cos(math.radians(-span / 2 + span * i / 24)), (rr + .22 * math.sin(9 * i / 24 + seed + k)) * math.sin(math.radians(-span / 2 + span * i / 24))) for i in range(25)]
        if k == 0: g.append(shade([shape(arc, INK)]))
        g.append(shape(arc, mix(tn), INK, .42))
    a = math.radians(span / 2 - 7); g.append(lace(r * .80, -a, a, seed + 3, 30)); return g
o.append(put(fan(20, 11, 70), x - 14.5, y + 9.0, -16)); o.append(put(fan(19, 12, 70), x - 2.5, y + 16.5, -52))
# 3. Tuesday 7 May: a lamb's heart
x, y = cell(2, 1); o.append(plate(x, y)); o.append(put(bread(12.5, 9), x - 8.0, y + 5.0, -26))
def slice_(seed):                                                                             # a thin slice of dried meat: dark lean, a pale rim and two streaks of fat
    q = random.Random(seed); b = [(6.2 * math.cos(t) * (1 + q.uniform(-.06, .06)), 3.9 * math.sin(t) * (1 + q.uniform(-.08, .08))) for t in [2 * math.pi * i / 11 for i in range(11)]]
    return [shape(smooth(b, 8), redmix(.62), INK, .5), light([swell(smooth([(-4.6, -1.2), (-1.2, -2.0), (3.6, -1.0)], 8, False), [.75 * math.sin(math.pi * (i + .5) / 16) for i in range(16)], .1), swell(smooth([(-3.4, 1.5), (.4, .9), (4.2, 1.5)], 8, False), [.6 * math.sin(math.pi * (i + .5) / 16) for i in range(16)], .1)], mix(.86))]
for i, (dx, dy, an) in enumerate([(-13.6, -5.2, -62), (-9.8, -9.6, -38), (-5.0, -12.9, -16)]): o.append(put([shade(slice_(40 + i)[:1], .7, .9)] + slice_(40 + i), x + dx, y + dy, an, .98))
h = smooth([(-7.6, -7.2), (-10.2, -1.5), (-8.6, 5.2), (-3.6, 11.6), (1.6, 14.2), (5.2, 11.0), (8.9, 4.6), (9.8, -2.2), (7.4, -7.6), (2.0, -9.4), (-3.0, -8.8)], 12); tube = lambda p, w: line(p, w + 1.0, INK) + line(p, w, RED) + line([(q[0] - w * .22, q[1]) for q in p], w * .18, '#e4747a')
def vein(p, w0): return swell(smooth(p, 8, False), [w0 * (1 - .8 * i / (8 * (len(p) - 1))) for i in range(8 * (len(p) - 1))], .05)
o.append(put([shade([shape(h, INK)], 1.2, 1.5), tube([(-3.4, -8), (-4.8, -12.6)], 3.3), tube([(1.6, -8), (1.4, -14.4), (4.4, -16.0)], 3.9), tube([(5.4, -7), (8.0, -11.4)], 2.9), shape(h, RED, INK, .6), light([d(smooth([(-9.0, -3.5), (-6.4, -5.6), (-1.6, -5.2), (3.2, -6.2), (8.6, -4.0), (4.0, -4.3), (-1.2, -3.4), (-6.0, -3.6)], 8))], mix(.86)), light([vein([(-1.6, -3.6), (-1.0, 1.6), (.8, 6.6), (2.4, 11.0)], 1.0), vein([(-1.1, .6), (-4.0, 3.8), (-5.0, 7.4)], .7), vein([(-.2, 4.2), (3.4, 6.2), (5.2, 8.6)], .6), vein([(4.6, -3.8), (5.8, .8), (5.4, 4.4)], .7)], INK), light([swell(smooth([(-8.4, -.6), (-7.8, 2.8), (-5.9, 6.2)], 8, False), [1.1 * math.sin(math.pi * (i + .5) / 16) for i in range(16)], .1)], '#f0b9ba')], x + 3.4, y + 1.6, 14, 1.02))
# 4. Saturday 11 May: ricotta, eggs and artichokes, too much of it
x, y = cell(3, 1); o.append(plate(x, y))
e = smooth([(-11.5, 6.4), (-10.6, -1.5), (-7.2, -7.4), (0, -9.8), (7.2, -7.4), (10.6, -1.5), (11.5, 6.4), (7, 8.6), (0, 9.3), (-7, 8.6)], 12); ribs = [swell(smooth([(u * 3.0, -9.0 + abs(u) * .8), (u * 7.0, -2.0), (u * 9.6, 6.6)], 8, False), [.75 * math.sin(math.pi * (i + 2) / 20) for i in range(16)], .05) for u in (-.82, -.5, -.17, .17, .5, .82)]; rows = [swell(smooth([(-hw, yy), (0, yy + 1.5), (hw, yy)], 10, False), [.55] * 20, .05) for yy, hw in ((-5.2, 7.4), (-1.6, 9.2), (2.2, 10.1), (5.8, 10.6))]
o.append(put([shade([shape(e, INK)], 1.1, 1.3), shape(e, WHITE, INK, .5), light(ribs, mix(.72)), light(rows, mix(.78))], x - 4.6, y - 4.6, 0, 1.02))
def artichoke():                                                                             # a boiled artichoke, cut in two: leaves, heart and choke
    g = []; out = smooth([(-.9, 12.6), (-1.1, 7.6), (-5.6, 5.2), (-7.0, .4), (-5.0, -5.0), (0, -9.6), (5.0, -5.0), (7.0, .4), (5.6, 5.2), (1.1, 7.6), (.9, 12.6)], 8); g += [shade([shape(out, INK)]), shape(out, mix(.24), INK, .4)]
    for k, (s_, tn) in enumerate(((1, .24), (.86, .44), (.72, .30), (.58, .54))):
        for u in ((-1, -.55, .55, 1) if k < 2 else (-.8, 0, .8)): a = u * (1.0 - .12 * k); g.append(put([shape(smooth([(0, 0), (-2.0 * s_, -4.4 * s_), (0, -12.6 * s_), (2.0 * s_, -4.4 * s_)], 8), mix(tn), CREAM, .30)], 0, 4.2, math.degrees(a * .78)))
    g += [shape(smooth([(-4.2, 3.9), (-2.6, .8), (0, -.2), (2.6, .8), (4.2, 3.9), (1.4, 6.6), (-1.4, 6.6)], 8), CREAM, INK, .35), light([swell([(u * .55, 1.0), (u * .95, -2.8)], [.3, .2]) for u in (-2.4, -1.6, -.8, 0, .8, 1.6, 2.4)], RED)]; g += [line([(u * .55, 1.0), (u * 1.0, -3.0)], .32, RED) for u in (-2.6, -1.8, -1.0, -.3, .4, 1.1, 1.9, 2.6)]; return g
o.append(put(artichoke(), x + 11.2, y + 3.2, 24, .92)); o.append(put(artichoke(), x + 1.6, y + 10.2, -62, .86)); o.append(put(egg(), x - 11.0, y + 9.6, -30, .92)); o.append(put(egg(), x - 5.2, y + 15.0, 12, .88))
# 5. Sunday 12 May: no supper
x, y = cell(0, 2); o.append(plate(x, y))
# 6. Sunday 14 July: a bunch of grapes, and nothing else
x, y = cell(1, 2); o.append(plate(x, y)); q = random.Random(14); gr = []
for r_, (n, yy) in enumerate(((3, -7.2), (4, -4.1), (5, -1.0), (4, 2.1), (4, 5.0), (3, 7.9), (2, 10.7), (1, 13.2))):
    for i in range(n): gr.append(((i - (n - 1) / 2) * 4.3 + q.uniform(-.5, .5), yy + q.uniform(-.5, .5)))
leaf = smooth([(0, 1.0), (-4.2, 2.6), (-3.4, -.6), (-8.4, -1.8), (-5.0, -4.4), (-6.8, -8.6), (-2.6, -7.2), (0, -11.2), (2.6, -7.2), (6.8, -8.6), (5.0, -4.4), (8.4, -1.8), (3.4, -.6), (4.2, 2.6)], 8)
g = [shade([circ(a, b, 2.75, INK) for a, b in gr], 1.0, 1.3), put([shade([shape(leaf, INK)]), shape(leaf, RED, INK, .4), line([(0, 1), (0, -9)], .45, CREAM), line([(0, -2), (-5.4, -6.4)], .35, CREAM), line([(0, -2), (5.4, -6.4)], .35, CREAM), line([(0, 0), (-6.2, -1.6)], .35, CREAM), line([(0, 0), (6.2, -1.6)], .35, CREAM)], 4.6, -8.2, 48, .86), line([(0, -6), (-.6, -11.2), (-2.6, -14.6)], 1.9, INK), line([(0, -6), (-.6, -11.2), (-2.6, -14.6)], 1.0, mix(.55))]
for a, b in gr: g += [circ(a, b, 2.75, mix(q.uniform(.07, .17)), CREAM, .32), light([d(smooth([(a - 1.6, b - .3), (a - 1.0, b - 1.5), (a + .1, b - 1.8), (a - .6, b - .9)], 6))], mix(.82))]
o.append(put(g, x - .4, y + .6, 10, 1.02))
# 7. Saturday 26 October: a good cabbage cooked by my own hand
x, y = cell(2, 2); o.append(plate(x, y)); g = []; q = random.Random(26)
def leafc(ang, dist, size, tn, seed):
    r = random.Random(seed); base = []
    for i in range(33): a = math.radians(-118 + 236 * i / 32); rr = size * (1 + .055 * math.sin(i * 1.9 + seed) + .035 * math.sin(i * 3.1)) * (1 - .10 * abs(i - 16) / 16); base.append((rr * math.sin(a) * .92, -rr * math.cos(a) * .80 - size * .18))
    body = smooth(base + [(size * .34, size * .62), (0, size * .78), (-size * .34, size * .62)], 4); v = [swell([(0, size * .7 - size * 1.6 * t) for t in [i / 12 for i in range(13)]], [size * .085 * (1 - .8 * i / 12) for i in range(13)], .05)]
    for s_ in (-1, 1):
        for t, L in ((.15, .55), (.36, .72), (.56, .66), (.74, .44)): y0 = size * .7 - size * 1.6 * t; p = smooth([(0, y0), (s_ * size * L * .55, y0 - size * .24), (s_ * size * L * 1.05, y0 - size * .30)], 6, False); v.append(swell(p, [size * .045 * (1 - .75 * i / len(p)) for i in range(len(p))], .04))
    return put([shape(body, mix(tn), INK, .42), light(v, mix(min(tn + .36, .96)))], dist * math.sin(math.radians(ang)), -dist * math.cos(math.radians(ang)), ang)
g.append(shade([circ(0, 0, 16.6, INK)], 1.2, 1.5))
for i in range(6): g.append(leafc(i * 60 + 8, 7.6, 9.6, (.34, .44, .38, .48, .36, .42)[i], i))
for i in range(5): g.append(leafc(i * 72 + 40, 4.4, 7.8, (.56, .64, .52, .66, .58)[i], 10 + i))
for i in range(4): g.append(leafc(i * 90 + 14, 2.0, 5.8, (.74, .80, .70, .82)[i], 20 + i))
g.append(leafc(30, .3, 3.9, .90, 31)); o.append(put(g, x, y, 0, .98))
# 8. Saturday 30 November: fifty dried figs
x, y = cell(3, 2); o.append(plate(x, y)); q = random.Random(50); g = []; n = 50
for i in range(n):
    r_ = 17.2 * math.sqrt((i + .5) / n); a = i * 2.399963; fx, fy = r_ * math.cos(a), r_ * math.sin(a); tn = q.uniform(.12, .34); f = smooth([(0, -2.9), (.75, -1.5), (1.95, .1), (1.75, 1.7), (0, 2.3), (-1.75, 1.7), (-1.95, .1), (-.75, -1.5)], 6)
    g.append(put([shade([shape(f, INK)], .5, .6), shape(f, mix(tn), CREAM, .28), light([swell([(u, -1.2), (u * 1.7, .4), (u * 1.5, 1.6)], [.12, .22, .10], .05) for u in (-.7, -.1, .5)], mix(tn + .34)), circ(0, 1.75, .32, RED)], fx, fy, q.uniform(0, 360), .98))
assert sum(1 for _ in g) == 50; o.append(put(g, x, y))
open(f'{OUT}/n14-plates.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{INK}"/>{"".join(o)}</svg>'); print(sum(map(len, o)) // 1000, 'kB')
