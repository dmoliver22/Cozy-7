"""The giant deer of the Irish bogs drawn to scale, seen from the front so that the antlers read true: Megaloceros giganteus (about 2 m at the
shoulder, antlers up to about 3.6 m across) beside a person of 1.75 m and a red deer stag (about 1.2 m at the shoulder). Default 101.33 x 100 mm; env SIZE=WxH.
python3 -I deer.py out.svg"""
import sys, os, math
W, H = (float(v) for v in os.environ.get('SIZE', '101.33x100').split('x'))
INK = '#1d1b18'; RED = '#B5121B'; SOFT = '#6b665c'; PALE = '#b9b3a6'; SAND = '#f3eee2'
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Newsreader" fill="{INK}" stroke-linecap="round" stroke-linejoin="round">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>', f'<rect x="0.3" y="0.3" width="{W-0.6}" height="{H-0.6}" fill="none" stroke="{INK}" stroke-width="0.3"/>']
def t(x, y, s, size=2.4, anchor='start', fam='Newsreader', weight=400, fill=INK, italic=False, ls=0):
    st = ' font-style="italic"' if italic else ''
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" font-family="{fam}" font-weight="{weight}" fill="{fill}" letter-spacing="{ls}"{st}>{s}</text>')
GROUND = H - 24.0
S = (GROUND - 13.0) / 3.65   # mm per metre: the antler tips at about 3.6 m must clear the dimension line
def P(pts): return ' '.join(f'{x:.2f},{y:.2f}' for x, y in pts)
def deer_front(cx, h, span=None, palmate=False):
    """A deer facing the reader: cx is the centre line on the ground, h the shoulder height in metres."""
    def m(xm, ym): return cx + xm * S, GROUND - ym * S
    cw = 0.30 * h                      # half chest width
    # legs first (behind the body): hind pair a little inside and lighter
    for xm, hind in ((-0.17*h, True), (0.17*h, True), (-0.22*h, False), (0.22*h, False)):
        w = 0.055 * h
        o.append(f'<path d="M{P([m(xm - w, 0.55*h)])} L{P([m(xm - w*0.8, 0.0)])} L{P([m(xm + w*0.8, 0.0)])} L{P([m(xm + w, 0.55*h)])} Z" fill="{SAND if not hind else "#e6e1d4"}" stroke="{INK}" stroke-width="0.35"/>')
    # body: chest and brisket, shoulders
    body = (f'M{P([m(-cw, 0.95*h)])} C{P([m(-cw*1.05, 0.70*h), m(-cw*0.9, 0.48*h), m(-cw*0.55, 0.45*h)])} '
            f'C{P([m(-cw*0.2, 0.40*h), m(cw*0.2, 0.40*h), m(cw*0.55, 0.45*h)])} C{P([m(cw*0.9, 0.48*h), m(cw*1.05, 0.70*h), m(cw, 0.95*h)])} '
            f'C{P([m(cw*0.8, 1.06*h), m(-cw*0.8, 1.06*h), m(-cw, 0.95*h)])} Z')
    o.append(f'<path d="{body}" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
    # neck and head: the neck rises from the shoulders to a long face seen from the front
    nw = 0.13 * h; top = 1.25 * h
    o.append(f'<path d="M{P([m(-nw*1.3, 1.0*h)])} C{P([m(-nw*1.2, 1.06*h), m(-nw*0.9, 1.10*h), m(-nw*0.9, 1.12*h)])} L{P([m(nw*0.9, 1.12*h)])} C{P([m(nw*0.9, 1.10*h), m(nw*1.2, 1.06*h), m(nw*1.3, 1.0*h)])} Z" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
    hw = 0.085 * h
    o.append(f'<path d="M{P([m(-hw*1.15, top)])} C{P([m(-hw*1.3, top - 0.12*h), m(-hw*0.9, top - 0.26*h), m(-hw*0.55, top - 0.30*h)])} '
             f'C{P([m(-hw*0.25, top - 0.32*h), m(hw*0.25, top - 0.32*h), m(hw*0.55, top - 0.30*h)])} C{P([m(hw*0.9, top - 0.26*h), m(hw*1.3, top - 0.12*h), m(hw*1.15, top)])} '
             f'C{P([m(hw*0.8, top + 0.05*h), m(-hw*0.8, top + 0.05*h), m(-hw*1.15, top)])} Z" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
    for sgn in (-1, 1):   # eyes, ears
        ex, ey = m(sgn*hw*0.75, top - 0.06*h); o.append(f'<circle cx="{ex:.2f}" cy="{ey:.2f}" r="{0.012*h*S:.2f}" fill="{INK}"/>')
        o.append(f'<path d="M{P([m(sgn*hw*1.1, top - 0.02*h)])} C{P([m(sgn*hw*2.2, top + 0.02*h), m(sgn*hw*2.6, top + 0.10*h), m(sgn*hw*1.9, top + 0.12*h)])} L{P([m(sgn*hw*1.1, top + 0.03*h)])} Z" fill="{SAND}" stroke="{INK}" stroke-width="0.3"/>')
    nx, ny = m(0, top - 0.30*h); o.append(f'<ellipse cx="{nx:.2f}" cy="{ny:.2f}" rx="{0.03*h*S:.2f}" ry="{0.018*h*S:.2f}" fill="{INK}"/>')
    base = top + 0.04 * h
    if palmate:
        half = span / 2
        for sgn in (-1, 1):
            # the beam leaves the skull outward, the palm broadens into a blade whose upper edge carries the tines
            x = lambda f: sgn * (hw * 0.6 + f * (half - hw * 0.6))
            blade = (f'M{P([m(x(0.0), base)])} C{P([m(x(0.08), base + 0.10*h), m(x(0.22), base + 0.16*h), m(x(0.34), base + 0.16*h)])} '
                     f'C{P([m(x(0.55), base + 0.16*h), m(x(0.80), base + 0.20*h), m(x(1.0), base + 0.30*h)])} '      # lower edge to the tip
                     f'C{P([m(x(0.97), base + 0.40*h), m(x(0.88), base + 0.46*h), m(x(0.80), base + 0.45*h)])} '     # the tip turns
                     f'C{P([m(x(0.66), base + 0.44*h), m(x(0.50), base + 0.38*h), m(x(0.36), base + 0.32*h)])} '     # upper edge of the palm
                     f'C{P([m(x(0.26), base + 0.28*h), m(x(0.10), base + 0.20*h), m(x(0.02), base + 0.08*h)])} Z')
            o.append(f'<path d="{blade}" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
            for f, ln, lean in ((0.40, 0.12, 0.0), (0.52, 0.14, 0.02), (0.64, 0.15, 0.03), (0.76, 0.13, 0.04), (0.88, 0.09, 0.05)):
                bx = x(f); by = base + 0.32*h + (f - 0.36) * 0.22 * h
                o.append(f'<path d="M{P([m(bx, by - 0.02*h)])} L{P([m(bx + sgn*lean*h, by + ln*h)])}" stroke="{INK}" stroke-width="0.5" fill="none"/>')
            # brow tine: a flat lobe over the face
            o.append(f'<path d="M{P([m(x(0.03), base + 0.02*h)])} C{P([m(x(0.05), base - 0.08*h), m(x(0.14), base - 0.12*h), m(x(0.20), base - 0.06*h)])} C{P([m(x(0.16), base - 0.01*h), m(x(0.10), base + 0.04*h), m(x(0.06), base + 0.06*h)])} Z" fill="{SAND}" stroke="{INK}" stroke-width="0.35"/>')
    else:
        for sgn in (-1, 1):
            beam = [(sgn*hw*0.8, base), (sgn*0.18*h, base + 0.22*h), (sgn*0.30*h, base + 0.52*h), (sgn*0.34*h, base + 0.68*h)]
            o.append(f'<path d="M{P([m(*beam[0])])} C{P([m(*beam[1]), m(*beam[2]), m(*beam[3])])}" fill="none" stroke="{INK}" stroke-width="0.55"/>')
            for (bx, by), (dx, dy) in zip([(sgn*0.10*h, base + 0.10*h), (sgn*0.21*h, base + 0.30*h), (sgn*0.28*h, base + 0.46*h), (sgn*0.33*h, base + 0.62*h)],
                                          [(-sgn*0.02, 0.14), (-sgn*0.03, 0.16), (-sgn*0.02, 0.15), (sgn*0.08, 0.10)]):
                o.append(f'<path d="M{P([m(bx, by)])} L{P([m(bx + dx*h, by + dy*h)])}" fill="none" stroke="{INK}" stroke-width="0.45"/>')
    return m
span = 3.6
gcx = 6.0 + 0.3 * S + span / 2 * S + 2.0        # room on the left for the person
mG = deer_front(gcx, 2.0, span, palmate=True)
# the span, in red, above the antlers
y_sp = GROUND - 3.65 * S - 2.5
x1, x2 = gcx - span / 2 * S, gcx + span / 2 * S
o.append(f'<path d="M{x1:.2f},{y_sp:.2f} H{x2:.2f} M{x1:.2f},{y_sp-1.2:.2f} v2.4 M{x2:.2f},{y_sp-1.2:.2f} v2.4" fill="none" stroke="{RED}" stroke-width="0.35"/>')
t((x1 + x2) / 2, y_sp - 1.6, 'ANTLERS UP TO ABOUT 3.6 METRES ACROSS', 2.3, 'middle', 'Oswald', 500, RED, ls=0.5)
# the shoulder height in red to the right of the body
xr = gcx + 0.30 * 2.0 * S + 2.0
o.append(f'<path d="M{xr:.2f},{GROUND:.2f} V{GROUND - 2.0*S:.2f} M{xr-1.0:.2f},{GROUND - 2.0*S:.2f} h2 M{xr-1.0:.2f},{GROUND:.2f} h2" fill="none" stroke="{RED}" stroke-width="0.35"/>')
t(xr + 1.5, GROUND - 1.0 * S + 0.8, '2 m at the shoulder', 2.1, 'start', 'Oswald', 500, RED)
# a person of 1.75 m on the left
px = 6.0 + 1.6; ph = 1.75 * S
o.append(f'<circle cx="{px:.2f}" cy="{GROUND-ph+1.0:.2f}" r="1.0" fill="none" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<path d="M{px:.2f},{GROUND-ph+2.0:.2f} v{ph*0.42:.2f} M{px-1.8:.2f},{GROUND-ph+4.2:.2f} h3.6 M{px:.2f},{GROUND-ph*0.56:.2f} l-1.4,{ph*0.56:.2f} M{px:.2f},{GROUND-ph*0.56:.2f} l1.4,{ph*0.56:.2f}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
# the red deer stag, 1.2 m, on the right
scx = W - 6.0 - 0.36 * 1.2 * S
deer_front(scx, 1.2)
o.append(f'<line x1="4" y1="{GROUND:.2f}" x2="{W-4}" y2="{GROUND:.2f}" stroke="{INK}" stroke-width="0.3"/>')
t(px, GROUND + 3.2, 'a person, 1.75 m', 2.0, 'middle', italic=True, fill=SOFT)
t(gcx - 0.3*2.0*S, GROUND + 3.4, 'GIANT DEER', 3.0, 'start', 'Oswald', 500, ls=0.9)
cx0 = gcx - 0.3*2.0*S
for i, line in enumerate(['Megaloceros giganteus. About 2 m at the shoulder and',
                          '450 to 700 kg; the antlers alone weighed up to 40 kg,',
                          'and like all deer’s were grown afresh every year.']):
    t(cx0, GROUND + 6.6 + 2.6 * i, line, 2.0, 'start', italic=True, fill=SOFT)
t(W - 4, GROUND + 3.2, 'RED DEER STAG', 2.3, 'end', 'Oswald', 500, ls=0.6)
t(W - 4, GROUND + 6.0, 'about 1.2 m', 2.0, 'end', italic=True, fill=SOFT)
bx, by = 6.0, H - 3.4
for i in range(4):
    o.append(f'<rect x="{bx+i*S:.2f}" y="{by}" width="{S:.2f}" height="1.2" fill="{INK if i%2==0 else "#fff"}" stroke="{INK}" stroke-width="0.25"/>')
    t(bx + i * S, by - 1.2, str(i), 2.0, 'middle', 'Oswald')
t(bx + 4 * S, by - 1.2, '4 metres', 2.0, 'middle', 'Oswald')
t(W - 4, H - 8.2, 'Sizes after the Natural History Museum, London, Lister (2005) and', 1.9, 'end', italic=True, fill=PALE)
t(W - 4, H - 5.6, 'Guinness World Records; the largest antlers known were wider still. Simplified.', 1.9, 'end', italic=True, fill=PALE)
o.append('</svg>')
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(o)); print('deer ok')
