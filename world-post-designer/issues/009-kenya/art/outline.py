"""Two small helpers for the drawings: a closed smooth outline as many points, and which points lie inside a polygon."""
import numpy as np
def dense(P, m=14):
    P = np.asarray(P, float); p0, p1, p2, p3 = np.roll(P, 1, 0), P, np.roll(P, -1, 0), np.roll(P, -2, 0); t = np.linspace(0, 1, m, endpoint=False)[None, :, None]
    q = .5 * (2 * p1[:, None] + (p2 - p0)[:, None] * t + (2 * p0 - 5 * p1 + 4 * p2 - p3)[:, None] * t ** 2 + (3 * p1 - p0 - 3 * p2 + p3)[:, None] * t ** 3); return q.reshape(-1, 2)
def inside_poly(q, V):
    q = np.atleast_2d(q); U = np.roll(V, -1, 0); x, y = q[:, :1], q[:, 1:]; h = ((V[:, 1] > y) != (U[:, 1] > y)) & (x < (U[:, 0] - V[:, 0]) * (y - V[:, 1]) / (U[:, 1] - V[:, 1] + 1e-12) + V[:, 0]); return h.sum(1) % 2 == 1
