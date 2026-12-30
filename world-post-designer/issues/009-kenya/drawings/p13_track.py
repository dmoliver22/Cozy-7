"""Issue 009 page 13: a standard 400-metre running track, drawn to scale across the page (PART=track), with the week's story set
inside it by p13.mjs; and the eight days as bars, each race to its length (PART=week).
Track geometry: straights 84.39 m, inner kerb radius 36.50 m, eight lanes of 1.22 m, so 176.91 x 92.52 m: the standard track of
today's rules [our figures from the standard]; the Mexico stadium's own dimensions were not found, and the caption says so.
Lane 1 is 400 m round when measured 30 cm out from the kerb. Scale: 312 mm / 176.91 m = 1 : 567.
Runners go round anticlockwise; the finish is at the end of the home straight, bottom right. The gap at the finish of the
1,500 m final: 3:34.9 against 3:37.8, 2.9 seconds; at Ryun's average speed, 6.89 m/s, 20 metres [our calculation, ledger A 12].
Races, dates and results: ledger A and V4 (newspapers of October 1968; Olympedia). Usage: PART=track|week p13_track.py out.svg"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, PINK
PART = os.environ.get('PART', 'track')
if PART == 'track':
    W, H, o = start('312x163.2'); del o[2]
    K = 312 / 176.91; S, R, LW = 84.39 * K, 36.5 * K, 1.22 * K
    xl = R + 8 * LW; xr = xl + S; cy = H / 2
    def oval(r): return f'M{xl:.2f},{cy-r:.2f} H{xr:.2f} A{r:.2f},{r:.2f} 0 0 1 {xr:.2f},{cy+r:.2f} H{xl:.2f} A{r:.2f},{r:.2f} 0 0 1 {xl:.2f},{cy-r:.2f} Z'
    o.append(f'<path d="{oval(R + 8*LW)}" fill="{RED}"/>')
    for i in range(1, 8): o.append(f'<path d="{oval(R + i*LW)}" fill="none" stroke="#fff" stroke-width="0.28"/>')
    o.append(f'<path d="{oval(R)}" fill="{CRUMB}" stroke="#fff" stroke-width="0.6"/>')
    # the finish line, and the last twenty metres of the 1,500 metres
    fx = xr; y1 = cy + R
    o.append(f'<line x1="{fx:.2f}" y1="{y1:.2f}" x2="{fx:.2f}" y2="{y1 + 8*LW:.2f}" stroke="#fff" stroke-width="1.0" stroke-linecap="butt"/>')
    yy = y1 + LW * 0.5
    bx = fx - 20 * K
    for x, nm in ((fx, 'KEINO'), (bx, 'RYUN')):
        o.append(f'<circle cx="{x:.2f}" cy="{yy:.2f}" r="1.5" fill="{INK if nm == "KEINO" else "#fff"}" stroke="#fff" stroke-width="0.45"/>')
    ly = y1 + LW * 2.6
    o.append(f'<path d="M{bx:.2f},{yy+2.0:.2f} V{ly:.2f} H{fx-1.0:.2f}" fill="none" stroke="#fff" stroke-width="0.4"/>')
    for hx, hy, hw, hh in ((bx - 14.2, yy + 2.0, 12.6, 4.0), (fx + 1.6, y1 + LW * 1.3, 13.5, 8.2), ((bx + fx) / 2 - 10, ly + 0.6, 20, 3.8), (xl + 14, cy - R - 4 * LW - 2.6, 118, 5.2)):
        o.append(f'<rect x="{hx:.2f}" y="{hy:.2f}" width="{hw}" height="{hh}" fill="{RED}"/>')
    text(o, (bx + fx) / 2, ly + 3.6, '20 METRES', 3.3, 'middle', 'Oswald', 600, '#fff', ls=0.4)
    text(o, bx - 2.6, yy + 5.0, 'RYUN', 3.0, 'end', 'Oswald', 500, '#fff', ls=0.5); text(o, fx + 2.4, y1 + LW * 2.55 + 0.4, 'KEINO', 3.6, 'start', 'Oswald', 700, '#fff', ls=0.5)
    text(o, fx + 2.4, y1 + LW * 4.3 + 0.4, 'FINISH', 2.6, 'start', 'Oswald', 500, '#fff', ls=0.5)
    # an arrow for the way they ran
    ax, ay = xl + 30, cy - R - 4 * LW
    text(o, ax + 6, ay + 1.3, '25 TIMES ROUND FOR THE 10,000 METRES', 3.7, 'start', 'Oswald', 600, '#fff', ls=0.7)
    o.append(f'<path d="M{ax+3:.2f},{ay:.2f} H{ax-14:.2f} m3.4,-2.2 l-3.4,2.2 l3.4,2.2" fill="none" stroke="#fff" stroke-width="0.8"/>')
    print('infield straight', round(xl, 1), round(xr, 1), 'top', round(cy - R, 1), 'bottom', round(cy + R, 1), 'R', round(R, 1))
else:
    W, H, o = start('312x42'); del o[2]
    J = json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/p13_week.json'))
    n = len(J['days']); cw = W / n
    for i, d in enumerate(J['days']):
        x = i * cw
        o.append(f'<rect x="{x+0.5:.2f}" y="0" width="{cw-1:.2f}" height="{H}" fill="{SAND if d.get("race") else CRUMB}"/>')
        text(o, x + 3, 6.2, d['day'], 3.4, 'start', 'Oswald', 600, INK if d.get('race') else PALE, ls=0.4)
        if d.get('race'):
            L = d['m'] / 10000 * (cw - 6); o.append(f'<rect x="{x+3:.2f}" y="9.6" width="{L:.2f}" height="4.6" fill="{RED}"/>')
            for k in range(1, d['m'] // 400 + 1):
                q = x + 3 + k * 400 / 10000 * (cw - 6)
                if q < x + 3 + L - 0.1: o.append(f'<line x1="{q:.2f}" y1="9.6" x2="{q:.2f}" y2="14.2" stroke="#fff" stroke-width="0.2"/>')
            text(o, x + 3, 21.0, d['race'], 4.2, 'start', 'Newsreader', 700, INK)
            text(o, x + 3, 27.6, d['round'], 3.0, 'start', 'Oswald', 500, RED, ls=0.3)
            for k, s in enumerate(d['lines']): text(o, x + 3, 33.6 + k * 4.1, s, 3.15, 'start', 'Newsreader', 400, INK)
        else: text(o, x + 3, 21.0, 'no race', 4.0, 'start', 'Newsreader', 400, PALE, True)
finish(o, sys.argv[1], 'track')
