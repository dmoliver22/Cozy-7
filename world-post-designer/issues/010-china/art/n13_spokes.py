"""Page 13. The story is written along the spokes of the cart wheel. The court's papers cover nineteen days, so nineteen spokes have words. Then there are none.
python3 -P art/n13_spokes.py out.svg   (312 x 381 mm, the page from y = 84 to 465)"""
import sys, math, random, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ink import css, width, line
from latin import word
W, H = 312, 381; CX, CY = 84.0, 215.5; INK, RED, WHITE = '#141211', '#B5121B', '#ffffff'; random.seed(762); o = []; a = o.append
RI, RO, HUB = 192.0, 214.0, 30.0; N = 50; step = 2 * math.pi / N; T0 = -math.pi / 2 + step / 2
P = lambda r, t: (CX + r * math.cos(t), CY + r * math.sin(t)); pt = lambda r, t: '%.2f %.2f' % P(r, t)
def arc(r, t0, t1, w, c): a(f'<path d="M{pt(r,t0)}A{r:.2f} {r:.2f} 0 {int(t1-t0>math.pi)} 1 {pt(r,t1)}" fill="none" stroke="{c}" stroke-width="{w}"/>')
def ring(r0, r1, fill): a(f'<path fill-rule="evenodd" fill="{fill}" d="' + ''.join(f'M{CX-r:.2f} {CY}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0z' for r in (r1, r0)) + '"/>')
STORY = ('Jin’er and Xiangzi were eight years old. They were sitting outside a shop, in a town on the Silk Road near Turfan. It was the summer of 762. A cart was coming back from the brickfield, and its ox had bolted. It went over both of them. '
 '“From the waist down his bones are all broken,” Jin’er’s father wrote to the court. “I fear he will not live.” Xiangzi’s father wrote nearly the same about her. '
 'The driver was Kang Shifen, a hired man of thirty. The cart was borrowed. He had not known the ox. He had pulled, he said, but it was “beyond my strength”. They questioned him three times, and he denied nothing. '
 'Then he asked for something. Let me nurse them, he said. “If they do not recover and die, I ask to be sentenced according to the law.” '
 'The law had a clock for this. He could take the children into his care, and he answered for their lives. For broken bones it was fifty days. If one of them died before the fiftieth, it was judged as a killing, and he would be sent into exile, three thousand li away. '
 'The court let him try. Other men had to sign for him. On the 22nd of the month he was let out, to go to the children.')
R0, R1 = 43.0, RI - 5
def wrap(size):
    L, cur = [], ''
    for w in STORY.split():
        if width((cur + ' ' + w).strip(), size) > R1 - R0: L.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    return L + [cur]
size = 7.0
while len(wrap(size)) > 19: size -= .01
L = wrap(size); print('type', round(size / .352778, 1), 'pt;', len(L), 'spokes with words;', len(STORY.split()), 'words')
# the spokes without words: bare blades
def blade(t, fill, k=1.0):
    w = [(HUB - 2, 1.5), (60, 2.1), (110, 2.7), (160, 3.3), (RI + 1, 4.2)]; q = []
    for r, v in [(r, -v) for r, v in w] + [(r, v) for r, v in reversed(w)]: x, y = P(r, t); q.append('%.2f %.2f' % (x - v * k * math.sin(t), y + v * k * math.cos(t)))
    a(f'<path d="M{"L".join(q)}Z" fill="{fill}" stroke="{INK if fill == WHITE else fill}" stroke-width=".45" stroke-linejoin="round"/>')
for i in range(19, 49):
    t = T0 + i * step; blade(t, WHITE)
    for k in (-1.1, -.2, .8):
        r0 = 40 + random.random() * 60; r1 = min(r0 + 40 + random.random() * 70, RI - 3); s, c = math.sin(t), math.cos(t); x0, y0 = P(r0, t); x1, y1 = P(r1, t)
        a(f'<path d="M{x0-k*s:.2f} {y0+k*c:.2f}L{x1-k*1.4*s:.2f} {y1+k*1.4*c:.2f}" stroke="{INK}" stroke-width=".16"/>')
for i, t_ in enumerate(L):                                                            # the words, each line from the hub to the rim
    t = T0 + i * step; x, y = P(R0, t); s, c = math.sin(t), math.cos(t); b = size * .30
    ws = (R1 - R0 - width(t_, size)) / max(1, t_.count(' ')) if i < len(L) - 1 else 0
    a(line(t_, x - b * s, y + b * c, size, 'read', INK, math.degrees(t), extra=f'word-spacing="{ws:.3f}"'))
t = T0 + 49 * step; blade(t, RED, 1.25); x, y = P(R0, t); b = 1.75; a(line('Day fifty. After this day, nobody could call it a killing.', x - b * math.sin(t), y + b * math.cos(t), 5.4, 'read', WHITE, math.degrees(t)))
# the rim
ring(RI, RO, INK)
for k in range(10):
    t0 = T0 - step / 2 + k * 5 * step; a(f'<path d="M{pt(RI,t0)}L{pt(RI+9,t0+.010)}L{pt(RI+13,t0-.010)}L{pt(RO,t0)}" stroke="{WHITE}" stroke-width=".8" fill="none"/>')
    for r in [RI + 1.2 + j * 1.05 for j in range(4)] + [RO - 1.2 - j * 1.05 for j in range(4)]:
        u = t0 + .016
        while u < t0 + 5 * step - .02:
            v = min(u + random.uniform(.04, .24), t0 + 5 * step - .012); arc(r, u, v, random.choice((.14, .2, .26)), WHITE); u = v + random.uniform(.01, .05)
for i in range(N):
    t = T0 + i * step; x, y = P((RI + RO) / 2, t); a(f'<g transform="translate({x:.2f} {y:.2f}) rotate({math.degrees(t) + 90:.2f})">' + word(str(i + 1), 0, 3.6, 11, RED if False else WHITE) + '</g>')
# the nave
a(f'<circle cx="{CX}" cy="{CY}" r="{HUB}" fill="{INK}"/>')
for r in (HUB - 1.6, HUB - 3.4, 18.4, 17.0): a(f'<circle cx="{CX}" cy="{CY}" r="{r}" fill="none" stroke="{WHITE}" stroke-width=".4"/>')
for r in [19.6 + j * .9 for j in range(6)]:
    u = random.uniform(0, 1)
    while u < 6.6: v = u + random.uniform(.2, .9); arc(r, u, v, .18, WHITE); u = v + random.uniform(.05, .3)
a(f'<circle cx="{CX}" cy="{CY}" r="11.5" fill="{WHITE}"/><circle cx="{CX}" cy="{CY}" r="9.6" fill="{INK}"/>')
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">{css("read")}<defs><clipPath id="f"><rect width="{W}" height="{H}"/></clipPath></defs><g clip-path="url(#f)">' + ''.join(o) + '</g></svg>')
