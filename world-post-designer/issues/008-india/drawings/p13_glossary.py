"""Issue 008 · page 13: "A little Hobson-Jobson", a double-columned glossary of words English took from India, with three
dictionary figures (a bungalow, pyjamas with feet, a teapoy). Every quotation is from Yule and Burnell, Hobson-Jobson
(London, 1886), as reprinted in W. Crooke's edition (London: John Murray, 1903), read in the archive.org OCR of
hobsonjobsonbein00yuleuoft; Crooke's own additions, which that edition prints in square brackets, are marked [1903].
Entry pages (running heads): bangle 49, bungalow 128, chintz 196, chit 203, griffin 396, curry 281, dungaree 330, Hobson-Jobson
419, Juggernaut 466, jungle 470, kedgeree 480, loot 519, punch 737, pundit 739, pyjamas 748, shampoo 821, teapoy 911, thug 915.
Usage: p13_glossary.py out.svg (SIZE=WxH in mm)."""
import os
from common import *
from typeset import parse, wrap, emit, width

W, H, o = start('101.33x393')
o[2] = ''
SZ, LD, GAP = 3.15, 4.04, 1.95
M, CG = 2.5, 4.2
CW = (W - 2 * M - CG) / 2
COLS = [M, M + CW + CG]
TOP, BOT = 29.0, H - 2.0

# ---- head: running heads, title, a note ------------------------------------------------------------------------------
text(o, M, 4.6, 'BANGLE', 2.7, 'start', 'Oswald', 500, SOFT, ls=0.4)
text(o, W - M, 4.6, 'THUG', 2.7, 'end', 'Oswald', 500, SOFT, ls=0.4)
text(o, W / 2, 4.6, 'YULE AND BURNELL, 1886', 2.7, 'middle', 'Oswald', 500, SOFT, ls=0.4)
o.append(f'<line x1="{M}" y1="6.4" x2="{W - M}" y2="6.4" stroke="{INK}" stroke-width="0.25"/>')
text(o, W / 2, 15.2, 'A LITTLE HOBSON-JOBSON', 6.0, 'middle', 'Oswald', 600, INK, ls=0.5)
y = 20.0
for ln in wrap(parse('_Words that went from India into English, with remarks from Yule and Burnell’s glossary of 1886. [1903] marks a later note._'),
               2.85, W - 2 * M - 6, W - 2 * M - 6):
    tw = sum(width(t, 2.85, 'Newsreader', 400, True) for w in ln for t, _ in w) + width(' ', 2.85) * (len(ln) - 1)
    emit(o, ln, (W - tw) / 2, y, 2.85, fill=SOFT); y += 3.5
o.append(f'<line x1="{M}" y1="{TOP - 2.6:.2f}" x2="{W - M}" y2="{TOP - 2.6:.2f}" stroke="{INK}" stroke-width="0.25"/>')
o.append(f'<line x1="{M}" y1="{TOP - 2.0:.2f}" x2="{W - M}" y2="{TOP - 2.0:.2f}" stroke="{INK}" stroke-width="0.25"/>')
o.append(f'<line x1="{W / 2:.2f}" y1="{TOP:.2f}" x2="{W / 2:.2f}" y2="{BOT:.2f}" stroke="{PALE}" stroke-width="0.25"/>')

# ---- the figures ------------------------------------------------------------------------------------------------------
LW = 0.28
def ln(x1, y1, x2, y2, w=LW, c=INK): o.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{c}" stroke-width="{w}"/>')
def poly(pts, fill='none', w=LW, c=INK): o.append(f'<polygon points="{P(pts)}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>')

