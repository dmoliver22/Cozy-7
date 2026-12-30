"""Seven eggs at actual size: five broken open, the sixth just cracked by the seventh, the seventh whole. Engraved parallels on black. python3 art/n14_eggs.py images/n14-eggs.svg"""
import sys, numpy as np
rng = np.random.default_rng(14)
W, H = 312, 84; PH = .24; CP, SP = np.cos(PH), np.sin(PH)
EH, EW = 56.0, 42.4
CREAM, INK, RED = '#faf4e6', '#141211', '#b5121b'
def prof(u):
    """half width at u from 0 (bottom) to 1 (top): blunt end down"""
    t = np.clip(1 - u, 0, 1); x = 2 * t - 1
    return EW / 2 * np.sqrt(np.clip(1 - x * x, 0, 1)) * (1 + .16 * x) / 1.0085
L = np.array([.50, .60, .62]); L /= np.linalg.norm(L)
def tone(z, r, dr, a):
    """darkness 0..1 at height z and angle a (0 = right, pi/2 = front)"""
    n = np.stack([np.cos(a), np.full_like(a, -dr), np.sin(a)]); n /= np.linalg.norm(n, axis=0)
    # camera tilt: rotate about x
    ny = n[1] * CP + n[2] * SP; nz = n[2] * CP - n[1] * SP
    d = n[0] * L[0] + ny * L[1] + nz * L[2]
    lam = np.clip(d, 0, 1); k = 1 - lam
    rim = np.clip(1 - nz, 0, 1) ** 3 * .16
    bounce = np.clip(-n[0] * .60 - ny * .70 + .02, 0, 1) * .62     # light thrown back from below right
    return np.clip(.98 * k ** 1.25 + rim - bounce - .02, 0, .80)
def poly(p): return 'M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in p) + 'Z'
def jag(seed, n=19, amp=2.6):
    r = np.random.default_rng(seed); k = np.linspace(0, 2 * np.pi, n + 1); v = r.uniform(-1, 1, n) * amp; v[::2] += amp * .5; v[1::2] -= amp * .5
    v = np.append(v, v[0]); k[1:-1] += r.uniform(-.1, .1, n - 1)
    return lambda a: np.interp(np.mod(a, 2 * np.pi), k, v)
def pt(z, r, a): return r * np.cos(a), -(z * CP) + r * np.sin(a) * SP
def shell(cut=None, side=0, color=INK):
    """the egg's outside. cut: function a -> height of the break; side 1 keeps what is above it, -1 what is below. Origin: foot of the egg"""
    out = []; N = 220
    # body
    zs = np.linspace(0, EH, 400); rs = prof(zs / EH); dr = np.gradient(rs, zs)
    aa = np.linspace(0, np.pi, N)
    # silhouette as the hull of the projected circles
    from scipy.spatial import ConvexHull
    P = []
    full = np.linspace(0, 2 * np.pi, 120)
    for z, r in zip(zs[::3], rs[::3]):
        if cut is not None:
            keep = (z - cut(full)) * side >= 0; f = full[keep & ((np.sin(full) > -.02) | (side > 0))]
        else: f = full
        x, y = pt(z, r, f); P += list(zip(x, y))
    if cut is None:
        P = np.array(P); body = P[ConvexHull(P).vertices]
    else:
        c = cut(aa); rc = prof(c / EH); fx, fy = pt(c, rc, aa)            # the front of the break, right to left
        if side < 0:
            z = np.linspace(0, 1, 160); lo = []
            q = np.array([p for p in P]); h = q[ConvexHull(q).vertices]
            # outline below the break: hull clipped by the front edge
            lft = h[np.argsort(np.arctan2(h[:, 1] + EH * .45, h[:, 0]))]
            body = np.vstack([np.column_stack([fx, fy]), _lower(h, fx[-1], fy[-1], fx[0], fy[0])])
        else:
            q = np.array(P); h = q[ConvexHull(q).vertices]
            body = np.vstack([np.column_stack([fx, fy]), _upper(h, fx[-1], fy[-1], fx[0], fy[0])])
    out.append(f'<path fill="{CREAM}" d="{poly(body)}"/>')
    d = []; pitch = .82
    for z in np.arange(pitch * .6, EH, pitch):
        r = float(prof(z / EH)); g = float(np.interp(z, zs, dr)); g = np.clip(g, -9, 9)
        t = tone(z, r, g, aa); ok = np.ones(N, bool) if cut is None else (z - cut(aa)) * side >= .15
        w = np.where(t > .1, pitch * CP * (t * 1.02), 0); w[(t > .1) & (w < .1)] = .1; w[~ok] = 0
        # ends taper
        x, y = pt(z, r, aa); on = w > 0; i = 0
        while i < N:
            if not on[i]: i += 1; continue
            j = i
            while j + 1 < N and on[j + 1]: j += 1
            if j - i >= 3:
                ww = w[i:j + 1].copy(); m = j - i + 1; e = np.minimum(np.arange(m), np.arange(m)[::-1]) / 4.0
                if i > 0 or True: ww *= np.clip(e + .15, 0, 1)
                xs, ys = x[i:j + 1], y[i:j + 1]
                d.append(poly(list(zip(xs, ys - ww / 2)) + list(zip(xs[::-1], (ys + ww / 2)[::-1]))))
            i = j + 1
    out.append(f'<path fill="{color}" d="{"".join(d)}"/>')
    return ''.join(out)
