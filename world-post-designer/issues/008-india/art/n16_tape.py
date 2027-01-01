"""Page 16: a telegraph tape running down the page, the words again in Morse at the right of each line; and the name on the last line of the rock, for the answer.
Usage: python3 -P art/n16_tape.py <out> <Ramgarh-plate-XLIII-b-the-writing.png>"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *; from PIL import Image
MORSE = dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ', '.- -... -.-. -.. . ..-. --. .... .. .--- -.- .-.. -- -. --- .--. --.- .-. ... - ..- ...- .-- -..- -.-- --..'.split()))
ROWS = ['LION FIGHTING', 'WITH STATION', 'SEND URGENT', 'SUCCOUR']; W, H, P, T, L, R = 312, 148, 36, 31, 22, 290
o, back = [], []
def units(s):                                                  # (length, mark) in Morse units
    u = []
    for wi, w in enumerate(s.split()):
        if wi: u.append((7, 0))
        for i, c in enumerate(w):
            if i: u.append((3, 0))
            for k, m in enumerate(MORSE[c]):
                if k: u.append((1, 0))
                u.append((3 if m == '-' else 1, 1))
    return u
WORDS = [('LION', 'FIGHTING'), ('WITH', 'STATION'), ('SEND', 'URGENT', 'SUCCOUR')]
for i, s in enumerate(ROWS):
    y = 2 + i * P; a, b = (0 if i == 0 else L), R
    o.append(shape([(a, y), (b, y), (b, y + T), (a, y + T)], CREAM) if i < 3 else shape([(a, y), (b, y), (b, y + T), (a, y + T), (a + 8, y + T / 2)], CREAM))
    if i < 3:
        x, q = (R, 1) if i % 2 == 0 else (L, -1); y1 = y + P
        back.append(f'<path d="M{x} {y} C{x+q*17} {y} {x+q*17} {y1+T} {x} {y1+T} L{x} {y1} C{x+q*4} {y1} {x+q*4} {y+T} {x} {y+T}Z" fill="{mix(.74)}"/>')
        g = 9.5; y0 = y + T / 2 - (len(WORDS[i]) - 1) * g / 2
        for j, w in enumerate(WORDS[i]):
            x = 184
            for n, m in units(w):
                if m: o.append(f'<rect x="{x:.2f}" y="{y0 + j * g - 1.7:.2f}" width="{n * 1.3:.2f}" height="3.4" fill="#B5121B"/>')
                x += n * 1.3
            print(w, 'ends', round(x, 1))
save('n16-tape', W, H, back + o)
im = Image.open(sys.argv[2]).convert('L'); x0, y0, w, h = 940, 1150, 1125, 520; s = im.crop((x0, y0, x0 + w, y0 + h)).point([round(0x14 + (255 - 0x14) * v / 255) for v in range(256)]); s.save(sys.argv[1] + '/n16-his-name.png', optimize=True); print('his name', w, h)
