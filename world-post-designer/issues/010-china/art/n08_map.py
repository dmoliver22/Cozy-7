"""Pages 8 and 9: the journeys of this issue, on a map with no borders. One drawing 644 x 447 mm, cut in two at the fold (x = 322). Albers equal-area conic (25 N, 47 N; centre 104 E), about 1:9,100,000.
Land, rivers, lakes: Natural Earth 1:10m (public domain), islands under about 120 square kilometres left out everywhere. Cities: GeoNames (CC BY 4.0). Mountain marks stand where the ranges are and are not to scale.
All land is one colour and no state is named: research_notes/T, 2.3. python3 -P art/n08_map.py images/n08-map.svg images/n09-map.svg [whole.svg]"""
import sys, json, math, os
import numpy as np
from shapely.geometry import LineString, MultiLineString, Polygon, Point, box
from shapely.ops import unary_union
from shapely.ops import linemerge
HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else 'art'
D = json.load(open(HERE + '/geo/asia.json')); ST = json.load(open(HERE + '/n08_stories.json'))
INK, RED, CREAM, GREY = '#141211', '#b5121b', '#faf4e6', '#8d8981'
W, H = 644, 447; S = .1105; X0, Y0 = 372.0, 235.0
r_ = math.radians; n = (math.sin(r_(25)) + math.sin(r_(47))) / 2; C = math.cos(r_(25)) ** 2 + 2 * n * math.sin(r_(25)); rho = lambda la: 6371 / n * math.sqrt(C - 2 * n * math.sin(r_(la))); R0 = rho(35)
def pr(la, lo):
    t = n * r_(lo - 104); p = rho(la); return X0 + p * math.sin(t) * S, Y0 - (R0 - p * math.cos(t)) * S
def path(c, close=True, step=.22):
    out, last = [], None
    for lo, la in c:
        x, y = pr(la, lo)
        if last is None or abs(x - last[0]) + abs(y - last[1]) > step: out.append((x, y)); last = (x, y)
    return 'M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in out) + ('Z' if close else '') if len(out) > 1 else ''
o = []; a = o.append
def dens(c):
    """the clipped frame's long straight edges, broken up so that they bend with the projection"""
    out = [c[0]]
    for p, q in zip(c, c[1:]):
        m = max(1, int(max(abs(p[0] - q[0]), abs(p[1] - q[1])) / 1.0)) if max(abs(p[0] - q[0]), abs(p[1] - q[1])) > 2 else 1
        out += [(p[0] + (q[0] - p[0]) * i / m, p[1] + (q[1] - p[1]) * i / m) for i in range(1, m + 1)]
    return out
LANDP = [dens(c) for c in D['land']]
LD = ''.join(path(c) for c in LANDP)
SEA = box(-9, -9, W + 9, H + 9).difference(unary_union([Polygon([pr(la, lo) for lo, la in c]).buffer(0).simplify(.6) for c in LANDP]))
a(f'<defs><clipPath id="sea"><path d="M-9 -9H{W+9}V{H+9}H-9Z{LD}" clip-rule="evenodd"/></clipPath><clipPath id="page"><rect width="{W}" height="{H}"/></clipPath></defs>')
a(f'<g clip-path="url(#page)"><rect width="{W}" height="{H}" fill="{RED}"/>')
# the sea, in the scales that Chinese and Japanese pictures use for waves
g = []; r = 9.0
clear = ST['clear']
for j, y in enumerate(np.arange(-9, H + 2 * r, r * .5)):
    for i, x in enumerate(np.arange(-18, W + 2 * r, 2 * r)):
        cx = x + (r if j % 2 else 0)
        if not SEA.intersects(Point(cx, y - r / 2).buffer(r)): continue
        if any(x0 - r * .7 < cx < x1 + r * .7 and y0 - r * .2 < y < y1 + r * 1.0 for x0, y0, x1, y1 in clear): continue
        for k, rr in enumerate((r, r * .74, r * .48, r * .22)):
            # the visible part of each scale: what the next row does not cover
            aa = np.linspace(math.pi, 2 * math.pi, 25); pts = [(cx + rr * math.cos(t), y + rr * math.sin(t)) for t in aa]
            keep = [p for p in pts if all((p[0] - cx - s * r) ** 2 + (p[1] - y - r * .5) ** 2 >= r * r - .02 for s in (-1, 1)) and (p[0] - cx) ** 2 + (p[1] - y - r) ** 2 >= r * r - .02]
            if len(keep) > 1: g.append('M' + 'L'.join(f'{px:.2f} {py:.2f}' for px, py in keep))
