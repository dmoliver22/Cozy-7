"""Issue 008 · page 14: August 2027 as a calendar, with the partial eclipse of the Sun on Monday 2 August drawn for four
cities at their moment of greatest eclipse.
Sources: DoPT Office Memorandum F.No.12/2/2023-JCA of 16 July 2026 (holidays in central government offices, 2027: Sunday
15 August, Independence Day and Milad-un-Nabi, gazetted, and Parsi New Year, restricted; Tuesday 17 August, Raksha Bandhan,
restricted; Wednesday 25 August, Janmashtami, gazetted). Moon phases: our calculation (Meeus ch. 49; PyEphem agrees):
new 2 Aug 15:35, first quarter 9 Aug 10:24, full 17 Aug 12:58, last quarter 25 Aug 07:57, new 31 Aug 23:11 IST.
Eclipse: local circumstances computed for this paper from NASA's Besselian elements (Eclipse Predictions by Fred Espenak,
NASA's GSFC); magnitude = fraction of the Sun's diameter covered: Kanyakumari 17:00, 0.613; Mumbai 16:42, 0.432; Delhi
16:29, 0.169; Kolkata 16:44, 0.138. The direction of each bite, as seen in the sky with the zenith up, and the Moon/Sun size
ratio, from PyEphem topocentric positions at the same moments (scripts/P14_bite.py; its magnitudes agree with NASA's to 0.001).
Usage: p14_month.py out.svg (SIZE=WxH in mm)."""
import os, math
from common import *

W, H, o = start('98x118')
o[2] = ''
M = 1.0
# ---- the calendar -----------------------------------------------------------------------------------------------------
text(o, M, 6.2, 'AUGUST 2027', 6.4, 'start', 'Oswald', 600, INK, ls=0.4)
text(o, W - M, 6.2, 'INDIAN STANDARD TIME', 2.5, 'end', 'Oswald', 500, SOFT, ls=0.3)
gx0, gy0 = M, 10.5
CWD = (W - 2 * M) / 7
RH = 10.2
days = ['SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT']
for i, d in enumerate(days):
    text(o, gx0 + (i + 0.5) * CWD, gy0 + 2.6, d, 2.3, 'middle', 'Oswald', 500, SOFT, ls=0.3)
top = gy0 + 4.0
o.append(f'<line x1="{gx0}" y1="{top:.2f}" x2="{W - M}" y2="{top:.2f}" stroke="{INK}" stroke-width="0.35"/>')
HOL = {15: 'gaz', 25: 'gaz', 17: 'opt'}
cells = {}
for day in range(1, 32):
    k = day - 1                      # 1 August 2027 is a Sunday
    r, c = divmod(k, 7)
    x, y = gx0 + c * CWD, top + r * RH
    cells[day] = (x, y)
    if day in (15, 25):
        o.append(f'<rect x="{x + 0.25:.2f}" y="{y + 0.25:.2f}" width="{CWD - 0.5:.2f}" height="{RH - 0.5:.2f}" fill="{PINK}"/>')
    col = RED if day in (15, 25) else INK
    text(o, x + 1.1, y + 4.3, str(day), 4.0, 'start', 'Oswald', 500, col)
    if day == 17:
        o.append(f'<rect x="{x + 0.5:.2f}" y="{y + 0.5:.2f}" width="{CWD - 1:.2f}" height="{RH - 1:.2f}" fill="none" stroke="{RED}" stroke-width="0.3" stroke-dasharray="0.8 0.6"/>')
for r in range(1, 6):
    yy = top + r * RH
    o.append(f'<line x1="{gx0}" y1="{yy:.2f}" x2="{W - M}" y2="{yy:.2f}" stroke="{PALE}" stroke-width="0.2"/>')
bot = top + 5 * RH
for c in range(1, 7):
    xx = gx0 + c * CWD
    o.append(f'<line x1="{xx:.2f}" y1="{top:.2f}" x2="{xx:.2f}" y2="{bot:.2f}" stroke="{PALE}" stroke-width="0.2"/>')

def moon(x, y, r, phase):           # phase: 'new', 'fq', 'full', 'lq' (lit side as seen from India: first quarter lit on the right)
    if phase == 'new':
        o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{INK}"/>'); return
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="0.3"/>')
    if phase == 'fq':
        o.append(f'<path d="M{x:.2f},{y - r:.2f} A{r},{r} 0 0 0 {x:.2f},{y + r:.2f} Z" fill="{INK}"/>')
    if phase == 'lq':
        o.append(f'<path d="M{x:.2f},{y - r:.2f} A{r},{r} 0 0 1 {x:.2f},{y + r:.2f} Z" fill="{INK}"/>')

def mark(day, s, size=2.05, fill=INK, dy=0, italic=False):
    x, y = cells[day]
    lines = s.split('|')
    for i, l in enumerate(lines):
        text(o, x + CWD / 2, y + 6.7 + dy + i * 2.3, l, size, 'middle', 'Newsreader', 400, fill, italic=italic)

