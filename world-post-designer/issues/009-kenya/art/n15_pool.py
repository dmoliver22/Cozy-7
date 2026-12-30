"""Page 15. The board for Shisima: eight places round the edge, and the water in the middle; three red bugs against three black. n15_pool.py out.svg"""
import math, sys
R = 38; o = ['<svg xmlns="http://www.w3.org/2000/svg" width="96mm" height="96mm" viewBox="-48 -48 96 96">']
P = [(R * math.cos(math.radians(22.5 + 45 * i)), R * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
o.append('<path d="M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in P) + ' Z" fill="none" stroke="#141211" stroke-width="1"/>')
for i in range(4): o.append(f'<path d="M{P[i][0]:.2f},{P[i][1]:.2f} L{P[i+4][0]:.2f},{P[i+4][1]:.2f}" stroke="#141211" stroke-width="1"/>')
for r in (13, 10, 7, 4): o.append(f'<circle r="{r}" fill="{"#fff" if r == 13 else "none"}" stroke="#141211" stroke-width="{.9 if r == 13 else .3}"/>')
for i, (x, y) in enumerate(P):
    f = {4: '#141211', 5: '#141211', 6: '#141211', 0: '#B5121B', 1: '#B5121B', 2: '#B5121B'}.get(i, '#fff')
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="7.6" fill="#fff" stroke="#141211" stroke-width=".9"/>')
    if f != '#fff': o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5.9" fill="{f}"/>')
open(sys.argv[1], 'w').write(''.join(o) + '</svg>')
