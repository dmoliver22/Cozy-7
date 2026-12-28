"""Issue 006 · page 2 · how the Pompeii casts were made: four steps in section, drawn for the issue.
Steps after Dyer, Pompeii (1867), pp. 476-477, and the park's page "I Calchi" (2020): the ash hardens round a body; the body decays and
leaves a hollow with the bones at the bottom; a hole is made and liquid plaster poured in; when it has set the ash is dug away.
The figure is a plain outline, not any one cast. Run: python3 p02_hollows.py out.svg ; render.mjs out.svg 150 74 out.png"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, text, finish

W, H = 150.0, 74.0
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Newsreader" fill="{INK}" stroke-linecap="round" stroke-linejoin="round">',
     '<defs><pattern id="ash" width="2.2" height="2.2" patternUnits="userSpaceOnUse">'
     f'<rect width="2.2" height="2.2" fill="{GRAVEL}"/><circle cx="0.6" cy="0.7" r="0.22" fill="{SOFT}"/><circle cx="1.7" cy="1.6" r="0.16" fill="{SOFT}"/></pattern></defs>',
     f'<rect width="{W}" height="{H}" fill="{SAND}"/>']
PW, PH = 72.0, 30.0                       # one panel's picture
CELLS = [(0, 0), (78, 0), (0, 37), (78, 37)]

def body_path(x, y, s=1.0):
    """A person lying face down, one arm under the head, one lower leg raised: a closed outline about 38 x 11 mm."""
    pts = [(1.0, 8.0), (1.2, 5.6), (3.0, 3.6), (5.6, 3.4), (7.0, 5.0), (9.0, 5.2), (11.5, 4.2), (17, 4.8), (22, 5.5), (25.5, 4.2),
           (28.2, 4.9), (31.2, 5.9), (33.4, 4.8), (34.4, 2.0), (35.8, 0.4), (37.4, 0.6), (37.4, 2.0), (36.2, 4.4), (35.9, 7.6),
           (33.2, 10.6), (25, 10.9), (15, 10.9), (10.5, 10.3), (8.5, 10.7), (2.0, 10.9), (0.5, 10.6), (0.3, 9.4)]
    pts = [(x + px * s, y + py * s) for px, py in pts]
    d = f'M{pts[0][0]:.2f},{pts[0][1]:.2f} '
    n = len(pts)
    for i in range(n):          # smooth closed curve through the points (Catmull-Rom to Bezier)
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6); c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f'C{c1[0]:.2f},{c1[1]:.2f} {c2[0]:.2f},{c2[1]:.2f} {p2[0]:.2f},{p2[1]:.2f} '
    return d + 'Z'

def bones(x, y, s=1.0, sw=0.4, col=INK):
    segs = [((7.4, 7.4), (24.5, 7.6)), ((11.5, 6.0), (11.8, 9.4)), ((14.0, 6.0), (14.2, 9.6)), ((16.5, 6.1), (16.6, 9.6)),
            ((23.5, 6.4), (27.0, 6.6)), ((27.0, 6.6), (25.4, 9.0)), ((26.2, 7.6), (34.3, 8.6)), ((34.3, 8.6), (36.4, 1.6)),
            ((9.6, 8.4), (5.2, 9.7)), ((5.2, 9.7), (1.6, 9.9))]
    out = f'<circle cx="{x + 3.9 * s:.2f}" cy="{y + 6.6 * s:.2f}" r="{2.1 * s:.2f}" fill="none" stroke="{col}" stroke-width="{sw}"/>'
    for (a, b), (c, d) in segs:
        out += f'<line x1="{x + a * s:.2f}" y1="{y + b * s:.2f}" x2="{x + c * s:.2f}" y2="{y + d * s:.2f}" stroke="{col}" stroke-width="{sw}"/>'
    return out

def panel(i, cx, cy, caption, step):
    x0, y0 = cx, cy
    o.append(f'<clipPath id="c{i}"><rect x="{x0}" y="{y0}" width="{PW}" height="{PH}"/></clipPath><g clip-path="url(#c{i})">')
    ground = y0 + 25.5                     # the street level of AD 79
    bx, by = x0 + 17, ground - 11.0        # the body lies on the pumice
    if step < 4:
        o.append(f'<rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" fill="url(#ash)"/>')
        o.append(f'<rect x="{x0}" y="{ground}" width="{PW}" height="{PH}" fill="{CLAY}"/>')
        o.append(f'<line x1="{x0}" y1="{ground}" x2="{x0 + PW}" y2="{ground}" stroke="{SOFT}" stroke-width="0.3"/>')
    else:
        o.append(f'<rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" fill="{CRUMB}"/>')
        o.append(f'<path d="M{x0},{y0 + 9} C{x0 + 6},{y0 + 8} {x0 + 9},{y0 + 15} {x0 + 11},{ground}" fill="none" stroke="{PALE}" stroke-width="0.3"/>')
        o.append(f'<path d="M{x0},{y0 + 9} C{x0 + 6},{y0 + 8} {x0 + 9},{y0 + 15} {x0 + 11},{ground} L{x0},{ground} Z" fill="url(#ash)"/>')
        o.append(f'<rect x="{x0}" y="{ground}" width="{PW}" height="{PH}" fill="{CLAY}"/>')
        o.append(f'<line x1="{x0}" y1="{ground}" x2="{x0 + PW}" y2="{ground}" stroke="{SOFT}" stroke-width="0.3"/>')
    d = body_path(bx, by)
    if step == 1:
        o.append(f'<path d="{d}" fill="{PALE}" stroke="{INK}" stroke-width="0.4"/>')
    elif step == 2:
        o.append(f'<path d="{d}" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>' + bones(bx, by))
    elif step == 3:
        o.append(f'<path d="{d}" fill="#fff" stroke="{INK}" stroke-width="0.4"/>' + bones(bx, by, sw=0.3))
        hx = bx + 18
        o.append(f'<rect x="{hx - 1.1:.2f}" y="{y0}" width="2.2" height="{by + 2.4 - y0:.2f}" fill="#fff" stroke="{INK}" stroke-width="0.3"/>')
        # the jug, at the top of the hole
        o.append(f'<path d="M{hx + 1.2:.2f},{y0 + 2.6:.2f} L{hx + 4.5:.2f},{y0 + 0.6:.2f} L{hx + 10:.2f},{y0 + 0.6:.2f} L{hx + 10:.2f},{y0 + 6.5:.2f} L{hx + 5.2:.2f},{y0 + 6.5:.2f} Z" fill="{CRUMB}" stroke="{INK}" stroke-width="0.35"/>')
        o.append(f'<path d="M{hx + 1.2:.2f},{y0 + 2.6:.2f} Q{hx - 0.2:.2f},{y0 + 3.5:.2f} {hx:.2f},{y0 + 6:.2f}" fill="none" stroke="#fff" stroke-width="1.1"/>')
        o.append(f'<path d="M{hx + 1.2:.2f},{y0 + 2.6:.2f} Q{hx - 0.2:.2f},{y0 + 3.5:.2f} {hx:.2f},{y0 + 6:.2f}" fill="none" stroke="{INK}" stroke-width="0.25" stroke-dasharray="0.6 0.6"/>')
    else:
        o.append(f'<path d="{d}" fill="#fff" stroke="{INK}" stroke-width="0.45"/>' + bones(bx, by, sw=0.25, col=PALE))
    o.append('</g>')
    o.append(f'<rect x="{x0}" y="{y0}" width="{PW}" height="{PH}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
    text(o, x0 + 1.6, y0 + 4.6, str(step), 4.2, 'start', 'Oswald', 600, RED)
    text(o, x0, y0 + PH + 4.2, caption, 2.75, 'start', 'Newsreader', 400, INK)

panel(1, *CELLS[0], 'AD 79: the ash sets hard around a body.', 1)
panel(2, *CELLS[1], 'The body decays: a hollow, with the bones inside.', 2)
panel(3, *CELLS[2], '1863: a hole is made, and liquid plaster poured in.', 3)
panel(4, *CELLS[3], 'The plaster sets, the ash is dug away: the cast.', 4)
finish(o, sys.argv[1], 'p02_hollows')