def fig_bungalow(x, y, w):
    h = 21.0
    cx = x + w / 2
    gy = y + h - 1.0                                  # ground
    ln(cx - 19, gy, cx + 19, gy, 0.3)
    wx0, wx1, wy = cx - 15, cx + 15, gy - 8.5         # walls / verandah line
    ex0, ex1, ey = cx - 18.5, cx + 18.5, wy - 0.6     # eaves overhang
    apex = (cx, y + 1.5)
    poly([(ex0, ey), apex, (ex1, ey)], fill=CLAY)     # the roof seen from the front: a pyramid
    for i in range(1, 15):                            # thatch strokes
        t = i / 15
        bx = ex0 + (ex1 - ex0) * t
        ln(apex[0] + (bx - apex[0]) * 0.18, apex[1] + (ey - apex[1]) * 0.18, bx, ey - 0.3, 0.18, SOFT)
    ln(ex0, ey, ex1, ey, 0.45)
    o.append(f'<rect x="{wx0:.2f}" y="{wy:.2f}" width="{wx1 - wx0:.2f}" height="{gy - wy:.2f}" fill="#fff" stroke="{INK}" stroke-width="{LW}"/>')
    for px in [wx0 + 0.6, wx0 + 7.5, cx - 3.2, cx + 3.2, wx1 - 7.5, wx1 - 0.6]:   # verandah posts
        ln(px, wy, px, gy, 0.35)
    o.append(f'<rect x="{cx - 2.2:.2f}" y="{wy + 2.0:.2f}" width="4.4" height="{gy - wy - 2.0:.2f}" fill="{SAND}" stroke="{INK}" stroke-width="0.22"/>')
    for wx in [wx0 + 3.0, wx1 - 6.0]:
        o.append(f'<rect x="{wx:.2f}" y="{wy + 2.2:.2f}" width="3" height="3.2" fill="{SAND}" stroke="{INK}" stroke-width="0.22"/>')
    return h

def fig_pyjamas(x, y, w):
    h = 25.0
    cx = x + w / 2
    t = y + 1.5                                       # top of the waistband
    wb = t + 1.7                                      # bottom of the waistband
    crotch, hem = t + 9.5, y + h - 4.6
    o.append(f'<rect x="{cx - 7:.2f}" y="{t:.2f}" width="14" height="1.7" fill="#fff" stroke="{INK}" stroke-width="{LW}"/>')
    o.append(f'<path d="M{cx - 7:.2f},{wb:.2f} L{cx + 7:.2f},{wb:.2f} L{cx + 8.2:.2f},{hem:.2f} L{cx + 2.0:.2f},{hem:.2f} L{cx + 0.6:.2f},{crotch:.2f} '
             f'L{cx - 0.6:.2f},{crotch:.2f} L{cx - 2.0:.2f},{hem:.2f} L{cx - 8.2:.2f},{hem:.2f} Z" fill="{SAND}" stroke="{INK}" stroke-width="{LW}"/>')
    for k in range(1, 5):                             # stripes
        f = k / 5
        for sg in (-1, 1):
            xt = cx + sg * (7 - 6.4 * f); xb = cx + sg * (8.2 - 6.2 * f)
            ln(xt, wb + 0.3, xb, hem - 0.3, 0.18, PALE)
    o.append(f'<path d="M{cx:.2f},{t + 0.85:.2f} q-1.6,2.2 -2.6,3.8 M{cx:.2f},{t + 0.85:.2f} q1.6,2.2 2.6,3.8" fill="none" stroke="{RED}" stroke-width="0.3"/>')
    for sg in (-1, 1):                                # the feet, sewn on at the hem
        xo, xi = cx + sg * 8.2, cx + sg * 2.0         # outer and inner hem corners
        toe = xo + sg * 3.0
        o.append(f'<path d="M{xi:.2f},{hem:.2f} L{xo:.2f},{hem:.2f} L{xo + sg * 0.4:.2f},{hem + 1.4:.2f} Q{toe:.2f},{hem + 1.5:.2f} {toe:.2f},{hem + 2.7:.2f} '
                 f'Q{toe:.2f},{hem + 3.4:.2f} {xo:.2f},{hem + 3.4:.2f} L{xi:.2f},{hem + 3.4:.2f} Z" fill="#fff" stroke="{INK}" stroke-width="{LW}"/>')
        ln(xi, hem + 0.05, xo, hem + 0.05, 0.3, RED)
        o.append(f'<line x1="{xi:.2f}" y1="{hem:.2f}" x2="{xo:.2f}" y2="{hem:.2f}" stroke="#fff" stroke-width="0.3" stroke-dasharray="0.5 0.6"/>')
    return h

