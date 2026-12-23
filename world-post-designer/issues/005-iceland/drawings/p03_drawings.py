"""Page 3: three small drawings for the museum case.
  bans   what was banned, and for how long: wine 1915-1922, spirits 1915-1935, strong beer 1915-1 March 1989; votes 1908 and 1933
         (Hagstofa, Hagtíðindi 2015:2; AP 1 March 2019; Dunt, Jiang & Room 2026, Table 1; research_notes/verify-p3.md, item 1)
  spar   one line of type seen twice through a crystal of Iceland spar (Bartholin 1670: objects seen through it "appear ... double")
  names  how an Icelandic surname is made, with the Government Offices' own example names (stjornarradid.is, "Mannanöfn")
Usage: python3 p03_drawings.py bans|spar|names out.svg
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB
CLAY = '#e6dcc6'
which, out = sys.argv[1], sys.argv[2]

if which == 'bans':
    W, H, o = start('101.33x50'); o.pop(2)
    text(o, 0, 4.4, 'WHAT WAS BANNED, AND FOR HOW LONG', size=2.9, fam='Oswald', weight=600, ls=0.3)
    X0, X1 = 22.0, 99.0
    Y0, Y1 = 1905, 1995
    def xx(y): return X0 + (X1 - X0) * (y - Y0) / (Y1 - Y0)
    rows = [('Wine', 1915, 1922, SOFT, '1915–1922'), ('Spirits', 1915, 1935, SOFT, '1915–1935'), ('Strong beer', 1915, 1989.16, RED, '1915 – 1 March 1989')]
    top = 14.0
    for i, (lab, a, b, col, s) in enumerate(rows):
        y = top + i * 9.6
        text(o, 0, y + 3.6, lab, size=3.0, fam='Oswald', weight=500)
        o.append(f'<rect x="{xx(a):.2f}" y="{y:.2f}" width="{xx(b) - xx(a):.2f}" height="5.2" rx="0.9" fill="{col}"/>')
        if b - a > 30:
            text(o, xx(a) + 1.5, y + 3.6, s + ': seventy-four years', size=2.6, fill='#ffffff', italic=True)
        else:
            o.append(f'<text x="{xx(b) + 1.5:.2f}" y="{y + 3.6:.2f}" font-size="2.6" font-style="italic" fill="{INK}" stroke="#ffffff" stroke-width="0.8" paint-order="stroke">{s}</text>')
    base = top + 3 * 9.6 + 0.5
    o.append(f'<line x1="{X0:.2f}" y1="{base:.2f}" x2="{X1:.2f}" y2="{base:.2f}" stroke="{INK}" stroke-width="0.3"/>')
    for y in range(1910, 1991, 10):
        o.append(f'<line x1="{xx(y):.2f}" y1="{base:.2f}" x2="{xx(y):.2f}" y2="{base + 1.0:.2f}" stroke="{INK}" stroke-width="0.25"/>')
        text(o, xx(y), base + 3.6, str(y), size=2.2, anchor='middle', fam='Oswald', weight=400, fill=SOFT)
    for y, s in ((1908, 'vote to ban'), (1933, 'vote to end it')):
        o.append(f'<path d="M {xx(y):.2f} {top - 1.6:.2f} L {xx(y):.2f} {base:.2f}" stroke="{INK}" stroke-width="0.25" stroke-dasharray="0.6 0.6"/>')
        text(o, xx(y) + (-0.8 if y == 1908 else 0.8), top - 2.2, s, size=2.1, anchor='end' if y == 1908 else 'start', italic=True, fill=SOFT)
    finish(o, out, 'p03-bans')

elif which == 'spar':
    W, H, o = start('101.33x40'); o.pop(2)
    o.append(f'<rect x="0" y="0" width="{W:.2f}" height="{H:.2f}" fill="{CRUMB}"/>')
    word = 'ICELAND'
    def word_at(dx, dy, op):
        return (f'<text x="{W / 2 + dx:.2f}" y="{27.5 + dy:.2f}" text-anchor="middle" font-size="17" font-family="Oswald" font-weight="600" '
                f'fill="{INK}" fill-opacity="{op}" letter-spacing="1.2">{word}</text>')
    o.append(word_at(0, 0, 1.0))
    # the crystal: a rhomb lying over the middle of the word, with a little thickness showing
    top = [(38.0, 6.5), (75.0, 9.5), (66.0, 35.0), (29.0, 32.0)]
    t = 2.2
    side_b = [top[3], top[2], (top[2][0] - t * 0.6, top[2][1] + t), (top[3][0] - t * 0.6, top[3][1] + t)]
    side_l = [top[0], top[3], (top[3][0] - t * 0.6, top[3][1] + t), (top[0][0] - t * 0.6, top[0][1] + t)]
    for sd in (side_b, side_l):
        o.append(f'<polygon points="{P(sd)}" fill="{PALE}" stroke="{SOFT}" stroke-width="0.3"/>')
    o.append(f'<clipPath id="rh"><polygon points="{P(top)}"/></clipPath>')
    o.append(f'<g clip-path="url(#rh)"><polygon points="{P(top)}" fill="#ffffff"/>{word_at(0, 0, 0.72)}{word_at(1.9, -3.6, 0.72)}</g>')
    o.append(f'<polygon points="{P(top)}" fill="{SAND}" fill-opacity="0.25" stroke="{SOFT}" stroke-width="0.45"/>')
    o.append(f'<path d="M 41 9.2 L 50 9.9" stroke="#ffffff" stroke-width="0.9"/>')
    finish(o, out, 'p03-spar')

elif which == 'names':
    W, H, o = start('101.33x34'); o.pop(2)
    def card(x, y, w, first, last, note, col=INK):
        o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="9.4" rx="1.0" fill="{SAND}" stroke="{PALE}" stroke-width="0.3"/>')
        text(o, x + w / 2, y + 4.3, f'{first} <tspan fill="{col}" font-weight="600">{last}</tspan>', size=3.0, anchor='middle', fam='Newsreader')
        text(o, x + w / 2, y + 7.6, note, size=2.1, anchor='middle', italic=True, fill=SOFT)
    card(14, 1.0, 34, 'Jón', 'Einarsson', 'son of Einar')
    card(54, 1.0, 34, 'Guðrún', 'Pálsdóttir', 'daughter of Páll')
    o.append(f'<path d="M 48 5.7 L 54 5.7" stroke="{INK}" stroke-width="0.3"/>')
    o.append(f'<path d="M 51 5.7 L 51 15.2 M 26 15.2 L 76 15.2 M 26 15.2 L 26 18.2 M 76 15.2 L 76 18.2" stroke="{INK}" stroke-width="0.3" fill="none"/>')
    card(4, 18.4, 44, 'Ólafur', 'Jónsson', 'Jón’s son', RED)
    card(54, 18.4, 44, 'Anna', 'Jónsdóttir', 'Jón’s daughter', RED)
    text(o, W / 2, 32.4, 'or, after their mother: Ólafur Guðrúnarson, Anna Guðrúnardóttir', size=2.3, anchor='middle', italic=True)
    finish(o, out, 'p03-names')
