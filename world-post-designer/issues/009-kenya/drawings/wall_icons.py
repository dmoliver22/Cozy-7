"""Small drawings and the furniture (title, key, scale, border note) of the Kenya wall map. Pictograms in a 10 x 10 box, c = ink or white, b = the ground
behind. No animals, no flags of state, no emblem."""
import math
from common import text, P, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, PINK
def L(o, d, c, w=0.6, f='none'): o.append(f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}"/>')
def candle(o, c, b):
    for x, h in ((1.6, 4), (4.2, 5.4), (6.8, 4.6)):
        o.append(f'<rect x="{x}" y="{10-h}" width="1.7" height="{h}" fill="{c}"/><path d="M{x+0.85},{9.6-h} q-1.3,-1.2 0,-3.2 q1.3,2 0,3.2 Z" fill="{RED}"/>')
def station(o, c, b): L(o, 'M0.4,4.6 L5,1.2 L9.6,4.6 Z', c, 0.5, c); L(o, 'M1.6,5 V9.8 H8.4 V5', c); L(o, 'M4,9.8 V6.8 H6 V9.8', c, 0.5); [L(o, f'M{x},1.4 l1.1,3', RED, 0.55) for x in (3.4, 4.7, 6)]
def satellite(o, c, b): o.append(f'<rect x="4" y="2.6" width="2" height="5.4" fill="{c}"/>'); [o.append(f'<rect x="{x}" y="3.4" width="3" height="3.2" fill="none" stroke="{c}" stroke-width="0.5"/>') for x in (0.4, 6.6)]; L(o, 'M5,2.6 V0.8', RED, 0.5); o.append(f'<circle cx="5" cy="0.8" r="0.7" fill="{RED}"/>')
def tent(o, c, b): L(o, 'M1,3 Q5,4.2 9,3 V8 q-1.3,0.9 -2.7,0 t-2.6,0 t-2.7,0 Z', c, 0.4, RED); L(o, 'M1,1.6 V9.6 M9,1.6 V9.6', c, 0.6)
def honey(o, c, b):
    for i, (x, y) in enumerate(((3, 3.2), (6.6, 3.2), (4.8, 6.4))):
        pts = [(x + 1.95 * math.cos(math.radians(60 * k + 30)), y + 1.95 * math.sin(math.radians(60 * k + 30))) for k in range(6)]; o.append(f'<polygon points="{P(pts)}" fill="{RED if i == 2 else "none"}" stroke="{c}" stroke-width="0.55"/>')
