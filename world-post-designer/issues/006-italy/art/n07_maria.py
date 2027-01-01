"""Maria of Pozzuoli, alone on the hill, seen from behind and a little from the side, walking, in helmet and long coat, with a spear. Nobody drew her; this figure is ours. She is the only light thing among dark helmets.
maria(K, h): an RGB picture and its mask, h mm high, for n07_stone.py. Alone: python3 -P art/n07_maria.py out.png"""
import sys, math, numpy as np
from PIL import Image, ImageDraw
hexa = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float); INK, CREAM, RED, WHITE = map(hexa, ('#141211', '#faf4e6', '#B5121B', '#ffffff')); mix = lambda k: tuple(int(v) for v in np.round(INK + (CREAM - INK) * k))
def curve(pts, k=14, closed=True):
    P = np.array(pts, float); n = len(P); out = []
    for i in range(n if closed else n - 1):
        a, b, c, d = (P[i - 1] if closed or i else P[0]), P[i], P[(i + 1) % n], (P[(i + 2) % n] if closed or i + 2 < n else P[-1])
        for t in np.linspace(0, 1, k, endpoint=False): out.append(tuple(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)))
    return out if closed else out + [tuple(P[-1])]
def maria(K, h):
    """Drawn in units of a figure 100 high, feet at (40, 104), spear to -6."""
    SS = 3; u = h / 100 * K * SS; W, H = int(80 * u), int(116 * u); im = Image.new('RGB', (W, H), tuple(int(v) for v in RED)); al = Image.new('L', (W, H), 0); d, a = ImageDraw.Draw(im), ImageDraw.Draw(al)
    P = lambda pts: [((x + 0) * u, (y + 8) * u) for x, y in pts]
    def poly(pts, f, edge=None, w=.5): a.polygon(P(pts), fill=255); d.polygon(P(pts), fill=f); edge and d.line(P(list(pts) + [pts[0]]), fill=edge, width=max(1, int(w * u)), joint='curve')
    def fold(pts, w, f):                                                         # a fold that swells and dies away
        q = curve(pts, 16, False); n = len(q); up, dn = [], []
        for i in range(n):
            g, e = q[max(0, i - 1)], q[min(n - 1, i + 1)]; dx, dy = e[0] - g[0], e[1] - g[1]; L = math.hypot(dx, dy) or 1; ww = w * math.sin(math.pi * (i + .6) / (n + .2)) ** .7 / 2; up.append((q[i][0] - dy / L * ww, q[i][1] + dx / L * ww)); dn.append((q[i][0] + dy / L * ww, q[i][1] - dx / L * ww))
        d.polygon(P(up + dn[::-1]), fill=f)
    ink = tuple(int(v) for v in INK); red = tuple(int(v) for v in RED)
    # far leg and near leg, in boots, mid-stride
    poly(curve([(47, 78), (52, 84), (55.5, 92), (58, 98), (64.5, 101.5), (63.5, 104), (55, 104), (51.5, 99), (47.5, 92), (42, 84)]), mix(.30), ink)
    poly(curve([(29, 78), (28.5, 86), (26.0, 93), (21.0, 98.0), (16.5, 99.5), (17.5, 103), (24.5, 104), (31, 99.5), (35.5, 91), (37.5, 80)]), mix(.42), ink)
    # the spear, upright in the far hand
    poly([(60.1, 2), (61.5, 2), (62.3, 103), (60.7, 103)], mix(.62), ink, .35); poly(curve([(60.8, -7), (63.3, 0), (62.0, 6.5), (59.7, 6.5), (58.3, 0)], 8), mix(.97), ink, .45); d.line(P([(60.8, -5), (60.9, 6)]), fill=mix(.5), width=max(1, int(.35 * u)))
    # the scabbard, behind the coat
    poly([(20.4, 53), (11.2, 81), (11.0, 85.2), (13.8, 82.2), (24.4, 55)], mix(.16), mix(.80), .45)
    # the coat: shoulders, waist, and a skirt that swings with the step
    coat = curve([(31, 26), (25, 29), (21.5, 35), (23.0, 43), (26.0, 50), (23.5, 60), (19.5, 72), (16.5, 83), (24, 86.5), (34, 85.5), (44, 88), (54, 85.0), (55.5, 82), (51.5, 70), (47.5, 59), (46.2, 50), (49.0, 42), (50.5, 34), (47, 28.5), (41.5, 26)]); poly(coat, mix(.97), ink, .6)
    for q, w, t in (([(30, 52), (27, 66), (22.5, 84)], 1.9, .70), ([(34, 52), (32.5, 68), (30.5, 85)], 2.5, .58), ([(38.5, 52), (39.5, 68), (38.5, 86)], 1.8, .74), ([(42.5, 52), (45.5, 67), (48.5, 86.5)], 2.6, .55), ([(36, 29), (36.6, 39), (35.5, 48)], 1.4, .68), ([(27.5, 33), (30.0, 41), (31.5, 48)], 1.6, .72), ([(45.5, 32), (43.5, 40), (41.5, 48)], 1.7, .62)): fold(q, w, mix(t))
    # the far arm goes to the spear; the near arm hangs, the hand on the hilt
    poly(curve([(46.0, 30), (51, 31.5), (55.5, 38), (60.5, 44.5), (62.6, 46.5), (61.8, 50), (58.0, 50.2), (52.0, 46.5), (47.5, 41)]), mix(.86), ink, .55); fold([(49, 34), (53.5, 40), (58, 46)], 1.3, mix(.60))
    poly(curve([(59.2, 44.8), (63.6, 45.2), (64.2, 48.6), (61.6, 50.6), (58.8, 49.8)], 8), mix(.30), ink, .4)
    poly(curve([(25.5, 29.5), (20.5, 33), (17.0, 41), (16.5, 48.5), (20.0, 53.5), (23.5, 55.5), (25.2, 53), (22.8, 48.5), (23.6, 42.5), (28.0, 36)]), mix(.92), ink, .55); fold([(22.5, 34), (19.4, 42), (20.4, 50)], 1.4, mix(.66))
    poly(curve([(20.5, 52), (24.6, 51.8), (26.4, 54.6), (24.0, 57.2), (20.6, 56.0)], 8), mix(.30), ink, .4); poly([(16.5, 50.8), (29.2, 56.4), (28.6, 57.7), (15.9, 52.1)], mix(.72), ink, .35); poly(curve([(24.6, 47.6), (26.4, 48.2), (25.6, 52), (23.4, 51.4)], 6), mix(.72), ink, .35)
    # the belt, red
    poly(curve([(25.3, 48.6), (36, 51.2), (47.0, 48.4), (47.2, 51.2), (36, 54.2), (25.0, 51.4)], 8), red, ink, .45)
    P0 = P; P = lambda pts: P0([(36.6 + (x - 36.6) * .80, 31.5 + (y - 31.5) * .80) for x, y in pts])   # the head, smaller than the coat would have it
    # the curtain of mail from helmet to shoulders, then the pointed helmet
    mail = curve([(28.2, 17), (26.3, 25), (23.8, 30.5), (30, 33.6), (37, 34.6), (44.5, 33.4), (49.0, 30.0), (46.2, 24), (45.0, 17)]); poly(mail, mix(.50), ink, .55)
    for r in range(7):
        y = 20 + r * 2.1; x0, x1 = 28.0 - .55 * r, 45.2 + .45 * r
        for i in range(int((x1 - x0) / 1.7)): x = x0 + .9 + 1.7 * (i + .5 * (r % 2)); y_ = y + 1.3 * math.sin(math.pi * (x - x0) / (x1 - x0)); q_ = P([(x - .8, y_ - .7), (x + .8, y_ + .9)]); (r < 6) and d.arc([q_[0], q_[1]], 20, 160, fill=mix(.16), width=max(1, int(.3 * u)))
    helm = curve([(27.2, 19.5), (27.2, 11.5), (30.0, 5.0), (35.2, -1.4), (38.0, -3.6), (40.6, -.8), (44.4, 5.6), (46.4, 12), (46.2, 19.5), (37, 22.2)]); poly(helm, mix(.90), ink, .6); fold([(38.0, -3.0), (36.4, 8), (36.8, 20.5)], 1.0, mix(.52)); fold([(42.6, 4.0), (44.3, 11), (43.6, 19.5)], 2.6, mix(.60)); fold([(31.0, 5.8), (29.3, 11.5), (29.5, 18)], 1.2, (255, 255, 255))
    d.line(P(curve([(27.3, 17.4), (36.8, 20.1), (46.3, 17.4)], 12, False)), fill=ink, width=max(1, int(.5 * u)))
    for i in range(7): x = 29.0 + 2.6 * i; y = 18.0 + 1.9 * math.sin(math.pi * (i + .5) / 7); q_ = P([(x - .42, y - .42), (x + .42, y + .42)]); d.ellipse([q_[0], q_[1]], fill=ink)
    sz = (W // SS, H // SS); return np.asarray(im.resize(sz, Image.LANCZOS), float), np.asarray(al.resize(sz, Image.LANCZOS), float) / 255
if __name__ == '__main__':
    p, m = maria(12, 90); img = p * m[..., None] + RED * (1 - m[..., None]); Image.fromarray(img.round().astype('uint8')).save(sys.argv[1])
