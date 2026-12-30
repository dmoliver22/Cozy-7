"""Issue 009 page 2: the trees that were planted, beside the tower that was not. WHICH=seven: seven trees, the first planting of 1977. Otherwise three hundred
trees, each one standing for a hundred thousand: thirty million by 2004 (the Nobel Committee). No species is meant: every tree is a trunk and a crown.
Usage: p02_trees.py out.svg (SIZE=48.67x335, COLS=6)."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, INK, RED
seven = os.environ.get('WHICH') == 'seven'
W, H, o = start('48.67x9' if seven else '48.67x335'); del o[2]
q = random.Random(1977)
def tree(x, y, h, col):                                     # x the foot, y the ground, h the height
    s = h / 6.0; kind = q.random(); top = y - h; r = []
    o.append(f'<path d="M{x-0.28*s:.2f},{y:.2f} L{x-0.17*s:.2f},{y-h*0.55:.2f} H{x+0.17*s:.2f} L{x+0.28*s:.2f},{y:.2f} Z" fill="{col}"/>')
    if kind < 0.45: r = [(0, 1.7, 1.55), (-1.25, 2.5, 1.2), (1.25, 2.4, 1.25), (0, 3.0, 1.3), (-0.6, 1.5, 1.2), (0.7, 1.6, 1.15)]      # round
    elif kind < 0.75: r = [(-1.7, 1.6, 1.0), (-0.6, 1.2, 1.15), (0.6, 1.15, 1.15), (1.7, 1.55, 1.0), (0, 1.9, 1.2)]                    # flat
    else: r = [(0, 1.1, 1.0), (-0.45, 2.1, 1.2), (0.5, 2.2, 1.25), (0, 3.3, 1.45), (-0.8, 3.2, 1.0), (0.85, 3.3, 1.0)]                    # tall
    for dx, dy, rr in r: o.append(f'<circle cx="{x+(dx*1.25+q.uniform(-0.15,0.15))*s:.2f}" cy="{top+(dy+q.uniform(-0.15,0.15))*s:.2f}" r="{rr*s*q.uniform(1.0,1.14):.2f}" fill="{col}"/>')
if seven:
    for i in range(7): tree(3.4 + i * (W - 6.8) / 6, H - 0.3, 7.6, RED)
else:
    C = int(os.environ.get('COLS', 6)); R = 300 // C; assert C * R == 300
    cw, ch = W / C, H / R; h = min(ch * 0.93, cw * 0.86)
    for j in range(R):
        for i in range(C): tree((i + 0.5) * cw + q.uniform(-0.35, 0.35), (j + 1) * ch - 0.25 + q.uniform(-0.25, 0), h * q.uniform(0.9, 1.0), INK)
finish(o, sys.argv[1], 'trees')
