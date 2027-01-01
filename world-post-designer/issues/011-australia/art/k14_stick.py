"""Page 14. Louisa Anne Meredith's sticker-up (My Home in Tasmania, 1852, pp. 54-55), to scale: the stick four feet long (1,219 mm) drawn 428 mm, so 0.351 of life.
Cutlets two to three inches broad over about a foot of the stick; bacon on the end; the fire beside it, with the stick to leeward. 92 x 434 mm, in tenths."""
import sys, math, random
random.seed(3)
I='#141211'; C='#faf4e6'; R='#B5121B'; D='#7d0c13'; K='#d98a86'
X=640
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 4340">']
def P(d,f,st='',w=0): s.append(f'<path d="{d}" fill="{f}"'+(f' stroke="{st}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if st else '')+'/>')
# the stick: sharpened at both ends, a little crooked
P(f'M{X} 20 L{X+15} 190 C{X+20} 900 {X+12} 1700 {X+21} 2500 C{X+27} 3100 {X+22} 3700 {X+27} 4180 L{X+4} 4300 L{X-24} 4180 C{X-20} 3600 {X-25} 3000 {X-20} 2400 C{X-15} 1600 {X-20} 800 {X-15} 190Z',C)
for y,l in ((1900,120),(2450,170),(3050,140),(3600,160)): P(f'M{X-4} {y} C{X+3} {y+40} {X-6} {y+80} {X+2} {y+l}','none',I,5)
P(f'M{X+17} 2120 l58 -46 l16 18 l-70 62Z',C)                                             # the stub of a branch
# the bacon, folded over the end
def strip(pts,w):                                                                    # a rasher: wavy edges, one broad and one thin streak of lean
    n=len(pts); L=[];Rr=[];A=[];B=[]
    for k,(x,y) in enumerate(pts):
        x2,y2=pts[min(k+1,n-1)]; x1,y1=pts[max(k-1,0)]; dx,dy=x2-x1,y2-y1; q=math.hypot(dx,dy); nx,ny=-dy/q,dx/q
        a=w*(1+.13*math.sin(k*.62)); b=w*(1+.13*math.sin(k*.62+1.9))
        L.append((x+nx*a,y+ny*a)); Rr.append((x-nx*b,y-ny*b)); m=w*.34+8*math.sin(k*.5); A.append((x+nx*m,y+ny*m)); m=-w*.42+7*math.sin(k*.5+1); B.append((x+nx*m,y+ny*m))
    line=lambda q:'M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b in q)
    P(line(L+Rr[::-1])+'Z',C,I,7); P(line(A),'none',R,30); P(line(B),'none',R,13)
r0=92; pts=[(X-r0-10*math.sin(d/60),190+d) for d in range(330,0,-14)]+[(X-r0*math.cos(a/12*math.pi),190-r0*math.sin(a/12*math.pi)) for a in range(13)]+[(X+r0+12*math.sin(d/52),190+d) for d in range(14,262,14)]
strip(pts,54)
s.append(f'<ellipse cx="{X}" cy="106" rx="25" ry="11" fill="{I}"/>'); P(f'M{X} 4 L{X+13} 104 Q{X} 114 {X-13} 104Z',C)          # the point comes out through a hole in the rasher
# the cutlets
for i,(y,w,h) in enumerate(((590,112,150),(790,128,158),(1000,106,150),(1205,124,160),(1415,114,150))):
    a=random.uniform(-7,7)
    s.append(f'<g transform="rotate({a:.1f} {X} {y+h/2})">')
    f=1 if i%2 else -1
    d=f'M{X-f*w} {y+h*.45} C{X-f*w*1.02} {y+h*.02} {X-f*w*.3} {y-h*.05} {X+f*w*.25} {y+h*.03} C{X+f*w*.9} {y+h*.08} {X+f*w*1.15} {y+h*.5} {X+f*w*.8} {y+h*.82} C{X+f*w*.45} {y+h*1.1} {X-f*w*.2} {y+h*.84} {X-f*w*.5} {y+h*.93} C{X-f*w*.9} {y+h*1.0} {X-f*w} {y+h*.8} {X-f*w} {y+h*.45}Z'
    P(d,I)
    P(f'M{X+f*w*.3} {y+h*.05} C{X+f*w*.92} {y+h*.1} {X+f*w*1.13} {y+h*.5} {X+f*w*.78} {y+h*.82}','none',C,15)          # the rim of fat
    for dx in (-.6,-.28,.1,.42): P(f'M{X+w*dx-10} {y+h*.28} L{X+w*dx+10} {y+h*.72}','none',D,8)
    s.append('</g>')
# the tears
def tear(x,y,r): P(f'M{x} {y-r*2.1} C{x+r*.35} {y-r*1.1} {x+r} {y-r*.5} {x+r} {y+r*.15} C{x+r} {y+r*.9} {x+r*.5} {y+r*1.2} {x} {y+r*1.2} C{x-r*.5} {y+r*1.2} {x-r} {y+r*.9} {x-r} {y+r*.15} C{x-r} {y-r*.5} {x-r*.35} {y-r*1.1} {x} {y-r*2.1}Z',C)
for x,y,r in ((X+112,520,17),(X-162,790,14),(X+165,760,17),(X+150,1040,14),(X-150,1100,17),(X-162,1370,13),(X+160,1330,15),(X-70,1680,17),(X+62,1760,14),(X-58,1900,13)): tear(x,y,r)
# the fire
P('M20 4125 H520 V4200 H20Z',I)
def flame(x,b,w,h,f,l=0): P(f'M{x-w} {b} C{x-w*1.25} {b-h*.34} {x-w*.35+l*.4} {b-h*.42} {x-w*.3+l*.6} {b-h*.66} C{x-w*.2+l*.8} {b-h*.8} {x+l} {b-h*.9} {x+l*1.1} {b-h} C{x+w*.5+l*.7} {b-h*.78} {x+w*.75+l*.5} {b-h*.56} {x+w*.55+l*.3} {b-h*.42} C{x+w*1.3} {b-h*.34} {x+w*1.2} {b-h*.12} {x+w} {b}Z',f)
for x,w,h,l in ((120,105,560,26),(255,130,900,50),(395,110,640,46)): flame(x,4130,w,h,I,l)
for x,w,h,l in ((130,70,360,18),(262,88,610,34),(388,72,410,30)): flame(x,4130,w,h,C,l)
for x,w,h,l in ((136,36,190,8),(266,46,330,16),(386,36,210,12)): flame(x,4130,w,h,R,l)
for x,y,a,l in ((40,4120,-10,430),(70,4080,12,420),(150,4150,-4,360)):
    s.append(f'<g transform="rotate({a} {x+l/2} {y})"><rect x="{x}" y="{y-26}" width="{l}" height="52" rx="22" fill="{I}" stroke="{C}" stroke-width="7"/><ellipse cx="{x+l-10}" cy="{y}" rx="13" ry="20" fill="{C}"/></g>')
s.append('</svg>'); open(sys.argv[1]+'/k14-stick.svg','w').write(''.join(s))
