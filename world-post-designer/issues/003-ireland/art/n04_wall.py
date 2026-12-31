"""Pages 4 and 5: the railway wall of Croke Park, 21 November 1920, with the shadows of a football team, hands up. Fifteen took the field; there are fourteen shadows and a gap.
python3 -P art/n04_wall.py images [height mm]     writes n04-wall-L.png and n04-wall-R.png (322 x height mm each, 300 dpi). Drawn for this issue. No faces, no guns."""
import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, zoom
OUT = sys.argv[1]; W, H = 644.0, float(sys.argv[2]) if len(sys.argv) > 2 else 176.0
R = 300 / 25.4; nx, ny = int(round(W * R)), int(round(H * R)); rng = np.random.default_rng(21)
X = (np.arange(nx) + .5) / R; Y = (np.arange(ny) + .5) / R
INK, CREAM, RED = np.array([20, 18, 17.]), np.array([250, 244, 230.]), np.array([181, 18, 27.])
def noise(scale, amp=1, seed=0):
    r = np.random.default_rng(seed); g = r.normal(size=(int(H / scale) + 4, int(W / scale) + 4)); z = zoom(g, (ny / (g.shape[0] - 3), nx / (g.shape[1] - 3)), order=1)[:ny, :nx]
    return gaussian_filter(z, scale * R * .35) * amp
wx, wy = noise(26, 2.2, 1) + noise(5, .55, 2), noise(26, 1.7, 3) + noise(5, .5, 4)
XX, YY = np.meshgrid(X, Y); U, V = XX + wx, YY + wy
# courses of squared rubble
d = np.full((ny, nx), 9.0, 'float32'); tone = np.zeros((ny, nx), 'float32'); y = -6.0
while y < H + 8:
    h = rng.uniform(12, 21); x = -rng.uniform(0, 40)
    while x < W + 10:
        w = rng.uniform(17, 52) if rng.random() < .82 else rng.uniform(9, 15)
        parts = [(y, h)] if rng.random() < .8 or w > 38 else [(y, h * .52), (y + h * .52, h * .48)]
        for yy, hh in parts:
            i0, i1 = max(int((x - 5) * R), 0), min(int((x + w + 5) * R), nx); j0, j1 = max(int((yy - 5) * R), 0), min(int((yy + hh + 5) * R), ny)
            if i1 <= i0 or j1 <= j0: continue
            u, v = U[j0:j1, i0:i1], V[j0:j1, i0:i1]; r = 2.4
            qx, qy = np.abs(u - x - w / 2) - w / 2 + r + .75, np.abs(v - yy - hh / 2) - hh / 2 + r + .75
            s = np.minimum(np.maximum(qx, qy), 0) + np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) - r     # below 0 inside the stone
            q = d[j0:j1, i0:i1]; m = s < q; q[m] = s[m]; t = tone[j0:j1, i0:i1]; t[m] = rng.uniform(-1, 1)
        x += w
    y += h
