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
# the jailer, as things only: a hat, a coat, a ring of keys, in his sleeve the red bundle, and under the hat a face as plain as the baby's: the boy sleeps, he has not slept for three nights.
it.append(f'''<g>
<path d="M3.2 160 L13.4 160 L13.6 191 L3 191Z M29.8 156 L41.2 156 L41 174 L29.8 174Z" fill="{INK}"/>
<path d="M30 62 C23 63 18.6 67 16.6 75 C13 92 12.6 112 8.6 132 C6.4 145 2.6 156 .6 166 C12 171.6 32 171 46.6 164.4 C46.4 148 47.4 136 47.4 122 C47.4 104 48.6 86 46 74 C44.6 67.4 42 63.6 38 62Z" fill="{INK}"/>
<path d="M29 63.6 C33 58.4 38.6 58 41.4 62 C43.6 66.4 41 73 41.6 80 C37.4 76.4 33 70 29 63.6Z" fill="#fff" stroke="{INK}" stroke-width=".8"/>
<path d="M46.9 128 C40 130.6 32 131.4 24 131" fill="none" stroke="{CREAM}" stroke-width=".7"/>
<path d="M30.5 52 L41.5 52 L41.8 64 L29.6 65Z" fill="{CREAM}" stroke="{INK}" stroke-width=".8"/><ellipse cx="37" cy="43" rx="10.6" ry="13.4" transform="rotate(-7 37 43)" fill="{CREAM}" stroke="{INK}" stroke-width=".9"/><g transform="rotate(-7 37 43)"><circle cx="36.2" cy="43.6" r="1.05" fill="{INK}"/><circle cx="43.4" cy="43.6" r="1.05" fill="{INK}"/><path d="M34.2 46.6 C35.4 47.5 37 47.5 38.2 46.6 M41.6 46.6 C42.6 47.5 44.2 47.5 45.2 46.6 M37.6 51.2 C39 50.5 41 50.5 42.4 51.2" fill="none" stroke="{INK}" stroke-width=".7" stroke-linecap="round"/></g>
<g transform="translate(1 -4.5)"><path d="M13.6 28.6 C20 30 24 29 27.6 25.6 C31 22.4 41 22.4 44.4 25.8 C48 29.4 53 30 60 27.6 C58.6 35 53 41.4 46 43.2 C39 44.6 32 44.6 26.4 43.2 C19.6 41.2 14.8 35.6 13.6 28.6Z" fill="{INK}"/><path d="M16 31 C19 36.6 23 39.6 28 40.6 C34 41.8 40 41.6 45.6 40.4 C51 39 55 35.4 57.8 30.4" fill="none" stroke="{CREAM}" stroke-width=".9"/></g>
<g transform="translate(57.5 92.6) rotate(-9)"><path d="M-25 1 C-26 -9 -18 -13.6 -9 -13 C3 -12.4 15 -10 23.6 -5.6 C29 -2.6 29.4 3.6 24 6.8 C13 12 -2 14.6 -12 13.6 C-20 12.8 -24.6 9 -25 1Z" fill="{RED}" stroke="#fff" stroke-width="1"/><circle cx="-6.40" cy="-3.00" r="2.1" fill="#fff"/><circle cx="-6.98" cy="0.14" r="2.1" fill="#fff"/><circle cx="-8.63" cy="2.80" r="2.1" fill="#fff"/><circle cx="-11.09" cy="4.58" r="2.1" fill="#fff"/><circle cx="-14.00" cy="5.20" r="2.1" fill="#fff"/><circle cx="-16.91" cy="4.58" r="2.1" fill="#fff"/><circle cx="-19.37" cy="2.80" r="2.1" fill="#fff"/><circle cx="-21.02" cy="0.14" r="2.1" fill="#fff"/><circle cx="-21.60" cy="-3.00" r="2.1" fill="#fff"/><circle cx="-21.02" cy="-6.14" r="2.1" fill="#fff"/><circle cx="-19.37" cy="-8.80" r="2.1" fill="#fff"/><circle cx="-16.91" cy="-10.58" r="2.1" fill="#fff"/><circle cx="-14.00" cy="-11.20" r="2.1" fill="#fff"/><circle cx="-11.09" cy="-10.58" r="2.1" fill="#fff"/><circle cx="-8.63" cy="-8.80" r="2.1" fill="#fff"/><circle cx="-6.98" cy="-6.14" r="2.1" fill="#fff"/><ellipse cx="-14" cy="-3" rx="6.2" ry="6.8" fill="{CREAM}" stroke="{INK}" stroke-width=".55"/><path d="M-17.8 -2.6 C-17 -1.4 -15.8 -1.4 -15 -2.6 M-12.6 -2.6 C-11.8 -1.4 -10.6 -1.4 -9.8 -2.6 M-15.2 1.3 C-14.4 2 -13.2 2 -12.4 1.3" fill="none" stroke="{INK}" stroke-width=".7" stroke-linecap="round"/><path d="M-3.6 -12.6 C.6 -5 .2 5 -4.6 13.4 M8 -11 C12 -4 11.4 4.6 7.4 12" fill="none" stroke="{CREAM}" stroke-width=".9"/></g>
<path d="M22.6 74 C16.4 86 16 101 20.4 111 C24 117 31 118 38 116.6 L66.4 107.4 L63 97.2 L36.4 104 C32.6 104.4 31.4 101 31.6 96 C31.8 88 33 82 31 76 C29 71.6 25 71 22.6 74Z" fill="{INK}" stroke="#fff" stroke-width="1"/>
<path d="M61.6 96.2 L71 93.2 L75 105.8 L65.6 109Z" fill="{CREAM}" stroke="{INK}" stroke-width=".8"/>
<g fill="none" stroke="{CREAM}" stroke-width="1"><circle cx="31" cy="137" r="5"/><path d="M28 141 L23.6 155 M22.4 151.6 L25 152.4 M21.8 154.2 L24.2 155 M31.4 142 L32 157 M32 153.4 L34.8 153.2 M32 156.6 L34.6 156.4 M34.4 140.6 L39.6 152.6 M38 149.4 L40.4 148.4 M39.4 152.2 L41.8 151.2"/></g>
</g>''')
open(sys.argv[1]+'/k04-stairs.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">'+''.join(it)+'</svg>')
