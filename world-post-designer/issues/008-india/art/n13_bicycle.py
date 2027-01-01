"""Page 13: a heavy Indian roadster with everything the reporter saw women carry on it. Drawn for this issue, side view, in proportion (28-inch wheels). Usage: python3 -P art/n13_bicycle.py <out>"""
import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
K, C, R0 = INK, CREAM, '#B5121B'; W, H = 324, 206
RH, FH, r = (88, 144), (258, 144), 52; BB = (159, 152)
def pol(c, q, a): return (c[0] + q * math.cos(math.radians(a)), c[1] + q * math.sin(math.radians(a)))
def arc(c, q, a, b, n=50): return [pol(c, q, a + (b - a) * i / n) for i in range(n + 1)]
def wheel(c, n=36):
    o = [circ(*c, r - 2.4, 'none', K, 5.2), circ(*c, r - 6.2, 'none', C, 2)]
    for i in range(n): a = i * 360 / n; o.append(line([pol(c, 3, a + (55 if i % 2 else -55)), pol(c, r - 6.6, a)], .42, C))
    return o + [circ(*c, 4.4, K, C, 1)]
def pot(x, y, k=1.):
    p = [(-4.6, -19), (-5, -15.5), (-10, -13), (-18, -5), (-20, 4), (-16, 14), (-8, 19.5), (0, 20.5)]; b = [(x + k * a, y + k * q) for a, q in p]; b = b + [(2 * x - a, q) for a, q in b[-2::-1]]
    return [shape(smooth(b, 8, False), C, K, 1.1), shape([(x - 8.6 * k, y - 22.5 * k), (x + 8.6 * k, y - 22.5 * k), (x + 6.4 * k, y - 18.4 * k), (x - 6.4 * k, y - 18.4 * k)], C, K, 1.1),
            curve([(x - 17.5 * k, y - 4 * k), (x, y - .5 * k), (x + 17.5 * k, y - 4 * k)], .9), curve([(x - 18.6 * k, y - .6 * k), (x, y + 3 * k), (x + 18.6 * k, y - .6 * k)], .9),
            curve([(x - 13 * k, y + 4 * k), (x - 11.5 * k, y + 10 * k), (x - 7 * k, y + 15 * k)], 1.2, mix(.72)), curve([(x - 16 * k, y + 3.4 * k), (x - 14.4 * k, y + 10 * k), (x - 11 * k, y + 14 * k)], .7, mix(.72))]
