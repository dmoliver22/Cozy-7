"""Issue 009 page 1: fifty-two candles, one for each name on the list that the mothers took to the Attorney General on 28 February
1992 (KBC, 9 March 1992, FBIS-AFR-92-047). They lit one for each prisoner that night (Press 2015, p. 236: "approximately fifty").
Usage: p01_candles.py out.svg (SIZE=312x20)."""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, INK, RED
W, H, o = start('312x20'); del o[2]
r = random.Random(28); N = 52; p = W / N
for i in range(N):
    x = p * (i + 0.5); h = 6.2 + r.random() * 4.6; w = 2.3 + r.random() * 0.5; y = H - h
    o.append(f'<path d="M{x-w/2:.2f},{H} V{y+0.5:.2f} Q{x-w/2:.2f},{y:.2f} {x-w/2+0.5:.2f},{y:.2f} H{x+w/2-0.4:.2f} Q{x+w/2:.2f},{y:.2f} {x+w/2:.2f},{y+0.5:.2f} V{H} Z" fill="{INK}"/>')
    o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{x:.2f}" y2="{y-1.0:.2f}" stroke="{INK}" stroke-width="0.35"/>')
    l = r.uniform(-0.35, 0.35); f = 4.2 + r.random() * 1.2; b = y - 0.7
    o.append(f'<path d="M{x:.2f},{b:.2f} C{x-1.45:.2f},{b-0.6:.2f} {x-1.1+l:.2f},{b-f*0.6:.2f} {x+l*1.6:.2f},{b-f:.2f} C{x+1.1+l:.2f},{b-f*0.6:.2f} {x+1.45:.2f},{b-0.6:.2f} {x:.2f},{b:.2f} Z" fill="{RED}"/>')
finish(o, sys.argv[1], 'candles')
