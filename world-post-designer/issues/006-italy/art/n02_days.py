"""Page 2: a chain of 743 links round the page, one for every day Cesare Casella was held (18 January 1988 to 30 January 1990), clockwise from the top left; the last link is open. And the card, lettered by us.
python3 -P art/n02_days.py images"""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
OUT = sys.argv[1]; W, H = 312.0, 444.0; N = 743; M = 3.0; R = 9.0
MARK = {1: 0, 209: 0, 433: 0, 513: 1, 706: 0, 743: 1}
# the track: a rounded rectangle, from the top left corner clockwise, stopping a little before it closes
def track(s):
    a, b = W - 2 * M - 2 * R, H - 2 * M - 2 * R; q = math.pi * R / 2; seg = [('t', a), ('c1', q), ('r', b), ('c2', q), ('b', a), ('c3', q), ('l', b), ('c4', q)]
    for k, L in seg:
        if s <= L: break
        s -= L
    if k == 't': return M + R + s, M, 0
    if k == 'r': return W - M, M + R + s, 90
    if k == 'b': return W - M - R - s, H - M, 180
    if k == 'l': return M, H - M - R - s, 270
    cx, cy, a0 = {'c1': (W - M - R, M + R, -90), 'c2': (W - M - R, H - M - R, 0), 'c3': (M + R, H - M - R, 90), 'c4': (M + R, M + R, 180)}[k]; t = a0 + 90 * s / q; r = math.radians(t); return cx + R * math.cos(r), cy + R * math.sin(r), t + 90
TOT = 2 * (W - 2 * M - 2 * R) + 2 * (H - 2 * M - 2 * R) + 2 * math.pi * R; step = (TOT - 5.5) / N; o = []; pos = {}
print('step', step)
def link(x, y, a, face, c, L, open_=False):
    w = 2.15 if face else .62
    if open_: return f'<g transform="translate({x:.2f} {y:.2f}) rotate({a:.1f})"><path d="M {L/2-.2:.2f} -{w/2+.9:.2f} L {-L/2+w/2:.2f} -{w/2:.2f} A {w/2:.2f} {w/2:.2f} 0 0 0 {-L/2+w/2:.2f} {w/2:.2f} L {L/2-.4:.2f} {w/2:.2f}" fill="none" stroke="{c}" stroke-width=".72" stroke-linecap="round"/></g>'
    if face: return f'<g transform="translate({x:.2f} {y:.2f}) rotate({a:.1f})"><rect x="{-L/2:.2f}" y="{-w/2:.2f}" width="{L:.2f}" height="{w:.2f}" rx="{w/2:.2f}" fill="none" stroke="{c}" stroke-width=".66"/></g>'
    return f'<g transform="translate({x:.2f} {y:.2f}) rotate({a:.1f})"><rect x="{-L/2:.2f}" y="{-w/2:.2f}" width="{L:.2f}" height="{w:.2f}" rx="{w/2:.2f}" fill="{c}"/></g>'
for i in range(1, N + 1):
    x, y, a = track((i - .5) * step + 1.5); pos[i] = (x, y, a); red = i in MARK; o.append(link(x, y, a, i % 2 == 1, RED if red else INK, 3.05 if i % 2 else 2.5, i == N))
for i in MARK:
    x, y, a = pos[i]; o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.5" fill="none" stroke="{RED}" stroke-width=".7"/>'); print(i, round(x + 10, 1), round(y + 18, 1), a)
