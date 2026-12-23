"""Page 7 drawings. Usage: python3 p07_drawings.py journeys out.svg

journeys: where the Codex Regius and the Flatey Book went, and when (154 x 96 mm).
Sources: Bellows, The Poetic Edda (1923), introduction: the Codex Regius found in 1643 by Bishop Brynjólfur of Skálholt.
Vigfusson, Sturlunga saga (1878), Prolegomena pp. cxlv-cxlviii, ccv: the 1662 list of the bishop's gifts to the King; Árni Magnússon,
the fire of October 1728, his death in January 1730, almost all his vellums saved. Reeves, The Finding of Wineland the Good (1890),
pp. 53-54: the Flatey Book given at the boat. Government of Iceland (stjornarradid.is, 2020): 1928 Brúarfoss, the 1961 law, Vædderen
on 21 April 1971, the last division agreed in 1986. Land: Natural Earth 1:10m countries (public domain). Routes are schematic.
"""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB

CLAY = '#e6dcc6'; GRAVEL = '#d3cbbb'
NE = os.environ.get('NE', '/tmp/claude-0/s/504754327388/scratchpad/geo/ne_10m_admin_0_countries.geojson')
mode, out = sys.argv[1], sys.argv[2]


def smooth(pts):
    """Catmull-Rom through pts, as an SVG path."""
    d = [f'M {pts[0][0]:.2f},{pts[0][1]:.2f}']
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i else pts[i]
        p1, p2 = pts[i], pts[i + 1]
        p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f'C {c1[0]:.2f},{c1[1]:.2f} {c2[0]:.2f},{c2[1]:.2f} {p2[0]:.2f},{p2[1]:.2f}')
    return ' '.join(d)


