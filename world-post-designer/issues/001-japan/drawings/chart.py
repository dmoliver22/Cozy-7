"""Kyoto full-bloom chart, 812-2021, for the page 13 strip. python3 -I chart.py cherry.csv out.svg"""
import sys, math
W, H = 206.0, 44.0            # mm: the picture area of the 206 x 54 frame under its caption
L, R, T, B = 15.0, 5.0, 3.5, 7.5   # margins
rows = [l.strip().split(';') for l in open(sys.argv[1], encoding='utf-8')][1:]
data = {int(r[0]): int(r[1]) for r in rows if r[1] != 'NA'}
data[2021] = 85                 # 26 March 2021, the date in the story (the dataset ends in 2015)
X0, X1 = 800, 2030; Y0, Y1 = 79, 130   # 20 March .. 10 May (day of year, common year)
def x(y): return L + (y - X0) / (X1 - X0) * (W - L - R)
def yy(d): return T + (Y1 - d) / (Y1 - Y0) * (H - T - B)
RED = '#B5121B'; INK = '#1d1b18'; GREY = '#9b958a'
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Oswald" fill="{INK}">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']
# horizontal guides with date labels
for d, lab in [(79, '20 Mar'), (91, '1 Apr'), (100, '10 Apr'), (110, '20 Apr'), (121, '1 May'), (130, '10 May')]:
    o.append(f'<line x1="{L}" x2="{W-R}" y1="{yy(d):.2f}" y2="{yy(d):.2f}" stroke="#ddd8cc" stroke-width="0.18"/>')
    o.append(f'<text x="{L-1.2}" y="{yy(d)+0.8:.2f}" text-anchor="end" font-size="2.1" fill="#5b564d">{lab}</text>')
# year ticks
for yv in range(800, 2031, 100):
    o.append(f'<line x1="{x(yv):.2f}" x2="{x(yv):.2f}" y1="{H-B}" y2="{H-B+0.9}" stroke="{GREY}" stroke-width="0.2"/>')
    if yv % 200 == 0:
        o.append(f'<text x="{x(yv):.2f}" y="{H-B+3.4}" text-anchor="middle" font-size="2.1" fill="#5b564d">{yv}</text>')
o.append(f'<line x1="{L}" x2="{W-R}" y1="{H-B}" y2="{H-B}" stroke="{INK}" stroke-width="0.25"/>')
# dots
for yv, d in sorted(data.items()):
    o.append(f'<circle cx="{x(yv):.2f}" cy="{yy(d):.2f}" r="0.42" fill="{INK}" fill-opacity="0.82"/>')
# 50-year running mean (centred window, needs 10 dated years)
pts = []
for yv in range(812, 2022):
    win = [data[k] for k in range(yv - 25, yv + 25) if k in data]
    if len(win) >= 10: pts.append((x(yv), yy(sum(win) / len(win))))
path = 'M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts)
o.append(f'<path d="{path}" fill="none" stroke="{RED}" stroke-width="0.45" stroke-linejoin="round"/>')
# 2021 ring and labels
cx, cy = x(2021), yy(85)
o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="1.5" fill="none" stroke="{RED}" stroke-width="0.4"/>')
o.append(f'<text x="{cx-2.6:.2f}" y="{cy+0.7:.2f}" text-anchor="end" font-size="2.2" font-weight="500" fill="{RED}">26 MARCH 2021</text>')
o.append(f'<text x="{x(805):.2f}" y="{yy(83.2):.2f}" font-size="2.2" font-family="Newsreader" font-style="italic" fill="#5b564d">Each dot is a year with a written record of full bloom in Kyoto; the red line is the fifty-year running average.</text>')
o.append(f'<text x="{x(805):.2f}" y="{yy(80.2):.2f}" font-size="2.0" font-family="Newsreader" font-style="italic" fill="#5b564d">Latest on record: 4 May 1323. Earliest before 2021: 27 March 1409.</text>')
o.append('</svg>')
open(sys.argv[2], 'w', encoding='utf-8').write('\n'.join(o))
latest = max(data, key=data.get); print('dots', len(data), 'latest', latest, data[latest], 'mean-line points', len(pts))
