"""Issue 009 page 7: the words of the silver bowl, 30 January 1899, set in a spiral that is read from the rim inwards. The words are Patterson's
own copy (The Man-Eaters of Tsavo, 1907, pp. 103-104 [page images]); the shape is the paper's: we have not seen the bowl.
Usage: p07_bowl.py out.svg (SIZE=101.33x101.33)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL
from typeset import width
W, H, o = start('101.33x101.33'); del o[2]
C = W / 2
S = ('SIR,—We, your Overseer, Timekeepers, Mistaris and Workmen, present you with this bowl as a token of our gratitude to you for your bravery in '
     'killing two man-eating lions at great risk to your own life, thereby saving us from the fate of being devoured by these terrible monsters who '
     'nightly broke into our tents and took our fellow-workers from our side. In presenting you with this bowl, we all add our prayers for your long life, '
     'happiness and prosperity. We shall ever remain, Sir, Your grateful servants, Baboo PURSHOTAM HURJEE PURMAR, Overseer and Clerk of Works, on behalf of your Workmen.')
for r, c in ((C - 0.4, INK), (C - 1.4, SAND)): o.append(f'<circle cx="{C}" cy="{C}" r="{r:.2f}" fill="{c}"/>')
r0, r1, turns = C - 6.6, 17.5, 5.0
def pt(t): r = r0 + (r1 - r0) * t; a = -math.pi / 2 + 2 * math.pi * turns * t; return C + r * math.cos(a), C + r * math.sin(a)
pts = [pt(i / 1600) for i in range(1601)]
L = sum(math.dist(pts[i], pts[i + 1]) for i in range(1600))
sz = 4.0
while width(S, sz, 'Newsreader', 400) > L * 0.985: sz -= 0.02
ls = (L * 0.985 - width(S, sz, 'Newsreader', 400)) / len(S)
gap = (r0 - r1) / turns
o.append(f'<path id="sp" d="M{" L".join(f"{x:.2f},{y:.2f}" for x, y in pts)}" fill="none"/>')
off = [(C + (math.dist(p, (C, C)) - gap * 0.30) * (p[0] - C) / math.dist(p, (C, C)), C + (math.dist(p, (C, C)) - gap * 0.30) * (p[1] - C) / math.dist(p, (C, C))) for p in pts]
o.append(f'<path d="M{" L".join(f"{x:.2f},{y:.2f}" for x, y in off)}" fill="none" stroke="{RED}" stroke-width="0.3"/>')
o.append(f'<text font-family="Newsreader" font-size="{sz:.2f}" fill="{INK}" letter-spacing="{ls:.3f}"><textPath href="#sp">{S}</textPath></text>')
o.append(f'<circle cx="{C}" cy="{C}" r="13.0" fill="{INK}"/>')
text(o, C, C - 2.6, 'Dated at Tsavo,', 3.2, 'middle', 'Newsreader', 400, '#fff', True); text(o, C, C + 1.9, 'January 30,', 3.2, 'middle', 'Newsreader', 400, '#fff', True); text(o, C, C + 8.2, '1899', 6.4, 'middle', 'Oswald', 600, '#fff')
print('size', round(sz, 2), 'gap', round(gap, 2)); finish(o, sys.argv[1], 'bowl')
