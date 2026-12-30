"""Measured text for the drawings: reads the house fonts out of fonts.css (base64 woff2) with fontTools and sets
ragged-right paragraphs of mixed bold, italic and roman runs, so lines are broken by real glyph widths, not by guesswork.
Kerning is ignored (a fraction of a per cent). Not run on its own; needs python3 -P for fontTools."""
import base64, io, os, re
from fontTools.ttLib import TTFont
from common import INK

_FACES = {}

def _load():
    css = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts.css')).read()
    for f in re.findall(r'@font-face\s*{(.*?)}', css, re.S):
        fam = re.search(r"font-family:\s*'([^']+)'", f).group(1)
        st = re.search(r'font-style:\s*(\w+)', f).group(1)
        wt = int(re.search(r'font-weight:\s*(\d+)', f).group(1))
        t = TTFont(io.BytesIO(base64.b64decode(re.search(r"base64,([^')]+)", f).group(1))))
        _FACES.setdefault((fam, wt, st), []).append((t.getBestCmap(), t['hmtx'].metrics, t['head'].unitsPerEm))

def width(s, size, fam='Newsreader', wt=400, italic=False):
    if not _FACES: _load()
    faces = _FACES[(fam, wt, 'italic' if italic else 'normal')]
    tot = 0.0
    for ch in s:
        for cmap, hmtx, upm in faces:
            g = cmap.get(ord(ch))
            if g:
                tot += hmtx[g][0] / upm; break
        else:
            raise ValueError(f'no glyph for {ch!r} in {fam} {wt}')
    return tot * size

# styles: 'r' roman, 'i' italic, 'b' bold, 'h' headword (bold, letter-spaced a little)
STY = {'r': (400, False), 'i': (400, True), 'b': (700, False), 'h': (700, False)}

def parse(s):
    """Mini markup: **bold**, _italic_, everything else roman."""
    runs, st = [], 'r'
    for part in re.split(r'(\*\*|_)', s):
        if part == '**': st = 'r' if st == 'b' else 'b'
        elif part == '_': st = 'r' if st == 'i' else 'i'
        elif part: runs.append((part, st))
    return runs

def words(runs):
    out, new = [], True
    for txt, st in runs:
        for p in re.split(r'( )', txt):
            if p == ' ': new = True; continue
            if not p: continue
            if new or not out: out.append([(p, st)]); new = False
            else: out[-1].append((p, st))
    return out

def wlen(w, size, fam='Newsreader'):
    return sum(width(t, size, fam, *STY[st]) for t, st in w)

def wrap(runs, size, first_w, rest_w, fam='Newsreader'):
    sp = width(' ', size, fam)
    lines, cur, cw = [], [], 0.0
    for w in words(runs):
        ww = wlen(w, size, fam)
        lim = first_w if not lines else rest_w
        if cur and cw + sp + ww > lim:
            lines.append(cur); cur, cw = [w], ww
        else:
            cw = cw + (sp if cur else 0) + ww; cur.append(w)
    if cur: lines.append(cur)
    return lines

def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def emit(o, line, x, y, size, fam='Newsreader', fill=INK):
    segs = []
    for i, w in enumerate(line):
        for j, (t, st) in enumerate(w):
            wt, it = STY[st]
            lead = ' ' if (i and j == 0) else ''
            a = f' font-weight="{wt}"' + (' font-style="italic"' if it else '')
            segs.append(f'<tspan{a}>{lead}{esc(t)}</tspan>')
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{size}" font-family="{fam}" fill="{fill}" xml:space="preserve">{"".join(segs)}</text>')
