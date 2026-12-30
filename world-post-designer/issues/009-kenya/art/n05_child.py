# A child asleep on the right side, wrapped, head on something soft. Smooth 3-D form (signed distances), lit from one side, then turned into exactly 78,000 dots.
import numpy as np, sys
from scipy.ndimage import gaussian_filter as gf
S=int(sys.argv[1]) if len(sys.argv)>1 else 700
W,H=312.0,300.0                                # mm
nx=S; ny=int(S*H/W); mm=W/nx
X,Y=np.meshgrid((np.arange(nx)+.5)*mm,(np.arange(ny)+.5)*mm)
# place the figure: units of the model -> mm; tilt the whole body
U=33.0; cx,cy=150,150; a=np.radians(-52)       # rotate: head to the upper left
dx,dy=(X-cx)/U,(Y-cy)/U
x=np.cos(a)*dx+np.sin(a)*dy-0.35; y=-np.sin(a)*dx+np.cos(a)*dy+2.45
def smin(p,q,k): h=np.clip(.5+.5*(q-p)/k,0,1); return q*(1-h)+p*h-k*h*(1-h)
def cap(z,p,q,r1,r2):
    p=np.array(p,float); q=np.array(q,float); b=q-p; bb=b@b
    t=np.clip(((x-p[0])*b[0]+(y-p[1])*b[1]+(z-p[2])*b[2])/bb,0,1)
    return np.sqrt((x-p[0]-t*b[0])**2+(y-p[1]-t*b[1])**2+(z-p[2]-t*b[2])**2)-(r1+(r2-r1)*t)
def ell(z,c,r,ang=0):
    ca,sa=np.cos(ang),np.sin(ang); u=(x-c[0])*ca+(y-c[1])*sa; v=-(x-c[0])*sa+(y-c[1])*ca; w=z-c[2]
    k0=np.sqrt((u/r[0])**2+(v/r[1])**2+(w/r[2])**2); k1=np.sqrt((u/r[0]**2)**2+(v/r[1]**2)**2+(w/r[2]**2)**2)+1e-9
    return k0*(k0-1)/k1
def head(z):
    d=ell(z,(0.12,-0.08,0.72),(1.06,0.93,0.76),0.28)              # skull
    d=smin(d,ell(z,(-0.46,0.28,0.68),(0.54,0.46,0.60),0.45),.26)    # face
    d=smin(d,ell(z,(-0.44,0.46,0.96),(0.34,0.28,0.25),0.3),.18)    # cheek
    d=smin(d,ell(z,(-0.72,0.645,0.70),(0.17,0.13,0.24),0.4),.13)    # chin
    d=smin(d,ell(z,(-1.02,0.23,0.72),(0.12,0.10,0.16),0.5),.13)    # nose
    d=smin(d,ell(z,(-0.925,0.405,0.72),(0.105,0.056,0.18),0.35),.05)   # lips
    d=smin(d,ell(z,(-0.88,0.515,0.70),(0.10,0.056,0.17),0.35),.05)
    d=smin(d,ell(z,(-0.70,-0.14,0.70),(0.22,0.20,0.34),0.6),.26)   # brow
    d=smin(d,cap(z,(0.36,0.34,0.46),(0.52,1.25,0.52),.40,.50),.16)     # the neck, down into the wrapping
    e=ell(z,(-0.78,0.07,1.00),(0.19,0.13,0.12),0.2); d=smin(d,e,.10)   # closed eyelid
    # ear: a raised rim
    ex,ey=x-0.24-0.18*(y-0.30),y-0.30; er=np.sqrt((ex*1.5)**2+ey**2); ear=np.sqrt((er-0.15)**2+(z-1.36)**2)-0.042; d=smin(d,ear,.07)
    return d
