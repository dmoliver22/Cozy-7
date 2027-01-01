"""Page 2: a measuring calliper, closed on the spine of a book. Drawn for the issue: a general type. The book is the real one Douglas Grant had read: Spencer and Gillen, The Native Tribes of Central Australia, 1899."""
import sys, math
INK,RED,CREAM='#141211','#B5121B','#faf4e6'
W,H=128,262
cx=64; bx0,bx1=15,113; by,bh=212,40   # the book, lying flat, spine to us
def arc(r,a0,a1,cy,n=60,sx=1): return [(cx+sx*r*math.cos(math.radians(a0+(a1-a0)*i/n)), cy+r*1.0*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
# one arm: from the hinge at the top, out round a great curve, and back in to a small ball that touches the book's end
def arm(s):
    # centre line as cubic beziers
    P=[((64,20),(64+s*30,26),(64+s*62,66),(64+s*60,122)),((64+s*60,122),(64+s*59,165),(64+s*63,190),(64+s*55.5,229))]
    pts=[]
    for p in P:
        for i in range(61):
            t=i/60; u=1-t; pts.append(tuple(u**3*p[0][k]+3*u*u*t*p[1][k]+3*u*t*t*p[2][k]+t**3*p[3][k] for k in (0,1)))
    n=len(pts); L=[];R=[]
    for i,(x,y) in enumerate(pts):
        a=pts[max(0,i-1)]; b=pts[min(n-1,i+1)]; dx,dy=b[0]-a[0],b[1]-a[1]; q=math.hypot(dx,dy) or 1
        w=3.9*(1-i/n)**.6+1.0
        L.append((x-dy/q*w,y+dx/q*w)); R.append((x+dy/q*w,y-dx/q*w))
    return 'M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in L+R[::-1])+'Z'
it=[]
# the book
it.append(f'<rect x="{bx0}" y="{by}" width="{bx1-bx0}" height="{bh}" rx="3" fill="{RED}"/>')
for x in (bx0+7,bx0+9.4,bx1-7,bx1-9.4): it.append(f'<rect x="{x-.45}" y="{by}" width=".9" height="{bh}" fill="{CREAM}"/>')
# arms, bar, hinge
for s in (-1,1): it.append(f'<path d="{arm(s)}" fill="{INK}"/>')
for s in (-1,1): it.append(f'<circle cx="{64+s*54.3}" cy="{by+bh/2-2}" r="5.2" fill="{INK}"/>')
# the curved scale across the arms, with its marks
it.append(f'<path d="M14 72 Q64 52 114 72 L112.6 79.5 Q64 59.5 15.4 79.5Z" fill="{INK}"/>')
for i in range(1,40):
    t=i/40; x=(1-t)**2*14.8+2*t*(1-t)*64+t*t*113.2; y=(1-t)**2*79.0+2*t*(1-t)*59.2+t*t*79.0
    l=4.6 if i%5==0 else 2.4
    it.append(f'<line x1="{x:.2f}" y1="{y:.2f}" x2="{x:.2f}" y2="{y-l:.2f}" stroke="{CREAM}" stroke-width=".55"/>')
it.append(f'<circle cx="64" cy="16" r="11" fill="{INK}"/><circle cx="64" cy="16" r="5.2" fill="{CREAM}"/><rect x="58.8" y="15.2" width="10.4" height="1.6" fill="{INK}"/>')
open(sys.argv[1]+'/k02-calliper.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">'+''.join(it)+'</svg>')
