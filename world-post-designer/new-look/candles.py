# 52 candles in the dark, one for each name on the mothers' list. Linear light, depth of field. candles.py out.jpg dpi
import numpy as np, sys
from scipy.ndimage import gaussian_filter as gf
from PIL import Image
out,dpi=sys.argv[1],int(sys.argv[2]); W,H=312.0,262.0; k=dpi/25.4; nx,ny=int(W*k),int(H*k)
CREAM=np.array([255,240,214])/255.; REDC=np.array([200,24,24])/255.; EMB=np.array([255,120,70])/255.; lin=lambda c:c**2.2
CREAM,REDC,EMB=lin(CREAM),lin(REDC),lin(EMB)
rng=np.random.default_rng(1992)
rows=[(12,74,.30,.55),(11,88,.42,.30),(10,108,.60,.10),(8,137,.88,0),(6,178,1.32,.25),(5,243,2.05,1.7)]     # how many, ground line mm, scale, blur mm
assert sum(r[0] for r in rows)==52
img=np.zeros((ny,nx,3),np.float32); ys=(np.arange(ny)+.5)/k; xs=(np.arange(nx)+.5)/k
def patch(x0,x1,y0,y1):
    a,b=max(0,int(x0*k)),min(nx,int(x1*k)+1); c,d=max(0,int(y0*k)),min(ny,int(y1*k)+1)
    return slice(c,d),slice(a,b),*np.meshgrid(xs[a:b],ys[c:d])
for n,gy,s,bl in rows:
    lay=np.zeros_like(img); al=np.zeros((ny,nx),np.float32); glow=np.zeros_like(img)
    step=(W+ (0 if s<1.3 else -6))/n
    for i in range(n):
        x=step*(i+.5)+rng.uniform(-.2,.2)*step+(3 if s>=1.3 else 0); g=gy+rng.uniform(-3.5,3.5)*s*1.5; w=7.2*s*rng.uniform(.9,1.1); h=w*rng.uniform(2.2,5.2 if s<1.5 else 4.4); top=g-h
        lean=rng.uniform(-.10,.10); fh=w*rng.uniform(1.75,2.25); fw=w*.36; fy=top-w*.30        # flame: height, half width, its foot
        # light in the air and on the ground
        R=95*s**.75; sy,sx,X,Y=patch(x-R,x+R,fy-R,fy+R)
        if X.size:
            r2=((X-x)**2+(Y-fy+fh*.4)**2)/(s**1.5); e=np.clip(1-np.hypot(X-x,Y-fy)/R,0,1)**1.5
            glow[sy,sx]+=((.050*e*26/(r2+26))[...,None]*EMB+(.020*e*420/(r2+420))[...,None]*REDC)
        sy,sx,X,Y=patch(x-w*6,x+w*6,g-w*1.3,g+w*1.6)
        if X.size:
            q=((X-x)/(w*2.6))**2+((Y-g)/(w*.55))**2; glow[sy,sx]+=(.10*np.exp(-q*1.1))[...,None]*REDC+(.035*np.exp(-q*3))[...,None]*EMB
        # the wax
        sy,sx,X,Y=patch(x-w,x+w,top-w*.5,g+w*.4)
        if X.size:
            u=(X-x)/(w/2); lip=top+w*.09*np.sin(u*2.2+i)+w*.10*(u**2); a=1/(1+np.exp((np.abs(u)-1)*w*k*.55))/(1+np.exp((lip-Y)*k*2.2))/(1+np.exp((Y-(g+w*.13*np.sqrt(np.clip(1-u*u,0,1))))*k*2.2))
            depth=np.clip((Y-top)/w,0,9); side=np.sqrt(np.clip(1-u*u*.92,0,1))
            c=(1.15*np.exp(-depth*1.15)*(.35+.65*side))[...,None]*CREAM+(.62*np.exp(-depth*.55)*side)[...,None]*EMB*.75+(.10*np.exp(-depth*.22)*side+.012)[...,None]*REDC*1.6+(.035*side)[...,None]*CREAM
            pool=np.exp(-(((X-x)/(w*.46))**2+((Y-top-w*.05)/(w*.10))**2)*1.5); c=c+pool[...,None]*CREAM*.55
            lay[sy,sx]=lay[sy,sx]*(1-a[...,None])+c*a[...,None]; al[sy,sx]=1-(1-al[sy,sx])*(1-a)
        # wick and flame
        sy,sx,X,Y=patch(x-w*1.6,x+w*1.6,fy-fh*1.25,top+w*.3)
        if X.size:
            t=(fy-Y)/fh; xc=x+lean*fh*np.clip(t,0,1)**1.7; prof=fw*np.where((t>-.10)&(t<1),np.clip((t+.10)/.34,0,1)**.55*np.clip((1-t)/.80,0,1)**.80,0)*1.18
            d=np.abs(X-xc)-prof; f=1/(1+np.exp(d*k*1.5/max(1,s)))*((t>-.12)&(t<1.02)); core=np.exp(-(np.abs(X-xc)/(prof*.62+1e-3))**2)*f
            low=np.clip((t+.05)/.30,0,1)
            c=(core*2.7*(.35+.65*low))[...,None]*CREAM+(f*.95*(.4+.6*low))[...,None]*EMB
            wk=((np.abs(X-x)<w*.028)&(Y>fy-fh*.10)&(Y<top+w*.10)).astype(float)
            c=c*(1-.8*wk[...,None]); a=np.clip(f*1.2,0,1); lay[sy,sx]=lay[sy,sx]*(1-a[...,None])+c*1.0; al[sy,sx]=1-(1-al[sy,sx])*(1-a)
    if bl:
        q=bl*k; lay=np.stack([gf(lay[...,c],q) for c in range(3)],-1); al=gf(al,q)
    img=img*(1-al[...,None])+lay+glow*(1-.6*al[...,None])
halo=sum(np.stack([gf(np.clip(img[...,c]-.55,0,3),m*k) for c in range(3)],-1)*wgt for m,wgt in((1.2,.35),(5,.30),(16,.35))); img=img+halo*np.array([1,.55,.45])
img=img*np.clip((ys-6)/60,0,1)[:,None,None]**1.4
img=1-np.exp(-img*1.75); base=lin(np.array([20,18,17])/255.); img=base+(1-base)*img
img=np.clip(img,0,1)**(1/2.2)*255+rng.normal(0,1.6,(ny,nx,1)); Image.fromarray(np.clip(img,0,255).astype('uint8')).save(out,quality=93)
