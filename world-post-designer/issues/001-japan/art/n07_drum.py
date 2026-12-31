"""Page 7: his words in Japanese Braille (built from the rule, checked against a row written out by hand) and the drum, drawn by us from Kondo's own list of parts.
python3 -I n07_drum.py <images>"""
import sys, math, random
O = sys.argv[1]; K, C, R = '#141211', '#faf4e6', '#B5121B'
# --- Braille: 3 lines of 13 cells
V = dict(a=(1,), i=(1, 2), u=(1, 4), e=(1, 2, 4), o=(2, 4)); A = dict(k=(6,), s=(5, 6), t=(3, 5), n=(3,), h=(3, 6), r=(5,)); k = lambda c, v: tuple(sorted(A[c] + V[v]))
WA, VO, YO, COMMA, STOP, SP = (3,), (5,), (4,), (5, 6), (2, 5, 6), ()
# 「俺たちは被害者だけど、敗北者ではない」, his words as a pupil remembered them (Arizono 2007, p. 56): the particles wa and de wa are written with WA, sha is YO + sa
L = [[V['o'], k('r', 'e'), k('t', 'a'), k('t', 'i'), WA],
     [k('h', 'i'), VO, k('k', 'a'), V['i'], YO, k('s', 'a'), VO, k('t', 'a'), k('k', 'e'), VO, k('t', 'o'), COMMA],
     [k('h', 'a'), V['i'], VO, k('h', 'o'), k('k', 'u'), YO, k('s', 'a'), VO, k('t', 'e'), WA, SP, k('n', 'a'), V['i'], STOP]]
u = lambda c: chr(0x2800 + sum(1 << (d - 1) for d in c)); assert '⠀'.join(''.join(map(u, l)) for l in L) == '⠊⠛⠕⠗⠄⠀⠧⠐⠡⠃⠈⠱⠐⠕⠫⠐⠞⠰⠀⠥⠃⠐⠮⠩⠈⠱⠐⠟⠄⠀⠅⠃⠲', 'differs from the row of cells written out by hand'
P, DX, DY, LH = 21.2, 8.2, 8.2, 31; o = []; n = 0
for r, l in enumerate(L):
    for i, c in enumerate(l):
        for d in range(1, 7):
            x, y = 6.4 + i * P + (DX if d > 3 else 0), 5 + r * LH + ((d - 1) % 3) * DY
            if d in c: n += 1; o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.1" fill="{C}"/>')
            elif c: o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r=".55" fill="{C}" opacity=".5"/>')
print('dots', n, [len(l) for l in L]); W, H = 296, 5 * 2 + 2 * LH + 2 * DY
open(O + '/n07-braille.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H:.1f}" width="{W*8}" height="{H*8:.0f}">{"".join(o)}</svg>')
# --- the drum: 140 x 200 mm
rng = random.Random(1953); o = []; CX, CY, RR = 68, 122, 55
LX, LY = 101, 3                                                                                                             # the pan lid, on a stand that goes down behind the drum
def line(p, w, c=K, extra=''): o.append(f'<polyline points="{" ".join(f"{x:.2f},{y:.2f}" for x, y in p)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')
line([(LX, LY + 6), (LX, CY - 40)], 2); [line(p, 2) for p in ([(LX - 9, 48), (LX + 9, 48)],)]
for s in (-1, 1): line([(CX + s * 30, CY + 44), (CX + s * 47, CY + 68)], 3.4)                                                    # feet
o.append(f'<circle cx="{CX}" cy="{CY}" r="{RR + 6}" fill="{K}"/><circle cx="{CX}" cy="{CY}" r="{RR + 3.6}" fill="{C}"/><circle cx="{CX}" cy="{CY}" r="{RR + 2.6}" fill="{K}"/><circle cx="{CX}" cy="{CY}" r="{RR}" fill="#fff"/>')
for i in range(10):                                                                                                         # the hooks on the hoop
    a = math.radians(36 * i + 18); x, y = CX + (RR + 5) * math.cos(a), CY + (RR + 5) * math.sin(a); o.append(f'<g transform="translate({x:.2f} {y:.2f}) rotate({36*i+18})"><rect x="-4.6" y="-2.2" width="9.6" height="4.4" rx="1.2" fill="{K}" stroke="{C}" stroke-width=".7"/></g>')