def body(z):
    d=cap(z,(0.18,0.62,0.42),(0.62,1.75,0.62),.66,.86)
    d=smin(d,cap(z,(0.62,1.75,0.62),(0.98,2.85,0.62),.84,.92),.4)
    d=smin(d,cap(z,(0.98,2.85,0.62),(0.62,4.00,0.60),.92,.98),.4)
    d=smin(d,cap(z,(0.25,1.80,0.86),(-0.72,2.35,0.90),.50,.42),.42)       # arms folded under the cloth
    d=smin(d,cap(z,(0.35,4.05,0.82),(-1.55,2.95,0.92),.72,.52),.42)       # thigh
    d=smin(d,cap(z,(-1.52,2.95,0.88),(-1.10,4.45,0.72),.48,.42),.42)      # shin
    d=smin(d,cap(z,(-0.2,2.9,0.45),(0.2,3.3,0.45),.72,.72),.5)            # the cloth closes over the lap
    d=smin(d,cap(z,(-0.6,4.0,0.40),(0.1,4.2,0.45),.62,.62),.5)
    d=smin(d,cap(z,(-1.02,4.55,0.52),(-1.52,4.70,0.40),.36,.27),.30)      # feet, one on the other
    d=smin(d,cap(z,(-0.72,4.62,0.36),(-1.34,4.90,0.30),.36,.27),.40)
    return d
rng=np.random.default_rng(78)
def noise(sig,ar=(1,1)):
    n=gf(rng.standard_normal((ny,nx)),(sig*ar[1]/mm,sig*ar[0]/mm)); return n/n.std()
def pillow(z): return ell(z,(0.05,0.10,-0.02),(1.72,1.42,0.50),0.35)
def march(f,top=2.2,n=70):
    z=np.full_like(x,top)
    for _ in range(n): z=z-np.clip(f(z),-.2,.6)*0.85; z=np.maximum(z,-1.5)
    return np.where(f(z)<.03,z,-1.5)
import multiprocessing as mp
def _r(i): return march((head,body,pillow)[i],n=46)
with mp.get_context('fork').Pool(3) as P: hh,hb,hp=P.map(_r,range(3))
# cloth: folds that run across the body, bunch at the hip, the knee and the neck
px,py=-2.9,1.55
ang=np.arctan2(y-py,x-px); rad=np.hypot(x-px,y-py)
w1,w2,w3=noise(20),noise(8),noise(34)
def crease(p,q): t=(p/(2*np.pi))%1; return np.where(t<q,t/q,(1-t)/(1-q))      # an asymmetric fold: slow rise, sharp fall
fold=1.00*crease(ang*15+rad*0.55+w1*1.1,.80)+0.55*crease(ang*31-rad*0.8+w3*1.6+w2*.4,.75)+0.25*crease(ang*9+rad*2.6+w1*1.8,.7)
fold=gf(fold,0.5/mm)-0.9
bm=gf((hb>-1.4).astype(float),3/mm); 
hb2=np.where(hb>-1.4,hb+0.105*fold*np.clip(bm*2-1,0,1)+0.012*w2,-1.5)
R=np.hypot(X-156,Y-152); pit=-0.05-0.35*np.clip(1-(R/138)**2,0,1); rim=1/(1+np.exp((R-141)/1.6))
ground=np.where(R<141,pit,0.32)+0.022*noise(2.2)+0.03*noise(9)
hp=np.where(hp>-1.4,hp+0.035*np.sin(ang*0+x*5+w1)*.6,-1.5)
h=np.maximum.reduce([hh,hb2,hp,ground])
fig=(np.maximum(hh,hb2)>=np.maximum(hp,ground)); skin=fig&(hh>=hb2)
hs=gf(h,0.45/mm); gy,gx=np.gradient(hs,mm/U)
nz=1/np.sqrt(1+gx**2+gy**2); n=np.stack([-gx*nz,-gy*nz,nz])
L=np.array([-.62,-.60,.50]); L/=np.linalg.norm(L)
dif=np.clip((n*L[:,None,None]).sum(0),0,1)
# cast shadow along the light
sh=np.ones_like(h); step=1.6; sx,sy=L[0],L[1]; sl=L[2]/np.hypot(sx,sy); ux,uy=sx/np.hypot(sx,sy),sy/np.hypot(sx,sy)
from scipy.ndimage import map_coordinates
iy,ix=np.mgrid[0:ny,0:nx].astype(np.float32)
for k in range(1,60):
    t=k*step; hh2=map_coordinates(hs,[iy+uy*t/mm,ix+ux*t/mm],order=1,mode='nearest'); sh=np.minimum(sh,np.clip(1-(hh2-hs-t/U*sl)*7,0,1))
