"""Page 5: the skipper's journal, right-hand page (Nationaal Archief, The Hague, 1.04.02 inv. 11417 copy used in WA Museum Report 319, spread 13), and the two islands, drawn."""
import sys, os
from PIL import Image
out=sys.argv[1]
im=Image.open('/tmp/claude-0/s/504754327388/scratchpad/australia/dl-D/sjx-000.jpg').convert('RGB')
w=1262; h=2040; c=im.crop((1690,36,1690+w,36+h)); from PIL import ImageEnhance; c=ImageEnhance.Brightness(c).enhance(1.22); c.save(out+'/k05-journal.jpg',quality=93); print('journal',c.size)
INK,RED,CREAM='#141211','#B5121B','#faf4e6'
W,H=296,116
it=[f'<rect width="{W}" height="{H}" fill="{INK}"/>']
def isle(cx,cy,w,s):
    a=f'<path d="M{cx-w/2} {cy} C{cx-w*.38} {cy-3.2*s} {cx-w*.2} {cy-4.6*s} {cx-w*.04} {cy-4.2*s} C{cx+w*.16} {cy-5.6*s} {cx+w*.36} {cy-2.4*s} {cx+w/2} {cy}Z" fill="{CREAM}"/>'
    for k,(dx,l) in enumerate([(0,1.12),(w*.05,.8),(-w*.06,.5)]): a+=f'<path d="M{cx+dx-w*l/2} {cy+3.2+3.1*k} q{w*l/8} -1.6 {w*l/4} 0 t{w*l/4} 0 t{w*l/4} 0 t{w*l/4} 0" fill="none" stroke="{CREAM}" stroke-width="{.8-.18*k:.2f}"/>'
    # one small figure, standing
    a+=f'<g transform="translate({cx+w*.03} {cy-4.6*s})"><circle cx="0" cy="-7.3" r="1.05" fill="{CREAM}"/><path d="M-.95 -6 L.95 -6 L1.2 -2.6 L.75 .8 L.15 .8 L0 -2 L-.15 .8 L-.75 .8 L-1.2 -2.6Z" fill="{CREAM}"/></g>'
    return a
it.append(isle(38,86,66,1.05)); it.append(isle(266,36,46,.85))
open(out+'/k05-sea.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">'+''.join(it)+'</svg>')
open(out+'/k05-mark.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 34 8"><path d="M0 2.9 L26 2.9 L26 0 L34 4 L26 8 L26 5.1 L0 5.1Z" fill="{RED}"/></svg>')
