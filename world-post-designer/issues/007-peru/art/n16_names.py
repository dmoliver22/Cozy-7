"""Page 16: two red lines under the two names in the cave. 312 x 118 mm, laid on images/n16-cave.jpg (1800 px across in the working copy this was measured on).
T. Bloch, ASI Annual Report 1903-04, p. 128: the first of the three large lines begins Su-ta-nu-ka, the last De-va-di-ne; the signs were counted off against his reading. python3 -P art/n16_names.py images"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
k = 312 / 1800; o = []
for a in ([(455, 356), (600, 344), (772, 303)], [(410, 672), (560, 636), (728, 612)]):
    p = [(x * k, y * k) for x, y in a]; o += [line(smooth(p, 10, False), 2.3, CREAM), line(smooth(p, 10, False), 1.5, RED)]
save('n16-names', 312, 118, o)