def present(o, c, b): o.append(f'<rect x="1" y="3.6" width="8" height="6" fill="none" stroke="{c}" stroke-width="0.6"/>'); L(o, 'M5,3.6 V9.6 M1,6.2 H9', RED, 0.8); L(o, 'M5,3.4 C2.6,0.4 1.8,3 5,3.4 C8.2,3 7.4,0.4 5,3.4', RED, 0.6)
def cairn(o, c, b): [o.append(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="1.15" fill="{c}"/>') for x, y, r in ((3, 8.8, 2.2), (7.2, 8.8, 2), (5, 6.5, 2.2), (5.2, 4.3, 1.6))]; o.append(f'<circle cx="5" cy="1.8" r="1.1" fill="{RED}"/>')
def grave(o, c, b): o.append(f'<circle cx="5" cy="5.4" r="4.3" fill="none" stroke="{c}" stroke-width="0.6"/><path d="M4,3.6 q3.2,0 3,3.4 q-1.4,1.8 -3.6,0.4" fill="none" stroke="{c}" stroke-width="1"/><circle cx="3.4" cy="3.9" r="0.95" fill="{c}"/><path d="M1.8,2.9 q1.6,-1.6 3.4,-0.5" fill="none" stroke="{RED}" stroke-width="0.6" stroke-dasharray="0.05 1"/>')
def tree(o, c, b): L(o, 'M5,9.8 V5 M5,6.4 L2.6,4 M5,5.8 L7.6,3.8', c, 0.8); o.append(f'<path d="M0.4,4.2 Q1.2,1.4 5,1.4 T9.6,4.2 Q7,3.2 5,3.9 T0.4,4.2 Z" fill="{c}"/>')
def snow(o, c, b): L(o, 'M0.2,9.6 L5,0.8 L9.8,9.6 Z', c, 0.4, c); o.append(f'<path d="M5,1.6 L3,5.2 l1,-0.6 l1,1.4 l1,-1.5 l1,0.9 Z" fill="{b if c == INK else INK}"/>')
def pennants(o, c, b): L(o, 'M0.6,9.8 L5,4.8 L9.4,9.8 Z', c, 0.4, c); L(o, 'M3.8,6 V0.8 M6.2,6 V0.8', c, 0.4); o.append(f'<path d="M3.8,0.8 L0.8,1.9 L3.8,3 Z" fill="none" stroke="{c}" stroke-width="0.4"/><path d="M6.2,0.8 L9.4,1.9 L6.2,3 Z" fill="{RED}"/>')
def bowl(o, c, b): o.append(f'<path d="M0.8,3.6 H9.2 Q9,8.4 5,8.4 T0.8,3.6 Z" fill="{c}"/><rect x="3.4" y="8.2" width="3.2" height="1.3" fill="{c}"/>'); L(o, 'M1.6,5.2 H8.4', RED, 0.7)
def lamp(o, c, b): o.append(f'<circle cx="5" cy="5" r="2.1" fill="{RED}"/>'); [L(o, f'M{5+3.1*math.cos(a):.2f},{5+3.1*math.sin(a):.2f} L{5+4.6*math.cos(a):.2f},{5+4.6*math.sin(a):.2f}', c, 0.6) for a in (k * math.pi / 4 for k in range(8))]
def box(o, c, b): o.append(f'<rect x="0.8" y="3" width="8.4" height="6.6" fill="none" stroke="{c}" stroke-width="0.6"/>'); L(o, 'M2,3 V1.4 H8 V3', c, 0.5); o.append(f'<rect x="3.2" y="5" width="3.6" height="1.9" fill="{RED}"/>')
def key(o, c, b): o.append(f'<circle cx="2.8" cy="5" r="2" fill="none" stroke="{c}" stroke-width="1"/>'); L(o, 'M4.8,5 H9.6 M9.2,5 V7.2 M7.4,5 V6.8', c, 1)
def medal(o, c, b): L(o, 'M2.8,0.6 L5,4.6 L7.2,0.6', RED, 1.1); o.append(f'<circle cx="5" cy="6.9" r="2.6" fill="{c}"/>')
def cup(o, c, b): o.append(f'<path d="M1,4.2 H7.6 V7 Q7.6,9.4 5.2,9.4 H3.4 Q1,9.4 1,7 Z" fill="{c}"/>'); L(o, 'M7.6,5 q2,0 1.8,1.5 t-2,1.4', c, 0.6); L(o, 'M3,3.2 q-0.8,-1.1 0,-2.2 M5.4,3.2 q-0.8,-1.1 0,-2.2', RED, 0.5)
def fire(o, c, b): [o.append(f'<ellipse cx="{x}" cy="8.7" rx="1.5" ry="1.1" fill="{c}"/>') for x in (1.7, 5, 8.3)]; o.append(f'<path d="M5,7.2 q-3,-1.6 -1,-4.2 q0.4,1 0.9,0.6 q-0.4,-1.8 1,-3 q-0.2,1.6 1.1,2.8 q1.2,2.4 -2,3.8 Z" fill="{RED}"/>')
def pot(o, c, b): o.append(f'<path d="M1.2,4 H8.8 Q9.6,9.6 5,9.6 T1.2,4 Z" fill="{c}"/>'); L(o, 'M0.8,4 H9.2', c, 0.8); L(o, 'M3.4,2.8 q-0.8,-1.1 0,-2.2 M6.2,2.8 q-0.8,-1.1 0,-2.2', RED, 0.5)
def bag(o, c, b): o.append(f'<rect x="0.8" y="3.4" width="8.4" height="6" rx="0.9" fill="{c}"/>'); L(o, 'M3.4,3.4 V1.6 H6.6 V3.4', c, 0.7); L(o, 'M5,4.7 V8.1 M3.3,6.4 H6.7', RED, 1.1)
def bowlhole(o, c, b): o.append(f'<path d="M0.8,1.6 H9.2 Q9,6 5.6,6.2 H4.4 Q1,6 0.8,1.6 Z" fill="{c}"/>'); L(o, 'M5,6.8 V9.7', RED, 0.8); L(o, 'M2.2,3 q2.8,1.5 5.6,0', b, 0.45)
def cloth(o, c, b): o.append(f'<rect x="0.4" y="1.6" width="9.2" height="7.2" fill="{RED}" stroke="{c}" stroke-width="0.6"/><rect x="2" y="6.2" width="6" height="1.3" fill="{c}"/><circle cx="5" cy="4.1" r="1.1" fill="{c}"/>')
ICONS = {f.__name__: f for f in (candle, station, satellite, tent, honey, present, cairn, grave, pennants, bowl, lamp, box, key, medal, fire, pot, bag, bowlhole, cloth)}
BORDER = ('Borders are shown as they were run on the ground in 2027.', 'Kenya runs the Ilemi Triangle, and South Sudan claims it.', 'The straight dashed line was agreed in 1914; the crooked',
          'one was surveyed in 1938. The dotted line at sea was set by', 'the International Court of Justice in 2021. In Lake Victoria', 'the border follows islands named in a British order of 1926.',
          'Kenya and Uganda both claim the tiny island of Migingo.', 'This map takes no side.')
def furniture(o, W, H, pr, ey, mmd):
    # title, on the sea
    text(o, 633, 259, 'Kenya', 46, 'end', 'Fraunces', 900, '#fff', ls=-1.0)
    # key
    x, y = 500, 18
    text(o, x, y, 'KEY', 3.2, 'start', 'Oswald', 600, RED, ls=0.6)
    k = [('A story in this issue', 'dot'), ('The Uganda Railway, 1901', 'rail'), ('The border of Kenya', 'line'), ('A border in dispute', 'dash'), ('The sea border of 2021', 'dots'), ('A mountain top', 'peak')]
    for i, (t, s) in enumerate(k):
        yy = y + 6 + 5.4 * i
        if s == 'dot': o.append(f'<circle cx="{x+5}" cy="{yy-1}" r="1.5" fill="{RED}"/>')
        elif s == 'rail': o.append(f'<line x1="{x}" y1="{yy-1}" x2="{x+10}" y2="{yy-1}" stroke="{INK}" stroke-width="0.9"/><line x1="{x}" y1="{yy-1}" x2="{x+10}" y2="{yy-1}" stroke="#fff" stroke-width="0.5" stroke-dasharray="2.2,2.2" stroke-linecap="butt"/>')
        elif s == 'line': o.append(f'<line x1="{x}" y1="{yy-1}" x2="{x+10}" y2="{yy-1}" stroke="{INK}" stroke-width="0.9"/>')
        elif s == 'dash': o.append(f'<line x1="{x}" y1="{yy-1}" x2="{x+10}" y2="{yy-1}" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2.2,1.5" stroke-linecap="butt"/>')
        elif s == 'dots': o.append(f'<line x1="{x}" y1="{yy-1}" x2="{x+10}" y2="{yy-1}" stroke="{SOFT}" stroke-width="0.75" stroke-dasharray="0.01,1.9"/>')
        else: o.append(f'<path d="M{x+3.1},{yy+0.4} L{x+5},{yy-2.9} L{x+6.9},{yy+0.4} Z" fill="{INK}"/>')
        text(o, x + 13, yy, t, 3.6, 'start', 'Newsreader', 400, INK)
    x2 = x + 78
    text(o, x2, y, 'HEIGHT ABOVE THE SEA', 3.2, 'start', 'Oswald', 600, RED, ls=0.6)
    for i, (t, col) in enumerate((('over 3,000 metres', SOFT), ('2,000', '#a39c8e'), ('1,500', PALE), ('1,000', GRAVEL), ('500', CLAY), ('lower', SAND))):
        o.append(f'<rect x="{x2}" y="{y+3+5.4*i-0.2:.2f}" width="10" height="5.4" fill="{col}" stroke="{INK}" stroke-width="0.2"/>'); text(o, x2 + 13, y + 6.6 + 5.4 * i, t, 3.6, 'start', 'Newsreader', 400, INK)
    # scale
    x, y = 12, 411; km = mmd / 111.32
    for i, (a, b) in enumerate(((0, 50), (50, 100), (100, 200))): o.append(f'<rect x="{x+a*km:.2f}" y="{y}" width="{(b-a)*km:.2f}" height="1.6" fill="{INK if i % 2 == 0 else "#fff"}" stroke="{INK}" stroke-width="0.3"/>')
    for a in (0, 50, 100, 200): text(o, x + a * km, y - 1.4, f'{a}{" km" if a == 200 else ""}', 3.1, 'middle' if a else 'start', 'Oswald', 500, INK)
    text(o, x, y + 6.2, 'One millimetre is 2.7 kilometres', 2.8, 'start', 'Oswald', 500, SOFT)
    text(o, x, y + 11, 'Map: The World Post. Frontiers, lakes and rivers: Natural Earth. Places and heights: GeoNames, CC BY 4.0.', 2.6, 'start', 'Newsreader', 400, SOFT)
    # the border note, under the key
    for i, t in enumerate(BORDER): text(o, 500, 66 + 4.7 * i, t, 3.5, 'start', 'Newsreader', 400, INK)
    # the equator
    text(o, 633, ey - 7.4, 'THE EQUATOR', 3.6, 'end', 'Oswald', 600, '#fff', ls=1.2)
    text(o, 633, ey - 2.4, 'Twice a year the noon sun stands straight overhead', 3.6, 'end', 'Newsreader', 400, '#fff', True)
    # what one man said about the mountain
    for i, t in enumerate(('“God lives on Kenya. The', 'Swahilis and the missionaries', 'say that he lives in the sky,', 'but they are wrong.”')): text(o, 347.6, 180 + 5.0 * i, t, 4.05, 'start', 'Newsreader', 400, RED, True)
    for i, t in enumerate(('Wa-ma-heu, on the mountain that', 'gave the country its name')): text(o, 347.6, 200 + 3.9 * i, t, 3.3, 'start', 'Newsreader', 400, INK)
