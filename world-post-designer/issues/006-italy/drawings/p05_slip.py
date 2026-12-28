"""Page 5: the heading of Sidereus Nuncius (Venice, 1610), leaf B1 recto, Smithsonian Libraries copy (not in copyright), with the
pasted slip that reads MEDICEA outlined in red. Archive.org's record of the copy: "a printed cancel slip, correcting 'Cosmica' to
'Medicea', pasted in the heading on leaf B1 recto". The crop is 2400 x 1216 px at 600 dpi; the slip sits at px 320-1156, 884-1008.
Run: python3 p05_slip.py out.svg SLIP_PNG"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from common import INK, RED, start, finish

W, H, o = start('48.67x24.66')
del o[1:]
s = W / 2400
o.append(f'<image href="file://{os.path.abspath(sys.argv[2])}" x="0" y="0" width="{W}" height="{1216 * s:.3f}" preserveAspectRatio="none"/>')
o.append(f'<rect x="{316 * s:.2f}" y="{878 * s:.2f}" width="{(1162 - 316) * s:.2f}" height="{(1014 - 878) * s:.2f}" fill="none" stroke="{RED}" stroke-width="0.35"/>')
finish(o, sys.argv[1], 'p05_slip')
