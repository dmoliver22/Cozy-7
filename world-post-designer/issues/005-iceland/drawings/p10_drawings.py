"""Page 10 drawings. Usage: python3 p10_drawings.py atlantic|sun|plate out.svg

atlantic: the North Atlantic in days' sailing (206.67 x 158 mm). Sailing figures in dœgr from Landnámabók (Hauksbók text,
  Origines Islandicae vol. 1 pp. 14-15; Ellwood 1898; Reeves 1890 p. 173) and Eiríks saga (Reeves 1890 pp. 42-43): Stad to
  Horn 7; Snæfellsnes to Hvarf 4; Reykjanes to Ireland 3, 5 or 8 by manuscript and translator; Kolbeinsey north to the
  empty coast of Greenland 1; Karlsefni's voyage 2 + 2 + 2 (the last in one manuscript only). Dicuil (825, Parthey VII):
  the hermits' islands two days and nights from the northern isles of Britain. Helluland 'land of flat stone' and Markland
  'forest-land': Reeves's notes 4 and 6 to Grænlendinga saga. Where Helluland, Markland and Vínland were is an
  interpretation (Baffin Island, Labrador; Vínland unknown); the drawing says so. L'Anse aux Meadows 51.60 N, 55.53 W;
  'wood cut there in 1021' as hedged in verify-voyagers-greatauk.md (Kuitems et al. 2021, attributed). Hvarf is placed
  near Cape Farewell and Horn near the Horn mountains of south-east Iceland, both by tradition. Routes are drawn straight.
  Land: Natural Earth 1:10m countries (public domain).
sun: midsummer midnight at Reykjavík (101.33 x 52 mm). The sun's path for latitude 64.15 N and declination 23.44 N,
  geometric centre, no refraction: lowest 90 - 64.15 - 23.44 = 2.4 degrees below the north horizon (our calculation).
  Civil twilight ends at 6 degrees. Solar midnight at Reykjavík is about 1.30 a.m. by Iceland's clocks (UTC all year):
  longitude 21.95 W x 4 min = 88 min, plus 1.6 min equation of time on 21 June (our calculation).
plate: Reeves's plate 55 (Flateyjarbók col. 288, top half; CROP=y0,y1 shows those rows only, phototype by Pacht & Crone, 1890; public domain), with two
  lines marked: 'gekk suðr' and 'Síðan varð Guðríðr nunna ok einsetukona' (Reeves p. 158; plate read in verify-voyagers).
"""
import base64, json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import start, finish, text as _text, P, INK, RED, SOFT, PALE, SAND, CRUMB

CLAY = '#e6dcc6'; GRAVEL = '#d3cbbb'
SCR = '/tmp/claude-0/s/504754327388/scratchpad'
NE = os.environ.get('NE', f'{SCR}/geo/ne_10m_admin_0_countries.geojson')
PLATE = os.environ.get('PLATE', f'{SCR}/issue005/v6/reeves_flateyjarbok_col288_plate55_platecrop.jpg')
mode, out = sys.argv[1], sys.argv[2]

def text(o, x, y, s, size=2.4, anchor='start', fam='Newsreader', weight=400, fill=INK, italic=False, ls=0, rotate=None, halo=False, hw=0.6):
    _text(o, x, y, s, size, anchor, fam, weight, fill, italic, ls, rotate)
    if halo: o[-1] = o[-1].replace('<text ', f'<text stroke="#fff" stroke-width="{hw}" paint-order="stroke" ', 1)

def marker(o, x, y, num, r=2.2, fs=2.6):
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{RED}" stroke="#fff" stroke-width="0.45"/>')
    _text(o, x, y + fs * 0.36, str(num), fs, 'middle', 'Oswald', 600, '#fff')


