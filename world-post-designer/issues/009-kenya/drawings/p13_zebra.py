"""Issue 009 page 13, standby for the portrait of Kipchoge Keino: zebra stripes, for the father who caught one by the tail. A pattern, not an animal.
Usage: p13_zebra.py out.svg (SIZE=206.67x178)."""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, INK, CRUMB
W, H, o = start('206.67x178'); del o[2]; o[1] = f'<rect width="{W}" height="{H}" fill="#ffffff"/>'
r = random.Random(7); P = 13.5
def warp(x, y): return 11 * math.sin(y / 41 + 0.6) + 5.5 * math.sin(y / 17 + x / 60) + 7 * math.sin(x / 47 + y / 90)
ph = [(r.uniform(0, 6.28), r.uniform(0, 6.28), r.uniform(0.8, 1.2)) for _ in range(40)]
for i in range(-4, 26):
    a, b, k = ph[i + 4]; L, R = [], []; x0 = -30 + i * P
    for j in range(0, 95):
        y = -4 + j * 2; x = x0 + warp(x0, y) + y * 0.16
        t = P * 0.27 * k * (1 + 0.42 * math.sin(y / 23 + a) + 0.2 * math.sin(y / 9.5 + b))
        L.append(f'{x-t:.2f},{y}'); R.append(f'{x+t:.2f},{y}')
    o.append(f'<path d="M{" L".join(L)} L{" L".join(reversed(R))} Z" fill="{INK}"/>')
finish(o, sys.argv[1], 'zebra')
