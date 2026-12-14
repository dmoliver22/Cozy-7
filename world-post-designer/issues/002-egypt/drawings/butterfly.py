"""The Sinai baton blue, Pseudophilotes sinaicus, as a field-guide plate: male and female uppersides and the underside at twice
life size; a sprig of Sinai thyme at life size with a butterfly and a caterpillar on it; the caterpillar with its ant, three times
life size; and a key. Drawn from the description, measurements and plates in James (2006) and the description in Nakamura (1975)
as James reports it. The plate is 100.7 x 82.5 mm at the top of a 100.7 x 96 mm canvas, the rest white, so it can sit at the top of a frame of any height from 82.5 to 96 mm without being cropped.
python3 -I butterfly.py out.svg [--colour]"""
import sys, math
W, H = 100.7, 96.0          # the plate itself is PLATE_H tall at the top of the canvas; the rest is white, so a shorter frame crops nothing
PLATE_H = 82.5
INK = '#1d1b18'; RED = '#B5121B'; SOFT = '#6b665c'; PALE = '#b9b3a6'; SAND = '#f3eee2'
COLOUR = '--colour' in sys.argv
if COLOUR:   # the animal's own colours, for comparison with the paper's ink-and-red rule
    MALE, MALE_HI, FEMALE, GROUND, LUNULE, LEAF, FLOWER, LARVA = '#4e6fc2', '#86a4e3', '#5a4738', '#e6e3dc', '#e2993a', '#a3ae92', '#f3e8ec', '#c9cf92'
else:
    MALE, MALE_HI, FEMALE, GROUND, LUNULE, LEAF, FLOWER, LARVA = PALE, '#cfc9bb', SOFT, SAND, RED, '#dcd6c8', '#ffffff', '#ebe5d6'
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Newsreader" fill="{INK}" stroke-linecap="round" stroke-linejoin="round">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>', f'<rect x="0.3" y="0.3" width="{W-0.6}" height="{PLATE_H-0.6}" fill="none" stroke="{INK}" stroke-width="0.3"/>']
def t(x, y, s, size=2.4, anchor='start', weight=400, fill=INK, italic=False, ls=0):
    st = ' font-style="italic"' if italic else ''
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{fill}" letter-spacing="{ls}"{st}>{s}</text>')
def bez(p0, p1, p2, p3, u):
    v = 1 - u
    return (v**3*p0[0] + 3*v*v*u*p1[0] + 3*v*u*u*p2[0] + u**3*p3[0], v**3*p0[1] + 3*v*v*u*p1[1] + 3*v*u*u*p2[1] + u**3*p3[1])
def bez_n(p0, p1, p2, p3, u):
    """Unit normal of the curve at u, to the left of the direction of travel."""
    v = 1 - u
    dx = 3*v*v*(p1[0]-p0[0]) + 6*v*u*(p2[0]-p1[0]) + 3*u*u*(p3[0]-p2[0]); dy = 3*v*v*(p1[1]-p0[1]) + 6*v*u*(p2[1]-p1[1]) + 3*u*u*(p3[1]-p2[1])
    L = math.hypot(dx, dy) or 1
    return (dy / L, -dx / L)
def P(pts): return ' '.join(f'{x:.2f},{y:.2f}' for x, y in pts)
def seg(c): return 'C' + P(c[1:])   # a cubic segment from a 4-point list, the first point being the current point
uid = [0]
def nid():
    uid[0] += 1; return f'b{uid[0]}'

