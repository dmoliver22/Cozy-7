"""The Rawda Nilometer column drawn to scale: 19 cubits of 54.04 cm, with the levels that decided the year. 101.33 x 133 mm.
python3 -I column.py out.svg"""
import sys
W, H = 101.33, 133.0
INK = '#1d1b18'; RED = '#B5121B'; SOFT = '#6b665c'; PALE = '#b9b3a6'; WATER = '#e9eef2'
CUBIT = 0.5404                      # metres
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Newsreader" fill="{INK}" stroke-linecap="round" stroke-linejoin="round">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']
def t(x, y, s, size=2.4, anchor='start', fam='Newsreader', weight=400, fill=INK, italic=False, ls=0):
    st = f' font-style="italic"' if italic else ''
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" font-family="{fam}" font-weight="{weight}" fill="{fill}" letter-spacing="{ls}"{st}>{s}</text>')
# geometry: floor (millstone) at y0, 19 cubits up to the capital
y0 = H - 12.0; top_cubits = 19
mm_per_m = 100.0 / (top_cubits * CUBIT + 1.1)     # leave room for the capital
cub = CUBIT * mm_per_m                            # mm per cubit (~5.5)
cx = 38.0; half = 4.2                              # column centre and half-width
def Y(cubits): return y0 - cubits * cub
# the well: two walls either side, hatched masonry
o.append(f'<rect x="8" y="{Y(top_cubits)+1:.2f}" width="6" height="{y0-Y(top_cubits)-1:.2f}" fill="#f1ede4" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<rect x="{W-8-6}" y="{Y(top_cubits)+1:.2f}" width="6" height="{y0-Y(top_cubits)-1:.2f}" fill="#f1ede4" stroke="{INK}" stroke-width="0.3"/>')
for yy in range(int(Y(top_cubits)+1), int(y0), 4):
    o.append(f'<line x1="8" y1="{yy}" x2="14" y2="{yy}" stroke="{PALE}" stroke-width="0.25"/><line x1="{W-14}" y1="{yy}" x2="{W-8}" y2="{yy}" stroke="{PALE}" stroke-width="0.25"/>')
# water up to sixteen cubits, the level everyone waited for
o.append(f'<rect x="14" y="{Y(16):.2f}" width="{W-28:.2f}" height="{y0-Y(16):.2f}" fill="{WATER}"/>')
for i in range(int(Y(16)), int(y0), 3):
    o.append(f'<line x1="14" y1="{i+1.5}" x2="{W-14}" y2="{i+1.5}" stroke="#cdd6dd" stroke-width="0.2"/>')
# floor and millstone
o.append(f'<line x1="8" y1="{y0:.2f}" x2="{W-8}" y2="{y0:.2f}" stroke="{INK}" stroke-width="0.4"/>')
o.append(f'<ellipse cx="{cx}" cy="{y0:.2f}" rx="9" ry="2.2" fill="#e4dfd3" stroke="{INK}" stroke-width="0.3"/>')
# the octagonal shaft: a lit face and a shaded face
o.append(f'<rect x="{cx-half:.2f}" y="{Y(top_cubits):.2f}" width="{2*half:.2f}" height="{y0-Y(top_cubits):.2f}" fill="#f6f3ec" stroke="{INK}" stroke-width="0.35"/>')
o.append(f'<rect x="{cx+half*0.35:.2f}" y="{Y(top_cubits):.2f}" width="{half*0.65:.2f}" height="{y0-Y(top_cubits):.2f}" fill="#e6e1d6" stroke="none"/>')
o.append(f'<line x1="{cx-half*0.3:.2f}" y1="{Y(top_cubits):.2f}" x2="{cx-half*0.3:.2f}" y2="{y0:.2f}" stroke="{PALE}" stroke-width="0.2"/>')
# the capital: a schematic Corinthian bell
yc = Y(top_cubits)
o.append(f'<path d="M{cx-half-2.2:.2f},{yc-5.5:.2f} h{2*half+4.4:.2f} l-1.2,1.6 q-2,2.4 -3,3.9 h-{2*half-2.6:.2f} q-1,-1.5 -3,-3.9z" fill="#f6f3ec" stroke="{INK}" stroke-width="0.35"/>')
for k in (-1, 0, 1):
    o.append(f'<path d="M{cx+k*2.6:.2f},{yc-0.4:.2f} q-0.9,-2 0.2,-3.4 q1.2,-1.2 1.4,-2.6" fill="none" stroke="{INK}" stroke-width="0.25"/>')
