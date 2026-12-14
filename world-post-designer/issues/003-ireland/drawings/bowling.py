"""A score of road bowling: the butt, the thrower, the road shower with his sop of grass, and the bowl lofted over the bend.
Default 101.33 x 86 mm; env SIZE=WxH.  python3 -I bowling.py out.svg"""
import sys, os, math, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
random.seed(3)
W, H, o = start('101.33x86')
t = lambda *a, **k: text(o, *a, **k)
# the road: a cubic from the near foreground up and away round a bend to the right
C = [(47.0, 86.0), (49.0, 54.0), (60.0, 50.0), (96.0, 30.0)]
def bez(p, s):
    u = 1 - s
    return (u**3*p[0][0] + 3*u*u*s*p[1][0] + 3*u*s*s*p[2][0] + s**3*p[3][0], u**3*p[0][1] + 3*u*u*s*p[1][1] + 3*u*s*s*p[2][1] + s**3*p[3][1])
def width(s): return 12.5 * (1 - s) ** 1.6 + 2.2          # half width: wide near, narrow far
N = 60
pts = [bez(C, i / N) for i in range(N + 1)]
left, right = [], []
for i, (x, y) in enumerate(pts):
    x0, y0 = pts[max(i - 1, 0)]; x1, y1 = pts[min(i + 1, N)]
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
    w = width(i / N)
    left.append((x + nx * w, y + ny * w)); right.append((x - nx * w, y - ny * w))
# far hills and a few trees first, so the road and hedges sit in front
o.append(f'<path d="M0.3,36 C14,28 30,32 44,27 C58,22 70,28 84,22 C92,19 97,22 101,20" fill="none" stroke="{PALE}" stroke-width="0.35"/>')
o.append(f'<path d="M0.3,40.5 C12,36 24,38 36,35.5" fill="none" stroke="{PALE}" stroke-width="0.3"/>')
for tx, ty, tr in ((12, 34, 2.6), (17, 35.5, 2.0), (66, 29, 1.8), (70, 28.2, 2.3), (90, 25.5, 1.4)):
    o.append(f'<line x1="{tx}" y1="{ty+tr*1.6:.2f}" x2="{tx}" y2="{ty}" stroke="{INK}" stroke-width="0.35"/>')
    o.append(f'<ellipse cx="{tx}" cy="{ty}" rx="{tr}" ry="{tr*1.15:.2f}" fill="{SAND}" stroke="{INK}" stroke-width="0.35"/>')
# the road surface, then the verges as hedges: bumps whose size shrinks with distance
o.append(f'<path d="M{P(left)} L{P(right[::-1])} Z" fill="#fff" stroke="none"/>')
def hedge(edge, side):
    for i in range(0, N, 2):
        x, y = edge[i]; s = i / N
        r = 2.6 * (1 - s) ** 1.3 + 0.5
        xa, ya = edge[max(i - 1, 0)]; xb, yb = edge[min(i + 1, N)]
        dx, dy = xb - xa, yb - ya; L = math.hypot(dx, dy); nx, ny = -dy / L * side, dx / L * side
        cx, cy = x + nx * r * 0.9, y + ny * r * 0.9
        o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{SAND}" stroke="{INK}" stroke-width="0.3"/>')
        for k in range(3):
            a = random.uniform(0, 2 * math.pi); rr = random.uniform(0.2, 0.8) * r
            o.append(f'<path d="M{cx+math.cos(a)*rr:.2f},{cy+math.sin(a)*rr:.2f} l{random.uniform(-0.6,0.6)*r:.2f},{random.uniform(-0.6,0.6)*r:.2f}" fill="none" stroke="{INK}" stroke-width="0.2"/>')
hedge(left, 1); hedge(right, -1)
o.append(f'<path d="M{P(left)}" fill="none" stroke="{INK}" stroke-width="0.4"/>')
o.append(f'<path d="M{P(right)}" fill="none" stroke="{INK}" stroke-width="0.4"/>')
# the butt: a chalk line across the road where the last bowl stopped
i_butt = 10
bl, br = left[i_butt], right[i_butt]
o.append(f'<line x1="{bl[0]+1.5:.2f}" y1="{bl[1]:.2f}" x2="{br[0]-1.5:.2f}" y2="{br[1]:.2f}" stroke="{INK}" stroke-width="0.5" stroke-dasharray="1.6 0.8"/>')
bm = ((bl[0] + br[0]) / 2, (bl[1] + br[1]) / 2)
# figures
def person(x, yf, h, lean=0.0, arms=None, legs=None, stroke=0.45):
    """a stick figure of height h with its feet at (x, yf)"""
    hx = x + lean * h * 0.3
    o.append(f'<circle cx="{hx:.2f}" cy="{yf-h+h*0.08:.2f}" r="{h*0.08:.2f}" fill="#fff" stroke="{INK}" stroke-width="{stroke}"/>')
    neck = (hx, yf - h + h * 0.16); hip = (x + lean * h * 0.1, yf - h * 0.48)
    o.append(f'<line x1="{neck[0]:.2f}" y1="{neck[1]:.2f}" x2="{hip[0]:.2f}" y2="{hip[1]:.2f}" stroke="{INK}" stroke-width="{stroke*1.6}"/>')
    for ddx, ddy in (legs or ((-0.16, 0), (0.16, 0))):
        o.append(f'<line x1="{hip[0]:.2f}" y1="{hip[1]:.2f}" x2="{hip[0]+ddx*h:.2f}" y2="{hip[1]+h*0.48+ddy*h:.2f}" stroke="{INK}" stroke-width="{stroke*1.3}"/>')
    sh = (neck[0], neck[1] + h * 0.06)
    for ddx, ddy in (arms or ((-0.14, 0.22), (0.14, 0.22))):
        o.append(f'<line x1="{sh[0]:.2f}" y1="{sh[1]:.2f}" x2="{sh[0]+ddx*h:.2f}" y2="{sh[1]+ddy*h:.2f}" stroke="{INK}" stroke-width="{stroke*1.3}"/>')
    return sh
