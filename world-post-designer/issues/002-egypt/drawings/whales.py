"""Two whales of Wadi al-Hitan drawn to scale: Basilosaurus isis (about 16 m) and Dorudon atrox (about 5 m), with a person and the 35 cm hind leg. 101.33 x 100 mm.
python3 -I whales.py out.svg"""
import sys, math
W, H = 101.33, 100.0
INK = '#1d1b18'; RED = '#B5121B'; SOFT = '#6b665c'; PALE = '#b9b3a6'; SAND = '#f3eee2'
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Newsreader" fill="{INK}" stroke-linecap="round" stroke-linejoin="round">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>', f'<rect x="0.3" y="0.3" width="{W-0.6}" height="{H-0.6}" fill="none" stroke="{INK}" stroke-width="0.3"/>']
def t(x, y, s, size=2.4, anchor='start', fam='Newsreader', weight=400, fill=INK, italic=False, ls=0):
    st = ' font-style="italic"' if italic else ''
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" font-family="{fam}" font-weight="{weight}" fill="{fill}" letter-spacing="{ls}"{st}>{s}</text>')
S = 90.0 / 16.0            # mm per metre: a 16 m whale spans 90 mm
def skeleton(x0, y0, L, scale=1.0, nverts=None, label=None):
    """A stylised skeleton seen from the side, head to the left: skull, jaw with teeth, vertebrae, ribs, a flipper, a tiny hind limb."""
    s = S * scale; Lm = L * s
    skull = 0.11 * Lm; depth = 0.075 * Lm
    # skull: long low wedge, eye, and a toothed jaw line
    o.append(f'<path d="M{x0:.2f},{y0:.2f} q{skull*0.5:.2f},{-depth*0.9:.2f} {skull:.2f},{-depth*0.55:.2f} l{skull*0.08:.2f},{depth*0.55:.2f} l{-skull*0.12:.2f},{depth*0.5:.2f} q{-skull*0.5:.2f},{depth*0.35:.2f} {-skull*0.96:.2f},{-depth*0.5:.2f}z" fill="#fff" stroke="{INK}" stroke-width="0.3"/>')
    for k in range(9):
        tx = x0 + skull * (0.12 + k * 0.09)
        o.append(f'<path d="M{tx:.2f},{y0+depth*0.02:.2f} l0.35,{depth*0.22:.2f} l0.35,{-depth*0.22:.2f}" fill="none" stroke="{INK}" stroke-width="0.22"/>')
    o.append(f'<circle cx="{x0+skull*0.88:.2f}" cy="{y0-depth*0.3:.2f}" r="{depth*0.1:.2f}" fill="{INK}"/>')
    # vertebral column: blocks shrinking toward the tail; the body of Basilosaurus is famously long and low
    n = nverts or int(L * 4)
    x = x0 + skull * 1.05; xend = x0 + Lm
    seg = (xend - x) / n
    for i in range(n):
        f = i / n
        h = depth * (0.55 if f < 0.55 else 0.55 * (1 - (f - 0.55) / 0.45) + 0.08)
        yy = y0 - depth * 0.28 + math.sin(f * math.pi * 1.1) * depth * 0.18
        o.append(f'<rect x="{x+i*seg+seg*0.08:.2f}" y="{yy-h/2:.2f}" width="{seg*0.84:.2f}" height="{h:.2f}" rx="{seg*0.15:.2f}" fill="#fff" stroke="{INK}" stroke-width="0.25"/>')
        if 0.02 < f < 0.42:   # ribs under the forward vertebrae
            rx = x + i * seg + seg * 0.5; top = yy + h / 2
            o.append(f'<path d="M{rx:.2f},{top:.2f} q{-depth*0.15:.2f},{depth*0.9:.2f} {-depth*0.55:.2f},{depth*1.25:.2f}" fill="none" stroke="{INK}" stroke-width="0.25"/>')
    # a fore flipper: humerus, radius and ulna, a fan of finger bones
    fx = x + seg * (n * 0.08); fy = y0 + depth * 0.95
    o.append(f'<path d="M{fx:.2f},{fy-depth*0.5:.2f} l{-depth*0.25:.2f},{depth*0.7:.2f} l{-depth*0.3:.2f},{depth*0.6:.2f} m{depth*0.3:.2f},{-depth*0.6:.2f} l{-depth*0.1:.2f},{depth*0.65:.2f}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
    for k in range(4):
        o.append(f'<path d="M{fx-depth*0.5:.2f},{fy+depth*0.75:.2f} l{-depth*(0.55-k*0.12):.2f},{depth*(0.9+k*0.12):.2f}" fill="none" stroke="{INK}" stroke-width="0.22"/>')
    # the hind limb: a few bones, 35 cm on a 16 m animal, two-thirds of the way back
    hx = x + seg * (n * 0.62); hy = y0 + depth * 0.05
    hl = 0.35 * s * (L / 16)
    o.append(f'<path d="M{hx:.2f},{hy:.2f} l{hl*0.3:.2f},{hl*0.45:.2f} l{-hl*0.1:.2f},{hl*0.5:.2f} m0,0 l{hl*0.25:.2f},{hl*0.15:.2f} m{-hl*0.25:.2f},{-hl*0.15:.2f} l{-hl*0.1:.2f},{hl*0.25:.2f}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
    return hx, hy, hl, depth
# Basilosaurus, 16 m
hx, hy, hl, depth = skeleton(5.5, 34, 16)
t(5.5, 19.5, 'BASILOSAURUS ISIS', 3.4, 'start', 'Oswald', 500, ls=0.9)
t(5.5, 23.5, 'about 16 metres, the largest 18: a long, low body, more sea serpent than whale', 2.2, italic=True, fill=SOFT)
# magnifier on the hind limb
cx, cy, r = hx + 1.2, hy + 2.0, 3.2
o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r}" fill="none" stroke="{RED}" stroke-width="0.4"/>')
mx, my, mr = 80.0, 71.0, 11.0
o.append(f'<line x1="{cx+r*0.7:.2f}" y1="{cy+r*0.7:.2f}" x2="{mx-mr*0.7:.2f}" y2="{my-mr*0.7:.2f}" stroke="{RED}" stroke-width="0.3" stroke-dasharray="0.8 0.8"/>')
o.append(f'<circle cx="{mx}" cy="{my}" r="{mr}" fill="#fff" stroke="{RED}" stroke-width="0.4"/>')
# enlarged limb: femur, tibia-fibula, tarsals, three toes
g = 6.0  # mm per 10 cm in the magnifier (so 35 cm = 21 mm)
fx, fy = mx - 3.5, my - 9.0
o.append(f'<g fill="#fff" stroke="{INK}" stroke-width="0.35"><ellipse cx="{fx:.2f}" cy="{fy+3.2:.2f}" rx="1.3" ry="3.4" transform="rotate(-20 {fx:.2f} {fy+3.2:.2f})"/>'
         f'<ellipse cx="{fx+2.0:.2f}" cy="{fy+9.6:.2f}" rx="1.0" ry="3.1" transform="rotate(-12 {fx+2.0:.2f} {fy+9.6:.2f})"/><ellipse cx="{fx+3.4:.2f}" cy="{fy+9.2:.2f}" rx="0.7" ry="2.8" transform="rotate(-12 {fx+3.4:.2f} {fy+9.2:.2f})"/>'
         f'<circle cx="{fx+3.0:.2f}" cy="{fy+13.0:.2f}" r="0.9"/><circle cx="{fx+4.6:.2f}" cy="{fy+13.4:.2f}" r="0.8"/>'
         f'<path d="M{fx+3.0:.2f},{fy+13.9:.2f} l-0.6,3.4 M{fx+4.3:.2f},{fy+14.2:.2f} l0.4,3.6 M{fx+5.4:.2f},{fy+13.9:.2f} l1.6,3.0" fill="none"/></g>')
o.append(f'<line x1="{mx+6.5:.2f}" y1="{my-10.5:.2f}" x2="{mx+6.5:.2f}" y2="{my+10.5:.2f}" stroke="{RED}" stroke-width="0.3"/>')
t(mx + 7.5, my + 0.8, '35 cm', 2.2, 'start', 'Oswald', 500, RED)
t(mx, my + mr + 3.6, 'the hind leg, with knee, ankle and toes', 2.0, 'middle', italic=True, fill=SOFT)
t(mx, my + mr + 6.4, 'found in 1989; of no use for walking', 2.0, 'middle', italic=True, fill=SOFT)
# Dorudon, 5 m, and a person 1.7 m
skeleton(5.5, 62, 5, nverts=24)
t(5.5, 50.5, 'DORUDON ATROX', 3.0, 'start', 'Oswald', 500, ls=0.8)
t(5.5, 54.0, 'about 5 metres; the commoner whale of the valley, and Basilosaurus’s prey', 2.2, italic=True, fill=SOFT)
px, py = 52.0, 76.0; ph = 1.7 * S
o.append(f'<circle cx="{px}" cy="{py-ph+1.0:.2f}" r="1.0" fill="none" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<path d="M{px},{py-ph+2.0:.2f} v{ph*0.42:.2f} M{px-1.8},{py-ph+4.2:.2f} h3.6 M{px},{py-ph*0.56:.2f} l-1.4,{ph*0.56:.2f} M{px},{py-ph*0.56:.2f} l1.4,{ph*0.56:.2f}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
t(px, py + 3.0, 'a person, 1.7 m', 2.0, 'middle', italic=True, fill=SOFT)
# scale bar
bx, by = 5.5, 85.0
for i in range(4):
    o.append(f'<rect x="{bx+i*2*S:.2f}" y="{by}" width="{2*S:.2f}" height="1.2" fill="{INK if i%2==0 else "#fff"}" stroke="{INK}" stroke-width="0.25"/>')
    t(bx + i * 2 * S, by - 1.2, str(i * 2), 2.0, 'middle', 'Oswald')
t(bx + 8 * S, by - 1.2, '8 metres', 2.0, 'middle', 'Oswald')
t(W - 4, 93.4, 'Both lie in the late Eocene rocks of Wadi al-Hitan, about 40 million years old.', 2.0, 'end', italic=True, fill=SOFT)
t(W - 4, 96.4, 'Lengths after Voss and others (2019); the hind limb after Gingerich, Smith and Simons (1990). Skeletons simplified.', 1.8, 'end', italic=True, fill=PALE)
o.append('</svg>')
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(o)); print('whales ok')
