"""Page 5: the plan of Croke Park from the Report of the Labour Commission to Ireland (London, 1921), p. 41, turned so that the railway is at the top; the railway wall and the three hand-written notes on the shot in red.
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
for x_0, y_0, x_1, y_1 in ((388, 886, 462, 926), (512, 1024, 628, 1070), (994, 786, 1130, 814)):      # "Man shot here", "Boy shot out of tree", "killed here"
    f = w / 1400; r = o[int(y_0 * f):int(y_1 * f), int(x_0 * f):int(x_1 * f)]; r[..., :3] = (181, 18, 27)
o[..., 3] = (b * 255).astype('uint8'); o = Image.fromarray(o)
d = Image.new('RGBA', (w, h), (0, 0, 0, 0)); g = ImageDraw.Draw(d)
P = lambda x, y: (((1760 - y) * s - x0) * 2, (x * s - y0) * 2)
g.line([P(187, 985), P(187, 575)], fill=(181, 18, 27, 255), width=26)
o.alpha_composite(d); o.save(sys.argv[2], optimize=True); v = Image.new('RGB', o.size, 'white'); v.paste(o, (0, 0), o); v.resize((1400, int(1400 * h / w))).save('/tmp/claude-0/s/504754327388/scratchpad/ireland/ex/z.png')
