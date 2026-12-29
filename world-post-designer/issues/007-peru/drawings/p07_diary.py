"""Issue 007 page 7: Carrión's last 39 days, from his diary and his classmates' record, in Medina et al., La verruga peruana y
Daniel A. Carrion (Lima, 1886), page images seen: p. 39 (27 August 1885, four inoculations; "Hasta el 17 de Setiembre … no he tenido
absolutamente nada"; 17 September, the left ankle; 19th, "me hacían castañetear involuntariamente los dientes"), p. 41 (Día 26, "A partir
de hoy me observarán mis compañeros"), pp. 44–46 (Día 2: "he aquí la prueba palpable…"), p. 48 (4 October, "aún no he muerto"),
p. 50 (5 October, "A las 11½ lanzó un último suspiro")."""
import sys
from common import INK, RED, SOFT, PALE, CLAY, start, text, finish
W, H, o = start('101.33x100')
Y0, STEP, SX = 16.0, 1.95, 24.0
def dy(i): return Y0 + i * STEP
for i in range(40):
    col = CLAY if i < 21 else SOFT
    o.append(f'<rect x="{SX}" y="{dy(i):.2f}" width="4.2" height="{STEP-0.25:.2f}" fill="{col}"/>')
text(o, 4.5, 6.5, 'THIRTY-NINE DAYS', size=3.0, fam='Oswald', weight=600, ls=0.3)
text(o, 4.5, 10.4, 'From Carrión’s diary, and his friends’ record', size=2.6, italic=True, fill=SOFT)
for i, lab in [(0, '27 AUG'), (5, '1 SEPT'), (35, '1 OCT'), (39, '5 OCT')]:
    y = dy(i) + STEP / 2
    o.append(f'<line x1="{SX-2.2}" y1="{y:.2f}" x2="{SX-0.4}" y2="{y:.2f}" stroke="{INK}" stroke-width="0.25"/>')
    text(o, SX - 3.0, y + 0.8, lab, size=2.2, fam='Oswald', weight=500, fill=SOFT, anchor='end', ls=0.2)
ev = [(0, 17.5, '27 AUG · FOUR PRICKS, TWO IN EACH ARM', 'with blood from a boy’s verruga'),
      (10, 36.5, 'THREE WEEKS OF “ABSOLUTELY NOTHING”', None),
      (21, 52.0, '17 SEPT · A PAIN IN THE LEFT ANKLE', None),
      (23, 59.0, '19 SEPT · SHIVERING AND FEVER', 'shivering “that made my teeth chatter”'),
      (30, 69.0, '26 SEPT · HIS FRIENDS TAKE OVER THE DIARY', None),
      (36, 76.0, '2 OCT · “THE CLEAR PROOF”', 'he says it is the fever of La Oroya'),
      (38, 86.0, '4 OCT · “I AM NOT DEAD YET”', None),
      (39, 93.0, '5 OCT · HE DIES, AT 11.30 AT NIGHT', None)]
LX = 33.0
for i, ly, head, sub in ev:
    y = dy(i) + STEP / 2
    o.append(f'<polyline points="{SX+4.4:.2f},{y:.2f} {LX-3.2:.2f},{y:.2f} {LX-1.0:.2f},{ly-0.9:.2f}" fill="none" stroke="{RED}" stroke-width="0.3"/>')
    o.append(f'<circle cx="{SX+4.4:.2f}" cy="{y:.2f}" r="0.6" fill="{RED}"/>')
    text(o, LX, ly, head, size=2.35, fam='Oswald', weight=600, ls=0.15)
    if sub:
        text(o, LX, ly + 3.0, sub, size=2.45, italic=True, fill=SOFT)
finish(o, sys.argv[1], 'p07_diary')
