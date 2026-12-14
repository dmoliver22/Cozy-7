"""Write your name in hieroglyphs: the 24 one-sound signs with their conventional English letters. 101.33 x 103 mm.
python3 -I alphabet.py out.svg  (needs the Noto Sans Egyptian Hieroglyphs font in fonts.css as 'Hiero')"""
import sys
W, H = 101.33, 103.0
INK = '#1d1b18'; RED = '#B5121B'; SOFT = '#6b665c'; PALE = '#b9b3a6'
# letter, code point, what the sign shows (after Gardiner's sign list; Unicode names carry the Gardiner numbers)
SIGNS = [('A', 0x1313F, 'vulture'), ('B', 0x130C0, 'foot'), ('C', 0x133A1, 'basket (as K)'), ('D', 0x130A7, 'hand'), ('E', 0x131CB, 'reed (as I)'), ('F', 0x13191, 'horned viper'),
         ('G', 0x133BC, 'jar stand'), ('H', 0x13254, 'reed shelter'), ('I', 0x131CB, 'flowering reed'), ('J', 0x13193, 'cobra'), ('K', 0x133A1, 'basket'), ('L', 0x130ED, 'lion'),
         ('M', 0x13153, 'owl'), ('N', 0x13216, 'water'), ('O', 0x1336F, 'lasso'), ('P', 0x132AA, 'stool'), ('Q', 0x1320E, 'hill slope'), ('R', 0x1308B, 'mouth'),
         ('S', 0x132F4, 'folded cloth'), ('T', 0x133CF, 'bread loaf'), ('U', 0x13171, 'quail chick'), ('V', 0x13191, 'viper (as F)'), ('W', 0x13171, 'quail chick'), ('X', None, 'K + S'),
         ('Y', 0x131CC, 'two reeds'), ('Z', 0x13283, 'door bolt')]
EXTRA = [('CH', 0x1337F, 'hobble rope'), ('SH', 0x13219, 'pool'), ('KH', 0x1340D, 'sieve')]
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Newsreader" fill="{INK}">', f'<rect width="{W}" height="{H}" fill="#fff"/>',
     f'<rect x="0.3" y="0.3" width="{W-0.6}" height="{H-0.6}" fill="none" stroke="{INK}" stroke-width="0.3"/>']
def t(x, y, s, size=2.4, anchor='start', fam='Newsreader', weight=400, fill=INK, italic=False, ls=0):
    st = ' font-style="italic"' if italic else ''
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" font-family="{fam}" font-weight="{weight}" fill="{fill}" letter-spacing="{ls}"{st}>{s}</text>')
t(W/2, 6.2, 'WRITE YOUR NAME IN HIEROGLYPHS', 3.6, 'middle', 'Oswald', 500, INK, ls=0.9)
t(W/2, 10.2, 'The 24 one-sound signs, with the English letters museum charts give them', 2.3, 'middle', italic=True, fill=SOFT)
cols, cw = 6, (W - 8) / 6; ch = 13.0; x0, y0 = 4.0, 13.5
cells = SIGNS[:24] + []
for i, (letter, cp, what) in enumerate(SIGNS):
    r, c = divmod(i, cols)
    if r > 4: break
    x, y = x0 + c * cw, y0 + r * ch
    o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{cw:.2f}" height="{ch:.2f}" fill="none" stroke="{PALE}" stroke-width="0.2"/>')
    t(x + 1.4, y + 3.8, letter, 3.8, 'start', 'Oswald', 700, RED if letter in 'CEOVX' else INK)
    if cp:
        o.append(f'<text x="{x+cw/2+1.5:.2f}" y="{y+8.9:.2f}" text-anchor="middle" font-family="Hiero" font-size="7.4" fill="{INK}">&#x{cp:X};</text>')
    else:
        o.append(f'<text x="{x+cw/2+1.5:.2f}" y="{y+8.9:.2f}" text-anchor="middle" font-family="Hiero" font-size="5.8" fill="{INK}">&#x133A1;&#x132F4;</text>')
    t(x + cw/2, y + 12.0, what, 1.8, 'middle', italic=True, fill=SOFT)
# the last row: the two-letter sounds
y = y0 + 5 * ch
for j, (letter, cp, what) in enumerate(EXTRA):
    x = x0 + j * cw
    o.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{cw:.2f}" height="{ch:.2f}" fill="#f6f3ec" stroke="{PALE}" stroke-width="0.2"/>')
    t(x + 1.4, y + 3.8, letter, 3.0, 'start', 'Oswald', 700)
    o.append(f'<text x="{x+cw/2+2.2:.2f}" y="{y+8.9:.2f}" text-anchor="middle" font-family="Hiero" font-size="7.4" fill="{INK}">&#x{cp:X};</text>')
    t(x + cw/2, y + 12.0, what, 1.8, 'middle', italic=True, fill=SOFT)
# a worked example in a cartouche: the paper's name? No: a reader's. Use "AMIRA" (a-m-i-r-a), spelt with vulture, owl, reed, mouth, vulture.
xc = x0 + 3 * cw + 3; cwid = 3 * cw - 9; yc = y + 1.2
o.append(f'<rect x="{xc:.2f}" y="{yc:.2f}" width="{cwid:.2f}" height="8.4" rx="4.2" fill="none" stroke="{INK}" stroke-width="0.4"/>')
o.append(f'<line x1="{xc+cwid+1.0:.2f}" y1="{yc:.2f}" x2="{xc+cwid+1.0:.2f}" y2="{yc+8.4:.2f}" stroke="{INK}" stroke-width="0.6"/>')
o.append(f'<text x="{xc+cwid/2:.2f}" y="{yc+6.4:.2f}" text-anchor="middle" font-family="Hiero" font-size="5.8" fill="{INK}" letter-spacing="0.8">&#x1313F;&#x13153;&#x131CB;&#x1308B;&#x1313F;</text>')
t(xc + cwid/2, yc + 11.0, 'AMIRA in a cartouche, the ring drawn round a royal name', 1.75, 'middle', italic=True, fill=SOFT)
t(4, H - 8.0, 'Red letters have no sign of their own: Egyptian wrote no vowels and had no c, v or x.', 1.9, 'start', fill=SOFT)
t(4, H - 5.3, 'Spell the sound you hear, not the letter you write, and give a double letter one sign.', 1.9, 'start', fill=SOFT)
t(4, H - 2.6, 'Birds and animals face the start of the line. Values after Gardiner’s sign list, 1927.', 1.9, 'start', fill=SOFT)
o.append('</svg>')
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(o))
print('ok')
