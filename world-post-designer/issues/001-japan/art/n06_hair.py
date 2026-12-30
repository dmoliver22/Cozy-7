"""Page 6: the hair she cut off, tied with a red cord. Drawn by us.   python3 -I n06_hair.py <images>   1 mm = 12 px, drawn three times as large"""
import sys, math, numpy as np
from PIL import Image, ImageDraw
O = sys.argv[1]; W, H, Q = 100, 374, 12; S = Q * 3
rng = np.random.default_rng(1850); cord = Image.new('L', (W * S, H * S), 0); dc = ImageDraw.Draw(cord); im = Image.new('L', (W * S, H * S), 255); d = ImageDraw.Draw(im)
T = np.linspace(0, 1, 260); TIE = .085
sm = lambda a, b, x: np.clip((x - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((x - a) / (b - a), 0, 1))
cen = 50 + 7.5 * np.sin(T * 5.4 + .5) * sm(.05, .4, T) - 4 * sm(.75, 1, T)
wid = np.interp(T, [0, .03, TIE - .008, TIE + .008, .16, .30, .46, .64, .80, .92, 1], [14, 11.5, 8.2, 8.2, 15, 22, 25, 23.5, 18, 11, 6])
k = np.ones(9) / 9; wid = np.convolve(np.pad(wid, 4, 'edge'), k, 'valid')
def strand(u, t0, t1, w, tone, wob=.05, ph=None):
    ph = rng.uniform(0, 6.28) if ph is None else ph; m = (T >= t0) & (T <= t1); t = T[m]
    if len(t) < 6: return
    x = cen[m] + wid[m] * (u + wob * np.sin(t * rng.uniform(5, 13) + ph) * sm(TIE, TIE + .1, t)); y = t * H
    s = np.linspace(0, 1, len(t)); hw = w / 2 * np.minimum(1, np.minimum(s * 14, (1 - s) * 9))
    d.polygon([(a * S, b * S) for a, b in zip(x - hw, y)] + [(a * S, b * S) for a, b in zip((x + hw)[::-1], y[::-1])], fill=tone)
for u in np.linspace(-1, 1, 420):                                                         # the mass, its cut end at the top and its thin end at the bottom
    strand(u + rng.normal(0, .012), rng.uniform(0, .014), rng.uniform(.80, .985) if abs(u) > .25 else rng.uniform(.9, 1), rng.uniform(.34, .62), 0, .05)
for _ in range(26): strand(rng.choice([-1, 1]) * rng.uniform(1.0, 1.10), rng.uniform(.10, .3), rng.uniform(.6, .97), .2, 0, .07)      # a few that got away
for u in np.linspace(-.97, .97, 230):                                                     # the shine, three soft bands across the fall
    for c0, ln, dens in ((.055, .05, .5), (.25, .13, .85), (.55, .14, .8), (.80, .09, .55)):
        if rng.random() > dens: continue
        c = c0 + .035 * math.cos(u * 2.6) + rng.normal(0, .012); l = ln * rng.uniform(.35, 1) * (1 - .45 * abs(u)); a, b = max(c - l / 2, .012), c + l / 2
        if a < TIE + .02 and b > TIE - .02: a, b = (a, TIE - .022) if c0 < TIE else (TIE + .022, b)
        strand(u, a, b, rng.uniform(.07, .17), 255, .05)
for i in range(7):                                                                        # the paper cord that ties it
    y = TIE * H - 4.6 + i * 1.5; c = float(np.interp(TIE, T, cen)); d.rounded_rectangle(((c - 9.2) * S, y * S, (c + 9.2) * S, (y + 1.32) * S), radius=.66 * S, fill=255, outline=255, width=int(.22 * S)); dc.rounded_rectangle(((c - 9) * S, (y + .1) * S, (c + 9) * S, (y + 1.22) * S), radius=.56 * S, fill=255)
c = float(np.interp(TIE, T, cen)); y = TIE * H + .6
for s, ln in ((-1, 25), (1, 21)):
    p = [(c + s * (7 + 9 * math.sin(q * 1.5)), y + q * ln) for q in np.linspace(0, 1, 40)]
    d.line([(a * S, b * S) for a, b in p], fill=255, width=int(1.7 * S), joint='curve'); dc.line([(a * S, b * S) for a, b in p], fill=255, width=int(1.2 * S), joint='curve')
im = im.resize((W * Q, H * Q), Image.LANCZOS); a = np.asarray(im, 'float32')[..., None] / 255
K, C = np.array((20, 18, 17), 'float32'), np.array((255, 255, 255), 'float32')
m = np.asarray(cord.resize((W * Q, H * Q), Image.LANCZOS), 'float32')[..., None] / 255
Image.fromarray((((K + (C - K) * a) * (1 - m)) + np.array((181, 18, 27), 'float32') * m).clip(0, 255).astype('uint8')).quantize(48, dither=Image.Dither.NONE).save(O + '/n06-hair.png', optimize=True)
