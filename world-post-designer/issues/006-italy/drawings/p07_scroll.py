"""Page 7: how to read a Herculaneum scroll without opening it. Drawn for the issue; not to scale.
Facts (re-read at source, December 2026):
- scrollprize.org/firstletters (12 October 2023): scans in a particle accelerator from 2019, "3D CT-scans at resolutions as high as
  4 µm"; the segmentation team mapped the 3D structure and "virtually flattened" the papyrus; ink found by machine learning; the
  papyrologists read the word ΠΟΡΦΥΡΑϹ, "purple".
- scrollprize.org/firstscroll (25 June 2026): "scanned it with high-resolution X-rays, reconstructed the wound sheet inside the
  volume, flattened it into a readable surface, and used machine learning to bring out the faint traces of ancient ink"; ink
  "almost indistinguishable from the carbonized papyrus beneath it"; "Each reading was then examined and transcribed by
  papyrologists"; PHerc. 1667 read in full.
- scrollprize.org/grandprize (5 February 2024): 15 columns; scrollprize.org/winners: First Title Prize (May 2025), First Automated
  Segmentation (December 2024).
- Getty Museum, Buried by Vesuvius, gallery texts (2019): about 1,100 rolls found 1752-54; the three rolls shown measure 6-15.5 cm;
  Piaggio's machine (1750s); Hayter's team unrolled about 200 (1802-06).
The Greek letters are drawn as strokes (no Greek font is loaded).
Run: python3 p07_scroll.py out.svg"""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from common import INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, start, text, P, finish

W, H, o = start('206.67x125')
o[1] = f'<rect width="{W}" height="{H}" fill="{SAND}"/>'
frame = o.pop(2)

def wrap(s, n):
    out, line = [], ''
    for w in s.split():
        if line and len(line) + 1 + len(w) > n:
            out.append(line); line = w
        else:
            line = (line + ' ' + w).strip()
    return out + [line]

def step(x, y, num, head, body, n=44):
    text(o, x, y, f'{num} · {head}', 2.6, 'start', 'Oswald', 600, RED, ls=0.25)
    for i, s in enumerate(wrap(body, n)):
        text(o, x, y + 3.2 + i * 2.7, s, 2.15, 'start', italic=True, fill=INK)

text(o, 3, 7.6, 'HOW TO READ A SCROLL WITHOUT OPENING IT', 3.4, 'start', 'Oswald', 600, RED, ls=0.35)
text(o, 3, 11.9, 'The method of the Vesuvius Challenge, which grew from Brent Seales’s work at the University of Kentucky. Not to scale.',
     2.3, 'start', italic=True, fill=SOFT)

# ---- 1 and 2: the roll, and the X-ray slices through it --------------------------------------------------------------
cx0, cx1, cy, ry, rx = 11.0, 45.0, 29.0, 7.2, 3.0
def edge(sign):
    pts = []
    for i in range(41):
        x = cx0 + (cx1 - cx0) * i / 40
        wob = 0.45 * math.sin(i * 0.9 + (1 if sign > 0 else 2.5)) + 0.25 * math.sin(i * 2.3)
        pts.append((x, cy + sign * (ry + wob)))
    return pts
top, bot = edge(-1), edge(1)
body = top + [(cx1 + rx * math.cos(a), cy + ry * math.sin(a)) for a in [(-math.pi / 2 + math.pi * k / 20) for k in range(21)]] + bot[::-1]
o.append(f'<polygon points="{P(body)}" fill="{INK}"/>')
for k, yy in enumerate((-4.6, -2.2, 0.6, 3.3, 5.4)):          # wrinkles along the roll
    pts = [(cx0 + 4 + i * 1.5, cy + yy + 0.35 * math.sin(i * 0.8 + k)) for i in range(21)]
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{SOFT}" stroke-width="0.18"/>')
# the end, with its rings "like petrified wood"
o.append(f'<ellipse cx="{cx0:.2f}" cy="{cy:.2f}" rx="{rx + 0.3:.2f}" ry="{ry + 0.3:.2f}" fill="{SOFT}" stroke="{INK}" stroke-width="0.3"/>')
for j in range(1, 9):
    f = j / 9
    o.append(f'<ellipse cx="{cx0:.2f}" cy="{cy:.2f}" rx="{rx * f:.2f}" ry="{ry * f:.2f}" fill="none" stroke="{INK}" stroke-width="0.17"/>')
# slices
for xs, col in ((21.0, PALE), (27.0, PALE), (33.0, RED), (39.0, PALE)):
    o.append(f'<ellipse cx="{xs:.2f}" cy="{cy:.2f}" rx="{rx:.2f}" ry="{ry + 1.4:.2f}" fill="none" stroke="{col}" '
             f'stroke-width="{0.45 if col == RED else 0.3}" stroke-dasharray="{"" if col == RED else "0.8 0.5"}"/>')
step(4, 43.0, 1, 'THE ROLL', 'Baked by the eruption into carbon, each roll is a lump a few centimetres across. '
     'Try to unroll it and it crumbles.', 45)
