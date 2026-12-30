"""Issue 009 page 5: Mtoto in the grave, from above. Solid: what the bones show (on the right side, knees drawn up, the head turned; a roughly round
pit). Dotted: what is worked out from them (a wrapping; something soft under the head). Max Planck Institute, 5 May 2021; Armitage, The Conversation,
the same week [both read]. No scale and no north: neither was read. No face. Usage: p05_grave.py out.svg (SIZE=136x198)."""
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
# the soft thing under the head, and the wrapping: dotted
o.append(f'<ellipse cx="66" cy="54" rx="24" ry="15" transform="rotate(-8 66 54)" fill="{SAND}" fill-opacity="0.55" stroke="{INK}" stroke-width="0.7" stroke-dasharray="0.1 2.0"/>')
o.append(f'<path d="M72,68 C88,64 104,78 104,96 C104,114 92,126 76,126 C64,126 58,118 56,108 C52,102 46,96 47,86 C50,76 60,70 72,68 Z" fill="{SAND}" fill-opacity="0.55" stroke="{INK}" stroke-width="0.7" stroke-dasharray="0.1 2.0"/>')
def limb(d, w, col=CRUMB): o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w+1.0}"/><path d="{d}" fill="none" stroke="{col}" stroke-width="{w}"/>')
limb('M84,116 C72,114 60,106 50,98', 11)                    # the right thigh, underneath
limb('M50,98 C54,108 60,118 66,125', 8); limb('M66,125 C63,127 60.5,127.8 58,127.8', 5.2)
limb('M76,72 C90,76 97,90 90,107', 20)                      # the back
limb('M86,111 C74,108 60,99 46,88', 12.5)                   # the left thigh, on top
limb('M46,88 C52,99 58,110 65,117', 8.6); limb('M65,117 C62,119.6 59.5,120.6 56.5,121', 5.6)
o.append(f'<path d="M86,111 C74,108 60,99 46,88" fill="none" stroke="{CRUMB}" stroke-width="12.5"/><path d="M46,88 C52,99 58,110 65,117" fill="none" stroke="{CRUMB}" stroke-width="8.6"/>')
o.append(f'<path d="M76,72 C90,76 97,90 90,107" fill="none" stroke="{CRUMB}" stroke-width="20"/>')
o.append(f'<path d="M53,101.5 C60,106 68,110 78,113" fill="none" stroke="{INK}" stroke-width="0.5"/>')
limb('M80,76 C76,84 70,88 63,88', 7); limb('M63,88 C58,82 56,78 53,72', 5.8)
o.append(f'<path d="M80,76 C76,84 70,88 63,88" fill="none" stroke="{CRUMB}" stroke-width="7"/>')
o.append(f'<g transform="rotate(-16 66 54)"><ellipse cx="66" cy="54" rx="15.8" ry="13.2" fill="{CRUMB}" stroke="{INK}" stroke-width="0.5"/><path d="M72.4,54.2 c2.0,-1.6 3.8,0.2 3.0,2.0 c-0.5,1.1 -1.5,1.5 -2.4,1.3" fill="none" stroke="{SOFT}" stroke-width="0.45"/></g>')
o.append('</g>')
def lab(x, y, lines, to, anchor='start'):
    o.append(f'<path d="M{to[0]},{to[1]} L{to[2]},{to[3]}" stroke="{RED}" stroke-width="0.6" fill="none"/><circle cx="{to[0]}" cy="{to[1]}" r="0.9" fill="{RED}"/>')
    for i, t in enumerate(lines): text(o, x, y + 4.7 * i, t, 3.9, anchor, 'Newsreader', 400, '#fff')
lab(5, 9, ('Something soft was', 'under the head, probably.', 'The head had turned.'), (44.5, 60, 30, 21))
lab(131, 9, ('The body lay on', 'its right side.'), (90.4, 90, 112, 16.5), 'end')
lab(5, 175, ('The knees had been', 'drawn up to the chest.'), (42.2, 109, 22, 170))
lab(131, 175, ('The body was wrapped,', 'or the earth was', 'packed tightly.'), (105, 128, 113, 170), 'end')
o.append(f'<line x1="5" y1="192" x2="16" y2="192" stroke="#fff" stroke-width="0.8" stroke-dasharray="0.1 2.0"/>'); text(o, 19, 193.2, 'dotted: worked out from the way the bones lay', 3.4, 'start', 'Newsreader', 400, CLAY, True)
finish(o, sys.argv[1], 'grave')