# the graduations: a long tick each cubit, a short tick each palm, numbers on the left
for c in range(0, top_cubits + 1):
    y = Y(c)
    o.append(f'<line x1="{cx-half:.2f}" y1="{y:.2f}" x2="{cx-half+2.6:.2f}" y2="{y:.2f}" stroke="{INK}" stroke-width="0.35"/>')
    if 0 < c <= top_cubits: t(cx - half - 1.4, y + 0.8, str(c), 2.3, 'end', 'Oswald', 500)
    if c < top_cubits:
        for p in range(1, 7):
            yp = Y(c + p / 7)
            o.append(f'<line x1="{cx-half:.2f}" y1="{yp:.2f}" x2="{cx-half+1.1:.2f}" y2="{yp:.2f}" stroke="{INK}" stroke-width="0.2"/>')
# the levels that mattered, labelled to the right with leader lines
LEVELS = [(12, 'Famine', 'the rise of 1200 stopped here; the city starved', SOFT),
          (14, 'Sufficient', 'enough, by the tradition of the 640s', INK),
          (16, 'Plenty, and the tax', 'the land tax is levied; the dam is cut', RED),
          (17, 'The best of all', 'a bumper harvest', INK),
          (18, 'Disaster', 'a quarter of Egypt drowned; then plague', SOFT)]
for c, name, note, col in LEVELS:
    y = Y(c)
    o.append(f'<line x1="{cx+half:.2f}" y1="{y:.2f}" x2="{cx+half+6:.2f}" y2="{y:.2f}" stroke="{col}" stroke-width="{0.5 if c==16 else 0.3}" stroke-dasharray="{"none" if c==16 else "0.8 0.8"}"/>')
    t(cx + half + 7, y - 0.7, name.upper(), 2.2, 'start', 'Oswald', 500, col, ls=0.5)
    t(cx + half + 7, y + 1.9, note, 2.0, 'start', 'Newsreader', 400, col, italic=True)
# a person for scale: 1.7 m
ph = 1.7 * mm_per_m; px = 20.0
o.append(f'<circle cx="{px}" cy="{y0-ph+1.2:.2f}" r="1.2" fill="none" stroke="{INK}" stroke-width="0.3"/>')
o.append(f'<path d="M{px},{y0-ph+2.4:.2f} v{ph*0.42:.2f} M{px-2.2},{y0-ph+5.2:.2f} h4.4 M{px},{y0-ph*0.56:.2f} l-1.8,{ph*0.56:.2f} M{px},{y0-ph*0.56:.2f} l1.8,{ph*0.56:.2f}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
t(px, y0 - ph - 1.6, 'the keeper, 1.7 m', 2.0, 'middle', italic=True, fill=SOFT)
# cubit scale, lower right
t(W - 8, H - 8.2, 'ONE CUBIT = 54.04 CM = 7 PALMS = 28 FINGERS', 2.0, 'end', 'Oswald', 500, SOFT, ls=0.4)
t(W - 8, H - 5.0, 'Sixteen cubits is 8.65 metres above the floor of the well.', 2.1, 'end', italic=True, fill=SOFT)
t(W - 8, H - 2.0, 'Thresholds after the seventh-century tradition as reported by Halm (2003); the 1200 reading after al-Baghdadi.', 1.7, 'end', italic=True, fill=PALE)
o.append('</svg>')
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(o))
print('ok', round(cub, 2), 'mm per cubit')