# ---- wings at life size, right side, thorax at the origin, y down -------------------------------------------------------
FW_COSTA = [(0.7, -0.3), (3.2, -2.4), (6.2, -4.6), (8.5, -5.6)]        # base to apex, 9.4 mm
FW_TERMEN = [(8.5, -5.6), (8.7, -3.3), (7.9, -0.5), (6.3, 2.0)]        # apex to tornus
FW_DORSUM = [(6.3, 2.0), (4.4, 1.7), (2.4, 1.3), (0.7, 0.9)]
HW_COSTA = [(0.5, 0.9), (2.4, 0.5), (4.6, 0.6), (6.0, 1.5)]
HW_OUTER1 = [(6.0, 1.5), (7.0, 2.7), (6.8, 4.8), (5.6, 6.3)]
HW_OUTER2 = [(5.6, 6.3), (4.6, 7.3), (3.0, 7.6), (1.8, 7.2)]
HW_INNER = [(1.8, 7.2), (1.0, 6.6), (0.4, 5.2), (0.5, 0.9)]
fw_path = f'M{P(FW_COSTA[:1])} {seg(FW_COSTA)} {seg(FW_TERMEN)} {seg(FW_DORSUM)} Z'
hw_path = f'M{P(HW_COSTA[:1])} {seg(HW_COSTA)} {seg(HW_OUTER1)} {seg(HW_OUTER2)} {seg(HW_INNER)} Z'
fw_termen = f'M{P(FW_TERMEN[:1])} {seg(FW_TERMEN)}'
hw_outer = f'M{P(HW_OUTER1[:1])} {seg(HW_OUTER1)} {seg(HW_OUTER2)}'

def fringe(path, k):
    """A chequered fringe: an ink band under the wing edge, half of it showing, with white dashes."""
    o.append(f'<path d="{path}" fill="none" stroke="{INK}" stroke-width="{0.5:.2f}"/>')
    o.append(f'<path d="{path}" fill="none" stroke="#fff" stroke-width="{0.5:.2f}" stroke-dasharray="0.42 0.42"/>')

def upper_wings(sex):
    """Right fore- and hindwing upperside at life size: fill, black distal margin (broad in the male), cell-end bar, veins, fringe."""
    fill = MALE if sex == 'm' else FEMALE
    margin = 1.15 if sex == 'm' else 0.5
    for path, termen, body_pts in ((hw_path, hw_outer, None), (fw_path, fw_termen, None)):
        cid = nid()
        fringe(termen, 1)
        o.append(f'<clipPath id="{cid}"><path d="{path}"/></clipPath>')
        o.append(f'<path d="{path}" fill="{fill}"/>')
        if sex == 'm' and COLOUR:   # a lighter sheen toward the base
            o.append(f'<path d="{path}" fill="url(#sheen)"/>')
        o.append(f'<g clip-path="url(#{cid})"><path d="{termen}" fill="none" stroke="{INK}" stroke-width="{2*margin:.2f}" stroke-linecap="square"/></g>')
        o.append(f'<path d="{path}" fill="none" stroke="{INK}" stroke-width="0.12"/>')
    vein = SOFT if sex == 'm' else '#8a8477'
    # veins: from the cell to the termen, and the two cell veins from the base
    for u in (0.18, 0.36, 0.54, 0.72, 0.9):
        x, y = bez(*FW_TERMEN, u); o.append(f'<path d="M1.6,-0.6 L{x:.2f},{y:.2f}" fill="none" stroke="{vein}" stroke-width="0.07"/>')
    for u in (0.2, 0.45, 0.7, 0.9):
        x, y = bez(*HW_OUTER1, u) if u < 0.5 else bez(*HW_OUTER2, (u - 0.5) * 2); o.append(f'<path d="M1.2,1.6 L{x:.2f},{y:.2f}" fill="none" stroke="{vein}" stroke-width="0.07"/>')
    o.append(f'<path d="M4.56,-2.8 L5.24,-1.8 M3.0,3.98 L3.8,3.22" fill="none" stroke="{INK}" stroke-width="0.32"/>')   # the black cell-end bars

def body_open(k):
    o.append(f'<path d="M-0.55,1.5 Q-0.7,4 0,6.2 Q0.7,4 0.55,1.5 Z" fill="{INK}"/>')
    for i in range(5): o.append(f'<path d="M-0.5,{1.9+i*0.75:.2f} q0.5,0.18 1,0" fill="none" stroke="#fff" stroke-width="0.06"/>')
    o.append(f'<ellipse cx="0" cy="0.3" rx="0.85" ry="1.25" fill="{INK}"/>')
    o.append(f'<circle cx="0" cy="-1.05" r="0.5" fill="{INK}"/>')
    o.append(f'<circle cx="-0.3" cy="-1.1" r="0.16" fill="#fff"/><circle cx="0.3" cy="-1.1" r="0.16" fill="#fff"/>')
    for s in (1, -1):
        d = f'M{0.3*s:.2f},-1.4 Q{1.6*s:.2f},-3.6 {3.3*s:.2f},-5.3'
        o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="0.2"/>')
        o.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="0.1" stroke-dasharray="0.25 0.25"/>')
        o.append(f'<ellipse cx="{3.45*s:.2f}" cy="-5.5" rx="0.42" ry="0.26" transform="rotate({-50*s:.0f} {3.45*s:.2f} -5.5)" fill="{INK}"/>')

