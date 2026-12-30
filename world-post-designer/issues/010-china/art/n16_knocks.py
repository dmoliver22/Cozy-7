"""Nine knocks, and ten that came back. python3 -I art/n16_knocks.py <out.svg>"""
import sys
R, P = 3.9, 11.9; o = [f'<circle cx="{4 + i * P:.2f}" cy="{y}" r="{R}" fill="{c}"/>' for y, n, c in ((4, 9, '#faf4e6'), (18, 10, '#b5121b')) for i in range(n)]
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 116 22" width="116mm" height="22mm">{"".join(o)}</svg>')
