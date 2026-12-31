"""Page 3: a room of six mats (the page is 312 x 447 mm), laid so that no four corners meet. Drawn by us: the mats, the burning island, the chart of the trams, the tree that became a pond, the snow.
Chart: Terada Torahiko, 19 June 1922, the twenty trams going south. Prints: the gate at Senju (NDL 1913031, frame 277); Natsume Soseki (NDL Portraits 0307_3).
python3 -I art/n03_mats.py <senju-sign.jpg> <so3.jpg> images"""
import sys, math, random, numpy as np
from PIL import Image, ImageFilter
GATE, SO, O = sys.argv[1:4]; K, C, R, W = '#141211', '#faf4e6', '#B5121B', '#ffffff'; r = random.Random(838)
w1, w2, h1, h2 = 103.2, 207.6, 110.85, 222.9; X = (0, 104.4, 208.8); Y = (0, 112.05, 224.1, 336.15)
o = [f'<rect width="312" height="447" fill="{K}"/>']; B = 3
def mat(x, y, w, h, f, edge):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"/>')
    for a in ((x, y, w, B), (x, y+h-B, w, B)) if w > h else ((x, y, B, h), (x+w-B, y, B, h)):
        o.append(f'<rect x="{a[0]}" y="{a[1]}" width="{a[2]}" height="{a[3]}" fill="{edge}"/>')
        L = max(a[2], a[3]); n = int(L/5.2)                                                # the woven pattern of the cloth edge
        for i in range(n): t = (i+.5)*L/n; cx, cy = (a[0]+t, a[1]+B/2) if a[2] > a[3] else (a[0]+B/2, a[1]+t); o.append(f'<path d="M{cx-.8:.2f} {cy:.2f} L{cx:.2f} {cy-.8:.2f} L{cx+.8:.2f} {cy:.2f} L{cx:.2f} {cy+.8:.2f} Z" fill="{C if edge == K else K}"/>')
o[0] = f'<rect width="312" height="447" fill="{W}"/>'
mat(X[0], Y[0], w1, h2, R, K); mat(X[1], Y[0], w2, h1, W, K); mat(X[1], Y[1], w2, h1, W, K); mat(X[0], Y[2], w2, h1, W, K); mat(X[0], Y[3], w2, h1-.05, K, R); mat(X[2], Y[2], w1, h2, W, K)
# the island: smoke, fire, twelve torches on the tide
o.append(f'<clipPath id="a"><rect x="{B}" y="123" width="{w1-2*B}" height="{h2-123}"/></clipPath><g clip-path="url(#a)">')
puffs = []
for i in range(120): t = i/119; s = 5 + 24*t**1.1; q = 2.6 + 7.6*t**.8*r.uniform(.7, 1.1); x = 51.6 + r.uniform(-1, 1)*s*1.15 + 5*t; puffs.append((min(max(x, 5 + q), 98 - q), max(187 - 50*t + r.uniform(-3, 3), 127 + q + (abs(x - 54)/9.5)**2), q))
for x, y, q in sorted(puffs, key=lambda p: p[1]):
    o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{q:.1f}" fill="{C}" stroke="{K}" stroke-width=".55"/><path d="M{x-q*.62:.1f} {y+q*.1:.1f} a{q*.62:.1f} {q*.62:.1f} 0 0 1 {q*.8:.1f} {-q*.66:.1f}" fill="none" stroke="{K}" stroke-width=".3"/>')
for i in range(150): x, y = r.uniform(4, 99), r.uniform(133, 200); o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r.uniform(.25, .6):.2f}" fill="{K}"/>')
o.append(f'<path d="M20 203 C30 201 37 193 44 186.5 L48 188 L52 186 L56 188.5 L60 186.5 C67 194 74 200 86 203 Z" fill="{K}"/>' + ''.join(f'<path d="M{52+a} 187 q{b} {-c} {d} {-c-3}" fill="none" stroke="{C}" stroke-width=".8"/>' for a, b, c, d in ((0, 0, 9, 1), (-2, -3, 8, -5), (2, 3, 8, 6), (-3, -7, 5, -11), (3, 7, 5, 11))))
for j in range(7):
    y = 203 + j*3.2; o.append(f'<path d="M2 {y} ' + ' '.join(f'q3.25 {-1.7-.12*j:.2f} 6.5 0' for _ in range(16)) + f' V{h2} H2 Z" fill="{R}" stroke="{C}" stroke-width="{.45+.07*j:.2f}"/>')
for i in range(12):                                                                        # twelve torches
    x = 9.5 + i*7.75; y = 214.5 + 2.6*math.sin(i*1.9); o.append(f'<path d="M{x-.55} {y} L{x-.3} {y-9} H{x+.3} L{x+.55} {y} Z" fill="{K}"/><path d="M{x} {y-8.4} c-2.7 -1.6 -1.7 -4 .1 -6.6 c.2 1.9 3 2.6 1.9 5.2 c-.4 .9 -1 1.2 -2 1.4 z" fill="{C}" stroke="{K}" stroke-width=".4"/>')