def open_butterfly(cx, cy, k, sex):
    o.append(f'<g transform="translate({cx:.2f},{cy:.2f}) scale({k})">')
    o.append('<g>'); upper_wings(sex); o.append('</g>')
    o.append('<g transform="scale(-1,1)">'); upper_wings(sex); o.append('</g>')
    body_open(k)
    o.append('</g>')

# ---- the underside: wings closed, seen from the side, head to the left, thorax at the origin ---------------------------
FWC_COSTA = [(0.2, -0.4), (-0.4, -3.2), (-1.0, -6.6), (-1.2, -9.6)]
FWC_TERMEN = [(-1.2, -9.6), (0.8, -9.4), (2.9, -7.9), (4.2, -6.0)]
FWC_DORSUM = [(4.2, -6.0), (2.6, -4.0), (1.2, -2.0), (0.2, -0.4)]
HWC_DORSUM = [(0.0, 0.0), (2.0, 0.4), (3.6, 0.6), (4.6, 0.2)]
HWC_OUTER1 = [(4.6, 0.2), (5.8, -0.6), (6.4, -2.6), (5.9, -4.4)]
HWC_OUTER2 = [(5.9, -4.4), (5.2, -5.9), (3.7, -6.9), (2.3, -6.9)]
HWC_COSTA = [(2.3, -6.9), (1.1, -6.4), (0.2, -3.4), (0.0, 0.0)]
fwc_path = f'M{P(FWC_COSTA[:1])} {seg(FWC_COSTA)} {seg(FWC_TERMEN)} {seg(FWC_DORSUM)} Z'
hwc_path = f'M{P(HWC_DORSUM[:1])} {seg(HWC_DORSUM)} {seg(HWC_OUTER1)} {seg(HWC_OUTER2)} {seg(HWC_COSTA)} Z'
fwc_termen = f'M{P(FWC_TERMEN[:1])} {seg(FWC_TERMEN)}'
hwc_outer = f'M{P(HWC_OUTER1[:1])} {seg(HWC_OUTER1)} {seg(HWC_OUTER2)}'
def hw_outer_pt(u):
    return (bez(*HWC_OUTER1, u * 2), bez_n(*HWC_OUTER1, u * 2)) if u < 0.5 else (bez(*HWC_OUTER2, (u - 0.5) * 2), bez_n(*HWC_OUTER2, (u - 0.5) * 2))

def spot(x, y, r=0.32, ring=0.14, fill=INK):
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r + ring:.2f}" fill="#fff"/><circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{fill}"/>')

