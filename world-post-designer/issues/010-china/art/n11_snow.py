"""Page 11. The burial hill at night, in snow: two people with a torch have found the coffin; their tracks come up the page. 312 x 447 mm. No likeness of anybody.
And the two bracelets: jade is green and the paper has no green, so they are drawn in ink. n11_snow.py <hill.svg> <bracelets.svg>"""
import sys, math
import numpy as np
rng = np.random.default_rng(1907); INK, RED, CREAM = '#141211', '#B5121B', '#faf4e6'; W, H = 312.0, 447.0; o = []; a = o.append
pt = lambda P: 'L'.join(f'{x:.2f},{y:.2f}' for x, y in P)
def smooth(P, n=24, closed=False):                                              # a Catmull-Rom line through the points
    P = np.array(P, float); Q = np.vstack([P[-1:], P, P[:2]]) if closed else np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); out = []
    for i in range(1, len(Q) - 2):
        p0, p1, p2, p3 = Q[i - 1:i + 3]; t = np.linspace(0, 1, n, endpoint=False)[:, None]
        out.append(.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t ** 2 + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
    return np.vstack(out + ([] if closed else [P[-1:]]))
ridge = smooth([(-4, 156), (30, 149), (66, 153), (104, 165), (150, 170), (196, 164), (240, 166), (280, 160), (318, 150)]); RX, RY = ridge.T; ry = lambda x: float(np.interp(x, RX, RY))
a(f'<path d="M0,0H{W}V{ridge[-1][1]:.2f}L{pt(ridge[::-1])}L0,0Z" fill="{INK}"/>')
# the light of the torch: rays cut out of the night, as in a woodcut; short above the flame, long towards the ground
CX, CY = 218.0, 116.0; NR = 150; th = np.linspace(0, 2 * np.pi, NR + 1)[:-1]; down = (1 + np.sin(th)) / 2; core = 17 + 52 * down ** .9; tipr = core + rng.uniform(3, 9, NR) + (rng.uniform(size=NR) < .34) * rng.uniform(6, 26, NR) * (.3 + .7 * np.clip(down * 1.6, 0, 1)); V = []
for k in range(NR):
    a0, a1 = th[k], th[k] + np.pi / NR; V.append((CX + core[k] * np.cos(a0), CY + core[k] * np.sin(a0))); V.append((CX + tipr[k] * np.cos(a1), CY + tipr[k] * np.sin(a1)))
a(f'<clipPath id="sky"><path d="M0,0H{W}V{ridge[-1][1]:.2f}L{pt(ridge[::-1])}Z"/></clipPath><path d="M{pt(V)}Z" fill="{CREAM}" clip-path="url(#sky)"/>')
lit = lambda x, y: np.hypot(x - CX, y - CY) < np.interp(np.arctan2(y - CY, x - CX) % (2 * np.pi), np.r_[th, 2 * np.pi], np.r_[tipr, tipr[0]]) + 1.5
# the snow that is falling
F = []; tries = 0
while len(F) < 620 and tries < 60000:
    tries += 1; x, y = rng.uniform(1, W - 1), rng.uniform(1, 172); s = rng.choice([.32, .46, .66, .95, 1.35], p=[.34, .30, .20, .11, .05])
    if y > ry(x) - 2 or lit(x, y) or np.hypot(x - CX, y - CY) < 18 + 52 * (1 + (y - CY) / (np.hypot(x - CX, y - CY) + .01)) / 2 + 12 or any((x - u) ** 2 + (y - v) ** 2 < (s + t + 1.6) ** 2 for u, v, t in F): continue
    if y < 72 and 3 < x < 306 or y < 104 and rng.uniform() > (y - 66) / 38: continue                                         # not through the headline
    F.append((x, y, s))
a(f'<g fill="{CREAM}">' + ''.join(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{s:.2f}" ry="{s*1.12:.2f}"/>' for x, y, s in F) + '</g>')
# the graves of strangers: small mounds with snow on them, and a board at the foot
def mound(x, y, s, board=True):
    w = 15 * s; h = 7.4 * s; top = smooth([(x - w, y), (x - w * .72, y - h * .62), (x - w * .1, y - h), (x + w * .62, y - h * .70), (x + w, y)]); a(f'<path d="M{pt(top)}" fill="none" stroke="{INK}" stroke-width="{.42*s+.12:.2f}" stroke-linecap="round"/>')
    for k in range(9):                                                         # the side away from the light
        u = x - w * (.96 - .085 * k); y1 = float(np.interp(u, top[:, 0], top[:, 1])); L = h * (.62 - .045 * k) * rng.uniform(.8, 1.1); ww = .55 * s * (1 - .085 * k)
        if CX > x: a(f'<path d="M{u-ww/2:.2f},{y1+.4:.2f}L{u+ww/2:.2f},{y1+.4:.2f}L{u-.5*s:.2f},{min(y1+L, y+.6):.2f}Z" fill="{INK}"/>')
        else: a(f'<path d="M{2*x-u-ww/2:.2f},{float(np.interp(2*x-u, top[:,0], top[:,1]))+.4:.2f}l{ww:.2f},0l{-.0*s:.2f},{min(L, y+.6-y1):.2f}Z" fill="{INK}"/>')
    if board: a(f'<path d="M{x-1.5*s:.2f},{y+2.2*s:.2f}v{-6.2*s:.2f}q{1.5*s:.2f},{-1.7*s:.2f} {3*s:.2f},0v{6.2*s:.2f}Z" fill="{INK}"/>')
for x, y, s in ((24, 163, .62), (58, 166, .66), (92, 175, .72), (128, 181, .78), (296, 168, .70), (150, 192, .95), (38, 180, .84), (74, 188, .92)): mound(x, y, s)
# the coffin, half out of the snow, with the earth thrown up beside it
gx, gy = 231, 192
pit = smooth([(gx - 27, gy + 3), (gx - 20, gy - 4), (gx - 4, gy - 6), (gx + 16, gy - 5), (gx + 27, gy + 1), (gx + 24, gy + 9), (gx + 6, gy + 12), (gx - 18, gy + 10)], closed=True); a(f'<path d="M{pt(pit)}Z" fill="{INK}"/>')
poly = lambda q, f, w=.8: a('<path d="M' + 'L'.join(f'{gx+u:.2f},{gy+v:.2f}' for u, v in q) + f'Z" fill="{f}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>')
poly([(-13, 8.4), (-12.4, -2.4), (22, -7.4), (21.4, 2.4)], CREAM)                              # the long side, two planks
a(f'<path d="M{gx-12.7},{gy+3.2}L{gx+21.7},{gy-2.2}" stroke="{INK}" stroke-width=".5"/>')
poly([(-24, 4.6), (-24.4, -6.6), (-12.4, -2.4), (-13, 8.4)], CREAM); poly([(-21.6, 2.8), (-21.9, -3.6), (-15, -1.2), (-15.4, 5.2)], INK, .1)   # the head end, with its panel
lid = [(-27, -7.6), (-12, -2.6), (25, -8.0), (24.6, -10.6), (9.6, -15.6), (-26.6, -10.4)]; poly(lid, CREAM, .9)                                  # the lid, thick, and wider than the box
poly([(-27, -7.6), (-12, -2.6), (25, -8.0), (24.6, -10.6), (-11.8, -5.4), (-26.6, -10.4)], INK, .5); a(f'<path d="M{gx-20.4},{gy-8.3}L{gx+16.4},{gy-13.3}" stroke="{INK}" stroke-width=".45"/>')
for u in (-4, 6, 16): a(f'<circle cx="{gx+u}" cy="{gy-6.7-.138*(u+12)+1.0:.2f}" r=".55" fill="{CREAM}"/>')
for _ in range(46):
    x = gx + 31 + rng.normal(0, 6); y = gy + 7 + rng.normal(0, 2.4); s = rng.uniform(.5, 1.7); a(f'<path d="M{x-s:.2f},{y:.2f}L{x-s*.2:.2f},{y-s*.9:.2f}L{x+s:.2f},{y-s*.1:.2f}L{x+s*.3:.2f},{y+s*.6:.2f}Z" fill="{INK}"/>')
# the two people, black against the light. She holds the torch; he has the spade. Units: 1 = 1 mm, the ground at 0
def fig(x, y, s, f, body): a(f'<g transform="translate({x} {y}) scale({s*f} {s})">{body}</g>')
P = lambda pts, closed=True: f'<path d="M{pt(smooth(pts, 14, closed))}{"Z" if closed else ""}"'
she = (f'<path d="M-3.2,-34.6C-6.8,-33.4 -8.6,-30 -9.0,-24C-9.6,-16 -10.8,-7 -12,0C-7,1.4 6,1.4 10.6,0C9.4,-8 8,-16 7.0,-23.6C6.6,-28 6.2,-31.6 4.6,-33.6L3.0,-35.2Z" fill="{INK}"/>'      # a long padded gown
       f'<path d="M-3.6,-34.2C-8,-33 -10.8,-28.6 -12.2,-23.4C-12.8,-21 -12.2,-19.2 -10.4,-18.8L-5.6,-19.6L-6.0,-22.4L-8.0,-22.6L-4.6,-28.4Z" fill="{INK}"/>'                                       # the arm that hangs in its wide sleeve
       f'<path d="M3.4,-34.4C7.0,-35.6 10.4,-39.4 13.0,-44.4L18.4,-41.6C16.4,-35.6 12.4,-30.2 7.0,-27.4Z" fill="{INK}"/><path d="M13.6,-43.6L16.2,-47.6L18.6,-46.6L17.6,-42Z" fill="{INK}"/>'   # the arm that lifts the torch
       f'<ellipse cx=".6" cy="-39.6" rx="4.1" ry="5.0" fill="{INK}"/><path d="M-3.6,-41C-4.6,-45.6 3.6,-47.6 4.8,-42.4L4.8,-40.6L3.2,-42.6Z" fill="{INK}"/><circle cx="-4.6" cy="-41.6" r="2.7" fill="{INK}"/><path d="M-1.6,-36.4L-2.4,-33.6H3.4L2.6,-36Z" fill="{INK}"/>'
       f'<path d="M4.4,-40.6L5.8,-38.9L4.7,-38.5L4.9,-37.2L3.6,-35.6L2,-35.4Z" fill="{INK}"/><path d="M-5.4,-16C-5.8,-10 -6.4,-5 -7,-1.4M3.8,-17C4.4,-11 5.2,-5 6,-1.4M-.6,-31.6C-.8,-20 -.9,-10 -1,-1" stroke="{CREAM}" stroke-width=".45" fill="none" stroke-linecap="round"/>'
       f'<path d="M15.4,-36.4L18.6,-55.4" stroke="{INK}" stroke-width="1.7" stroke-linecap="round"/>'
       f'<path d="M18.4,-54.6C15.0,-57 14.6,-61 17.0,-64.6C17.4,-62.6 18.2,-62 18.8,-62.6C18.4,-66.4 20,-69.4 22.6,-71.4C22.2,-67.6 24.6,-65.6 24.6,-61.2C24.6,-57.4 22,-54.8 18.4,-54.6Z" fill="{RED}"/><path d="M19.4,-56.4C17.6,-58 17.8,-60.4 19.6,-62.2C19.8,-60.4 21.8,-60.2 21.6,-58C21.4,-56.8 20.4,-56.2 19.4,-56.4Z" fill="{CREAM}"/>')
he = (f'<path d="M-6.4,0L-7.0,-9.6C-7.4,-14 -6.2,-17.6 -3.6,-20.6L4.6,-28.4C6.8,-30.2 9.4,-30.2 10.8,-28C11.8,-26.2 11.6,-24 10.2,-21.6L5.2,-14.2L6.0,-7.4L6.8,0H1.8L.2,-8.4L-1.6,0Z" fill="{INK}"/>'
      f'<path d="M7.2,-27.6L14.4,-17.8L12.2,-15.4L4.2,-22.6Z" fill="{INK}"/><path d="M4.4,-26L10.4,-11.8L8.0,-10.4L1.2,-21.4Z" fill="{INK}"/><path d="M5.4,-28.6L10.2,-34.0L15.4,-29.6L10.6,-24.6Z" fill="{INK}"/><ellipse cx="13.4" cy="-32.0" rx="3.9" ry="4.4" transform="rotate(32 13.4 -32)" fill="{INK}"/>'
      f'<path d="M10.0,-33.4C10.4,-37.6 15.8,-38.4 17.6,-34.6L10.4,-31.8Z" fill="{INK}"/><path d="M10.6,-32.6C7.6,-31.2 5.0,-27.4 3.6,-22.6C2.8,-19.8 1.8,-17.6 .8,-16.2" stroke="{CREAM}" stroke-width="1.7" fill="none"/><path d="M10.6,-32.6C7.6,-31.2 5.0,-27.4 3.6,-22.6C2.8,-19.8 1.8,-17.6 .8,-16.2" stroke="{INK}" stroke-width=".9" fill="none" stroke-linecap="round"/>'
      f'<path d="M15.6,-22.4L7.6,-4.6" stroke="{INK}" stroke-width="1.2" stroke-linecap="round"/><path d="M8.8,-6.2L5.4,-7.6C4,-4.4 3.8,-1.4 4.4,1.2C6.4,.2 8.0,-2.8 8.8,-6.2Z" fill="{INK}"/><path d="M-3.2,-19.6C-1.0,-17.8 1.6,-16.4 4.2,-15.6" stroke="{CREAM}" stroke-width=".45" fill="none"/>')
fig(196, 188, 1.22, 1, she); fig(270, 192, 1.22, -1, he)
# their tracks, up the right of the page: hers the smaller
path = smooth([(262, 470), (292, 428), (296, 384), (276, 344), (270, 306), (288, 268), (280, 240), (258, 219), (240, 208)], 60); seg = np.hypot(*np.diff(path, axis=0).T); S = np.r_[0, np.cumsum(seg)]; tot = S[-1]
at = lambda s: (np.array([np.interp(s, S, path[:, i]) for i in (0, 1)]), np.array([np.interp(min(s + 1, tot), S, path[:, i]) - np.interp(max(s - 1, 0), S, path[:, i]) for i in (0, 1)]))
def sole(c, ang, L, w, side):
    q = [(0, -.50), (.36, -.44), (.50, -.24), (.40, .02), (.33, .20), (.36, .38), (0, .50), (-.33, .40), (-.30, .20), (-.36, 0), (-.44, -.24), (-.30, -.44)]; q = smooth([(u * w * side, v * L) for u, v in q], 6, True); ca, sa = math.cos(ang), math.sin(ang)
    q = [(c[0] + ca * u - sa * v, c[1] + sa * u + ca * v) for u, v in q]; a(f'<path d="M{pt(q)}Z" fill="{INK}"/>')
    h = [(c[0] + ca * u - sa * v, c[1] + sa * u + ca * v) for u, v in smooth([(-.16 * w * side, -.34 * L), (.16 * w * side, -.38 * L), (.26 * w * side, -.22 * L), (.02 * w * side, -.14 * L)], 5, True)]
for who, off, st, L0 in (('he', 5.6, 0, 11.4), ('she', -5.6, 9, 8.2)):
    s = st; k = 0
    while s < tot - 2:
        c, d = at(s); y = c[1]; m = np.clip((y - 190) / 260, .06, 1.1) * .92 + .10; d = d / (np.hypot(*d) + 1e-9); n = np.array([-d[1], d[0]]); side = 1 if k % 2 else -1
        q = c + n * (off * 1.45 + side * 1.9) * m + rng.normal(0, .25, 2) * m; sole(q, math.atan2(d[1], d[0]) + math.pi / 2 + side * .10 + rng.normal(0, .03), L0 * m, L0 * .40 * m, side); s += (15.5 if who == 'he' else 12.6) * m; k += 1
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:g}mm" height="{H:g}mm" viewBox="0 0 {W:g} {H:g}">' + ''.join(o) + '</svg>'); print(len(F), 'flakes')
# ---- the bracelets, 58 mm inside, 74 outside: a round bar bent into a ring, engraved with lines that follow it round
from skimage import measure
from scipy.ndimage import gaussian_filter as gf
Wb, Hb, q = 118.0, 78.0, 10; nx, ny = int(Wb * q), int(Hb * q); X, Y = np.meshgrid((np.arange(nx) + .5) / q, (np.arange(ny) + .5) / q); b = []
def contour(F_, lev=0):
    out = []
    for c in measure.find_contours(np.pad(F_, 1, constant_values=-9), lev): c = measure.approximate_polygon(c, .5); out.append('M' + 'L'.join(f'{(p[1]-.5)/q:.2f},{(p[0]-.5)/q:.2f}' for p in c) + 'Z')
    return ''.join(out)
def ring(cx, cy, hide=None, sx=1.0):
    dx, dy = (X - cx) / sx, Y - cy; r_ = np.hypot(dx, dy); t = np.arctan2(dy, dx); u = (r_ - 33) / 4.0; m = 1 - np.abs(u); z = np.sqrt(np.clip(1 - u ** 2, 0, 1)); nx_, ny_ = u * np.cos(t), u * np.sin(t); lit = np.clip(-.52 * nx_ - .60 * ny_ + .61 * z, 0, 1)
    vein = .10 * np.sin(5 * t + 2.2 * np.sin(2 * t + cx)) + .05 * np.sin(17 * t + 3 * u); dark = np.clip(.96 - 1.06 * lit + vein, .04, .93); dark = np.where(lit > .955, 0, dark)
    M = m > 0; M = M & ~hide if hide is not None else M; F_ = np.where(M, 1., -1.); b.append(f'<path d="{contour(gf(F_, .8))}" fill="#fff" stroke="{INK}" stroke-width=".45"/>'); pitch = .62; T = []
    for lev in np.arange(-.93, .96, pitch / 4.0):
        for s0 in np.linspace(-np.pi, np.pi, 5)[:-1]:
            tt = np.linspace(s0, s0 + np.pi / 2, 300); rr = 33 + 4.0 * lev; px, py = cx + sx * rr * np.cos(tt), cy + rr * np.sin(tt); ix = np.clip((px * q).astype(int), 0, nx - 1); iy = np.clip((py * q).astype(int), 0, ny - 1); w = np.where(M[iy, ix], dark[iy, ix], 0) * pitch * .95; w = np.where(w < .07, 0, w); i = 0
            while i < len(w):
                if w[i] <= 0: i += 1; continue
                j = i
                while j < len(w) and w[j] > 0: j += 1
                if j - i > 3:
                    n_ = np.stack([np.cos(tt[i:j]), np.sin(tt[i:j])], 1); c = np.stack([px[i:j], py[i:j]], 1); hw = w[i:j, None] / 2; T.append('M' + pt(c + n_ * hw) + 'L' + pt((c - n_ * hw)[::-1]) + 'Z')
                i = j
    b.append(f'<path d="{"".join(T)}" fill="{INK}"/>'); return M
M1 = ring(39, 39); r2 = np.hypot(X - 79, Y - 39); over = np.abs(r2 - 33) < 4.3; hide1 = M1 & (Y > 39)                                  # linked: over above, under below
b.clear(); second = np.abs(r2 - 33) < 4.35; ring(39, 39, second & (Y < 39)); first = np.abs(np.hypot(X - 39, Y - 39) - 33) < 4.35; ring(79, 39, first & (Y >= 39))
open(sys.argv[2], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wb:g}mm" height="{Hb:g}mm" viewBox="0 0 {Wb:g} {Hb:g}">' + ''.join(b) + '</svg>')
