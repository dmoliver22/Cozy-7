"""Issue 005 page 13 drawing. Usage: python3 p13_drawings.py eldey OUT.svg

eldey: Eldey as the men of 1844 described it, and the birds taken there, 1830-1860.
  Source, re-read this session from the archive.org text of The Ibis, vol. 3 (1861), pp. 374-399 (scratchpad r6/ibis03brit.txt):
  Alfred Newton, "Abstract of Mr. J. Wolley's researches in Iceland respecting the Gare-fowl or Great Auk" (public domain).
    The rock: "a precipitous stack, perpendicular nearly all round ... on the opposite side a shelf (generally known as the
      'Underland') slopes up from the sea to a considerable elevation, until it is terminated abruptly by the steep cliff of the
      higher portion. At the foot of this inclined plane is the only landing-place; and further up, out of the reach of the
      waves, is the spot where the Gare-fowls had their home." Its whitish colour (the Danish "Meal-sack").
    1844: an eight-oared boat, fourteen men, three climbed; two birds; Ketil's egg, broken, put down again; old Jón pulled in on
      a rope through the surf.
    Catches: 1830 two voyages, "twelve or thirteen" and "eight"; 1831 "twenty-four"; 1833 "thirteen birds were probably taken";
      1834 "nine birds, with eight eggs, seem to have been obtained"; 1844 two; 1846 "no Gare-fowls could be found"; 13 June 1860
      "no trace of a Great Auk". Other voyages 1830-44: "I cannot at present give either the dates or the results". His total:
      "I should imagine sixty to be about the real amount."
  Not to scale; no height is given, as Newton's "fifty to seventy fathoms" was an estimate.
"""
import sys
from common import INK, RED, SOFT, PALE, SAND, CRUMB, start, text, P, finish

CLAY, GRAVEL = '#e6dcc6', '#d3cbbb'