def closed_butterfly(cx, cy, k, rot=0, legs=True):
    o.append(f'<g transform="translate({cx:.2f},{cy:.2f}) rotate({rot}) scale({k})">')
    # forewing first: the hindwing lies over it
    fringe(fwc_termen, k)
    o.append(f'<path d="{fwc_path}" fill="{GROUND}" stroke="{INK}" stroke-width="0.12"/>')
    o.append(f'<path d="M-0.3,-6.7 L0.7,-6.9" fill="none" stroke="{INK}" stroke-width="0.3"/>')   # cell-end bar
    for u in (0.12, 0.3, 0.48, 0.66, 0.84):   # the postdiscal row, ringed white
        p = bez(*FWC_TERMEN, u); n = bez_n(*FWC_TERMEN, u)
        spot(p[0] - 1.7 * n[0], p[1] - 1.7 * n[1], 0.3, 0.13)
        q = bez(*FWC_TERMEN, u + 0.06); m = bez_n(*FWC_TERMEN, u + 0.06)
        o.append(f'<circle cx="{q[0] - 0.7*m[0]:.2f}" cy="{q[1] - 0.7*m[1]:.2f}" r="0.14" fill="{SOFT}"/>')   # submarginal dots
    # hindwing
    fringe(hwc_outer, k)
    o.append(f'<path d="{hwc_path}" fill="{GROUND}" stroke="{INK}" stroke-width="0.12"/>')
    for x, y in ((1.0, -1.8), (1.3, -4.2), (2.5, -5.9)): spot(x, y, 0.26, 0.12)
    o.append(f'<path d="M2.33,-3.96 L2.87,-3.24" fill="none" stroke="{INK}" stroke-width="0.3"/>')
    for u in (0.08, 0.22, 0.36, 0.5, 0.64, 0.78, 0.9):
        p, n = hw_outer_pt(u); spot(p[0] + 2.25 * n[0], p[1] + 2.25 * n[1], 0.3, 0.13)
    for i in range(6):   # the submarginal lunules, each capped outside by a black marginal spot ringed white
        u0 = 0.1 + i * 0.145
        pts = []
        for j in range(5):
            p, n = hw_outer_pt(u0 + j * 0.02); pts.append((p[0] + 1.05 * n[0], p[1] + 1.05 * n[1]))
        o.append(f'<path d="M{P(pts[:1])} L{P(pts[1:])}" fill="none" stroke="{LUNULE}" stroke-width="0.5" stroke-linecap="butt"/>')
        p, n = hw_outer_pt(u0 + 0.04); spot(p[0] + 0.42 * n[0], p[1] + 0.42 * n[1], 0.17, 0.1)
    # body, hairy and pale below; head, eye, ringed antenna with a club; legs
    o.append(f'<path d="M1.0,-0.1 Q3.4,-0.1 5.0,0.7 Q3.4,1.3 1.0,1.1 Z" fill="{SOFT}"/>')
    for i in range(5): o.append(f'<path d="M{1.5+i*0.7:.2f},-0.05 q0.1,0.6 0,1.1" fill="none" stroke="#fff" stroke-width="0.07"/>')
    o.append(f'<ellipse cx="0.4" cy="0.4" rx="1.0" ry="0.75" fill="{SOFT}"/>')
    for i in range(7):
        a = -2.4 + i * 0.5; o.append(f'<path d="M{0.4+0.9*math.cos(a):.2f},{0.4+0.7*math.sin(a):.2f} l{0.28*math.cos(a):.2f},{0.28*math.sin(a):.2f}" fill="none" stroke="{SOFT}" stroke-width="0.08"/>')
    o.append(f'<circle cx="-0.55" cy="0.25" r="0.46" fill="{SOFT}"/><circle cx="-0.72" cy="0.2" r="0.26" fill="{INK}"/><circle cx="-0.8" cy="0.12" r="0.08" fill="#fff"/>')
    d = 'M-0.7,-0.15 Q-2.3,-2.1 -3.8,-3.9'
    o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="0.2"/><path d="{d}" fill="none" stroke="#fff" stroke-width="0.1" stroke-dasharray="0.25 0.25"/>')
    o.append(f'<ellipse cx="-3.95" cy="-4.1" rx="0.42" ry="0.26" transform="rotate(-50 -3.95 -4.1)" fill="{INK}"/>')
    if legs:
        o.append(f'<path d="M0.2,1.0 l-0.5,1.0 l-0.3,0.9 M0.9,1.1 l0.2,1.0 l-0.1,0.9 M-0.2,0.9 l-1.0,0.6 l-0.5,0.8" fill="none" stroke="{INK}" stroke-width="0.12"/>')
    o.append('</g>')

# ---- Sinai thyme, a caterpillar and its ant ----------------------------------------------------------------------------
def leaf(x, y, ang, L=2.4, w=0.9):
    o.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{L/2:.2f}" ry="{w/2:.2f}" transform="rotate({ang:.0f} {x:.2f} {y:.2f})" fill="{LEAF}" stroke="{INK}" stroke-width="0.1"/>')
