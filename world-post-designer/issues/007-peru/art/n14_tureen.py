"""Page 14: the tureen that the five animals fall into. Ours; no picture of the friars' tureen is known. 118 x 72 mm. python3 -P art/n14_tureen.py images"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
W, H = 118, 72; o = []
half = smooth([(59, 9), (100, 9), (107, 20), (108, 33), (101, 47), (86, 57), (70, 60.5), (59, 60.5)], 10, False)
body = half + [(118 - x, y) for x, y in reversed(half)]
for s in (1, -1):      # handles
    X = lambda x: 59 + s * (x - 59); o.append(curve([(X(104), 21), (X(112), 17.5), (X(115), 24), (X(112.5), 31), (X(105), 33)], 4))
o += [shape([(38, 58), (80, 58), (84, 68), (34, 68)], INK), shape(body, RED)]
inn = [line([(5, 20.5), (113, 20.5)], 1, CREAM), line([(5, 35.5), (113, 35.5)], 1, CREAM)]
for i in (-9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 5, 6, 7, 8, 9):      # one is missing: a bead lies there; a row of bread cut like dice runs round it
    x = 59 + i * 6.2; inn.append(shape([(x - 2.4, 25.6), (x + 2.4, 25.6), (x + 2.4, 30.4), (x - 2.4, 30.4)], CREAM))
o.append(clip('tb', body, inn))
o += [shape([(13, 2), (105, 2), (105, 10.4), (13, 10.4)], INK), shape([(27, 67), (91, 67), (91, 71), (27, 71)], INK)]
save('n14-tureen', W, H, o)