o.append('</g>')
# the trams
S = [('6:43', 4), ('8:16', 3), ('8:54', 2), ('9:27', 1), ('12:35', 1), ('15:43', 2), ('16:19', 1), ('16:31', 0), ('17:24', 1), ('18:55', 1), ('22:00', 1), ('23:15', 1), ('24:35', 1), ('29:30', 2), ('30:23', 1), ('32:45', 1), ('34:33', 2), ('36:36', 3), ('37:31', 1), ('38:22', 1)]; assert len(S) == 20
xt = lambda m: X[1] + 9 + (m - 6) * 5.62; base = Y[1] + 98; HH = (3.3, 7, 14, 24, 34)
o.append(f'<path d="M{X[1]+5} {base} H{X[1]+w2-5}" stroke="{K}" stroke-width=".8"/>')
for m in range(7, 40): o.append(f'<path d="M{xt(m):.2f} {base} v{2 if m % 5 == 0 else 1}" stroke="{K}" stroke-width=".35"/>')
for i, (t, f) in enumerate(S):
    m = int(t.split(':')[0]) + int(t.split(':')[1])/60 + {'16:19': -.12, '16:31': .2}.get(t, 0); c = R if i < 4 else K; o.append(f'<rect x="{xt(m)-.55:.2f}" y="{base-HH[f]:.2f}" width="1.1" height="{HH[f]}" fill="{c}"/><circle cx="{xt(m):.2f}" cy="{base-HH[f]:.2f}" r="1.35" fill="{c if f > 1 else W}" stroke="{c}" stroke-width=".55"/>')
