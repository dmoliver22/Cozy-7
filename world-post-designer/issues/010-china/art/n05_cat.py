"""Page 5. The contract with the cat, set again large in the almanac's own way: the words run round the cat against the clock, from the inside out.
The cat is the one in the almanac (Xinkan yinyang baojian keze tongshu, Yuan dynasty), traced from the woodcut and cleaned of dust; nothing is drawn in.
n05_cat.py <the woodcut.jpg> <out.svg> <east.svg> <west.svg>"""
import sys, math
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, label
from skimage import measure
from brush import glyph, put, column
from latin import word
INK, RED = '#141211', '#B5121B'; W, H = 312.0, 300.0; CX, CY = 156.0, 150.0; o = []; a = o.append
# ---- the cat
im = Image.open(sys.argv[1]).convert('L').crop((108, 192, 246, 306)); z = 12; b = np.asarray(im.resize((im.width * z, im.height * z), Image.BICUBIC)).astype(np.float32); f = 140 - gf(b, 5.0)
lb, n = label(f > 0); size = np.bincount(lb.ravel()); bad = size < 1500; bad[0] = False
for k in set(np.unique(lb[:, :3 * z])) | set(np.unique(lb[-3 * z:])): bad[k] = k != 0
f = np.where(bad[lb], -1., f); s = 126 / (im.width * z); ox, oy = CX - 65.5, CY - 53; P = []
for c in measure.find_contours(np.pad(f, 1, constant_values=-1), 0):
    if len(c) < 40: continue
    c = measure.approximate_polygon(c, .5); P.append('M' + 'L'.join(f'{ox+(p[1]-1)*s:.2f},{oy+(p[0]-1)*s:.2f}' for p in c) + 'Z')
a(f'<path d="{"".join(P)}" fill="{INK}" fill-rule="evenodd"/>')
# ---- the words: eighteen lines of seven and the last line, as Li Renyuan prints them (his 補 is 捕 in the text printed by The Paper, and only 捕, to catch, makes sense). The rings stand for the blanks to be filled in
T = ('一隻貓兒是黑斑', '本在西方諸佛前', '三藏帶歸家長養', '護持經卷在民間', '行契○○是某甲', '賣與鄰居某人看', '三面斷價錢○○', '○○隨契已交還', '買主願如石崇富', '壽如彭祖福高遷', '倉禾自此巡無怠', '鼠賊從茲捕不閒', '不害頭牲並六畜', '不得偷盜食諸般', '日夜在家看守物', '莫走東畔與西邊', '如有故違走外去', '堂前引過受笞鞭', '某年某月某日行契人某'); S = ''.join(T)
r0, r1 = 76.0, 142.0; turns = 3.0; g = (r1 - r0) / (turns * 2 * math.pi)                          # it starts at nine o'clock and runs down
ang = np.linspace(0, turns * 2 * math.pi, 20001); r = r0 + g * ang; L = np.r_[0, np.cumsum(np.hypot(np.diff(r * np.cos(ang)), np.diff(r * np.sin(ang))))]; gaps = np.array([.42 if i and i % 7 == 0 and i <= 126 else 0 for i in range(len(S))]); u = np.cumsum(1 + gaps); step = (L[-1] - 4) / u[-1]; Q = (u - .5) * step
for i, ch in enumerate(S):
    A = float(np.interp(Q[i], L, ang)); rr = r0 + g * A; x, y = CX + rr * math.cos(math.pi - A), CY + rr * math.sin(math.pi - A)                                         # screen y runs down: from the left, down, right, up
    sz = step * (.98 + .16 * i / len(S)); rot = -math.degrees(A)
    if ch == '○': a(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{sz*.27:.2f}" fill="none" stroke="{INK}" stroke-width=".7"/>'); continue
    line = i // 7; mark = {0: '1', 11: '2', 13: '3'}.get(line) if i < 126 else None                     # three lines in red, for the reader to find: one cat; catch the rats; steal no food
    a(f'<g transform="translate({x:.2f} {y:.2f}) rotate({rot:.2f})">{put(ch, -sz/2, -sz/2, sz, RED if mark else INK)}</g>')
    if mark and i % 7 == 0: rn, tn = (rr - 9.2 - .012 * i, A - .02) if i else (rr, A - .15); a(f'<g transform="translate({CX + rn * math.cos(math.pi - tn):.2f} {CY + rn * math.sin(math.pi - tn):.2f})"><circle r="3.9" fill="{RED}"/>{word(mark, 0, 2.05, 6.2, "#fff")}</g>')
print(len(S), 'characters', round(step, 2), 'mm apart; last radius', round(float(rr), 1))
# ---- the title in the corners, as in a later printing
for ch, x, y in (('貓', 283, 3), ('兒', 283, 272), ('契', 4, 3), ('式', 4, 272)): a(put(ch, x, y, 25, RED))
open(sys.argv[2], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:g}mm" height="{H:g}mm" viewBox="0 0 {W:g} {H:g}">' + ''.join(o) + '</svg>')
# ---- the two witnesses, one for each side of the page
for name, t in ((sys.argv[3], '東王公證見南不去'), (sys.argv[4], '西王母證知北不遊')): open(name, 'w').write('<svg xmlns="http://www.w3.org/2000/svg" width="12mm" height="98mm" viewBox="0 0 12 98">' + column(t, .3, .2, 11.4, RED, step=1.07) + '</svg>')