rough = noise(1.5, 1.0, 6) + noise(.6, .8, 7); grain = np.random.default_rng(8).normal(size=(ny, nx)); grain = gaussian_filter(grain, 1.3) * 4
light = np.clip(.80 + .10 * tone + .11 * rough + .07 * grain, 0, 1)                                       # face of a stone
gy, gx = np.gradient(gaussian_filter(np.maximum(-d, 0).clip(0, 3.2).astype('float64'), 3)); rel = np.clip((gx + gy) * R * .28, -.3, .3)
light = np.clip(light + rel, 0, 1); joint = np.clip((d + .15 + .22 * rough) / .5 + .5, 0, 1); light = light * (1 - joint) + .13 * joint
# a man with his hands up, from capsules melted together
def man(cx, foot, h, p, shorts=True):
    lean, el, er, hl, hr, st, turn = p; pad = .36; i0, i1 = int(max((cx - pad * h) * R, 0)), int(min((cx + pad * h) * R, nx)); j0, j1 = int(max((foot - 1.2 * h) * R, 0)), min(int((foot + .03 * h) * R), ny)
    u = (XX[j0:j1, i0:i1] - cx) / h; v = (foot - YY[j0:j1, i0:i1]) / h; u = u - lean * v; f = np.full(u.shape, 9.0)
    def cap(a, b, ra, rb, k=.012):
        nonlocal f
        (ax, ay), (bx, by) = a, b; l = (bx - ax) ** 2 + (by - ay) ** 2; t = np.clip(((u - ax) * (bx - ax) + (v - ay) * (by - ay)) / l, 0, 1)
        s = np.hypot(u - ax - t * (bx - ax), v - ay - t * (by - ay)) - (ra + (rb - ra) * t); m = np.clip(.5 + .5 * (f - s) / k, 0, 1); f = f * (1 - m) + s * m - k * m * (1 - m)
    hx = turn * .012
    cap((hx, .925), (hx * 1.3, .955), .047, .046, .004); cap((0, .84), (hx, .90), .030, .027)                 # head, neck
    cap((hx * 1.2 - .047, .925), (hx * 1.2 - .048, .938), .007, .008, .006); cap((hx * 1.2 + .047, .925), (hx * 1.2 + .048, .938), .007, .008, .006)   # ears
    cap((-.088, .795), (.088, .795), .036, .036); cap((-.05, .76), (-.035, .60), .062, .048); cap((.05, .76), (.035, .60), .062, .048); cap((0, .70), (0, .56), .07, .066)
    cap((-.034, .56), (-.038, .50), .050, .053); cap((.034, .56), (.038, .50), .050, .053)
    k1, k2 = -.052 - st, .052 + st
    cap((-.045, .49), (k1, .275), .056, .033); cap((.045, .49), (k2, .275), .056, .033); cap((k1, .275), (k1 - st * .5, .19), .033, .034); cap((k2, .275), (k2 + st * .5, .19), .033, .034)
    cap((k1 - st * .5, .19), (k1 - st, .055), .034, .019); cap((k2 + st * .5, .19), (k2 + st, .055), .034, .019)
    b = .006 if shorts else -.002
    cap((k1 - st, .035), (k1 - st - .030, .016), .021 + b, .015 + b, .008); cap((k2 + st, .035), (k2 + st + .030, .016), .021 + b, .015 + b, .008)
    if shorts:
        for a, kn in ((-.045, k1), (.045, k2)):
            c0, c1 = (a, .50), (a * .5 + kn * .5 + (.004 if a > 0 else -.004), .355); cap(c0, c1, .054, .050, .008)
        g = v - (.318 + .012 * np.sin(u * 60)); leg = (np.abs(np.abs(u) - .06) < .075) & (v < .42) & (v > .28)
    for s, e, hd in ((-1, el, hl), (1, er, hr)):
        S = (s * .108, .80); E = (s * (.108 + e[0]), .80 + e[1]); T = (E[0] + s * hd[0], E[1] + hd[1]); cap(S, E, .037, .027); cap(E, T, .028, .0175)
        dx, dy = T[0] - E[0], T[1] - E[1]; q = np.hypot(dx, dy); dx, dy = dx / q, dy / q; P = (T[0] + dx * .026, T[1] + dy * .026); cap(T, P, .018, .0205, .006)
        for a, ln in ((-.24, .040), (-.08, .048), (.08, .049), (.24, .042)):
            c, z = np.cos(a), np.sin(a); fx, fy = dx * c - dy * z, dx * z + dy * c; o = (P[0] + (-dy) * a * .060, P[1] + dx * a * .060); cap(o, (o[0] + fx * ln, o[1] + fy * ln), .0074, .0060, .004)
        c, z = np.cos(1.0 * s), np.sin(1.0 * s); fx, fy = dx * c - dy * z, dx * z + dy * c; cap((T[0] + dx * .008, T[1] + dy * .008), (T[0] + fx * .040, T[1] + fy * .040), .0075, .0062, .004)
    ln = np.zeros(u.shape)                                                                                  # what he wears, in light lines: collar, laces, cuffs, the shorts, the stockings, the boots
    def line(dist, where, w=.0021):
        nonlocal ln
        ln = np.maximum(ln, np.clip(.5 + (w - np.abs(dist)) * h / .45, 0, 1) * where)
    if shorts:
        inside = f < -.0035; wav = .004 * np.sin(u * 55 + cx)
        line(np.hypot((u - hx * .3) * 1.0, (v - .855) * 1.35) - .050, inside & (v < .855), .0024)            # collar
        line(u - hx * .2, inside & (v < .818) & (v > .765), .0015)                                          # its opening, and two laces
        for y0 in (.803, .784): line(v - y0 - (u - hx * .2) * .25, inside & (np.abs(u - hx * .2) < .011), .0015)
        line(v - .562 - wav * .5, inside & (np.abs(u) < .085), .0024)                                         # waistband
        line(u + .001, inside & (v < .55) & (v > .455), .0014)
        for a, kn in ((-.045, k1), (.045, k2)):
            m = a * .5 + kn * .5 + (.004 if a > 0 else -.004); line(v - .322 - wav, inside & (np.abs(u - m) < .066), .0024)           # hem of the shorts
            q = kn * 1.0 + (st if a > 0 else -st) * .15; line(v - .243 - wav * .4, inside & (np.abs(u - q) < .05), .0019); line(v - .231 - wav * .4, inside & (np.abs(u - q) < .05), .0019)      # stocking tops
            q = kn + (st if a > 0 else -st); line(v - .062 - .15 * np.abs(u - q), inside & (np.abs(u - q) < .045), .0022)              # boot
            for y0 in (.048, .037): line(v - y0, inside & (np.abs(u - q) < .012), .0014)
        for s_, e, hd in ((-1, el, hl), (1, er, hr)):                                                       # sleeves, rolled above the elbow or down at the wrist
            E = (s_ * (.108 + e[0]), .80 + e[1]); T = (E[0] + s_ * hd[0], E[1] + hd[1]); t0 = .22 if (int(cx) + s_) % 3 else .84
            C_ = (E[0] + (T[0] - E[0]) * t0, E[1] + (T[1] - E[1]) * t0); dx, dy = T[0] - E[0], T[1] - E[1]; q = np.hypot(dx, dy); dx, dy = dx / q, dy / q
            al = (u - C_[0]) * dx + (v - C_[1]) * dy; ac = -(u - C_[0]) * dy + (v - C_[1]) * dx; line(al, inside & (np.abs(ac) < .045), .0019); line(al + .011, inside & (np.abs(ac) < .045), .0015)
    return i0, i1, j0, j1, np.clip(.5 - f * h / .55, 0, 1), ln                                             # edge about half a millimetre soft
