"""Page 13. An old T-shirt flying from a piece of bamboo. The cloth is a height field; its weave is drawn as lines that swell in the shade and bend with the folds.
n13_shirt.py out.svg"""
import sys, math
import numpy as np
from scipy.ndimage import gaussian_filter as gf, map_coordinates as mc
from skimage import measure
W, H, SKY, q = 312.0, 447.0, 322.0, 4; nx, ny = int(W * q), int(300 * q); X, Y = np.meshgrid((np.arange(nx) + .5) / q, (np.arange(ny) + .5) / q)
INK, RED, WHITE = '#141211', '#B5121B', '#ffffff'; PX = 38.0; TOP = 30.0                   # the pole; where the collar starts
s = np.clip((X - PX) / 255, 0, 1.2)                                                      # how far from the pole: the wind has more to play with
ph = 2 * math.pi * (1.95 * s + .32 * (Y - 120) / 200 + .10 * np.sin(Y / 41))
z = 19 * s ** .8 * np.sin(ph) + 6.0 * s * np.sin(2.05 * ph + Y / 34 + .8) + 4.0 * np.sin((Y - 30) / 19 + X / 28) * np.exp(-((X - PX) / 60) ** 2) + 2.6 * s * np.sin(X / 9.5 + Y / 15 + 1.7 * np.sin(Y / 38))
# folds that hang from the two places where it is tied
for ty in (TOP + 60, TOP + 206):
    r = np.hypot(X - PX, Y - ty); a = np.arctan2(Y - ty, X - PX); z = z + 4.4 * np.sin(a * 11 + .6) * np.exp(-r / 85) * np.clip(r / 14, 0, 1)
gx = np.gradient(z, axis=1) * q; gy = np.gradient(z, axis=0) * q
U = (X - PX) * 1.10 - 2 + 8.5 * np.sin(ph + .9) * s + 56 * (lambda t: t * t * (3 - 2 * t))(np.clip((Y - 70) / 190, 0, 1)) * np.exp(-((X - PX) / 190) ** 2); V = Y - TOP + 13 * s ** 1.1 * np.sin(ph * .5 + .3) - 8 * s ** 2 + .35 * z            # where on the flat shirt each point of the picture lies
# the flat shirt, 250 wide with its sleeves, 205 long; the left sleeve is against the pole
def shirt(u, v):
    c = 131.0; a = np.abs(u - c); top = .30 * np.clip(a - 24, 0, 200) + .0016 * np.clip(a - 40, 0, 200) ** 2
    body = np.minimum.reduce([66 + .03 * v - a, v - top, 214 - v + 2 * np.cos(u / 30)])
    under = 74 + .50 * (a - 66); cuff = 131 - a - .34 * (v - 52); sleeve = np.minimum.reduce([v - top, under - v, cuff, a - 40])
    neck = (1 - np.sqrt((a / 27) ** 2 + (np.clip(v + 1, -60, 99) / 22) ** 2)) * 22
    return np.maximum(body, sleeve), -neck, a, cuff
D, NK, A, CUFF = shirt(U, V)
wob = lambda k, p: np.sin(U / k + p) + .6 * np.sin(U / (k * .37) + 2 * p) + .4 * np.sin(V / (k * .5) + p)                       # it is an old one: two holes, a hem that has begun to go, a torn cuff
for hu, hv, r0, e, t in ((154, 96, 4.6, 1.5, .5), (92, 158, 3.1, 1.25, 2.2), (147, 107, 1.5, 1.2, 0)):
    du, dv = (U - hu) * math.cos(t) + (V - hv) * math.sin(t), -(U - hu) * math.sin(t) + (V - hv) * math.cos(t); an = np.arctan2(dv, du * e); D = np.minimum(D, np.hypot(du / e, dv * e ** .5) - r0 * (1 + .16 * np.sin(3 * an + t) + .10 * np.sin(7 * an + 2 * t)))
fr = np.clip((V - 206) / 6, 0, 1); D = np.where(V > 200, np.minimum(D, 213.4 - V - 1.5 * np.abs(wob(3.1, .4)) * (.5 + .5 * np.sin(U / 23 + 1)) ** 2 - 1.2), D)
for hu, wd, dp in ((176, 2.6, 17), (112, 1.7, 9)): D = np.minimum(D, np.abs(U - hu - .10 * (214 - V)) - wd * np.clip((V - (212 - dp)) / dp, 0, 1) + 9e3 * (V < 212 - dp))     # two rips up from the hem
rv = CUFF; rc = (U > 131) & (A > 100); tear = np.abs(V - 34 - .3 * (CUFF)) - 2.0 * np.clip(1 - CUFF / 15, 0, 1); D = np.where(rc, np.minimum(D, tear + 9e3 * (CUFF > 15)), D)
inside = np.minimum(D, NK)
def contour(F, lev, tol=.12):
    out = []
    for c in measure.find_contours(np.pad(F, 1, constant_values=-50), lev):
        c = measure.approximate_polygon(c, tol * q); out.append('M' + ' '.join(f'{(p[1]-.5)/q:.2f},{(p[0]-.5)/q:.2f}' for p in c) + 'Z')
    return ''.join(out)
