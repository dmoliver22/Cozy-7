"""Issue 009 page 15: the whole page as one kanga: a border (pindo) sewn from the nine strips that run along the story pages, a middle (mji) that holds the
games, and a line of writing (jina), "Sifa ya nguo ni pindo", the praise of a cloth is its border (Taylor 1891, no. 481, modern spelling).
The nine pieces are lettered; which page each comes from is a game. The answers stand on their heads at the foot. WHICH=shisima: the board of the game.
Usage: p15_cloth.py out.svg (SIZE=312x427)."""
import math, os, sys, re, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, PINK
from typeset import width
WHICH = os.environ.get('WHICH', 'cloth')
if WHICH == 'shisima':                                      # the board, to play on: eight places round the edge and a pool in the middle
    W, H, o = start('82x72'); del o[2]; o[1] = f'<rect width="{W}" height="{H}" fill="{CRUMB}"/>'
    cx, cy, R = 41, 36, 28.6; pt = [(cx + R * math.cos(math.radians(45 * i - 90)), cy + R * math.sin(math.radians(45 * i - 90))) for i in range(8)]
    o.append('<polygon points="' + ' '.join(f'{x:.2f},{y:.2f}' for x, y in pt) + f'" fill="{CLAY}" stroke="{INK}" stroke-width="1.6"/>')
    for x, y in pt[:4]: o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{2*cx-x:.2f}" y2="{2*cy-y:.2f}" stroke="{INK}" stroke-width="1.2"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="16" fill="{INK}"/>')
    for r in (13.9, 11.7, 9.5): o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#ffffff" stroke-width="0.6"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="6.6" fill="{CRUMB}"/>')
    for i, (x, y) in enumerate(pt):
        side = RED if i in (7, 0, 1) else INK if i in (3, 4, 5) else None
        o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="6.6" fill="{CRUMB}" stroke="{INK}" stroke-width="0.9"/>')
        if side: o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4.6" fill="none" stroke="{side}" stroke-width="2.2"/>')
    finish(o, sys.argv[1], 'shisima'); raise SystemExit
W, H, o = start('312x427'); del o[2]; o[1] = f'<rect width="{W}" height="{H}" fill="{CRUMB}"/>'
B = 16; ORDER = ('rice', 'lamps', 'hex', 'lanes', 'chain', 'papers', 'ripple', 'ridge', 'line')
def strip(pat, L):
    with tempfile.TemporaryDirectory() as t:
        f = t + '/s.svg'; env = dict(os.environ, PAT=pat, SAY='', ENG='', SIZE=f'{2*L+40:.0f}x16'); env.pop('WHICH', None)
        subprocess.run([sys.executable, '-P', HERE + '/kanga.py', f], env=env, check=True, stdout=subprocess.DEVNULL); s = open(f, encoding='utf-8').read()
    s = re.sub(r'^<svg[^>]*>', '', s.strip()); s = re.sub(r'</svg>\s*$', '', s)
    return s.replace('id="f"', f'id="f-{pat}"').replace('url(#f)', f'url(#f-{pat})')
def put(i, pat, x, y, L, rot):                            # rot 0 top, 90 right, 180 foot, 270 left: the teeth keep their backs to the edge
    o.append(f'<g transform="translate({x} {y}) rotate({rot})"><svg x="0" y="0" width="{L}" height="{B}" viewBox="0 0 {L} {B}">{strip(pat, L)}</svg></g>')
seg = [('top', 0, 156), ('top', 156, 156), ('right', 0, 197.5), ('right', 197.5, 197.5), ('foot', 0, 104), ('foot', 104, 104), ('foot', 208, 104), ('left', 0, 197.5), ('left', 197.5, 197.5)]
tag = []
for i, ((side, a, L), pat) in enumerate(zip(seg, ORDER)):
    if side == 'right': put(i, pat, W, B + a, L, 90); c = (W - B / 2, B + a + L / 2)
    elif side == 'left': put(i, pat, 0, H - B - a, L, 270); c = (B / 2, H - B - a - L / 2)
for i, ((side, a, L), pat) in enumerate(zip(seg, ORDER)):
    if side == 'top': put(i, pat, a, 0, L, 0); c = (a + L / 2, B / 2)
    elif side == 'foot': put(i, pat, W - a, H, L, 180); c = (W - a - L / 2, H - B / 2)
