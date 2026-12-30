# turn a tone picture into exactly N dots (weighted centroids), sizes by brightness. stipple.py tone.npy Wmm Hmm N out.json iterations
import numpy as np, sys, json
from scipy.spatial import cKDTree
from scipy.ndimage import zoom
f,W,H,N,out,IT=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5],int(sys.argv[6])
t=np.load(f).astype(np.float32); px=0.22; nx,ny=int(W/px),int(H/px)
t=np.clip(zoom(t,(ny/t.shape[0],nx/t.shape[1]),order=1),0,1); ny,nx=t.shape
imp=np.load(sys.argv[7]) if len(sys.argv)>7 else np.ones((4,4),np.float32); imp=zoom(imp,(ny/imp.shape[0],nx/imp.shape[1]),order=1)[:ny,:nx]; den=(0.05+t**0.75)*imp
Ym,Xm=np.mgrid[0:ny,0:nx]*px; dx=np.maximum(Xm-92,0); dy=np.maximum(251-Ym,0); r_=np.hypot(Xm-156,Ym-152); clear=np.clip((np.hypot(dx,dy)-1)/24,0,1)**1.7*np.where(r_>139,np.clip(1-(r_-139)/34,0,1)**1.6*np.clip((Ym-2)/30,0,1),1)   # no dots behind the caption (foot, left) or close to the headline
from scipy.ndimage import gaussian_filter as gf_; w_=gf_(np.random.default_rng(3).standard_normal((ny,nx)),14); w_/=w_.std(); clear=np.where(clear<.985,clear**np.clip(1+.45*w_,.3,2.2),clear); den=den*clear+1e-6; t=t*clear; rng=np.random.default_rng(1)
p=den.ravel()/den.sum(); idx=rng.choice(den.size,N,replace=False,p=p); P=np.stack([idx%nx+rng.random(N),idx//nx+rng.random(N)],1)
yy,xx=np.mgrid[0:ny,0:nx]; G=np.stack([xx.ravel()+.5,yy.ravel()+.5],1).astype(np.float32); d=den.ravel()
for k in range(IT):
    _,i=cKDTree(P).query(G,workers=-1); m=np.bincount(i,d,N); ok=m>0
    P[ok,0]=np.bincount(i,d*G[:,0],N)[ok]/m[ok]; P[ok,1]=np.bincount(i,d*G[:,1],N)[ok]/m[ok]
_,i=cKDTree(P).query(G,workers=-1); A=np.bincount(i,minlength=N)*(W/nx)*(H/ny); E=den.sum()/N/np.maximum(den[np.clip(P[:,1].astype(int),0,ny-1),np.clip(P[:,0].astype(int),0,nx-1)],1e-6)*(W/nx)*(H/ny); cl=clear[np.clip(P[:,1].astype(int),0,ny-1),np.clip(P[:,0].astype(int),0,nx-1)]; A=np.where(cl>.985,A,np.minimum(A,1.25*E)); T=np.bincount(i,t.ravel(),N)/np.maximum(np.bincount(i,minlength=N),1)
R=np.clip(np.sqrt((0.012+0.66*T**0.95)*np.maximum(A,1e-3)/np.pi),0.12,0.46); R=np.minimum(R,.125+.33*np.clip(cl,0,1)**.55)       # each dot sized so that its cell has the right share of light
json.dump({'n':N,'p':[[round(float(a)*W/nx,2),round(float(b)*H/ny,2),round(float(r),2)] for (a,b),r in zip(P,R)]},open(out,'w')); print(len(P),'dots')


def svg(P,R,out,red=None):                                  # one path per dot size, so that the file stays small; the dot nearest the middle of the empty ground at the foot is this year's, in red
    from collections import defaultdict
    q=[(round(float(a)*W/nx,2),round(float(b)*H/ny,2),round(float(r)*2,2)) for (a,b),r in zip(P,R)]; k=min(range(len(q)),key=lambda i:(q[i][0]-228)**2+(q[i][1]-225.6)**2); g=defaultdict(list)
    for i,(a,b,d) in enumerate(q):
        if i!=k: g[d].append(f'M{a:g},{b:g}h0')
    body=''.join(f'<path d="{"".join(v)}" stroke-width="{d:.2f}"/>' for d,v in sorted(g.items())); a,b,_=q[k]
    open(out,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:g}mm" height="{H:g}mm" viewBox="0 0 {W:g} {H:g}"><rect width="{W:g}" height="{H:g}" fill="#141211"/><g fill="none" stroke="#faf4e6" stroke-linecap="round">{body}</g><circle cx="{a}" cy="{b}" r=".62" fill="#e0202b"/></svg>'); print(sum(map(len,g.values()))+1,'dots in all')
if out.endswith('.json'): svg(P,R,out[:-5]+'.svg')
