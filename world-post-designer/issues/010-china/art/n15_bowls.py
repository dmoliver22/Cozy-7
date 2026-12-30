"""Sixty-five bowls in one leaning tower: fifteen for meat (black), twenty for soup (red), thirty for rice (cream). They can be counted. python3 art/n15_bowls.py images/n15-bowls.svg"""
import sys, numpy as np
from shapely.geometry import Polygon
from shapely.ops import unary_union
W, H = 108, 447; TILT = .30; CP, SP = np.cos(TILT), np.sin(TILT)
CREAM, INK, RED = '#faf4e6', '#141211', '#b5121b'
K = {'meat': dict(R=43, h=17, f=17, p=6.35, k=.62), 'soup': dict(R=35.5, h=21, f=13.5, p=6.45, k=.55), 'rice': dict(R=28.5, h=22.5, f=10.5, p=6.3, k=.5)}
seq = ['meat'] * 15 + ['soup'] * 20 + ['rice'] * 30; rg = np.random.default_rng(65)
a = np.linspace(0, np.pi, 150); P = lambda p: 'M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in p) + 'Z'
def rad(b, z): return b['f'] + (b['R'] - b['f']) * np.clip(z / b['h'], 0, 1) ** b['k']
def pt(r, z, t): return np.column_stack([r * np.cos(t), -z * CP + r * np.sin(t) * SP])
def front(kind):
    b = K[kind]; zs = np.linspace(0, b['h'], 40); rs = rad(b, zs)
    rim = pt(b['R'], b['h'], a)                                                       # right to left along the front of the rim
    left = np.column_stack([-rs[::-1], -zs[::-1] * CP]); foot = pt(b['f'], -1.6, a[::-1]); right = np.column_stack([rs, -zs * CP])
    full = np.linspace(0, 2 * np.pi, 120, endpoint=False); disc = [Polygon(pt(b['f'], -1.6, full)), Polygon(pt(b['f'], 0, full))] + [Polygon(pt(r_, z_, full)) for z_, r_ in zip(np.linspace(0, b['h'], 90)[1:], rad(b, np.linspace(0, b['h'], 90))[1:])]
    solid = unary_union([unary_union([u, v]).convex_hull for u, v in zip(disc, disc[1:])]).difference(Polygon(pt(b['R'], b['h'], full)).buffer(.03))       # the whole outside of the bowl, less its mouth
    solid = max(getattr(solid, 'geoms', [solid]), key=lambda g: g.area); body = np.array(solid.exterior.coords)[:-1]; ground, line = {'meat': (INK, CREAM), 'soup': (RED, CREAM), 'rice': (CREAM, INK)}[kind]
    o = [f'<path fill="{ground}" stroke="{INK}" stroke-width=".3" d="{P(body)}"/>']; d = []; step = .78
    for z in np.arange(b['h'] - 1.15, .3, -step):
        r = float(rad(b, z)); lit = np.exp(-((a - 2.12) / .52) ** 2) * .9 + np.exp(-((a - .55) / .30) ** 2) * .34 + .05        # light from the left; a second one on the right edge
        depth = (b['h'] - z) / b['h']; v = lit * (1 - .25 * depth)
        w = step * CP * (np.clip(v - .12, 0, 1) * 1.02 if kind != 'rice' else np.clip(.74 - v * 1.05, 0, 1) * .92)
        c = pt(r, z, a); on = w > .05; i = 0
        while i < len(a):
            if not on[i]: i += 1; continue
            j = i
            while j + 1 < len(a) and on[j + 1]: j += 1
            if j - i > 3:
                q = c[i:j + 1]; ww = np.maximum(w[i:j + 1], .09); m = len(q); ww = ww * np.clip(np.minimum(np.arange(m), np.arange(m)[::-1]) / 5 + .1, 0, 1)
                d.append(P(np.vstack([q - np.column_stack([0 * ww, ww / 2]), (q + np.column_stack([0 * ww, ww / 2]))[::-1]])))
            i = j + 1
    o.append(f'<path fill="{line}" d="{"".join(d)}"/>')
    # the rim: a clean edge, and on the rice bowls a painted red line
    r1, r2 = pt(b['R'], b['h'], a), pt(rad(b, b['h'] - .85), b['h'] - .85, a)[::-1]; o.append(f'<path fill="{CREAM}" d="{P(np.vstack([r1, r2]))}"/><path fill="none" stroke="{INK}" stroke-width=".26" d="{P(r1)[:-1]}"/><path fill="none" stroke="{INK}" stroke-width=".2" d="{P(r2)[:-1]}"/>')
    if kind == 'rice':
        q1, q2 = pt(rad(b, b['h'] - 2.0), b['h'] - 2.0, a), pt(rad(b, b['h'] - 2.75), b['h'] - 2.75, a)[::-1]; o.append(f'<path fill="{RED}" d="{P(np.vstack([q1, q2]))}"/>')
    return ''.join(o)
