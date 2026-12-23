"""Issue 005 page 12 drawing. Usage: python3 p12_drawings.py clock OUT.svg

clock: the walk-out clock. Every women's day off in Iceland, 1975-2025, and the minute the women left work.
  Sources (read; research_notes/verify-hofdi-dayoff-1940.md, 3c-3g, and the scratchpad v4/ and v9/ folders):
    Kvennasögusafn (Women's History Archives) pages for 1975, 1985, 2005, 2010, 2016, 2018 and 2023, and its English page,
    which lists the repeats "in 1985, 2005, 2010, 2016, 2018, 2023 and 2025":
      1975 Fri 24 Oct, the whole day ("It was decided to take the entire day off", the organisers, 1977); Lækjartorg, about 25,000
        (archive), 30,000 (organisers)
      1985 Thu 24 Oct, no hour given; the end of the UN Decade for Women; Lækjartorg, about 18,000
      2005 Mon 24 Oct, 14:08, "the estimated time at which women had worked for their pay"; up to 50,000, rally at Ingólfstorg
      2010 Mon 25 Oct (the 24th was a Sunday), 14:25; Arnarhóll
      2016 Mon 24 Oct, 14:38; women's average earnings 70.3% of men's, so 5 h 38 min of a 9-to-5 day
      2018 Wed 24 Oct, 14:55; 74%; "at this rate women will not reach men's pay until 2047"
      2023 Tue 24 Oct, "Kvennaverkfall", a women's strike, open to women and kvár (non-binary people); Arnarhóll, 2-3 p.m.
    Reykjavík city notice, 23 Oct 2023: women and kvár "urged to stop paid and unpaid work that day".
    Reykjavík city notice, 17 Oct 2025: a women's strike called for Fri 24 Oct 2025, fifty years after the first day off; a rally
      at Arnarhóll. Whether it was a whole day is not stated, so the drawing does not say so.
  The dial: the 9-to-5 day on which the organisers reckoned 2016 and 2018; shaded for 2018, paid to 2.55, unpaid after.
  Years are set in Newsreader, whose 3 cannot be read as a 5.
"""
import math, sys
from common import INK, RED, SOFT, PALE, SAND, CRUMB, start, text, P, finish

PINK, CLAY, GRAVEL = '#f2d7d3', '#e6dcc6', '#d3cbbb'