# tree, stump, pond
gy = Y[2] + 68; ln = lambda d, w=.6, f='none': o.append(f'<path d="{d}" fill="{f}" stroke="{K}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
c1, c2, c3 = 37, 104, 171; ln(f'M6 {gy} H156 M186 {gy} H202', .9)
for c in (c1,): ln(f'M{c-7} {gy} C{c-3} {gy-3} {c-3.4} {gy-10} {c-4} {gy-19} L{c-11} {gy-27} L{c-8.6} {gy-28.4} L{c-2.6} {gy-23} L{c-1.6} {gy-31} L{c+1.6} {gy-31} L{c+2.2} {gy-22} L{c+9} {gy-28.6} L{c+11} {gy-27} L{c+4} {gy-18} C{c+3.6} {gy-10} {c+3} {gy-3} {c+7} {gy} Z', .3, K)
L = [(c1 + 25*math.sqrt(r.random())*math.cos(a), gy - 31 + 13*math.sqrt(r.random())*math.sin(a)) for a in [r.uniform(0, 6.283) for _ in range(330)]]
for x, y in sorted(L, key=lambda p: p[1]): a = r.uniform(0, 180); o.append(f'<path d="M-2.2 0 Q0 -1.5 2.2 0 Q0 1.5 -2.2 0 Z" transform="translate({x:.1f} {y:.1f}) rotate({a:.0f})" fill="{r.choice((K, K, W, W, W))}" stroke="{K}" stroke-width=".3"/>')
ln(f'M{c2-10} {gy} C{c2-6} {gy-2} {c2-6.6} {gy-6} {c2-6.6} {gy-10} H{c2+6.6} C{c2+6.6} {gy-6} {c2+6} {gy-2} {c2+10} {gy} Z', .3, K)
for a, b in ((6.6, 2.4), (4.6, 1.6), (2.6, .9), (.9, .3)): o.append(f'<ellipse cx="{c2}" cy="{gy-10}" rx="{a}" ry="{b}" fill="{W}" stroke="{K}" stroke-width=".6"/>')
o.append(f'<g transform="translate({c2+.5} {gy-17.2}) rotate(-24)"><path d="M1.6 -.85 C10 -1.9 18 .6 26.4 -1.5 C27.8 -1.9 28.6 .9 27.2 1.4 C18 3 10 .3 1.6 1 Z" fill="{K}" stroke="{W}" stroke-width=".5"/>'
  f'<path d="M-2.1 -2.1 H2.3 L2.1 1.9 C2.4 4.6 3.3 6.6 4.6 8.4 C1.6 9.9 -1.9 9.9 -4.9 8.4 C-3.2 6.5 -2.3 4.4 -2.1 1.9 Z" fill="{K}" stroke="{W}" stroke-width=".6"/><path d="M-3.4 7.3 C-1.2 8.2 1.1 8.2 3.2 7.3" fill="none" stroke="{W}" stroke-width=".45"/></g>')      # the axe, left in the stump
for i in range(26): x = c2 + r.uniform(-22, 12); ln(f'M{x:.1f} {gy-.8-r.uniform(0, 1.6):.1f} l{r.uniform(1, 2.6):.1f} {r.uniform(-1, .6):.1f}', .5)
o.append(f'<path d="M156 {gy} C158 {gy+7} 164 {gy+9} 171 {gy+9} C178 {gy+9} 184 {gy+7} 186 {gy} Z" fill="{K}"/><ellipse cx="{c3}" cy="{gy}" rx="15" ry="3.4" fill="{W}" stroke="{K}" stroke-width=".9"/>' + ''.join(f'<ellipse cx="{c3+1}" cy="{gy}" rx="{a}" ry="{b}" fill="none" stroke="{K}" stroke-width=".4"/>' for a, b in ((11, 2.3), (7, 1.4), (3, .6))))
for i in range(22): x = c3 + r.choice((-1, 1))*r.uniform(15.4, 24); ln(f'M{x:.1f} {gy} l{r.uniform(-1.4, 1.4):.1f} {-r.uniform(2, 6):.1f}', .45)
# the snow: thicker towards the ground, kept away from the words by nature
o.append(f'<clipPath id="s"><rect x="0" y="{Y[3]+B}" width="{w2}" height="{h1-2*B}"/></clipPath><g clip-path="url(#s)">')
for _ in range(620): x, y = r.uniform(0, w2), Y[3] + B + r.random()*(h1 - 2*B); q = r.choice((.35, .45, .6, .8, 1.1)); o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{q}" fill="{W}"/>') if not (3 < x < 205 and Y[3]+7 < y < Y[3]+(87 if x < 101 else 76)) else None
o.append(f'<path d="M0 {Y[3]+h1-9} C30 {Y[3]+h1-13} 60 {Y[3]+h1-7} 104 {Y[3]+h1-9} C150 {Y[3]+h1-12} 180 {Y[3]+h1-7} {w2} {Y[3]+h1-11} V{Y[3]+h1} H0 Z" fill="{W}"/></g>')
o.append(f'<rect x="0" y="{Y[3]+h1-.05-B}" width="{w2}" height="{B}" fill="{R}"/>'); n = int(w2/5.2); o += [f'<path d="M{(i+.5)*w2/n-.8:.2f} {Y[3]+h1-B/2-.05:.2f} l.8 -.8 l.8 .8 l-.8 .8 Z" fill="{K}"/>' for i in range(n)]
open(O + '/n03-room.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 312 447" width="1872" height="2682">{"".join(o)}</svg>')
# the gate: paper away, line to ink
g = Image.open(GATE).convert('L').crop((690, 392, 1560, 1052)); g = g.resize((g.width*3, g.height*3), Image.BICUBIC); a = np.asarray(g.filter(ImageFilter.GaussianBlur(1.1)).filter(ImageFilter.MinFilter(3)), 'float32'); a = a / np.asarray(g.filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(50)), 'float32'); t = (np.clip((a - .60) / (.885 - .60), 0, 1) ** 1.7)[..., None]
Image.fromarray((np.array((20, 18, 17))*(1-t) + 255*t).astype('uint8')).quantize(32, dither=Image.Dither.NONE).save(O + '/n03-gate.png', optimize=True); print(g.size)
# Soseki in the issue's dots
dpi, Wm, Hm = 300, 97.2, 118.0; x0, y0, pw = 214, 118, 590; ph = pw*Hm/Wm; w, h = round(Wm/25.4*dpi), round(Hm/25.4*dpi); im = Image.open(SO).convert('L'); print('crop to', x0+pw, y0+ph, im.size)
g = np.asarray(im.filter(ImageFilter.GaussianBlur(1.6)).resize((w, h), Image.BICUBIC, box=(x0, y0, x0+pw, y0+ph)), 'float32'); t = ((g - 44) / (206 - 44)).clip(0, 1) ** .8
y = np.arange(h, dtype='float32')[:, None]/dpi*25.4; x = np.arange(w, dtype='float32')[None, :]/dpi*25.4; a = np.deg2rad(45); P = .62; u, v = (x*np.cos(a)+y*np.sin(a))/P, (y*np.cos(a)-x*np.sin(a))/P; s = (np.cos(2*np.pi*u)+np.cos(2*np.pi*v))/4+.5
ink = (((1-t)*1.06-.03-(1-s))*4+.5).clip(0, 1); Image.fromarray((np.array((255, 255, 255))+(np.array((20, 18, 17))-255)*ink[..., None]).clip(0, 255).astype('uint8')).quantize(32, dither=Image.Dither.NONE).save(O + '/n03-soseki.png', dpi=(dpi, dpi), optimize=True); print(w, h)
