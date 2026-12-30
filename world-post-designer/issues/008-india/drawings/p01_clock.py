"""Issue 008 · page 1: the clock at half a minute to twelve, and the order of the night of 14–15 August 1947.
The order is the record's (Constituent Assembly Debates vol. V, 14 August 1947, pp. 1–11; V1 read the 1997 reprint's page images).
The record gives only three times: 11 p.m., "half a minute to 12" and midnight; the list says so, and the clock shows only the half minute."""
import math, sys
from common import *

W, H, o = start('206.67x168.5')
o[2] = ''  # no outer frame: the page's own rule frames it

# --- the clock -------------------------------------------------------------------------------
cx, cy, R = 68.5, 84.5, 64.0
o.append(f'<circle cx="{cx}" cy="{cy}" r="{R + 3.2}" fill="{CLAY}" stroke="{INK}" stroke-width="0.7"/>')
o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{CRUMB}" stroke="{INK}" stroke-width="0.45"/>')
o.append(f'<circle cx="{cx}" cy="{cy}" r="{R - 9.5}" fill="none" stroke="{PALE}" stroke-width="0.25"/>')
# minute ticks
for m in range(60):
    a = math.radians(m * 6)
    r0 = R - (5.2 if m % 5 == 0 else 2.6)
    x0, y0 = cx + r0 * math.sin(a), cy - r0 * math.cos(a)
    x1, y1 = cx + (R - 0.9) * math.sin(a), cy - (R - 0.9) * math.cos(a)
    o.append(f'<line x1="{x0:.2f}" y1="{y0:.2f}" x2="{x1:.2f}" y2="{y1:.2f}" stroke="{INK}" stroke-width="{0.75 if m % 5 == 0 else 0.3}"/>')
