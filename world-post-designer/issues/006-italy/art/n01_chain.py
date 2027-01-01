"""Front page: a heavy chain hanging from the name of the paper like a necklace, closed by a red padlock. The links are real round bars: each one is a row of spheres, drawn with a depth map and lit from the top left.
312 x 342 mm.   python3 -P art/n01_chain.py images [pixels per mm]"""
import sys, math, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
OUT = sys.argv[1]; K = float(sys.argv[2]) if len(sys.argv) > 2 else 8.0
W, H = 312.0, 342.0; PW, PH = int(W * K), int(H * K)
Z = np.full((PH, PW), -1e9, np.float32); N = np.zeros((PH, PW, 3), np.float32); ID = np.zeros((PH, PW), np.int16)
def sphere(cx, cy, cz, r, ident):
    x0, x1, y0, y1 = int((cx - r) * K) - 1, int((cx + r) * K) + 2, int((cy - r) * K) - 1, int((cy + r) * K) + 2
    x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, PW), min(y1, PH)
    if x0 >= x1 or y0 >= y1: return
    X = (np.arange(x0, x1) + .5) / K - cx; Y = ((np.arange(y0, y1) + .5) / K - cy)[:, None]; q = r * r - X * X - Y * Y; m = q > 0
    zz = np.where(m, cz + np.sqrt(np.maximum(q, 0)), -1e9); s = Z[y0:y1, x0:x1]; b = zz > s; s[b] = zz[b]; ID[y0:y1, x0:x1][b] = ident
    n = N[y0:y1, x0:x1]; n[b, 0] = (np.broadcast_to(X, b.shape) / r)[b]; n[b, 1] = (np.broadcast_to(Y, b.shape) / r)[b]; n[b, 2] = (np.sqrt(np.maximum(q, 0)) / r)[b]
def stadium(L, B, n):                                    # the middle line of a link: half length L, half width B (B is also the radius of its ends)
    st = L - B; per = 4 * st + 2 * math.pi * B; out = []
    for i in range(n):
        s = per * i / n
        if s < 2 * st: out.append((-st + s, B)); continue
        s -= 2 * st
        if s < math.pi * B: a = s / B; out.append((st + B * math.sin(a), B * math.cos(a))); continue
        s -= math.pi * B
        if s < 2 * st: out.append((st - s, -B)); continue
        s -= 2 * st; a = s / B; out.append((-st - B * math.sin(a), -B * math.cos(a)))
    return out
# ---- the line it hangs along: a catenary, from the two top corners to the bottom
HALF, DEEP = 133.0, 262.0
lo, hi = 5.0, 400.0
for _ in range(80):
    a = (lo + hi) / 2
    if a * (math.cosh(HALF / a) - 1) > DEEP: lo = a
    else: hi = a
def at(s): x = a * math.asinh(s / a); return W / 2 + x, DEEP - 6 - a * (math.cosh(x / a) - 1), math.atan2(-math.sinh(x / a), 1)
R, PITCH = 4.9, 27.5                                     # bar radius; from one link to the next
B = 2.05 * R; HL = PITCH / 2 + R                          # half width and half length of the middle line
def link(s, turn, ident):
    cx, cy, th = at(s); t = (math.cos(th), math.sin(th), 0.0); n = (-math.sin(th) * math.cos(turn), math.cos(th) * math.cos(turn), math.sin(turn))
    for u, v in stadium(HL, B, 340): sphere(cx + u * t[0] + v * n[0], cy + u * t[1] + v * n[1], u * t[2] + v * n[2], R, ident)
half = a * math.sinh(HALF / a); k = 0; s = PITCH * .5
rnd = np.random.RandomState(6)
while s < half + PITCH:
    for side in (1, -1): link(side * (s + PITCH * .5), math.radians((38 if k % 2 else -52) + rnd.randint(-5, 6)), 1 + k % 2)
    s += PITCH; k += 1
# ---- the padlock: it joins the two lowest links
cx, top = W / 2, DEEP - 6 + 8; BW, BH, SR, SW = 58.0, 47.0, 5.0, 17.0
body_y = top + 20
for i in range(420):
    q = i / 419
    L = 26.0; per = 2 * L + math.pi * SW; p = per * q
    if p < L: x, y = -SW, body_y + 4 - p
    elif p < L + math.pi * SW: g = (p - L) / SW; x, y = -SW * math.cos(g), body_y + 4 - L - SW * math.sin(g)
    else: x, y = SW, body_y + 4 - L + (p - L - math.pi * SW)
    sphere(cx + x, y, 1.5 + 5.5 * math.cos(q * math.pi * 2) * 0 + 2, SR, 3)