o = [line([(28, 198), (320, 198)], .9, C)]
o += pot(109, 119, .84)                                                                        # the third pot, on the far side
o += wheel(RH) + wheel(FH)
for c, a, b in ((RH, 186, 322), (FH, 196, 318)): o += [line(arc(c, r + 3.2, a, b), 3, K)]           # mudguards
o += [line([(RH[0], RH[1]), (46, 90)], 1.6), line([(RH[0], RH[1]), (70, 88)], 1.6), line([(RH[0], RH[1]), (125, 88)], 1.6), line([(34, 88), (128, 88)], 3.2)]   # carrier
SL, HT, HB = (126, 69), (215, 66), (222.5, 85)
o += [line([RH, SL], 3), line([RH, BB], 3), line([BB, (121.5, 58)], 4.4), line([SL, HT], 4.4), line([(220, 80), BB], 4.4), line([(213, 61), (223, 86.5)], 6), line(smooth([HB, (235, 117), (246, 138), FH], 12, False), 4)]
o += [line([(212.5, 60), (209, 49)], 3, C), line(smooth([(196, 45), (207, 47.5), (211, 48), (204, 51.5), (186, 54), (176, 54.5)], 10, False), 2.6, C), line([(189, 53.6), (174.5, 54.6)], 5, K)]                                                            # stem, bar, grip
o += [line([(191, 57.5), (206, 54), (213, 60)], 1, C)]                                                                                    # brake rods
o += [blob([(99, 50), (104, 46.5), (118, 48), (131, 49.5), (143, 48.8), (145, 51), (134, 54), (124, 55.5), (114, 60), (103, 60), (98.5, 56)], K), circ(105.5, 62, 2.6, 'none', K, 1.4), circ(113, 61.4, 2.6, 'none', K, 1.4)]                            # sprung saddle
case = smooth([(83, 137), (100, 136.5), (146, 136), (164, 134.5), (176, 142), (178.5, 153), (172, 166), (158, 170.5), (146, 168), (120, 158), (86, 151.5), (80, 145)], 8)
o += [shape(case, K, C, .9), circ(*BB, 9.5, 'none', C, .8), circ(*BB, 3.2, C)]
o += [line([BB, (168, 177)], 3, C), line([BB, (150, 127)], 3, C), line([(159.5, 178.6), (177, 178.6)], 5, K), line([(159.5, 178.6), (177, 178.6)], .8, C), line([(141.5, 125.4), (158.5, 125.4)], 5, K), line([(141.5, 125.4), (158.5, 125.4)], .8, C)]
# the child's place: a folded towel tied round the bar
o += [blob([(158, 64.5), (160, 60.5), (174, 60), (188, 60.5), (190.5, 64.5), (190, 72), (187, 76.5), (174, 77.5), (161, 76.5), (158.5, 72)], C, K, 1)] + [line([(x, 61), (x - .6, 76.8)], .7) for x in (164, 168.5, 179, 184)] + [line([(173.6, 59.5), (173.6, 78)], 1.6, R0), curve([(173.6, 77), (170, 83), (171.6, 88)], 1.4, C), curve([(173.6, 77), (178, 82), (178.6, 87)], 1.4, C)]
# the basket of produce on the carrier
fruit = [(50, 52, 9), (66, 47, 10), (83, 49, 9.4), (97, 55, 8), (58, 41, 8), (75, 36, 8.6)]
o += [blob([(88, 46), (96, 30), (110, 22), (104, 36), (98, 50)], C, K, .8), blob([(84, 44), (88, 24), (98, 10), (96, 28), (92, 46)], C, K, .8), blob([(50, 46), (38, 34), (32, 20), (44, 30), (56, 42)], C, K, .8)]
for x, y, q in fruit: o += [circ(x, y, q, K, C, .8), curve([(x - q * .55, y - q * .1), (x - q * .3, y - q * .5), (x + q * .1, y - q * .62)], .8, C)]
bk = [(37, 55), (109, 55), (101, 86), (45, 86)]; o += [shape(bk, C, K, 1.2)]
it = []
for j in range(5):
    y = 58.5 + j * 6.1; it += [line([(x, y + (1.3 if (i + j) % 2 else -1.3)) for i, x in enumerate(range(34, 114, 5))], 1.1)]
o += [clip('bk', bk, it), line([(34.5, 55), (111.5, 55)], 4.2, C), line([(34.5, 52.8), (111.5, 52.8)], .9), line([(34.5, 57.2), (111.5, 57.2)], .9), line([(44, 88), (38, 70), (42, 55)], 1.3, R0), line([(103, 88), (106, 70), (102, 55)], 1.3, R0)]
# two pots on the near side, on ropes over the carrier
for x in (56, 101): o += [line([(x - 6, 88), (x - 2.5, 103)], 1.4, C), line([(x + 6, 88), (x + 2.5, 103)], 1.4, C)] + pot(x, 126, 1.0)
# bell and two paper flags on the handlebar
o += [line([(199, 46), (203, 4)], 1.2, C), shape([(203, 4), (238, 11), (202, 23)], C), line([(209, 47), (217, 22)], 1.2, C), shape([(217, 22), (247, 32), (212.6, 37.5)], K), line([(207, 46), (207, 42)], 1.6, C), shape(arc((207, 42), 6.4, 180, 360, 24), C, K, .7), line([(199.6, 42.3), (214.4, 42.3)], 1.5, C)]
save('n13-bicycle', 292, H, ['<g transform="translate(-28 0)">' + ''.join(o) + '</g>'])
