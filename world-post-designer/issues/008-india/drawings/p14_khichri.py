"""Issue 008 · page 14: Akbar's khichri as a sum. Equal heaps of rice, split dal and ghee, a little salt, seven dishes.
Source: Ain-i-Akbari, Ain 24, p. 59 (Blochmann, Calcutta 1873; page image seen in the checking round): "K'hichri. Rice,
split dal, and g'hí 5 s. of each; 1/3 s. salt: this gives seven dishes." The sér at about 600 g is our calculation from the
Ain's own figures (the sér of 30 dáms, Ain 51; the dám of 1 tolah 8 máshahs 7 surkhs; a tolah of 11.66 g): 609 g.
Usage: p14_khichri.py out.svg (SIZE=WxH in mm)."""
import os, math, random
from common import *

W, H, o = start('148x36')
o[2] = ''
random.seed(8)
text(o, 0.6, 3.6, 'AKBAR’S KHICHRI, AS ABU’L-FAZL GAVE IT', 3.0, 'start', 'Oswald', 600, INK, ls=0.3)
text(o, W - 0.6, 3.6, 'ONE SÉR ≈ 600 G', 3.0, 'end', 'Oswald', 500, SOFT, ls=0.3)
base = 24.5

def heap(cx, w, h, fill, edge, grain):
    """A mound: half an ellipse on the base line, with grains scattered inside."""
    o.append(f'<path d="M{cx - w / 2:.2f},{base} A{w / 2:.2f},{h:.2f} 0 0 1 {cx + w / 2:.2f},{base} Z" fill="{fill}" stroke="{edge}" stroke-width="0.3"/>')
    n = 0
    while n < 60:
        x = random.uniform(-1, 1); y = random.uniform(0, 1)
        if x * x + y * y > 0.86: continue
        gx, gy = cx + x * w / 2, base - y * h
        grain(gx, gy); n += 1

def rice(x, y):
    a = random.uniform(0, 180)
    o.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="0.75" ry="0.3" transform="rotate({a:.0f} {x:.2f} {y:.2f})" fill="#fff" stroke="{PALE}" stroke-width="0.12"/>')

def dal(x, y):
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.42" fill="{GRAVEL}" stroke="{SOFT}" stroke-width="0.1"/>')

def ghee_pot(cx, w, h):
    """A round clay pot (a handi) of ghee."""
    r = h * 0.55
    cy = base - r
    o.append(f'<ellipse cx="{cx:.2f}" cy="{cy:.2f}" rx="{w / 2:.2f}" ry="{r:.2f}" fill="{CLAY}" stroke="{INK}" stroke-width="0.3"/>')
    nw = w * 0.42
    o.append(f'<rect x="{cx - nw / 2:.2f}" y="{cy - r - 1.6:.2f}" width="{nw:.2f}" height="2.4" rx="0.5" fill="{CLAY}" stroke="{INK}" stroke-width="0.3"/>')
    o.append(f'<ellipse cx="{cx:.2f}" cy="{cy - r - 1.6:.2f}" rx="{nw / 2:.2f}" ry="0.6" fill="{SAND}" stroke="{INK}" stroke-width="0.25"/>')
    o.append(f'<path d="M{cx - w / 2 + 1.2:.2f},{cy - 1.0:.2f} Q{cx:.2f},{cy + 1.4:.2f} {cx + w / 2 - 1.2:.2f},{cy - 1.0:.2f}" fill="none" stroke="{SOFT}" stroke-width="0.25"/>')

def label(cx, top, bottom):
    text(o, cx, base + 4.3, top, 2.9, 'middle', 'Oswald', 600, INK, ls=0.2)
    text(o, cx, base + 7.6, bottom, 2.7, 'middle', 'Newsreader', 400, SOFT, italic=True)

def op(x, s):
    text(o, x, base - 4.0, s, 6.0, 'middle', 'Oswald', 500, RED)

xs = [13, 44, 75, 99]
heap(xs[0], 20, 12.5, SAND, PALE, rice); label(xs[0], 'RICE · 5 SÉR', 'about 3 kg')
op(28.5, '+')
heap(xs[1], 20, 12.5, CLAY, SOFT, dal); label(xs[1], 'SPLIT DAL · 5 SÉR', 'about 3 kg')
op(59.5, '+')
ghee_pot(xs[2], 17, 15.0); label(xs[2], 'GHEE · 5 SÉR', 'about 3 kg')
op(87.5, '+')
heap(xs[3], 6, 3.4, '#fff', PALE, lambda x, y: None); label(xs[3], 'SALT · 1/3 SÉR', 'about 200 g')
op(109, '=')
# seven dishes: two rows
bx0 = 116.5
for i in range(7):
    r, c = divmod(i, 4)
    x = bx0 + c * 7.6 + (3.8 if r == 1 else 0); y = base - 10.0 + r * 6.6
    o.append(f'<path d="M{x - 3:.2f},{y:.2f} Q{x:.2f},{y + 3.4:.2f} {x + 3:.2f},{y:.2f} Z" fill="#fff" stroke="{INK}" stroke-width="0.3"/>')
    o.append(f'<path d="M{x - 2.6:.2f},{y:.2f} Q{x:.2f},{y - 1.6:.2f} {x + 2.6:.2f},{y:.2f}" fill="{CLAY}" stroke="{SOFT}" stroke-width="0.2"/>')
label(bx0 + 11.4, 'SEVEN DISHES', 'about 1.3 kg each')
o.append(f'<line x1="0.6" y1="{base:.2f}" x2="{105:.2f}" y2="{base:.2f}" stroke="{INK}" stroke-width="0.35"/>')
finish(o, os.sys.argv[1], 'p14-khichri')
