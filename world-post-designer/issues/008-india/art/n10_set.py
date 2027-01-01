"""Page 10: NASA's night photograph iss074e0044675 cut to the page, and the village's television set, 290 x 200 mm. Usage: python3 -P art/n10_set.py <out folder> <NASA jpg>"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flat import *
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
im = Image.open(sys.argv[2]).convert('RGB'); w = round(im.height * 312 / 447); x0 = 2290
im.crop((x0, 0, x0 + w, im.height)).resize((2948, 4224), Image.LANCZOS).save(sys.argv[1] + '/n10-night.jpg', quality=90, subsampling=0, dpi=(240, 240))
R = lambda x, y, w, h, f, r=0, ex='': f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" rx="{r}" {ex}/>'
o = [shape([(40, 186), (50, 186), (42, 200), (35, 200)], mix(.55)), shape([(240, 186), (250, 186), (255, 200), (248, 200)], mix(.55))]
o += [R(.6, .6, 288.8, 187, mix(.10), 9, f'stroke="{mix(.72)}" stroke-width="1.2"'), R(5, 5, 240, 178, mix(.0), 15, f'stroke="{mix(.5)}" stroke-width=".6"')]
# the tube: a little wider in the middle than at its corners
o.append(f'<path d="M22 9.5Q125 6.5 228 9.5Q240 10 240.6 21Q242.4 94 240.6 167Q240 178 228 178.5Q125 181.5 22 178.5Q10 178 9.4 167Q7.6 94 9.4 21Q10 10 22 9.5Z" fill="{mix(1)}"/>')
for i in range(15): o.append(R(253, 96 + i * 5.2, 28, 2, mix(.62), 1))
for y in (28, 62):
    o += [circ(267, y, 12.5, mix(.0), mix(.6), .7), circ(267, y, 8.6, RED)] + [line([(267 + 10.4 * math.cos(a), y + 10.4 * math.sin(a)), (267 + 12 * math.cos(a), y + 12 * math.sin(a))], .5, mix(.8)) for a in [math.radians(t) for t in range(135, 406, 30)]]
    o.append(line([(267, y), (267 + 7.4 * math.cos(math.radians(225 if y < 40 else 300)), y + 7.4 * math.sin(math.radians(225 if y < 40 else 300)))], 1.3, mix(1)))
o.append(circ(267, 84, 1.7, mix(1)))
save('n10-set', 290, 200, o)