for i, (side, a, L) in enumerate(seg):
    c = {'top': (a + L / 2, B / 2), 'right': (W - B / 2, B + a + L / 2), 'foot': (W - a - L / 2, H - B / 2), 'left': (B / 2, H - B - a - L / 2)}[side]
    ln = {'top': (a, 0, a, B), 'right': (W - B, B + a, W, B + a), 'foot': (W - a, H - B, W - a, H), 'left': (0, H - B - a, B, H - B - a)}[side]
    o.append(f'<line x1="{ln[0]}" y1="{ln[1]}" x2="{ln[2]}" y2="{ln[3]}" stroke="{INK}" stroke-width="1.6" stroke-linecap="butt"/>')
    o.append(f'<circle cx="{c[0]}" cy="{c[1]}" r="6.2" fill="{CRUMB}" stroke="{INK}" stroke-width="1.6"/>'); text(o, c[0], c[1] + 2.7, 'ABCDEFGHI'[i], 7.6, 'middle', 'Oswald', 700, INK)
o.append(f'<rect x="{B}" y="{B}" width="{W-2*B}" height="{H-2*B}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
# the writing
JY, JH = 192, 25
o.append(f'<rect x="{B}" y="{JY}" width="{W-2*B}" height="{JH}" fill="{INK}"/><rect x="{B}" y="{JY+1.6}" width="{W-2*B}" height="{JH-3.2}" fill="{RED}"/><rect x="{B+7}" y="{JY+3.6}" width="{W-2*B-14}" height="{JH-7.2}" fill="{INK}"/>')
text(o, W / 2, JY + 14.0, 'SIFA YA NGUO NI PINDO', 10.6, 'middle', 'Oswald', 700, '#fff', ls=2.2)
text(o, W / 2, JY + 19.4, 'The praise of a cloth is its border', 3.9, 'middle', 'Newsreader', 400, PINK, True)
# the answers, on their heads
ANS = [('RIDDLES', '1 The moon. 2 A mushroom. 3 The stars. 4 A road. 5 A man and his shadow. 6 The water of a river. 7 Honey. 8 The central pole of the house, and the poles of the roof. 9 The rain. 10 The bare ground and the sky.'),
       ('THE LIME', 'Throw a stone at the jinn. He is annoyed, and he cannot come down. “He will take the lime and hit me with that!”'),
       ('WHO SAID IT', '1 e, page 7. 2 f, page 10. 3 c, page 4. 4 d, page 2. 5 b, page 5. 6 a, page 12.'),
       ('PROVERBS', '1 d, 2 f, 3 a, 4 h, 5 b, 6 g, 7 c, 8 e.'),
       ('THE CLOTH', 'A page 12. B page 7. C page 4. D page 13. E page 2. F page 11. G page 5. H page 10. I page 6.')]
SZ, LEAD, CW, GAP = 2.75, 3.55, 82, 9; COLS = [[], [], []]; WHERE = (0, 1, 1, 2, 2)      # no answer runs over from one column to the next
for g, (head, t) in enumerate(ANS):
    lines = COLS[WHERE[g]]
    cur = '\u0001' + head + '\u0001'; w = width(head, SZ * 0.92, 'Oswald', 600 if False else 700) + 1.2
    for word in t.split(' '):
        ww = width(' ' + word, SZ, 'Newsreader', 400)
        if w + ww > CW: lines.append(cur); cur, w = word, width(word, SZ, 'Newsreader', 400)
        else: cur += ' ' + word; w += ww
    lines.append(cur)
per = max(map(len, COLS)); bottom = H - B - 5; h = per * LEAD
o.append(f'<g transform="rotate(180 {W/2} {bottom-h/2+0.6:.2f})">'); top = bottom - h
for i, l in ((c * per + k, l) for c, ls in enumerate(COLS) for k, l in enumerate(ls)):
    x, y = (W - 3 * CW - 2 * GAP) / 2 + (i // per) * (CW + GAP), top + LEAD * (i % per) + 2.6
    m = re.match('\u0001(.*?)\u0001(.*)', l)
    if m: l = f'<tspan font-family="Oswald" font-weight="600" font-size="{SZ*0.92:.2f}" fill="{RED}">{m[1]}</tspan>{m[2]}'
    text(o, x, y, l, SZ, 'start', 'Newsreader', 400, INK)
o.append('</g>'); print([len(c) for c in COLS], 'answer lines; top of the answers at', round(top, 1))
finish(o, sys.argv[1], 'cloth')
