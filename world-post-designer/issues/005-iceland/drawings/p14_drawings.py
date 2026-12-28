"""Issue 005 page 14 drawings. Usage: python3 p14_drawings.py shark|twist OUT.svg

shark: the possible lifetime of the largest Greenland shark in Nielsen et al., Science 353 (2016) 702-704, set against the
  dates in this issue. Read this session: the PubMed abstract (PMID 27516602) and the authors' accepted manuscript
  (ora.ox.ac.uk, "Revised Manuscript ... 27 May 2016"): 28 females "collected during scientific surveys in Greenland during
  2010-2013"; "We set the terminal date for our analyses to 2012 because samples were collected over a three-year period";
  the largest animal (502 cm) "392 +/- 120 years old" (mid-point +/- half range at 95.4 % probability); "a lifespan of at least
  272 years". So: born between 2012 - 512 = 1500 and 2012 - 272 = 1740, mid-point 1620.
  The dates: 1627 the corsairs on Heimaey (page 2); 1783 Laki (page 4); 1844 the last great auks (page 13); 1944 the republic
  (page 6); 1973 the Heimaey eruption (page 1). Years are set in Oswald (Fraunces's 3 reads as a 5 at small sizes).

twist: how a kleina is shaped, after the 1858 recipe of Thora Andrea Nikolina Jonsdottir (Ny matreidslubok, Akureyri, p. 138):
  strips "a little longer than a finger and two fingers wide", cut with a pastry wheel, slit in the middle, one end pulled
  through so that there is a twist on both sides of the slit. Not to scale.
"""
import sys
from common import INK, RED, SOFT, PALE, SAND, CRUMB, start, text, P, finish

CLAY, GRAVEL = '#e6dcc6', '#d3cbbb'


def shark(out):
    W, H, o = start('206.67x56')
    o.pop()
    text(o, 0, 4.6, 'ONE SHARK’S LIFE, AGAINST THE DATES IN THIS ISSUE', 3.9, fam='Oswald', weight=700, ls=0.4)
    text(o, 0, 8.9, 'The largest shark in the 2016 study, a female 5.02 metres long, was 392 years old, give or take 120, '
         'counted back from 2012, the middle of the years the sharks were caught', 2.4, italic=True, fill=SOFT)

    Y0, Y1 = 1480, 2030
    L, R = 4.0, W - 4.0
    def X(y): return L + (y - Y0) * (R - L) / (Y1 - Y0)

    AX = 35.0                     # the time axis
    BT, BB = 19.0, 26.0           # the band of possible birth years
    # events: dotted guides through the bar zone
    events = [(1627, 'Corsairs raid Heimaey', 'page 2', 1, 'middle'),
              (1783, 'The Laki fires', 'page 4', 1, 'middle'),
              (1844, 'The last great auks', 'page 13', 2, 'middle'),
              (1944, 'Iceland a republic', 'page 6', 1, 'end'),
              (1973, 'Heimaey erupts', 'page 1', 2, 'middle')]
    for yr, *_ in events:
        o.append(f'<line x1="{X(yr):.2f}" y1="{BT}" x2="{X(yr):.2f}" y2="{AX}" stroke="{SOFT}" stroke-width="0.25" stroke-dasharray="0.6 0.7"/>')

    # possible birth years, 1500-1740
    o.append(f'<rect x="{X(1500):.2f}" y="{BT}" width="{X(1740) - X(1500):.2f}" height="{BB - BT}" fill="{CLAY}" stroke="{INK}" stroke-width="0.3"/>')
    # alive for certain, 1740-2012
    o.append(f'<rect x="{X(1740):.2f}" y="{BT + 1.6}" width="{X(2012) - X(1740):.2f}" height="{BB - BT - 3.2}" fill="{INK}"/>')
    # the best estimate
    o.append(f'<circle cx="{X(1620):.2f}" cy="{(BT + BB) / 2:.2f}" r="1.7" fill="{RED}" stroke="#fff" stroke-width="0.4"/>')
    # the end: caught
    o.append(f'<line x1="{X(2012):.2f}" y1="{BT - 1.0}" x2="{X(2012):.2f}" y2="{BB + 1.0}" stroke="{INK}" stroke-width="0.5"/>')

    text(o, (X(1500) + X(1740)) / 2, BT - 1.4, 'BORN SOMEWHERE IN HERE', 2.5, 'middle', 'Oswald', 600, ls=0.3)
    text(o, (X(1740) + X(2012)) / 2 - 8, BT - 1.4, 'ALIVE FOR CERTAIN', 2.5, 'middle', 'Oswald', 600, ls=0.3)
    text(o, X(2012) + 0.2, BT - 1.4, 'CAUGHT', 2.5, 'end', 'Oswald', 600, ls=0.3)
    text(o, X(1620) - 2.6, (BT + BB) / 2 + 0.85, 'the best estimate: about 1620', 2.4, 'end', italic=True, fill=RED)

    # the axis
    o.append(f'<line x1="{L}" y1="{AX}" x2="{R}" y2="{AX}" stroke="{INK}" stroke-width="0.35"/>')
    for yr in range(1500, 2001, 50):
        big = yr % 100 == 0
        o.append(f'<line x1="{X(yr):.2f}" y1="{AX}" x2="{X(yr):.2f}" y2="{AX + (1.6 if big else 1.0)}" stroke="{INK}" stroke-width="0.3"/>')
        if big:
            text(o, X(yr), AX + 4.2, str(yr), 2.5, 'middle', 'Oswald', 500, fill=SOFT)

    # the events, in two rows below the axis
    ROW = {1: 43.6, 2: 50.8}
    for yr, what, pg, row, anchor in events:
        y = ROW[row]
        o.append(f'<line x1="{X(yr):.2f}" y1="{AX}" x2="{X(yr):.2f}" y2="{y - 3.0}" stroke="{INK}" stroke-width="0.3"/>')
        o.append(f'<circle cx="{X(yr):.2f}" cy="{AX}" r="0.8" fill="{INK}"/>')
        tx = X(yr) + (0.8 if anchor == 'end' else 0)
        text(o, tx, y, f'{yr}', 2.9, anchor, 'Oswald', 700, fill=RED)
        text(o, tx, y + 3.0, f'{what}, {pg}', 2.4, anchor)
    finish(o, out, 'shark')


