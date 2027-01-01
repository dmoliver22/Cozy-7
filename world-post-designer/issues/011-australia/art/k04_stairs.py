"""Page 4: the staircase in Lord Sydney's office. Nobody is drawn: two pairs of shoes, one going up, one coming down. The staircase is the paper's own; no source describes it."""
import sys
INK,RED,CREAM='#141211','#B5121B','#faf4e6'
W,H=312,222; run=80/3; rise=17
def x(i): return i*run
def y(i): return 207-rise*i     # tread of step i; i=0 lowest
it=[]
# the mass of the stair: zigzag on top, four wide steps below, one over each column
top=[(0,H)]
for i in range(12): top+=[(x(i),y(i)),(min(W,x(i+1)),y(i))]
low=[]
for k in range(3,-1,-1):
    b=y(3*k)+13; r=W if k==3 else 80*(k+1)-4; low+=([(80*(k+1),y(3*k+2)+3)] if k<3 else [])+([(r,y(3*k+2)+3)] if k<3 else [])+[(r,b),(80*k,b)]
pts=top[1:]+low
it.append('<path d="M'+' L'.join(f'{a:.2f} {b:.2f}' for a,b in pts)+'Z" fill="%s"/>'%INK)
# the carpet
t=3.4; c=[]
for i in range(12):
    c.append(f'<rect x="{x(i):.2f}" y="{y(i)-.1:.2f}" width="{min(W,x(i+1))-x(i):.2f}" height="{t}" fill="{RED}"/>')
    if i: c.append(f'<rect x="{x(i)-.05:.2f}" y="{y(i):.2f}" width="{t}" height="{rise+.1}" fill="{RED}"/>')
it+=c
def boot(px,py,s=1,flip=1):   # a heavy working shoe of the time, laced with a strap; toe to the right when flip=1
    return f'<g transform="translate({px} {py}) scale({s*flip} {s})"><path d="M-9 0 L-9 -3 C-9 -8 -8.6 -12 -8.8 -17 L1.2 -17 C1 -13 2 -9.4 5 -7.8 C9 -6 13.2 -5.6 13.6 -2.4 L13.6 0Z" fill="{INK}"/><rect x="-9.6" y="-1.3" width="23.8" height="2" rx=".6" fill="{INK}"/><path d="M-8.8 -11.6 L1.6 -11.6 M-8.9 -8.2 L3.9 -8.2" stroke="{CREAM}" stroke-width=".7"/></g>'
def court(px,py,s=1,flip=1):  # a gentleman's shoe with a buckle and a red heel, and a white stocking
    return f'<g transform="translate({px} {py}) scale({s*flip} {s})"><path d="M-7.4 -9 C-7.8 -15 -7.4 -21 -7 -27 L1.4 -27 C1 -20 1.2 -14 2.6 -9Z" fill="#fff" stroke="{INK}" stroke-width=".7"/><path d="M-8 -3.6 L-8 -10.5 L-1.6 -9.4 L0 -12.6 L3.4 -11.6 C4.6 -7.6 11.6 -6.6 14 -3.4 C14.8 -2.2 14.4 0 12.6 0 L2 0 C-1 -1.6 -4 -3.2 -8 -3.6Z" fill="{INK}"/><path d="M-8.3 -3.8 L-3.4 -2.6 L-4 0 L-8 0Z" fill="{RED}"/><rect x="-.4" y="-10.2" width="5.4" height="5" rx=".8" transform="rotate(24 2 -8)" fill="none" stroke="{CREAM}" stroke-width="1"/></g>'
it.append(boot(x(0)+12,y(0)-.6,1.0)); it.append(boot(x(1)+12.5,y(1)-.6,1.0))
it.append(court(x(11)-14+0,y(10)-.6,1.0,-1)); it.append(court(x(10)-13,y(9)-.6,1.0,-1))
open(sys.argv[1]+'/k04-stairs.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">'+''.join(it)+'</svg>')
