"""Issue 009 page 15: the whole page as one kanga: a border (pindo) sewn from the nine strips that run along the story pages, a middle (mji) that holds the
games, and a line of writing (jina), "Sifa ya nguo ni pindo", the praise of a cloth is its border (Taylor 1891, no. 481, modern spelling).
The nine pieces are lettered; which page each comes from is a game. The answers stand on their heads at the foot. WHICH=box: the egg-box game.
Usage: p15_cloth.py out.svg (SIZE=312x427)."""
import math, os, sys, re, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, PINK
from typeset import width
WHICH = os.environ.get('WHICH', 'cloth')
if WHICH == 'box':
    W, H, o = start('82x39'); del o[2]; o[1] = f'<rect width="{W}" height="{H}" fill="{CRUMB}"/>'
    o.append(f'<rect x="1" y="5.2" width="80" height="28" rx="4" fill="{GRAVEL}" stroke="{INK}" stroke-width="0.5"/>')
    n = {(0, c): 4 for c in range(6)} | {(1, c): 4 for c in range(6)}; n[(1, 2)] = 0
    for c in (3, 4, 5): n[(1, c)] = 5
    n[(0, 5)] = 5
    import random; q = random.Random(4)
    for (r, c), k in n.items():
        x, y = 8 + 13.2 * c, 12.4 + 13.6 * r
        o.append(f'<circle cx="{x}" cy="{y}" r="5.7" fill="{SAND}" stroke="{INK}" stroke-width="0.4"/>')
        for i in range(k):
            a = 2 * math.pi * i / k + q.random(); red = i == k - 1 and k == 5
            o.append(f'<ellipse cx="{x+2.7*math.cos(a):.2f}" cy="{y+2.7*math.sin(a):.2f}" rx="1.35" ry="0.95" transform="rotate({q.uniform(0,180):.0f} {x+2.7*math.cos(a):.2f} {y+2.7*math.sin(a):.2f})" fill="{RED if red else INK}"/>')
    o.append(f'<path d="M36,37 H76.5 Q80.5,37 80.5,33.6 V6" fill="none" stroke="{RED}" stroke-width="0.6"/><path d="M79.2,7.2 L80.5,4.2 L81.8,7.2 Z" fill="{RED}"/>')
    text(o, 1, 3.4, 'THE OTHER PLAYER', 2.6, 'start', 'Oswald', 600, SOFT, ls=0.3); text(o, 1, 37.8, 'YOU BEGIN HERE', 2.6, 'start', 'Oswald', 600, RED, ls=0.3)
    o.append(f'<path d="M23.5,36.8 H32 Q34.4,36.8 34.4,33" fill="none" stroke="{RED}" stroke-width="0.6"/>')
    finish(o, sys.argv[1], 'box'); raise SystemExit
W, H, o = start('312x427'); del o[2]; o[1] = f'<rect width="{W}" height="{H}" fill="{CRUMB}"/>'
B = 16; ORDER = ('rice', 'lamps', 'hex', 'lanes', 'chain', 'papers', 'ripple', 'ridge', 'snow')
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
       ('THE BOAT', 'Take the goat. Go back for the grass, and bring the goat home with you. Take the leopard. Go back for the goat.'),
       ('PROVERBS', '1 d, 2 f, 3 a, 4 h, 5 b, 6 g, 7 c, 8 e.'),
       ('THE CLOTH', 'A page 12. B page 7. C page 4. D page 13. E page 2. F page 11. G page 5. H page 10. I page 6.')]
SZ, LEAD, CW, GAP = 2.75, 3.55, 82, 9; lines = []
for head, t in ANS:
    cur = '\u0001' + head + '\u0001'; w = width(head, SZ * 0.92, 'Oswald', 600 if False else 700) + 1.2
    for word in t.split(' '):
        ww = width(' ' + word, SZ, 'Newsreader', 400)
        if w + ww > CW: lines.append(cur); cur, w = word, width(word, SZ, 'Newsreader', 400)
        else: cur += ' ' + word; w += ww
    lines.append(cur)
per = math.ceil(len(lines) / 3); bottom = H - B - 5; h = per * LEAD
o.append(f'<g transform="rotate(180 {W/2} {bottom-h/2+0.6:.2f})">'); top = bottom - h
for i, l in enumerate(lines):
    x, y = (W - 3 * CW - 2 * GAP) / 2 + (i // per) * (CW + GAP), top + LEAD * (i % per) + 2.6
    m = re.match('\u0001(.*?)\u0001(.*)', l)
    if m: l = f'<tspan font-family="Oswald" font-weight="600" font-size="{SZ*0.92:.2f}" fill="{RED}">{m[1]}</tspan>{m[2]}'
    text(o, x, y, l, SZ, 'start', 'Newsreader', 400, INK)
o.append('</g>'); print(len(lines), 'answer lines; top of the answers at', round(top, 1))
finish(o, sys.argv[1], 'cloth')
