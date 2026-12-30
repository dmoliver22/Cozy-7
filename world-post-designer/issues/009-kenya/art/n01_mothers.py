"""Page 1. A mother seen from behind, both hands up in a victory sign, and the riot police covering their faces ("The police shielded their faces at the sight of the naked women, the report says,
as they retreated"; "a 70-year-old mother raised her hands in a victory sign": Ukombozi Review, 26 January 2023, from the newspapers of March 1992). Nobody's likeness. n01_mothers.py out.svg"""
import re, sys
import numpy as np
W, H = 312, 282; INK, RED, CREAM = '#141211', '#B5121B', '#faf4e6'; o = []; a = o.append
def stroke(p, w, c, extra=''): a(f'<path d="{p}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')
def shape(p, c, line=None, w=1): a(f'<path d="{p}" fill="{c}"' + (f' stroke="{line}" stroke-width="{w}" stroke-linejoin="round"' if line else '') + '/>')
def bez(p):
    c = [float(v) for v in re.findall(r'-?\d*\.?\d+', p)]; q = np.array(c).reshape(-1, 2); out = []; t = np.linspace(0, 1, 40)[:, None]
    for k in range(0, len(q) - 1, 3): out.append((1 - t) ** 3 * q[k] + 3 * (1 - t) ** 2 * t * q[k + 1] + 3 * (1 - t) * t ** 2 * q[k + 2] + t ** 3 * q[k + 3])
    return np.vstack([out[0]] + [z[1:] for z in out[1:]])
COAT = np.vstack([bez('M-6,-2 C-14,1 -20,4 -21,13'), [[-23, 48], [-20, 230], [20, 230], [23, 48]], bez('M21,13 C20,4 14,1 6,-2')])
def inside(q):                                                    # which points lie on the coat
    u, v = COAT, np.roll(COAT, -1, 0); x, y = q[:, :1], q[:, 1:]; hit = ((u[:, 1] > y) != (v[:, 1] > y)) & (x < (v[:, 0] - u[:, 0]) * (y - u[:, 1]) / (v[:, 1] - u[:, 1] + 1e-9) + u[:, 0]); return hit.sum(1) % 2 == 1
