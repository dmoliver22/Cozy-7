"""Issue 009: the strip of kanga along the foot of the nine story pages. PAT chooses the pattern, SAY the Swahili saying, ENG
its meaning. Every pattern is the paper's own and is made from something on its page: a chain (2), a giraffe's six-sided
patches (4), ripples on a lake (5), washing on a line (6), lamps lit and unlit (7), a mountain ridge (10), papers (11),
grains of rice (12), the lanes of a track (13). No design here is copied from a real cloth.
A kanga has a border (pindo), a field (mji) and a saying (jina) in a panel; the strip keeps the border and the panel.
Usage: PAT=chain SAY="..." ENG="..." kanga.py out.svg (SIZE=312x16)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, PINK
from typeset import width
W, H, o = start('312x16'); del o[2]
PAT, SAY, ENG = os.environ.get('PAT', 'chain'), os.environ.get('SAY', ''), os.environ.get('ENG', '')
B = 1.5                                                    # the black bars, top and bottom
o.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
o.append(f'<rect y="{B}" width="{W}" height="{H-2*B}" fill="{RED}"/>')
# a row of small white teeth on each bar
n = 156; s = W / n
for y0, d in ((B, 1), (H - B, -1)):
    o.append(f'<path d="' + ' '.join(f'M{i*s:.2f},{y0} l{s/2:.3f},{0.95*d} l{s/2:.3f},{-0.95*d} Z' for i in range(n)) + f'" fill="{INK}"/>')
sz = 5.0; ls = 0.35
w1 = width(SAY, sz, 'Oswald', 700) + ls * len(SAY); w2 = width(ENG, 3.2, 'Newsreader', 400, True)
while w1 > 200: sz -= 0.1; w1 = width(SAY, sz, 'Oswald', 700) + ls * len(SAY)
pw = max(w1, w2) + 16; px = (W - pw) / 2; x0, x1 = px - 3.0, px + pw + 3.0      # the panel, and where the pattern stops
Y0, Y1 = B + 1.1, H - B - 1.1; cy = H / 2; h = Y1 - Y0
o.append(f'<defs><clipPath id="f"><rect x="0" y="{Y0-0.6}" width="{x0-0.8:.2f}" height="{h+1.2}"/><rect x="{x1+0.8:.2f}" y="{Y0-0.6}" width="{W-x1:.2f}" height="{h+1.2}"/></clipPath></defs><g clip-path="url(#f)">')
C = '#fff'
def both(step, first=0.0):
    k = 0
    while first + k * step < W: yield first + k * step; k += 1
if PAT == 'chain':
    for i, x in enumerate(both(9.6, 1)):
        o.append(f'<rect x="{x}" y="{cy-2.6}" width="11" height="5.2" rx="2.6" fill="none" stroke="{C}" stroke-width="1.5"/>')
        o.append(f'<rect x="{x+7.6}" y="{cy-0.75}" width="5" height="1.5" rx="0.75" fill="{INK}"/>')
elif PAT == 'hex':
    r = 2.55; dx = math.sqrt(3) * r + 0.65; dy = 1.5 * r + 0.55
    for j in range(-1, 4):
        for x in both(dx, (dx / 2 if j % 2 else 0) - dx):
            y = Y0 + 1.0 + j * dy; k = 0.90 + 0.10 * math.sin(x * 1.7 + j)
            o.append(f'<polygon points="{P([(x + r*k*math.sin(math.radians(60*a)), y + r*k*math.cos(math.radians(60*a))) for a in range(6)])}" fill="{INK if (int(x*7)*31+j*17)%7==0 else C}"/>')
elif PAT == 'ripple':
    for i, x in enumerate(both(15.6, 3)):
        for r in (1.0, 2.5, 4.0, 5.5, 7.0):
            o.append(f'<circle cx="{x}" cy="{cy + (2.4 if i%2 else -2.4)}" r="{r}" fill="{INK if r == 1.0 else "none"}" stroke="{C}" stroke-width="0.6"/>')
elif PAT == 'line':                                        # washing: small cloths, white and black, pegged on a line
    for i, x in enumerate(both(8.6, 1.2)):
        y = cy - 2.7; f, g = (C, INK) if i % 2 == 0 else (INK, C)
        o.append(f'<path d="M{x},{y} h6.8 v5.9 q-0.85,0.9 -1.7,0 t-1.7,0 t-1.7,0 t-1.7,0 Z" fill="{f}"/><rect x="{x+1.2}" y="{y+1.2}" width="4.4" height="2.9" fill="none" stroke="{g}" stroke-width="0.6"/>')
        for q in (0.9, 5.9): o.append(f'<line x1="{x+q}" y1="{y-1.2}" x2="{x+q}" y2="{y+0.9}" stroke="{C}" stroke-width="0.8"/>')
    o.append(f'<line x1="0" y1="{cy-2.9}" x2="{W}" y2="{cy-2.9}" stroke="{C}" stroke-width="0.35"/>')
elif PAT == 'lamps':
    for i, x in enumerate(both(11.0, 4)):
        lit = i % 2 == 0
        o.append(f'<circle cx="{x}" cy="{cy}" r="2.0" fill="{C if lit else INK}" stroke="{C}" stroke-width="0.5"/>')
        if lit:
            for a in range(12):
                q = math.radians(30 * a); o.append(f'<line x1="{x+2.9*math.cos(q):.2f}" y1="{cy+2.9*math.sin(q):.2f}" x2="{x+4.7*math.cos(q):.2f}" y2="{cy+4.7*math.sin(q):.2f}" stroke="{C}" stroke-width="0.6"/>')
elif PAT == 'ridge':
    for k, (amp, col, off) in enumerate(((h, C, 0), (h * 0.62, INK, 0), (h * 0.30, C, 0))):
        for x in both(13.0, -3):
            o.append(f'<path d="M{x},{Y1+0.2} l6.5,{-amp} l6.5,{amp} Z" fill="{col}"/>' if k else f'<path d="M{x},{Y1+0.2} l6.5,{-amp} l6.5,{amp} Z" fill="{col}"/>')
elif PAT == 'papers':
    for i, x in enumerate(both(9.2, 1.4)):
        d = -8 if i % 3 == 0 else 5 if i % 3 == 1 else 0; m = x + 3.4
        o.append(f'<g transform="rotate({d} {m} {cy})"><path d="M{x},{cy-4.3} h5.0 l1.8,1.8 v6.8 h-6.8 Z" fill="{C}"/><path d="M{x+5.0},{cy-4.3} v1.8 h1.8 Z" fill="{INK}"/>'
                 + ''.join(f'<line x1="{x+1.1}" y1="{cy-1.2+k*1.35:.2f}" x2="{x+(5.7 if k<3 else 3.6)}" y2="{cy-1.2+k*1.35:.2f}" stroke="{INK}" stroke-width="0.35"/>' for k in range(4)) + '</g>')
elif PAT == 'rice':
    for j in range(5):
        for i, x in enumerate(both(5.2, 1.2 + (2.6 if j % 2 else 0))):
            y = Y0 + 1.2 + j * (h - 2.4) / 4; a = 35 if (i + j) % 2 else -35
            o.append(f'<ellipse cx="{x}" cy="{y:.2f}" rx="1.55" ry="0.55" transform="rotate({a} {x} {y:.2f})" fill="{C}"/>')
elif PAT == 'lanes':
    for r in range(8):
        y = Y0 + 0.5 + r * (h - 1.0) / 7
        o.append(f'<line x1="0" y1="{y:.2f}" x2="{W}" y2="{y:.2f}" stroke="{C}" stroke-width="0.45"/>')
    for i in range(1, 7):                                   # six runners' dashes: his six races
        y = Y0 + 0.5 + (i - 0.5) * (h - 1.0) / 7
        for x in both(26.0, i * 7.3 % 26): o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{x+7:.2f}" y2="{y:.2f}" stroke="{INK}" stroke-width="0.75" stroke-linecap="butt"/>')
o.append('</g>')
o.append(f'<rect x="{x0:.2f}" y="{B}" width="{x1-x0:.2f}" height="{H-2*B}" fill="{INK}"/><rect x="{x0+0.9:.2f}" y="{B+0.2}" width="{x1-x0-1.8:.2f}" height="{H-2*B-0.4}" fill="{CRUMB}"/>')
text(o, W / 2, cy + (0.6 if ENG else 1.8), SAY, sz, 'middle', 'Oswald', 600, INK, ls=ls)
if ENG: text(o, W / 2, cy + 4.7, ENG, 3.2, 'middle', 'Newsreader', 400, RED, True)
finish(o, sys.argv[1], 'kanga ' + PAT)