def fig_teapoy(x, y, w):
    h = 21.0
    cx = x + w / 2
    top = y + 3.0
    o.append(f'<ellipse cx="{cx:.2f}" cy="{top:.2f}" rx="8.5" ry="1.9" fill="{CLAY}" stroke="{INK}" stroke-width="{LW}"/>')
    o.append(f'<path d="M{cx - 8.5:.2f},{top:.2f} v0.9 a8.5,1.9 0 0 0 17,0 v-0.9" fill="{GRAVEL}" stroke="{INK}" stroke-width="{LW}"/>')
    o.append(f'<path d="M{cx - 0.8:.2f},{top + 2.8:.2f} L{cx - 0.6:.2f},{y + h - 7.5:.2f} L{cx + 0.6:.2f},{y + h - 7.5:.2f} L{cx + 0.8:.2f},{top + 2.8:.2f} Z" fill="{CLAY}" stroke="{INK}" stroke-width="0.24"/>')
    ky = y + h - 7.5
    for dx, dy in [(-7.0, 5.0), (6.6, 4.4), (0.8, 6.3)]:   # three feet: left, right, and the one toward us
        o.append(f'<path d="M{cx:.2f},{ky:.2f} Q{cx + dx * 0.5:.2f},{ky + dy * 0.2:.2f} {cx + dx:.2f},{ky + dy:.2f}" fill="none" stroke="{INK}" stroke-width="0.9"/>')
        o.append(f'<circle cx="{cx + dx:.2f}" cy="{ky + dy:.2f}" r="0.6" fill="{INK}"/>')
    for i, lab in enumerate(['1', '2', '3']):
        dx, dy = [(-7.0, 5.0), (6.6, 4.4), (0.8, 6.3)][i]
        text(o, cx + dx + (-1.8 if dx < 0 else 1.6), ky + dy + 0.6, lab, 2.6, 'middle', 'Oswald', 600, RED)
    return h

FIGS = {
    'bungalow': (fig_bungalow, '_Fig. 1._ A bungalow: one storey, a pyramid roof, a verandah.'),
    'pyjamas': (fig_pyjamas, '_Fig. 2._ Pyjamas, with feet sewn on at the red seams.'),
    'teapoy': (fig_teapoy, '_Fig. 3._ A teapoy: three feet, and no tea.'),
}

ENTRIES = [
    '**BANGLE,** _s._ Hind. _bangri_: properly “a ring of coloured glass worn on the wrist by women”. In 1886: “Indian silver bangles on the wrist have recently come into common use among English girls.” See page 12.',
    '**BUNGALOW,** _s._ Probably from _bangla_, “of or belonging to Bengal”. A house “on one story, and covered by a pyramidal roof, which in the normal bungalow is of thatch”.',
    '@bungalow',
    '**CALICO,** _s._ “Cotton cloth, ordinarily of tolerably fine texture”: the word’s “origin from Calicut”, on the Malabar coast, is plain from the old quotations, which sometimes spell it _Calicut_.',
    '**CHINTZ,** _s._ “A printed or spotted cotton cloth”, from Hind. _chint_, and that apparently from Skt. _chitra_, “variegated, speckled”. “The best chintzes were bought on the Madras coast.”',
    '**CHIT,** _s._ “A letter or note; also a certificate given to a servant … a pass.” Hind. _chitthi_. In 1785 a Calcutta advertisement told ladies and gentlemen wanting drawing lessons from a Mr Hone that they “may know his terms by sending a Chit”.',
    '**CURRY,** _s._ Tamil _kari_, “sauce”: in India a little of it “gives a flavour to a large mess of rice”. “In England the proportions of rice and ‘kitchen’ are usually reversed.”',
    '**DUNGAREE,** _s._ A coarse cotton cloth; in 1886 “the word is not in any dictionary that we know.” [1903: from cloth sold by the Dongari fort in Bombay; _dongari_, “a little hill”.]',
    '**HOBSON-JOBSON,** _s._ “A native festal excitement … but especially the Moharram ceremonies”: the British soldier’s version of the mourners’ cry “_Ya Hasan! Ya Hosain!_” Hence the name of this dictionary.',
    '**JUGGERNAUT,** _n.p._ Skt. _Jagannatha_, “Lord of the Universe”, the god of the temple at Puri, dragged out in procession “on a monstrous car”. The old belief that pilgrims often threw themselves under its wheels “was greatly exaggerated”.',
    '**JUNGLE,** _s._ Hind. _jangal_: “in strictness only waste, uncultivated ground”. In English, “a forest; a thicket; a tangled wilderness”.',
    '**KEDGEREE,** _s._ Hind. _khichri_, “a mess of rice, cooked with butter and dāl”. “In England we find the word is often applied to a mess of re-cooked fish, served for breakfast; but this is inaccurate. Fish is frequently eaten with kedgeree, but is no part of it.” See page 14.',
    '**LOOT,** _s._ & _v._ Hind. _lut_, plunder. In an English vocabulary of 1788; after the wars of the 1840s and 50s, “a recognised constituent of the English Slang Dictionary”.',
    '**PUNCH,** _s._ “According to the received etymology”, from _panch_, five, for its five parts: “arrack, sugar, lime-juice, spice, and water”. The poet Schiller, “sacrificing truth to trope”, left out the spice.',
    '**PUNDIT,** _s._ Skt. _pandita_, “a learned man”. Lately, the trained men sent to survey lands “inaccessible to Europeans”. “The Pundit who brought so much fame on the title was the late Nain Singh.” See page 11.',
    '**PYJAMAS,** _s._ Hind. _pae-jama_, “leg-clothing”: “a pair of loose drawers or trowsers, tied round the waist”. A Jermyn Street tailor, asked why pyjamas had feet sewn on to them, answered: “I believe, Sir, it is because of the White Ants!”',
    '@pyjamas',
    '**SHAMPOO,** _v._ “To knead and press the muscles with the view of relieving fatigue.” From Hind. _champo_, “press!”. “The word has now long been familiarly used in England.” See the Brighton surgeon, right.',
    '**TEAPOY,** _s._ “A small tripod table”, from Hind. _tin_, three, and Pers. _pae_, foot. “This word is often in England imagined to have some connection with tea … But this is quite erroneous.”',
    '@teapoy',
    '**THUG,** _s._ Hind. _thag_, “a cheat, a swindler”. Later, in India, the gangs who joined travellers on the road as fellow wayfarers, then strangled and robbed them.',
]