ao=np.clip(1-1.5*np.clip(gf(hs,7/mm)-hs,0,1),0,1)*np.clip(1-1.1*np.clip(gf(hs,18/mm)-hs,0,1),0,1)
rimlight=np.clip((n*np.array([.75,.45,.30])[:,None,None]).sum(0),0,1)**3
tone=(0.05+1.02*dif*sh)*ao+0.20*rimlight*fig
u=(x-0.12); v=(y+0.08)
hairline=(x*0.80-y*0.42)+0.10*noise(3)*.35                               # forehead and temple stay bare; the crown and the back have hair
hair=skin&(np.hypot((x+0.62)/0.80,(y-0.44)/0.99)>1+0.03*w2)&((y*0.9-x*0.55)<0.20+0.02*w2)&(~((np.hypot((x-0.24)*1.4,y-0.30))<0.21))
curl=np.clip(0.80+0.26*noise(0.9)+0.12*noise(2.2),0.2,1.4)
hm=gf(hair.astype(float),0.7/mm)
mat=np.where(skin,.92*(1-hm)+0.46*curl*hm,1.0)
def stroke(p,wd,k):                                          # a soft dark line through points: the shut eye, the brow, the mouth
    d=np.full_like(x,9.)
    for (a0,b0),(a1,b1) in zip(p,p[1:]):
        t=np.clip(((x-a0)*(a1-a0)+(y-b0)*(b1-b0))/((a1-a0)**2+(b1-b0)**2),0,1); d=np.minimum(d,np.hypot(x-a0-t*(a1-a0),y-b0-t*(b1-b0)))
    return 1-k*np.exp(-(d/wd)**2)
mat=mat*stroke([(-0.95,0.075),(-0.91,0.115),(-0.86,0.145),(-0.80,0.16),(-0.74,0.162),(-0.68,0.15),(-0.62,0.123),(-0.57,0.085)],.030,.97)*stroke([(-0.95,-0.15),(-0.86,-0.20),(-0.74,-0.215),(-0.60,-0.17)],.045,.45)*stroke([(-1.04,0.462),(-0.97,0.463),(-0.90,0.446),(-0.852,0.418)],.021,.97)
pil=(~fig)&(hp>ground)
fill=np.clip((n*(np.array([-.50,.62,.60])/np.linalg.norm([-.50,.62,.60]))[:,None,None]).sum(0),0,1)
tone=tone+np.where(skin,(.10+.33*fill**1.4)*np.clip(ao,0,1)*(1-hm),0)                    # a little light from below, so that the mouth and the chin can be seen
tone=np.where(fig,tone*mat,np.where(pil,tone*0.62,tone*0.34))
tone=np.where(fig|(R<141),tone,tone*0.30)
vig=np.clip(1-((R-120)/75),0,1); tone=tone*np.where(R>141,vig**1.5,1)
tone=np.clip(tone,0,1.15)/1.15
np.save('child_tone.npy',tone.astype(np.float32)); np.save('child_imp.npy',np.where(skin,3.2,np.where(fig,1.25,np.where(pil,1.3,0.62))).astype(np.float32))
from PIL import Image
Image.fromarray((np.clip(tone,0,1)**.8*255).astype('uint8')).save('child_tone.png')
