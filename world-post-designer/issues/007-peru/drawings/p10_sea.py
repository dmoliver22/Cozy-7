"""Issue 007 page 10: the Pacific off Peru in cross-section, an ordinary year and a Niño year, drawn after NOAA's
explanation (trade winds blow west and pile warm water towards Asia; cold water rises off South America with nutrients
from the deep; in El Niño the winds weaken, the warm water moves back east, and upwelling "weakens or stops altogether",
with fewer phytoplankton and fish). The rain and floods are Carranza's of 1891 (Boletín I, no. 9). Not to scale.
Run: python3 p10_sea.py out.svg  (render at 154 x 120)"""
import sys
from common import INK, RED, SOFT, PALE, SAND, CLAY, GRAVEL, PINK, start, text, finish, P
W, H, o = start('154x120')
del o[2]
o.append('<defs><marker id="ah" viewBox="0 0 6 6" refX="5" refY="3" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
         f'<path d="M0,0 L6,3 L0,6 Z" fill="{SOFT}"/></marker>'
         '<marker id="ahr" viewBox="0 0 6 6" refX="5" refY="3" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
         f'<path d="M0,0 L6,3 L0,6 Z" fill="{RED}"/></marker></defs>')
CX = 132.0                                   # where the sea meets Peru

def panel(top, nino):
    SURF, BOT = top + 17.0, top + 54.0
    text(o, 0, top + 4.2, 'A NIÑO YEAR' if nino else 'AN ORDINARY YEAR', size=3.2, fam='Oswald', weight=600, ls=0.4,
         fill=RED if nino else INK)
    # the cold water, then the warm layer over it
    o.append(f'<rect x="0" y="{SURF:.2f}" width="{CX:.2f}" height="{BOT-SURF:.2f}" fill="{GRAVEL}"/>')
    if not nino:
        b = [(0, SURF + 22), (40, SURF + 19), (80, SURF + 12), (110, SURF + 6), (CX, SURF + 2.2)]
    else:
        b = [(0, SURF + 15), (40, SURF + 14), (80, SURF + 13.5), (110, SURF + 14), (CX, SURF + 15)]
    warm = [(0, SURF)] + [(CX, SURF)] + b[::-1]
    o.append(f'<polygon points="{P(warm)}" fill="{PINK}"/>')
    o.append(f'<polyline points="{P(b)}" fill="none" stroke="{RED}" stroke-width="0.3" stroke-dasharray="1.2,0.8"/>')
    o.append(f'<line x1="0" y1="{SURF:.2f}" x2="{CX:.2f}" y2="{SURF:.2f}" stroke="{INK}" stroke-width="0.35"/>')
    # Peru: the shore and the first mountains
    land = [(CX, BOT), (CX, SURF), (CX + 4, SURF - 1.0), (CX + 9, SURF - 3.5), (CX + 13, SURF - 6.5), (CX + 16, SURF - 5.8),
            (CX + 19, SURF - 8.5), (154, SURF - 8), (154, BOT)]
    o.append(f'<polygon points="{P(land)}" fill="{CLAY}" stroke="{INK}" stroke-width="0.3"/>')
    text(o, 143.5, SURF + 8.0, 'PERU', size=2.8, fam='Oswald', weight=600, anchor='middle', ls=0.4)
    # winds
    n, L = (3, 14.0) if not nino else (2, 6.0)
    for k in range(n):
        x1 = 124 - k * 26; y = top + 9.0 + (k % 2) * 2.2
        o.append(f'<line x1="{x1:.2f}" y1="{y:.2f}" x2="{x1 - L:.2f}" y2="{y:.2f}" stroke="{SOFT}" stroke-width="0.5" marker-end="url(#ah)"/>')
    text(o, 0, top + 10.0, 'THE TRADE WINDS WEAKEN' if nino else 'THE TRADE WINDS BLOW WEST', size=2.3, fam='Oswald', weight=500,
         fill=SOFT, ls=0.3)
    # warm water label and arrow
    if not nino:
        text(o, 3, SURF + 6.0, 'WARM WATER, PILED UP', size=2.4, fam='Oswald', weight=600, fill=RED, ls=0.3)
        text(o, 3, SURF + 9.2, 'TOWARDS ASIA', size=2.4, fam='Oswald', weight=600, fill=RED, ls=0.3)
    else:
        text(o, 3, SURF + 6.0, 'THE WARM WATER MOVES BACK EAST', size=2.4, fam='Oswald', weight=600, fill=RED, ls=0.3)
        o.append(f'<line x1="62" y1="{SURF + 9.6:.2f}" x2="96" y2="{SURF + 9.6:.2f}" stroke="{RED}" stroke-width="0.5" marker-end="url(#ahr)"/>')
    text(o, 3, BOT - 3.0, 'COLD WATER', size=2.4, fam='Oswald', weight=600, fill=INK, ls=0.3)
    # rising cold water at the coast
    if not nino:
        for k, (x0, x1) in enumerate(((104, 121), (112, 126), (120, 130))):
            y0 = BOT - 3 - k * 1.5
            o.append(f'<path d="M{x0},{y0:.2f} C{x0+2},{SURF + 14:.2f} {x1-3},{SURF + 8:.2f} {x1},{SURF + 1.8:.2f}" fill="none" '
                     f'stroke="{INK}" stroke-width="0.45" marker-end="url(#ah)"/>')
        text(o, 100, BOT - 10.0, 'COLD WATER RISES,', size=2.3, fam='Oswald', weight=500, fill=INK, anchor='end', ls=0.2)
        text(o, 100, BOT - 7.0, 'WITH NUTRIENTS', size=2.3, fam='Oswald', weight=500, fill=INK, anchor='end', ls=0.2)
        text(o, 100, BOT - 4.0, 'FROM THE DEEP', size=2.3, fam='Oswald', weight=500, fill=INK, anchor='end', ls=0.2)
        text(o, CX - 1.5, SURF - 1.4, 'fish and seabirds', size=2.4, italic=True, fill=INK, anchor='end')
        text(o, 143.5, SURF + 12.5, 'a dry coast', size=2.3, italic=True, fill=INK, anchor='middle')
    else:
        o.append(f'<path d="M118,{BOT - 4:.2f} C119,{BOT - 10:.2f} 121,{BOT - 13:.2f} 123,{BOT - 16:.2f}" fill="none" '
                 f'stroke="{INK}" stroke-width="0.45" stroke-dasharray="1,0.8" marker-end="url(#ah)"/>')
        text(o, 114, BOT - 7.0, 'THE RISING WEAKENS', size=2.3, fam='Oswald', weight=500, fill=INK, anchor='end', ls=0.2)
        text(o, 114, BOT - 4.0, 'OR STOPS', size=2.3, fam='Oswald', weight=500, fill=INK, anchor='end', ls=0.2)
        text(o, CX - 1.5, SURF - 1.4, 'fewer fish', size=2.4, italic=True, fill=INK, anchor='end')
        text(o, 143.5, SURF + 12.5, 'heat and rain,', size=2.3, italic=True, fill=INK, anchor='middle')
        text(o, 143.5, SURF + 15.4, 'as in 1891', size=2.3, italic=True, fill=INK, anchor='middle')

panel(0, False)
panel(62, True)
text(o, 0, 119.2, 'WEST: THE OPEN PACIFIC', size=2.2, fam='Oswald', weight=400, fill=SOFT, ls=0.4)
text(o, 154, 119.2, 'EAST: SOUTH AMERICA', size=2.2, fam='Oswald', weight=400, fill=SOFT, ls=0.4, anchor='end')
finish(o, sys.argv[1], 'p10_sea')
