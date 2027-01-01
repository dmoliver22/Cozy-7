"""Page 15: the Tonada del Chimo, the answer and the first verse of the upper voice, engraved for the paper from the codex Trujillo del Peru, vol. II, fol. 180 (read in the copy archive.org codex-martinez-companon). Soprano clef moved to treble, same pitch. The treble clef is the outline of U+1D11E in GNU FreeSerif (GPL with the font exception). Writes n15-song.svg and poster/n15-song.json with the place of every syllable. python3 -P art/n15_song.py images poster"""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
W, H, SP = 312, 78, 2.9; o = []; syl = []
f = TTFont('/usr/share/fonts/truetype/freefont/FreeSerif.ttf'); gs = f.getGlyphSet(); gn = f.getBestCmap()[0x1D11E]; pen = SVGPathPen(gs); gs[gn].draw(pen)
from fontTools.pens.boundsPen import BoundsPen
bp = BoundsPen(gs); gs[gn].draw(bp); gx0, gy0, gx1, gy1 = bp.bounds
STEP = {'B': 4, 'c': 5, 'd': 6, 'e': 7, 'f': 8}      # half spaces above the bottom line
SYS = [(14, [[('B', 4, 'Ja'), ('B', 2, 'ya'), ('d', 2, 'llunch,')], [('c', 3, 'ja'), ('B', 1, 'ya'), ('B', 4, 'lloch.')], [('f', 2, 'in'), ('f', 1, 'poc'), ('f', 1, 'cha'), ('e', 2, 'tan'), ('e', 1, 'muis-'), ('e', 1, 'le')], [('d', 3, 'pe-'), ('c', 1, ''), ('B', 4, 'can')]]),
       (54, [[('f', 3, 'muis-'), ('f', 1, 'le'), ('f', 2, 'pe-'), ('e', 2, 'can')], [('d', 3, 'e'), ('c', 1, 'ne-'), ('B', 4, 'cam.')], [('B', 4, 'Ja'), ('B', 2, 'ya'), ('d', 2, 'llunch,')], [('c', 3, 'ja'), ('B', 1, 'ya'), ('B', 4, 'lloch.')]])]
def sharp(x, y): return [line([(x - .75, y - 2.9), (x - .75, y + 3.3)], .42, INK), line([(x + .75, y - 3.3), (x + .75, y + 2.9)], .42, INK), line([(x - 1.7, y - .75), (x + 1.7, y - 1.5)], .95, INK), line([(x - 1.7, y + 1.5), (x + 1.7, y + .75)], .95, INK)]
def ell(x, y, k=1): return f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{1.95*k:.2f}" ry="{1.36*k:.2f}" fill="{INK}" transform="rotate(-20 {x:.2f} {y:.2f})"/>'
for si, (top, bars) in enumerate(SYS):
    Y = lambda s: top + 4 * SP - s * SP / 2
    for i in range(5): o.append(line([(0, top + i * SP), (W, top + i * SP)], .28, INK))
    k = 7.4 * SP / (gy1 - gy0); o.append(f'<g transform="translate({2 - gx0*k:.3f} {top + 5.55*SP + gy0*k:.3f}) scale({k:.5f} {-k:.5f})"><path d="{pen.getCommands()}" fill="{INK}"/></g>')
    o += sharp(14.5, Y(8)) + sharp(18.6, Y(5)); x0 = 25
    if si == 0:      # common time: a C
        cx, cy = 26.5, Y(4); o.append(curve([(cx + 2.0, cy - 1.6), (cx + .4, cy - 2.9), (cx - 1.6, cy - 1.6), (cx - 1.9, cy), (cx - 1.6, cy + 1.6), (cx + .4, cy + 2.9), (cx + 2.1, cy + 1.5)], .9)); o.append(circ(cx + 1.7, cy - 1.5, .75, INK)); x0 = 32
    unit = (W - x0) / sum(len(q) + 2.2 for q in bars); X = x0; bw = 0
    for b, notes in enumerate(bars):
        X += bw; n = len(notes); bw = unit * (n + 2.2); tot = sum(d ** .5 for _, d, _ in notes); x = X + 5.5; beam = []
        for j, (p, d, s) in enumerate(notes):
            y = Y(STEP[p]); xs = x - 1.75; yb = y + 3.4 * SP
            o.append(ell(x, y))
            if d == 4: o.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="1.5" ry=".62" fill="{WHITE}" transform="rotate(-32 {x:.2f} {y:.2f})"/>')
            if d == 3: o.append(circ(x + 3.1, Y(STEP[p] + (1 if STEP[p] % 2 == 0 else 0)), .55, INK))
            pair = d == 1 and ((j and notes[j - 1][1] == 1) or (j + 1 < n and notes[j + 1][1] == 1))
            o.append(line([(xs, y + .3), (xs, yb)], .42, INK))
            if pair:
                beam.append((xs, yb))
                if len(beam) == 2: o.append(line(beam, 1.5, INK)); beam = []
            elif d == 1: o.append(curve([(xs, yb), (xs + 2.2, yb - 2.6), (xs + 3.0, yb - 5.6)], .9))
            if s: syl.append([si, round(x, 2), s])
            else: o.append(curve([(px + .5, py - 2.6), ((px + x) / 2, min(py, y) - 5.0), (x - .3, y - 2.6)], .55))      # two notes, one syllable: a slur
            px, py = x, y
            x += (bw - 7) * d ** .5 / tot
        last = si == 1 and b == 3
        o.append(line([(X + bw - (1.6 if last else .15), top), (X + bw - (1.6 if last else .15), top + 4 * SP)], .35, INK))
        if last: o.append(line([(W - .6, top), (W - .6, top + 4 * SP)], 1.2, INK))
save('n15-song', W, H, o); json.dump(syl, open(sys.argv[2] + '/n15-song.json', 'w'), ensure_ascii=False)
for b in [b for _, s in SYS for b in s]: assert sum(d for _, d, _ in b) == 8, b
