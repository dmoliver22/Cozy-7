"""Issue 008 · page 12: the six questions Anandibai Joshee put to herself in Serampore College Hall, 24 February 1883,
with one line of her own answer under each. Text from Caroline Dall, The Life of Dr. Anandabai Joshee (Boston, 1888),
pp. 83-90 (page images read in ledger V3 Q2b for pp. 83, 84, 87, 90; the rest from the OCR, read by us).
Usage: p12_questions.py out.svg (SIZE=WxH in mm)."""
import os
from common import *

W, H, o = start('206.67x84')
o[1] = f'<rect width="{W}" height="{H}" fill="{SAND}"/>'
o[2] = ''
text(o, 5, 9.2, 'SIX QUESTIONS', 5.6, 'start', 'Oswald', 600, INK, ls=0.5)
text(o, 50, 6.0, 'She put them to herself in Serampore College Hall on 24 February 1883, aged 17,', 3.0, 'start', 'Newsreader', 400, SOFT, italic=True)
text(o, 50, 9.8, 'and spoke without notes. The answers are hers, from the printed text of the speech.', 3.0, 'start', 'Newsreader', 400, SOFT, italic=True)
o.append(f'<line x1="5" y1="13.5" x2="{W - 5:.2f}" y2="13.5" stroke="{INK}" stroke-width="0.4"/>')
Q = [
    (['Why do I go to America?'], ['“There is a growing need for Hindu', 'lady doctors in India, and I', 'volunteer to qualify myself for one.”']),
    (['Are there no means to study', 'in India?'], ['“No. I do not mean to say there are', 'no means, but the difficulties are', 'many and great.”']),
    (['Why do I go alone?'], ['“My husband has his aged parent', 'and younger brothers and sisters', 'to support. … Therefore I go alone.”']),
    (['Shall I not be', 'excommunicated', 'on my return?'], ['“I do not fear it in the least. … I will', 'go as a Hindu, and come back here', 'to live as a Hindu.”']),
    (['What shall I do if', 'misfortune befall me?'], ['“I take my Almighty Father for my', 'staff, who will examine the path', 'before He leads me further.”']),
    (['Why should I do what is not', 'done by any of my sex?'], ['“We must try. Never mind whether', 'we are victors or victims.”']),
]
CW = (W - 10) / 3
for i, (q, a) in enumerate(Q):
    c, r = i % 3, i // 3
    x, y = 5 + c * CW, 16.5 + r * 34.5
    if c: o.append(f'<line x1="{x - 1.5:.2f}" y1="{y + 1:.2f}" x2="{x - 1.5:.2f}" y2="{y + 30.5:.2f}" stroke="{PALE}" stroke-width="0.25"/>')
    if r: o.append(f'<line x1="{x:.2f}" y1="{y - 2:.2f}" x2="{x + CW - 4:.2f}" y2="{y - 2:.2f}" stroke="{PALE}" stroke-width="0.25"/>')
    text(o, x + 0.5, y + 14.5, str(i + 1), 16, 'start', 'Oswald', 600, RED)
    tx, ty = x + 13.5, y + 5.2
    for ln in q:
        text(o, tx, ty, ln, 3.3, 'start', 'Newsreader', 700, INK); ty += 4.2
    ty += 1.6
    for ln in a:
        text(o, tx, ty, ln, 3.15, 'start', 'Newsreader', 400, INK, italic=True); ty += 4.1
finish(o, os.sys.argv[1], 'p12-questions')
