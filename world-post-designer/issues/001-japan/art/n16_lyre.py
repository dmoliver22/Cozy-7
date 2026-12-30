"""Page 16: a sheet of papyrus with frayed edges, and a Greek lyre with seven strings, both drawn by us.   python3 -I n16_lyre.py <images>"""
import sys, math, random
O = sys.argv[1]; K, C, R = '#141211', '#faf4e6', '#B5121B'; r = random.Random(119)
W, H = 312, 218; o = []; walk = lambda n, a, s: [v for v in (lambda x: [x.__setitem__(0, max(-a, min(a, x[0]*.86 + r.uniform(-s, s)))) or x[0] for _ in range(n)])([0])]
def edge():
    p = []; n = 150; t = walk(n, 1.6, .9); p += [(3 + (W-6)*i/(n-1), 2.6 + t[i]) for i in range(n)]
    n = 110; t = walk(n, 2.2, 1.3); p += [(W - 3.2 + t[i], 3 + (H-6)*i/(n-1)) for i in range(n)]
    n = 150; t = walk(n, 1.6, .9); p += [(W - 3 - (W-6)*i/(n-1), H - 2.8 + t[i]) for i in range(n)]
    n = 110; t = walk(n, 2.2, 1.3); p += [(3.2 + t[i], H - 3 - (H-6)*i/(n-1)) for i in range(n)]
    return p
d = lambda p, z='': 'M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in p) + z
E = edge(); o.append(f'<path d="{d([(x+.9, y+1.2) for x, y in E], "Z")}" fill="{K}"/><path d="{d(E, "Z")}" fill="{C}" stroke="{K}" stroke-width=".5"/><clipPath id="s"><path d="{d(E, "Z")}"/></clipPath><g clip-path="url(#s)">')
y = 3
while y < H:                                                                               # strips of reed, side by side, with their fibres
    a = r.uniform(0, 6); o.append(f'<path d="{d([(x, y + .5*math.sin(x/60 + a) + .16*math.sin(x/11 + 2*a)) for x in range(0, W + 1, 4)])}" fill="none" stroke="#d9d3c6" stroke-width="{r.choice((.18, .3, .5))}"/>'); y += r.uniform(.9, 2.7)
x = 4
while x < W: o.append(f'<path d="M{x:.1f} 0 V{H}" stroke="#e7e1d3" stroke-width="{r.choice((.2, .35))}"/>'); x += r.uniform(3, 9)
for _ in range(60): x, y = r.uniform(4, W-4), r.uniform(4, H-4); o.append(f'<path d="M{x:.1f} {y:.1f} h{r.uniform(3, 14):.1f}" stroke="#a59e92" stroke-width=".22"/>')
o.append('</g>')
for _ in range(70):                                                                        # loose fibres at the two cut sides
    s = r.random() < .5; x, y = (3.4, W - 3.4)[s], r.uniform(5, H-5); o.append(f'<path d="M{x:.1f} {y:.1f} l{(1 if s else -1)*r.uniform(1, 3):.1f} {r.uniform(-.7, .7):.1f}" stroke="{K}" stroke-width=".22"/>')
open(O + '/n16-papyrus.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*6}" height="{H*6}">{"".join(o)}</svg>')
W, H = 92, 190; o = []; X = W/2
arm = lambda s: f'M{X+s*17:.1f} 128 C{X+s*30} 112 {X+s*41} 92 {X+s*41} 66 C{X+s*41} 48 {X+s*27} 42 {X+s*25} 26 C{X+s*24.4} 19 {X+s*27} 12 {X+s*31} 8 L{X+s*35} 11 C{X+s*31.5} 15 {X+s*30} 20 {X+s*30.6} 26 C{X+s*32.6} 39 {X+s*45.4} 47 {X+s*45.4} 67 C{X+s*45.4} 96 {X+s*34} 118 {X+s*26} 136 Z'
o.append(f'<path d="{arm(1)} {arm(-1)}" fill="{K}"/>')
o.append(f'<path d="M{X-32} 142 C{X-32} 124 {X-17} 116 {X} 116 C{X+17} 116 {X+32} 124 {X+32} 142 C{X+32} 166 {X+17} 184 {X} 184 C{X-17} 184 {X-32} 166 {X-32} 142 Z" fill="{K}"/><path d="M{X-28} 142 C{X-28} 127 {X-15} 120 {X} 120 C{X+15} 120 {X+28} 127 {X+28} 142 C{X+28} 163 {X+15} 180 {X} 180 C{X-15} 180 {X-28} 163 {X-28} 142 Z" fill="#fff" stroke="{C}" stroke-width=".8"/>')
for i in range(26): a = i/26*2*math.pi; o.append(f'<circle cx="{X+25.4*math.cos(a):.2f}" cy="{150+26.6*math.sin(a)*(1.02 if math.sin(a)>0 else .98):.2f}" r=".7" fill="{K}"/>')
o.append(f'<rect x="{X-37}" y="27" width="74" height="5.2" rx="2.6" fill="{K}"/>')
for i in range(7):
    x0, x1 = X - 16.5 + i*5.5, X - 9 + i*3; o.append(f'<path d="M{x0:.2f} 29 L{x1:.2f} 160 L{X-6+i*2:.2f} 175" fill="none" stroke="{R}" stroke-width=".95" stroke-linejoin="round"/><rect x="{x0-1.7:.2f}" y="25" width="3.4" height="9.4" rx="1.4" fill="{K}" stroke="{C}" stroke-width=".5"/>')
o.append(f'<path d="M{X-13} 162 L{X-11} 157.6 H{X+11} L{X+13} 162 Z" fill="{K}"/><path d="M{X-8.4} 173 H{X+8.4} L{X+6.4} 178.6 H{X-6.4} Z" fill="{K}"/>')
open(O + '/n16-lyre.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*12}" height="{H*12}">{"".join(o)}</svg>')
