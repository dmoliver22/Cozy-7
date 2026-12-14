"""Resize sourced pictures for their frames (about 300 DPI at cover fit) and write images.json.
Usage: python3 -I prep.py manifest.json outdir imagesjson
manifest: [{name, src, w, h, fit?, crop?: [l,t,r,b] fractions, dpi?, q?, sub?}]"""
import json, sys, os
from PIL import Image, ImageOps
Image.MAX_IMAGE_PIXELS = None
man = json.load(open(sys.argv[1])); outdir = sys.argv[2]; os.makedirs(outdir, exist_ok=True)
imgs = json.load(open(sys.argv[3])) if os.path.exists(sys.argv[3]) else {}
for e in man:
    im = Image.open(e['src']); im = ImageOps.exif_transpose(im)
    if im.mode not in ('RGB',): im = im.convert('RGB')
    if e.get('crop'):
        l, t, r, b = e['crop']; W, H = im.size
        im = im.crop((int(l*W), int(t*H), int(r*W), int(b*H)))
    dpi = e.get('dpi', 300) * 1.03
    tw, th = e['w']/25.4*dpi, e['h']/25.4*dpi
    iw, ih = im.size
    scale = (min if e.get('fit') == 'contain' else max)(tw/iw, th/ih)
    if scale < 0.92:
        im = im.resize((round(iw*scale), round(ih*scale)), Image.LANCZOS)
    out = os.path.join(outdir, e['name'] + '.jpg')
    im.save(out, 'JPEG', quality=e.get('q', 85), optimize=True, progressive=True, subsampling=e.get('sub', 2))
    imgs[e['name']] = {'file': e['name'] + '.jpg', 'naturalW': im.size[0], 'naturalH': im.size[1], 'bytes': os.path.getsize(out)}
    print(e['name'], (iw, ih), '->', im.size, imgs[e['name']]['bytes']//1024, 'KB')
json.dump(imgs, open(sys.argv[3], 'w'), indent=1)