def flower_head(x, y, r=2.3, n=9, buds=False):
    """A terminal head: a dense whorl of woolly calyces, the upper ones with small two-lipped flowers, or all in bud."""
    pts = []
    for i in range(n):
        a = 2.399963 * i; rr = r * math.sqrt((i + 0.5) / n)
        pts.append((x + rr * math.cos(a) * 1.05, y + rr * math.sin(a) * 0.7))
    pts.sort(key=lambda p: -p[1])   # draw the lower ones first
    for fx, fy in pts:
        o.append(f'<ellipse cx="{fx:.2f}" cy="{fy + 0.45:.2f}" rx="0.6" ry="0.78" fill="{LEAF}" stroke="{INK}" stroke-width="0.09"/>')
        for s in (-1, 1): o.append(f'<path d="M{fx + 0.3*s:.2f},{fy + 1.0:.2f} l{0.28*s:.2f},-0.3" fill="none" stroke="{INK}" stroke-width="0.07"/>')   # calyx teeth
        if buds or fy > y + 0.3:
            o.append(f'<ellipse cx="{fx:.2f}" cy="{fy - 0.15:.2f}" rx="0.36" ry="0.5" fill="{FLOWER}" stroke="{INK}" stroke-width="0.09"/>')
        else:
            o.append(f'<path d="M{fx-0.55:.2f},{fy:.2f} q0.55,-0.95 1.1,0 q-0.3,0.35 -0.55,0.3 q-0.25,0.05 -0.55,-0.3 Z" fill="{FLOWER}" stroke="{INK}" stroke-width="0.09"/>')
            o.append(f'<path d="M{fx-0.3:.2f},{fy+0.25:.2f} q0.3,0.55 0.6,0" fill="none" stroke="{INK}" stroke-width="0.09"/>')
def stem(pts, w0=0.55, w1=0.25):
    o.append(f'<path d="M{P(pts[:1])} {seg(pts)}" fill="none" stroke="{INK}" stroke-width="{w0:.2f}"/>')
    o.append(f'<path d="M{P(pts[:1])} {seg(pts)}" fill="none" stroke="{SOFT}" stroke-width="{w1:.2f}"/>')
def leafy(pts, start=0.08, end=0.9, step=0.1, L=2.4, w=0.9):
    u = start
    k = 0
    while u <= end:
        x, y = bez(*pts, u); n = bez_n(*pts, u)
        ang = math.degrees(math.atan2(n[1], n[0]))
        if k % 2 == 0:
            leaf(x + 0.9 * n[0], y + 0.9 * n[1], ang - 25, L, w); leaf(x - 0.9 * n[0], y - 0.9 * n[1], ang + 180 + 25, L, w)
        else:   # the decussate pair, seen end on
            leaf(x + 0.5 * n[0], y + 0.5 * n[1], ang + 60, L * 0.6, w); leaf(x - 0.5 * n[0], y - 0.5 * n[1], ang + 120, L * 0.6, w)
        u += step; k += 1

