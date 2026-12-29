"""Page 15: Fibonacci's rabbits as a family tree, month by month, with boxes for the reader to carry on to the end of the year.
The rule is Leonardo of Pisa's own (Liber abbaci, 1202; Boncompagni's edition, Rome, 1857, pp. 283-284): one pair, which breeds at
once, "in the first month"; every pair bears another pair each month, and a new pair begins to breed "in the second month after
their birth". So his counts run 1 (the start), 2, 3, 5, 8, 13 ... and 377 at the end of the twelfth month. The tree is computed
here from that rule, and the counts are checked against his. The answer is not printed in the drawing.
Run: python3 p15_rabbits.py out.svg"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, PINK, start, text, P, finish

W, H, o = start('206.67x146')
del o[2]

# --- the rule, computed -------------------------------------------------------------------------------------------------
ROWS = 6                                  # the start and months 1-5 are drawn
pairs = {0: {'born': -1, 'parent': None}}  # the first pair is grown and breeds in month 1
order = [[0]]
for m in range(1, 13):
    row = []
    for p in order[-1]:
        row.append(p)
        if m >= pairs[p]['born'] + 2:     # breeds from the second month after its birth
            n = len(pairs); pairs[n] = {'born': m, 'parent': p}; row.append(n)
    order.append(row)
counts = [len(r) for r in order]
assert counts == [1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377], counts

# --- layout -------------------------------------------------------------------------------------------------------------
LX, TX0, TX1 = 1.0, 36.0, 176.0           # labels, tree left and right
Y0, DY, R = 21.0, 15.6, 2.8
last = order[ROWS - 1]
col = {p: TX0 + i * (TX1 - TX0) / (len(last) - 1) for i, p in enumerate(last)}
rowy = lambda m: Y0 + m * DY

# legend
cx = LX + R
o.append(f'<circle cx="{cx + 0.3}" cy="5.6" r="{R * 0.8}" fill="{INK}"/>')
text(o, cx + 4.6, 6.6, 'a grown pair: next month it will have a new pair', size=2.75)
cx2 = 82.0
o.append(f'<circle cx="{cx2}" cy="5.6" r="{R * 0.8}" fill="#fff" stroke="{RED}" stroke-width="0.6"/>')
text(o, cx2 + 4.3, 6.6, 'a pair born this month: it grows up for a month first', size=2.75)
text(o, W - 1.0, 6.6, 'PAIRS', size=2.6, anchor='end', fam='Oswald', weight=500, fill=SOFT, ls=0.4)
o.append(f'<line x1="{LX}" y1="10.4" x2="{W - 1.0}" y2="10.4" stroke="{INK}" stroke-width="0.5"/>')

# lines: each pair runs straight down through the months; a birth is a line from parent to child
for m in range(1, ROWS):
    y0, y1 = rowy(m - 1), rowy(m)
    for p in order[m]:
        if pairs[p]['born'] == m:
            o.append(f'<line x1="{col[pairs[p]["parent"]]:.2f}" y1="{y0:.2f}" x2="{col[p]:.2f}" y2="{y1:.2f}" stroke="{RED}" stroke-width="0.45"/>')
        else:
            o.append(f'<line x1="{col[p]:.2f}" y1="{y0:.2f}" x2="{col[p]:.2f}" y2="{y1:.2f}" stroke="{INK}" stroke-width="0.45"/>')
# the pairs carry on below the last drawn month
for p in order[ROWS - 1]:
    x = col[p]
    o.append(f'<line x1="{x:.2f}" y1="{rowy(ROWS - 1):.2f}" x2="{x:.2f}" y2="{rowy(ROWS - 1) + 6.5:.2f}" stroke="{PALE}" stroke-width="0.45" stroke-dasharray="0.8 1.2"/>')

names = ['START', 'MONTH 1', 'MONTH 2', 'MONTH 3', 'MONTH 4', 'MONTH 5']
for m in range(ROWS):
    y = rowy(m)
    o.append(f'<line x1="{LX}" y1="{y:.2f}" x2="{TX0 - 6:.2f}" y2="{y:.2f}" stroke="{GRAVEL}" stroke-width="0.3" stroke-dasharray="0.6 1"/>')
    text(o, LX, y - 1.2, names[m], size=2.9, fam='Oswald', weight=500, ls=0.35)
    for p in order[m]:
        x = col[p]
        if pairs[p]['born'] == m:
            o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{R}" fill="#fff" stroke="{RED}" stroke-width="0.6"/>')
        else:
            o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{R}" fill="{INK}"/>')
    text(o, W - 1.0, y + 2.4, str(counts[m]), size=7.0, anchor='end', fam='Fraunces', weight=700, fill=RED if m else INK)

# --- carry on -----------------------------------------------------------------------------------------------------------
yb = rowy(ROWS - 1) + 13.5
o.append(f'<line x1="{LX}" y1="{yb:.2f}" x2="{W - 1.0}" y2="{yb:.2f}" stroke="{INK}" stroke-width="0.5"/>')
text(o, LX, yb + 6.0, 'NOW CARRY ON', size=3.4, fam='Oswald', weight=600, fill=RED, ls=0.4)
text(o, LX, yb + 10.6, 'Write in the pairs for', size=2.7, italic=True, fill=SOFT)
text(o, LX, yb + 14.0, 'each month to the end', size=2.7, italic=True, fill=SOFT)
text(o, LX, yb + 17.4, 'of the year.', size=2.7, italic=True, fill=SOFT)
bx0, bw, gap = 36.0, 21.6, 2.2
for i, m in enumerate(range(6, 13)):
    x = bx0 + i * (bw + gap)
    last_box = m == 12
    o.append(f'<rect x="{x:.2f}" y="{yb + 3.0:.2f}" width="{bw}" height="5.2" fill="{RED if last_box else SAND}"/>')
    text(o, x + bw / 2, yb + 6.8, f'MONTH {m}', size=2.75, anchor='middle', fam='Oswald', weight=500, fill='#fff' if last_box else INK, ls=0.35)
    o.append(f'<rect x="{x:.2f}" y="{yb + 8.2:.2f}" width="{bw}" height="12.5" fill="#fff" stroke="{RED if last_box else INK}" stroke-width="{0.8 if last_box else 0.4}"/>')
text(o, bx0 + 6 * (bw + gap) + bw / 2, yb + 24.6, 'the end of the year', size=2.6, anchor='middle', italic=True, fill=RED)
text(o, bx0, yb + 24.6, 'Tip: look at the last two numbers each time.', size=2.6, italic=True, fill=SOFT)
finish(o, sys.argv[1], 'p15 rabbits')