def clock(out):
    W, H, o = start('206.67x140')
    o.pop()
    text(o, 0, 5.0, 'THE WALK-OUT CLOCK', 4.6, fam='Oswald', weight=700, ls=0.5)
    text(o, 0, 9.8, 'Every women’s day off since 1975. Since 2005 they have left work at the minute when, on that year’s pay gap, '
                    'they had earned a day’s pay', 2.55, italic=True, fill=SOFT)

    cx, cy, R = 116.5, 79.0, 47.0
    ang = lambda h: math.radians((h % 12) * 30.0)            # clockwise from 12
    pt = lambda h, r: (cx + r * math.sin(ang(h)), cy - r * math.cos(ang(h)))

    def band(h0, h1, r0, r1, fill):
        n = max(8, int((h1 - h0) * 16))
        outer = [pt(h0 + (h1 - h0) * i / n, r1) for i in range(n + 1)]
        inner = [pt(h1 - (h1 - h0) * i / n, r0) for i in range(n + 1)]
        o.append(f'<polygon points="{P(outer + inner)}" fill="{fill}"/>')

    def arc_path(pid, h0, h1, r):
        (x0, y0), (x1, y1) = pt(h0, r), pt(h1, r)
        large = 1 if (h1 - h0) > 6 else 0
        o.append(f'<path id="{pid}" d="M{x0:.2f},{y0:.2f} A{r},{r} 0 {large} 1 {x1:.2f},{y1:.2f}" fill="none"/>')

    def arc_text(pid, s, size, col, ls=0.7):
        o.append(f'<text font-family="Oswald" font-weight="500" font-size="{size}" fill="{col}" letter-spacing="{ls}">'
                 f'<textPath href="#{pid}" startOffset="50%" text-anchor="middle">{s}</textPath></text>')

    # the face, and the working day, 9 to 5: paid to 2.55 and unpaid after, on 2018's gap
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R + 1.7}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{CRUMB}" stroke="{INK}" stroke-width="0.6"/>')
    t55 = 14 + 55 / 60
    band(9, t55, R - 9.2, R - 0.9, SAND)
    band(t55, 17, R - 9.2, R - 0.9, PINK)
    arc_path('a1', 9.25, 12.75, R - 7.3); arc_text('a1', 'THE WORKING DAY, NINE TO FIVE', 2.05, SOFT)
    arc_path('a2', 12.9, 14.85, R - 7.3); arc_text('a2', 'PAID', 2.05, SOFT)
    arc_path('a3', 15.05, 16.95, R - 7.3); arc_text('a3', 'UNPAID, IN 2018', 2.05, RED)
    for i in range(60):
        h = i / 5
        big = i % 5 == 0
        x0, y0 = pt(h, R - 0.9 - (2.6 if big else 1.1)); x1, y1 = pt(h, R - 0.9)
        o.append(f'<line x1="{x0:.2f}" y1="{y0:.2f}" x2="{x1:.2f}" y2="{y1:.2f}" stroke="{INK}" stroke-width="{0.45 if big else 0.18}"/>')
    for hnum in range(1, 13):
        x, y = pt(hnum, R - 14.2)
        text(o, x, y + 1.9 + (1.5 if hnum == 3 else 0), str(hnum), 5.2, 'middle', 'Fraunces', 600, INK)

    # equal pay: a ghost hand at five
    x5, y5 = pt(5, R + 3.5)
    for r0, r1 in ((0, R - 18.2), (R - 10.4, R + 3.5)):           # broken round the numeral
        (xa, ya), (xb, yb) = pt(5, r0), pt(5, r1)
        o.append(f'<line x1="{xa:.2f}" y1="{ya:.2f}" x2="{xb:.2f}" y2="{yb:.2f}" stroke="{PALE}" stroke-width="0.7" stroke-dasharray="1.6 1.0"/>')
    text(o, x5 + 1.6, y5 + 2.4, 'FIVE O’CLOCK', 2.3, 'start', 'Oswald', 500, SOFT, ls=0.5)
    text(o, x5 + 1.6, y5 + 5.6, 'where equal pay would put the hand', 2.45, 'start', 'Newsreader', 400, SOFT, italic=True)

    # the hands, one for each walk-out with a time, labelled in a column to the right
    hands = [(2 + 8 / 60, '2005', '2.08 P.M.'), (2 + 25 / 60, '2010', '2.25 P.M.'),
             (2 + 38 / 60, '2016', '2.38 P.M.'), (t55, '2018', '2.55 P.M.')]
    LX = cx + R + 9.0
    ly = [cy - 27.0, cy - 18.0, cy - 9.0, cy + 0.6]
    for i, ((h, yr, tm), yl) in enumerate(zip(hands, ly)):
        x1, y1 = pt(h, R + 1.7)
        last = i == len(hands) - 1
        sw = 0.9 if last else 0.45
        o.append(f'<line x1="{cx}" y1="{cy}" x2="{x1:.2f}" y2="{y1:.2f}" stroke="{CRUMB}" stroke-width="{sw + 1.0}"/>')
        o.append(f'<line x1="{cx}" y1="{cy}" x2="{x1:.2f}" y2="{y1:.2f}" stroke="{RED}" stroke-width="{sw}"/>')
        o.append(f'<circle cx="{x1:.2f}" cy="{y1:.2f}" r="{0.8 if last else 0.6}" fill="{RED}"/>')
        o.append(f'<polyline points="{P([(x1 + 0.9, y1), (LX - 2.2, yl - 1.2)])}" fill="none" stroke="{PALE}" stroke-width="0.25"/>')
        text(o, LX, yl, yr, 4.0, 'start', 'Newsreader', 700, INK)
        text(o, LX + 13.2, yl, tm, 3.0, 'start', 'Oswald', 500, RED, ls=0.3)
    o.append(f'<circle cx="{cx}" cy="{cy}" r="1.5" fill="{RED}"/>')
    text(o, LX, ly[3] + 4.6, 'the latest yet', 2.45, 'start', 'Newsreader', 400, SOFT, italic=True)

    # the whole days, in the dial
    text(o, cx, cy - 17.0, 'In 1975 and 2023', 3.0, 'middle', 'Newsreader', 700, INK)
    text(o, cx, cy - 13.0, 'they took the whole day', 3.0, 'middle', 'Newsreader', 700, INK)

    # the ledger of days, on the left
    rows = [('1975', 'FRIDAY 24 OCTOBER', ['The whole day. At Lækjartorg, a crowd', 'put at 25,000; the organisers said 30,000']),
            ('1985', 'THURSDAY 24 OCTOBER', ['Again, at the end of the UN’s Decade', 'for Women. Lækjartorg, about 18,000']),
            ('2005', 'MONDAY 24 OCTOBER', ['Out at 2.08 p.m. Up to 50,000 met', 'at Ingólfstorg']),
            ('2010', 'MONDAY 25 OCTOBER', ['Out at 2.25 p.m. A rally at Arnarhóll']),
            ('2016', 'MONDAY 24 OCTOBER', ['Out at 2.38 p.m. Women were paid', '70.3 per cent of what men were']),
            ('2018', 'WEDNESDAY 24 OCTOBER', ['Out at 2.55 p.m., on 74 per cent. At that', 'rate, said the organisers, equal by 2047']),
            ('2023', 'TUESDAY 24 OCTOBER', ['Called a strike for the first time. All', 'work, paid and unpaid, to stop all day']),
            ('2025', 'FRIDAY 24 OCTOBER', ['Fifty years on, a strike called again.', 'A rally at Arnarhóll'])]
    y = 19.0
    for yr, day, lines in rows:
        text(o, 0, y, yr, 4.2, 'start', 'Newsreader', 700, RED if yr in ('1975', '2023') else INK)
        text(o, 12.4, y - 0.2, day, 2.2, 'start', 'Oswald', 500, SOFT, ls=0.5)
        for j, l in enumerate(lines):
            text(o, 12.4, y + 3.4 + j * 3.3, l, 2.55)
        y += 3.4 + len(lines) * 3.3 + 4.3
    o.append(f'<line x1="63.5" y1="14.5" x2="63.5" y2="{H - 1.5}" stroke="{PALE}" stroke-width="0.3"/>')
    finish(o, out, 'clock')


if __name__ == '__main__':
    {'clock': clock}[sys.argv[1]](sys.argv[2])
