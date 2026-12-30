"""Page 2. Fifty-two candles in the dark, one for each name on the mothers' list: cut like a woodblock, cream and one red on black. 312 x 186 mm. n02_candles.py out.svg"""
import sys, math
import numpy as np
rng = np.random.default_rng(1992); W, H = 312.0, 186.0; INK, RED, CREAM = '#141211', '#B5121B', '#faf4e6'; back, front = [], []
ROWS = [(12, 34, .34), (11, 50, .46), (10, 71, .64), (8, 101, .92), (6, 143, 1.38), (5, 203, 2.1)]; assert sum(r[0] for r in ROWS) == 52
pt = lambda P: ' '.join(f'{x:.2f},{y:.2f}' for x, y in P)
# places first, the nearest row first: each candle stands where it hides no flame in front of it, and no body covers a flame behind
C = []
for ri in range(len(ROWS) - 1, -1, -1):
    n, gy, s = ROWS[ri]; step = W / n
    for i in range(n):
        best = None
        for _ in range(60):
            x = step * (i + .5) + rng.uniform(-.44, .44) * step; g = gy + rng.uniform(-3, 3) * s * 1.3; w = 7.6 * s * rng.uniform(.92, 1.1); h = w * rng.uniform(2.7, 4.6); t = g - h; fh = w * rng.uniform(1.9, 2.3); fy = t - w * .20; cy = fy - fh * .36; e = min(x - w * 1.6, W - w * 1.6 - x)
            m = min([9.0] + [max(abs(x - c['x']) / (c['w'] * .62 + w * .5), (c['cy'] - c['fh'] * .75 - cy) / (fh * .7) if cy < c['cy'] else 0) for c in C] + [np.hypot(x - c['x'], cy - c['cy']) / (1.5 * (w + c['w'])) for c in C]) + min(0, e) * 9
            if best is None or m > best[0]: best = (m, dict(ri=ri, s=s, x=x, g=g, w=w, h=h, t=t, fh=fh, fy=fy, cy=cy))
        C.append(best[1])
for c in C:                                                    # the light: red strokes that run out from each flame, thin away, and stop where the light of the next one begins
    x, cy, w = c['x'], c['cy'], c['w']; m = int(30 + 8 * c['s']); o_ = [(d['x'], d['cy'], d['w']) for d in C if d is not c]; ox, oy, ow = np.array(o_).T
    for k in range(m):
        a = 2 * math.pi * (k + .5) / m + rng.uniform(-.02, .02); ux, uy = math.cos(a), math.sin(a); r0 = w * 1.25 * rng.uniform(.98, 1.10) * (1 + .18 * abs(uy)); r1 = w * 3.1 * rng.uniform(.74, 1.12); r = np.linspace(r0, r1, 40); px, py = x + ux * r, cy + uy * r
        mine = np.hypot(px - x, py - cy) / w; near = (np.hypot(px[:, None] - ox, py[:, None] - oy) / ow).min(1); bad = np.nonzero(near < mine + .35)[0]
        if len(bad): r1 = r[max(bad[0] - 1, 0)]
        if r1 - r0 < w * .22 or .34 < (a % (2 * math.pi)) / math.pi < .66: continue
        th = .060 * w * rng.uniform(.8, 1.2); back.append(f'M{x+ux*r0-uy*th:.2f},{cy+uy*r0+ux*th:.2f}L{x+ux*r1:.2f},{cy+uy*r1:.2f}L{x+ux*r0+uy*th:.2f},{cy+uy*r0-ux*th:.2f}Z')
