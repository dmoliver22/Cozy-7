"""Page 11: from devilfish to friendly whale. The gray whales of Baja California's lagoons from 1857 to 2000, in two bands:
the hunt and the return. Facts as in pages/p11.mjs (its header names the sources); the wording is hedged the same way.
The 1857 and 1858 items are from Scammon's own book (1874), read on the archive.org scan.
Run: python3 whale_timeline.py out.svg   (render with render.mjs at 206.67 x 112 mm)."""
import sys
from common import start, finish, text, INK, RED, SOFT, PALE, SAND

W, H, o = start('206.67x112')
del o[2]                                    # no frame: the page's rules frame it

text(o, 0, 6.2, 'FROM DEVILFISH TO FRIENDLY WHALE', 4.2, 'start', 'Oswald', 600, INK, ls=0.5)
text(o, W, 6.2, 'The gray whales of Baja California’s lagoons, 1857 to 2000', 3.4, 'end', 'Newsreader', 400, SOFT, italic=True)
o.append(f'<line x1="0" y1="9" x2="{W}" y2="9" stroke="{INK}" stroke-width="0.25"/>')

HUNT = [('1857', ['Charles Scammon takes', 'his whaling brig into', 'Ojo de Liebre, among the', 'mothers and calves']),
        ('1858', ['The next winter six', 'more ships follow him', 'in: nine vessels lower', 'thirty boats']),
        ('1872', ['A naturalist names the', 'louse that lives on gray', 'whales after Scammon:', '<tspan font-style="italic">Cyamus scammoni</tspan>']),
        ('1874', ['Scammon’s book on the', 'whales of the Pacific', 'coast: he fears the gray', 'whale will soon be gone']),
        ('EARLY 1900s', ['By one estimate, only', 'one or two thousand are', 'left in the eastern', 'Pacific'])]
BACK = [('EARLY 1970s', ['A fisherman, Pachico', 'Mayoral, touches a', 'whale, as the lagoon', 'tells it']),
        ('1979', ['Mexico makes San', 'Ignacio a refuge', 'for whales']),
        ('1988', ['The lagoon becomes', 'part of the El', 'Vizcaíno Biosphere', 'Reserve']),
        ('1993', ['The whale sanctuary', 'of El Vizcaíno', 'becomes a World', 'Heritage Site']),
        ('1994', ['The US takes these', 'whales off its', 'endangered list, the', 'first marine mammal', 'to come off it']),
        ('2000', ['2 March: the', 'president stops a', 'salt works planned', 'beside the lagoon'])]

def band(y, label, sub, items, colour, fill):
    o.append(f'<rect x="0" y="{y}" width="{W}" height="47" fill="{fill}"/>')
    text(o, 3, y + 7, label, 3.4, 'start', 'Oswald', 600, colour, ls=0.6)
    text(o, 3 + len(label) * 2.45 + 3, y + 7, sub, 3.0, 'start', 'Newsreader', 400, SOFT, italic=True)
    ly = y + 13.5
    o.append(f'<line x1="3" y1="{ly}" x2="{W - 3}" y2="{ly}" stroke="{colour}" stroke-width="0.5"/>')
    cw = (W - 6) / len(items)
    for i, (year, lines) in enumerate(items):
        x = 3 + i * cw
        o.append(f'<circle cx="{x + 1.6:.2f}" cy="{ly}" r="1.35" fill="{colour}" stroke="{fill}" stroke-width="0.5"/>')
        text(o, x, ly + 7.4, year, 5.2 if year[0].isdigit() else 3.6, 'start', 'Fraunces' if year[0].isdigit() else 'Oswald',
             600, colour, ls=0 if year[0].isdigit() else 0.4)
        for j, line in enumerate(lines):
            text(o, x, ly + 12.6 + j * 3.75, line, 3.15, 'start', 'Newsreader', 400, INK)

band(14, 'THE HUNT', 'the whalers find the lagoons where the calves are born', HUNT, RED, SAND)
band(64, 'THE RETURN', 'left alone, the whales come back, and then come to the boats', BACK, INK, '#ffffff')

finish(o, sys.argv[1], 'whale_timeline')