lines = np.zeros((ny, nx), 'float32'); black = np.zeros((ny, nx), 'float32'); red = np.zeros((ny, nx), 'float32'); foot = H + 3
RYAN = 10; HOW = {0: ('high', 147), 2: ('head', 138), 3: ('tired', 149), 5: ('head', 134), 6: ('high', 141), 8: ('high', 147), 9: ('tired', 132), 11: ('head', 149), 12: ('apart', 143), 14: ('head', 136)}
for k in range(15):
    if k == 7: continue                                                                                      # Hogan's place, at the fold
    cx = W * (k + .5) / 15 + rng.uniform(-2.5, 2.5); h = rng.uniform(134, 147)
    p = (rng.uniform(-.025, .025), (rng.uniform(.03, .062), rng.uniform(.03, .075)), (rng.uniform(.03, .062), rng.uniform(.03, .075)), (rng.uniform(-.045, .01), rng.uniform(.125, .15)), (rng.uniform(-.045, .01), rng.uniform(.125, .15)), rng.uniform(.0, .02), rng.uniform(-1, 1))
    H_, hh = HOW.get(k, (None, None)); h = hh or h
    if H_ == 'head': p = (p[0], (.115, .055), (.115, .062), (-.128, .070), (-.126, .066), p[5], p[6])          # hands on his head
    if H_ == 'high': p = (p[0], (.018, .135), (.030, .130), (.012, .150), (.004, .152), p[5], p[6])            # arms straight up
    if H_ == 'tired': p = (p[0] + .030, (.080, .010), (.086, -.004), (.004, .138), (.012, .136), .024, 1.6)    # elbows sinking
    if H_ == 'apart': p = (p[0], (.075, .060), (.078, .050), (.030, .140), (.034, .138), .034, -1.2)
    i0, i1, j0, j1, m, ln = man(cx, foot, h, p, k != RYAN); t = red if k == RYAN else black; t[j0:j1, i0:i1] = np.maximum(t[j0:j1, i0:i1], m); lines[j0:j1, i0:i1] = np.maximum(lines[j0:j1, i0:i1] * (1 - m), ln)
L = light[..., None]; base = INK + (CREAM - INK) * L
sh = INK + (CREAM - INK) * np.clip((L - .13) * .11, 0, 1)                                                # the stones just show in the shadows
rd = RED * (.62 + .48 * L)
sh = sh * (1 - .82 * lines[..., None]) + CREAM * .82 * lines[..., None]
o = base * (1 - black[..., None]) + sh * black[..., None]; o = o * (1 - red[..., None]) + np.clip(rd, 0, 255) * red[..., None]
o = np.clip(o, 0, 255).round().astype('uint8')
for s, a in (('L', o[:, :nx // 2]), ('R', o[:, nx // 2:])): Image.fromarray(a).save(f'{OUT}/n04-wall-{s}.png', dpi=(300, 300)); print(s, a.shape)
Image.fromarray(o).resize((2200, int(2200 * H / W)), Image.LANCZOS).save('/tmp/claude-0/s/504754327388/scratchpad/ireland/ex/wall.png')
