"""One projection for the board: conformal cone, 644 x 447 mm, both pages."""
import math, os
HERE = os.path.dirname(os.path.abspath(__file__)); W, H = 644.0, 447.0; S, X0, Y0, LO0, LA0 = .262, 372.0, 205.0, 137.0, 38.3; r_ = math.radians
n = (math.sin(r_(31)) + math.sin(r_(45))) / 2; C = math.cos(r_(31)) ** 2 + 2 * n * math.sin(r_(31)); rho = lambda la: 6371 / n * math.sqrt(C - 2 * n * math.sin(r_(la))); R0 = rho(LA0)
def pr(la, lo): t = n * r_(lo - LO0); p = rho(la); return X0 + p * math.sin(t) * S, Y0 - (R0 - p * math.cos(t)) * S
