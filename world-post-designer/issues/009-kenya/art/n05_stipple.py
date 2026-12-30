# turn a tone picture into exactly N dots (weighted centroids), sizes by brightness. stipple.py tone.npy Wmm Hmm N out.json iterations
import numpy as np, sys, json
from scipy.spatial import cKDTree
from scipy.ndimage import zoom
f,W,H,N,out,IT=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5],int(sys.argv[6])
t=np.load(f).astype(np.float32); px=0.22; nx,ny=int(W/px),int(H/px)
t=np.clip(zoom(t,(ny/t.shape[0],nx/t.shape[1]),order=1),0,1); ny,nx=t.shape
imp=np.load(sys.argv[7]) if len(sys.argv)>7 else np.ones((4,4),np.float32); imp=zoom(imp,(ny/imp.shape[0],nx/imp.shape[1]),order=1)[:ny,:nx]; den=(0.05+t**0.75)*imp; rng=np.random.default_rng(1)
p=den.ravel()/den.sum(); idx=rng.choice(den.size,N,replace=False,p=p); P=np.stack([idx%nx+rng.random(N),idx//nx+rng.random(N)],1)
yy,xx=np.mgrid[0:ny,0:nx]; G=np.stack([xx.ravel()+.5,yy.ravel()+.5],1).astype(np.float32); d=den.ravel()
for k in range(IT):
    _,i=cKDTree(P).query(G,workers=-1); m=np.bincount(i,d,N); ok=m>0
    P[ok,0]=np.bincount(i,d*G[:,0],N)[ok]/m[ok]; P[ok,1]=np.bincount(i,d*G[:,1],N)[ok]/m[ok]
_,i=cKDTree(P).query(G,workers=-1); A=np.bincount(i,minlength=N)*(W/nx)*(H/ny); T=np.bincount(i,t.ravel(),N)/np.maximum(np.bincount(i,minlength=N),1)
R=np.clip(np.sqrt((0.012+0.66*T**0.95)*np.maximum(A,1e-3)/np.pi),0.12,0.46)       # each dot sized so that its cell has the right share of light
json.dump({'n':N,'p':[[round(float(a)*W/nx,2),round(float(b)*H/ny,2),round(float(r),2)] for (a,b),r in zip(P,R)]},open(out,'w')); print(len(P),'dots')
