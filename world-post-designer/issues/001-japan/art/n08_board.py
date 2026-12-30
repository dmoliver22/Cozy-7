"""Pages 8 and 9: the board. All land in one ink, no borders, no names; the sea as raked lines; 24 stops, 24 cards with a small picture each (things, never animals), and the falling watchman from Inoue's book of 1914.
PYTHONPATH=art python3 -P art/n08_board.py <ghost2.png> <images>     writes n08-board-L.svg, n08-board-R.svg, n08-watchman.png and n08_board.json (for poster/board.mjs)"""
import json, math, re, sys, numpy as np
from PIL import Image, ImageFilter
from n08_proj import W, H, HERE
SRC, O = sys.argv[1:3]; K, C, R = '#141211', '#faf4e6', '#B5121B'; D = json.load(open(HERE + '/geo/sea.json'))
STOP = [(183,370),(192,334),(174,350),(162,343.5),(174,331),(161,330.5),(213,302),(219,276),(294.7,283.5),(308,280.5),(337,262),(352.5,231),(346,219),(370,186),(386,131.5),(389,248),(354,248),(365,253),(359,266),(352,281),(367,283),(388,277),(371,268),(382.5,262.5)]
CW, CH = 57, 45; CARD = [(192 + 59*(i % 2) + 141*(i % 4 // 2), 353 + 47*(i // 4), CW, CH) for i in range(8)] + [(136 + 59*(i % 3), 108 + 47*(i // 3), CW, CH) for i in range(6)] + [(452 + 63.4*(i % 3), 259 + 47*(i // 3), 61.2, CH) for i in range(9)] + [(452, 400, 188, CH)]
START = (182, 396); RD = 4.7
ln = lambda p, w=.7, c=K, z='', f='none': f'<path d="M' + 'L'.join(f'{x:g} {y:g}' for x, y in p) + f'{z}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
ci = lambda x, y, r, f='none', c=K, w=.7: f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{f}" stroke="{c}" stroke-width="{w}"/>'
rc = lambda x, y, w, h, f=K, c='none', s=0, r=0: f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{f}" stroke="{c}" stroke-width="{s}"/>'
pa = lambda d, f='none', c=K, w=.7: f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
fire = lambda x, y, k=1, c=R: pa(f'M{x} {y} c{-2.6*k} {-1.6*k} {-1.6*k} {-3.8*k} {.2*k} {-6*k} c{.2*k} {1.8*k} {2.8*k} {2.4*k} {1.7*k} {4.9*k} c{-.4*k} {.8*k} {-1*k} {1*k} {-1.9*k} {1.1*k} z', c, 'none', 0)
el = lambda x, y, a, b, f='none', c=K, w=.7: f'<ellipse cx="{x:g}" cy="{y:g}" rx="{a:g}" ry="{b:g}" fill="{f}" stroke="{c}" stroke-width="{w}"/>'
def I(n):                                                                                  # each picture in a box of 14 x 14
    if n == 1: return ci(6, 6.4, 5.2, '#fff', K, 1) + ''.join(ln([(6, 6.4), (6+5.2*math.cos(a), 6.4+5.2*math.sin(a))], .45) for a in [i*math.pi/4 for i in range(8)]) + ci(6, 6.4, .9, R, 'none', 0) + ln([(2, 13.4), (13.4, 13.4)], 1.1) + ln([(6, 6.4), (4, 13.2)], .8) + ln([(6, 6.4), (8, 13.2)], .8) + ln([(6, 1.2), (12.6, 8.2), (6.4, 11.6)], .3, R) + ln([(12.6, 6.4), (12.6, 13.2)], .8) + ln([(11, 8.2), (14, 8.2)], .7)
    if n == 2: return pa('M1 12.6 h12 l-1.4 -2.2 h-9.2 z', K, K, .4) + el(7, 9, 4.8, 1.9, '#fff') + el(7, 6.2, 4.2, 1.8, '#fff') + el(7, 3.7, 3.4, 1.6, R, K, .6)
    if n == 3: return rc(1.4, .8, 11.2, 12.8, '#fff', K, 1) + pa('M2 13 c0 -3.4 1.6 -4.2 3.2 -4.4 c-2 -1.6 -1 -4.6 .9 -4.6 c1.9 0 2.9 3 .9 4.6 c1.6 .2 3.2 1 3.2 4.4 z', K, 'none', 0) + pa('M7.6 9.2 c2 -1.2 1.2 -5 -.4 -5.2 M8.4 3.4 c2.2 -.4 3.2 2.8 1.4 4.5 c1.2 .4 2.2 1.4 2.2 4.6', 'none', R, .5)
    if n == 4: return fire(3, 7.6, .8) + fire(7, 5.8, .9) + fire(11, 7.4, .75) + ''.join(pa(f'M.6 {y} q1.6 -1.5 3.2 0 t3.2 0 t3.2 0 t3.2 0', 'none', K, .7) for y in (9.8, 11.7, 13.6))
    if n == 5: return pa('M.8 7.4 q5 -8 11 1.6', 'none', K, .45).replace('/>', ' stroke-dasharray="1.2 1.4"/>') + pa('M9.6 12.8 l-1 -2.6 l2.2 -2 l2.6 1 l.2 2.6 l-1.4 1.2 z', R, K, .5) + pa('M4.6 13 l-.8 -1.8 l1.6 -1.6 l2 1 l0 1.8 z', '#fff', K, .6) + pa('M.6 13 l-.2 -1.4 l1.2 -1 l1.2 1 l-.2 1.4 z', K, K, .4)
    if n == 6: return ''.join(f'<g transform="rotate({a} 7 7)">' + rc(.6, 5.2+d, 12.8, 2.9, '#fff', K, .7, 1.2) + ci(2, 6.65+d, 1.1, R, K, .5) + '</g>' for a, d in ((24, 3.4), (-20, 0), (62, -.6)))
    if n == 7: return pa('M2.6 9.6 v-6.4 q0 -2.6 2.9 -2.6 q2.9 0 2.9 2.6 v6.4 z', K, K, .4) + pa('M.6 10.4 q6.4 -2 12.8 0', 'none', K, .7) + ci(10.4, 12, 1.9, R, K, .4) + rc(9.8, 11.4, 1.2, 1.2, C) + pa('M12.2 8.6 l-1 1.6', 'none', K, .5)
    if n == 8: return pa('M.8 13.4 Q4 4 12.6 1', 'none', K, 1) + pa('M12.6 1 Q13.4 6 11.4 9.4', 'none', K, .3) + ci(11.3, 10.3, 1.2, R, K, .4) + pa('M7.6 12.6 q1.6 -1.4 3.2 0 t3.2 0', 'none', K, .6)
    if n == 9: return ci(7, 6, 5.4, '#fff', K, 1) + ''.join(ci(7+.2*i, 6+.1*i, 4.3-i*1.05, 'none', R if i == 1 else K, .4) for i in range(4)) + ln([(1, 11.6), (13, 11.6)], .9) + ci(3.4, 12.3, 1.5, '#fff', K, .7) + ci(10.6, 12.3, 1.5, '#fff', K, .7)
    if n == 10: return f'<g transform="rotate(-24 7 8)">' + rc(1, 8.2, 12.4, 2, K, 'none', 0, .8) + '</g>' + pa('M7.4 8.2 C5 4 6.4 .8 9 1 C11.6 1.2 11 4.4 8.6 4.2 C6.6 4 6.8 2.4 7.8 2.4', 'none', R, .8)
    if n == 11: return pa('M3 13.4 C4.4 9 4 5 3 1 L11 1 C10 5 10 9.4 11.6 13.4 Z', K, K, .4) + el(7.1, 6, 1.7, 2.3, C, C, .2) + pa('M7.1 5.6 C5.4 3.6 9.6 2.8 7.6 .4', 'none', R, .9)
    if n == 12: return rc(4.4, 6.6, 5.2, 7, '#fff', K, .9, .6) + el(7, 6.8, 2.6, .9, K) + ln([(4.6, 10.6), (9.4, 10.6)], .5) + pa('M1 1 H13', 'none', K, 1.2) + ''.join(pa(f'M7 {y} c-1 1.4 -1 2 0 2 c1 0 1 -.6 0 -2 z', R, 'none', 0) for y in (1.7, 4.2))
    if n == 13: return pa('M5 13.4 L5.8 5.6 H8.2 L9 13.4 Z', '#fff', K, .8) + rc(5.2, 3, 3.6, 2.6, R, K, .6) + pa('M4.6 3 L7 .8 L9.4 3 Z', K, K, .4) + ''.join(ln([(7+s*3, 4.3), (7+s*6.4, 4.3+d)], .5, R) for s in (1, -1) for d in (-2.2, 0, 2.2)) + ln([(2.4, 13.4), (11.6, 13.4)], .9)
    if n == 14: return rc(.8, 6.4, 7.6, 5.8, '#fff', K, .9, .4) + ln([(.4, 8.4), (-1, 8.4)], .9) + ln([(-1, 7), (-1, 9.8)], .9) + ln([(8.4, 10.6), (10, 10.6)], 1.2) + fire(11.8, 12.6, 1.35) + ln([(0, 13.2), (13.6, 13.2)], .8)
    if n == 15: return ln([(1, 13.4), (11.4, 2.6)], 1) + pa('M10.4 2.2 L13.6 .4 L12 3.8 Z', R, K, .4) + '<g transform="rotate(48 7 8)">' + rc(1.6, 6.6, 10.8, 2.2, '#fff', K, .7, 1) + '</g>' + ln([(2, .8), (5, 6)], .6) + ln([(4, .4), (5.6, 6)], .6)
    if n == 16: return pa('M1 6 L7 3.4 L13 6 V11.6 L7 13.8 L1 11.6 Z', '#fff', K, .8) + ln([(1, 6), (7, 8.2), (13, 6)], .6) + ln([(7, 8.2), (7, 13.8)], .6) + ln([(4, 4.7), (10, 7.1), (10, 12.6)], .8, R) + ln([(10, 4.7), (4, 7.1), (4, 12.6)], .8, R) + pa('M7 5.8 q-2.6 -4 -3.6 -2 q-.4 1.8 3.6 2 q2.6 -4 3.6 -2 q.4 1.8 -3.6 2', 'none', R, .7)
    if n == 17: return pa('M.8 8 A6.2 6.6 0 0 1 13.2 8 Z', R, K, .7) + ''.join(ln([(7, 1.4), (x, 8)], .35) for x in (3.2, 5.2, 8.8, 10.8)) + ln([(7, 8), (7, 13)], .9) + pa('M7 13 q0 .8 1.4 .6', 'none', K, .9)
    if n == 18: return rc(3, 5, 10, 8.6, '#fff', K, .7) + pa('M1.8 5 L8 2 L14 5 Z', K, K, .4) + pa('M6 13.4 L6.6 8.4 L5 10.6 M9.8 13.4 L9.4 8.4 L11 10.6 M6.6 8.4 H9.4', 'none', R, .8) + ci(1.6, 2, 1.4, R, 'none', 0)
    if n == 19: return pa('M.8 2.2 Q7 4 13.2 2.2 L12.8 .8 Q7 2.4 1.2 .8 Z', R, R, .3) + ln([(3.2, 3), (2.6, 13.4)], 1.4, R) + ln([(10.8, 3), (11.4, 13.4)], 1.4, R) + ln([(1.8, 6), (12.2, 6)], 1.1, R) + ln([(1, 13.5), (13, 13.5)], .6)
    if n == 20: return pa('M2.4 3.4 q2.4 -2.4 5 -.4 t5.4 -.6 l-.6 7 q-2.6 2 -5 .4 t-4.4 .6 z', R, K, .6) + ln([(1.6, 1.4), (2.6, 13.6)], 1) + pa('M5 5.4 q1.4 -1.2 2.8 0 t2.8 0 M4.8 7.8 q1.4 -1.2 2.8 0 t2.8 0', 'none', C, .4)
    if n == 21: return rc(2, .8, 10, 12.8, '#fff', K, 1) + ln([(7, .8), (7, 13.6)], .7) + ln([(2, 7.2), (12, 7.2)], .7) + ''.join(ln(p, .6, R) for p in ([(3, 5.4), (5.8, 2.2)], [(8, 5.6), (11, 2.2)], [(3, 12), (5.8, 8.8)], [(9, 12), (11, 9.8)]))
    if n == 22: return pa('M7 .4 q-2.4 0 -1.6 1.8', 'none', K, .6) + rc(4.8, 2.2, 4.4, 1.2) + el(7, 7.6, 4.4, 4.6, R, K, .7) + ''.join(pa(f'M{7-a} {y} q{a} .9 {2*a} 0', 'none', C, .35) for y, a in ((5.2, 3.6), (7, 4.2), (8.8, 4), (10.4, 3.2))) + rc(4.8, 11.8, 4.4, 1.2)
    if n == 23: return ln([(7, 9.4), (7, 13.8)], 1) + ci(7, 5.2, 4.4, '#fff', K, .8) + ''.join(pa(f'M7 .8 Q{7+d} 5.2 7 9.6', 'none', K, .9) for d in (-6, -2, 2, 6)) + fire(7, 7.8, .75) + ''.join(ln([(7+5.4*math.cos(a), 5.2+5.4*math.sin(a)), (7+6.8*math.cos(a), 5.2+6.8*math.sin(a))], .5, R) for a in (-2.5, -2, -1.1, -.6, 0, 3.14))
    if n == 24: return ''.join(el(x, y, 3.2, 1.2, f) for x, f, ys in ((4, '#fff', range(5)), (10, R, range(8))) for y in [12.2 - 1.25*i for i in ys])
x0 = lambda q: ' '.join(f'{v:.2f}' for v in q); path = [START] + STOP; path.insert(17, (373, 239.5)); d = f'M{x0(path[0])}'                                                      # the road, a smooth line through the stops
for i in range(len(path)-1):
    p0, p1, p2, p3 = path[max(i-1, 0)], path[i], path[i+1], path[min(i+2, len(path)-1)]; t, u = (0 if i == 16 else .15), (0 if i + 1 == 16 else .15); d += f'C{x0((p1[0]+(p2[0]-p0[0])*t, p1[1]+(p2[1]-p0[1])*t))} {x0((p2[0]-(p3[0]-p1[0])*u, p2[1]-(p3[1]-p1[1])*u))} {x0(p2)}'
def board(s):                                                                              # is this piece of land part of the board? The four big islands and the small ones by them. Every other coast, and every disputed island, stays white
    q = np.array([float(v) for v in re.findall(r'-?\d+\.?\d*', s)]).reshape(-1, 2); x, y = q.mean(0); a = abs(np.dot(q[:, 0], np.roll(q[:, 1], 1)) - np.dot(q[:, 1], np.roll(q[:, 0], 1))) / 2
    if a > 1000: return x > 150
    if x > 470 and y < 60: return False
    return (y > 320 and x > 110) or (y > 255 and x > 137) or (x > 220 and y > 180) or (355 < x < 398 and 0 < y < 110)
LAND = re.findall(r'M[^M]+', D['land']); BLACK = ''.join(s for s in LAND if board(s)); WHITE = ''.join(s for s in LAND if not board(s))
o = [f'<rect width="{W}" height="{H}" fill="#fff"/>'] + [f'<path d="{r}" fill="none" stroke="{K}" stroke-width=".2"/>' for r in D['rings']] + [f'<path d="{WHITE}" fill="#fff" stroke="{K}" stroke-width=".55" stroke-linejoin="round"/><path d="{BLACK}" fill="{K}"/>'] + [f'<path d="{q}" fill="#fff"/>' for q in D['lakes']]
o += [f'<path d="{d}" fill="none" stroke="#fff" stroke-width="2.4"/><path d="{d}" fill="none" stroke="{R}" stroke-width="1.3"/>'] + [ci(*START, 6.4, '#fff', R, 1.1)] + [ci(x, y, RD if i < 23 else 6.2, R, '#fff', .8) for i, (x, y) in enumerate(STOP)]
for i, (x, y, w, h) in enumerate(CARD): o.append(rc(x, y, w, h, '#fff', K, .55) + ci(x+7.2, y+7.2, RD, R, 'none', 0) + f'<g transform="translate({x+w-14.6} {y+1.7}) scale(.87)">{I(i+1)}</g>')
o += [rc(0, 0, 236, 102, R), rc(6, 353, 102, 92, '#fff', K, .55), rc(516, 62, 124, 131, '#fff', K, .55), rc(452, 201, 188, 53, '#fff', K, .55)]
for s, x in (('L', 0), ('R', 322)): open(f'{O}/n08-board-{s}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} 0 322 {H}" width="1932" height="2682">{"".join(o)}<path d="M{x} .3 H{x+322} M{x} {H-.3} H{x+322} M{.3 if s == "L" else W-.3} 0 V{H}" stroke="{K}" stroke-width=".6" fill="none"/></svg>')
g = Image.open(SRC).convert('L').crop((6, 4, 404, 432)); g = g.resize((g.width*8, g.height*8), Image.BICUBIC).filter(ImageFilter.GaussianBlur(4)); a = np.asarray(g, 'float32'); t = ((a - 128) / 40 + .5).clip(0, 1)[..., None]
Image.fromarray((np.array((20, 18, 17)) * (1 - t) + 255 * t).astype('uint8')).quantize(16, dither=Image.Dither.NONE).save(O + '/n08-watchman.png', optimize=True); print(g.size)
json.dump({'stop': STOP, 'card': CARD, 'start': START}, open(HERE + '/n08_board.json', 'w'))