a(f'<g clip-path="url(#sea)"><path d="{"".join(g)}" fill="none" stroke="{CREAM}" stroke-opacity=".62" stroke-width=".28"/><path d="{LD}" fill="none" stroke="{CREAM}" stroke-width="3.2"/><path d="{LD}" fill="none" stroke="{RED}" stroke-width="2.3"/></g>')
a(f'<path d="{LD}" fill="{CREAM}" stroke="{INK}" stroke-width=".32" stroke-linejoin="round"/>')
inbox = lambda c: any(x0 < x < x1 and y0 < y < y1 for x, y in [pr(sum(q[1] for q in c) / len(c), sum(q[0] for q in c) / len(c))] for x0, y0, x1, y1 in ST['bare'])
LAK = ''.join(path(l['c']) for l in D['lakes'] if not inbox(l['c'])); a(f'<path d="{LAK}" fill="{RED}" stroke="{INK}" stroke-width=".22"/>')
# rivers
def river(names):
    ls = [LineString(x['c']) for x in D['rivers'] if x['n'] in names and len(x['c']) > 1]; m = linemerge(MultiLineString(ls)) if len(ls) > 1 else ls[0]
    return sorted(m.geoms if hasattr(m, 'geoms') else [m], key=lambda q: -q.length)
def brush(c, w0, w1, col=INK):
    p = np.array([pr(la, lo) for lo, la in c]); L = LineString(p); m = int(L.length / .5); q = np.array([L.interpolate(k / m, normalized=True).coords[0] for k in range(m + 1)])
    k = np.ones(3) / 3; q[1:-1, 0] = np.convolve(q[:, 0], k, 'valid'); q[1:-1, 1] = np.convolve(q[:, 1], k, 'valid')
    d = np.gradient(q, axis=0); d /= np.maximum(np.hypot(*d.T), 1e-6)[:, None]; nn = np.stack([-d[:, 1], d[:, 0]], 1); t = np.linspace(0, 1, len(q)); w = (w0 + (w1 - w0) * t ** .8) * (1 + .10 * np.sin(t * 41) + .06 * np.sin(t * 97 + 1)) / 2
    w[-3:] *= np.array([.9, .7, .4]); e = np.vstack([q + nn * w[:, None], (q - nn * w[:, None])[::-1]])
    a(f'<path fill="{col}" d="M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in e) + 'Z"/>')
thin = [('Lancang', 'Mekong', 'Za'), ('Nu', 'Salween'), ('Yarlung', 'Dihang', 'Brahmaputra', 'Maquan'), ('Ganges',), ('Indus', 'Shiquan'), ('Xi', 'Xun', 'Hongshui', 'Nanpan'), ('Tarim', 'Yarkant'), ('Min',), ('Amu Darya', 'Pamir', 'Panj'), ('Ayeyarwady', "N'Mai")]
for t in thin:
    try: c = river(t)
    except IndexError: continue
    a('<path fill="none" stroke="%s" stroke-width=".34" stroke-linejoin="round" d="%s"/>' % (INK, ''.join(path(q.coords, False) for q in c)))
# mountains
RNG = {'him': ([(74, 35), (77, 32.6), (80, 30.4), (84, 28.6), (88, 27.8), (92, 28), (95.5, 29.4)], 8.6, .92), 'kun': ([(75.5, 37.6), (80, 36), (85, 36.4), (90, 36), (95, 35.6), (100, 34.4)], 6, 1.15), 'tie': ([(71, 41.3), (76, 41.2), (80, 42.1), (85, 43.2), (89, 43.4), (93.5, 43)], 6.4, 1.0),
       'qil': ([(95.6, 39.2), (98.8, 38.6), (102, 37.4)], 4.6, 1.0), 'qin': ([(105.5, 34), (108, 33.9), (110.5, 33.9)], 3.8, 1.0),
       'hen': ([(98.6, 31.6), (99.4, 29), (99.6, 26.5)], 5.2, 1.2), 'hen2': ([(101.8, 31.4), (102.1, 29.2)], 4.8, 1.1), 'nan': ([(109.5, 25.7), (112.5, 25.2), (115.5, 25.4)], 3.4, 1.2), 'wuy': ([(116.6, 26.6), (118.2, 28)], 3.2, 1.1), 'kar': ([(73.5, 36.6), (76.5, 35.6)], 7.6, .8), 'pam': ([(71.5, 38.8), (73.4, 38.6)], 6.2, .9), 'gan': ([(82, 31.4), (87, 30.6), (91, 30.4)], 5, 1.4)}
hills = []; rg = np.random.default_rng(10)
for key, (pts, s, gap) in RNG.items():
    q = LineString([pr(la, lo) for lo, la in pts]); k = max(2, int(q.length / (s * gap)))
    for i in range(k + 1):
        p = q.interpolate(i / k, normalized=True); z = s * rg.uniform(.78, 1.18); hills.append((p.y + rg.uniform(-.2, .2) * s, p.x + rg.uniform(-.12, .12) * s, z))
        if s > 5.5: hills.append((p.y + s * rg.uniform(.30, .5), p.x + s * gap * .5 + rg.uniform(-.1, .1) * s, z * .62))
def hill(x, y, s, seed):
    r = np.random.default_rng(seed); px = x + r.uniform(-.08, .08) * s; top = y - s * r.uniform(.92, 1.08); wl, wr = s * .62, s * .66
    L = [(x - wl, y), (x - wl * .62, y - s * .34 + r.uniform(-.04, .04) * s), (x - wl * .34, y - s * .52), (px, top)]; Rr = [(px, top), (x + wr * .22, y - s * .62), (x + wr * .46, y - s * .46 + r.uniform(-.04, .04) * s), (x + wr, y)]
    pts = L + Rr[1:]; out = f'<path fill="{CREAM}" d="M' + 'L'.join(f'{u:.2f} {v:.2f}' for u, v in pts) + 'Z"/>'
    ridge = [(px, top), (px + s * .05, y - s * .66), (px - s * .03, y - s * .4), (px + s * .07, y - s * .16)]
    d = []; m = max(5, int(s * 1.5))
    for i in range(1, m):                                                                  # the dark side: strokes that fall away from the ridge
        t = i / m; f = lambda P: (np.interp(t, np.linspace(0, 1, len(P)), [q[0] for q in P]), np.interp(t, np.linspace(0, 1, len(P)), [q[1] for q in P])); u, v = f(ridge); u2, v2 = f(Rr); d.append(f'M{u:.2f} {v:.2f}L{u2:.2f} {v2 + s * .10 * (1 - t):.2f}')
    out += f'<path fill="none" stroke="{INK}" stroke-width="{.15 + s * .017:.2f}" stroke-linecap="round" d="{"".join(d)}"/><path fill="none" stroke="{INK}" stroke-width="{.2 + s * .022:.2f}" stroke-linejoin="round" stroke-linecap="round" d="M' + 'L'.join(f'{u:.2f} {v:.2f}' for u, v in L) + f'"/><path fill="none" stroke="{INK}" stroke-width="{.26 + s * .04:.2f}" stroke-linejoin="round" stroke-linecap="round" d="M' + 'L'.join(f'{u:.2f} {v:.2f}' for u, v in Rr) + '"/>'
    return out
for i, (y, x, s) in enumerate(sorted(hills)): a(hill(x, y, s, i))
def chain(names, mouth):
    """the pieces of a river joined from its source to its mouth, over the lakes and gaps between them"""
    ps = [list(q.coords) for q in river(names)]; dd = lambda u, v: math.hypot((u[0] - v[0]) * .85, u[1] - v[1]); end = mouth; out = []
    while ps:
        k = min(range(len(ps)), key=lambda i: min(dd(ps[i][0], end), dd(ps[i][-1], end))); q = ps.pop(k)
        if min(dd(q[0], end), dd(q[-1], end)) > 2.2: break
        if dd(q[0], end) < dd(q[-1], end): q = q[::-1]
        out = q + out; end = out[0]
    return out
hu = chain({'Huang'}, (119.1, 37.7)); yz = chain({'Chang Jiang', 'Yangtze', 'Jinsha', 'Tongtian', 'Tuotuo'}, (121.8, 31.4))
brush(hu, .5, 2.8); brush(yz, .5, 3.2); print('rivers', hu[0], hu[-1], yz[0], yz[-1])
# journeys
def curve(p, q, b):
    (x0, y0), (x1, y1) = p, q; mx, my = (x0 + x1) / 2, (y0 + y1) / 2; dx, dy = x1 - x0, y1 - y0; cx, cy = mx - dy * b, my + dx * b; t = np.linspace(0, 1, 120)[:, None]
    return (1 - t) ** 2 * np.array([[x0, y0]]) + 2 * t * (1 - t) * np.array([[cx, cy]]) + t * t * np.array([[x1, y1]])
P = lambda q: 'M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in q)
def head(q, s, col):
    e = q[-1]; d = e - q[-10]; d /= np.hypot(*d); m = np.array([-d[1], d[0]]); b = e - d * s; pts = [e + d * .3, b + m * s * .46, b + d * s * .22, b - m * s * .46]
    return f'<path fill="{col}" d="M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in pts) + 'Z"/>'
dots = []
for j in ST['journeys']:
    pts = [pr(*ST['places'][k]) if isinstance(k, str) else k for k in j['via']]; w = j.get('w', 1.9)
    for i, (p, q) in enumerate(zip(pts, pts[1:])):
        c = curve(p, q, j.get('bend', [0] * 9)[i] if isinstance(j.get('bend'), list) else j.get('bend', 0)); last = i == len(pts) - 2; col = j.get('col', RED)
        body = c if not last else np.array([u for u in c if np.hypot(*(u - c[-1])) > 3.2] or c[:2]); dash = f' stroke-dasharray="{j["dash"]}"' if 'dash' in j and i >= j.get('dashfrom', 0) else ''
        a(f'<path d="{P(body)}" fill="none" stroke="{CREAM}" stroke-width="{w + 1.7}" stroke-linecap="round"/><path d="{P(body)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="{"butt" if dash else "round"}"{dash}/>')
        if last and not j.get('nohead'): a(head(c, 6.4, CREAM)); a(head(c, 5.4, col))
    dots += ([] if j.get('nodot') else [pts[0]]) + ([pts[-1]] if j.get('enddot') else []) + pts[1:-1]
for l in ST['leaders']: a(f'<path d="M{l[0]} {l[1]}L{l[2]} {l[3]}" stroke="{l[5]}" stroke-width="1.7"/><path d="M{l[0]} {l[1]}L{l[2]} {l[3]}" stroke="{l[4]}" stroke-width=".55"/>')
for x, y in dots: a(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.3" fill="{RED}" stroke="{CREAM}" stroke-width=".7"/>')
for k in ST['spots']: x, y = pr(*ST['places'][k]); a(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.3" fill="{RED}" stroke="{CREAM}" stroke-width=".7"/>')
for c in ST['cities']: x, y = pr(*ST['places'][c['k']]); (None if c.get('nodot') else a(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.05" fill="{INK}" stroke="{CREAM}" stroke-width=".4"/>'))
import base64
FONTS = HERE + '/../../../fonts/'
face = lambda fam, f, wt, st='normal': f'@font-face{{font-family:"{fam}";font-weight:{wt};font-style:{st};src:url(data:font/woff2;base64,{base64.b64encode(open(FONTS + f, "rb").read()).decode()})}}'
CSS = face('L', 'WPLabel-400-latin.woff2', 400) + face('R', 'WPRead-400i-latin.woff2', 400, 'italic')
def T(x, y, t, sz, fam='L', fill=INK, an='start', ls=0, rot=0, halo=CREAM, hw=.9):
    a(f'<text x="{x:.2f}" y="{y:.2f}" font-family="{fam}" font-size="{sz}" fill="{fill}" text-anchor="{an}"' + (' font-style="italic"' if fam == 'R' else '') + (f' letter-spacing="{ls}"' if ls else '') + (f' transform="rotate({rot} {x:.2f} {y:.2f})"' if rot else '') + (f' stroke="{halo}" stroke-width="{hw}" stroke-linejoin="round" paint-order="stroke"' if halo else '') + f'>{t}</text>')
for c in ST['cities']:
    x, y = pr(*ST['places'][c['k']]); d_ = c.get('d', 'r'); nm = c.get('n', c['k']); G = 1.3 if c.get('nodot') else 0
    T(*{'r': (x + 2.4 + G, y + 1.05), 'l': (x - 2.4 - G, y + 1.05), 't': (x, y - 2.4 - G), 'b': (x, y + 4.2 + G)}[d_], nm, 3.1, an={'r': 'start', 'l': 'end', 't': 'middle', 'b': 'middle'}[d_], fill=CREAM if c.get('sea') else INK, halo=RED if c.get('sea') else CREAM)
for l in ST['names']: T(l['x'], l['y'], l['t'], l.get('s', 5), 'R', fill=l.get('c', INK), an='middle', ls=l.get('ls', .2), rot=l.get('rot', 0), halo=l.get('halo', CREAM))
o.insert(0, f'<style>{CSS}text{{font-kerning:normal}}</style>')
a('</g>')
body = ''.join(o)
def out(f, x0, w): open(f, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} 0 {w} {H}" width="{w}mm" height="{H}mm">{body}</svg>')
if len(sys.argv) > 3: out(sys.argv[3], 0, W)
out(sys.argv[1], 0, 322); out(sys.argv[2], 322, 322)
json.dump({k: [round(v, 1) for v in pr(*c)] for k, c in ST['places'].items()}, open('/tmp/claude-0/s/504754327388/scratchpad/newlook/places.json', 'w'))
