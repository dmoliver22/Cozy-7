"""Page 15: seven things that seven people in this issue got away with. Seven fields of 44.5 mm, 312 x 40 mm. Ours. python3 -P art/n15_escape.py images"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
W, H = 312, 40; o = []; C = W / 7; R = random.Random(3)
def put(i, items): o.append(f'<g transform="translate({C * (i + .5):.2f} 20)">{"".join(items)}</g>')
# A the priest's hat
put(0, [blob([(-20, 7), (-14, 3.4), (0, 2), (14, 3.4), (20, 7), (12, 11.6), (0, 13), (-12, 11.6)], INK, k=8), blob([(-9, 7), (-9.6, -2), (-8.6, -9.6), (0, -11.6), (8.6, -9.6), (9.6, -2), (9, 7), (0, 8.6)], INK, k=8), curve([(-9.4, 2.6), (0, 4.6), (9.4, 2.6)], 1.5, mix(.45))])
# B a bundle of green fodder, tied
it = []
for j in range(27): a = -24 + 48 * j / 26 + R.uniform(-2, 2); L = R.uniform(15, 20); x = math.sin(math.radians(a)) * L; y = 4 - math.cos(math.radians(a)) * L; it.append(curve([(a * .13, 16), (a * .10, 5), (x * .62, y * .55), (x, y)], .8)); it += [blob([(x + dx, y + dy - 1.9), (x + dx + 1.2, y + dy), (x + dx, y + dy + 1.9), (x + dx - 1.2, y + dy)], INK, k=5) for dx, dy in ((0, -1), (-1.9, 1.4), (1.9, 1.4))]
put(1, it + [shape([(-4.4, 3.4), (4.4, 3.4), (4.4, 7.4), (-4.4, 7.4)], RED)])
# C scissors
def half(s): return [f'<g transform="scale({s} 1) rotate(24)">' + blob([(0, 1), (-1.9, -2), (-1.3, -17), (.2, -18), (1.5, -4)], INK, k=7) + line([(0, 1), (.2, 6)], 2.4, INK) + f'<ellipse cx="1.1" cy="11.2" rx="4.1" ry="5.6" fill="none" stroke="{RED}" stroke-width="2.6"/></g>']
put(2, half(1) + half(-1) + [circ(0, 0, 1.15, WHITE)])
# D a bed, somebody in it under the sheet, and a lamp on the floor
put(3, [shape([(-19, -11), (-16.4, -11), (-16.4, 12), (-19, 12)], INK), shape([(16.4, -4), (19, -4), (19, 12), (16.4, 12)], INK), shape([(-17, 3.4), (17, 3.4), (17, 7), (-17, 7)], INK), blob([(-16, 3.4), (-16, -2.4), (-12.6, -5.4), (-8.6, -4), (-5, -1.6), (4, -2.6), (11, -2), (13.4, -5.6), (16, -2), (16.4, 3.4)], CREAM, INK, 1, 8), curve([(-5.4, 0), (1, .4), (9, .2)], .6), curve([(-2, 2), (5, 1.8), (12, 1.9)], .6), shape([(-4, 15.4), (2.6, 15.4), (2.6, 11.4), (-4, 11.4)], RED), blob([(3, 13.4), (6.4, 11), (11.6, 13.2), (6.4, 15.6)], RED, k=7)])
# E the visiting card: its words stand on the page
put(4, [shape([(-19, -10.5), (19, -10.5), (19, 10.5), (-19, 10.5)], WHITE, INK, 1.1)])
# F tobacco: leaves rolled and tied
it = []
for k, (x, r) in enumerate(((-11, -9), (-5.4, -4), (0, 0), (5.4, 4), (11, 9))): it.append(f'<g transform="translate({x} 1) rotate({r})">' + blob([(0, -14), (3, -11), (3.4, 2), (2.6, 13), (0, 15), (-2.6, 13), (-3.4, 2), (-3, -11)], INK if k % 2 == 0 else mix(.34), WHITE, .6, 7) + curve([(-.6, -11), (.6, 0), (-.4, 12)], .5, mix(.7)) + '</g>')
put(5, it + [shape([(-15.6, -3), (15.6, -3), (15.6, .6), (-15.6, .6)], RED), blob([(0, -1), (5, -5), (7, -2), (2, .2)], RED, WHITE, .5, 6), blob([(0, -1), (-5, -5), (-7, -2), (-2, .2)], RED, WHITE, .5, 6)])
# G a sock full of letters
it = []
for x, a, h in ((-4.4, -14, 9), (0, -2, 11), (4, 11, 8.6)): it.append(f'<g transform="translate({x - 1} -7) rotate({a})">' + shape([(-3.6, 2), (-3.6, -h), (3.6, -h), (3.6, 2)], CREAM, INK, .8) + ''.join(line([(-2.2, -h + 2 + 2 * j), (2, -h + 2 + 2 * j)], .5) for j in range(3)) + '</g>')
put(6, it + [blob([(-8, -7), (-8.2, 1), (-8.4, 8), (-7, 14), (-1, 16), (8, 16), (14, 14.6), (15.4, 10), (11, 7), (6.4, 4), (5.4, -1), (5.6, -7)], RED, k=8), shape([(-8.4, -8), (6, -8), (6, -3.6), (-8.4, -3.6)], INK)])
save('n15-escape', W, H, o)
