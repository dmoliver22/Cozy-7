"""Issue 009 page 5: Mtoto in the grave, from above. Solid: what the bones show (on the right side, knees drawn up, the head turned; a roughly round
pit). Dotted: what is worked out from them (a wrapping; something soft under the head). Max Planck Institute, 5 May 2021; Armitage, The Conversation,
the same week [both read]. No scale and no north: neither was read. A closed eye and an ear, no other face. Usage: p05_grave.py out.svg (SIZE=136x198)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL
import random
W, H, o = start('136x198'); del o[2]
o.append(f'<rect x="-1" y="-1" width="{W+2}" height="{H+2}" fill="{INK}"/>')
q = random.Random(78); cx, cy = 68, 82
o.append('<g transform="translate(68 99) scale(1.12) translate(-68 -82)">')
def blob(r, wob, seed, n=40):
    g = random.Random(seed); ph = [(g.uniform(0, 6.3), g.uniform(0.3, 1)) for _ in range(5)]
    pts = [(cx + (r + wob * sum(a * math.sin((j + 2) * t + p) for j, (p, a) in enumerate(ph)) / 2) * math.cos(t), cy + (r + wob * sum(a * math.sin((j + 2) * t + p) for j, (p, a) in enumerate(ph)) / 2) * math.sin(t)) for t in (2 * math.pi * i / n for i in range(n))]
    d = f'M{(pts[-1][0]+pts[0][0])/2:.2f},{(pts[-1][1]+pts[0][1])/2:.2f}'
    for i in range(n): a, b = pts[i], pts[(i + 1) % n]; d += f' Q{a[0]:.2f},{a[1]:.2f} {(a[0]+b[0])/2:.2f},{(a[1]+b[1])/2:.2f}'
    return d + ' Z'
o.append(f'<path d="{blob(58, 1.6, 5)}" fill="{SOFT}"/><path d="{blob(54.5, 1.4, 5)}" fill="{GRAVEL}"/>')
for _ in range(420):                                       # the earth of the pit: another colour, and grainy
    t, r = q.uniform(0, 6.283), 53 * math.sqrt(q.random()); o.append(f'<circle cx="{cx+r*math.cos(t):.1f}" cy="{cy+r*math.sin(t):.1f}" r="{q.uniform(0.15, 0.5):.2f}" fill="{q.choice((PALE, PALE, CLAY))}"/>')
# the soft thing under the head, and the wrapping: dotted. The body: one closed shape, because hands and feet were not described
o.append(f'<ellipse cx="66" cy="55" rx="25" ry="16" transform="rotate(-8 66 55)" fill="{SAND}" fill-opacity="0.75" stroke="{INK}" stroke-width="0.7" stroke-dasharray="0.1 2.0"/>')
o.append(f'<path d="M70,62 C90,58 110,71 112,95 C113,116 102,131 84,132 C74,133 64,134.5 55,132 C47,129 46,121 48,116 C43,108 36,99 35,89 C34,79 42,73 51,74 C56,71 58,68 60,64 Z" fill="{SAND}" fill-opacity="0.6" stroke="{INK}" stroke-width="0.7" stroke-dasharray="0.1 2.0"/>')
o.append(f'<path d="M69,65 C86,62 105,73 107,95 C108,112 98,126 82,127 C74,128 66,129.5 58,127.5 C52,125.5 51.5,120 53,115 C48,107 41,99 40,90 C39,82 46,77.5 54,79 C59,76 61,71 62,66 Z" fill="{CRUMB}" stroke="{INK}" stroke-width="0.8"/>')
for d, w in (('M89,119 C76,112 58,98 47,84', 0.55), ('M45,92 C51,102 58,113 66,121', 0.55), ('M80,69 C84,80 78,90 63,90', 0.55), ('M93,75 C97,86 97,98 91,109', 0.35), ('M99,82 C102,92 101,102 96,112', 0.35), ('M60,127.6 C66,125 72,122.5 79,121.5', 0.35)):
    o.append(f'<path d="{d}" fill="none" stroke="{SOFT}" stroke-width="{w}"/>')
o.append(f'<g transform="rotate(-16 66 54)"><ellipse cx="66" cy="54" rx="15.8" ry="13.2" fill="{CRUMB}" stroke="{INK}" stroke-width="0.8"/><path d="M72.4,54.2 c2.0,-1.6 3.8,0.2 3.0,2.0 c-0.5,1.1 -1.5,1.5 -2.4,1.3" fill="none" stroke="{SOFT}" stroke-width="0.55"/>'
         f'<path d="M57.2,55.4 c1.4,1.5 3.6,1.6 5.2,0.2" fill="none" stroke="{INK}" stroke-width="0.6"/></g>')
o.append('</g>')
def lab(x, y, lines, to, anchor='start'):
    o.append(f'<path d="M{to[0]},{to[1]} L{to[2]},{to[3]}" stroke="{RED}" stroke-width="0.6" fill="none"/><circle cx="{to[0]}" cy="{to[1]}" r="0.9" fill="{RED}"/>')
    for i, t in enumerate(lines): text(o, x, y + 4.7 * i, t, 3.9, anchor, 'Newsreader', 400, '#fff')
lab(5, 9, ('Something soft was', 'under the head, probably.', 'The head had turned.'), (44.5, 60, 30, 21))
lab(131, 9, ('The body lay on', 'its right side.'), (90.4, 90, 112, 16.5), 'end')
lab(5, 175, ('The knees had been', 'drawn up to the chest.'), (42.2, 109, 22, 170))
lab(131, 175, ('The body was wrapped,', 'or the earth was', 'packed tightly.'), (103.8, 148.2, 113, 170), 'end')
o.append(f'<line x1="5" y1="192" x2="16" y2="192" stroke="#fff" stroke-width="0.8" stroke-dasharray="0.1 2.0"/>'); text(o, 19, 193.2, 'dotted: worked out from the way the bones lay', 3.4, 'start', 'Newsreader', 400, CLAY, True)
finish(o, sys.argv[1], 'grave')
