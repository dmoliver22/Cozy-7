"""Page 5: the two islands, drawn. (The scan of Report 319, an incomplete copy of the skipper's journal, was taken off the page after the second fact check: a fuller copy, Report 317, has the island months and names the boys.)"""
import sys, os
from PIL import Image
out=sys.argv[1]
INK,RED,CREAM='#141211','#B5121B','#faf4e6'
W,H=296,172
it=[f'<rect width="{W}" height="{H}" fill="{INK}"/>']
def isle(cx,cy,w,s):
    a=f'<path d="M{cx-w/2} {cy} C{cx-w*.38} {cy-3.2*s} {cx-w*.2} {cy-4.6*s} {cx-w*.04} {cy-4.2*s} C{cx+w*.16} {cy-5.6*s} {cx+w*.36} {cy-2.4*s} {cx+w/2} {cy}Z" fill="{CREAM}"/>'
    for k,(dx,l) in enumerate([(0,1.12),(w*.05,.8),(-w*.06,.5)]): a+=f'<path d="M{cx+dx-w*l/2} {cy+3.2+3.1*k} q{w*l/8} -1.6 {w*l/4} 0 t{w*l/4} 0 t{w*l/4} 0 t{w*l/4} 0" fill="none" stroke="{CREAM}" stroke-width="{.8-.18*k:.2f}"/>'
    # one small figure, standing
    a+=f'<g transform="translate({cx+w*.03} {cy-4.6*s})"><circle cx="0" cy="-7.3" r="1.05" fill="{CREAM}"/><path d="M-.95 -6 L.95 -6 L1.2 -2.6 L.75 .8 L.15 .8 L0 -2 L-.15 .8 L-.75 .8 L-1.2 -2.6Z" fill="{CREAM}"/></g>'
    return a
it.append(isle(42,142,70,1.1)); it.append(isle(268,52,46,.85))
open(out+'/k05-sea.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">'+''.join(it)+'</svg>')
