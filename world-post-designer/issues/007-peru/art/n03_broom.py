"""Page 3: a broom that stands between the stories and may be listening. 26 x 232 mm. Ours. python3 -P art/n03_broom.py images"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
W, H = 26, 232; R = random.Random(3); o = []; cx = 13
o += [shape([(cx - 1.5, 3), (cx + 1.5, 3), (cx + 1.9, 168), (cx - 1.9, 168)], INK), circ(cx, 3, 1.5, INK), circ(cx, 7.5, .7, WHITE)]
o.append(blob([(cx - 3, 163), (cx + 3, 163), (cx + 5.2, 172), (cx + 9.5, 188), (cx + 12, 212), (cx + 12.4, 228), (cx, 230.5), (cx - 12.4, 228), (cx - 12, 212), (cx - 9.5, 188), (cx - 5.2, 172)], RED))
for i in range(15):
    t = (i - 7) / 7.5; x0 = cx + t * 7.5; x1 = cx + t * 12.2; o.append(line([(x0, 190 + abs(t) * 3), ((x0 + x1) / 2 + R.uniform(-.2, .2), 210), (x1, 231)], .55, INK if i % 2 else WHITE))
for y, h in ((172.5, 5.4), (180.5, 7.8)): o.append(line(smooth([(cx - h, y), (cx, y + 1.3), (cx + h, y)], 8, False), 1.5, INK))
save('n03-broom', W, H, o)