step(4, 60.0, 2, 'X-RAYS', 'In a particle accelerator the roll is scanned into a stack of cross-sections, with detail as fine '
     'as four thousandths of a millimetre.', 45)

# ---- 3: one cross-section, and the sheet traced round it ------------------------------------------------------------
SX, SY, SCX, SCY = 1.13, 0.76, 82.0, 55.0
TURNS, R0, R1 = 14, 1.6, 26.5
def sp(t):
    r = R0 + (R1 - R0) * t / (TURNS * 2 * math.pi)
    r += (0.55 * math.sin(3 * t + 1.0) + 0.3 * math.sin(7 * t + 0.4) + 0.5 * math.sin(0.45 * t)) * (r / R1)
    x, y = r * math.cos(t) * SX, r * math.sin(t) * SY * (1 - 0.10 * math.cos(t) ** 2)
    return SCX + x + 1.6 * math.sin(y * 0.16 + 0.5), SCY + y + 1.3 * math.sin(x * 0.11)
o.append(f'<polygon points="{P([(SCX + (R1 * SX + 3.4) * math.cos(a / 90 * 2 * math.pi) + 1.0 * math.sin(a / 90 * 6 * math.pi), SCY + (R1 * SY + 3.0) * math.sin(a / 90 * 2 * math.pi) + 0.8 * math.sin(a / 90 * 10 * math.pi)) for a in range(90)])}" fill="{INK}"/>')
N = TURNS * 160
pts = [sp(2 * math.pi * TURNS * i / N) for i in range(N + 1)]
o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{CRUMB}" stroke-width="0.32" stroke-linejoin="round"/>')
red = [sp(2 * math.pi * (9 + i / 160)) for i in range(161)]
o.append(f'<polyline points="{P(red)}" fill="none" stroke="{RED}" stroke-width="0.85" stroke-linejoin="round"/>')
# the slice taken from the roll
o.append(f'<path d="M33.0,{cy - ry - 1.4:.2f} C40,14 52,17 {SCX - 18:.2f},{SCY - 22.5:.2f}" fill="none" stroke="{RED}" '
         f'stroke-width="0.3" stroke-dasharray="0.9 0.7"/>')
step(52, 86.0, 3, 'TRACE THE SHEET', 'Slice after slice, one layer of papyrus is followed round the spiral: at first by hand, '
     'now more and more by computer.', 48)

# ---- 4, 5 and 6: flatten, find the ink, read ------------------------------------------------------------------------
SX0, SX1 = 120.0, 203.0
def strip(y0, h, letters):
    o.append(f'<rect x="{SX0}" y="{y0}" width="{SX1 - SX0}" height="{h}" fill="{CLAY}" stroke="{SOFT}" stroke-width="0.2"/>')
    yy = y0 + 0.6
    while yy < y0 + h - 0.3:
        o.append(f'<line x1="{SX0 + 0.3}" y1="{yy:.2f}" x2="{SX1 - 0.3}" y2="{yy:.2f}" stroke="{GRAVEL}" stroke-width="0.14"/>')
        yy += 0.75
    for xx in range(int(SX0) + 5, int(SX1) - 2, 9):
        o.append(f'<line x1="{xx + 0.4:.2f}" y1="{y0 + 0.3}" x2="{xx:.2f}" y2="{y0 + h - 0.3}" stroke="{GRAVEL}" stroke-width="0.12"/>')
    # faint "crackle"
    for k in range(14):
        x = SX0 + 3 + k * 5.6 + 1.3 * math.sin(k * 2.1)
        y = y0 + 2 + (h - 4) * (0.5 + 0.45 * math.sin(k * 1.7))
        z = [(x + i * 0.45, y + (0.3 if i % 2 else -0.3)) for i in range(5)]
        o.append(f'<polyline points="{P(z)}" fill="none" stroke="{PALE}" stroke-width="0.16"/>')

# Greek uncials as pen strokes, in a box of width w (in units of h) and height 1, y down
GLYPH = {
    'P': (0.95, [[(0.1, 0.0), (0.9, 0.0)], [(0.22, 0.0), (0.22, 1.0)], [(0.78, 0.0), (0.78, 1.0)]]),                    # Π
    'O': (0.9, [[(0.45 + 0.4 * math.cos(a / 24 * 2 * math.pi), 0.5 + 0.5 * math.sin(a / 24 * 2 * math.pi)) for a in range(25)]]),
    'R': (0.75, [[(0.15, 0.0), (0.15, 1.3)], [(0.15, 0.02), (0.5, 0.0), (0.72, 0.12), (0.72, 0.36), (0.5, 0.5), (0.15, 0.5)]]),  # Ρ
    'F': (1.25, [[(0.62, -0.3), (0.62, 1.3)],
                 [(0.62 + 0.55 * math.cos(a / 24 * 2 * math.pi), 0.5 + 0.33 * math.sin(a / 24 * 2 * math.pi)) for a in range(25)]]),  # Φ
    'U': (0.95, [[(0.05, 0.0), (0.47, 0.5)], [(0.9, 0.0), (0.47, 0.5)], [(0.47, 0.5), (0.47, 1.0)]]),                    # Υ
    'A': (0.95, [[(0.0, 1.0), (0.47, 0.0), (0.92, 1.0)], [(0.22, 0.58), (0.74, 0.66)]]),                                 # Α
    'C': (0.8, [[(0.48 + 0.45 * math.cos(a), 0.5 + 0.5 * math.sin(a)) for a in [math.radians(-50 - k * 10.4) for k in range(26)]]]),  # Ϲ
}
def word(x, ybase, h, col, sw, dash=None):
    for ch in 'PORFURAC':
        wdt, strokes = GLYPH[ch]
        for s in strokes:
            pts = [(x + u * h, ybase - h + v * h) for u, v in s]
            d = f' stroke-dasharray="{dash}"' if dash else ''
            o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" '
                     f'stroke-linejoin="round"{d}/>')
        x += wdt * h + 0.16 * h
    return x