o = []
body = contour(inside, 0)
# the inside of the back of the collar
back = np.minimum(-NK, V - 1.5 - 6.5 * (1 - (A / 27) ** 2)); bk = contour(back, 0)
o.append(f'<path d="{bk}" fill="{INK}"/>')
o.append(f'<path d="{body}" fill="{WHITE}"/>')
L = np.array([-.50, -.45, .74]); L /= np.linalg.norm(L); n = np.stack([-gx, -gy, np.ones_like(gx)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); lit = (n @ L)
occ = z - gf(z, 9 * q); dark = np.clip((.86 - lit) / .72, 0, 1) ** 1.12 + np.clip(-occ / 14, 0, .35); dark = np.clip(dark + .05, 0, .70)
seam = np.minimum(np.abs(A - 62 + .06 * V) + 1e3 * (V > 70), 99); 
pitch = 1.42; P = []; xs = np.arange(PX - 2, W, .5)
VV = V + .55 * z                                                                         # the threads of the weave, bent by the folds
for lev in np.arange(-20, 260, pitch):
    for c in measure.find_contours(VV, lev):
        c = c[::3]
        if len(c) < 6: continue
        yy, xx = c[:, 0], c[:, 1]; ins = mc(inside, [yy, xx], order=1); w = pitch * .94 * mc(dark, [yy, xx], order=1); w = np.where((ins > .5) & (w > .10), w, 0)
        tx, ty = np.gradient(xx), np.gradient(yy); l = np.hypot(tx, ty) + 1e-6; nxn, nyn = -ty / l, tx / l; i = 0
        while i < len(w):
            if w[i] <= 0: i += 1; continue
            j = i
            while j < len(w) and w[j] > 0: j += 1
            if j - i > 3:
                e = np.minimum(1, np.minimum(np.arange(j - i) + .3, np.arange(j - i)[::-1] + .3) / 3); h = w[i:j] * e / 2; ax, ay = (xx[i:j] + .5) / q, (yy[i:j] + .5) / q
                P.append('M' + ' '.join(f'{a:.2f},{b:.2f}' for a, b in zip(ax + nxn[i:j] * h, ay + nyn[i:j] * h)) + ' L' + ' '.join(f'{a:.2f},{b:.2f}' for a, b in zip((ax - nxn[i:j] * h)[::-1], (ay - nyn[i:j] * h)[::-1])) + 'Z')
            i = j
o.append(f'<path d="{"".join(P)}" fill="{INK}"/>')
def stroke(F, ok, w, dash=''):
    for c in measure.find_contours(F, 0):
        keep = mc(ok.astype(float), [c[:, 0], c[:, 1]], order=1) > .5; c2 = c[::3]; keep = keep[::3]; run = []
        for p, kk in list(zip(c2, keep)) + [(None, False)]:
            if kk: run.append(p)
            else:
                if len(run) > 4: o.append(f'<polyline points="{" ".join(f"{(p[1]+.5)/q:.2f},{(p[0]+.5)/q:.2f}" for p in run)}" fill="none" stroke="{INK}" stroke-width="{w}" {dash}/>')
                run = []
stroke(NK - 5.2, inside > 0, .45); stroke(CUFF - 5, (inside > .3) & (A > 80), .4, 'stroke-dasharray="1.5 .9"'); stroke(212 - V - 6, inside > .3, .4, 'stroke-dasharray="1.5 .9"'); stroke(A - 66 + .16 * np.clip(74 - V, 0, 99), (inside > .3) & (V < 73), .55)
o.append(f'<path d="{body}" fill="none" stroke="{INK}" stroke-width=".7" stroke-linejoin="round"/>')
# the bamboo, all the way down the page
r = np.random.default_rng(59); y = 4.0; pole = []; w = 3.0
x = lambda y: PX - 1.5 + 1.2 * math.sin(y / 95)
while y < H:
    ln = r.uniform(34, 47); y1 = min(H, y + ln); a, b = x(y), x(y1)
    pole.append(f'<path d="M{a-w+.5:.2f},{y+.6:.2f} Q{(a+b)/2-w+1.0:.2f},{(y+y1)/2:.2f} {b-w+.5:.2f},{y1:.2f} H{b+w-.5:.2f} Q{(a+b)/2+w-1.0:.2f},{(y+y1)/2:.2f} {a+w-.5:.2f},{y+.6:.2f} Z" fill="{WHITE}" stroke="{INK}" stroke-width=".55"/>')
    for f in (.35, .55, .72): pole.append(f'<path d="M{a+w*f:.2f},{y+2:.2f} Q{(a+b)/2+(w-.6)*f:.2f},{(y+y1)/2:.2f} {b+w*f:.2f},{y1-1.6:.2f}" fill="none" stroke="{INK}" stroke-width="{.22+f*.55:.2f}"/>')
    pole.append(f'<path d="M{a-w-.3:.2f},{y:.2f} q{w+.3:.2f},1.5 {2*w+.6:.2f},0 v1.5 q{-w-.3:.2f},1.5 {-2*w-.6:.2f},0 Z" fill="{WHITE}" stroke="{INK}" stroke-width=".55"/>'); y = y1
o += pole
for ty in (TOP + 48, TOP + 66, TOP + 203):                                                 # where it is tied on
    for k in range(4): o.append(f'<path d="M{x(ty)-w-1:.2f},{ty+k*1.1:.2f} q{w+1.5:.2f},1.9 {2*w+5:.2f},{.6-k*.5:.2f}" fill="none" stroke="{INK}" stroke-width=".7"/>')
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W:g} {H:g}"><rect width="{W:g}" height="{SKY:g}" fill="{RED}"/>' + ''.join(o) + '</svg>'); print(len(P), 'threads')
