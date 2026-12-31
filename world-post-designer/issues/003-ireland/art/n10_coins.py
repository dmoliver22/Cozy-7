"""Five plain silver discs the size of a shilling (23.6 mm), engraved light, no king and no lettering.   python3 -P art/n10_coins.py images/n10-coins.svg"""
import sys, math
D, G, INK = 23.6, 4.6, '#141211'; W, H = 5 * D + 4 * G, D; o = []
for i in range(5):
    cx, cy, r = D / 2 + i * (D + G), D / 2, D / 2
    o.append(f'<circle cx="{cx:.2f}" cy="{cy}" r="{r}" fill="{INK}"/><circle cx="{cx:.2f}" cy="{cy}" r="{r - .75}" fill="#fff"/>')
    n = 96
    for k in range(n):      # the beaded rim
        a = 2 * math.pi * k / n; o.append(f'<circle cx="{cx + (r - 1.35) * math.cos(a):.2f}" cy="{cy + (r - 1.35) * math.sin(a):.2f}" r=".24" fill="{INK}"/>')
    R = r - 2.1; s = .66; y = -R + .3      # worn smooth: horizontal lines that swell towards the lower right, turned a little on each coin
    t = math.radians(-38 + i * 9); c, q = math.cos(t), math.sin(t)
    while y < R:
        w = math.sqrt(max(R * R - y * y, 0)); up, dn = [], []; m = 40
        for k in range(m + 1):
            x = -w + 2 * w * k / m; u = (y / R) * .55 + (x / R) * .12; v = .5 + u - .42 * math.exp(-((x + 2.2) ** 2 + (y + 3.0) ** 2) / 9); th = s * min(max(v * .72, .06), .62) / 2
            for lst, yy in ((up, y - th), (dn, y + th)): lst.append((cx + x * c - yy * q, cy + x * q + yy * c))
        p = up + dn[::-1]; o.append('<path fill="%s" d="M%sZ"/>' % (INK, 'L'.join(f'{a:.2f} {b:.2f}' for a, b in p))); y += s
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.2f} {H}" width="{W:.2f}mm" height="{H}mm">{"".join(o)}</svg>'); print(W, H)