step(SX0, 17.4, 4, 'FLATTEN IT', '', 80)
strip(19.5, 10.0, False)
for i, s in enumerate(['The traced sheet is unrolled in the computer. To the eye there is almost nothing to see:',
                       'in the X-rays the ink looks much like the burnt papyrus under it.']):
    text(o, SX0, 33.0 + i * 2.7, s, 2.15, 'start', italic=True, fill=INK)
step(SX0, 42.4, 5, 'FIND THE INK', '', 80)
strip(44.5, 10.0, True)
word(SX0 + 24.0, 52.0, 5.0, INK, 0.5, '0.7 0.2 0.35 0.16')
for i, s in enumerate(['A machine-learning model, trained on the faint traces that ink leaves,', 'brings out the letters.']):
    text(o, SX0, 58.0 + i * 2.7, s, 2.15, 'start', italic=True, fill=INK)
step(SX0, 67.0, 6, 'READ IT', '', 80)
end = word(SX0 + 1.0, 80.0, 9.0, INK, 0.7)
text(o, SX0, 89.6, 'porphyras: “purple”', 3.4, 'start', italic=True, fill=RED)
for i, s in enumerate(['Scholars of ancient papyri, not the computer, read the Greek.',
                       'This was the first word, seen in 2023 inside a roll no one can open.']):
    text(o, SX0, 93.4 + i * 2.7, s, 2.15, 'start', italic=True, fill=INK)
# unrolled: from the red layer to the flat sheet
o.append(f'<path d="M{SCX + 23.5 * SX:.2f},{SCY - 4:.2f} C114,40 110,24.5 {SX0 - 1.2:.2f},24.5" fill="none" stroke="{RED}" '
         f'stroke-width="0.35" stroke-dasharray="0.9 0.7"/>')
o.append(f'<polygon points="{P([(SX0 - 0.4, 24.5), (SX0 - 2.4, 23.4), (SX0 - 2.4, 25.6)])}" fill="{RED}"/>')
text(o, 110.6, 34.6, 'unrolled', 2.0, 'end', italic=True, fill=RED)

# ---- the timeline ---------------------------------------------------------------------------------------------------
o.append(f'<line x1="3" y1="100.6" x2="{W - 3:.2f}" y2="100.6" stroke="{PALE}" stroke-width="0.25"/>')
EV = [('AD 79', ['the villa’s library', 'is buried']), ('1752–54', ['about 1,100 rolls', 'are dug out']),
      ('1750s', ['Piaggio’s machine', 'opens a few']), ('1802–06', ['Hayter’s team', 'opens about 200']),
      ('2019', ['rolls scanned in a', 'particle accelerator']), ('2023', ['the first word:', '“purple”']),
      ('2024', ['fifteen columns', 'read from a roll']), ('2025', ['a title read in', 'a sealed roll']),
      ('2026', ['what is left of a roll', 'read, end to end'])]
LX0, LX1, LY = 14.0, W - 14.0, 104.5
o.append(f'<line x1="{LX0 - 6:.2f}" y1="{LY}" x2="{LX1 + 6:.2f}" y2="{LY}" stroke="{INK}" stroke-width="0.3"/>')
for i, (d, lines) in enumerate(EV):
    x = LX0 + (LX1 - LX0) * i / (len(EV) - 1)
    col = RED if i >= 5 else INK
    o.append(f'<circle cx="{x:.2f}" cy="{LY}" r="0.9" fill="{col}"/>')
    text(o, x, LY + 4.6, d, 2.6, 'middle', 'Oswald', 600, col, ls=0.2)
    for j, s in enumerate(lines):
        text(o, x, LY + 7.8 + j * 2.6, s, 2.0, 'middle', italic=True, fill=INK)
text(o, W - 2.4, H - 1.6, 'Drawn for The World Post from the accounts of the Vesuvius Challenge (scrollprize.org) and the J. Paul Getty Museum',
     1.8, 'end', italic=True, fill=SOFT)
finish(o, sys.argv[1], 'scroll')
