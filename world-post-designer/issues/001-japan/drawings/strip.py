"""Where a lost wallet goes: five line-drawn vignettes on a dotted route, 206 x 29.25 mm. python3 -I strip.py out.svg"""
import sys
W, H = 206.0, 29.25
INK = '#1d1b18'; RED = '#B5121B'; SOFT = '#6b665c'
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Oswald" fill="{INK}" stroke-linecap="round" stroke-linejoin="round">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']
def lab(x, y, text, size=2.2, anchor='middle', weight=400, fill=INK, italic=False):
    fam = ' font-family="Newsreader" font-style="italic"' if italic else ''
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{fill}"{fam}>{text}</text>')
S = f'stroke="{INK}" stroke-width="0.32" fill="none"'
def wallet(x, y):   # pavement kerb and a wallet lying on it
    o.append(f'<line x1="{x-9}" y1="{y+5.2}" x2="{x+9}" y2="{y+5.2}" {S}/>')
    o.append(f'<line x1="{x-9}" y1="{y+6.2}" x2="{x+9}" y2="{y+6.2}" stroke="{INK}" stroke-width="0.2"/>')
    o.append(f'<rect x="{x-4.5}" y="{y-1.5}" width="9" height="6" rx="0.8" transform="rotate(-8 {x} {y+1.5})" {S}/>')
    o.append(f'<path d="M{x-4.5},{y+0.6} h9 M{x+1.2},{y+0.6} v3.9" transform="rotate(-8 {x} {y+1.5})" {S}/>')
    o.append(f'<circle cx="{x+2.9}" cy="{y+2.6}" r="0.55" transform="rotate(-8 {x} {y+1.5})" fill="{INK}"/>')
def koban(x, y):    # a small two-storey police box with its red lamp
    o.append(f'<rect x="{x-5}" y="{y-3}" width="10" height="10" {S}/>')
    o.append(f'<path d="M{x-6},{y-3} h12 M{x-5},{y+1.5} h10 M{x-1.3},{y+7} v-4 h2.6 v4 M{x-4},{y-1.6} h2 v2 h-2z M{x+2},{y-1.6} h2 v2 h-2z" {S}/>')
    o.append(f'<line x1="{x}" y1="{y-3}" x2="{x}" y2="{y-5}" {S}/><circle cx="{x}" cy="{y-5.6}" r="0.8" fill="{RED}"/>')
def centre(x, y):   # the Iidabashi building: wide, four floors of windows
    o.append(f'<rect x="{x-11}" y="{y-5}" width="22" height="12" {S}/>')
    for r in range(3):
        for c in range(6):
            o.append(f'<rect x="{x-9.6+c*3.3}" y="{y-3.6+r*2.7}" width="1.7" height="1.5" {S}/>')
    o.append(f'<path d="M{x-2},{y+7} v-3 h4 v3 M{x-12},{y+7} h24" {S}/>')
def person(x, y, bag=False):
    o.append(f'<circle cx="{x}" cy="{y-4.2}" r="1.4" {S}/>')
    o.append(f'<path d="M{x},{y-2.8} v5.2 M{x-2.4},{y-0.6} h4.8 M{x},{y+2.4} l-1.9,4 M{x},{y+2.4} l1.9,4" {S}/>')
    if bag: o.append(f'<rect x="{x+2.2}" y="{y-0.4}" width="2.6" height="1.8" rx="0.3" {S}/>')
def government(x, y):   # the twin towers of the Tokyo Metropolitan Government building
    o.append(f'<path d="M{x-7},{y+7} v-9 h4 v-4 h2 v4 h2 v-4 h2 v4 h4 v9 z M{x-5},{y+7} v-4 h10 v4" {S}/>')
    for yy in (y-0.5, y+1.5, y+3.5):
        o.append(f'<line x1="{x-5.5}" y1="{yy}" x2="{x+5.5}" y2="{yy}" stroke="{INK}" stroke-width="0.18"/>')
y0 = 12.5
route = f'stroke="{SOFT}" stroke-width="0.35" stroke-dasharray="0.3 1.1" fill="none"'
def arrow(xx, yy): o.append(f'<path d="M{xx-1.4},{yy-1} l1.6,1 l-1.6,1" stroke="{SOFT}" stroke-width="0.35" fill="none"/>')
o.append(f'<path d="M19,{y0+1} H33 M46,{y0+1} H62 M88,{y0+1} H98 M98,{y0+1} V4 H104 M98,{y0+1} H104 M98,{y0+1} V21.5 H104" {route}/>')
for xx, yy in [(33, y0+1), (62, y0+1), (104, 4), (104, y0+1), (104, 21.5)]: arrow(xx, yy)
wallet(10, y0 - 1); koban(40, y0 - 1); centre(76, y0 - 1)
def small_person(x, y, coin=False):
    o.append(f'<circle cx="{x}" cy="{y-2.6}" r="0.9" {S}/>')
    o.append(f'<path d="M{x},{y-1.7} v3.2 M{x-1.6},{y-0.4} h3.2 M{x},{y+1.5} l-1.2,2.4 M{x},{y+1.5} l1.2,2.4" {S}/>')
    if coin: o.append(f'<circle cx="{x+2.4}" cy="{y-0.6}" r="0.75" {S}/>')
def small_gov(x, y):
    o.append(f'<path d="M{x-3.4},{y+3.6} v-4.2 h1.8 v-2.6 h1.2 v2.6 h0.8 v-2.6 h1.2 v2.6 h1.8 v4.2 z" {S}/>')
small_person(110, 4, coin=False); small_person(110, y0 + 1, coin=True); small_gov(110, y0 + 8.5)
def row(y, head, note):
    o.append(f'<text x="116" y="{y+0.8:.2f}" font-size="2.1" font-weight="500">{head}<tspan font-family="Newsreader" font-style="italic" font-weight="400" fill="{SOFT}" font-size="2.0"> · {note}</tspan></text>')
row(4, 'THE OWNER', 'who must give the finder a reward of 5 to 20 per cent of its value')
row(y0 + 1, 'THE FINDER', 'if no owner comes forward within three months')
row(y0 + 8.5, 'TOKYO METROPOLITAN GOVERNMENT', 'if neither claims it: sold, and the money goes into the budget')
lab(10, y0 + 10.4, 'FOUND IN THE STREET', 2.0, weight=500)
lab(40, y0 + 10.4, 'THE NEAREST KŌBAN', 2.0, weight=500); lab(40, y0 + 13.2, 'logged, then sent on', 2.0, fill=SOFT, italic=True)
lab(76, y0 + 10.4, 'LOST AND FOUND CENTER, IIDABASHI', 2.0, weight=500); lab(76, y0 + 13.2, 'held until three months are up', 2.0, fill=SOFT, italic=True)
o.append('</svg>')
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(o)); print('strip written')
