"""Page 6: the key to the numbered callouts on the Huexotzinco Codex sheet, with the two counting signs drawn.
Counting: a flag (pantli) = 20, a tuft (tzontli, 'head of hair') = 400 (LoC/WDL record of the Chavero Codex of Huexotzingo,
read directly; Smarthistory and the Visual Lexicon of Aztec Hieroglyphs agree). Readings of the sheet follow the LoC's 1974
Harkness guide as quoted on en.wikipedia (read directly), checked against counts made on the LoC scan: 3 gold discs, 9 feather
flags, 21 gold discs (Esteban's 'twenty-one small gold ingots'), 10 dart tufts, 4 sandal tufts, 1 jar tuft, 8 men, 12 women.
python3 codex_key.py out.svg   (SIZE=101.33x158 by default, millimetres)"""
import sys
from common import INK, RED, SOFT, PALE, start, text, finish

W, H, o = start('101.33x158')
LAB = 'Oswald'

def wrap(s, size, width):
    # greedy wrap on an average glyph width for Newsreader (about 0.47 em)
    per = int(width / (0.47 * size))
    out, line = [], ''
    for w in s.split(' '):
        t = (line + ' ' + w).strip()
        if len(t) > per and line:
            out.append(line); line = w
        else:
            line = t
    out.append(line)
    return out

# title bar
o.append(f'<rect x="0.3" y="0.3" width="{W-0.6:.2f}" height="9" fill="{INK}"/>')
text(o, 4, 6.6, 'HOW TO READ THE SHEET', 3.5, fam=LAB, weight=600, ls=0.3, fill='#fff')

# ---- counting
y = 16.0
text(o, 4, y, 'COUNTING', 2.9, fam=LAB, weight=600, ls=0.35, fill=RED)
gy = y + 4.0                      # glyph top
# the flag: a cloth on a pole, as the painters drew it
px = 16.0
o.append(f'<line x1="{px:.2f}" y1="{gy:.2f}" x2="{px:.2f}" y2="{gy + 24:.2f}" stroke="{INK}" stroke-width="0.7"/>')
o.append(f'<rect x="{px - 6.5:.2f}" y="{gy + 0.3:.2f}" width="6.5" height="15.5" fill="#fff" stroke="{INK}" stroke-width="0.5"/>')
text(o, 21, gy + 13.5, '= 20', 7.5, fam=LAB, weight=500)
text(o, 21, gy + 19.5, 'a flag', 2.8, italic=True, fill=SOFT)
# the tuft: a bundle of black strands tied with a band
tx = 55.0
for i in range(17):
    x = tx + i * 0.62
    top = gy + 0.6 + (0.9 if i % 3 == 1 else 0) + (0.5 if i % 4 == 2 else 0)
    o.append(f'<line x1="{x:.2f}" y1="{top:.2f}" x2="{x + (0.15 if i % 2 else -0.1):.2f}" y2="{gy + 23.5:.2f}" stroke="{INK}" stroke-width="0.42"/>')
o.append(f'<rect x="{tx - 0.6:.2f}" y="{gy + 12.0:.2f}" width="{17 * 0.62 + 0.6:.2f}" height="2.4" fill="#fff" stroke="none"/>')
o.append(f'<path d="M{tx - 0.4:.2f},{gy + 13.2:.2f} q1.2,-1.2 2.4,0 t2.4,0 t2.4,0 t2.4,0 t1.4,0" fill="none" stroke="{INK}" stroke-width="0.4"/>')
text(o, 69, gy + 13.5, '= 400', 7.5, fam=LAB, weight=500)
text(o, 69, gy + 19.5, 'a tuft, the sign', 2.8, italic=True, fill=SOFT)
text(o, 69, gy + 23.0, 'for a head of hair', 2.8, italic=True, fill=SOFT)

y = gy + 31.5
for i, l in enumerate(wrap('Whatever is drawn on top says what was counted. Ten tufts, each topped with a dart, make 4,000 darts.', 3.05, W - 8)):
    text(o, 4, y + i * 4.0, l, 3.05)
y += 2 * 4.0 + 1.5
o.append(f'<line x1="4" y1="{y:.2f}" x2="{W - 4:.2f}" y2="{y:.2f}" stroke="{PALE}" stroke-width="0.3"/>')

# ---- the numbered readings
y += 6.0
text(o, 4, y, 'WHAT THE SHEET SAYS', 2.9, fam=LAB, weight=600, ls=0.35, fill=RED)
y += 6.2
ENTRIES = [
    (1, 'The banner of the Virgin and Child that Nuño de Guzmán demanded for his war, made with gold and feathers. It is among the earliest images of the Virgin made by Indigenous artists in the Americas.'),
    (2, 'Three discs of gold for the banner.'),
    (3, 'Nine flags of green quetzal feathers.'),
    (4, 'Eight men with poles at their necks, the sign of slaves.'),
    (5, 'Twelve women, in two groups of six. With the eight men, they are the twenty people sold to pay for the gold.'),
    (6, 'Twenty-one discs of gold: the price of a horse for the town’s lord, a witness said.'),
    (7, 'Ten tufts topped with darts: 4,000 darts for the war.'),
    (8, 'Four tufts topped with sandals: 1,600 pairs of sandals.'),
    (9, 'A jar on a tuft: 400 jars of liquidambar resin.'),
]
SZ, LEAD, GAPE = 3.2, 4.2, 2.95
for n, s in ENTRIES:
    rows = wrap(s, SZ, W - 16)
    o.append(f'<circle cx="7.2" cy="{y - 1.05:.2f}" r="2.55" fill="{RED}"/>')
    text(o, 7.2, y + 0.25, str(n), 3.6, 'middle', LAB, 600, '#fff')
    for i, l in enumerate(rows):
        text(o, 12.5, y + i * LEAD, l, SZ)
    y += len(rows) * LEAD + GAPE
print('content ends at', round(y - GAPE + 1.5, 1), 'mm')

finish(o, sys.argv[1], 'codex_key')
