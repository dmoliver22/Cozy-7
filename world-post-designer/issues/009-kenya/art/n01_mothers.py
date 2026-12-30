"""Page 1. A mother seen from behind, both hands up in a victory sign, and the riot police covering their faces ("The police shielded their faces at the sight of the naked women, the report says,
as they retreated"; "a 70-year-old mother raised her hands in a victory sign": Ukombozi Review, 26 January 2023, from the newspapers of March 1992). Nobody's likeness. n01_mothers.py out.svg"""
import sys
W, H = 312, 264; INK, RED, CREAM = '#141211', '#B5121B', '#faf4e6'; o = []; a = o.append
def stroke(p, w, c, extra=''): a(f'<path d="{p}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')
def shape(p, c, line=None, w=1): a(f'<path d="{p}" fill="{c}"' + (f' stroke="{line}" stroke-width="{w}" stroke-linejoin="round"' if line else '') + '/>')
def police(x, y, s, pose, f=1):
    a(f'<g transform="translate({x} {y}) scale({s*f} {s})">')
    # the coat
    shape('M-6,-2 C-14,1 -20,4 -21,13 L-23,48 L-20,200 L20,200 L23,48 L21,13 C20,4 14,1 6,-2 Z', INK, CREAM, 1.1)
    for p in ('M0,4V200', 'M-20.5,50H20.5', 'M-20.5,55.5H20.5'): stroke(p, .7, CREAM)
    shape('M-3.4,49.2h6.8v7h-6.8z', CREAM); shape('M-1.6,50.8h3.2v3.8h-3.2z', INK)
    for v in (14, 24, 34, 44): a(f'<circle cx="3" cy="{v}" r=".8" fill="{CREAM}"/>')
    for q in (-1, 1): stroke(f'M{q*7},18h{q*8}M{q*7},18v9h{q*8}v-9M{q*7},21.4l{q*4},2.2l{q*4},-2.2', .6, CREAM)
    # the head and the helmet
    shape('M-8,-22 V-9 C-8,-2 -4,1 0,1 C4,1 8,-2 8,-9 V-22 Z', INK, CREAM, .8)
    helmet = 'M-12.4,-17.5 C-13.6,-38 -6,-42.5 0,-42.5 C6,-42.5 13.6,-38 12.4,-17.5 C6,-20.5 -6,-20.5 -12.4,-17.5 Z'
    if pose != 'turn': shape(helmet, INK, CREAM, 1.1); stroke('M-12.6,-22.5C-6,-25.4 6,-25.4 12.6,-22.5', .8, CREAM); stroke('M-7,-36C-5,-38.6 -2.4,-39.6 .4,-39.6', 1.2, CREAM); stroke('M-11.4,-17C-10,-6 -5,.6 0,.8M11.4,-17C10,-6 5,.6 0,.8', .7, CREAM)
    else: a('<g transform="rotate(16 0 -14)">'); shape(helmet, INK, CREAM, 1.1); stroke('M-12.6,-22.5C-6,-19.8 6,-19.8 12.6,-22.5', .8, CREAM); stroke('M-7,-36C-5,-38.6 -2.4,-39.6 .4,-39.6', 1.2, CREAM); a('</g>')
    def arm(p, hand, w=9.6):
        stroke(p, w + 2.2, CREAM); stroke(p, w, INK); hx, hy, r = hand; sx = -1 if p.startswith('M-') else 1; stroke(f'M{sx*17},11L{sx*11},15.4', 8.6, INK)
        a(f'<g transform="translate({hx} {hy}) rotate({r})">'); shape('M-4.6,-4.2 C-1,-5.6 6,-5 9.4,-3.6 C11,-3 11,-1.4 9.6,-1.2 L11,-.6 C12,.4 11.4,1.8 10,1.8 L10.4,2.4 C11,3.8 9.6,4.6 8.4,4.4 C4,5.4 -1,5.4 -4.6,4.2 Z', INK, CREAM, 1); stroke('M4.6,-1.4H9.6M4.6,1.6H10', .6, CREAM); a('</g>')
    baton = lambda x0, y0, x1, y1: (stroke(f'M{x0},{y0}L{x1},{y1}', 5.2, CREAM), stroke(f'M{x0},{y0}L{x1},{y1}', 3.4, INK))
    if pose == 'one':                                          # one arm across the eyes, the club hanging
        baton(-25, 52, -31, 92); arm('M-17,11C-23,22 -26,34 -25,48', (-25, 50, 96)); arm('M17,11C27,4 31,-8 25,-14C20,-18 8,-17 2,-16', (-2, -16, 184))
    elif pose == 'both':                                       # both arms over the face
        arm('M-17,11C-28,4 -31,-10 -24,-15C-18,-19 -8,-20 -3,-21', (1, -21, 0)); arm('M17,11C28,6 31,-4 25,-9C20,-13 9,-12 3,-11', (-1, -11, 180))
    elif pose == 'turn':                                       # turned aside, a hand up against the sight
        baton(-24, 52, -20, 94); arm('M-17,11C-23,22 -25,34 -24,48', (-24, 50, 88)); arm('M17,11C26,14 34,6 33,-4C32,-12 26,-20 20,-25', (18, -28, 236))
    elif pose == 'shield':                                     # the shield lifted before the face
        arm('M-17,11C-24,14 -28,6 -24,0', (-22, -2, -60)); shape('M-19,-33 C-8,-37 14,-37 25,-33 V12 C14,16 -8,16 -19,12 Z', INK, CREAM, 1.2); stroke('M-15.6,-29.6C-6,-33 12,-33 21.6,-29.6V9C12,12.4 -6,12.4 -15.6,9Z', .7, CREAM); stroke('M-9,-24L-9,-6M-4,-26L-4,-14', 1.1, CREAM)
    a('</g>')