FIG_CAP = 2.75
def blocks():
    """Each entry becomes a list of ('line', runs, indent) items or one ('fig', name, height) item."""
    out = []
    for e in ENTRIES:
        if e.startswith('@'):
            fn, cap = FIGS[e[1:]]
            caps = wrap(parse(cap), FIG_CAP, CW, CW)
            out.append([('fig', e[1:], caps)])
        else:
            ls = wrap(parse(e), SZ, CW, CW - 2.2)
            out.append([('line', l, 0 if i == 0 else 2.2) for i, l in enumerate(ls)])
    return out

SC = {'bungalow': 1.2, 'pyjamas': 1.55, 'teapoy': 1.35}       # how much each figure is enlarged
def figh(name, caps): return {'bungalow': 21.0, 'pyjamas': 25.0, 'teapoy': 21.0}[name] * SC[name] + 2.6 + len(caps) * 3.3

def flow(lim1, draw=False):
    col, y, lim = 0, TOP + SZ, lim1
    end1 = None
    for blk in blocks():
        for k, it in enumerate(blk):
            if it[0] == 'fig':
                hh = figh(it[1], it[2])
                if y - SZ + 0.6 + hh > lim:
                    end1 = end1 or y; col += 1; y, lim = TOP + SZ, BOT
                    if col > 1: return None
                if draw:
                    x = COLS[col]; k_ = SC[it[1]]; gx_, gy_ = x + CW / 2, y - SZ + 0.6
                    o.append(f'<g transform="translate({gx_:.2f},{gy_:.2f}) scale({k_}) translate({-gx_:.2f},{-gy_:.2f})">'); fh = FIGS[it[1]][0](x, gy_, CW) * k_; o.append('</g>'); yy = y - SZ + 0.6 + fh + 2.6
                    for cl in it[2]: emit(o, cl, x, yy, FIG_CAP, fill=SOFT); yy += 3.3
                y = y - SZ + 0.6 + hh + SZ
            else:
                # no single line of an entry alone at the foot of the first column or the head of the second
                n = len(blk)
                if (y > lim or (k == 0 and n > 1 and y + LD > lim) or (k == 0 and n <= 3 and y + (n - 1) * LD > lim)
                        or (k >= 2 and k == n - 2 and y + LD > lim)):
                    end1 = end1 or y; col += 1; y, lim = TOP + SZ, BOT
                    if col > 1: return None
                if draw: emit(o, it[1], COLS[col] + it[2], y, SZ)
                y += LD
        y += GAP
    return col, y, end1

best, bd = None, 1e9
for i in range(0, 900):
    lim1 = TOP + 120 + i * 0.3
    if lim1 > BOT: break
    r = flow(lim1)
    if r and r[0] == 1:
        last2 = r[1] - GAP - LD             # last baseline in the second column
        last1 = r[2] - LD if r[2] else 0    # last baseline in the first column (approx.)
        d = abs(last1 - last2)
        if d < bd: best, bd = lim1, d
r = flow(best, draw=True)
print('first column ends near', round(r[2] - LD, 1), '; second column last baseline', round(r[1] - GAP - LD, 1), 'of', BOT)
finish(o, os.sys.argv[1], 'p13-glossary')
