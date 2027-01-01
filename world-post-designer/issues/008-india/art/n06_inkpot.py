"""Pages 6 and 7: a glass inkpot falls down page 6; its ink runs across the fold and fills the foot of page 7. Two sheets, 322 x 447 mm. Above the pool on page 7 lies an empty letter."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
from shapely.geometry import Polygon, box as sbox
from shapely import affinity
W, H = 322, 447
def P(pts): return Polygon(pts).buffer(0)
def rr(x0, y0, x1, y1, r): return sbox(x0 + r, y0 + r, x1 - r, y1 - r).buffer(r)
# the pot, upright, mouth up, centre of the body at 0,0
body = rr(-48, -38, 48, 40, 9); neck = sbox(-17, -58, 17, -30); lip = rr(-24, -66, 24, -56, 4)
glass = body.union(neck).union(P([(-36, -38), (-17, -47), (17, -47), (36, -38), (30, -25), (-30, -25)]))
cav = rr(-38, -27, 38, 27, 8).union(P([(-24, -27), (-9.5, -44), (9.5, -44), (24, -27), (20, -18), (-20, -18)])).union(sbox(-9.5, -65.9, 9.5, -34))
A, C = 218, (229, 92)
T = lambda g: affinity.translate(affinity.rotate(g, A, origin=(0, 0)), *C)
def draw(g, f, extra=''): 
    gs = [g] if g.geom_type == 'Polygon' else [q for q in g.geoms if q.geom_type == 'Polygon']
    return ''.join(f'<path d="{d(list(q.exterior.coords)[:-1])}" fill="{f}" {extra}/>' for q in gs if q.area > .2)
g = T(glass); c = T(cav); mouth = T(sbox(-9.5, -68, 9.5, -66)).centroid
ink = c.intersection(sbox(0, 84, 400, 400))
out = []
out.append(draw(g, mix(.80))); out.append(draw(T(P([(-48, -29), (-38, -27), (-38, 27), (-48, 33)])), mix(.68)))
out.append(draw(T(P([(-41, 40), (-38, 27), (38, 27), (41, 40)])), mix(.60))); out.append(draw(T(P([(48, -29), (38, -27), (38, 27), (48, 33)])), mix(.93)))
out.append(draw(c, mix(.90))); out.append(draw(ink, INK))
out.append(draw(T(P([(-31, -20), (-25, -20), (-25, 18), (-31, 18)])).difference(ink), mix(1))); out.append(draw(T(P([(-31, -20), (-25, -20), (-25, 18), (-31, 18)])).intersection(ink), mix(.30)))
out.append(draw(T(P([(-21, -20), (-18.6, -20), (-18.6, 18), (-21, 18)])).intersection(ink), mix(.22))); out.append(draw(T(P([(28, 0), (32, 0), (32, 20), (28, 20)])).intersection(ink), mix(.30)))
out.append(draw(T(rr(-19.5, -56.6, 19.5, -48.6, 2)), RED))
mx, my = mouth.x, mouth.y; print('mouth', round(mx, 1), round(my, 1))
# the ink as it falls: left edge down, the pool, right edge up
q0, q1 = [T(sbox(a, -62.6, a + .01, -62.59)).centroid.coords[0] for a in (-9.5, 9.5)]; c0, c1 = sorted((q0, q1))
L = [c0, (mx - 10.4, my + 12), (mx - 10.5, my + 36), (mx - 7.5, my + 80), (mx - 6.4, my + 140), (mx - 7, my + 200), (mx - 9, 398), (mx - 16, 416), (mx - 38, 424.5), (mx - 82, 427), (mx - 122, 430), (mx - 134, 434), (mx - 137, 439), (mx - 131, 444), (mx - 116, 447)]
R = [(W, 420), (mx + 78, 419), (mx + 40, 417), (mx + 18, 409), (mx + 8.5, 392), (mx + 6, 350), (mx + 6.6, 290), (mx + 6.8, my + 84), (mx + 8.4, my + 38), (mx + 9.6, my + 16), c1]
out.append(shape(smooth(L, 12, False) + [(W, 447)] + smooth(R, 12, False), INK))
out.append(draw(T(lip), mix(.74))); out.append(draw(T(rr(-24, -66, 24, -62.6, 1.6)), mix(.93))); out.append(draw(T(sbox(-9.5, -66.6, 9.5, -55)), INK))
for x, y, r in ((mx - 24, my + 30, 3.1), (mx + 22, my + 52, 2.1), (mx + 23, my + 118, 1.7), (mx + 17, 372, 2.4), (mx + 41, 396, 1.9)): out.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r}" ry="{r * 1.35:.1f}" fill="{INK}"/>')
# the stopper, tumbling
S = lambda q: affinity.translate(affinity.rotate(q, 28, origin=(0, 0)), 287, 205)
out += [draw(S(P([(-8, 9), (8, 9), (6.4, 25), (-6.4, 25)])), mix(.80)), draw(S(P([(-8, 9), (-3.4, 9), (-2.6, 25), (-6.4, 25)])), mix(.95)), draw(S(rr(-10.5, 6, 10.5, 10.4, 1.8)), mix(.62)), draw(S(P([(0, 0), (0, .1), (.1, 0)]).buffer(14).difference(sbox(-30, 8, 30, 30))), mix(.74)), draw(S(P([(0, 0), (0, .1), (.1, 0)]).buffer(14).difference(sbox(-30, 8, 30, 30)).difference(affinity.translate(P([(0, 0), (0, .1), (.1, 0)]).buffer(14), -4.5, -3))), mix(.58))]
q = S(sbox(-7.4, -7.4, -7.2, -7.2)).centroid; out.append(f'<ellipse cx="{q.x:.1f}" cy="{q.y:.1f}" rx="2.6" ry="4.4" fill="{mix(1)}" transform="rotate(64 {q.x:.1f} {q.y:.1f})"/>')
save('n06-inkpot', W, H, out)
# page 7
o = []
top = [(0, 420), (6, 419), (11, 413), (13.5, 398), (13, 360), (12, 300), (12.5, 236), (16, 196), (32, 178), (62, 173), (96, 175), (130, 171), (166, 174), (206, 172), (246, 176), (284, 174), (308, 181), (319, 198), (322, 236)]
o.append(shape(smooth(top, 12, False) + [(322, 447), (0, 447)], INK))
for x, y, r in ((40, 163, 3), (47, 155.5, 1.5), (140, 160, 2.2), (199, 159, 3.2), (206, 151, 1.5), (6, 396, 2.2), (5, 382, 1.3)): o.append(circ(x, y, r, INK))
# the empty letter
LT = lambda q: affinity.translate(affinity.rotate(q, 5, origin=(0, 0)), 268, 74)
o.append(draw(affinity.translate(LT(sbox(-43, -58, 43, 58)), 1.8, 2.2), mix(.72))); 
for k, (a, b) in enumerate(((-58, -19.5), (-19.5, 19.5), (19.5, 58))): o.append(draw(LT(sbox(-43, a, 43, b)), mix((.985, .945, .97)[k])))
for a in (-19.5, 19.5): o.append(line([LT(sbox(x - .01, a, x + .01, a + .01)).centroid.coords[0] for x in (-43, 43)], .35, mix(.66)))
o.append(line([LT(sbox(-.01, y, .01, y + .01)).centroid.coords[0] for y in (-58, 58)], .22, mix(.80)))
save('n07-pool', W, H, o)
