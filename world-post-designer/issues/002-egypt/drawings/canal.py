"""The Suez Canal from Port Said to Suez, with the fifteen ships of 1967. 154 x 118 mm.
python3 -I canal.py <geo dir> out.svg"""
import json, math, sys
G = sys.argv[1]; OUT = sys.argv[2]
W, H = 154.0, 118.0
INK = '#1d1b18'; RED = '#B5121B'; LAND = '#f3eee2'; FOREIGN = '#ebe6d9'; SEA = '#ffffff'; GREY = '#8d877b'; SOFT = '#4a463f'
def load(n): return json.load(open(f'{G}/{n}.geojson', encoding='utf-8'))
MW = 64.0                                   # the map takes the left 64 mm
LA1, LA0 = 31.42, 29.84
ky = (H - 2) / (LA1 - LA0); kx = ky * math.cos(math.radians(30.6)); LO0 = 32.33 - (MW / kx) / 2
def proj(la, lo): return (lo - LO0) * kx, 1 + (LA1 - la) * ky
countries = load('ne_10m_admin_0_countries')['features']; rivers = load('ne_10m_rivers_lake_centerlines')['features']; lakes = load('ne_10m_lakes')['features']
egypt = [f for f in countries if f['properties']['ADMIN'] == 'Egypt'][0]
def polys(f):
    g = f['geometry']; return g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
def lines(f):
    g = f['geometry']; return g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]
BOX = (LO0 - 0.3, LA0 - 0.3, LO0 + MW / kx + 0.3, LA1 + 0.3)
def inbox(ring): return any(BOX[0] <= x <= BOX[2] and BOX[1] <= y <= BOX[3] for x, y, *_ in ring)
def ppath(f):
    d = []
    for poly in polys(f):
        if not inbox(poly[0]): continue
        for ring in poly:
            pts = [proj(y, x) for x, y, *_ in ring]
            d.append('M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts) + 'Z')
    return ''.join(d)
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Newsreader" fill="{INK}">', f'<rect width="{W}" height="{H}" fill="#fff"/>',
     f'<clipPath id="m"><rect x="0" y="0" width="{MW}" height="{H}"/></clipPath><g clip-path="url(#m)">', f'<rect x="0" y="0" width="{MW}" height="{H}" fill="{SEA}"/>']
o.append(f'<path d="{ppath(egypt)}" fill="{LAND}" stroke="{INK}" stroke-width="0.3"/>')
# lakes: the Great Bitter Lake from Natural Earth; the others sketched
gbl = ''.join(ppath(f) for f in lakes if f['properties'].get('name') == 'Great Bitter Lake')
HAND = {'Manzala': [(31.85,31.45),(32.05,31.50),(32.28,31.35),(32.25,31.10),(32.00,31.05),(31.85,31.20)],
        'Little Bitter': [(32.38,30.28),(32.45,30.30),(32.48,30.20),(32.42,30.16),(32.37,30.22)],
        'Timsah': [(32.27,30.595),(32.31,30.61),(32.345,30.575),(32.31,30.55),(32.275,30.56)],
        'Ballah': [(32.30,30.78),(32.33,30.80),(32.35,30.74),(32.32,30.72)]}