def caterpillar(cx, cy, k, rot=0):
    """A grown larva, 8.5 mm, woodlouse-shaped, with a darker dorsal line, segment folds and short pale setae."""
    o.append(f'<g transform="translate({cx:.2f},{cy:.2f}) rotate({rot}) scale({k})">')
    body = 'M0,0.1 C0.4,-1.5 2.0,-2.2 4.2,-2.2 C6.4,-2.2 8.0,-1.5 8.5,-0.3 C8.0,0.5 6.4,0.95 4.2,0.95 C2.0,0.95 0.5,0.6 0,0.1 Z'
    o.append(f'<path d="{body}" fill="{LARVA}" stroke="{INK}" stroke-width="0.1"/>')
    for i in range(1, 10):   # segment folds
        x = 0.6 + i * 0.84; h = 1.1 + 0.9 * math.sin(math.pi * i / 10)
        o.append(f'<path d="M{x:.2f},{-h-0.35:.2f} q-0.25,{h+0.3:.2f} 0,{2*h*0.62+0.3:.2f}" fill="none" stroke="{SOFT}" stroke-width="0.07"/>')
    o.append(f'<path d="M0.8,-0.9 Q4.2,-1.9 7.8,-0.9" fill="none" stroke="{SOFT}" stroke-width="0.22"/>')   # dorsal line
    o.append(f'<path d="M1.4,-0.5 Q4.2,-1.2 7.2,-0.5" fill="none" stroke="{SOFT if not COLOUR else "#d9b94a"}" stroke-width="0.1" stroke-dasharray="0.5 0.34"/>')
    for i in range(16):   # setae along the back and the skirt
        x = 0.7 + i * 0.5; y = -2.2 + 1.6 * (1 - math.sin(math.pi * (x - 0) / 8.7)) * 0.5
        o.append(f'<path d="M{x:.2f},{y:.2f} l{(-0.1 if i < 8 else 0.1):.2f},-0.35" fill="none" stroke="{SOFT}" stroke-width="0.06"/>')
        o.append(f'<path d="M{x+0.2:.2f},{0.95 - 0.5*abs(math.cos(math.pi*(x)/8.7))**0.5*0.3:.2f} l0,0.3" fill="none" stroke="{SOFT}" stroke-width="0.06"/>')
    o.append(f'<circle cx="0.35" cy="0.35" r="0.3" fill="{INK}"/>')   # the small dark head, tucked under
    o.append(f'<ellipse cx="6.9" cy="-1.5" rx="0.35" ry="0.16" fill="none" stroke="{INK}" stroke-width="0.09"/>')   # the honey gland on the seventh segment
    o.append('</g>')

def ant(cx, cy, k, rot=0):
    """Lepisiota obtusa, about 3 mm, head to the left, in ink."""
    o.append(f'<g transform="translate({cx:.2f},{cy:.2f}) rotate({rot}) scale({k})">')
    o.append(f'<ellipse cx="2.2" cy="0" rx="0.62" ry="0.42" fill="{INK}"/>')                       # gaster
    o.append(f'<path d="M1.5,0 l-0.2,-0.3 l-0.1,0.3 Z" fill="{INK}"/>')                            # petiole
    o.append(f'<ellipse cx="0.65" cy="0" rx="0.6" ry="0.26" fill="{INK}"/>')                      # thorax
    o.append(f'<circle cx="-0.3" cy="0" r="0.3" fill="{INK}"/>')                                  # head
    o.append(f'<path d="M-0.5,-0.1 l-0.4,-0.5 l-0.5,-0.1 M-0.5,0.1 l-0.4,0.5 l-0.5,0.1" fill="none" stroke="{INK}" stroke-width="0.07"/>')   # antennae
    legs = 'M0.3,-0.15 l-0.5,-0.6 l-0.3,-0.5 M0.7,-0.2 l0.1,-0.7 l0.3,-0.5 M1.0,-0.1 l0.7,-0.5 l0.4,-0.4 ' \
           'M0.3,0.15 l-0.5,0.6 l-0.3,0.5 M0.7,0.2 l0.1,0.7 l0.3,0.5 M1.0,0.1 l0.7,0.5 l0.4,0.4'
    o.append(f'<path d="{legs}" fill="none" stroke="{INK}" stroke-width="0.07"/>')
    o.append('</g>')

def label(x, y, s, anchor='middle'): t(x, y, s, 1.9, anchor, 500, INK, ls=0.12)

# ---- the plate ----------------------------------------------------------------------------------------------------------
if COLOUR:
    o.append(f'<defs><radialGradient id="sheen" cx="0" cy="0" r="7" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{MALE_HI}" stop-opacity="0.9"/><stop offset="1" stop-color="{MALE_HI}" stop-opacity="0"/></radialGradient></defs>')
t(3.2, 5.4, 'THE SINAI BATON BLUE', 3.4, 'start', 600, INK, ls=0.45)
t(3.2, 8.7, 'Pseudophilotes sinaicus Nakamura, 1975 · Lycaenidae, the blues', 2.3, 'start', 400, SOFT, italic=True)
o.append(f'<line x1="3.2" y1="10.3" x2="{W-3.2:.2f}" y2="10.3" stroke="{INK}" stroke-width="0.25"/>')

