"""Page 6: sheet 1 of the Huexotzinco Codex (1531, Library of Congress, no known restrictions) with numbered red callouts.
The scan is embedded untouched; only the numbered discs are drawn over it. Positions are measured on a quarter-size view
(1460 x 1152 px) of the 5840 x 4608 LoC JP2 and converted to millimetres. SRC is the JPEG made from that JP2, beside the SVG.
Run: python3 codex_callouts.py out.svg  (render with render.mjs at 312 x 246.2 mm)."""
import sys
from common import start, text, finish, RED

W, H, o = start('312x246.16')
o[1] = ''  # no white ground: the scan fills the frame
o[2] = ''  # and no frame line
SRC = 'codex_full.jpg'
QW = 1460  # quarter-view width in px
k = W / QW
o.append(f'<image href="{SRC}" x="0" y="0" width="{W}" height="{H}" preserveAspectRatio="none"/>')

# (number, x, y) in quarter-view px: the disc centres
CALLOUTS = [
    (1, 832, 326),    # the banner of the Virgin and Child
    (2, 705, 347),    # three gold discs
    (3, 1228, 92),    # nine flags of quetzal feathers
    (4, 742, 694),    # eight men
    (5, 500, 888),    # twelve women
    (6, 1382, 606),   # twenty-one gold discs
    (7, 76, 350),     # ten tufts of darts
    (8, 386, 134),    # four tufts of sandals
    (9, 100, 128),    # a jar on a tuft
]
R = 3.1  # disc radius, mm
for n, qx, qy in CALLOUTS:
    x, y = qx * k, qy * k
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{R + 0.55:.2f}" fill="#fff"/>')
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{R}" fill="{RED}"/>')
    text(o, x, y + 1.55, str(n), 4.4, 'middle', 'Oswald', 600, '#fff')

finish(o, sys.argv[1], 'codex_callouts')
