"""Issue 008 · page 2: the crowd in Princes Park, Delhi, on the evening of 15 August 1947: one small figure for every thousand people.
Campbell-Johnson, Mission with Mountbatten (1951), diary for 15 August, p. 160: the planners expected "some thirty thousand", "the numbers
were nearer three hundred thousand"; "approximately six Indians to a chair"; Mountbatten could not reach the flagpole; as the flag went up
light rain began to fall and a rainbow appeared. The scene is a diagram, not a likeness: the counts are exact (300 figures, 30 of them red),
the park, the pole and the bow are not to scale. The rainbow is drawn in the paper's own colours. The flag is a line drawing."""
import math, random, sys
from common import *
W, H, o = start('206.67x91.5')
o[2] = ''
random.seed(1947)
cx, G = W / 2, 38.0                                      # the pole; the back row's ground line
# the bow, in the paper's colours, and the rain
for k, c in enumerate([RED, PINK, SAND, CLAY, GRAVEL, PALE, SOFT]):
    r = 92 - k * 2.6
    o.append(f'<path d="M{cx - r:.2f},{G + 60:.2f} A{r:.2f},{r * 0.98:.2f} 0 0 1 {cx + r:.2f},{G + 60:.2f}" fill="none" stroke="{c}" stroke-width="2.7"/>')
for _ in range(150):
    x, y = random.uniform(2, W - 2), random.uniform(9, G + 2)
    o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{x - 0.7:.2f}" y2="{y + 2.4:.2f}" stroke="{PALE}" stroke-width="0.2"/>')
# the ground
o.append(f'<path d="M0,{G + 2} Q{cx},{G - 5} {W},{G + 2} L{W},{H} L0,{H} Z" fill="{CRUMB}"/>')
# the pole and the flag
top = 5.0
o.append(f'<line x1="{cx}" y1="{top}" x2="{cx}" y2="{G + 13}" stroke="{INK}" stroke-width="0.9"/><circle cx="{cx}" cy="{top - 0.6}" r="1.0" fill="{INK}"/>')
fw, fh, fy = 21.0, 14.0, top + 1.2
def edge(y): return f'M{cx + 0.4},{y:.2f} C{cx + 7},{y - 1.7:.2f} {cx + 13},{y + 1.7:.2f} {cx + fw},{y:.2f}'
o.append(f'<path d="{edge(fy)} L{cx + fw},{fy + fh} C{cx + 13},{fy + fh + 1.7:.2f} {cx + 7},{fy + fh - 1.7:.2f} {cx + 0.4},{fy + fh} Z" fill="#fff" stroke="{INK}" stroke-width="0.45"/>')
for f in (1/3, 2/3): o.append(f'<path d="{edge(fy + fh * f)}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
wx, wy = cx + fw / 2, fy + fh / 2
o.append(f'<circle cx="{wx}" cy="{wy}" r="1.95" fill="none" stroke="{INK}" stroke-width="0.3"/>')
for i in range(24):
    a = 2 * math.pi * i / 24
    o.append(f'<line x1="{wx}" y1="{wy}" x2="{wx + 1.95 * math.cos(a):.2f}" y2="{wy + 1.95 * math.sin(a):.2f}" stroke="{INK}" stroke-width="0.12"/>')
# three hundred figures, in rows that grow toward the front; the thirty nearest the pole are red
rows = [(26, 0.62), (31, 0.72), (34, 0.82), (37, 0.92), (41, 1.0), (43, 1.08), (44, 1.16), (44, 1.24)]
assert sum(n for n, _ in rows) == 300
figs = []; y = G + 4.5
for r, (n, s) in enumerate(rows):
    margin = 24 - 3.1 * r
    step = (W - 2 * margin) / (n - 1)
    for i in range(n):
        x = margin + step * i + random.uniform(-0.5, 0.5)
        yy = y + random.uniform(-0.5, 0.5) + 1.8 * ((x - cx) / cx) ** 2
        figs.append((x, yy, s))
    y += 3.6 + 2.3 * s
near = sorted(figs, key=lambda f: math.hypot((f[0] - cx) / 1.7, (f[1] - (G + 22))))[:30]
for x, yy, s in sorted(figs, key=lambda f: f[1]):
    c = RED if (x, yy, s) in near else INK
    o.append(f'<path d="M{x - 1.25*s:.2f},{yy + 4.4*s:.2f} Q{x - 1.35*s:.2f},{yy + 0.5*s:.2f} {x:.2f},{yy + 0.4*s:.2f} Q{x + 1.35*s:.2f},{yy + 0.5*s:.2f} {x + 1.25*s:.2f},{yy + 4.4*s:.2f} Z" fill="{c}" stroke="{CRUMB}" stroke-width="0.18"/>'
             f'<circle cx="{x:.2f}" cy="{yy - 0.75*s:.2f}" r="{0.98*s:.2f}" fill="{c}" stroke="{CRUMB}" stroke-width="0.18"/>')
print('front row at', round(y, 1), 'of', H, 'red', len(near), file=sys.stderr)
# the words
text(o, 1, 6.6, 'ONE FIGURE, ONE THOUSAND PEOPLE', 3.3, 'start', fam='Oswald', weight=700, ls=0.5, halo='#fff', hw=1.2)
text(o, 1, 11.6, 'Princes Park, Delhi, on the evening of 15 August', 3.2, 'start', italic=True, fill=SOFT, halo='#fff', hw=1.2)
text(o, 1, 21.4, '30,000', 8.0, 'start', fam='Oswald', weight=700, fill=RED, halo='#fff', hw=1.4)
text(o, 1, 25.8, 'expected, in red', 3.4, 'start', italic=True, halo='#fff', hw=1.2)
text(o, W - 1, 10.4, '300,000', 11.0, 'end', fam='Oswald', weight=700, halo='#fff', hw=1.4)
text(o, W - 1, 15.4, 'or close to it, came', 3.4, 'end', italic=True, halo='#fff', hw=1.2)
finish(o, sys.argv[1], 'p02_crowd')
