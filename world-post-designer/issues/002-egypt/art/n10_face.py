"""Page 10: the frame of the portrait that the police wrote; the words are page text. Only an oval and two shoulders are drawn.   python3 -I art/n10_face.py images"""
import sys, random, math
W, H = 176, 284; cx = W / 2; C, R = '#faf4e6', '#B5121B'
random.seed(4); dots = ''
for i in range(34):
    a, r = random.random() * 6.28, random.random() ** .5; x, y = 139 + 13 * r * math.cos(a), 156 + 12 * r * math.sin(a); dots += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{.45 + random.random()*.5:.2f}" fill="{C}"/>'
open(sys.argv[1] + '/n10-face.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm"><rect width="{W}" height="{H}" fill="#141211"/>'
  f'<path d="M6 {H} C10 266 40 262 {cx-24} 257 L{cx-24} 244 M{W-6} {H} C{W-10} 266 {W-40} 262 {cx+24} 257 L{cx+24} 244" fill="none" stroke="{C}" stroke-width="1"/>'
  f'<path d="M{cx} 10 C{cx+56} 10 {cx+78} 50 {cx+78} 112 C{cx+78} 186 {cx+50} 250 {cx} 250 C{cx-50} 250 {cx-78} 186 {cx-78} 112 C{cx-78} 50 {cx-56} 10 {cx} 10 Z" fill="#141211" stroke="{C}" stroke-width="1"/>{dots}'
  f'<path d="M{cx-24} 191 l4.500 9.500" stroke="{R}" stroke-width="1.6" stroke-linecap="round"/></svg>')
