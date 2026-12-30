"""Issue 008 · page 6: two magnifying glasses over the Gwalior inscription of the year 933 (Epigraphia Indica I, 1892, plate facing
p. 160; leaf 0173 of archive.org in.ernet.dli.2015.121005; public domain). The lenses enlarge the plate itself, inverted so the letters
print dark, with the zero rings coloured red. Positions measured on the leaf (ledger D, story 1 §2): "270" in line 4 (2 at x 1556–1582,
7 at 1587–1613, 0 at 1613–1628, y 593–611); "50" in line 20 (5 at x 521–556, 0 at 562–579, y 1908–1926).
Usage: p06_glass.py out.svg LEAF  (SIZE=WxH in mm)."""
import sys, os, io, base64
from PIL import Image, ImageFilter, ImageOps
from common import *

W, H, o = start('206.67x112')
o[2] = ''
leaf = Image.open(sys.argv[2]).convert('L')
INKRGB, REDRGB, CRUMBRGB, PALERGB = (0x1d, 0x1b, 0x18), (0xB5, 0x12, 0x1B), (0xfa, 0xf7, 0xef), (0xd3, 0xcb, 0xbb)


def lens_png(cx_s, cy_s, rs, zero_box, num_box, k=9):
    """Crop a square round (cx_s, cy_s), enlarge it k times, smooth and threshold it, invert, colour the zero ring red."""
    box = (cx_s - rs, cy_s - rs, cx_s + rs, cy_s + rs)
    im = leaf.crop(box).resize((2 * rs * k, 2 * rs * k), Image.LANCZOS).filter(ImageFilter.GaussianBlur(k * 0.75))
    bw = im.point(lambda v: 255 if v > 132 else 0)                  # white = cut letters
    bw = bw.filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.GaussianBlur(1.5)).point(lambda v: 255 if v > 127 else 0)  # smooth edges, drop specks
    rgb = Image.new('RGB', bw.size, CRUMBRGB)
    rgb.paste(Image.new('RGB', bw.size, PALERGB), mask=bw)           # the rest of the text, faded
    def sc(bx): return [(v - o_) * k for v, o_ in zip(bx, (box[0], box[1], box[0], box[1]))]
    # whole shapes, not boxes: a connected shape is part of the number if its centre lies in the number's box
    small = bw.resize((bw.size[0] // 3, bw.size[1] // 3), Image.NEAREST)
    sw, sh = small.size; px = small.load(); lab = [[0] * sw for _ in range(sh)]; comps = []
    for y0 in range(sh):
        for x0 in range(sw):
            if px[x0, y0] and not lab[y0][x0]:
                n = len(comps) + 1; st = [(x0, y0)]; lab[y0][x0] = n; pts = []
                while st:
                    x, y = st.pop(); pts.append((x, y))
                    for xx, yy in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                        if 0 <= xx < sw and 0 <= yy < sh and px[xx, yy] and not lab[yy][xx]:
                            lab[yy][xx] = n; st.append((xx, yy))
                comps.append(pts)
    def mask_for(bx):
        x0, y0, x1, y1 = [v / 3 for v in sc(bx)]
        m = Image.new('L', small.size, 0); mp = m.load()
        for pts in comps:
            cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
            if x0 <= cx <= x1 and y0 <= cy <= y1 and len(pts) > 20:
                for x, y in pts: mp[x, y] = 255
        return Image.composite(bw, Image.new('L', bw.size, 0), m.resize(bw.size, Image.NEAREST))
    rgb.paste(Image.new('RGB', bw.size, INKRGB), mask=mask_for(num_box))   # the number itself, dark
    rgb.paste(Image.new('RGB', bw.size, REDRGB), mask=mask_for(zero_box))  # its zero, red
    buf = io.BytesIO(); rgb.save(buf, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()


def lens(cx, cy, r, href, hx, hy, idn):
    o.append(f'<clipPath id="{idn}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>')
    # the handle first, so the rim sits over its end
    o.append(f'<line x1="{cx + r * 0.62:.2f}" y1="{cy + r * 0.62:.2f}" x2="{hx}" y2="{hy}" stroke="{INK}" stroke-width="{r * 0.16:.2f}" stroke-linecap="round"/>')
    o.append(f'<line x1="{cx + r * 0.70:.2f}" y1="{cy + r * 0.70:.2f}" x2="{cx + r * 0.84:.2f}" y2="{cy + r * 0.84:.2f}" stroke="{SOFT}" stroke-width="{r * 0.20:.2f}"/>')
    o.append(f'<image href="{href}" x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" clip-path="url(#{idn})" preserveAspectRatio="none"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="{r * 0.075:.2f}"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r * 0.955:.2f}" fill="none" stroke="{PALE}" stroke-width="0.3"/>')


# lens 1: "270", line 4
R1, rs1 = 45.0, 64
c1 = (50.0, 50.0)
lens(c1[0], c1[1], R1, lens_png(1592, 608, rs1, (1611, 590, 1631, 614), (1555, 582, 1631, 634)), c1[0] + R1 * 1.05, c1[1] + R1 * 1.05, 'l1')
s1 = R1 / rs1
def at1(x, y): return c1[0] + (x - 1592) * s1, c1[1] + (y - 608) * s1
# lens 2: "50", line 20
R2, rs2 = 30.0, 44
c2 = (146.0, 40.0)
lens(c2[0], c2[1], R2, lens_png(548, 1921, rs2, (560, 1905, 582, 1929), (516, 1890, 584, 1944)), c2[0] + R2 * 1.05, c2[1] + R2 * 1.05, 'l2')
s2 = R2 / rs2
def at2(x, y): return c2[0] + (x - 548) * s2, c2[1] + (y - 1921) * s2

# digit tags under the glyphs, in white boxes inside the lens
def tag(x, y, t, col):
    o.append(f'<rect x="{x - 2.6:.2f}" y="{y - 3.9:.2f}" width="5.2" height="5.2" rx="0.6" fill="#fff" stroke="{col}" stroke-width="0.3"/>')
    text(o, x, y, t, 3.8, 'middle', fam='Oswald', weight=700, fill=col)
for xs, t, col in ((1569, '2', INK), (1600, '7', INK), (1620.5, '0', RED)):
    x, y = at1(xs, 645)
    tag(x, y, t, col)
for xs, t, col in ((536.5, '5', INK), (565.5, '0', RED)):
    x, y = at2(xs, 1954)
    tag(x, y, t, col)

# labels
def label(x, y, lines, anchor='start'):
    text(o, x, y, lines[0], 3.4, anchor, fam='Oswald', weight=700, fill=RED, ls=0.3)
    for i, ln in enumerate(lines[1:]):
        text(o, x, y + 4.2 + i * 3.6, ln, 3.0, anchor, italic=True, fill=INK)
label(103.5, 91.4, ['LINE 4 · THE GARDEN', '“two hundred and seventy royal hastas”,', 'then again in figures: hasta 270'])
label(181.0, 16.0, ['LINE 20', '“fifty garlands”,', 'then in figures:', 'mālā 50'])
# the arrow to the zero of 270
zx, zy = at1(1620.5, 602)
o.append(f'<path d="M101.5,77.0 Q86,74 {zx + 3.6:.2f},{zy + 2.4:.2f}" fill="none" stroke="{RED}" stroke-width="0.5"/>')
o.append(f'<circle cx="{zx + 3.6:.2f}" cy="{zy + 2.4:.2f}" r="0.7" fill="{RED}"/>')
text(o, 103.5, 78.4, 'THE ZERO: A SMALL RING, SET HIGH', 3.4, 'start', fam='Oswald', weight=700, fill=RED, ls=0.3)
text(o, 103.5, 82.6, 'beside the 7, not on the line. Dark: the number; pale: the words around it.', 3.0, 'start', italic=True, fill=INK)
text(o, W - 0.5, H - 1.2, 'Enlarged from the 1892 plate, printed in reverse so the letters show dark. Drawing: The World Post', 2.5, 'end', fill=SOFT)
finish(o, sys.argv[1], 'p06_glass')