# the thrower, running up to the butt with the bowl swung behind him
tx, ty, th = 51.0, 80.5, 16.0
sh = person(tx, ty, th, lean=0.35, arms=((-0.30, 0.30), (0.26, -0.02)), legs=((0.28, 0), (-0.26, -0.03)))
bowl = (sh[0] - 0.30 * th, sh[1] + 0.30 * th)
o.append(f'<circle cx="{bowl[0]:.2f}" cy="{bowl[1]:.2f}" r="1.25" fill="{INK}"/>')
# the road shower, further up, bent over the line, dropping the sop
rx, ry, rh = 59.0, 57.0, 9.0
person(rx, ry, rh, lean=0.55, arms=((0.30, 0.40), (0.05, 0.35)), legs=((-0.1, 0), (0.12, 0)), stroke=0.4)
sop = (rx + 0.55 * rh * 0.3 + 0.30 * rh + 0.5, ry - 0.5)
for k in range(6):
    o.append(f'<line x1="{sop[0]:.2f}" y1="{sop[1]+0.6:.2f}" x2="{sop[0]+random.uniform(-1.3,1.3):.2f}" y2="{sop[1]-random.uniform(0.8,2.0):.2f}" stroke="{INK}" stroke-width="0.3"/>')
# followers along the hedge, far up the road
for fx, fy, fh in ((68.0, 47.5, 5.6), (70.6, 47.0, 5.2), (74.5, 45.0, 4.8), (77.0, 44.6, 4.4), (87.0, 37.8, 3.4), (89.2, 37.4, 3.2)):
    person(fx, fy, fh, arms=((-0.12, 0.24), (0.12, 0.24)), legs=((-0.1, 0), (0.1, 0)), stroke=0.3)
# the flight of the bowl: from the hand, high over the bend, landing on the road beyond it
land = bez(C, 0.93)
o.append(f'<path d="M{bowl[0]:.2f},{bowl[1]:.2f} Q{64:.2f},{-6:.2f} {land[0]:.2f},{land[1]:.2f}" fill="none" stroke="{RED}" stroke-width="0.5" stroke-dasharray="1.6 1.0"/>')
o.append(f'<circle cx="{land[0]:.2f}" cy="{land[1]:.2f}" r="0.8" fill="{RED}"/>')
# labels
t(4.0, 50.0, 'THE BOWL', 2.4, 'start', 'Oswald', 500, RED, ls=0.6)
t(4.0, 52.8, '28 ounces of iron, thrown', 1.9, 'start', italic=True, fill=SOFT)
t(4.0, 55.3, 'underarm at a run and lofted,', 1.9, 'start', italic=True, fill=SOFT)
t(4.0, 57.8, 'never rolled', 1.9, 'start', italic=True, fill=SOFT)
o.append(f'<line x1="{bowl[0]-1.4:.2f}" y1="{bowl[1]-0.8:.2f}" x2="18.0" y2="58.8" stroke="{RED}" stroke-width="0.3"/>')
t(4.0, 66.5, 'THE BUTT', 2.4, 'start', 'Oswald', 500, RED, ls=0.6)
t(4.0, 69.3, 'where the last bowl stopped;', 1.9, 'start', italic=True, fill=SOFT)
t(4.0, 71.8, 'the next throw is made', 1.9, 'start', italic=True, fill=SOFT)
t(4.0, 74.3, 'from behind this line', 1.9, 'start', italic=True, fill=SOFT)
near = min(bl, br, key=lambda p: p[0])
o.append(f'<line x1="{near[0]+2.5:.2f}" y1="{near[1]-0.2:.2f}" x2="22.0" y2="75.3" stroke="{RED}" stroke-width="0.3"/>')
t(69.0, 66.0, 'THE ROAD SHOWER', 2.4, 'start', 'Oswald', 500, RED, ls=0.6)
t(69.0, 68.8, 'stands up the road and drops', 1.9, 'start', italic=True, fill=SOFT)
t(69.0, 71.3, 'a sop of grass where the', 1.9, 'start', italic=True, fill=SOFT)
t(69.0, 73.8, 'bowl should pitch', 1.9, 'start', italic=True, fill=SOFT)
o.append(f'<line x1="{sop[0]+0.5:.2f}" y1="{sop[1]+0.8:.2f}" x2="71.0" y2="64.3" stroke="{RED}" stroke-width="0.3"/>')
t(58.0, 8.5, 'LOFTED OVER THE BEND', 2.4, 'start', 'Oswald', 500, RED, ls=0.6)
t(58.0, 11.3, 'a good throw sails the corner and runs on', 1.9, 'start', italic=True, fill=SOFT)
t(58.0, 13.8, 'down the far straight; the fewest throws wins', 1.9, 'start', italic=True, fill=SOFT)
t(W - 4, H - 2.8, 'Drawn for this issue; not to scale.', 1.7, 'end', italic=True, fill=PALE)
finish(o, sys.argv[1], 'bowling')
