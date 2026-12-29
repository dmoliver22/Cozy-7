"""Issue 007 page 3: the khipu that holds STRANGE BUT TRUE. A main cord across the page and, in each of the three columns, three
pendant cords; each pendant ends beside its story in a red knot that gives the story's number, by Leland Locke's rule (1912):
a single overhand knot is one; a long knot wound round as many times as the number is two to nine.
Usage: python3 p03_cords.py OUTDIR  (writes top.svg and col1.svg, col2.svg, col3.svg). ROWS must match pages/p03.mjs."""
import sys, os
from common import INK, RED, SOFT, PALE, start, finish
TOP_Y, STRIP_Y = 38.0, 45.0           # page y of the top strip and of the column strips
COLX = [10, 115.33, 220.67]           # column lefts (page x)
ROWS = [[47, 193, 298], [47, 143, 312], [47, 208, 383]]   # page y of each story's kicker, per column
CORD_X = [6.4, 4.2, 2.0]              # within a strip: row 1's cord nearest the text
STRIP_W, STRIP_H = 8.0, 465 - STRIP_Y

def knot(o, x, y, n):
    """Draw the number n (1-9) as a knot whose top is at y; return the y below it."""
    if n == 1:
        o.append(f'<circle cx="{x:.2f}" cy="{y+1.1:.2f}" r="1.05" fill="{RED}"/>')
        o.append(f'<path d="M{x-0.6:.2f},{y+0.6:.2f} Q{x+0.2:.2f},{y+1.1:.2f} {x+0.6:.2f},{y+1.7:.2f}" stroke="#fff" stroke-width="0.25" fill="none"/>')
        return y + 2.2
    L = 1.0 + 0.82 * n
    o.append(f'<rect x="{x-1.05:.2f}" y="{y:.2f}" width="2.1" height="{L:.2f}" rx="1.05" fill="{RED}"/>')
    for i in range(n):
        yy = y + 0.55 + (L - 1.1) * (i + 0.5) / n
        o.append(f'<line x1="{x-0.8:.2f}" y1="{yy-0.3:.2f}" x2="{x+0.8:.2f}" y2="{yy+0.3:.2f}" stroke="#fff" stroke-width="0.22"/>')
    return y + L

def tassel(o, x, y):
    for dx in (-0.5, 0, 0.5):
        o.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{x+dx:.2f}" y2="{y+2.2:.2f}" stroke="{SOFT}" stroke-width="0.3"/>')

if __name__ == '__main__':
    OUT = sys.argv[1]
    # the column strips
    num = 0
    for c, x0 in enumerate(COLX):
        os.environ['SIZE'] = f'{STRIP_W}x{STRIP_H}'
        W, H, o = start('8x420'); del o[2]; o[0] = o[0].replace('<svg ', '<svg preserveAspectRatio="none" ')
        for r, ry in enumerate(ROWS[c]):
            num = c * 3 + r + 1
            cx = CORD_X[r]
            kt = ry - STRIP_Y + 1.2            # knot top, beside the kicker
            o.append(f'<line x1="{cx}" y1="0" x2="{cx}" y2="{kt:.2f}" stroke="{SOFT}" stroke-width="0.55"/>')
            below = knot(o, cx, kt, num)
            o.append(f'<line x1="{cx}" y1="{below:.2f}" x2="{cx}" y2="{below+3.5:.2f}" stroke="{SOFT}" stroke-width="0.55"/>')
            tassel(o, cx, below + 3.5)
        finish(o, os.path.join(OUT, f'col{c+1}.svg'), f'col{c+1}')

    # the main cord, with a loop where each pendant hangs, and a tassel at the right-hand end
    os.environ['SIZE'] = '312x7'
    W, H, o = start('312x7'); del o[2]; o[0] = o[0].replace('<svg ', '<svg preserveAspectRatio="none" ')
    cy = 3.0
    o.append(f'<line x1="0" y1="{cy}" x2="{W-4:.2f}" y2="{cy}" stroke="{SOFT}" stroke-width="1.5"/>')
    x = 0.4
    while x < W - 4.5:
        o.append(f'<line x1="{x:.2f}" y1="{cy+0.7:.2f}" x2="{x+0.9:.2f}" y2="{cy-0.7:.2f}" stroke="{INK}" stroke-width="0.18"/>')
        x += 1.1
    for x0 in COLX:
        for cx in CORD_X:
            px = x0 - 10 + cx
            o.append(f'<ellipse cx="{px:.2f}" cy="{cy:.2f}" rx="0.75" ry="1.35" fill="none" stroke="{INK}" stroke-width="0.3"/>')
            o.append(f'<line x1="{px:.2f}" y1="{cy+1.3:.2f}" x2="{px:.2f}" y2="{H}" stroke="{SOFT}" stroke-width="0.55"/>')
    for dy in (-0.6, 0, 0.6):
        o.append(f'<line x1="{W-4.2:.2f}" y1="{cy:.2f}" x2="{W-0.8:.2f}" y2="{cy+dy*2:.2f}" stroke="{SOFT}" stroke-width="0.35"/>')
    finish(o, os.path.join(OUT, 'top.svg'), 'top')