def eldey(out):
    W, H, o = start('101.33x118')
    o.pop()
    text(o, 0, 4.6, 'ELDEY, AS THE MEN DESCRIBED IT', 3.9, fam='Oswald', weight=700, ls=0.4)
    text(o, 0, 8.6, 'After the account Alfred Newton printed in 1861. Not to scale', 2.4, italic=True, fill=SOFT)

    SEA = 60.0
    # the sea
    o.append(f'<rect x="0" y="{SEA}" width="{W}" height="9" fill="{SAND}"/>')
    for k, y in enumerate((SEA + 2.2, SEA + 4.6, SEA + 7.0)):
        pts = []
        x = -2 + k * 1.3
        while x < W + 2:
            pts.append(f'M{x:.2f},{y:.2f} q1.1,-0.9 2.2,0 q1.1,0.9 2.2,0')
            x += 6.5
        o.append(f'<path d="{" ".join(pts)}" fill="none" stroke="{PALE}" stroke-width="0.25"/>')
    o.append(f'<line x1="0" y1="{SEA}" x2="{W}" y2="{SEA}" stroke="{INK}" stroke-width="0.35"/>')

    # the rock: the high cliff on the left, the Underland sloping down to the right
    rock = [(14, SEA), (13.2, 50), (14.6, 38), (13.4, 27), (15.5, 19.5), (21, 16.6), (29, 15.8), (37, 16.4), (44, 17.8),
            (48.5, 20.5), (50.2, 27), (51.2, 33.5), (53.5, 35.2), (58, 38.6), (63, 42.6), (68, 46.6), (73, 50.6), (78, 54.6),
            (82.5, 58.2), (84, SEA)]
    o.append(f'<polygon points="{P(rock)}" fill="{CLAY}" stroke="{INK}" stroke-width="0.5"/>')
    cap = [(15.5, 19.5), (21, 16.6), (29, 15.8), (37, 16.4), (44, 17.8), (48.5, 20.5), (47.5, 22.0), (40, 20.0), (30, 19.4),
           (22, 20.2), (16.2, 22.6)]
    o.append(f'<polygon points="{P(cap)}" fill="{CRUMB}" stroke="none"/>')       # the whitish top, the "Meal-sack"
    for x0, y0, x1, y1 in ((18, 26, 17, 40), (22, 24, 21.4, 47), (27, 23, 26.6, 55), (32, 22.5, 31.4, 51), (37, 23, 36.8, 57),
                           (42, 24, 41.2, 44), (46, 26, 45.4, 37)):
        o.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y1}" stroke="{GRAVEL}" stroke-width="0.35"/>')
    # the Underland's surface, a little drawn ledge line
    o.append(f'<polyline points="{P([(53.5, 35.8), (82.0, 58.6)])}" fill="none" stroke="{SOFT}" stroke-width="0.25" stroke-dasharray="0.8 0.7"/>')

    # the two birds where they had their home, and the egg
    def bird(x, y, s=1.0):
        body = [(x, y), (x - 0.9 * s, y - 1.6 * s), (x - 0.8 * s, y - 3.6 * s), (x - 0.2 * s, y - 4.6 * s), (x + 0.6 * s, y - 4.7 * s),
                (x + 1.5 * s, y - 4.4 * s), (x + 0.7 * s, y - 4.0 * s), (x + 0.6 * s, y - 2.4 * s), (x + 0.9 * s, y - 0.8 * s), (x + 0.6 * s, y)]
        o.append(f'<polygon points="{P(body)}" fill="{INK}"/>')
        o.append(f'<ellipse cx="{x + 0.1 * s:.2f}" cy="{y - 2.0 * s:.2f}" rx="{0.38 * s:.2f}" ry="{1.1 * s:.2f}" fill="#ffffff"/>')
        o.append(f'<circle cx="{x + 0.55 * s:.2f}" cy="{y - 4.2 * s:.2f}" r="{0.22 * s:.2f}" fill="#ffffff"/>')
    bird(61.4, 41.2); bird(65.6, 44.5)
    o.append(f'<ellipse cx="69.6" cy="46.9" rx="0.75" ry="0.55" transform="rotate(38 69.6 46.9)" fill="{RED}"/>')

    # the boat standing off, and the rope
    bx, by = 92.0, SEA + 0.4
    hull = [(bx - 6.2, by - 1.4), (bx + 6.2, by - 1.4), (bx + 4.6, by + 1.0), (bx - 4.6, by + 1.0)]
    o.append(f'<polygon points="{P(hull)}" fill="{INK}"/>')
    for i in range(4):
        x = bx - 4.2 + i * 2.8
        o.append(f'<line x1="{x:.2f}" y1="{by - 0.6:.2f}" x2="{x - 2.0:.2f}" y2="{by + 2.6:.2f}" stroke="{INK}" stroke-width="0.3"/>')
    o.append(f'<path d="M{bx - 6.0:.2f},{by - 1.6:.2f} Q{87.0},{SEA - 4.5} 82.8,{SEA - 1.7}" fill="none" stroke="{RED}" stroke-width="0.45" stroke-dasharray="1.0 0.7"/>')

    # labels, with leaders
    def label(x, y, heads, lines, anchor='start', col=INK, lx=None, ly=None, tx=None, ty=None):
        for j, h in enumerate(heads):
            text(o, x, y + j * 2.9, h, 2.25, anchor, 'Oswald', 500, col, ls=0.35)
        y2 = y + (len(heads) - 1) * 2.9
        for j, l in enumerate(lines):
            text(o, x, y2 + 3.0 + j * 2.9, l, 2.4, anchor, 'Newsreader', 400, SOFT, italic=True)
        if lx is not None:
            o.append(f'<line x1="{lx}" y1="{ly}" x2="{tx}" y2="{ty}" stroke="{PALE}" stroke-width="0.25"/>')
    label(55.0, 14.6, ['THE UNDERLAND'], ['a shelf sloping up', 'from the sea'], lx=62.0, ly=21.4, tx=57.4, ty=37.0)
    label(71.0, 27.4, ['WHERE THE BIRDS', 'HAD THEIR HOME'], ['out of the reach', 'of the waves'], lx=70.4, ly=37.0, tx=66.6, ty=39.4)
    label(77.0, 45.0, ['THE EGG'], ['found broken, and', 'put down again'], col=RED, lx=76.4, ly=45.0, tx=70.6, ty=46.8)
    label(0, 74.6, ['THE HIGH CLIFF'], ['“perpendicular nearly', 'all round”'], lx=6.0, ly=71.6, tx=13.4, ty=46.0)
    label(40.0, 74.6, ['THE ONLY LANDING PLACE'], ['a rope pulled old Jón', 'back through the surf'], lx=52.0, ly=71.6, tx=81.6, ty=58.6)
    label(W, 74.6, ['THE BOAT'], ['eight oars, fourteen', 'men: three climbed'], anchor='end', lx=W - 4.0, ly=71.6, tx=93.0, ty=62.2)

    # the catches
    y0 = 89.0
    o.append(f'<line x1="0" y1="{y0 - 3.6}" x2="{W}" y2="{y0 - 3.6}" stroke="{INK}" stroke-width="0.3"/>')
    text(o, 0, y0, 'GREAT AUKS TAKEN ON ELDEY, FROM NEWTON’S 1861 ACCOUNT', 2.5, fam='Oswald', weight=500, ls=0.4)
    base = H - 5.0
    k = 0.52
    data = [('1830', [8, 12.5], ['12 or 13,', 'then 8']), ('1831', [24], ['24']), ('1833', [13], ['13?']), ('1834', [9], ['9']),
            ('1844', [2], ['2']), ('1846', [], ['none']), ('1860', [], ['none'])]
    for i, (yr, segs, labs) in enumerate(data):
        x = 6.0 + i * 13.6
        top = base
        for n in segs:
            o.append(f'<rect x="{x}" y="{top - n * k:.2f}" width="7.2" height="{n * k:.2f}" fill="{RED if yr == '1844' else INK}"/>')
            top -= n * k + 0.6
        if segs:
            top += 0.6
        for j, l in enumerate(labs):
            text(o, x + 3.6, top - 1.0 - (len(labs) - 1 - j) * 2.7, l, 2.3, 'middle', 'Newsreader', 600 if yr == '1844' else 400,
                 RED if yr == '1844' or not segs else INK)
        text(o, x + 3.6, base + 3.4, yr, 2.3, 'middle', 'Oswald', 500, SOFT, ls=0.2)
    o.append(f'<line x1="0" y1="{base}" x2="{W}" y2="{base}" stroke="{INK}" stroke-width="0.3"/>')
    text(o, W, y0 + 4.8, 'Other trips, 1830–44: dates and numbers not known.', 2.3, 'end', 'Newsreader', 400, SOFT, italic=True)
    text(o, W, y0 + 7.8, 'Newton’s guess for all the birds: “about sixty”', 2.3, 'end', 'Newsreader', 400, SOFT, italic=True)
    finish(o, out, 'eldey')


if __name__ == '__main__':
    {'eldey': eldey}[sys.argv[1]](sys.argv[2])