def twist(out):
    W, H, o = start('93.33x30')
    o.pop()
    o[1] = f'<rect width="{W}" height="{H}" fill="#f2d7d3"/>'   # the pink of the recipe box it sits in
    PW = W / 3

    def wavy(pts, step=0.9, amp=0.35):
        """A pastry-wheel edge: little scallops along each side of a closed polygon."""
        d = []
        for i in range(len(pts)):
            (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % len(pts)]
            L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
            n = max(2, int(L / step))
            nx, ny = -(y1 - y0) / L, (x1 - x0) / L
            for k in range(n):
                t = k / n
                s = amp if k % 2 else -amp
                d.append((x0 + (x1 - x0) * t + nx * s, y0 + (y1 - y0) * t + ny * s))
        return d

    def strip(cx, cy, fill, wav=True):
        # a parallelogram, long axis leaning, about 8 x 3.5 cm in life
        pts = [(cx - 10.5, cy + 5.0), (cx - 4.5, cy - 6.0), (cx + 10.5, cy - 5.0), (cx + 4.5, cy + 6.0)]
        pts = [(cx - 9.5, cy + 6.5), (cx - 3.5, cy - 6.5), (cx + 9.5, cy - 6.5), (cx + 3.5, cy + 6.5)]
        poly = wavy(pts) if wav else pts
        o.append(f'<polygon points="{P(poly)}" fill="{fill}" stroke="{INK}" stroke-width="0.35"/>')
        return pts

    cy = 14.0
    # 1: the strip with its slit
    c1 = PW / 2
    strip(c1, cy, CRUMB)
    o.append(f'<line x1="{c1 - 1.6}" y1="{cy + 3.4}" x2="{c1 + 1.6}" y2="{cy - 3.4}" stroke="{INK}" stroke-width="0.5"/>')
    # 2: one end pushed down through the slit
    c2 = PW * 1.5
    strip(c2, cy, CRUMB)
    o.append(f'<path d="M{c2 - 1.9},{cy + 3.6} Q{c2},{cy} {c2 + 1.9},{cy - 3.6} Q{c2 + 0.4},{cy} {c2 - 1.9},{cy + 3.6} Z" fill="{SAND}" stroke="{INK}" stroke-width="0.35"/>')
    # the top end folding over and into the slit
    o.append(f'<path d="M{c2 + 9.5},{cy - 6.5} C{c2 + 9.0},{cy - 1.0} {c2 + 3.0},{cy + 0.5} {c2 + 0.6},{cy - 0.2}" fill="none" stroke="{RED}" stroke-width="0.45"/>')
    o.append(f'<polygon points="{P([(c2 + 0.2, cy - 0.1), (c2 + 1.9, cy - 1.5), (c2 + 2.0, cy + 0.6)])}" fill="{RED}"/>')
    # 3: pulled through: the kleina, fried
    c3 = PW * 2.5
    pts = strip(c3, cy, CLAY)
    # the opened slit and the twisted bands either side of it
    o.append(f'<path d="M{c3 - 2.6},{cy + 4.6} Q{c3 - 2.2},{cy - 0.4} {c3 + 2.6},{cy - 4.6} Q{c3 + 2.2},{cy + 0.4} {c3 - 2.6},{cy + 4.6} Z" fill="#fff" stroke="{INK}" stroke-width="0.35"/>')
    for s in (-1, 1):
        o.append(f'<path d="M{c3 + s * 2.2},{cy - s * 4.9} C{c3 + s * 5.5},{cy - s * 3.0} {c3 + s * 5.0},{cy + s * 1.0} {c3 + s * 1.0},{cy + s * 4.4}" fill="none" stroke="{INK}" stroke-width="0.35"/>')
        o.append(f'<path d="M{c3 + s * 3.4},{cy - s * 5.6} C{c3 + s * 7.0},{cy - s * 3.0} {c3 + s * 6.3},{cy + s * 2.0} {c3 + s * 2.6},{cy + s * 5.8}" fill="none" stroke="{SOFT}" stroke-width="0.25"/>')

    for i, (lab, sub) in enumerate((('1. CUT AND SLIT', 'a strip two fingers wide'),
                                    ('2. PUSH ONE END', 'down through the slit'),
                                    ('3. PULL IT THROUGH', 'and fry until light brown'))):
        cx = PW * (i + 0.5)
        text(o, cx, 25.6, lab, 2.5, 'middle', 'Oswald', 600, ls=0.3)
        text(o, cx, 28.6, sub, 2.3, 'middle', italic=True, fill=SOFT)
    # arrows between the panels
    for i in (1, 2):
        x = PW * i
        o.append(f'<line x1="{x - 2.2}" y1="{cy}" x2="{x + 1.6}" y2="{cy}" stroke="{SOFT}" stroke-width="0.35"/>')
        o.append(f'<polygon points="{P([(x + 2.4, cy), (x + 1.2, cy - 0.9), (x + 1.2, cy + 0.9)])}" fill="{SOFT}"/>')
    finish(o, out, 'twist')


if __name__ == '__main__':
    {'shark': shark, 'twist': twist}[sys.argv[1]](sys.argv[2])
