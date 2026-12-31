"""Page 12: the back of a grown right hand at life size (190 mm from wrist to fingertip), the forefinger only a broken red line. Drawn for the issue as one line round the hand; millimetres.   python3 -I art/n12_hand.py images"""
import sys, math
O = sys.argv[1]; K, C, R = '#141211', '#faf4e6', '#B5121B'
W, H = 150, 347; ox, oy = 87, 216                                    # the middle of the wrist on the page; y grows upwards in the hand's own measure
q = lambda p: (ox + p[0], oy - p[1])
UP = [(-39,-138),(-34.5,-95),(-30.5,-52),(-28,-22),(-28,-2),(-31.5,14),(-38,28),(-46,41),(-54,53),(-60.5,64),(-65,75),(-69.5,86),(-74,97),(-78,107.5),(-80,116),(-78.5,122.5),(-74,125),(-69.3,122.5),(-65.5,115),(-62,105.5),(-57.5,97),(-53,88.5),(-48.5,80.5),(-44.8,76.2),(-41.8,77),(-40.7,82),(-40.4,90),(-40.6,100)]
OUT = [(-41.2,109)]                                                   # where the stump begins, thumb side
GONE = [(-42.3,120),(-44,132),(-45.2,143),(-46.6,155),(-48,166),(-47.3,174.5),(-42.6,179.5),(-36.8,179),(-32.8,173),(-31.6,163),(-30.4,150),(-28.2,136),(-25.4,122),(-23,112)]
IN = [(-21.2,105.5)]
STUMP = [(-41,115.5),(-37.6,121.6),(-31.8,123.4),(-26.2,120.4),(-23,113)]
DOWN = [(-19.6,100.8),(-18.3,105.5),(-18.6,118),(-19.2,133),(-19.8,145),(-18.7,158),(-18.4,172),(-17.4,183),(-13.6,189.6),(-8.6,190.6),(-3.6,187.4),(-1.6,178),(-1,165),(-.2,150),(.2,138),(.6,122),(1.6,108),(3,100.6),(4.9,105.5),(6.6,119),(8.2,134),(9,145.5),(10.6,158),(11.7,169),(14.8,176.6),(19.8,178),(24.6,174.4),(26.2,165),(26,152),(25.6,140),(24.2,124),(22.8,108),(23,95),(24.6,90),(27.5,94.5),(30.8,106),(34.2,118.5),(37,130),(40,140.5),(44.2,146.6),(49,146),(52,140.4),(51.6,130.5),(49.6,118.5),(47.2,106),(44.6,93.5),(43,81),(42.3,67),(40.6,51),(37.4,35),(33.4,20),(30,5),(28.6,-9),(29,-26),(31.2,-54),(35,-95),(39.6,-138)]
def curve(P, closed=False):                                           # a smooth line through the points
    s = []; n = len(P)
    for i in range(n - 1):
        a, b, c, d = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, n - 1)]; t = 1 / 6
        c1, c2 = (b[0] + (c[0] - a[0]) * t, b[1] + (c[1] - a[1]) * t), (c[0] - (d[0] - b[0]) * t, c[1] - (d[1] - b[1]) * t); s.append('C' + ' '.join(f'{v:.2f}' for p in (c1, c2, c) for v in q(p)))
    return ''.join(s)
M = lambda p: 'M' + ' '.join(f'{v:.2f}' for v in q(p))
body = UP + OUT + STUMP + IN + DOWN
o = [f'<path d="{M(body[0])}{curve(body)}Z" fill="{C}"/>']
rest = OUT + GONE + IN; o.append(f'<path d="{M(rest[0])}{curve(rest)}" fill="none" stroke="{R}" stroke-width="1.5" stroke-dasharray="4.6 3.4" stroke-linecap="round"/>')
line = lambda P, w=.5: o.append(f'<path d="{M(P[0])}{curve(P)}" fill="none" stroke="{K}" stroke-width="{w}" stroke-linecap="round"/>')
def finger(x, y, ang, r, joints, tip):                                # creases over the joints, then the nail; ang leans to the right
    a = math.radians(ang); at = lambda up, s: (x + math.sin(a) * up + math.cos(a) * s, y + math.cos(a) * up - math.sin(a) * s)
    for j, big in joints:
        for k, (dy, w) in enumerate(((-3.4, .42), (0, .60), (3.3, .46)) if big else ((-1.5, .44), (1.5, .52))): line([at(j + dy - .5, -r * w), at(j + dy + (.9 if k else .2), -r * w * .3), at(j + dy + (.7 if k else .3), r * w * .35), at(j + dy - .6, r * w)], .45)
    n = r * .55; b = tip - 13.4; e = tip - 1.7; v = lambda *p: ' '.join(f'{c:.2f}' for z in p for c in q(at(*z)))
    o.append(f'<path d="M{v((b + 3, -n))}C{v((b + .6, -n * .98), (b, -n * .6), (b, 0))}C{v((b, n * .6), (b + .6, n * .98), (b + 3, n))}C{v((b + 6, n * 1.06), (e - 5, n * 1.06), (e - 3.4, n))}C{v((e - .6, n * .9), (e, n * .5), (e, 0))}C{v((e, -n * .5), (e - .6, -n * .9), (e - 3.4, -n))}C{v((e - 5, -n * 1.06), (b + 6, -n * 1.06), (b + 3, -n))}Z" fill="none" stroke="{K}" stroke-width=".5" stroke-linejoin="round"/>')
finger(-8.4, 100, -.9, 9.6, ((43, 1), (70, 0)), 90.4)
finger(12.8, 98, 5, 9.0, ((41, 1), (60.5, 0)), 80.2)
finger(34.8, 92, 13.4, 7.9, ((26, 1), (37.5, 0)), 56.4)
finger(-52.6, 71, -23.6, 8.6, ((25, 1),), 58.2)
for x, y, w in ((-30.5, 93.5, 5.2), (-8.6, 97, 5.6), (12.8, 93, 5), (31.6, 82, 4.2)): line([(x - w, y - 1.7), (x - w * .4, y + .9), (x + w * .4, y + .9), (x + w, y - 1.7)], .45)      # knuckles
for P in (((-27, 82), (-23, 66), (-18, 50)), ((-8, 84), (-7, 66), (-5.2, 48)), ((11, 81), (9.6, 66), (7.4, 52))): line(P, .3)                                                    # sinews
open(f'{O}/n12-hand.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">{"".join(o)}</svg>')
