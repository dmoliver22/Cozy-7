"""Page 14: Shiki's lunch of 15 October 1900 on its plain wooden tray, seen from above (rice, raw bonito, sweet-potato miso soup, one mouthful of brandy) and what was left of two pears.
Drawn by us from his own words.   python3 -I n14_tray.py <images>"""
import sys, math, random
O = sys.argv[1]; K, C, R, W = '#141211', '#faf4e6', '#B5121B', '#ffffff'; r = random.Random(1900); o = []; D = []
def P(p, fill='none', st=None, w=.3, cl=True, x=''): o.append(f'<path d="M{" L".join(f"{a:.2f} {b:.2f}" for a, b in p)}{" Z" if cl else ""}" fill="{fill}"' + (f' stroke="{st}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if st else '') + f' {x}/>')
def ci(x, y, q, f, st=None, w=.3): o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{q:.2f}" fill="{f}"' + (f' stroke="{st}" stroke-width="{w}"' if st else '') + '/>')
def blob(x, y, a, b, rot=0, n=40, j=.04, ph=0): c, s = math.cos(rot), math.sin(rot); return [(x + (a*q*math.cos(t))*c - (b*q*math.sin(t))*s, y + (a*q*math.cos(t))*s + (b*q*math.sin(t))*c) for t in [i*2*math.pi/n for i in range(n)] for q in [1 + j*math.sin(3*t+ph) + j*.6*math.sin(5*t+2*ph)]]
TW, TH = 312, 118
o.append(f'<rect x="0" y="0" width="{TW}" height="{TH}" rx="4" fill="{K}"/><rect x="1.2" y="1.2" width="{TW-2.4}" height="{TH-2.4}" rx="3" fill="{C}"/><rect x="6" y="6" width="{TW-12}" height="{TH-12}" rx="1.5" fill="{C}" stroke="{K}" stroke-width=".9"/>')
for a, b in (((1.6, 1.6), (6, 6)), ((TW-1.6, 1.6), (TW-6, 6)), ((1.6, TH-1.6), (6, TH-6)), ((TW-1.6, TH-1.6), (TW-6, TH-6))): P([a, b], st=K, w=.7, cl=False)
kn = [(196, 26, 5), (52, 100, 4), (276, 92, 4.5)]                                         # plain wood: the grain runs the long way and goes round the knots
y = 8.5
while y < TH - 7:
    pts = []
    for x in range(8, TW - 7, 2):
        yy = y + 1.1*math.sin(x/47 + y/9) + .5*math.sin(x/19 + y)
        for kx, ky, kr in kn:
            d = math.exp(-((x-kx)/26)**2); s = 1 if y >= ky else -1; yy += s * kr * 1.25 * d * math.exp(-abs(y-ky)/9)
        pts.append((x, yy))
    P([p for p in pts if 7 < p[1] < TH-7], st='#8f8981', w=r.choice([.14, .2, .3]), cl=False); y += r.uniform(1.5, 3.1)
for kx, ky, kr in kn: P(blob(kx, ky, kr*.95, kr*.6), fill='#8f8981'); P(blob(kx, ky, kr*.5, kr*.3), fill=K)
def shadow(x, y, q): o.append(f'<clipPath id="c{int(x)}"><circle cx="{x+2.2}" cy="{y+2.6}" r="{q}"/></clipPath><g clip-path="url(#c{int(x)})">'); [P([(x-q-4, y-q+i*.9), (x+q+6, y-q+i*.9)], st=K, w=.42, cl=False) for i in range(int(2.4*q/.9)+8)]; o.append('</g>')
# rice, in a black bowl
x, y, q = 56, 59, 43; shadow(x, y, q); ci(x, y, q, K); ci(x, y, q-1.3, K, C, .5); ci(x, y, q-6, W)
o.append(f'<clipPath id="rice"><circle cx="{x}" cy="{y}" r="{q-6}"/></clipPath><g clip-path="url(#rice)">')
gr = []; t = 0
while len(gr) < 560 and t < 60000:
    t += 1; a, d = r.uniform(0, 6.283), (q-6)*math.sqrt(r.random()); gx, gy = x+d*math.cos(a), y+d*math.sin(a)
    if all((gx-u)**2+(gy-v)**2 > 5.2 for u, v in gr): gr.append((gx, gy))
for gx, gy in gr: P(blob(gx, gy, 1.95, .98, r.uniform(0, 3.14), 16, .05, r.uniform(0, 6)), fill=W, st=K, w=.24)
o.append('</g>')
# soup, in a red bowl
x, y, q = 156, 59, 43; shadow(x, y, q); ci(x, y, q, R); ci(x, y, q-1.4, R, C, .5); ci(x, y, q-6, C, K, .5)
o.append(f'<clipPath id="soup"><circle cx="{x}" cy="{y}" r="{q-6.3}"/></clipPath><g clip-path="url(#soup)">')
for i in range(46):                                                                        # the clouds that miso makes
    a, d = r.uniform(0, 6.28), (q-8)*math.sqrt(r.random()); cx, cy, s = x+d*math.cos(a), y+d*math.sin(a), r.uniform(2, 6)
    for z in range(3): P([(cx+(s-z*1.1)*(1+.12*math.sin(3*t+i))*math.cos(t), cy+(s-z*1.1)*.72*(1+.10*math.cos(4*t+i))*math.sin(t)) for t in [i+j*.12 for j in range(int(r.uniform(16, 42)))]], st='#8f8981', w=.3, cl=False)
for cx, cy, s in ((143, 44, 10.4), (166, 41, 9.4), (177, 62, 10), (159, 66, 10.8), (140, 71, 9), (166, 86, 8.6)):
    P(blob(cx+.9, cy+1.1, s, s*.93, .3, 44, .025, cx), fill=K); P(blob(cx, cy, s, s*.93, .3, 44, .025, cx), fill=R); P(blob(cx, cy, s-1.3, s*.93-1.3, .3, 44, .025, cx), fill=W)
    for _ in range(26): a, d = r.uniform(0, 6.28), (s-3)*math.sqrt(r.random()); ux, uy = cx+d*math.cos(a), cy+d*math.sin(a); P([(ux, uy), (ux+math.cos(a)*1.1, uy+math.sin(a)*1.1)], st='#8f8981', w=.26, cl=False)
o.append('</g>')
# bonito, on a white plate
x, y, q = 254, 53, 38; shadow(x, y, q); ci(x, y, q, W, K, .9); ci(x, y, q-5, W, K, .35); ci(x, y, q-6.2, W, K, .18)
for i in range(7):
    cx, cy, a = x-17+i*5.8, y+1.5*math.sin(i*1.3), 1.18+.03*i; L = 21-abs(i-3)*.8; u, v = math.cos(a), math.sin(a); n = (-v, u)
    f = lambda s, w: (cx+u*L*s+n[0]*w, cy+v*L*s+n[1]*w)
    out = [f(-1+2*t/20, -5.2*(1-abs(-1+2*t/20)**5*.55)) for t in range(21)]+[f(1-2*t/20, 5.2*(1-abs(1-2*t/20)**5*.55)) for t in range(21)]
    P([(a_+.9, b_+1) for a_, b_ in out], fill=K); P(out, fill=R, st=K, w=.3)
    for w in (-3.1, -1.1, .9): P([f(-.8+1.6*t/12, w+.5*math.sin(t*.7+i)) for t in range(13)], st=C, w=.34, cl=False)
    P([f(-.93+1.86*t/20, 4.3*(1-abs(-.93+1.86*t/20)**5*.5)) for t in range(21)], st=K, w=1.5, cl=False)
# chopsticks
for i in (0, 1): P([(206, 103.2+i*4.4), (300, 101.6+i*4.6), (300, 103.8+i*4.6), (206, 104.4+i*4.4)], fill=K)
open(O + '/n14-tray.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {TW} {TH}" width="{TW*6}" height="{TH*6}">{"".join(o)}</svg>')
