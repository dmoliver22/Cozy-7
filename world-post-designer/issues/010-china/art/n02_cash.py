"""A few hundred cash, spilled at actual size (21 mm: between the 19.4 and 22.2 mm of museum coins of the reign). Drawn by The World Post. python3 -P n02_cash.py out.svg"""
import sys, math, random; sys.path.insert(0, __file__.rsplit('/', 1)[0] or '.')
from brush import put
random.seed(1879); W, H, D = 312, 196, 21.0; R = D / 2
def coin(name, k):
    a, b, c, d = name   # top, bottom, right, left
    s = 6.0; ink = '#e6dcc6'
    g = f'<circle r="{R}" fill="url(#m{k})"/><circle r="{R-.18}" fill="none" stroke="#6b665c" stroke-width=".28"/><circle r="{R-1.25}" fill="none" stroke="#d3cbbb" stroke-width=".42"/><circle r="{R-1.62}" fill="none" stroke="#000" stroke-width=".25" opacity=".7"/>'
    g += '<rect x="-2.75" y="-2.75" width="5.5" height="5.5" fill="none" stroke="#d3cbbb" stroke-width=".55"/><rect x="-2.4" y="-2.4" width="4.8" height="4.8" fill="#050505"/>'
    for ch, x, y in ((a, 0, -5.75), (b, 0, 5.75), (c, 5.75, 0), (d, -5.75, 0)):
        g += put(ch, x - s / 2 + .12, y - s / 2 + .16, s, '#000', 'wen') + put(ch, x - s / 2, y - s / 2, s, ink, 'wen')
    return g
names = ['光緒通寶', '同治通寶', '道光通寶', '乾隆通寶', '嘉慶通寶']
defs = ''.join(f'<radialGradient id="m{k}" cx=".35" cy=".3" r=".85"><stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="#0c0b0a"/></radialGradient>' for k, (a, b) in enumerate([('#57524a', '#2b2824'), ('#4a463f', '#23201d'), ('#645e54', '#322e2a'), ('#3f3b35', '#1d1b18'), ('#5b564d', '#2a2723')]))
defs += ''.join(f'<g id="c{k}">{coin(n, k)}</g>' for k, n in enumerate(names))
# a spill: thick in the middle, thinning to the edges
pts = []
N = 300; tries = 0
while len(pts) < N and tries < 200000:
    tries += 1
    x, y = random.gauss(150, 82), random.gauss(98, 47)
    if not (R + 1 < x < W - R - 1 and R + 1 < y < H - R - 1): continue
    near = [math.hypot(x - a, y - b) for a, b in pts]
    dens = math.exp(-((x - 150) / 120) ** 2 - ((y - 98) / 74) ** 2)
    if near and min(near) < 3.5 + 13 * (1 - dens): continue
    pts.append((x, y))
print(len(pts), 'coins')
out = ''
for x, y in pts:
    k = random.choices(range(5), [5, 4, 4, 3, 3])[0]; a = random.uniform(0, 360)
    out += f'<circle cx="{x+.9:.2f}" cy="{y+1.2:.2f}" r="{R+.25}" fill="#000" opacity=".38"/><use href="#c{k}" transform="translate({x:.2f} {y:.2f}) rotate({a:.0f})"/>'
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><defs>{defs}</defs>{out}</svg>')
