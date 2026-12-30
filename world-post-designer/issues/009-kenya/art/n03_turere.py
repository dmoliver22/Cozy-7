"""Page 3. Richard Turere, from a photograph (Lion Lights, CC BY 4.0, WIPO Magazine 2023, 845 x 475 px), printed in dots, its own light and dark kept, the sky left out. python3 -I n03_turere.py photo.jpg out.svg"""
import sys, math
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, zoom, label, map_coordinates
im = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float) / 255
X0, X1, Y0, Y1 = 272, 580, 0, 262; im = im[Y0:Y1, X0:X1]; h, w = im.shape[:2]
W = 108.0; H = W * h / w; k = w / W
lum = im @ [.30, .59, .11]; sat = im.max(2) - im.min(2)
sky = (im[..., 2] > .60) & (im[..., 2] >= im[..., 0] - .02) & (sat < .34) & (lum > .56)               # pale blue, joined to the top edge
lab, n = label(sky); keep = set(lab[0]) | set(lab[:, 0]) | set(lab[:, -1]); keep.discard(0); mask = np.isin(lab, list(keep)); fig = 1 - gf(mask.astype(float), .9)
lum = lum ** 2.2                                                                                      # to linear light, so that the dots cover the right share
lo, hi = np.percentile(lum[fig > .6], [1, 99.3]); t = np.clip((lum - lo) / (hi - lo), 0, 1) ** .74
t = np.clip(t + .9 * (t - gf(t, 3.2)), 0, 1)
pitch, ang = .60, math.radians(45); o = []; ca, sa = math.cos(ang), math.sin(ang); N = int((W + H) / pitch) + 2
# cream dots carry the light; the figure itself is a black shape on the red
for i in range(-N, N):
    for j in range(-N, N):
        x, y = (i * ca - j * sa) * pitch + W / 2, (i * sa + j * ca) * pitch + H / 2
        if not (0 < x < W and 0 < y < H): continue
        px, py = min(w - 1, int(x * k)), min(h - 1, int(y * k))
        f = fig[py, px]; v = map_coordinates(t, [[y * k - .5], [x * k - .5]], order=1, mode='nearest')[0]
        if f < .5: continue
        r = pitch * .60 * math.sqrt(max(0, v))
        if r > .05: o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}"/>')
# the outline of the figure, row by row
runs = []
for r in range(0, h):
    on = np.flatnonzero(fig[r] > .5)
    if len(on) == 0: continue
    cut = np.flatnonzero(np.diff(on) > 1); s = 0
    for c in list(cut) + [len(on) - 1]:
        a, b = on[s], on[c]; s = c + 1
        if b - a > 1: runs.append(f'M{a/k:.2f},{r/k:.2f}h{(b-a+1)/k:.2f}v{1.06/k:.3f}h-{(b-a+1)/k:.2f}z')
open(sys.argv[2], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H:.2f}mm" viewBox="0 0 {W:g} {H:.2f}"><rect width="{W}" height="{H:.2f}" fill="#B5121B"/><path d="{"".join(runs)}" fill="#141211"/><g fill="#faf4e6">{"".join(o)}</g></svg>')
print(f'{W} x {H:.2f} mm, {len(o)} dots')