# the last half minute, shaded: from 59.5 to 60 minutes
a0, a1 = math.radians(59.5 * 6), math.radians(360)
rr = R - 0.9
o.append(f'<path d="M{cx:.2f},{cy:.2f} L{cx + rr*math.sin(a0):.2f},{cy - rr*math.cos(a0):.2f} A{rr},{rr} 0 0 1 {cx + rr*math.sin(a1):.2f},{cy - rr*math.cos(a1):.2f} Z" fill="{PINK}" stroke="none"/>')
# numerals
ROM = ['XII', 'I', 'II', 'III', 'IIII', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI']
for h, s in enumerate(ROM):
    a = math.radians(h * 30)
    rn = R - 14.5
    x, y = cx + rn * math.sin(a), cy - rn * math.cos(a)
    text(o, x, y + 3.0, s, 8.0, 'middle', fill=INK, weight=500)
# the place and date, split either side of where the second hand passes
text(o, cx - 2.2, cy + 22, 'NEW', 2.7, 'end', fam='Oswald', weight=600, fill=SOFT, ls=0.6)
text(o, cx + 2.2, cy + 22, 'DELHI', 2.7, 'start', fam='Oswald', weight=600, fill=SOFT, ls=0.6)
text(o, cx - 2.2, cy + 26.4, '14 AUGUST', 2.7, 'end', fam='Oswald', weight=600, fill=SOFT, ls=0.6)
text(o, cx + 2.2, cy + 26.4, '1947', 2.7, 'start', fam='Oswald', weight=600, fill=SOFT, ls=0.6)

def hand(angle_deg, length, tail, width, colour, tip=2.0):
    a = math.radians(angle_deg)
    ux, uy = math.sin(a), -math.cos(a); px, py = -uy, ux
    pts = [(cx - tail * ux + width * px, cy - tail * uy + width * py),
           (cx + (length - tip) * ux + width * 0.55 * px, cy + (length - tip) * uy + width * 0.55 * py),
           (cx + length * ux, cy + length * uy),
           (cx + (length - tip) * ux - width * 0.55 * px, cy + (length - tip) * uy - width * 0.55 * py),
           (cx - tail * ux - width * px, cy - tail * uy - width * py)]
    o.append(f'<polygon points="{P(pts)}" fill="{colour}" stroke="{colour}" stroke-width="0.2"/>')

# 11 h 59 min 30 s
sec = 30; mn = 59 + sec / 60; hr = 11 + mn / 60
hand(hr * 30, R - 30, 7, 2.2, INK, 5)
hand(mn * 6, R - 8, 9, 1.35, INK, 4)
# second hand: a thin red line with a counterweight
a = math.radians(sec * 6)
o.append(f'<line x1="{cx - 14*math.sin(a):.2f}" y1="{cy + 14*math.cos(a):.2f}" x2="{cx + (R-4)*math.sin(a):.2f}" y2="{cy - (R-4)*math.cos(a):.2f}" stroke="{RED}" stroke-width="0.55"/>')
o.append(f'<circle cx="{cx - 11*math.sin(a):.2f}" cy="{cy + 11*math.cos(a):.2f}" r="1.9" fill="{RED}"/>')
o.append(f'<circle cx="{cx}" cy="{cy}" r="2.6" fill="{INK}"/><circle cx="{cx}" cy="{cy}" r="1.1" fill="{RED}"/>')

# label on the shaded half minute
text(o, cx, 6.2, '“It is just half a minute to 12.', 3.7, 'middle', italic=True)
text(o, cx, 10.9, 'I am expecting the clock to strike 12.”', 3.7, 'middle', italic=True)
text(o, cx, cy + R + 8.2, 'The hands at half a minute to midnight. The shaded sliver is the half minute.', 2.7, 'middle', italic=True, fill=SOFT)

# --- the order of the night ------------------------------------------------------------------
lx = 141.5; ly = 6.6; lw = W - lx - 1
text(o, lx, ly, 'THE ORDER OF THE NIGHT', 3.0, 'start', fam='Oswald', weight=700, fill=RED, ls=0.5)
text(o, lx, ly + 4.6, 'From the Assembly’s own record', 2.8, 'start', italic=True, fill=SOFT)
o.append(f'<line x1="{lx}" y1="{ly + 7}" x2="{W - 1}" y2="{ly + 7}" stroke="{INK}" stroke-width="0.3"/>')
ITEMS = [  # (time or '', lines, is_time)
    ('11 p.m.', ['The first verse of Vande Mataram,', 'sung by Sucheta Kripalani']),
    ('', ['The President’s address']),
    ('', ['Two minutes’ silence for those', 'who died for freedom']),
    ('', ['Nehru moves the pledge, in', 'Hindustani and then in English']),
    ('', ['Chaudhari Khaliquzzaman seconds it']),
    ('', ['Dr S. Radhakrishnan speaks']),
    ('', ['The vote: “Aye”']),
    ('½ minute to 12', ['The President waits for the clock']),
    ('Midnight', ['All stand and take the pledge,', 'sentence by sentence']),
    ('', ['A message to Lord Mountbatten']),
    ('', ['The flag, from the women of India']),
    ('', ['A poem from China’s ambassador']),
    ('', ['Songs: Sare Jahan Se Achcha', 'and Jana Gana Mana']),
    ('', ['The House rises until ten']),
]
y = ly + 13.2
line_at = len(o)
dot_x = lx + 2.2
first_y = y - 1.1
for t, lines, in ITEMS:
    is_t = bool(t)
    if is_t:
        text(o, lx + 6, y, t.upper(), 2.75, 'start', fam='Oswald', weight=700, fill=RED, ls=0.35)
        y += 4.1
    o.append(f'<circle cx="{dot_x}" cy="{y - 1.05:.2f}" r="{1.25 if is_t else 0.85}" fill="{RED if is_t else INK}"/>')
    for i, ln in enumerate(lines):
        text(o, lx + 6, y, ln, 3.2, 'start', fill=INK)
        y += 4.15
    y += 2.1
last_y = y - 2.1 - 4.15 - 1.05
o.insert(line_at, f'<line x1="{dot_x}" y1="{first_y:.2f}" x2="{dot_x}" y2="{last_y + 1:.2f}" stroke="{PALE}" stroke-width="0.35"/>')
y += 1.2
o.append(f'<line x1="{lx}" y1="{y - 3:.2f}" x2="{W - 1}" y2="{y - 3:.2f}" stroke="{INK}" stroke-width="0.2"/>')
for ln in ['The record gives only three times:', 'eleven at night, half a minute to', 'twelve, and midnight. The rest is', 'shown in order, not to the minute.']:
    text(o, lx, y + 0.6, ln, 2.75, 'start', italic=True, fill=SOFT); y += 3.6
print('list ends at', round(y, 1), 'of', H, file=sys.stderr)
finish(o, sys.argv[1], 'p01_clock')
