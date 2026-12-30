"""Issue 009 page 5: a scale of years down the middle of the page, today at the head, 1,600,000 years ago at the foot, all to one scale.
Mtoto: about 78,000 years (Nature, 2021). The boy: 1.5 to 1.6 million (Smithsonian; Leakey Foundation). WHICH=disc: a disc of 30.6 mm, the size of an American
fifty-cent piece, "no larger than" which the first piece of skull was (Harris, Terra, 1986), set in the story itself. Usage: p05_years.py out.svg (SIZE=32x408)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL
if os.environ.get('WHICH') == 'disc':
    W, H, o = start('30.6x30.6'); del o[2]; r = 15.3
    o.append(f'<circle cx="{r}" cy="{r}" r="{r}" fill="{INK}"/>')
    for i, t in enumerate(('The first piece', 'of the boy', 'was no larger', 'than this.')): text(o, r, r - 5.4 + 4.4 * i, t, 3.5, 'middle', 'Newsreader', 400, '#fff', True)
    finish(o, sys.argv[1], 'disc'); sys.exit()
W, H, o = start('32x408'); del o[2]
Y0, Y1 = 3.0, H - 2.0; k = (Y1 - Y0) / 1_600_000; Y = lambda a: Y0 + a * k; cx = W / 2; bw = 5.0
o.append(f'<rect x="{cx-bw/2}" y="{Y0}" width="{bw}" height="{Y1-Y0}" fill="{CLAY}"/>')
for i in range(1, 16):
    y = Y(i * 100_000); o.append(f'<line x1="{cx-bw/2}" y1="{y:.2f}" x2="{cx+bw/2}" y2="{y:.2f}" stroke="#fff" stroke-width="0.5"/>')
    if i % 5 == 0:
        if i == 15: text(o, cx + bw / 2 + 1.2, y + 1.6, '1.5', 4.0, 'start', 'Oswald', 600, RED); text(o, cx + bw / 2 + 1.2, y + 5.9, 'million', 4.0, 'start', 'Oswald', 600, RED); continue
        o.append(f'<rect x="1" y="{y-3.2:.2f}" width="30" height="6.4" fill="#fff"/>'); text(o, cx, y + 1.3, {5: '500,000', 10: '1 million', 15: '1.5 million'}[i], 4.0, 'middle', 'Oswald', 600, INK)
o.append(f'<rect x="{cx-bw/2}" y="{Y0}" width="{bw}" height="{5000*k:.2f}" fill="{INK}"/>')
o.append(f'<line x1="{cx+bw/2+0.6}" y1="{Y(2500):.2f}" x2="{W-0.5}" y2="{Y(2500):.2f}" stroke="{INK}" stroke-width="0.3"/>')
for i, t in enumerate(('all of', 'written', 'history')): text(o, W - 0.5, 7.4 + 3.5 * i, t, 3.1, 'end', 'Newsreader', 400, INK, True)
text(o, cx - bw / 2 - 1, 5.2, 'TODAY', 3.3, 'end', 'Oswald', 600, INK, ls=0.1)
y = Y(78_000); o.append(f'<circle cx="{cx}" cy="{y:.2f}" r="2.1" fill="{RED}"/><line x1="{cx}" y1="{y:.2f}" x2="{W}" y2="{y:.2f}" stroke="{RED}" stroke-width="0.8"/>')
text(o, W - 0.3, y - 1.4, '78,000', 3.6, 'end', 'Oswald', 600, RED)
a, b = Y(1_500_000), Y(1_600_000); o.append(f'<rect x="{cx-bw/2}" y="{a:.2f}" width="{bw}" height="{b-a:.2f}" fill="{RED}"/><line x1="0" y1="{(a+b)/2:.2f}" x2="{cx}" y2="{(a+b)/2:.2f}" stroke="{RED}" stroke-width="0.8"/>')
def para(y, lines, size=3.3, fill=SOFT):
    o.append(f'<rect x="0" y="{y-3.4:.2f}" width="{W}" height="{len(lines)*4.3+2.2:.2f}" fill="#fff"/>')
    for i, t in enumerate(lines): text(o, cx, y + 4.3 * i, t, size, 'middle', 'Newsreader', 400, fill, True)
para(62, ('Each step down', 'is a hundred', 'thousand years.'))
para(178, ('A long human life', 'would be a fiftieth', 'of a millimetre.'))
finish(o, sys.argv[1], 'years')