for c in sorted(C, key=lambda c: c['ri']):
        ri, s, x, g, w, h, t, fh, fy, cy = (c[k] for k in ('ri', 's', 'x', 'g', 'w', 'h', 't', 'fh', 'fy', 'cy')); lean = rng.uniform(-.10, .10); fw = w * .40
        q = w / 2; top = [(x - q, t + .10 * w), (x - q * .55, t - .02 * w), (x, t + .07 * w), (x + q * .5, t + .01 * w), (x + q, t + .13 * w)]
        o = f'<path d="M{pt(top)}L{x+q:.2f},{g:.2f}Q{x:.2f},{g+.34*w:.2f} {x-q:.2f},{g:.2f}Z" fill="{CREAM}" stroke="{INK}" stroke-width="{.16*w**.6:.2f}"/>'
        lines = []                                              # the turned side: strokes that lengthen towards the edge
        for k in range(max(3, int(w / 1.25))):
            u = q * (.97 - .115 * k * (6.2 / max(w, 6.2)) ** .5); y0 = t + w * (.34 + .28 * k + rng.uniform(0, .25)); y1 = g + .30 * w * math.sqrt(max(0, 1 - (u / q) ** 2)) * .5 - w * rng.uniform(0, .18); ww = .060 * w * (1 - .09 * k)
            if y1 - y0 > w * .3 and ww > .06: lines.append(f'M{x+u-ww/2:.2f},{y0:.2f}L{x+u+ww/2:.2f},{(y0+y1)/2:.2f}L{x+u:.2f},{y1:.2f}L{x+u-ww:.2f},{(y0+y1)/2:.2f}Z')
        for k in range(max(1, int(w / 3.2))):
            u = -q * (.93 - .14 * k); y0 = t + w * (.9 + .7 * k); y1 = g - w * (.1 + .3 * k); ww = .045 * w
            if y1 - y0 > w * .4: lines.append(f'M{x+u:.2f},{y0:.2f}L{x+u+ww/2:.2f},{(y0+y1)/2:.2f}L{x+u:.2f},{y1:.2f}L{x+u-ww/2:.2f},{(y0+y1)/2:.2f}Z')
        o += f'<path d="{"".join(lines)}" fill="{INK}"/>'
        if s > .6:                                              # a run of wax
            dx = rng.choice([-1, 1]) * q * rng.uniform(.25, .5); L_ = h * rng.uniform(.18, .42); r = .085 * w
            o += f'<path d="M{x+dx-r:.2f},{t+.06*w:.2f}L{x+dx-r*.7:.2f},{t+L_:.2f}a{r:.2f},{r*1.25:.2f} 0 1 0 {r*1.4:.2f},0L{x+dx+r:.2f},{t+.06*w:.2f}" fill="{CREAM}" stroke="{INK}" stroke-width="{.045*w:.2f}"/>'
        tipx = x + lean * fh; F = f'M{x:.2f},{fy+.10*fh:.2f}C{x-fw*1.25:.2f},{fy+.02*fh:.2f} {x-fw*.95:.2f},{fy-.42*fh:.2f} {tipx:.2f},{fy-fh:.2f}C{x+fw*1.0:.2f},{fy-.46*fh:.2f} {x+fw*1.25:.2f},{fy+.02*fh:.2f} {x:.2f},{fy+.10*fh:.2f}Z'
        o += f'<path d="M{x:.2f},{t+.05*w:.2f}L{x+.02*w:.2f},{fy-.12*fh:.2f}" stroke="{CREAM}" stroke-width="{.09*w:.2f}"/><path d="{F}" fill="{CREAM}" stroke="{INK}" stroke-width="{.10*w**.7:.2f}"/>'
        o += f'<path d="M{x:.2f},{fy+.02*fh:.2f}C{x-fw*.42:.2f},{fy-.05*fh:.2f} {x-fw*.34:.2f},{fy-.26*fh:.2f} {x+(tipx-x)*.4:.2f},{fy-.44*fh:.2f}C{x+fw*.36:.2f},{fy-.26*fh:.2f} {x+fw*.42:.2f},{fy-.05*fh:.2f} {x:.2f},{fy+.02*fh:.2f}Z" fill="{RED}"/>'
        front.append((ri, o))
body = f'<path d="{"".join(back)}" fill="{RED}"/>' + ''.join(p for r, p in front)
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:g}mm" height="{H:g}mm" viewBox="0 0 {W:g} {H:g}"><rect width="{W:g}" height="{H:g}" fill="{INK}"/>{body}</svg>'); print(len(front), 'candles')
