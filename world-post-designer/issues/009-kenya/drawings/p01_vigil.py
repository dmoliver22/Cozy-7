"""Issue 009 page 1, standby for the portrait of Wangari Maathai: the fifty-two candles in the dark, as the park might have looked from where the mothers sat.
One for each name on the list (KBC, 9 March 1992, FBIS-AFR-92-047; they lit one for each prisoner: Press 2015, p. 236). WHICH=lap: the small picture beside the runner's teaser, a bend of the track and a gold disc.
Usage: p01_vigil.py out.svg (SIZE=154x341)."""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, INK, RED, PINK, SAND, CLAY, GRAVEL, SOFT, PALE
if os.environ.get('WHICH') == 'lap':
    W, H, o = start('29x40'); o[:] = o[:2]; o[1] = f'<rect width="{W}" height="{H}" fill="{RED}"/>'
    for i in range(9):
        r = 34 - 3.1 * i
        o.append(f'<path d="M-2,{H+2} V{H-4} A{r},{r} 0 0 1 {r-2:.2f},{H-4-r:.2f} H{W+2}" transform="translate({3.1*i:.2f} 0)" fill="none" stroke="#fff" stroke-width="0.45"/>')
    o.append(f'<path d="M9.5,-1 L14.5,14 L19.5,-1" fill="none" stroke="{INK}" stroke-width="3"/><circle cx="14.5" cy="20" r="7.6" fill="{SAND}" stroke="{INK}" stroke-width="1"/><circle cx="14.5" cy="20" r="5.4" fill="none" stroke="{INK}" stroke-width="0.5"/>')
    finish(o, sys.argv[1], 'lap'); raise SystemExit
W, H, o = start('154x341'); del o[2]; o[1] = f'<rect width="{W}" height="{H}" fill="{INK}"/>'
o.append(f'<defs><radialGradient id="g"><stop offset="0" stop-color="{RED}" stop-opacity="0.62"/><stop offset="0.35" stop-color="{RED}" stop-opacity="0.24"/><stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient></defs>')
r = random.Random(1992)
rows = ((10, 126, 0.40), (10, 146, 0.54), (9, 171, 0.74), (8, 204, 1.0), (8, 250, 1.36), (7, 322, 1.95))     # how many, the ground line, the scale: 52 in all
assert sum(n for n, _, _ in rows) == 52
glow, wax = [], []
for n, gy, s in rows:
    step = W / n
    for i in range(n):
        x = step * (i + 0.5) + r.uniform(-0.16, 0.16) * step; g = gy + r.uniform(-3.2, 3.2) * s * 1.4
        h = (15 + 24 * r.random()) * s; w = (4.6 + r.random() * 1.0) * s; y = g - h
        glow.append(f'<circle cx="{x:.2f}" cy="{y-5*s:.2f}" r="{27*s:.2f}" fill="url(#g)" opacity="{0.45 + 0.28 * s:.2f}"/>')
        col = '#ffffff' if s > 1.5 else SAND if s > 0.9 else CLAY if s > 0.6 else GRAVEL
        b = [f'<ellipse cx="{x:.2f}" cy="{g:.2f}" rx="{w*1.15:.2f}" ry="{w*0.34:.2f}" fill="{SOFT}"/>']
        b.append(f'<path d="M{x-w/2:.2f},{g:.2f} V{y+0.6*s:.2f} Q{x-w/2:.2f},{y-0.2*s:.2f} {x:.2f},{y+0.5*s:.2f} Q{x+w/2:.2f},{y-0.4*s:.2f} {x+w/2:.2f},{y+0.7*s:.2f} V{g:.2f} A{w/2:.2f},{w*0.16:.2f} 0 0 1 {x-w/2:.2f},{g:.2f} Z" fill="{col}"/>')
        b.append(f'<rect x="{x+w*0.18:.2f}" y="{y+1.2*s:.2f}" width="{w*0.32:.2f}" height="{h-1.6*s:.2f}" fill="{PALE}" opacity="0.55"/>')
        if r.random() < 0.6: b.append(f'<path d="M{x-w/2-0.35*s:.2f},{y+1.0*s:.2f} v{h*r.uniform(0.2,0.5):.2f} a{0.62*s:.2f},{0.8*s:.2f} 0 0 0 {1.24*s:.2f},0 v-{h*0.18:.2f} Z" fill="{col}"/>')
        b.append(f'<line x1="{x:.2f}" y1="{y+0.5*s:.2f}" x2="{x:.2f}" y2="{y-1.9*s:.2f}" stroke="{SOFT}" stroke-width="{0.6*s:.2f}"/>')
        l = r.uniform(-0.7, 0.7) * s; f = (9.4 + r.random() * 3) * s; q = y - 1.1 * s
        def flame(k, c, up=0): return (f'<path d="M{x:.2f},{q-up:.2f} C{x-3.1*k*s:.2f},{q-up-1.4*k*s:.2f} {x-2.3*k*s+l:.2f},{q-up-f*0.6*k:.2f} {x+l*1.6:.2f},{q-up-f*k:.2f} '
                                       f'C{x+2.3*k*s+l:.2f},{q-up-f*0.6*k:.2f} {x+3.1*k*s:.2f},{q-up-1.4*k*s:.2f} {x:.2f},{q-up:.2f} Z" fill="{c}"/>')
        b += [flame(1, RED), flame(0.56, PINK, 0.5 * s), flame(0.28, '#ffffff', 0.7 * s)]
        wax.append((g, ''.join(b)))
o += glow + [b for _, b in sorted(wax, key=lambda t: t[0])]
finish(o, sys.argv[1], 'vigil')
