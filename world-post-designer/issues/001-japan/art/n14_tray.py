"""Page 14: Shiki's lunch of 15 October 1900 on its plain wooden tray, seen from above (the third bowl of rice, half eaten; sweet-potato miso soup; raw bonito; one mouthful of brandy) and the two pears he peeled afterwards.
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
# rice, in a black bowl: he had two and a half, so this one is half gone
x, y, q = 50, 60, 41; shadow(x, y, q); ci(x, y, q, K); ci(x, y, q-1.3, K, C, .5); ci(x, y, q-5.5, R); 
for a0, a1, qq in ((3.7, 4.7, q-9), (3.9, 4.45, q-12)): P([(x+qq*math.cos(a0+(a1-a0)*i/20), y+qq*math.sin(a0+(a1-a0)*i/20)) for i in range(21)], st=C, w=.8, cl=False)
edge = lambda gx: y - 6 + (gx - x)*.42 + 2.6*math.sin(gx*.31) + 1.4*math.sin(gx*.83)          # the front of the rice, as the chopsticks left it
gr = []; tt = 0
while len(gr) < 420 and tt < 60000:
    tt += 1; a, d = r.uniform(0, 6.283), (q-6.4)*math.sqrt(r.random()); gx, gy = x+d*math.cos(a), y+d*math.sin(a)
    if gy > edge(gx) and all((gx-u)**2+(gy-v)**2 > 4.7 for u, v in gr): gr.append((gx, gy))
o.append(f'<clipPath id="rice"><circle cx="{x}" cy="{y}" r="{q-5.7}"/></clipPath><g clip-path="url(#rice)">'); P([(gx/2, edge(gx/2)) for gx in range(2*x-90, 2*x+91)] + [(x+50, y+50), (x-50, y+50)], fill=K, x='transform="translate(.8 -1)"'); P([(gx/2, edge(gx/2)) for gx in range(2*x-90, 2*x+91)] + [(x+50, y+50), (x-50, y+50)], fill=W)
for gx, gy in gr + [(38, 41), (62, 40), (57, 33)]: P(blob(gx, gy, 1.95, .98, r.uniform(0, 3.14), 16, .05, r.uniform(0, 6)), fill=W, st=K, w=.24)
o.append('</g>')
# soup, in a red bowl
x, y, q = 140, 60, 41; shadow(x, y, q); ci(x, y, q, R); ci(x, y, q-1.4, R, C, .5); ci(x, y, q-6, C, K, .5)
o.append(f'<clipPath id="soup"><circle cx="{x}" cy="{y}" r="{q-6.3}"/></clipPath><g clip-path="url(#soup)">')
for i in range(46):                                                                        # the clouds that miso makes
    a, d = r.uniform(0, 6.28), (q-8)*math.sqrt(r.random()); cx, cy, s = x+d*math.cos(a), y+d*math.sin(a), r.uniform(2, 6)
    for z in range(3): P([(cx+(s-z*1.1)*(1+.12*math.sin(3*t+i))*math.cos(t), cy+(s-z*1.1)*.72*(1+.10*math.cos(4*t+i))*math.sin(t)) for t in [i+j*.12 for j in range(int(r.uniform(16, 42)))]], st='#8f8981', w=.3, cl=False)
for cx, cy, s in ((127, 45, 10.4), (150, 42, 9.4), (161, 62, 10), (143, 66, 10.8), (124, 71, 9), (149, 86, 8.6)):
    P(blob(cx+.9, cy+1.1, s, s*.93, .3, 44, .025, cx), fill=K); P(blob(cx, cy, s, s*.93, .3, 44, .025, cx), fill=R); P(blob(cx, cy, s-1.3, s*.93-1.3, .3, 44, .025, cx), fill=W)
    for _ in range(26): a, d = r.uniform(0, 6.28), (s-3)*math.sqrt(r.random()); ux, uy = cx+d*math.cos(a), cy+d*math.sin(a); P([(ux, uy), (ux+math.cos(a)*1.1, uy+math.sin(a)*1.1)], st='#8f8981', w=.26, cl=False)
o.append('</g>')
# bonito, on a white plate
x, y, q = 222, 50, 34; shadow(x, y, q); ci(x, y, q, W, K, .9); ci(x, y, q-5, W, K, .35); ci(x, y, q-6.2, W, K, .18)
for i in range(7):
    cx, cy, a = x-15+i*5.2, y+1.4*math.sin(i*1.3), 1.18+.03*i; L = 18.6-abs(i-3)*.8; u, v = math.cos(a), math.sin(a); n = (-v, u)
    f = lambda s, w: (cx+u*L*s+n[0]*w, cy+v*L*s+n[1]*w)
    out = [f(-1+2*t/20, -5.2*(1-abs(-1+2*t/20)**5*.55)) for t in range(21)]+[f(1-2*t/20, 5.2*(1-abs(1-2*t/20)**5*.55)) for t in range(21)]
    P([(a_+.9, b_+1) for a_, b_ in out], fill=K); P(out, fill=R, st=K, w=.3)
    for w in (-3.1, -1.1, .9): P([f(-.8+1.6*t/12, w+.5*math.sin(t*.7+i)) for t in range(13)], st=C, w=.34, cl=False)
    P([f(-.93+1.86*t/20, 4.3*(1-abs(-.93+1.86*t/20)**5*.5)) for t in range(21)], st=K, w=1.5, cl=False)
# two pears, peeled, round as Japanese pears are; one long peel
def pear(x, y, q, a):
    shadow(x, y, q); P(blob(x, y, q, q*.96, a, 60, .012, a), fill=W, st=K, w=.8)
    for k in range(9): b0 = a + k*.7; P([(x+q*(.30+.6*i/14)*math.cos(b0+.16*i/14), y+q*(.30+.6*i/14)*math.sin(b0+.16*i/14)) for i in range(15)], st='#8f8981', w=.26, cl=False)                   # the marks of the knife
    for k in range(1, 7): P([(x+q*(1-.07*k)*math.cos(z), y+q*(1-.07*k)*math.sin(z)) for z in [.75-(.95-.09*k)+i*(1.9-.18*k)/24 for i in range(25)]], st=K, w=.34-.03*k, cl=False)
    P(blob(x, y, 3.3, 2.7, a, 30, .06, 1), fill='#8f8981', st=K, w=.3); P([(x, y), (x+3.4*math.cos(a), y+3.4*math.sin(a)-2.6)], st=K, w=1.5, cl=False)
pear(273, 25, 12.6, .4); pear(289.5, 44.5, 12.6, 2.2)
pk = [(281+(17.5+i*.02)*math.cos(1.2+i*.055), 66+(9+i*.03)*math.sin(1.2+i*.055)*1.0+i*.07) for i in range(190)]                                    # the peel, falling in rings
for i in range(len(pk)-1):
    (xa, ya), (xb, yb) = pk[i], pk[i+1]; w1, w2 = (4.6*min(1, i/14, (len(pk)-1-i)/14+.05) for _ in (0, 1)); front = math.sin(1.2+i*.055) > 0
    D.append((front, i, xa, ya, xb, yb, w1))
for front in (False, True):
    run = [d for d in D if d[0] == front]
    seg = []
    for d in run + [None]:
        if d and (not seg or d[1] == seg[-1][1]+1): seg.append(d); continue
        if len(seg) > 1: P([(s[2], s[3]) for s in seg] + [(s[2], s[3]+s[6]) for s in seg[::-1]], fill=(C if front else '#8f8981'), st=K, w=.45); [ci(s[2], s[3]+s[6]*r.uniform(.25, .75), .32, K) for s in seg[2::4] if front]
        seg = [d] if d else []
# the brandy: one mouthful, in a small glass
x, y, q = 262, 98, 8.6; shadow(x, y, q); ci(x, y, q, W, K, .9); ci(x, y, q-2.2, R, K, .4); P([(x+4.4*math.cos(z), y+4.4*math.sin(z)) for z in [3.5+i*.08 for i in range(16)]], st=C, w=.8, cl=False)
# chopsticks, used, laid down in a hurry, rice still on them
for (xa, ya), (xb, yb) in (((172, 101.5), (246, 93.5)), ((170, 106), (247, 104.5))):
    L = math.dist((xa, ya), (xb, yb)); n = (-(yb-ya)/L, (xb-xa)/L); P([(xa+n[0]*.6, ya+n[1]*.6), (xb+n[0]*1.5, yb+n[1]*1.5), (xb-n[0]*1.5, yb-n[1]*1.5), (xa-n[0]*.6, ya-n[1]*.6)], fill=K)
for gx, gy, a in ((174, 100.4, .5), (178.5, 102.4, 2), (172.5, 107.2, 1.1)): P(blob(gx, gy, 1.95, .98, a, 16, .05, a), fill=W, st=K, w=.3)
# steam: from the rice and the soup, over the edge of the tray; double curls, thin at both ends
def steam(x, y0, h, s, ph):
    n = 90; p = [(x + s*(.45+.75*i/n)*math.sin(ph + i/n*2*math.pi*1.35), y0 - h*i/n) for i in range(n+1)]; w = [2.1*math.sin(math.pi*(i/n)**.8)**.8 + .02 for i in range(n+1)]; L, R_ = [], []
    for i, (a, b) in enumerate(p):
        (xa, ya), (xb, yb) = p[max(0, i-1)], p[min(n, i+1)]; q = math.hypot(xb-xa, yb-ya) or 1; L.append((a-(yb-ya)/q*w[i]/2, b+(xb-xa)/q*w[i]/2)); R_.append((a+(yb-ya)/q*w[i]/2, b-(xb-xa)/q*w[i]/2))
    P(L + R_[::-1], fill=W, st=K, w=.45)
for a in ((35, 34, 40, 3.4, 0), (48, 30, 45, 3.8, .5), (61, 34, 38, 3.2, .2), (127, 34, 40, 3.4, .4), (140, 30, 45, 3.8, 0), (153, 34, 38, 3.2, .6)): steam(*a)
open(O + '/n14-tray.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -16 {TW} {TH+16}" width="{TW*6}" height="{(TH+16)*6}">{"".join(o)}</svg>')