hand = ''.join('M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in (proj(la, lo) for lo, la in v)) + 'Z' for v in HAND.values())
o.append(f'<path d="{gbl}{hand}" fill="{SEA}" stroke="{INK}" stroke-width="0.3"/>')
canal = ''
for f in rivers:
    if (f['properties'].get('name') or '') == 'Suez Canal':
        for part in lines(f):
            pts = [proj(y, x) for x, y, *_ in part]
            canal += 'M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts)
o.append(f'<path d="{canal}" fill="none" stroke="{INK}" stroke-width="0.9" stroke-linejoin="round"/><path d="{canal}" fill="none" stroke="{SEA}" stroke-width="0.35" stroke-linejoin="round"/>')
# the ships: fourteen in the Great Bitter Lake, one in Lake Timsah
def ship(x, y, s=1.0, col=INK):
    o.append(f'<g transform="translate({x:.2f},{y:.2f}) scale({s})"><path d="M-2.2,0 L2.4,0 L1.7,1.0 L-1.9,1.0Z M-0.9,0 v-0.9 h1.6 v0.9 M0.4,-0.9 v-0.6" fill="{col}" stroke="{col}" stroke-width="0.25" stroke-linejoin="round"/></g>')
cx, cy = proj(30.33, 32.40)
for i, (dx, dy) in enumerate([(-6,-6),(-2,-6.5),(2,-5.5),(-7,-2),(-3,-2.5),(1,-1.5),(5,-2),(-6,2),(-2,1.5),(2,2.5),(6,2),(-4,5.5),(0,6),(4,5.5)]):
    ship(cx + dx * 0.55, cy + dy * 0.55, 0.75)
tx, ty = proj(30.58, 32.31); ship(tx, ty, 0.75, RED)
def lab(text, la, lo, size=2.4, fam='Oswald', italic=False, fill=INK, anchor='start', dx=1.6, dy=0.8, rot=0):
    x, y = proj(la, lo); st = ' font-style="italic"' if italic else f' font-family="{fam}"'
    o.append(f'<text x="{x+dx:.2f}" y="{y+dy:.2f}" text-anchor="{anchor}" font-size="{size}" fill="{fill}"{st} transform="rotate({rot} {x+dx:.2f} {y+dy:.2f})">{text}</text>')
for name, la, lo, anc in [('Port Said',31.26,32.29,'end'),('Ismailia',30.59,32.26,'end'),('Suez',29.97,32.53,'end'),('Qantara',30.86,32.31,'end'),('Port Fuad',31.25,32.32,'start'),('Fayed',30.32,32.30,'end')]:
    x, y = proj(la, lo); o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.7" fill="{INK}"/>')
    lab(name, la, lo, 2.4, anchor=anc, dx=(-1.6 if anc == 'end' else 1.6))
lab('MEDITERRANEAN', 31.375, 32.03, 2.6, fill='#b3ada1', italic=True, dx=0, dy=0)
lab('Lake Manzala', 31.17, 31.95, 2.2, fill='#8d877b', italic=True, dx=0)
lab('Lake Timsah', 30.545, 32.36, 2.0, fill='#8d877b', italic=True, dx=0)
lab('GREAT', 30.40, 32.60, 2.4, fill='#8d877b', italic=True, dx=0); lab('BITTER', 30.36, 32.60, 2.4, fill='#8d877b', italic=True, dx=0); lab('LAKE', 30.32, 32.60, 2.4, fill='#8d877b', italic=True, dx=0)
lab('Little Bitter Lake', 30.15, 32.50, 2.0, fill='#8d877b', italic=True, dx=0)
lab('Gulf of Suez', 29.88, 32.60, 2.2, fill='#8d877b', italic=True, dx=0, rot=0)
lab('SINAI', 30.75, 32.60, 3.4, fill='#a39d91', dx=0, anchor='middle'); lab('held by Israel', 30.69, 32.60, 2.0, fill='#a39d91', italic=True, dx=0, anchor='middle'); lab('1967 to 1982', 30.64, 32.60, 2.0, fill='#a39d91', italic=True, dx=0, anchor='middle')
lab('EGYPT', 30.75, 32.02, 3.4, fill='#a39d91', dx=0)
lab('the Observer, alone', 30.60, 32.35, 2.0, fill=RED, italic=True, dx=0, dy=-0.6)
o.append('</g>')
o.append(f'<rect x="0.2" y="0.2" width="{MW-0.2:.2f}" height="{H-0.4}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
bx, by = 3, H - 4
o.append(f'<rect x="{bx}" y="{by}" width="{20*ky/111:.2f}" height="1.1" fill="{INK}"/><text x="{bx+10*ky/111:.2f}" y="{by-1.0:.2f}" text-anchor="middle" font-size="2.0" font-family="Oswald">20 km</text>')
o.append(f'<g transform="translate({MW-6},{H-9})"><path d="M0,-5 L1.4,1 L0,0 L-1.4,1Z" fill="{INK}"/><text y="-6" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="2.6">N</text></g>')
# the register of ships
X = MW + 6; y = 9
def t(x, y, s, size=2.6, fam='Newsreader', weight=400, fill=INK, italic=False, ls=0, anchor='start'):
    st = ' font-style="italic"' if italic else ''
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" font-family="{fam}" font-weight="{weight}" fill="{fill}" letter-spacing="{ls}"{st}>{s}</text>')
t(X, y, 'THE FIFTEEN SHIPS', 4.2, 'Oswald', 500, ls=1.0); y += 4.6
t(X, y, 'Fourteen anchored in the Great Bitter Lake from June 1967;', 2.5, italic=True, fill=SOFT); y += 3.4
t(X, y, 'the Observer waited alone in Lake Timsah.', 2.5, italic=True, fill=SOFT); y += 6
FLEET = [('UNITED KINGDOM', ['Agapenor', 'Melampus', 'Port Invercargill', 'Scottish Star']), ('WEST GERMANY', ['Münsterland', 'Nordwind']), ('SWEDEN', ['Killara', 'Nippon']),
         ('POLAND', ['Djakarta', 'Bolesław Bierut']), ('UNITED STATES', ['African Glen', 'Observer (Lake Timsah)']), ('BULGARIA', ['Vasil Levsky']), ('FRANCE', ['Essayons, formerly Sindh']), ('CZECHOSLOVAKIA', ['Lednice'])]
col = 0; y0 = y; colw = (W - X - 4) / 2
for flag, ships in FLEET:
    need = 4.2 + 3.6 * len(ships) + 2.2
    if y + need > H - 16 and col == 0: col = 1; y = y0
    x = X + col * colw
    t(x, y, flag, 2.4, 'Oswald', 500, SOFT, ls=0.7); y += 3.8
    for sname in ships:
        ship(x + 2.4, y - 0.9, 0.7, RED if sname.startswith('Observer') else INK); t(x + 6, y, sname, 2.7, italic=True); y += 3.6
    y += 2.0
t(X, H - 11, 'The canal: 193 km from Port Said to Suez, opened 17 November 1869.', 2.3, fill=SOFT); 
t(X, H - 7.8, 'Closed on 5 June 1967, the first day of the war; reopened 5 June 1975.', 2.3, fill=SOFT)
t(X, H - 4.6, 'Ship list after Witthöft (2015) and Senker (2017); positions in the lake are schematic.', 2.0, italic=True, fill='#8d877b')
o.append(f'<rect x="0.2" y="0.2" width="{W-0.4}" height="{H-0.4}" fill="none" stroke="{INK}" stroke-width="0.3"/></svg>')
open(OUT, 'w', encoding='utf-8').write('\n'.join(o)); print('canal ok, mm per km', round(ky/111, 3))
