"""Page 14: what goes into No. 606, counted out: twenty rosogollas and four Lady Cannings in a dish, with slivers of almond and pistachio and raisins coming down. Drawn for this issue. Usage: python3 -P art/n14_sweets.py <out>"""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
W, H, R, RED_ = 296, 206, 20.1, '#B5121B'; rnd = random.Random(606)
o, balls = [], []
base = 176
for j, n in enumerate((7, 6, 5, 4, 2)):
    for i in range(n): balls.append((W / 2 + (i - (n - 1) / 2) * 2 * R - (R if n == 2 else 0), base - j * R * 1.732, j, i))  # the top two lie in the hollows, half a place to the left
brown = {(0, 2), (1, 4), (2, 1), (3, 3)}
def ball(x, y, b, n):
    c = f'b{n}'; main, shade, pore = (mix(.27), mix(.17), mix(.12)) if b else ('#ffffff', mix(.86), mix(.74)); k = [circ(x, y, R - .35, main)]
    k.append(f'<path d="M{x-R:.2f} {y:.2f} A{R} {R} 0 0 0 {x+R:.2f} {y:.2f} A{R*1.12:.2f} {R*.93:.2f} 0 0 1 {x-R:.2f} {y:.2f}Z" fill="{shade}" transform="rotate(-28 {x:.2f} {y:.2f})"/>')
    for _ in range(15 if b else 11):
        a, q = rnd.uniform(0, 6.283), R * .86 * math.sqrt(rnd.random()); k.append(circ(x + q * math.cos(a), y + q * math.sin(a), rnd.uniform(.25, .7), pore if not b or rnd.random() < .5 else mix(.9)))
    k.append(f'<path d="M{x-R*.66:.2f} {y-R*.2:.2f} Q{x-R*.56:.2f} {y-R*.62:.2f} {x-R*.14:.2f} {y-R*.7:.2f}" fill="none" stroke="{mix(.62) if b else mix(.93)}" stroke-width="2.2" stroke-linecap="round"/>')
    if b: k.append(circ(x, y, R - .7, 'none', mix(.5), .7))
    return f'<g>{"".join(k)}</g>'
for n, (x, y, j, i) in enumerate(balls): o.append(ball(x, y, (j, i) in brown, n))
def clear(x, y, m): return all(math.hypot(x - a, y - b) > R + m for a, b, _, _ in balls) and y < 168
n, near = 0, []
while n < 60:                                                  # coming down
    x, y = rnd.uniform(5, W - 5), rnd.uniform(4, 160)
    if not clear(x, y, 5) or any(math.hypot(x - a, y - b) < 9.4 for a, b in near): continue
    near.append((x, y))
    kind, a = rnd.choice('aappr'), rnd.uniform(0, 180); n += 1
    if kind == 'r': o.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="3.1" ry="2.1" fill="{RED_}" transform="rotate({a:.0f} {x:.1f} {y:.1f})"/>')
    else: o.append(f'<path d="M{x-4.2:.1f} {y:.1f} Q{x:.1f} {y-1.9:.1f} {x+4.2:.1f} {y:.1f} Q{x:.1f} {y+1.1:.1f} {x-4.2:.1f} {y:.1f}Z" fill="{mix(.96) if kind == "a" else mix(.52)}" transform="rotate({a:.0f} {x:.1f} {y:.1f})"/>')
dish = smooth([(0, 176), (6, 190), (24, 200), (62, 204), (148, 205), (234, 204), (272, 200), (290, 190), (296, 176)], 10, False)
o += [shape(dish + [(0, 176)], RED_), line([(1.6, 177), (294.4, 177)], 3.2, CREAM), line(smooth([(13, 188), (34, 194.6), (80, 197.6), (148, 198.4), (216, 197.6), (262, 194.6), (283, 188)], 10, False), .8, CREAM)]
save('n14-sweets', W, 208, o); print(len(balls), 'sweets', len(brown), 'brown')
