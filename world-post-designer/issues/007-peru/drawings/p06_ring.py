"""Issue 007 page 6: how chuño is made, as a ring of days and nights, from Bernabé Cobo, Historia del Nuevo Mundo (written 1653,
printed 1890), book IV ch. XIII, p. 361 (page image seen in checking round V2): the harvest "por los meses de Mayo y Junio";
spread on the ground "donde les dé de día el sol y de noche los hielos", "doce ó quince días"; "las pisan muy bien"; "otros quince ó
veinte días"; "tan secas y livianas como un corcho"; "de cuatro ó cinco hanegas de Papas verdes no sale más de una de Chuñu";
"aunque se guarde muchos años, no se pudre"; moray: "por dos meses metidas en agua", dried again, "por dentro muy blancas".
The wedges take the longer of Cobo's times: 15 days, then 20."""
import sys, math
from common import INK, RED, SOFT, PALE, SAND, CLAY, start, text, finish
W, H, o = start('101.33x100')
CX, CY, R1, R0 = 30.0, 47.0, 24.5, 16.5
GAP_TOP, TREAD = 30.0, 10.0
D1, D2 = 15, 20
step = (360 - GAP_TOP - TREAD) / (D1 + D2)
def pt(a, r): return CX + r * math.sin(math.radians(a)), CY - r * math.cos(math.radians(a))
def sector(a0, a1, fill):
    x0, y0 = pt(a0, R1); x1, y1 = pt(a1, R1); x2, y2 = pt(a1, R0); x3, y3 = pt(a0, R0)
    big = 1 if a1 - a0 > 180 else 0
    o.append(f'<path d="M{x0:.3f},{y0:.3f} A{R1},{R1} 0 {big} 1 {x1:.3f},{y1:.3f} L{x2:.3f},{y2:.3f} A{R0},{R0} 0 {big} 0 {x3:.3f},{y3:.3f} z" fill="{fill}" stroke="#fff" stroke-width="0.12"/>')
a = GAP_TOP / 2
starts = {}
for i in range(D1 + D2):
    if i == D1:
        starts['tread'] = a; a += TREAD
    sector(a, a + step / 2, CLAY); sector(a + step / 2, a + step, SOFT)
    a += step
def marker(ang, n):
    x, y = pt(ang, (R0 + R1) / 2)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.5" fill="{RED}" stroke="#fff" stroke-width="0.6"/>')
    text(o, x, y + 1.0, str(n), size=2.8, fam='Oswald', weight=600, fill='#fff', anchor='middle')
marker(GAP_TOP / 2 - 7.5, 1)
marker(GAP_TOP / 2 + D1 * step / 2, 2)
marker(starts['tread'] + TREAD / 2, 3)
marker(starts['tread'] + TREAD + D2 * step / 2, 4)
marker(360 - GAP_TOP / 2 + 7.5, 5)
# direction arrow outside the ring
r = R1 + 2.2
a0, a1 = 22, 44
x0, y0 = pt(a0, r); x1, y1 = pt(a1, r)
o.append(f'<path d="M{x0:.2f},{y0:.2f} A{r},{r} 0 0 1 {x1:.2f},{y1:.2f}" fill="none" stroke="{INK}" stroke-width="0.35"/>')
tx, ty = pt(a1 + 0.1, r); ang = math.radians(a1)
dx, dy = math.cos(ang), math.sin(ang)  # tangent, clockwise
px, py = -dy, dx
o.append(f'<path d="M{x1+dx*1.4:.2f},{y1+dy*1.4:.2f} L{x1-px*0.0+(-dx)*0.2+px*0.9:.2f},{y1+(-dy)*0.2+py*0.9:.2f} L{x1-px*0.9-dx*0.2:.2f},{y1-py*0.9-dy*0.2:.2f} z" fill="{INK}"/>')
# centre
text(o, CX, CY - 5.2, '4 or 5', size=6.2, fam='Fraunces', weight=700, anchor='middle')
text(o, CX, CY - 1.4, 'measures of fresh', size=2.3, anchor='middle', fill=SOFT, italic=True)
text(o, CX, CY + 1.6, 'potatoes make', size=2.3, anchor='middle', fill=SOFT, italic=True)
text(o, CX, CY + 7.6, '1', size=6.2, fam='Fraunces', weight=700, anchor='middle', fill=RED)
text(o, CX, CY + 10.6, 'of chuño', size=2.3, anchor='middle', fill=SOFT, italic=True)
# titles
text(o, 4.5, 6.5, 'HOW TO MAKE CHUÑO', size=3.0, fam='Oswald', weight=600, ls=0.3)
text(o, 4.5, 10.4, 'From Bernabé Cobo’s account, written in 1653', size=2.6, italic=True, fill=SOFT)
# steps column
SX = 59.5
steps = [(19.0, 'DIG THEM UP', ['in May or June, as the hard', 'frosts begin']),
         (31.0, 'LEAVE THEM ON THE GROUND', ['sun by day, frost by night,', 'for 12 or 15 days']),
         (43.0, 'TREAD THEM WELL', ['to squeeze out the water']),
         (52.5, 'BACK TO SUN AND FROST', ['for another 15 or 20 days']),
         (62.0, 'CHUÑO', ['“as dry and light as a cork”,', 'and it keeps for years'])]
for i, (y, head, lines) in enumerate(steps, 1):
    o.append(f'<circle cx="{SX+1.9:.2f}" cy="{y-1.0:.2f}" r="1.9" fill="{RED}"/>')
    text(o, SX + 1.9, y - 0.05, str(i), size=2.3, fam='Oswald', weight=600, fill='#fff', anchor='middle')
    text(o, SX + 5.0, y, head, size=2.35, fam='Oswald', weight=600, ls=0.15)
    for j, ln in enumerate(lines):
        text(o, SX + 5.0, y + 3.3 + j * 3.0, ln, size=2.45, fill=INK)
# key
KY = 76.5
o.append(f'<rect x="4.5" y="{KY-2.6}" width="2.6" height="3.2" fill="{CLAY}"/><rect x="7.1" y="{KY-2.6}" width="2.6" height="3.2" fill="{SOFT}"/>')
text(o, 11.5, KY, 'Each wedge is one day of sun and one night of frost', size=2.4, italic=True, fill=SOFT)
# moraya
o.append(f'<rect x="4.5" y="81" width="{W-9:.2f}" height="15.5" fill="{SAND}"/>')
text(o, 7.0, 85.4, 'WHITE CHUÑO, OR MORAYA', size=2.4, fam='Oswald', weight=600, ls=0.2, fill=RED)
for j, ln in enumerate(['For chiefs, white potatoes were frozen and dried, then left in water',
                        'for two months and dried again, leaving them “very white inside”.',
                        'Spanish women ground it into flour for sponge cakes.']):
    text(o, 7.0, 89.0 + j * 3.0, ln, size=2.4)
finish(o, sys.argv[1], 'p06_ring')
