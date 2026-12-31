"""The map signs of the native painters of about 1580, redrawn for The World Post after the forms described in the studies of the Relaciones geográficas:
a bell-shaped hill for a place, footprints for a road, a blue band with curls for water, a house in section. Our own drawing: no manuscript is traced.
Everything returns SVG text in millimetres."""
import math
INK, CREAM, RED = '#141211', '#faf4e6', '#B5121B'
def hill(x, y, h, fill=CREAM, line=INK, band=RED, sw=None):
    """a hill whose foot stands at (x, y), h mm tall"""
    k = h / 100; s = sw or max(.28, 2.4 * k)
    p = 'M-30 0C-46 0 -50 -12 -42 -20C-36 -26 -30 -22 -31 -17M-42 -20C-52 -30 -46 -46 -36 -48C-44 -60 -34 -80 -18 -88C-16 -100 16 -100 18 -88C34 -80 44 -60 36 -48C46 -46 52 -30 42 -20C50 -12 46 0 30 0'
    body = 'M-30 0C-46 0 -50 -12 -42 -20C-52 -30 -46 -46 -36 -48C-44 -60 -34 -80 -18 -88C-16 -100 16 -100 18 -88C34 -80 44 -60 36 -48C46 -46 52 -30 42 -20C50 -12 46 0 30 0Z'
    net = ''.join(f'M{a} {b}l5 -5l5 5l-5 5z' for a, b in ((-24, -62), (-5, -70), (14, -62), (-32, -34), (-14, -46), (4, -46), (22, -34), (-5, -30)))
    return (f'<g transform="translate({x:.2f} {y:.2f}) scale({k:.4f})"><path d="{body}" fill="{fill}" stroke="{line}" stroke-width="{s/k:.2f}" stroke-linejoin="round"/>'
            f'<path d="M-34 -9H34" stroke="{band}" stroke-width="7"/><path d="{net}" fill="{line}"/></g>')
def foot(x, y, ang, L=4.2, left=True, fill=INK):
    """one bare footprint, L mm long, walking in direction ang (degrees, 0 = up)"""
    k = L / 40; m = -1 if left else 1
    toes = ''.join(f'<ellipse cx="{m*a}" cy="{b}" rx="{r}" ry="{r*1.15}"/>' for a, b, r in ((-6.4, -21.5, 3.3), (-.6, -23.2, 2.3), (3.6, -22, 2), (7.1, -19.6, 1.8), (9.8, -16.2, 1.6)))
    sole = f'M{m*-8} -13C{m*-9} -19 {m*8} -20 {m*9} -11C{m*10} -4 {m*5} 0 {m*5} 6C{m*6} 13 {m*4} 18 0 18C{m*-5} 18 {m*-6} 12 {m*-5} 6C{m*-4} 0 {m*-7} -6 {m*-8} -13Z'
    return f'<g transform="translate({x:.2f} {y:.2f}) rotate({ang:.1f}) scale({k:.4f})" fill="{fill}"><path d="{sole}"/>{toes}</g>'
def road(pts, L=4.2, step=4.6, gap=1.5, fill=INK, skip=(0, 0)):
    """footprints along a polyline, smoothed; skip = mm left empty at each end"""
    P = [pts[0]]
    for i in range(1, len(pts)):
        (x0, y0), (x1, y1) = pts[i - 1], pts[i]; n = max(1, int(math.hypot(x1 - x0, y1 - y0)))
        P += [(x0 + (x1 - x0) * j / n, y0 + (y1 - y0) * j / n) for j in range(1, n + 1)]
    for _ in range(12): P = [P[0]] + [((a[0] + b[0] + c[0]) / 3, (a[1] + b[1] + c[1]) / 3) for a, b, c in zip(P, P[1:], P[2:])] + [P[-1]]
    D = [0]
    for a, b in zip(P, P[1:]): D.append(D[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    out, d, left = [], skip[0], True
    while d <= D[-1] - skip[1]:
        i = max(1, next((j for j, v in enumerate(D) if v >= d), len(D) - 1)); a, b = P[i - 1], P[i]
        t = (d - D[i - 1]) / max(1e-6, D[i] - D[i - 1]); x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        dx, dy = b[0] - a[0], b[1] - a[1]; q = math.hypot(dx, dy) or 1; s = -1 if left else 1
        out.append(foot(x - dy / q * gap * s, y + dx / q * gap * s, math.degrees(math.atan2(dx, -dy)), L, left, fill)); left = not left; d += step
    return ''.join(out)
def curl(x, y, r, line=CREAM, sw=.35, turn=1, ang=0):
    """a curl of water, as the painters drew it: a spiral that ends in a small ring"""
    p = []
    for i in range(0, 66):
        t = i / 65 * 3.6 * math.pi; rr = r * (1 - i / 65 * .84); p.append(f'{turn*rr*math.cos(t):.2f} {rr*math.sin(t):.2f}')
    return f'<path transform="translate({x:.2f} {y:.2f}) rotate({ang})" d="M{"L".join(p)}" fill="none" stroke="{line}" stroke-width="{sw}" stroke-linecap="round"/>'
def house(x, y, h, fill=CREAM, line=INK, door=RED):
    """a house in section: a flat roof on a beam, a doorway"""
    k = h / 60; s = max(.28, 2.4 * k) / k
    return (f'<g transform="translate({x:.2f} {y:.2f}) scale({k:.4f})" stroke="{line}" stroke-width="{s:.2f}" stroke-linejoin="miter"><path d="M-36 0V-42H36V0Z" fill="{fill}"/><path d="M-42 -42H42V-60H-42Z" fill="{fill}"/>'
            f'<path d="M-15 0V-29H15V0Z" fill="{door}"/><path d="M-22 -29H22" stroke-width="{2*s:.2f}"/></g>')
