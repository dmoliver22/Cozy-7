"""Issue 008 · page 11: the pundit's rosary of 100 beads, laid round the story as a frame (PART=frame),
and the twenty-one months of the 1865-66 journey (23 Jan 1865 to 27 Oct 1866) as a strip of dates (PART=strip).
Source for the rosary: T. G. Montgomerie, "Report of a Route-Survey made by Pundit ——, from Nepal to Lhasa",
Journal of the Royal Geographical Society 38 (1868), p. 140 (page image read in ledger V2 Q3e): "The rosary, which ought
to have 108 beads, was made of 100 beads, every tenth bead being much larger than the others. The small beads were made of
a red composition to imitate coral, the large ones of the dark corrugated seed of the udrâs. ... at every hundredth pace a
bead was dropped, and each large bead dropped, consequently, represented 1000 paces." Pace: "2000 paces in a mile" (p. 145).
The large beads are numbered here so that the reader can count; the pundit's were not.
Dates for the strip, all from the same report (OCR read against the text, pp. 131-139): Dehra; Bareilly 23 Jan. 1865 (route
survey begun); Kathmandu 7 Mar. 1865; stopped near Kirong 28 Mar.; sets out again 3 June as a Ladakhi; Ladakhi caravan from
Tadum 3 Oct.; Lhasa 10 Jan. 1866; leaves 21 Apr.; Tadum 1 June; leaves Darchan 20 June; crosses the Himalaya 26 June;
survey headquarters 27 Oct. 1866. Read in London 23 Mar. 1868 (JRGS 38, p. 129); Patron's Medal 28 May 1877 (Proc. RGS 21).
Usage: p11_rosary.py out.svg (SIZE=WxH in mm; PART=frame or strip)."""
import math, os
from common import *

PART = os.environ.get('PART', 'frame')

if PART == 'frame':
    W, H, o = start('206.67x228')
    o[2] = ''
    X0, X1, Y0, Y1, R = 4.0, W - 4.0, 12.0, H - 15.0, 9.0      # the loop: a rounded rectangle through the bead centres
    sx, sy = X1 - X0 - 2 * R, Y1 - Y0 - 2 * R
    segs = [('line', (X0 + R, Y0), (X1 - R, Y0)), ('arc', (X1 - R, Y0 + R), -90), ('line', (X1, Y0 + R), (X1, Y1 - R)), ('arc', (X1 - R, Y1 - R), 0),
            ('line', (X1 - R, Y1), (X0 + R, Y1)), ('arc', (X0 + R, Y1 - R), 90), ('line', (X0, Y1 - R), (X0, Y0 + R)), ('arc', (X0 + R, Y0 + R), 180)]
    qarc = math.pi * R / 2
    L = 2 * sx + 2 * sy + 4 * qarc

    def at(s):
        s %= L
        for kind, a, b in segs:
            n = math.hypot(b[0] - a[0], b[1] - a[1]) if kind == 'line' else qarc
            if s <= n:
                if kind == 'line':
                    t = s / n; return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
                ang = math.radians(b) + s / R
                return a[0] + R * math.cos(ang), a[1] + R * math.sin(ang)
            s -= n
        return segs[0][1]

    # the string
    o.append(f'<rect x="{X0}" y="{Y0}" width="{X1 - X0:.2f}" height="{Y1 - Y0:.2f}" rx="{R}" fill="none" stroke="{SOFT}" stroke-width="0.35"/>')
    step = L / 100
    start_s = 0.0                                   # bead 1 just after the top-left corner; numbers run clockwise
    for i in range(100):
        x, y = at(start_s + (i + 0.5) * step)
        if (i + 1) % 10 == 0:
            k = (i + 1) // 10
            o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.55" fill="{INK}"/>')
            for a in range(10):                     # the corrugated seed: short grooves round the rim
                t = math.radians(a * 36 + 18)
                o.append(f'<line x1="{x + 2.35 * math.cos(t):.2f}" y1="{y + 2.35 * math.sin(t):.2f}" x2="{x + 3.3 * math.cos(t):.2f}" y2="{y + 3.3 * math.sin(t):.2f}" stroke="{SOFT}" stroke-width="0.28"/>')
            text(o, x, y + 1.25, str(k), 3.4, 'middle', 'Oswald', 600, '#fff')
        else:
            o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.25" fill="{RED}"/>')
            o.append(f'<circle cx="{x - 0.7:.2f}" cy="{y - 0.75:.2f}" r="0.55" fill="{PINK}"/>')
    # the top line and the key along the foot
    text(o, W / 2, 6.0, 'THE PUNDIT’S ROSARY: 100 BEADS, NOT THE USUAL 108', 3.0, 'middle', 'Oswald', 500, INK, ls=0.35)
    ky = H - 5.2
    o.append(f'<circle cx="8" cy="{ky - 1.05:.2f}" r="2.0" fill="{RED}"/>')
    text(o, 11.5, ky, 'each small bead: 100 paces', 3.0, 'start', 'Newsreader', 400, INK, italic=True)
    o.append(f'<circle cx="58" cy="{ky - 1.05:.2f}" r="3.0" fill="{INK}"/>')
    text(o, 58, ky + 0.05, '1', 2.8, 'middle', 'Oswald', 600, '#fff')
    text(o, 62.5, ky, 'a large bead at every 1,000 paces (ours are numbered)', 3.0, 'start', 'Newsreader', 400, INK, italic=True)
    text(o, W - 4, ky, 'once round: 10,000 paces, about five miles', 3.0, 'end', 'Newsreader', 600, RED, italic=True)
    finish(o, os.sys.argv[1], 'p11-frame')

