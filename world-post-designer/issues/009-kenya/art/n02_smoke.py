"""Page 2. Fifty-two candles, one for each name on the mothers' list: fifty-one are out and smoking, one still burns ("By the end of the year, all but one of some
fifty political prisoners had been freed", Press, Ripples of Hope, p. 237). Which candle is lit means nothing. n02_smoke.py out.svg"""
import sys, math, random
import numpy as np
W, H, N, LIT = 312.0, 226.0, 52, 36
INK, RED = '#141211', '#B5121B'; rng = np.random.default_rng(52); o = []
def smooth(n, s):                                             # a smooth random curve on [0,1], about unit size
    k = np.arange(n + 1); v = rng.standard_normal(n + 1); t = np.linspace(0, n, 240); i = np.minimum(t.astype(int), n - 1); f = t - i; f = f * f * (3 - 2 * f); return (v[i] * (1 - f) + v[i + 1] * f) * s
BASE = 222.0; step = W / N; t = np.linspace(0, 1, 240)
def air(x, y): return 7.5 * math.sin(x / 47 + y / 31) + 4.5 * math.sin(x / 21 - y / 17 + 1.3) + 9 * math.sin(y / 58 + .4)      # the draught that all of it rises through
tops = []
for i in range(N):
    x = step * (i + .5) + rng.uniform(-.7, .7); h = rng.uniform(9, 30) * (1.15 if i % 3 else .8); w = 3.5; top = BASE - h
    if i == LIT: h = 33; top = BASE - h
    lip = 0.5 + rng.uniform(0, .5); dr = x + rng.choice([-1, 1]) * w * .28; dl = rng.uniform(2, h * .5)
    # the wax: outline, a drip, shading in upright lines on the right side
    o.append(f'<path d="M{x-w/2:.2f},{BASE} V{top+lip:.2f} Q{x-w/2+.2:.2f},{top-.1:.2f} {x-.3:.2f},{top+.35:.2f} Q{x+w/2-.3:.2f},{top-.3:.2f} {x+w/2:.2f},{top+lip*.6:.2f} V{BASE} Z" fill="#fff" stroke="{INK}" stroke-width=".28"/>')
    for q in (.18, .27, .35, .42): o.append(f'<path d="M{x+w*q:.2f},{top+1.4+ (1-q)*3:.2f} V{BASE}" stroke="{INK}" stroke-width="{.10+q*.34:.2f}"/>')
    o.append(f'<path d="M{dr-.35:.2f},{top+.7:.2f} V{top+dl:.2f} a.35,.42 0 0 0 .7,0 V{top+.7:.2f}" fill="#fff" stroke="{INK}" stroke-width=".18"/>')
    o.append(f'<path d="M{x:.2f},{top+.5:.2f} q.1,-1 {rng.uniform(-.5,.5):.2f},-2.1" fill="none" stroke="{INK}" stroke-width=".42" stroke-linecap="round"/>'); tops.append((x, top - 2.0))
for i, (x, y0) in enumerate(tops):
    if i == LIT:
        o.append(f'<path d="M{x:.2f},{y0-12.5:.2f} C{x+1.0:.2f},{y0-8:.2f} {x+3.1:.2f},{y0-4.6:.2f} {x+2.4:.2f},{y0-1.2:.2f} C{x+1.9:.2f},{y0+1.4:.2f} {x-1.9:.2f},{y0+1.4:.2f} {x-2.4:.2f},{y0-1.2:.2f} C{x-3.1:.2f},{y0-4.6:.2f} {x-1.2:.2f},{y0-8:.2f} {x:.2f},{y0-12.5:.2f} Z" fill="{RED}"/>'); continue
    rise = min(y0 - 1, rng.uniform(150, 215)); a = smooth(5, 1) * 3.2 + smooth(11, 1) * 1.3; b = smooth(7, 1); w0 = smooth(9, 1); n = 9
    ys = y0 - rise * t; grow = np.clip(t / .55, 0, 1) ** 1.6; early = np.clip(t / .12, 0, 1)
    cx = np.array([x + (air(x, y) - air(x, y0)) * g for y, g in zip(ys, grow)]) + a * grow
    half = (.25 + 4.2 * grow) * np.sin(w0 * 1.5 + t * 7 + i) + b * grow * .9                                                   # half the width of the ribbon: it twists, so it changes sign
    for j in range(n):
        u = -1 + 2 * j / (n - 1); end = int(240 * (1 - .30 * abs(u) ** 1.5 * rng.uniform(.4, 1.1))) - int(rng.uniform(0, 26))
        px = cx + half * u + .35 * np.sin(t * 19 + j) * grow; k = range(0, max(20, end), 3); sw = .11 + .13 * (1 - abs(u))
        # drawn in three lengths so that it thins as it rises
        ks = list(k); cut = [0, len(ks) // 3, 2 * len(ks) // 3, len(ks)]
        for c, f in zip(range(3), (1.15, .8, .5)):
            s = ks[cut[c]:cut[c + 1] + 1]
            if len(s) < 2: continue
            o.append(f'<polyline points="{" ".join(f"{px[m]:.1f},{ys[m]:.1f}" for m in s)}" fill="none" stroke="{INK}" stroke-width="{sw*f:.2f}"/>')
o.append(f'<path d="M0,{BASE} H{W}" stroke="{INK}" stroke-width=".5"/>')
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W:g} {H:g}">' + ''.join(o) + '</svg>'); print(len(o), 'marks; candles', N)
