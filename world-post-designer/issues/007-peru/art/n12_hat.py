"""Page 12: a priest's hat and cloak, and nobody to be seen in them. 312 x 391 mm, on red; the words are printed on the cloak. Ours; no source describes the hat. python3 -P art/n12_hat.py images"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
W, H = 312, 391; cx = 156; o = []; GREY = mix(.24)
cl = [(0, 96), (30, 92), (52, 98), (92, 110), (118, 126), (132, 150), (139, 200), (145, 270), (150, 340), (153, 395)]
R_ = smooth([(cx + x, y) for x, y in cl], 10, False); o.append(shape(R_ + [(cx - 153, 395)] + mir(R_, cx)[::-1], INK))
# the shadow where a face would be, and two eyes that look aside
o.append(blob([(cx - 30, 62), (cx + 30, 62), (cx + 29, 84), (cx + 20, 104), (cx, 112), (cx - 20, 104), (cx - 29, 84)], INK))
for s in (-1, 1): o += [blob([(cx + s * 13 - 8, 79), (cx + s * 13, 75.2), (cx + s * 13 + 8, 79), (cx + s * 13, 82)], CREAM, k=8), circ(cx + s * 13 + 4.1, 78.6, 2.9, INK)]
# the collar of the cloak, turned up
for s in (-1, 1): o.append(shape([(cx + s * x, y) for x, y in smooth([(2, 122), (14, 108), (34, 84), (43, 80), (50, 97), (44, 112), (26, 126), (8, 135.6)], 8)], INK, GREY, .9))
# the hat: a low round crown and a very wide brim
o.append(shape(smooth([(cx - 37, 52), (cx - 38, 30), (cx - 30, 13), (cx, 7), (cx + 30, 13), (cx + 38, 30), (cx + 37, 52)], 12), INK)); o.append(blob([(cx - 112, 47), (cx - 80, 41), (cx - 36, 45), (cx, 47), (cx + 36, 45), (cx + 80, 41), (cx + 112, 47), (cx + 92, 59), (cx + 46, 68), (cx, 71), (cx - 46, 68), (cx - 92, 59)], INK, GREY, .9))
o.append(curve([(cx - 38, 43), (cx, 47), (cx + 38, 43)], 3.2, GREY))
# two long folds
for s in (-1, 1): o.append(curve([(cx + s * 128, 150), (cx + s * 133, 220), (cx + s * 139, 300), (cx + s * 143, 391)], .8, GREY))
save('n12-hat', W, H, o)