o.append(f'<clipPath id="s"><circle cx="{CX}" cy="{CY}" r="{RR}"/></clipPath><g clip-path="url(#s)">')
def seam(f, t0, t1): return [f(t0 + (t1 - t0) * i / 60) for i in range(61)]
S = [seam(lambda t: (CX - 13 + 1.2 * math.sin(t / 9), CY + t), -60, 60), seam(lambda t: (CX - 13 + t, CY + 16 + 1.5 * math.sin(t / 11)), 0, 75), seam(lambda t: (CX - 13 - t, CY - 12 + 1.4 * math.sin(t / 8)), 0, 50)]
side = lambda x, y: 0 if x < CX - 13 and y < CY - 12 else 1 if x < CX - 13 else 2 if y < CY + 16 else 3
for k_, (dx, dy, st) in enumerate(((1, 0, 1.15), (0, 1, 1.05), (0, 1, 1.35), (1, 0, 1.0))):                                 # each piece of sack woven its own way
    for q in range(-70, 71):
        c = q * st; pts = []; 
        for v in range(-60, 61, 2):
            x, y = (CX + v, CY + c) if dx else (CX + c, CY + v); x += rng.gauss(0, .10); y += rng.gauss(0, .10)
            if side(x, y) == k_: pts.append((x, y))
            else:
                if len(pts) > 1: line(pts, .16 if q % 2 else .24, '#6d6761')
                pts = []
        if len(pts) > 1: line(pts, .16 if q % 2 else .24, '#6d6761')
for p in S:
    line(p, 1.7, '#fff'); line(p, .5)
    for i in range(1, 60, 2):
        (x0, y0), (x1, y1) = p[i], p[i + 1] if i < 60 else p[i]; a = math.atan2(y1 - y0, x1 - x0) + math.pi / 2 + .35; line([(x0 - 1.9 * math.cos(a), y0 - 1.9 * math.sin(a)), (x0 + 1.9 * math.cos(a), y0 + 1.9 * math.sin(a))], .62)
for x, y, r in ((CX + 14, CY - 20, 17), (CX - 26, CY + 20, 9), (CX + 25, CY + 34, 8)):                                          # the fat, dried in the sun
    o.append(f'<path d="{"M" + " L".join(f"{x + r*(1+.10*math.sin(3*a)+.05*math.sin(7*a+1))*math.cos(a):.2f} {y + r*.8*(1+.08*math.cos(4*a))*math.sin(a):.2f}" for a in [i*math.pi/30 for i in range(60)]) + " Z"}" fill="{K}" opacity=".10"/>')
for x, y, r in ((CX + 38, CY - 6, 2.4), (CX - 38, CY - 28, 1.9), (CX - 4, CY + 40, 2.1)):                                       # where the cockroaches had been
    o.append(f'<path d="{"M" + " L".join(f"{x + r*(1+rng.uniform(-.25,.25))*math.cos(a):.2f} {y + r*(1+rng.uniform(-.25,.25))*math.sin(a):.2f}" for a in [i*math.pi/9 for i in range(18)]) + " Z"}" fill="{K}"/>')
o.append('</g>')
def cane(x0, y0, x1, y1):                                                                                                    # a worn-out white cane
    line([(x0, y0), (x1, y1)], 5); line([(x0, y0), (x1, y1)], 3.7, '#fff'); q = .13; xa, ya = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q; line([(x0, y0), (xa, ya)], 5); f = .9; line([(x0 + (x1 - x0) * f, y0 + (y1 - y0) * f), (x1, y1)], 3.7, R)
cane(140, 30, 86, 117); cane(5, 22, 50, 112)
o.append(f'<g transform="rotate(-7 {LX} {LY})"><ellipse cx="{LX}" cy="{LY}" rx="34" ry="8.6" fill="{K}"/><ellipse cx="{LX}" cy="{LY - 1.2}" rx="31" ry="6.5" fill="{C}"/><ellipse cx="{LX}" cy="{LY - 1.9}" rx="15.5" ry="3.1" fill="none" stroke="{K}" stroke-width=".5"/><path d="M{LX - 6} {LY - 2.4} q0 -9.5 6 -9.5 q6 0 6 9.5 z" fill="{K}"/></g>')     # the pan lid
o.append(f'<path d="M54 189 L88 189 L85 197 L51 197 Z" fill="{C}" stroke="{K}" stroke-width="1"/><path d="M51 197 L85 197 L85 199.4 L51 199.4 Z" fill="{K}"/>')        # the fish-cake board
for i in range(4): line([(56 + i * 1.0, 190.6 + i * 1.6), (84 - i * .4, 190.8 + i * 1.6)], .25)
line([(69, 188), (69, CY + 50)], 1.6); line([(69, CY + 50), (69, CY + 43)], 5.4)
for p in ([(7, 203), (33, 158)], [(68, 203), (68, 194.5)], [(36, 3), (71, 6.6)], [(29, 33), (13.5, 37)]):                         # the leaders: sacks, board, lid, canes
    line(p, .5); o.append(f'<circle cx="{p[1][0]}" cy="{p[1][1]}" r="1.1" fill="{K if p[1][0] != 13.5 else R}"/>')
open(O + '/n07-drum.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -14 144 218" width="1152" height="1744">{"".join(o)}</svg>')
