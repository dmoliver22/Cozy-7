"""Issue 006 · page 1 · "the wall": six of Pompeii's scratched messages as Karl Zangemeister drew them from the plaster for
CIL IV (Berlin, 1871; public domain), cut out by cil_cutouts.py and set on a plastered wall, each with its CIL number, where it
was written and our translation. The facsimiles are at different scales from one another (the plates give each its own).
Sources: research_notes/vesuvius-graffiti-pliny-scrolls.md §1.1 and §1.4 (CIL numbers, places, Latin).
Run: CUT=<dir of cil_*.png> python3 p01_wall.py out.svg ; then render.mjs out.svg 312 176 out.png"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, text, finish
from PIL import Image

CUT = os.environ['CUT']; OUT = sys.argv[1]
W, H = 312.0, 176.0
o = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" font-family="Newsreader" fill="{INK}">']
# the plaster, and the dado along the foot of the wall
o.append(f'<rect width="{W}" height="{H}" fill="{SAND}"/>')
DADO = 165.0
o.append(f'<rect x="0" y="{DADO}" width="{W}" height="{H - DADO}" fill="{CLAY}"/>')
o.append(f'<line x1="0" y1="{DADO}" x2="{W}" y2="{DADO}" stroke="{INK}" stroke-width="0.35"/>')
o.append(f'<line x1="0" y1="{DADO + 1.2}" x2="{W}" y2="{DADO + 1.2}" stroke="{INK}" stroke-width="0.15"/>')

def post(name, x, y, w):
    im = Image.open(os.path.join(CUT, f'cil_{name}.png')); h = w * im.height / im.width
    o.append(f'<image x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" href="file://{os.path.join(CUT, f"cil_{name}.png")}"/>')
    return y + h

def label(x, y, tag, lines, size=3.6, anchor='start', lead=1.42):
    text(o, x, y, tag, 2.3, anchor, 'Oswald', 500, RED, ls=0.45)
    for i, ln in enumerate(lines):
        text(o, x, y + 5.0 + i * size * lead, ln, size, anchor, 'Newsreader', 400, INK, italic=True)

# 1. the couplet, across the top (CIL IV 2487, the amphitheatre; also 1904, the Basilica, and the first line in 2461, the theatre)
b = post('admiror', 8.0, 9.0, 194.0)
label(210.0, 14.0, 'CIL IV 2487 · THE AMPHITHEATRE',
      ['I’m amazed, wall, that you haven’t', 'fallen down in ruins, holding up the', 'tedious scribbles of so many writers.'], 4.3, lead=1.36)
o.append(f'<line x1="8" y1="{b + 5.5:.2f}" x2="{W - 8}" y2="{b + 5.5:.2f}" stroke="{GRAVEL}" stroke-width="0.25"/>')

# 2. Pyrrhus to Chius (1852, the Basilica)
b = post('pyrrhus', 8.0, 52.0, 100.0)
label(8.0, b + 5.0, 'CIL IV 1852 · THE BASILICA', ['Pyrrhus to his colleague Chius: I’m sorry to hear', 'that you are dead; and so, goodbye.'])
# 3. Nero (2124, the Stabian Baths)
b = post('nero', 128.0, 54.0, 84.0)
label(128.0, b + 6.0, 'CIL IV 2124 · THE STABIAN BATHS', ['To Nero Caesar Augustus.', 'The writer left out an A and a U.'])
# 4. Whoever scolds lovers (1649)
b = post('alliget', 8.0, 103.0, 104.0)
label(8.0, b + 4.0, 'CIL IV 1649', ['Whoever scolds lovers might as well tie up the winds', 'and forbid a spring’s waters to keep flowing.'])
# 5. The gambler (2119, the Stabian Baths)
b = post('vici', 134.0, 99.0, 46.0)
label(128.0, b + 6.0, 'CIL IV 2119 · THE STABIAN BATHS', ['I won 855½ denarii at dice', 'in Nuceria, fair and square.'])
# 6. Zosimus to Victoria (1684, beside the house of the Bear)
b = post('zosimus', 246.0, 48.0, 36.0)
label(222.0, b + 5.0, 'CIL IV 1684 · BY THE HOUSE OF THE BEAR', ['Zosimus to Victoria, greetings. Please', 'help me in my old age; if you think I', 'have no money…'], 3.5)

finish(o, OUT, 'p01_wall')