if mode == 'atlantic':
    W, H, o = start('206.67x124.5')
    o.pop(2)
    text(o, 0, 5.0, 'THE NORTH ATLANTIC IN DAYS’ SAILING', 4.6, fam='Oswald', weight=600, ls=0.5)
    text(o, 0, 9.6, 'The crossings as the Book of Settlements and the sagas give them, in dœgr. Routes are drawn straight.', 2.7, italic=True, fill=SOFT)
    MX, MY, MW, MH = 0, 12.5, W, H - 12.5
    # Lambert conformal conic for the North Atlantic
    s1, s2, la0, lo0 = map(math.radians, (50, 70, 60, -28))
    n = math.log(math.cos(s1) / math.cos(s2)) / math.log(math.tan(math.pi/4 + s2/2) / math.tan(math.pi/4 + s1/2))
    F = math.cos(s1) * math.tan(math.pi/4 + s1/2) ** n / n; r0 = F / math.tan(math.pi/4 + la0/2) ** n
    def lcc(lat, lon):
        r = F / math.tan(math.pi/4 + math.radians(lat)/2) ** n; t = n * (math.radians(lon) - lo0)
        return r * math.sin(t), r0 - r * math.cos(t)
    XL, XR, YT = lcc(52, -67.5)[0], lcc(61, 9.5)[0], lcc(71.2, -40)[1]
    K = MW / (XR - XL)
    def pj(lat, lon):
        x, y = lcc(lat, lon); return MX + (x - XL) * K, MY + (YT - y) * K
    o.append(f'<defs><clipPath id="m"><rect x="{MX}" y="{MY}" width="{MW}" height="{MH}"/></clipPath></defs>')
    o.append(f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="#fff"/>')
    o.append('<g clip-path="url(#m)">')
    for lat in range(40, 90, 10):
        o.append(f'<polyline points="{P([pj(lat, lo) for lo in range(-100, 40)])}" fill="none" stroke="{GRAVEL}" stroke-width="0.18"/>')
    for lon in range(-80, 30, 10):
        o.append(f'<polyline points="{P([pj(la, lon) for la in range(35, 86)])}" fill="none" stroke="{GRAVEL}" stroke-width="0.18"/>')
    feats = json.load(open(NE, encoding='utf-8'))['features']
    for f in feats:
        nm = f['properties']['ADMIN']
        g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        for poly in polys:
            ring = [(lo, la) for lo, la in poly[0] if -110 < lo < 45 and 30 < la < 84]
            if len(ring) < 4: continue
            pts = [pj(la, lo) for lo, la in ring]
            if not any(MX - 30 < x < MX + MW + 30 and MY - 30 < y < MY + MH + 30 for x, y in pts): continue
            fill, stroke, sw = (SAND, INK, 0.3) if nm == 'Iceland' else (CRUMB, PALE, 0.25)
            o.append(f'<path d="M{" L".join(f"{x:.2f},{y:.2f}" for x, y in pts)} Z" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    AC = 66 + 33/60 + 51/3600
    o.append(f'<polyline points="{P([pj(AC, lo) for lo in range(-100, 40)])}" fill="none" stroke="{SOFT}" stroke-width="0.3" stroke-dasharray="1.6 1.0"/>')

    def route(a, b, col=RED, w=0.55, dash='1.8 1.1'):
        p0, p1 = pj(*a), pj(*b)
        o.append(f'<line x1="{p0[0]:.2f}" y1="{p0[1]:.2f}" x2="{p1[0]:.2f}" y2="{p1[1]:.2f}" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
        for p in (p0, p1): o.append(f'<circle cx="{p[0]:.2f}" cy="{p[1]:.2f}" r="0.75" fill="{col}"/>')
        return p0, p1
    def days(p0, p1, s, t=0.5, dx=0, dy=0, anchor='middle', size=3.0, col=RED):
        x = p0[0] + (p1[0] - p0[0]) * t + dx; y = p0[1] + (p1[1] - p0[1]) * t + dy
        text(o, x, y, s, size, anchor, 'Fraunces', 600, col, halo=True, hw=0.9)
    def note(x, y, lines, anchor='start', size=2.3, col=INK, italic=True, fam='Newsreader'):
        for i, s in enumerate(lines):
            text(o, x, y + i * size * 1.25, s, size, anchor, fam, 400, col, italic=italic, halo=True, hw=0.6)
    def lab(lat, lon, s, size=2.6, col=SOFT, ls=1.0, anchor='middle', rotate=None):
        x, y = pj(lat, lon); text(o, x, y, s, size, anchor, 'Oswald', 400, col, ls=ls, rotate=rotate, halo=True, hw=0.5)

    lab(69.6, -40.5, 'GREENLAND', 3.2); x, y = pj(63.6, 9.0); text(o, W - 2.0, y, 'NORWAY', 2.6, 'end', 'Oswald', 400, SOFT, ls=1.0, halo=True, hw=0.5); lab(55.6, -3.0, 'BRITAIN', 2.4); lab(52.75, -7.6, 'IRELAND', 2.2)
    x, y = pj(64.95, -18.3); text(o, x, y + 0.9, 'ICELAND', 2.4, 'middle', 'Oswald', 500, INK, ls=0.6)
    x, y = pj(62.05, -6.9); text(o, x - 1.6, y + 0.8, 'FAROES', 2.0, 'end', 'Oswald', 400, SOFT, ls=0.5, halo=True)
    x, y = pj(AC, -31.0); text(o, x, y - 1.0, 'ARCTIC CIRCLE', 2.0, 'middle', 'Oswald', 400, SOFT, ls=0.6, rotate=3)

    # Iceland's crossings (Landnámabók)
    p0, p1 = route((62.19, 5.15), (64.30, -14.95))                       # Stad to Horn
    days(p0, p1, '7 dœgr', 0.5, 0, -1.6)
    text(o, p0[0] - 1.2, p0[1] + 3.6, 'Stad', 2.4, 'end', halo=True)
    text(o, p1[0] + 1.0, p1[1] + 3.4, 'Horn', 2.4, 'start', halo=True)
    p0, p1 = route((64.80, -24.0), (59.85, -43.7))                     # Snæfellsnes to Hvarf
    days(p0, p1, '4 dœgr', 0.5, 2.6, 3.0, 'start')
    text(o, p0[0] - 1.2, p0[1] - 1.6, 'Snæfellsnes', 2.4, 'end', halo=True)
    text(o, p1[0] + 1.4, p1[1] + 3.2, 'Hvarf', 2.4, 'start', halo=True)
    p0, p1 = route((63.82, -22.68), (54.25, -10.05))                    # Reykjanes to Ireland
    days(p0, p1, '3, 5 or 8 dœgr', 0.42, 2.0, 0, 'start')
    note(p0[0] + (p1[0] - p0[0]) * 0.42 + 2.0, p0[1] + (p1[1] - p0[1]) * 0.42 + 3.2, ['Reykjanes to Ireland: the', 'manuscripts and translators', 'disagree'], 'start', 2.2)
    p0, p1 = route((67.13, -18.68), (69.45, -24.3))                     # Kolbeinsey to the empty coast of Greenland
    days(p0, p1, '1 dœgr', 0.5, 1.8, 1.4, 'start', 2.8)
    note(p0[0] + 1.8, p0[1] - 0.2, ['Kolbeinsey, north to the', 'empty coast of Greenland'], size=2.1)
    x, y = pj(70.6, -12.5)
    note(x, y, ['‘One day’s sailing north of it', 'they found the frozen sea’:', 'Dicuil’s clerics, about 795'], size=2.1, col=SOFT)
    # Dicuil's islands (825)
    p0, p1 = route((60.45, -1.0), (62.0, -6.75), INK, 0.45, '1.2 0.9')
    days(p0, p1, '2 days', 0.5, 1.6, -1.2, 'start', 2.5, INK)
    note(p0[0] - 3.0, p0[1] + 3.4, ['the hermits’ islands, two days and nights', 'from the northern isles of Britain', '(Dicuil, 825)'], 'end', 2.1)

    # the New World, as most scholars place it
    for la, lo, nm, mean, where, anc in ((65.8, -66.5, 'HELLULAND', '‘land of flat stone’', 'perhaps Baffin Island', 'middle'),
                                        (55.2, -63.8, 'MARKLAND', '‘forest land’', 'perhaps Labrador', 'middle')):
        x, y = pj(la, lo)
        text(o, x, y, nm, 2.9, anc, 'Oswald', 500, INK, ls=1.0, halo=True, hw=0.7)
        text(o, x, y + 3.0, mean, 2.2, anc, 'Newsreader', 400, INK, italic=True, halo=True)
        text(o, x, y + 5.7, where, 2.1, anc, 'Newsreader', 400, SOFT, italic=True, halo=True)
    x, y = 3.0, MY + MH - 12.0
    text(o, x, y, 'VÍNLAND', 2.9, 'start', 'Oswald', 500, INK, ls=1.0, halo=True, hw=0.7)
    text(o, x, y + 3.0, '‘wine land’: somewhere farther', 2.2, 'start', 'Newsreader', 400, INK, italic=True, halo=True)
    text(o, x, y + 5.7, 'south. No one knows quite where', 2.1, 'start', 'Newsreader', 400, SOFT, italic=True, halo=True)
    lx, ly = pj(51.596, -55.533)
    o.append(f'<circle cx="{lx:.2f}" cy="{ly:.2f}" r="1.1" fill="{RED}" stroke="#fff" stroke-width="0.3"/>')
    note(lx + 2.0, ly + 0.9, ['L’Anse aux Meadows, Newfoundland:', 'Norse houses, and wood cut in 1021'], size=2.2)

    # Karlsefni and Guðríður (Eiríks saga): Western Settlement, Bear Island, 2 + 2 + 2 dœgr
    kar = [(64.2, -51.6), (62.4, -64.6), (56.6, -61.2), (52.9, -56.6)]
    pts = [pj(*k) for k in kar]
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{INK}" stroke-width="0.55" stroke-dasharray="1.8 1.1"/>')
    for p in pts[:-1]: o.append(f'<circle cx="{p[0]:.2f}" cy="{p[1]:.2f}" r="0.75" fill="{INK}"/>')
    a, b = pts[-2], pts[-1]; ang = math.atan2(b[1] - a[1], b[0] - a[0])
    hx = [(b[0] + 1.6 * math.cos(ang), b[1] + 1.6 * math.sin(ang)), (b[0] + 1.0 * math.cos(ang + 2.3), b[1] + 1.0 * math.sin(ang + 2.3)), (b[0] + 1.0 * math.cos(ang - 2.3), b[1] + 1.0 * math.sin(ang - 2.3))]
    o.append(f'<polygon points="{P(hx)}" fill="{INK}"/>')
    for i, (s, t, dx, dy, anc) in enumerate((('2 dœgr', 0.5, 0, -1.4, 'middle'), ('2 dœgr', 0.5, 2.0, 0.8, 'start'), ('2 dœgr*', 0.45, 1.8, 0.4, 'start'))):
        a, b = pts[i], pts[i + 1]
        text(o, a[0] + (b[0] - a[0]) * t + dx, a[1] + (b[1] - a[1]) * t + dy, s, 2.8, anc, 'Fraunces', 600, INK, halo=True, hw=0.9)
    x, y = pts[0]
    text(o, x + 1.6, y + 3.4, 'KARLSEFNI AND GUÐRÍÐUR', 2.3, 'start', 'Oswald', 500, INK, ls=0.4, halo=True)
    note(x + 1.6, y + 6.3, ['from the Western Settlement'], size=2.2)
    x, y = pj(61.15, -45.52)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.8" fill="{INK}"/>')
    note(x + 1.6, y + 0.9, ['Brattahlíð,', 'Eiríkur the Red’s farm'], size=2.2, italic=False)
    o.append('</g>')
    o.append(f'<rect x="{MX + 0.15}" y="{MY}" width="{MW - 0.3}" height="{MH - 0.15}" fill="none" stroke="{INK}" stroke-width="0.3"/>')

    # the key note
    kx, ky, kw, kh = 98.0, MY + MH - 21.5, 58.0, 19.0
    o.append(f'<rect x="{kx:.2f}" y="{ky:.2f}" width="{kw}" height="{kh}" fill="#fff" stroke="{PALE}" stroke-width="0.3"/>')
    for i, s in enumerate(('A dœgr was half a day and a night,', 'twelve hours, by one old Icelandic', 'reckoning; some think the sagas mean', 'a whole day. The figures should not be', 'added up: they seldom fit the real', 'distances. * In one manuscript only.')):
        text(o, kx + 2.2, ky + 3.5 + i * 2.65, s, 2.2, 'start', 'Newsreader', 400, INK, italic=True)
    finish(o, out, 'atlantic')


elif mode == 'sun':
    W, H, o = start('101.33x50')
    o.pop(2)
    text(o, 0, 4.4, 'MIDNIGHT AT MIDSUMMER', 3.8, fam='Oswald', weight=600, ls=0.5)
    text(o, 0, 8.3, 'The sun’s path at Reykjavík on 21 June, looking north. Heights are stretched four times.', 2.3, italic=True, fill=SOFT)
    lat, dec = math.radians(64.15), math.radians(23.44)
    def altaz(Hdeg):
        """Sun's altitude, and azimuth from north (east positive), for hour angle Hdeg (0 = noon)."""
        Hh = math.radians(Hdeg)
        alt = math.asin(math.sin(lat) * math.sin(dec) + math.cos(lat) * math.cos(dec) * math.cos(Hh))
        az_s = math.atan2(math.sin(Hh), math.cos(Hh) * math.sin(lat) - math.tan(dec) * math.cos(lat))   # from south, west positive
        az_n = (math.degrees(az_s) + 180) % 360          # from north, east positive
        return math.degrees(alt), ((az_n + 180) % 360) - 180
    X0, X1, YH = 3.0, W - 3.0, 24.0       # YH: the horizon line
    AZ0, AZ1 = -60.0, 60.0                # degrees from north, west negative
    SX = (X1 - X0) / (AZ1 - AZ0); SY = SX * 4.0
    def pxy(az, alt): return X0 + (az - AZ0) * SX, YH - alt * SY
    y6 = YH + 6 * SY
    o.append(f'<defs><clipPath id="sk"><rect x="{X0}" y="10.5" width="{X1 - X0}" height="{y6 - 10.5:.2f}"/></clipPath></defs>')
    o.append(f'<rect x="{X0:.2f}" y="{YH:.2f}" width="{X1 - X0:.2f}" height="{6 * SY:.2f}" fill="{SAND}"/>')
    o.append(f'<line x1="{X0:.2f}" y1="{y6:.2f}" x2="{X1:.2f}" y2="{y6:.2f}" stroke="{PALE}" stroke-width="0.25" stroke-dasharray="1 0.8"/>')
    text(o, X1 - 1.0, y6 - 1.2, 'Six degrees down: still light enough to read', 2.1, 'end', 'Newsreader', 400, SOFT, italic=True)
    path = [pxy(*reversed(altaz(120 + i * 0.5))) for i in range(241)]
    o.append(f'<g clip-path="url(#sk)"><polyline points="{P(path)}" fill="none" stroke="{RED}" stroke-width="0.6" stroke-dasharray="1.4 0.8"/></g>')
    # the ground: a horizon with a low hill, as Dicuil's clerics described it
    hill = []
    for i in range(0, 61):
        xx = X0 + (X1 - X0) * i / 60
        bump = 2.0 * math.exp(-((xx - (X0 + X1) / 2 + 10) / 8.0) ** 2) + 1.0 * math.exp(-((xx - X1 + 16) / 6.0) ** 2)
        hill.append((xx, YH - bump))
    o.append(f'<polygon points="{P(hill + [(X1, YH), (X0, YH)])}" fill="#fff"/>')
    o.append(f'<polyline points="{P(hill)}" fill="none" stroke="{INK}" stroke-width="0.5"/>')
    for Hd, lab, dy in ((150, '10 p.m.', -2.4), (165, '11 p.m.', -2.4), (195, '1 a.m.', -2.4), (210, '2 a.m.', -2.4)):
        alt, az = altaz(Hd); x, y = pxy(az, alt)
        o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.2" fill="{RED}" stroke="#fff" stroke-width="0.3"/>')
        text(o, x, y + dy, lab, 2.1, 'middle', 'Newsreader', 400, INK, italic=True)
    alt, az = altaz(180); x, y = pxy(az, alt)
    o.append(f'<line x1="{x:.2f}" y1="{YH:.2f}" x2="{x:.2f}" y2="{y:.2f}" stroke="{INK}" stroke-width="0.3"/>')
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.8" fill="{RED}" stroke="#fff" stroke-width="0.3"/>')
    text(o, x, y + 4.6, f'Midnight: {-alt:.1f}° below the horizon', 2.4, 'middle', 'Fraunces', 600, INK)
    for az_n, lab in ((-45, 'NORTH-WEST'), (0, 'NORTH'), (45, 'NORTH-EAST')):
        x, _ = pxy(az_n, 0); text(o, x, y6 + 3.6, lab, 2.1, 'middle', 'Oswald', 400, SOFT, ls=0.6)
    finish(o, out, 'sun')


elif mode == 'plate':
    PW, PH = 1561, 1810
    Y0, Y1 = (int(v) for v in os.environ.get('CROP', '0,1810').split(','))   # rows of the plate to show
    W = 101.33; k = W / PW; H = (Y1 - Y0) * k
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {Y0 * k:.3f} {W:.3f} {H:.3f}" font-family="Newsreader">']
    b64 = base64.b64encode(open(PLATE, 'rb').read()).decode()
    o.append(f'<image x="0" y="0" width="{W:.3f}" height="{PH * k:.3f}" href="data:image/jpeg;base64,{b64}"/>')
    # underlined in red: 'gec suðr' (gekk suðr, walked south) and 'Síðan varð gðr nunna ⁊ einsetu kona'
    for x0, x1, y in ((1060, 1248, 1301), (316, 1264, 1411)):
        o.append(f'<line x1="{x0*k:.2f}" y1="{y*k:.2f}" x2="{x1*k:.2f}" y2="{y*k:.2f}" stroke="{RED}" stroke-width="0.6"/>')
    finish(o, out, 'plate')
