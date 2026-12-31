"""Page 5: the plan of Croke Park from the Report of the Labour Commission to Ireland (London, 1921), p. 41, turned so that the railway is at the top; the railway wall in red, and three red numbers beside the hand-written notes on where people were shot.
python3 -P art/n05_plan.py <l-002.png, the scan's line layer> images/n05-plan.png     Scan: archive.org. Published 1921, unsigned: public domain."""
import sys, numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import zoom, gaussian_filter, label
i = Image.open(sys.argv[1]).convert('L').rotate(-90, expand=True); s = 2.5
c = lambda x, y: (int((1760 - y) * s), int(x * s))
x0, y0 = c(60, 1392); x1, y1 = c(950, 345); a = (np.array(i.crop((x0, y0, x1, y1))) > 127).astype('float32')
lab, n = label(a > .5); q = np.bincount(lab.ravel()); a[(q[lab] < 14) & (lab > 0)] = 0
b = np.clip((gaussian_filter(zoom(a, 2, order=1), .8) - .5) * 4 + .5, 0, 1); h, w = b.shape; print(w, h, w / h)
o = np.zeros((h, w, 4), 'uint8'); o[..., :3] = (20, 18, 17); 
o[..., 3] = (b * 255).astype('uint8'); o = Image.fromarray(o)
d = Image.new('RGBA', (w, h), (0, 0, 0, 0)); g = ImageDraw.Draw(d)
P = lambda x, y: (((1760 - y) * s - x0) * 2, (x * s - y0) * 2)
g.line([P(187, 985), P(187, 575)], fill=(181, 18, 27, 255), width=26)
o.alpha_composite(d); g = ImageDraw.Draw(o); f = w / 1400; from PIL import ImageFont; F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(44 * f))
for n, (x, y) in enumerate(((352, 906), (484, 1014), (958, 800)), 1):      # each just left of the old mark: "Man shot here", "Boy shot out of tree", "Man killed here"
    r = 33 * f; g.ellipse([x * f - r - 5 * f, y * f - r - 5 * f, x * f + r + 5 * f, y * f + r + 5 * f], fill=(255, 255, 255, 255)); g.ellipse([x * f - r, y * f - r, x * f + r, y * f + r], fill=(181, 18, 27, 255)); g.text((x * f, y * f), str(n), font=F, fill='white', anchor='mm')
o.save(sys.argv[2], optimize=True); v = Image.new('RGB', o.size, 'white'); v.paste(o, (0, 0), o); v.resize((1400, int(1400 * h / w))).save('/tmp/claude-0/s/504754327388/scratchpad/ireland/ex/z.png')