def sunbite(cx, cy, R, dx, dy, k, idn, edge=RED):
    o.append(f'<clipPath id="{idn}"><circle cx="{cx:.3f}" cy="{cy:.3f}" r="{R}"/></clipPath>')
    o.append(f'<circle cx="{cx:.3f}" cy="{cy:.3f}" r="{R}" fill="{PINK}" stroke="{edge}" stroke-width="0.35"/>')
    o.append(f'<circle cx="{cx + dx * R:.3f}" cy="{cy - dy * R:.3f}" r="{k * R:.3f}" fill="{INK}" clip-path="url(#{idn})"/>')

# Monday 2: the eclipse and the new moon
x, y = cells[2]
sunbite(x + CWD - 3.0, y + 2.9, 1.9, -0.857, -0.849, 1.073, 'cal2')
mark(2, 'eclipse;|new moon')
x, y = cells[9]; moon(x + CWD - 3.0, y + 2.9, 1.6, 'fq'); mark(9, 'first|quarter')
x, y = cells[13]
for j in range(3):
    o.append(f'<line x1="{x + CWD - 6.4 + j * 1.2:.2f}" y1="{y + 1.4 + j * 0.4:.2f}" x2="{x + CWD - 4.2 + j * 1.2:.2f}" y2="{y + 4.0 + j * 0.4:.2f}" stroke="{INK}" stroke-width="0.3"/>')
mark(13, 'Perseid|meteors')
mark(15, 'Independence|Day', size=1.88, fill=RED)
x, y = cells[17]; moon(x + CWD - 3.0, y + 2.9, 1.6, 'full'); mark(17, 'Raksha|Bandhan')
x, y = cells[25]; moon(x + CWD - 3.0, y + 2.9, 1.6, 'lq'); mark(25, 'Janmash-|tami', fill=RED)
x, y = cells[31]; moon(x + CWD - 3.0, y + 2.9, 1.6, 'new'); mark(31, 'new|moon')

# key
ky = bot + 4.2
o.append(f'<rect x="{M}" y="{ky - 2.4:.2f}" width="3" height="3" fill="{PINK}"/>')
text(o, M + 4.2, ky, 'Holidays in central government offices in Delhi.', 2.45, 'start', fill=INK)
o.append(f'<rect x="{M}" y="{ky + 1.3:.2f}" width="3" height="3" fill="none" stroke="{RED}" stroke-width="0.3" stroke-dasharray="0.8 0.6"/>')
text(o, M + 4.2, ky + 3.7, 'A restricted holiday, which staff may choose to take.', 2.45, 'start', fill=INK)
mx = M + 0.0; my = ky + 7.4
for ph, lab in [('new', 'new moon'), ('fq', 'first quarter'), ('full', 'full moon'), ('lq', 'last quarter')]:
    moon(mx + 1.5, my - 0.85, 1.3, ph); text(o, mx + 4.2, my, lab, 2.45, 'start'); mx += 24.5
ky += 3.7

# ---- the eclipse ------------------------------------------------------------------------------------------------------
ey = ky + 6.4
o.append(f'<line x1="{M}" y1="{ey:.2f}" x2="{W - M}" y2="{ey:.2f}" stroke="{INK}" stroke-width="0.35"/>')
text(o, M, ey + 4.6, 'THE SUN AT 4–5 P.M. ON MONDAY 2 AUGUST', 2.9, 'start', 'Oswald', 600, INK, ls=0.3)
CITY = [('KANYAKUMARI', '5.00 p.m.', '61%', -0.697, -0.472, 1.070),
        ('MUMBAI', '4.42 p.m.', '43%', -0.857, -0.849, 1.073),
        ('DELHI', '4.29 p.m.', '17%', -0.990, -1.422, 1.073),
        ('KOLKATA', '4.44 p.m.', '14%', -1.192, -1.336, 1.069)]
R = 6.3
cw = (W - 2 * M) / 4
for i, (nm, t, pc, dx, dy, k) in enumerate(CITY):
    cx = M + (i + 0.5) * cw; cy = ey + 13.9
    sunbite(cx, cy, R, dx, dy, k, f'ecl{i}')
    text(o, cx, cy + R + 4.0, nm, 2.5, 'middle', 'Oswald', 600, INK, ls=0.3)
    o.append(f'<text x="{cx:.2f}" y="{cy + R + 6.9:.2f}" text-anchor="middle" font-size="2.6" font-family="Newsreader">{t} · <tspan font-family="Oswald" font-weight="600" fill="{RED}">{pc}</tspan></text>')
ny = ey + 13.9 + R + 11.2
for l in ['Greatest eclipse, as seen in the sky, top towards the zenith; the figure in red is the share of the',
          'Sun’s width hidden. Never look at the Sun without a proper filter. After NASA’s predictions.']:
    text(o, M, ny, l, 2.2, 'start', fill=SOFT, italic=True); ny += 2.8
print('bottom', round(ny, 1), 'of', H)
finish(o, os.sys.argv[1], 'p14-month')