for x, y, s, p, f in ((24, 78, 1.02, 'one', 1), (250, 72, 1.0, 'turn', 1), (66, 66, .98, 'both', 1), (292, 80, 1.04, 'both', 1), (104, 82, 1.06, 'shield', 1), (212, 82, 1.06, 'one', -1)): police(x, y, s, p, f)
# the mother: skin black, cloth red, a cream line cut round her
def limb(p, w): stroke(p, w + 3.4, CREAM); stroke(p, w, INK)
def hand(x, y, r, f):
    a(f'<g transform="translate({x} {y}) rotate({r}) scale({f} 1)">')
    for p, w in (('M-4,-7L-9.5,-28', 6.4), ('M3.6,-7L10,-27.5', 6.4)): stroke(p, w + 3.2, CREAM)
    shape('M-9,8 C-11,0 -10,-8 -6,-10 C0,-12.6 8,-11 10.4,-6 C12.4,-1 10,8 7,13 L-6,13 Z', INK, CREAM, 3.2)
    for p, w in (('M-4,-7L-9.5,-28', 6.4), ('M3.6,-7L10,-27.5', 6.4)): stroke(p, w, INK)
    shape('M-9,8 C-11,0 -10,-8 -6,-10 C0,-12.6 8,-11 10.4,-6 C12.4,-1 10,8 7,13 L-6,13 Z', INK)
    for p in ('M-9.6,-24.6l2.4,-.6M9,-23.6l2.2,.7', 'M-1.2,-9C-.6,-6 -.8,-4 -1.4,-2', 'M9.6,-4C7,-1 4,1 .6,1.6M8.6,1C6.4,3.4 4,4.6 1.4,5'): stroke(p, .8, CREAM)
    a('</g>')
limb('M118,150C100,138 88,124 84,110C81,98 80,84 79,62', 19); limb('M196,150C214,138 226,122 229,106C231,94 232,80 232,56', 19)
hand(78.5, 46, -5, 1); hand(232.5, 40, 6, -1)
shape('M157,116 C147,120 143,124 141,130 C128,134 112,138 104,150 C98,162 99,184 98,266 L216,266 C215,184 216,162 210,150 C202,138 186,134 173,130 C171,124 167,120 157,116 Z', INK, CREAM, 3.4)
stroke('M118,150C108,142 100,134 95,128', 17, INK); stroke('M196,150C206,142 214,133 219,126', 17, INK)
shape('M97,176 C116,168 138,171 157,172 C176,171 198,167 217,175 C221,200 226,230 229,266 L85,266 C88,230 93,200 97,176 Z', RED, CREAM, 2)     # the cloth
for p in ('M108,176C113,196 109,226 103,266', 'M126,173C132,196 129,226 123,266', 'M146,173C150,196 149,226 146,266', 'M171,173C167,196 168,226 172,266', 'M191,172C185,196 190,226 195,266', 'M208,174C203,196 208,226 214,266'): stroke(p, 1, CREAM)
stroke('M157,140C156.4,150 156.4,160 157,168', .9, CREAM); stroke('M130,146C136,150 140,157 141,164M184,146C178,150 174,157 173,164', .9, CREAM)
shape('M157,74 C139,74 130,88 131,104 C132,117 142,128 157,128 C172,128 182,117 183,104 C184,88 175,74 157,74 Z', RED, CREAM, 3)     # the headscarf
for p in ('M133.5,98C142,92 150,95 156,103', 'M134.5,108C142,103 149,103 155,107', 'M180.5,98C172,92 164,95 158,103', 'M179.5,108C172,103 165,103 159,107', 'M140,84C147,80 167,80 174,84'): stroke(p, 1.1, CREAM)
shape('M151,103 C154,100 160,100 163,103 C165,106 163,111 157,111 C151,111 149,106 151,103 Z', RED, CREAM, 1.2)
shape('M153,110 C149,118 143,127 139,137 C145,138 151,135 155,130 C157,124 157,116 157,111 Z', RED, CREAM, 1.4); shape('M160,110 C164,118 169,126 175,133 C169,136 163,135 159,129 C157,123 157,116 158,111 Z', RED, CREAM, 1.4)
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">' + ''.join(o) + '</svg>')
