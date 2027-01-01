"""One bead of the rosary, the same as on the map, to be lost on ten pages. 4 x 4 mm. python3 -P art/n15_bead.py images"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
save('n-bead', 4, 4, [circ(2, 2, 2, CREAM), circ(2, 2, 1.45, CREAM, INK, .7)])      # the cream edge shows the ring on black as well