yy, xx = np.mgrid[0:PH, 0:PW]; X = (xx + .5) / K - cx; Y = (yy + .5) / K - (body_y + BH / 2)
def rbox(hx, hy, r): ax, ay = np.abs(X) - hx + r, np.abs(Y) - hy + r; return np.hypot(np.maximum(ax, 0), np.maximum(ay, 0)) + np.minimum(np.maximum(ax, ay), 0) - r
dd = rbox(BW / 2, BH / 2, 7.0); inside = dd < 0; bev = 4.2
hgt = np.where(-dd < bev, np.sqrt(np.maximum(bev ** 2 - (bev + dd) ** 2, 0)), bev); gy, gx = np.gradient(gaussian_filter(hgt, .5 * K / 4)); nx, ny = -gx * K, -gy * K; ln = np.sqrt(nx * nx + ny * ny + 1)
zz = 12 + hgt; b = inside & (zz > Z); Z[b] = zz[b]; ID[b] = 4; N[b, 0] = (nx / ln)[b]; N[b, 1] = (ny / ln)[b]; N[b, 2] = (1 / ln)[b]
# ---- light
on = ID > 0; L1 = np.array([-.52, -.62, .59]); L1 /= np.linalg.norm(L1); L2 = np.array([.75, .35, .35]); L2 /= np.linalg.norm(L2)
dif = np.clip(N @ L1, 0, 1); rim = np.clip(N @ L2, 0, 1); hv = L1 + np.array([0, 0, 1.0]); hv /= np.linalg.norm(hv); spec = np.clip(N @ hv, 0, 1) ** 46
depth = np.where(on, Z, -14.0); occ = np.zeros_like(depth)                   # darker where something stands in front, close by
for sg, wt in ((1.1, .30), (3.0, .42), (7.0, .28)): occ += wt * np.clip((gaussian_filter(depth, sg * K) - depth) / (2.2 * sg + 3), 0, 1)
sh = np.zeros_like(depth)                                                    # the shadow one link throws on another
for d in np.linspace(1.2, 15, 70):                                           # many small steps, or the edge of the shadow turns into a saw
    dx, dy = int(round(-L1[0] * d / L1[2] * K)), int(round(-L1[1] * d / L1[2] * K)); m = np.full_like(depth, -99); m[max(dy, 0):, max(dx, 0):] = depth[:PH - max(dy, 0), :PW - max(dx, 0)]; sh = np.maximum(sh, np.clip((m - depth - d) / 1.2, 0, 1))
sh = gaussian_filter(sh, .35 * K / 2)
v = .035 + .60 * dif * (1 - .80 * sh) + .17 * rim ** 2; v = v * (1 - .75 * occ) + .85 * spec * (1 - sh)
band = np.exp(-((N[..., 1] * .8 + N[..., 0] * .55 + .12) / .10) ** 2) * .16 * (N[..., 2] > .2); v = np.clip(v - band * (ID < 4), 0, 1) ** .92
noise = gaussian_filter(rnd.randn(PH, PW), .9); noise /= noise.std(); v = np.clip(v + noise * .018 * on, 0, 1)
ink, cream, red, white = (np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float) for h in ('#141211', '#faf4e6', '#B5121B', '#ffffff'))
img = np.ones((PH, PW, 3)) * 255.0
g = np.zeros((PH, PW)); oy, ox = int(5.5 * K), int(5.0 * K); g[oy:, ox:] = on[:PH - oy, :PW - ox]; soft = .34 * gaussian_filter(g, 2.6 * K); img = img * (1 - soft[..., None]) + (ink * .72 + cream * .28) * soft[..., None]     # its shadow on the paper
steel = ink + (cream - ink) * v[..., None]; lamp = np.clip(.10 + .90 * dif * (1 - .8 * sh) * (1 - .6 * occ), 0, 1)
lock = ink * (1 - np.clip(lamp * 1.45, 0, 1))[..., None] + red * np.clip(lamp * 1.45, 0, 1)[..., None]; lock = lock + (white - lock) * (spec * .5)[..., None]
col = np.where((ID == 4)[..., None], lock, steel)
key = ((X / 5.2) ** 2 + ((Y + 4) / 5.2) ** 2 < 1) | ((np.abs(X) < 2.1 + (Y + 2) * .13) & (Y > -2) & (Y < 13)); col[key & (ID == 4)] = ink
ring = (np.abs(np.hypot(X, Y - 3.2) - 14.5) < .55) & (ID == 4); col[ring] = ink * .55 + red * .45
al = gaussian_filter(on.astype(float), .45)[..., None]; img = img * (1 - al) + col * al
im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); im.save(f'{OUT}/n01-chain.jpg', quality=90, dpi=(K * 25.4, K * 25.4)); print(im.size, 'links', 2 * k)