def inside(kind):
    b = K[kind]; t = np.linspace(0, 2 * np.pi, 160); e = pt(b['R'], b['h'], t); i_ = pt(b['R'] - .9, b['h'], t); o = [f'<path fill="{CREAM}" stroke="{INK}" stroke-width=".3" d="{P(e)}"/><path fill="{CREAM}" stroke="{INK}" stroke-width=".22" d="{P(i_)}"/>']; d = []
    tt = np.linspace(np.pi * 1.02, np.pi * 1.98, 110)
    for z in np.arange(1.0, b['h'] * .92, .75):
        r = float(rad(b, b['h'] - z)) - .9; c = pt(r, b['h'] - z, tt); fr = b['R'] - .9; yf = -b['h'] * CP + np.sqrt(np.clip(1 - (c[:, 0] / fr) ** 2, 0, 1)) * fr * SP
        v = .34 + .030 * z + .30 * np.cos(tt - np.pi * 1.98); w = np.clip(v, .1, .8) * .62; ok = c[:, 1] + w / 2 < yf - .15
        if ok.sum() > 4: q = c[ok]; ww = w[ok]; d.append(P(np.vstack([q - np.column_stack([0 * ww, ww / 2]), (q + np.column_stack([0 * ww, ww / 2]))[::-1]])))
    return ''.join(o) + f'<path fill="{INK}" d="{"".join(d)}"/>'
F = {k: front(k) for k in K}; G = {k: inside(k) for k in K}
pos = []; y = H - 11.5; x = 52.0; n = len(seq)
for i, k in enumerate(seq):
    s = i / n; lean = 9.5 * np.sin(s * 7.4 + .4) * s ** .85 + 15 * s ** 3.2; x_ = 47 + lean + rg.uniform(-1.1, 1.1) * (.4 + s); ds = .01; f = lambda s: 9.5 * np.sin(s * 7.4 + .4) * s ** .85 + 15 * s ** 3.2
    ang = np.degrees(np.arctan((f(s + ds) - f(s)) / (ds * n * 6.35))) * .9 + rg.uniform(-1.6, 1.6)
    pos.append((x_, y, ang, k)); y -= K[k]['p'] * CP * (1.0 if i + 1 < n and seq[i + 1] == k else 1.12)
defs = ''.join(f'<g id="f{k}">{F[k]}</g><g id="i{k}">{G[k]}</g>' for k in K)
use = lambda pre, p: f'<use href="#{pre}{p[3]}" transform="translate({p[0]:.2f} {p[1]:.2f}) rotate({p[2]:.2f})"/>'
body = ''.join(use('i', p) for p in pos) + ''.join(use('f', p) for p in pos[::-1])
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm"><defs>{defs}</defs>{body}</svg>')
print('top', round(pos[-1][1] - 22.5 - 9, 1), 'x', min(p[0] - K[p[3]]['R'] for p in pos), max(p[0] + K[p[3]]['R'] for p in pos), {k: seq.count(k) for k in K})
