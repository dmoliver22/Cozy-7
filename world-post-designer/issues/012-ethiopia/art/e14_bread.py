"""Page 14: one round of injera as wide as the page, seen from above, on a red cloth, with a bite gone. Helpings along its lower edge. Usage: python3 -P art/e14_bread.py <out>"""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
RED = '#B5121B'; DARK = '#8f0e16'; W, H = 312, 447; o = []; C = (156, 171); R = 163; rng = random.Random(14)
rect = lambda x, y, w, h, f: shape([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], f)
bites = [(298, 70, 17), (286, 47, 18), (268, 27, 15), (308, 92, 14), (314, 46, 34), (296, 14, 30)]
inside = lambda x, y, m=0: math.hypot(x - C[0], y - C[1]) < R - m and all(math.hypot(x - a, y - b) > r + m for a, b, r in bites)
o.append(rect(0, 0, W, H, RED))
o.append(rect(0, 322, W, 125, INK))
bread = []
def disc(dx, dy, r, f): return circ(C[0] + dx, C[1] + dy, r, f)
mask = '<defs><mask id="bite" maskUnits="userSpaceOnUse" x="-20" y="-20" width="360" height="400"><rect x="-20" y="-20" width="360" height="400" fill="#fff"/>' + ''.join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="#000"/>' for a, b, r in bites) + '</mask></defs>'
o.append(mask)
o.append(f'<g mask="url(#bite)" transform="translate(2.5,3.5)">{circ(C[0], C[1], R, INK)}</g>' .replace('<circle', '<circle fill-opacity=".35"', 1))
o.append(f'<g mask="url(#bite)">{circ(C[0], C[1], R, CREAM)}{circ(C[0], C[1], R - 1.2, "none", mix(.8), 2.2)}</g>')
# the bubbles in the bread: thick at the rim, none where the words are
def quiet(x, y): return (31 < x < 283 and 28 < y < 238) or (66 < x < 246 and y < 258) or (112 < x < 200 and y < 274.5)
mounds = [(C[0] + 128 * math.cos(math.radians(a)), C[1] + 128 * math.sin(math.radians(a))) for a in (151, 120.5, 90, 59.5, 29)]
n = 0; pts = []
while n < 1500 and len(pts) < 9000:
    a, r = rng.uniform(0, 2 * math.pi), R * math.sqrt(rng.uniform(.2, .985)); x, y = C[0] + r * math.cos(a), C[1] + r * math.sin(a); pts.append(1)
    if not inside(x, y, 2.4) or quiet(x, y) or not (3 < x < W - 3): continue
    if any(math.hypot(x - mx, y - my) < 25 for mx, my in mounds): continue
    s = rng.uniform(.45, 1.15); b = rng.uniform(0, math.pi)
    o.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{s * 1.25:.2f}" ry="{s * .8:.2f}" transform="rotate({math.degrees(b):.0f} {x:.1f} {y:.1f})" fill="{mix(rng.choice([.72, .78, .84]))}"/>'); n += 1
def heap(x, y, r, f, seed):                                           # a helping with an uneven edge
    g = random.Random(seed); ph = [g.uniform(0, 6.3) for _ in range(4)]
    return blob([(x + r * (1 + .035 * math.sin(3 * t + ph[0]) + .03 * math.sin(5 * t + ph[1]) + .02 * math.sin(8 * t + ph[2])) * math.cos(t), y + r * (1 + .035 * math.sin(3 * t + ph[0]) + .03 * math.sin(5 * t + ph[1]) + .02 * math.sin(8 * t + ph[2])) * math.sin(t)) for t in [i * math.pi / 18 for i in range(36)]], f)
def grains(x, y, r, n, size, cols, seed, long=1.0):
    g = random.Random(seed); out = []; got = []
    for _ in range(n * 30):
        if len(got) >= n: break
        a, q = g.uniform(0, 6.3), r * math.sqrt(g.random()); u, v = x + q * math.cos(a), y + q * math.sin(a)
        if any(math.hypot(u - p, v - w) < size * 1.75 * (1 + (long - 1) * .5) for p, w in got): continue
        got.append((u, v)); out.append(f'<ellipse cx="{u:.1f}" cy="{v:.1f}" rx="{size * long:.2f}" ry="{size:.2f}" transform="rotate({g.uniform(0, 180):.0f} {u:.1f} {v:.1f})" fill="{g.choice(cols)}"/>')
    return out
m = mounds
o += [heap(*m[0], 23, mix(.2), 1)] + grains(*m[0], 19.5, 150, 1.3, [mix(.38), mix(.3), INK], 1, 2.0)           # greens
o += [heap(*m[1], 23.5, RED, 2)] + grains(*m[1], 20, 150, 1.25, ['#d8747a', DARK, '#cb4048'], 2)                # red lentils
o += [heap(*m[2], 24.5, DARK, 3)] + grains(*m[2], 18, 15, 3.6, [RED, '#a81019'], 3, 1.25)                       # a stew, and an egg in it
ex, ey = m[2]; o += [f'<ellipse cx="{ex - 2}" cy="{ey - 1}" rx="11.5" ry="9" fill="{CREAM}"/>', shape([(ex - 13.5, ey - 1), (ex + 9.5, ey - 1)], 'none'), curve([(ex - 7, ey - 6), (ex - 2, ey - 7.6), (ex + 4, ey - 6)], .7, mix(.8))]
o += [heap(m[3][0] + .8, m[3][1] + 1.4, 24.3, mix(.62), 4), heap(*m[3], 23.5, '#ffffff', 4)] + grains(*m[3], 20.5, 75, 2.0, [mix(.9), mix(.84), CREAM], 4, 1.15)                # fresh cheese, in crumbs
o += [heap(*m[4], 23, '#a81019', 5)] + grains(*m[4], 19.5, 62, 1.95, [RED, '#cb4048', '#d8747a', DARK], 5)     # split peas in a red stew
save('e14-bread', W, H, o)