# row 1: twice life size
open_butterfly(22.5, 27.0, 2, 'm')
open_butterfly(60.5, 27.0, 2, 'f')
closed_butterfly(86.5, 33.6, 2, rot=-12, legs=False)
label(22.5, 44.3, 'MALE, UPPERSIDE · ×2'); label(60.5, 44.3, 'FEMALE, UPPERSIDE · ×2'); label(87.0, 44.3, 'UNDERSIDE · ×2')
t(87.0, 46.4, 'the same in both sexes', 1.8, 'middle', 400, SOFT, italic=True)
o.append(f'<line x1="30" y1="47.6" x2="{W-3.2:.2f}" y2="47.6" stroke="{PALE}" stroke-width="0.2"/>')

# row 2, left: a sprig of Sinai thyme at life size, a butterfly at nectar on it and a caterpillar on a bud
main = [(14.0, 77.0), (13.4, 72.4), (14.6, 66.4), (15.6, 61.6)]
left = [(13.7, 71.4), (10.5, 69.4), (7.6, 66.9), (6.8, 63.0)]
right = [(14.6, 68.9), (18.6, 67.9), (22.0, 65.4), (23.0, 62.0)]
stem(main, 0.7, 0.3); stem(left, 0.4, 0.18); stem(right, 0.4, 0.18)
leafy(main, 0.1, 0.8, 0.1); leafy(left, 0.3, 0.85, 0.14, 2.0, 0.8); leafy(right, 0.3, 0.85, 0.14, 2.0, 0.8)
flower_head(15.7, 60.4, 2.4, 9); flower_head(6.8, 61.8, 1.8, 7, buds=True); flower_head(23.1, 60.8, 1.9, 7)
closed_butterfly(16.6, 56.4, 1, rot=-8)          # at nectar on the top head, life size
caterpillar(8.6, 68.0, 1, rot=-108)               # a grown larva climbing the left branch toward the buds, life size
o.append(f'<line x1="3" y1="75.6" x2="13" y2="75.6" stroke="{INK}" stroke-width="0.3"/><line x1="3" y1="74.8" x2="3" y2="76.4" stroke="{INK}" stroke-width="0.3"/><line x1="13" y1="74.8" x2="13" y2="76.4" stroke="{INK}" stroke-width="0.3"/>')
t(8.0, 74.2, '10 mm', 1.8, 'middle', 400, INK)
t(3.2, 79.3, 'SINAI THYME · LIFE SIZE', 1.8, 'start', 500, INK, ls=0.1)
t(3.2, 81.4, 'Thymus decussatus, its only food', 1.8, 'start', 400, SOFT, italic=True)

# row 2, middle: the caterpillar and its ant, three times life size
caterpillar(31.0, 66.6, 3, rot=-4)
ant(49.6, 58.0, 3, rot=168)
t(46.5, 79.3, 'CATERPILLAR AND ANT · ×3', 1.8, 'middle', 500, INK, ls=0.1)
t(46.5, 81.4, 'Lepisiota obtusa milks and guards it', 1.8, 'middle', 400, SOFT, italic=True)

# row 2, right: the key, with a hanging indent
kx = 62.5; tx = kx + 13.6; y = 51.4; lh = 2.1
key = [('FOREWING', ['9.4 mm in males, 9.7 in', 'females: the means of', '430 measured in 2002']),
       ('SMALLEST', ['6.25 mm, a male, 2003']),
       ('FLIES', ['April to June']),
       ('HOME', ['thyme ledges above', '1,800 m, within 3 km', 'of St Katherine']),
       ('ENEMIES', ['the ant Crematogaster', 'aegyptiaca; the Sinai', 'agama; spiders; goats']),
       ('STATUS', ['Critically Endangered', '(IUCN Red List, 2012)'])]
for head, lines in key:
    t(kx, y, head, 1.6, 'start', 600, RED, ls=0.2)
    for i, line in enumerate(lines):
        o.append(f'<text x="{tx:.2f}" y="{y + i*lh:.2f}" font-size="1.9" fill="{INK}">{line}</text>')
    y += lh * len(lines) + 0.5
o.append(f'<path d="M{kx:.2f},48.8 h{W-3.2-kx:.2f}" stroke="{PALE}" stroke-width="0.2"/>')
o.append('</svg>')
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(o))
print(sys.argv[1], len(o), 'elements')
