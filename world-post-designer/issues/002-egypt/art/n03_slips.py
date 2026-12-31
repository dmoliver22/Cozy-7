"""Page 3: ten slips of pigeon post, eight that got through and two that came down. python3 -P art/n03_slips.py images"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../010-china/art'))
from latin import word
out = sys.argv[1]; W, H, w, h = 60, 88, 50, 6.7; L = []
def slip(x, y, rot, fill='#ffffff', ink='#141211'):
    L.append(f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="{fill}"/>{word("The pigeons have arrived.", 0, 1.55, 4.55, ink, face="WPPoster-700")}</g>')
for i in range(8): slip(33 if i % 2 else 28, 4 + i * 7.75, 0)
slip(27, 74.2, -13, '#141211', '#ffffff'); slip(33, 82.2, 7, '#141211', '#ffffff')
open(out + '/n03-slips.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">{"".join(L)}</svg>')
