"""Issue 009 page 7: Richard Turere's lion lights, simplified: a solar panel charges an old car battery; the battery runs a motorcycle's
indicator box; the box makes the bulbs blink; the bulbs face outwards round the pen. Parts and order: his own words, TED, February 2013;
bulbs on outward-facing poles round the pen: Lesilau and others, PLOS ONE, 2018. The number of bulbs here is the paper's choice.
Usage: p07_lights.py out.svg (SIZE=101.33x74)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL
W, H, o = start('101.33x74'); del o[2]
o.append(f'<rect x="-1" y="-1" width="{W+2}" height="{H+2}" fill="{INK}"/>')
cx, cy, rx, ry = 71, 42, 23.5, 22.5
def stick(a, r=1.0): return cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)
o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{SOFT}" fill-opacity="0.35"/>')
for i in range(64):
    x, y = stick(2 * math.pi * i / 64); o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.55" fill="{CLAY}"/>')
text(o, cx, cy + 0.2, 'the pen,', 4.2, 'middle', 'Newsreader', 400, CLAY, True); text(o, cx, cy + 5.0, 'with the cows asleep', 3.6, 'middle', 'Newsreader', 400, CLAY, True)
B = [math.radians(d) for d in (-90, -30, 30, 90, 150, 210)]
wire = ' '.join(f'{x:.2f},{y:.2f}' for x, y in (stick(math.radians(d), 1.0) for d in range(180, 541, 6)))
o.append(f'<polyline points="{wire}" fill="none" stroke="{RED}" stroke-width="0.7"/>')
for k, a in enumerate(B):
    x, y = stick(a, 1.0); q = math.atan2(y - cy, x - cx); lit = k == 0
    if lit:
        for d in (-34, -17, 0, 17, 34):
            t = q + math.radians(d); o.append(f'<line x1="{x+3.0*math.cos(t):.2f}" y1="{y+3.0*math.sin(t):.2f}" x2="{x+(8.6 if d==0 else 7.4)*math.cos(t):.2f}" y2="{y+(8.6 if d==0 else 7.4)*math.sin(t):.2f}" stroke="#fff" stroke-width="0.8"/>')
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.2" fill="{"#fff" if lit else INK}" stroke="#fff" stroke-width="0.6"/>')
# the three boxes
def step(n, x, y, s):
    o.append(f'<circle cx="{x}" cy="{y}" r="2.3" fill="{RED}"/>'); text(o, x, y + 1.15, str(n), 3.1, 'middle', 'Oswald', 700, '#fff'); text(o, x + 3.6, y + 1.15, s, 3.1, 'start', 'Oswald', 600, '#fff', ls=0.3)
o.append(f'<polygon points="4,17 18,10 25,17 11,24" fill="{CRUMB}"/>')
for t in (1/3, 2/3): o.append(f'<line x1="{4+14*t:.2f}" y1="{17-7*t:.2f}" x2="{11+14*t:.2f}" y2="{24-7*t:.2f}" stroke="{INK}" stroke-width="0.4"/><line x1="{4+7*t:.2f}" y1="{17+7*t:.2f}" x2="{18+7*t:.2f}" y2="{10+7*t:.2f}" stroke="{INK}" stroke-width="0.4"/>')
step(1, 6.2, 6.0, 'SOLAR PANEL')
o.append(f'<rect x="4" y="36" width="19" height="11" fill="{CRUMB}"/><rect x="6.5" y="34.4" width="3" height="1.8" fill="{CRUMB}"/><rect x="17.5" y="34.4" width="3" height="1.8" fill="{CRUMB}"/>')
text(o, 8, 43.4, '+', 5, 'middle', 'Oswald', 600, RED); text(o, 19, 43.2, '–', 5, 'middle', 'Oswald', 600, INK)
step(2, 6.2, 31.0, 'OLD CAR BATTERY')
o.append(f'<rect x="4" y="58" width="12" height="9" fill="{RED}"/>'); step(3, 6.2, 54.0, 'INDICATOR BOX'); text(o, 4, 71.6, 'from a motorcycle: it blinks', 3.0, 'start', 'Newsreader', 400, CLAY, True)
o.append(f'<path d="M22.5,20 H40 V41 H23 M13.5,47 V50.2 H36 V61.5 H16" fill="none" stroke="{RED}" stroke-width="0.7"/>')
x, y = stick(math.radians(168)); o.append(f'<path d="M16,64.8 H43 V{y:.2f} H{x:.2f}" fill="none" stroke="{RED}" stroke-width="0.7"/>')
step(4, 65.6, 6.0, 'BULBS, FACING OUT')
finish(o, sys.argv[1], 'lights')