def _arc(h, a, b, lower):
    """points of the hull h between a and b, taking the lower (or the upper) way"""
    n = len(h); ia = np.argmin(np.hypot(*(h - a).T)); ib = np.argmin(np.hypot(*(h - b).T))
    f = [h[(ia + k) % n] for k in range((ib - ia) % n + 1)]; g = [h[(ia - k) % n] for k in range((ia - ib) % n + 1)]
    mf, mg = np.mean([p[1] for p in f]), np.mean([p[1] for p in g])
    return np.array(f if (mf > mg) == lower else g)
def _lower(h, ax, ay, bx, by): return _arc(h, np.array([ax, ay]), np.array([bx, by]), True)
def _upper(h, ax, ay, bx, by): return _arc(h, np.array([ax, ay]), np.array([bx, by]), False)
def inside(cut):
    """what is seen in the open lower half: the far wall, in shadow"""
    a = np.linspace(0, 2 * np.pi, 260); c = cut(a); r = prof(c / EH); x, y = pt(c, r, a)
    o = [f'<path fill="{CREAM}" d="{poly(list(zip(x, y)))}"/>']
    b = np.linspace(np.pi * 1.0, np.pi * 2.0, 130); d = []
    for k in np.arange(1.0, 13, .62):
        cc = cut(b); z = cc - k; ok = True; r = prof(np.clip(z, 0, EH) / EH) - .35; X, Y = pt(z, r, b)
        t = np.clip(.42 + .04 * k + .28 * np.cos(b), .1, .92); w = .62 * t
        d.append(poly(list(zip(X, Y - w / 2)) + list(zip(X[::-1], (Y + w / 2)[::-1]))))
    o.append(f'<path fill="{INK}" d="{"".join(d)}"/>')
    return ''.join(o)
def put(s, x, y, rot=0, cx=0, cy=0): return f'<g transform="translate({x:.2f} {y:.2f}) rotate({rot} {cx} {cy})">{s}</g>'
def star(cx, cy, seed):
    r = np.random.default_rng(seed); o = []
    for k in range(9):
        a = np.pi + (k - 4) * .35 + r.uniform(-.1, .1); n = r.integers(5, 8); L_ = r.uniform(13, 21) * (1 if k % 2 else .62); p = [(cx, cy)]
        for j in range(1, n + 1):
            a += r.uniform(-.42, .42); q = p[-1]; s = L_ / n; p.append((q[0] + s * np.cos(a), q[1] + s * np.sin(a)))
        for j in range(n):
            w = .95 * (1 - j / n) + .16; (x0, y0), (x1, y1) = p[j], p[j + 1]
            o.append(f'<path stroke="{INK}" stroke-width="{w:.2f}" stroke-linecap="round" d="M{x0:.2f} {y0:.2f}L{x1:.2f} {y1:.2f}"/>')
        if k % 3 == 1:
            x0, y0 = p[2]; b = a + 1.1; o.append(f'<path stroke="{INK}" stroke-width=".2" stroke-linecap="round" d="M{x0:.2f} {y0:.2f}l{3.4*np.cos(b):.2f} {3.4*np.sin(b):.2f}l{2*np.cos(b+.5):.2f} {2*np.sin(b+.5):.2f}"/>')
    return ''.join(o)
g = []; X0 = 10 + EW / 2 - 6.6; step = 43.35; base = 76.5
spec = [(25, 101, 9, -13, 1.5), (30, 204, 14.5, 9, -1), (27, 303, 11, 17, 2.4), (32, 408, 7, -7, -1.2), (28, 512, 15, 12, 1.0)]
for i, (z, seed, lift, rot, dx) in enumerate(spec):
    j = jag(seed); cut = (lambda j, z: lambda a: z + j(a))(j, z); x = X0 + i * step
    g.append(put(inside(cut) + shell(cut, -1), x, base))
    g.append(put(shell(cut, 1), x + dx, base - lift, rot, 0, -EH * .75))
x6 = X0 + 5 * step; x7 = x6 + EW + .15
g.append(put(shell(), x6, base) + put(star(EW / 2 - .7, -EH * .47, 6), x6, base))
g.append(put(shell(color=RED), x7, base))
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm"><rect width="{W}" height="{H}" fill="{INK}"/>{"".join(g)}</svg>')
print('ok', x7 + EW / 2)