open(f'{OUT}/n02-days.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{"".join(o)}</svg>')
# ---- the card, lettered with a felt pen
G = {'A': [[(0, 10), (3, 0), (6, 10)], [(1.2, 6.4), (4.9, 6.4)]], 'C': [[(6, 1.6), (4, 0), (1.4, .8), (0, 5), (1.3, 9.2), (4, 10), (6.1, 8.5)]], 'D': [[(0, 0), (0, 10), (3.4, 9.5), (5.8, 6.6), (5.7, 3.1), (3.3, .4), (0, 0)]], 'E': [[(5, 0), (0, 0), (0, 10), (5.2, 10)], [(0, 5), (4.2, 5)]], 'F': [[(5.2, 0), (0, 0), (0, 10)], [(0, 5), (4.2, 5)]], 'G': [[(6, 1.5), (3.8, 0), (1.2, .9), (0, 5), (1.3, 9.2), (4, 10), (6.1, 8.3), (6.1, 5.6), (3.7, 5.6)]], 'I': [[(0, 0), (0, 10)]], 'L': [[(0, 0), (0, 10), (4.9, 10)]], 'M': [[(0, 10), (.4, 0), (3.8, 7), (7.1, 0), (7.6, 10)]], 'N': [[(0, 10), (0, 0), (6, 10), (6, 0)]], 'O': [[(3.3, 0), (.8, 1.5), (0, 5), (1, 8.7), (3.3, 10), (5.7, 8.6), (6.5, 5), (5.6, 1.4), (3.3, 0)]], 'R': [[(0, 10), (0, 0), (3.5, .2), (5.2, 2.4), (3.6, 4.9), (0, 5.2)], [(2.6, 5.1), (5.8, 10)]], 'S': [[(5.5, 1.4), (3.2, 0), (.7, 1.2), (.7, 3.6), (4.8, 5.9), (5.6, 8), (3.3, 10), (.1, 8.7)]], 'T': [[(0, 0), (6.2, 0)], [(3.1, 0), (3.1, 10)]], '5': [[(5.2, 0), (.9, 0), (.5, 4.3), (3.3, 3.7), (5.5, 6.2), (4.6, 9.2), (2, 10), (0, 8.8)]], '1': [[(0, 2.2), (2.2, 0), (2.2, 10)]], '0': [[(3, 0), (.7, 1.7), (0, 5), (.8, 8.5), (3, 10), (5.3, 8.5), (6, 5), (5.2, 1.5), (3, 0)]]}
G['È'] = G['E'] + [[(1.2, -2.9), (3.0, -1.5)]]; G['Ì'] = G['I'] + [[(-1.1, -2.9), (.6, -1.5)]]
WD = {k: max(p[0] for s in v for p in s) for k, v in G.items()}; WD['Ì'] = .6
rnd = random.Random(14); CW, CH = 196.0, 84.0; c = [f'<rect x="0" y="0" width="{CW}" height="{CH}" fill="#ffffff"/>']
def smooth(p, n=6):
    if len(p) < 3: return p
    q = []; P = [p[0]] + list(p) + [p[-1]]
    for i in range(1, len(P) - 2):
        for k in range(n): t = k / n; q.append(tuple(.5 * (2 * P[i][j] + (P[i + 1][j] - P[i - 1][j]) * t + (2 * P[i - 1][j] - 5 * P[i][j] + 4 * P[i + 1][j] - P[i + 2][j]) * t * t + (3 * P[i][j] - P[i - 1][j] - 3 * P[i + 1][j] + P[i + 2][j]) * t ** 3) for j in (0, 1)))
    return q + [p[-1]]
CURV = set('CDGORS50')
def word(s, k): return sum(WD[ch] + 2.6 if ch != ' ' else 5.2 for ch in s) * k - 2.6 * k
def put(s, y, k, col, sw):
    x = (CW - word(s, k)) / 2
    for ch in s:
        if ch == ' ': x += 5.2 * k; continue
        dy = rnd.uniform(-.5, .5) * k; r = rnd.uniform(-.03, .03)
        for st in G[ch]:
            p = [(px + rnd.uniform(-.16, .16), py + rnd.uniform(-.16, .16)) for px, py in st]; p = smooth(p) if ch in CURV else p; p = [(x + (a - b * r) * k, y + (b + a * r) * k + dy) for a, b in p]; c.append(f'<path d="{d(p, False)}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')
        x += (WD[ch] + 2.6) * k
put('MIO FIGLIO', 9.5, 1.55, INK, 3.0); put('È INCATENATO COSÌ', 34.5, 1.34, INK, 2.8); put('DA 510 GIORNI', 58, 1.72, RED, 3.3)
open(f'{OUT}/n02-card.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {CW} {CH}">{"".join(c)}</svg>')