def police(x, y, s, pose, f=1):
    a(f'<g transform="translate({x} {y}) scale({s*f} {s})">')
    # the coat
    shape('M-6,-2 C-14,1 -20,4 -21,13 L-23,48 L-20,230 L20,230 L23,48 L21,13 C20,4 14,1 6,-2 Z', INK, CREAM, 1.1)
    for p in ('M0,4V230', 'M-20.5,50H20.5', 'M-20.5,55.5H20.5'): stroke(p, .7, CREAM)
    shape('M-3.4,49.2h6.8v7h-6.8z', CREAM); shape('M-1.6,50.8h3.2v3.8h-3.2z', INK)
    for v in (14, 24, 34, 44): a(f'<circle cx="3" cy="{v}" r=".8" fill="{CREAM}"/>')
    for q in (-1, 1): stroke(f'M{q*7},18h{q*8}M{q*7},18v9h{q*8}v-9M{q*7},21.4l{q*4},2.2l{q*4},-2.2', .6, CREAM)
    # the head and the helmet
    shape('M-8,-22 V-9 C-8,-2 -4,1 0,1 C4,1 8,-2 8,-9 V-22 Z', INK, CREAM, .8)
    helmet = 'M-12.4,-17.5 C-13.6,-38 -6,-42.5 0,-42.5 C6,-42.5 13.6,-38 12.4,-17.5 C6,-20.5 -6,-20.5 -12.4,-17.5 Z'
    shape(helmet, INK, CREAM, 1.1); stroke('M-12.6,-22.5C-6,-25.4 6,-25.4 12.6,-22.5', .8, CREAM); stroke('M-7,-36C-5,-38.6 -2.4,-39.6 .4,-39.6', 1.2, CREAM); stroke('M-11.4,-17C-10,-6 -5,.6 0,.8M11.4,-17C10,-6 5,.6 0,.8', .7, CREAM)
    def arm(p, up, w=9.6):                                      # a sleeve that grows out of the coat: its top edge from the shoulder line, its lower edge from the side of the coat; the hand comes out of the cuff
        B = bez(p); d = np.gradient(B, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; n = np.stack([-d[:, 1], d[:, 0]], 1) * w / 2; g = np.sign(B[0][0])
        line = lambda q: 'M' + 'L'.join(f'{u:.2f},{v:.2f}' for u, v in q); SP, ST = np.array([g * 14.6, 2.55]), np.array([g * .90, .43]); LP, LT = np.array([g * 21.7, 27.]), np.array([g * -.06, -1.]); E = []
        edges = sorted((B + n, B - n), key=lambda q: np.hypot(*(q[8] - SP)))
        for q, P0, T0, on in ((edges[0], SP, ST, True), (edges[1], LP, LT, up)):
            if not on: E.append(q[int(len(q) * .20):]); continue
            m = int(np.argmax(np.hypot(*(q - P0).T) > (12 if up else 9))); T1 = q[m + 1] - q[m]; T1 = T1 / np.hypot(*T1); c = np.hypot(*(q[m] - P0)) * .42; E.append(np.vstack([bez(' '.join(f'{v:.3f}' for v in np.r_[P0, P0 + T0 * c, q[m] - T1 * c, q[m]])), q[m + 1:]]))
        hx, hy = B[-1] + d[-1] * 3.7; a(f'<g transform="translate({hx:.2f} {hy:.2f}) rotate({np.degrees(np.arctan2(d[-1][1], d[-1][0])):.1f})">'); shape('M-4.6,-4.2 C-1,-5.6 6,-5 9.4,-3.6 C11,-3 11,-1.4 9.6,-1.2 L11,-.6 C12,.4 11.4,1.8 10,1.8 L10.4,2.4 C11,3.8 9.6,4.6 8.4,4.4 C4,5.4 -1,5.4 -4.6,4.2 Z', INK, CREAM, 1); stroke('M4.6,-1.4H9.6M4.6,1.6H10', .6, CREAM); a('</g>')
        body = line(np.vstack([E[0], E[1][::-1]])) + 'Z'; shape(body, INK, INK, 1.3 if up else .2)
        stroke(line(E[0]) + 'L' + f'{E[1][-1][0]:.2f},{E[1][-1][1]:.2f}', 1.1, CREAM); stroke(line(E[1]), 1.1, CREAM)
    baton = lambda x0, y0, x1, y1: (stroke(f'M{x0},{y0}L{x1},{y1}', 5.2, CREAM), stroke(f'M{x0},{y0}L{x1},{y1}', 3.4, INK))
    if pose == 'one':                                          # one arm across the eyes, the club hanging
        baton(-25, 50, -29, 96); arm('M-17,11C-23,22 -26,34 -25,48', False); arm('M17,11C27,4 31,-8 25,-14C20,-18 8,-17 2,-16', True)
    elif pose == 'both':                                       # both arms over the face
        shape('M-15,3C-26,0 -27,-9 -20,-13L-6,-14L-2,0Z', INK); shape('M-6,-2C-9,-.8 -12,1 -14.6,2.55', 'none', CREAM, 1.1); stroke('M-11.4,-17C-10,-6 -5,.6 0,.8', .7, CREAM); arm('M-17,11C-28,4 -31,-10 -24,-15C-18,-19 -8,-20 -3,-21', True); arm('M17,11C28,6 31,-4 25,-9C20,-13 9,-12 3,-11', True)
    elif pose == 'shield':                                     # the shield lifted before the face
        arm('M-17,11C-24,14 -28,6 -24,0', True); shape('M-19,-33 C-8,-37 14,-37 25,-33 V12 C14,16 -8,16 -19,12 Z', INK, CREAM, 1.2); stroke('M-15.6,-29.6C-6,-33 12,-33 21.6,-29.6V9C12,12.4 -6,12.4 -15.6,9Z', .7, CREAM); stroke('M-9,-24L-9,-6M-4,-26L-4,-14', 1.1, CREAM)
    a('</g>')
for x, y, s, p, f in ((32, 78, 1.02, 'one', 1), (251, 70, 1.0, 'one', -1), (66, 66, .98, 'both', 1), (293, 80, 1.04, 'one', 1), (104, 82, 1.06, 'shield', 1), (210, 82, 1.06, 'both', 1)): police(x, y, s, p, f)
# the mother: skin black, cloth red, a cream line cut round her
def tube(p, ws):                                                  # a limb whose width follows ws along it
    B = bez(p); d = np.gradient(B, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; w = np.interp(np.linspace(0, 1, len(B)), np.linspace(0, 1, len(ws)), ws)[:, None] / 2; m = np.stack([-d[:, 1], d[:, 0]], 1) * w; q = np.vstack([B + m, (B - m)[::-1]]); return 'M' + 'L'.join(f'{u:.2f},{v:.2f}' for u, v in q) + 'Z'
# her hands from the back, for she shows the palms to the police: the first two fingers up, the other two folded down on the far side, nails and knuckles towards us
PALM = 'M-7,20 C-7,12 -12.4,7 -12.6,0 C-12.8,-4.6 -9.6,-6.6 -7.4,-5 C-7,-9.4 -3,-10.6 -1,-7.6 L8.6,-6.6 C9.8,-3 12.6,1 12.4,5 C12.2,10 7,13 7,20 Z'; MID = 'M.2,-4 L-4.8,-31'; IND = 'M5.6,-4 L12.4,-28'
HANDS = ((79, 44, -4, 1), (232, 38, 5, -1)); ARMS = (('M124,154C104,140 90,126 84,110C80,98 81.4,78 79.8,56', (26, 22, 18.5, 14.2)), ('M190,154C210,140 224,124 229,106C232,92 229.2,70 230.95,50', (26, 22, 18.5, 14.2)))
BACK = 'M157,116 C147,120 143,124 141,130 C130,134 118,137 110,146 C101,158 99,184 98,284 L216,284 C215,184 213,158 204,146 C196,137 184,134 173,130 C171,124 167,120 157,116 Z'
def hands(ink):
    for x, y, r, f in HANDS:
        a(f'<g transform="translate({x} {y}) rotate({r}) scale({f} 1)">')
        if not ink: shape(PALM, CREAM, CREAM, 5.2); [stroke(p, 7.2 + 5.2, CREAM) for p in (MID, IND)]
        else:
            shape(PALM, INK); [stroke(p, 7.2, INK) for p in (MID, IND)]
            for x0, y0, x1, y1 in ((.2, -4, -4.8, -31), (5.6, -4, 12.4, -28)):                      # nail, two joints, knuckle, tendon
                L = np.hypot(x1 - x0, y1 - y0); t = np.degrees(np.arctan2(x1 - x0, y0 - y1)); a(f'<g transform="translate({x0} {y0}) rotate({t:.1f})">')
                stroke(f'M-1.9,{-L+1.6}C-1.9,{-L-2.6} 1.9,{-L-2.6} 1.9,{-L+1.6}C1.2,{-L+2.6} -1.2,{-L+2.6} -1.9,{-L+1.6}Z', .75, CREAM)
                for u in (.36, .70): stroke(f'M-1.7,{-L*u}C-.8,{-L*u-.7} .8,{-L*u-.7} 1.7,{-L*u}M-1.3,{-L*u+1.3}C-.6,{-L*u+.8} .6,{-L*u+.8} 1.3,{-L*u+1.3}', .6, CREAM)
                a('</g>')
            stroke('M-7.2,-4.6C-7,-2 -7,0 -7.4,2.4M-1.2,-7C-1.4,-4.6 -1.6,-2.6 -2,-.6', .8, CREAM); stroke('M-10.8,-2.4C-10.2,-3.6 -9.2,-3.8 -8.4,-3M-5.6,-5.6C-4.8,-7 -3.4,-7.2 -2.6,-6.2M-1,-2.6C-.2,-3.6 1.2,-3.6 2,-2.6M4.2,-2.4C5,-3.4 6.4,-3.2 7.2,-2.2', .7, CREAM)
            stroke('M-3.4,1.4C-3,5 -2.4,8.6 -1.8,12M.8,1C.8,5 .7,8.6 .4,12.4M5.2,1.4C4.6,5 3.6,9 2.8,12.4', .55, CREAM)
        a('</g>')
for p, w in ARMS: shape(tube(p, w), CREAM, CREAM, 5.2)                    # first the light edge of the whole figure, then the figure: one skin, with no seam at the wrist
hands(False); stroke(BACK, 5.4, CREAM)
for p, w in ARMS: shape(tube(p, w), INK)
shape(BACK, INK); hands(True)
shape('M97,176 C116,168 138,171 157,172 C176,171 198,167 217,175 C222,204 228,240 231,286 L83,286 C86,240 92,204 97,176 Z', RED, CREAM, 2.8)     # the cloth
for p in ('M108,176C113,200 108,236 101,284', 'M126,173C132,200 128,236 121,284', 'M146,173C150,200 149,236 145,284', 'M171,173C167,200 168,236 173,284', 'M191,172C185,200 191,236 197,284', 'M208,174C203,200 209,236 216,284'): stroke(p, 1.7, CREAM)
for x, y, r in ((120.6, 193, -3), (139.4, 214, 2), (178, 214, -2), (196, 193, 3), (118, 234, 5), (137, 255, 4), (158.6, 235, 0), (181, 255, -4), (198.6, 234, -5), (158.5, 192, 0), (112.6, 272, 9), (204, 272, -9), (159, 274, 0)):        # the print of the cloth, made up for this drawing
    a(f'<g transform="translate({x} {y}) rotate({r})" fill="{CREAM}"><path d="M0,-6.6C2.6,-4.2 2.6,-1.8 0,.4C-2.6,-1.8 -2.6,-4.2 0,-6.6Z"/><path d="M-1.2,1.4C-4.6,1 -6.4,-.8 -6.8,-3.8C-3.6,-3.8 -1.6,-1.8 -1.2,1.4Z"/><path d="M1.2,1.4C4.6,1 6.4,-.8 6.8,-3.8C3.6,-3.8 1.6,-1.8 1.2,1.4Z"/><circle cx="0" cy="4" r="1.15"/><circle cx="-3.6" cy="4.4" r=".8"/><circle cx="3.6" cy="4.4" r=".8"/></g>')
stroke('M157,140C156.4,150 156.4,160 157,167', 1.5, CREAM); stroke('M130,146C136,150 140,157 141,164M184,146C178,150 174,157 173,164', 1.5, CREAM)
shape('M157,74 C139,74 130,88 131,104 C132,117 142,128 157,128 C172,128 182,117 183,104 C184,88 175,74 157,74 Z', RED, CREAM, 3.4)     # the headscarf
for p in ('M133.5,98C142,92 150,95 156,103', 'M134.5,108C142,103 149,103 155,107', 'M180.5,98C172,92 164,95 158,103', 'M179.5,108C172,103 165,103 159,107', 'M140,84C147,80 167,80 174,84'): stroke(p, 1.6, CREAM)
shape('M151,103 C154,100 160,100 163,103 C165,106 163,111 157,111 C151,111 149,106 151,103 Z', RED, CREAM, 1.2)
shape('M153,110 C149,118 143,127 139,137 C145,138 151,135 155,130 C157,124 157,116 157,111 Z', RED, CREAM, 1.4); shape('M160,110 C164,118 169,126 175,133 C169,136 163,135 159,129 C157,123 157,116 158,111 Z', RED, CREAM, 1.4)
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">' + ''.join(o) + '</svg>')