if mode == 'journeys':
    W, H, o = start('154x96')
    o.pop(2)
    text(o, 0, 4.6, 'TWO BOOKS, THERE AND BACK', size=4.4, fam='Oswald', weight=600, ls=0.4)
    text(o, 0, 8.9, 'Where the Codex Regius and the Flatey Book went, and when. Routes are drawn schematically.', size=2.6, italic=True, fill=SOFT)

    # map panel
    MX, MY, MW, MH = 0, 11.5, 100, 60
    LAT0, LAT1 = 54.4, 67.4
    KY = MH / (LAT1 - LAT0)
    KX = KY * math.cos(math.radians(61))
    LON0 = -28.6
    def pj(lon, lat): return (MX + (lon - LON0) * KX, MY + (LAT1 - lat) * KY)
    LON1 = LON0 + MW / KX
    o.append(f'<defs><clipPath id="m"><rect x="{MX}" y="{MY}" width="{MW}" height="{MH}"/></clipPath></defs>')
    o.append(f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="#ffffff" stroke="{INK}" stroke-width="0.3"/>')
    o.append('<g clip-path="url(#m)">')
    for lat in range(55, 68, 5):
        y = pj(0, lat)[1]
        o.append(f'<line x1="{MX}" y1="{y:.2f}" x2="{MX + MW}" y2="{y:.2f}" stroke="{SAND}" stroke-width="0.3"/>')
    for lon in range(-20, 20, 10):
        x = pj(lon, 60)[0]
        o.append(f'<line x1="{x:.2f}" y1="{MY}" x2="{x:.2f}" y2="{MY + MH}" stroke="{SAND}" stroke-width="0.3"/>')
    g = json.load(open(NE))
    for f in g['features']:
        geom = f['geometry']
        polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
        for poly in polys:
            ring = poly[0]
            if not any(LON0 - 3 < x < LON1 + 3 and LAT0 - 3 < y < LAT1 + 3 for x, y in ring): continue
            pts, last = [], None
            for x, y in ring:
                p = pj(x, y); q = (round(p[0], 1), round(p[1], 1))
                if q != last: pts.append(q); last = q
            if len(pts) < 3: continue
            fill = CLAY if f['properties'].get('ADMIN') == 'Iceland' else SAND
            o.append(f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{fill}" stroke="{PALE}" stroke-width="0.18"/>')
    # routes
    out_route = [(-20.9, 63.75), (-15.5, 62.75), (-8.5, 61.25), (-1.5, 59.7), (5.0, 58.3), (9.6, 57.85), (11.6, 56.9), (12.45, 55.85)]
    home_route = [(12.45, 55.6), (11.0, 56.45), (9.2, 57.25), (4.2, 57.55), (-3.0, 58.95), (-10.0, 60.55), (-17.5, 62.55), (-22.9, 63.55), (-22.4, 63.98)]
    o.append(f'<path d="{smooth([pj(*p) for p in out_route])}" fill="none" stroke="{INK}" stroke-width="0.45" stroke-dasharray="1.2 0.9"/>')
    o.append(f'<path d="{smooth([pj(*p) for p in home_route])}" fill="none" stroke="{RED}" stroke-width="0.75"/>')
    hx, hy = pj(-22.4, 63.98)
    o.append(f'<path d="M {hx - 1.3:.2f},{hy + 0.9:.2f} L {hx:.2f},{hy:.2f} L {hx + 0.2:.2f},{hy + 1.6:.2f}" fill="none" stroke="{RED}" stroke-width="0.75"/>')
    o.append('</g>')

    def halo(x, y, s, size, anchor='start', fam='Newsreader', weight=400, fill=INK, italic=False, ls=0):
        st = ' font-style="italic"' if italic else ''
        o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" font-family="{fam}" font-weight="{weight}" '
                 f'fill="{fill}" letter-spacing="{ls}" stroke="#ffffff" stroke-width="0.6" paint-order="stroke"{st}>{s}</text>')
    def marker(n, lon, lat, lx, ly, col=INK):
        x, y = pj(lon, lat)
        o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.7" fill="{col}" stroke="#ffffff" stroke-width="0.3"/>')
        if (lx, ly) != (x, y):
            o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{lx:.2f}" y2="{ly:.2f}" stroke="{INK}" stroke-width="0.2"/>')
        o.append(f'<circle cx="{lx:.2f}" cy="{ly:.2f}" r="1.75" fill="{col}" stroke="#ffffff" stroke-width="0.35"/>')
        text(o, lx, ly + 0.95, str(n), size=2.5, anchor='middle', fam='Oswald', weight=600, fill='#ffffff')
    marker(1, -22.92, 65.37, 9.0, 20.5)
    marker(2, -20.52, 64.13, 28.0, 26.6)
    marker(3, 12.57, 55.68, 90.0, 57.0)
    marker(4, 12.57, 55.68, 95.0, 61.5)
    marker(5, -21.94, 64.15, 6.5, 33.0, RED)
    def along(route, i, t, s, off, size, fam='Newsreader', weight=400, fill=INK, italic=False):
        a, b = pj(*route[i]), pj(*route[i + 1])
        if b[0] < a[0]: a, b, t = b, a, 1 - t
        ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        nx, ny = -math.sin(math.radians(ang)), math.cos(math.radians(ang))
        x, y = a[0] + (b[0] - a[0]) * t + nx * off, a[1] + (b[1] - a[1]) * t + ny * off
        st = ' font-style="italic"' if italic else ''
        o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="middle" font-size="{size}" font-family="{fam}" font-weight="{weight}" fill="{fill}" '
                 f'stroke="#ffffff" stroke-width="0.6" paint-order="stroke" transform="rotate({ang:.1f} {x:.2f} {y:.2f})"{st}>{s}</text>')
    halo(23.0, 21.0, 'ICELAND', 2.6, fam='Oswald', weight=600, ls=0.3, fill=SOFT)
    halo(60.0, 24.0, 'NORWAY', 2.4, fam='Oswald', weight=500, ls=0.3, fill=SOFT)
    halo(30.0, 66.0, 'SCOTLAND', 2.2, fam='Oswald', weight=500, ls=0.3, fill=SOFT)
    halo(79.5, 66.5, 'DENMARK', 2.2, fam='Oswald', weight=500, ls=0.3, fill=SOFT)
    fx, fy = pj(-6.9, 62.05)
    halo(fx + 1.6, fy - 1.6, 'Faroes', 2.2, italic=True, fill=SOFT)
    along(out_route, 2, 0.55, 'the bishop’s gifts, by 1662', -1.3, 2.35, italic=True)
    along(home_route, 5, 0.5, 'home, 21 April 1971', 6.4, 2.5, fam='Oswald', weight=600, fill=RED)

    # numbered notes
    NX = 104.5
    notes = [
        (1, INK, 'FLATEY', ['A farmer who would not sell', 'the Flatey Book gives it to', 'Bishop Brynjólfur at the boat.']),
        (2, INK, 'SKÁLHOLT, 1643', ['The bishop has the book of', 'poems, the Codex Regius.']),
        (3, INK, 'COPENHAGEN, BY 1662', ['Both books are in the', 'King’s library.']),
        (4, INK, 'COPENHAGEN, OCTOBER 1728', ['Fire. Almost all of Árni', 'Magnússon’s vellums survive.']),
        (5, RED, 'REYKJAVÍK, 21 APRIL 1971', ['The Danish warship Vædderen', 'brings the two books home.']),
    ]
    y = 14.2
    for n, col, head, lines in notes:
        o.append(f'<circle cx="{NX + 1.75:.2f}" cy="{y - 0.9:.2f}" r="1.75" fill="{col}"/>')
        text(o, NX + 1.75, y + 0.05, str(n), size=2.5, anchor='middle', fam='Oswald', weight=600, fill='#ffffff')
        text(o, NX + 5.0, y, head, size=2.6, fam='Oswald', weight=600, fill=col, ls=0.15)
        for k, s in enumerate(lines):
            text(o, NX + 5.0, y + 3.3 + k * 3.05, s, size=2.45)
        y += 3.3 + len(lines) * 3.05 + 2.6

    # timeline
    AY = 84.0
    T0, T1, TX0, TX1 = 1640, 2000, 2.0, 152.0
    def tx(yr): return TX0 + (yr - T0) * (TX1 - TX0) / (T1 - T0)
    o.append(f'<line x1="{TX0}" y1="{AY}" x2="{TX1}" y2="{AY}" stroke="{INK}" stroke-width="0.3"/>')
    for yr in range(1650, 2001, 50):
        x = tx(yr)
        o.append(f'<line x1="{x:.2f}" y1="{AY - 0.8}" x2="{x:.2f}" y2="{AY + 0.8}" stroke="{SOFT}" stroke-width="0.25"/>')
    o.append(f'<rect x="{tx(1662):.2f}" y="{AY - 1.7}" width="{tx(1971) - tx(1662):.2f}" height="3.4" fill="{RED}"/>')
    text(o, (tx(1662) + tx(1971)) / 2, AY + 0.85, 'THE CODEX REGIUS IN DENMARK: 309 YEARS', size=2.4, anchor='middle', fam='Oswald', weight=600, fill='#ffffff', ls=0.3)
    def ev(yr, label, above, row=0, anchor='start', col=INK):
        x = tx(yr)
        y1 = AY - 1.7 if above else AY + 1.7
        ly = (AY - 4.6 - row * 3.4) if above else (AY + 6.4 + row * 3.4)
        o.append(f'<line x1="{x:.2f}" y1="{y1:.2f}" x2="{x:.2f}" y2="{(ly + 0.8) if above else (ly - 2.4):.2f}" stroke="{col}" stroke-width="0.25"/>')
        dx = 0.6 if anchor == 'start' else -0.6
        o.append(f'<text x="{x + dx:.2f}" y="{ly:.2f}" text-anchor="{anchor}" font-size="2.35"><tspan font-family="Oswald" font-weight="600" fill="{col}">{yr} </tspan>'
                 f'<tspan font-family="Newsreader" fill="{INK}">{label}</tspan></text>')
    ev(1643, 'the bishop has the poems', True)
    ev(1662, 'gifts to the King', False)
    ev(1728, 'Copenhagen burns', True)
    ev(1730, 'Árni Magnússon dies', False)
    ev(1928, 'first archives come home', True, anchor='end')
    ev(1961, 'Danish law to return them', False, anchor='end')
    ev(1971, 'the books come home', True, row=1, anchor='end', col=RED)
    ev(1986, 'last division agreed', False, row=1, anchor='end')
    finish(o, out, mode)