else:
    W, H, o = start('312x52')
    o[2] = ''
    import datetime as dt
    d0, d1 = dt.date(1865, 1, 1), dt.date(1866, 11, 15)
    XA, XB, LY = 6.0, 232.0, 22.0
    def X(d): return XA + (XB - XA) * (d - d0).days / (d1 - d0).days
    text(o, 6, 5.0, 'TWENTY-ONE MONTHS ON THE ROAD', 3.6, 'start', 'Oswald', 600, INK, ls=0.4)
    text(o, 72, 5.0, 'The journey of 1865–66, dated from Montgomerie’s report of 1868.', 3.0, 'start', 'Newsreader', 400, SOFT, italic=True)
    # months
    o.append(f'<line x1="{XA}" y1="{LY}" x2="{XB}" y2="{LY}" stroke="{INK}" stroke-width="0.45"/>')
    m = dt.date(1865, 1, 1)
    while m <= d1:
        x = X(m)
        o.append(f'<line x1="{x:.2f}" y1="{LY - 1.2}" x2="{x:.2f}" y2="{LY + 1.2}" stroke="{INK}" stroke-width="0.3"/>')
        lab = 'JFMAMJJASOND'[m.month - 1]
        nxt = dt.date(m.year + (m.month == 12), m.month % 12 + 1, 1)
        if nxt <= d1 or True:
            text(o, (x + X(min(nxt, d1))) / 2, LY - 1.6, lab, 2.3, 'middle', 'Oswald', 400, PALE)
        if m.month == 1:
            text(o, x + 0.6, LY - 5.2, str(m.year), 3.0, 'start', 'Oswald', 600, INK)
        m = nxt
    # the months in Lhasa, shaded
    a, b = X(dt.date(1866, 1, 10)), X(dt.date(1866, 4, 21))
    o.append(f'<rect x="{a:.2f}" y="{LY - 0.9}" width="{b - a:.2f}" height="1.8" fill="{RED}"/>')
    ev = [  # date, line 1, line 2, side (1 below, -1 above), dy level
        (dt.date(1865, 1, 23), 'Bareilly, 23 Jan.', 'the counting starts', 1, 0),
        (dt.date(1865, 3, 7), 'Kathmandu, 7 Mar.', '', 1, 2.1),
        (dt.date(1865, 3, 28), 'Kirong, 28 Mar.', 'stopped, turns back', 1, 1.05),
        (dt.date(1865, 6, 3), 'out again, 3 June', 'dressed as a Ladakhi', 1, 0),
        (dt.date(1865, 10, 3), 'Tadum, 3 Oct.', 'joins a caravan', 1, 0),
        (dt.date(1866, 1, 10), 'LHASA, 10 JAN.', 'he stays three months', 1, 0),
        (dt.date(1866, 4, 21), 'leaves, 21 Apr.', '', 1, 1),
        (dt.date(1866, 6, 26), 'over the Himalaya', '26 June', 1, 0),
        (dt.date(1866, 10, 27), 'back at base', '27 Oct.', 1, 0),
    ]
    for d, l1, l2, side, lev in ev:
        x = X(d)
        big = 'LHASA' in l1
        o.append(f'<circle cx="{x:.2f}" cy="{LY}" r="{1.5 if big else 1.0}" fill="{RED if big else INK}"/>')
        y = LY + 6.2 + lev * 7.6
        o.append(f'<line x1="{x:.2f}" y1="{LY + 1.2:.2f}" x2="{x:.2f}" y2="{y - (2.6 if l1[:3] not in ('Kat', 'Kir') else -0.6):.2f}" stroke="{PALE}" stroke-width="0.25"/>')
        if l1[:3] in ('Kat', 'Kir'):          # three weeks apart: one label to each side of its own line
            sd = 1; an = 'end' if sd < 0 else 'start'
            text(o, x + sd * 1.0, y, l1, 2.9, an, 'Newsreader', 600, INK)
            if l2: text(o, x + sd * 1.0, y + 3.4, l2, 2.7, an, 'Newsreader', 400, SOFT, italic=True)
            continue
        text(o, x, y, l1, 2.9, 'middle', 'Oswald' if big else 'Newsreader', 600 if big else 600, RED if big else INK)
        if l2: text(o, x, y + 3.4, l2, 2.7, 'middle', 'Newsreader', 400, SOFT, italic=True)
    # after: London
    o.append(f'<line x1="{XB + 4}" y1="{LY}" x2="{XB + 9}" y2="{LY}" stroke="{INK}" stroke-width="0.45" stroke-dasharray="0.6,1.0"/>')
    for x, l1, l2, l3 in [(XB + 24, '1868', 'his report is read', 'in London'), (XB + 58, '1877', 'the Patron’s Medal', 'of the R.G.S.')]:
        o.append(f'<circle cx="{x:.2f}" cy="{LY}" r="1.0" fill="{INK}"/>')
        text(o, x, LY - 2.6, l1, 3.0, 'middle', 'Oswald', 600, INK)
        text(o, x, LY + 6.2, l2, 2.9, 'middle', 'Newsreader', 600, INK)
        text(o, x, LY + 9.6, l3, 2.7, 'middle', 'Newsreader', 400, SOFT, italic=True)
    finish(o, os.sys.argv[1], 'p11-strip')
