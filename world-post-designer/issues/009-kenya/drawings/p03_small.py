"""Issue 009 page 3: three small drawings for the stickers. WHICH=clock (38x38): ordinary hours outside, Swahili hours in red inside, straight across
the dial (Steere's Handbook). WHICH=coins (60x18): three ten-cent coins as plain rings, no design (money rules, notes I).
WHICH=tent (84x27): a lady of Lamu under her two cloths, four sticks, a bearer before and behind (Stigand, 1913, p. 153). Usage: p03_small.py out.svg"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL
w = os.environ['WHICH']; W, H, o = start({'clock': '38x38', 'coins': '60x18', 'tent': '84x27'}[w]); del o[2]
o.append(f'<rect x="-1" y="-1" width="{W+2}" height="{H+2}" fill="{CRUMB}"/>')
if w == 'clock':
    c = 19; o.append(f'<circle cx="{c}" cy="{c}" r="18.2" fill="#fff" stroke="{INK}" stroke-width="1.1"/>')
    for n in range(1, 13):
        a = math.radians(30 * n - 90); x, y = math.cos(a), math.sin(a)
        text(o, c + 14.6 * x, c + 14.6 * y + 1.55, str(n), 4.3, 'middle', 'Oswald', 600, INK); text(o, c + 9.3 * x, c + 9.3 * y + 1.1, str((n + 5) % 12 + 1), 3.1, 'middle', 'Oswald', 600, RED)
    o.append(f'<path d="M{c},{c} L{c-6.6},{c}" stroke="{INK}" stroke-width="1.7"/><path d="M{c+2},{c} L{c+6.8},{c}" stroke="{RED}" stroke-width="0.9" stroke-dasharray="0.1 1.7"/><circle cx="{c}" cy="{c}" r="1.4" fill="{INK}"/>')
elif w == 'coins':
    for i in range(3):
        x = 10 + 20 * i; o.append(f'<circle cx="{x}" cy="9" r="7.6" fill="{CLAY}" stroke="{INK}" stroke-width="0.8"/><circle cx="{x}" cy="9" r="6.3" fill="none" stroke="{INK}" stroke-width="0.25"/><circle cx="{x}" cy="9" r="2" fill="{CRUMB}" stroke="{INK}" stroke-width="0.8"/>')
else:
    o.append(f'<line x1="2" y1="25" x2="82" y2="25" stroke="{INK}" stroke-width="0.5"/>')
    def leg(x, lean, col=INK): o.append(f'<path d="M{x},17 L{x+lean},24.1 l2.1,0" stroke="{col}" stroke-width="1.5" fill="none"/>')
    def person(x):
        o.append(f'<circle cx="{x}" cy="5.6" r="2.3" fill="{INK}"/><path d="M{x-2.4},19 L{x-2},9.6 Q{x},7.6 {x+2},9.6 L{x+2.6},19 Z" fill="{INK}"/>'); leg(x - 1.2, -1.6); leg(x + 1.0, 1.4)
    person(15); person(69); leg(39, -1.4); leg(42, 1.5)
    o.append(f'<path d="M21.5,4.6 Q30,6.4 42,5.6 T62.5,4.6 L62,21 q-2.3,1.2 -4.6,0 t-4.6,0 t-4.6,0 t-4.6,0 t-4.6,0 t-4.6,0 t-4.6,0 t-4.6,0 t-3.6,-0.2 Z" fill="{RED}" stroke="{INK}" stroke-width="0.6"/>')
    for r in range(3):
        for i in range(9): o.append(f'<circle cx="{25.6+4.1*i+(2 if r%2 else 0):.1f}" cy="{9.4+3.8*r}" r="0.75" fill="#fff"/>')
    for x in (21.5, 62.5): o.append(f'<line x1="{x}" y1="2" x2="{x}" y2="20.5" stroke="{INK}" stroke-width="0.9"/>')
    o.append(f'<path d="M16.8,11 L21.5,12.2" stroke="{INK}" stroke-width="1.4"/><path d="M67.2,11 L62.5,12.2" stroke="{INK}" stroke-width="1.4"/>')
finish(o, sys.argv[1], w)
