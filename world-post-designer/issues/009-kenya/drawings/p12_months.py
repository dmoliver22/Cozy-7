"""Issue 009 page 12: the siege of Fort Jesus as thirty-three squares, one for each month from 13 March 1696 to 13 December 1698
(each square runs from the 13th to the 13th). Dates and numbers: Boxer and Azevedo, Fort Jesus (1960), pp. 58-72 [read].
Black: Portuguese governors. Red: Prince Dau of Faza, from the death of Mogo de Mello on 28 August 1697 until a new governor was
named before the ships sailed on 19 January 1698. Usage: p12_months.py out.svg (SIZE=312x33)."""
import datetime as D, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, INK, RED, SOFT, PALE
W, H, o = start('312x33'); del o[2]
N = 33; g = 0.9; w = (W - g * (N - 1)) / N; Y0 = 11.6
def month(i): m = 2 + i; return D.date(1696 + m // 12, m % 12 + 1, 13)
def X(d):
    for i in range(N):
        a, b = month(i), month(i + 1)
        if a <= d <= b: return i * (w + g) + w * (d - a).days / (b - a).days
a, b = X(D.date(1697, 8, 28)), X(D.date(1698, 1, 19))
for i in range(N):
    x = i * (w + g); o.append(f'<rect x="{x:.2f}" y="{Y0}" width="{w:.2f}" height="{w:.2f}" fill="{INK}"/>')
    l, r = max(x, a), min(x + w, b)
    if r > l: o.append(f'<rect x="{l:.2f}" y="{Y0}" width="{r-l:.2f}" height="{w:.2f}" fill="{RED}"/>')
    text(o, x + w / 2, Y0 + w / 2 + 1.35, str(i + 1), 3.8, 'middle', 'Oswald', 500, '#fff')
def top(x, n, s, anchor='start', c=INK):
    text(o, x, 4.6, n, 5.6, anchor, 'Oswald', 700, c); text(o, x, 9.2, s, 3.05, anchor, 'Newsreader', 400, INK, True)
top(0, '2,500 ARMED', 'and, it was said, 3,000 others in the dry moat'); top(a, '22', 'and a few women, on 28 August 1697', 'start', RED); top(W, '15', 'on 12 December 1698', 'end')
yb = Y0 + w
def ev(d, l1, l2, anchor='start', dx=0.0, c=INK):
    x = X(d); o.append(f'<line x1="{x:.2f}" y1="{yb+0.5:.2f}" x2="{x:.2f}" y2="{yb+3.4:.2f}" stroke="{c}" stroke-width="0.45"/>')
    text(o, x + dx, yb + 6.8, l1, 3.0, anchor, 'Oswald', 600, c, ls=0.2); text(o, x + dx, yb + 10.7, l2, 3.05, anchor, 'Newsreader', 400, INK, True)
ev(D.date(1696, 3, 13), '13 MARCH 1696', 'the ships from Oman sail in'); ev(D.date(1696, 10, 23), '23 OCTOBER', 'the first governor dies of fever')
ev(D.date(1697, 7, 20), '20 JULY 1697', 'the walls hold', 'end', 0.3); ev(D.date(1697, 8, 28), '28 AUGUST', 'Prince Dau takes over', 'start', 0, RED)
ev(D.date(1698, 1, 19), '19 JANUARY 1698', 'he sails away', 'start', 0, RED); ev(D.date(1698, 12, 13), '13 DECEMBER 1698', 'the fort falls', 'end')
print('w', round(w, 2), 'bottom', round(yb + 11.5, 1)); finish(o, sys.argv[1], 'months')
