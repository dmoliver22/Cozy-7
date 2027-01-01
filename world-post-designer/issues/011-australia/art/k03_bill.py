"""Page 3. Three pictures and one drawing for the bill.
k03-blue: Charles Rodius, Billy Blue, 'The Old Commodore', pen lithograph, 1834 (National Library of Australia, nla.obj-135297910): black lines kept, paper turned to the page's cream.
k03-matters: Muriel Matters in prison dress, Swiss Studios postcard (State Library Victoria, handle 10381/290969), cropped above the lettering; halftone dots softened.
k03-guns: six Stiger vortex guns at Harvey and Son's, Brisbane, 1902 (State Library of Queensland, neg. 85049), whole.
k03-dummy: drawn from the Perth Gazette, 15 March 1867: a hammer stood up, umbrella wire for shoulders, cap, jacket, a heap of broken stone."""
import sys, random
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
Image.MAX_IMAGE_PIXELS=None
O=sys.argv[1]+'/'; D='/tmp/claude-0/s/504754327388/scratchpad/australia/'
INK=np.array([20,18,17.]); CREAM=np.array([250,244,230.])
def tone(g,lo,hi): return np.clip((g-lo)/(hi-lo),0,1)
a=np.asarray(Image.open(D+'dl-G/nla-blue.jpg').convert('L'),float)
k=4261/900; x0,x1=int(176*k),int(560*k); h=round((x1-x0)*138/108); y0=int(133*k); a=a[y0:y0+h,x0:x1]
t=tone(a,85,178)[...,None]; Image.fromarray((INK*(1-t)+CREAM*t).astype('uint8')).save(O+'k03-blue.jpg',quality=92); print('blue',t.shape)
b=np.asarray(Image.open(D+'dl-F/matters-slv.jpg').convert('L'),float)[22:22+round(560*54/86),40:600]
b=ndi.zoom(ndi.gaussian_filter(b,.9),2,order=3); t=(tone(b,38,222)**.9)[...,None]; Image.fromarray((INK*(1-t)+CREAM*t).clip(0,255).astype('uint8')).save(O+'k03-matters.jpg',quality=92); print('matters',t.shape)
g=np.asarray(Image.open(D+'dl-G/slq-battery-of-s.jpg').convert('L'),float); t=tone(g,22,236)[...,None]
Image.fromarray((INK*(1-t)+CREAM*t).astype('uint8')).save(O+'k03-guns.jpg',quality=93)
# the dummy, 86 x 52 mm, in tenths of a millimetre
random.seed(7); I='#141211'; C='#faf4e6'; R='#B5121B'; M='#8f8a80'
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 520">']
s.append(f'<path d="M432 96 L448 96 L448 420 L432 420Z" fill="{C}" stroke="{I}" stroke-width="5"/>')              # the handle
s.append(f'<path d="M384 74 h112 q14 0 14 14 v22 q0 14 -14 14 h-112 q-14 0 -14 -14 v-22 q0 -14 14 -14Z" fill="{I}"/>')   # the hammer's head
s.append(f'<path d="M382 84 C340 70 352 30 396 20 C430 4 486 6 506 26 C546 34 540 74 498 84Z" fill="{R}"/><path d="M380 76 h120 q10 0 10 9 q0 9 -10 9 h-120 q-10 0 -10 -9 q0 -9 10 -9Z" fill="{R}" stroke="{C}" stroke-width="4"/>')    # the cap: soft, with a band
s.append(f'<path d="M440 152 C360 150 300 176 262 232 C236 274 226 330 222 400" fill="none" stroke="{I}" stroke-width="6"/><path d="M440 152 C520 150 580 176 618 232 C644 274 654 330 658 400" fill="none" stroke="{I}" stroke-width="6"/>')  # umbrella wire
s.append(f'<path d="M412 178 C366 184 328 206 300 246 C282 274 274 330 270 420 L420 420 Z" fill="{I}"/><path d="M468 178 C514 184 552 206 580 246 C598 274 606 330 610 420 L460 420 Z" fill="{I}"/>')  # the jacket, open
s.append(f'<path d="M412 178 L432 196 L432 300 L398 232Z M468 178 L448 196 L448 300 L482 232Z" fill="{C}" stroke="{I}" stroke-width="4"/>')
for y in (300,345,390): s.append(f'<circle cx="402" cy="{y}" r="6" fill="{C}"/>')
def stone(x,y,r,f):
    n=random.choice((5,6,7)); import math
    p=[(x+r*random.uniform(.78,1.12)*math.cos(6.283*i/n+.4),y+r*.74*random.uniform(.8,1.1)*math.sin(6.283*i/n+.4)) for i in range(n)]
    return '<path d="M'+' L'.join(f'{a:.0f} {b:.0f}' for a,b in p)+f'Z" fill="{f}" stroke="{I}" stroke-width="5" stroke-linejoin="round"/>'
rows=[(372,300,560,9),(408,210,660,14),(446,110,760,18),(486,30,840,22)]
for y,a_,b_,n in rows:
    for i in range(n): s.append(stone(a_+(b_-a_)*i/(n-1)+random.uniform(-8,8),y+random.uniform(-8,8),random.uniform(26,36),random.choice((C,C,M,C))))
s.append('</svg>'); open(O+'k03-dummy.svg','w').write(''.join(s))
