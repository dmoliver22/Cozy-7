# Page 11. A red sheet with a hole burnt through it, on white paper. n11_burn.py out.jpg dpi
import numpy as np, sys
from scipy.ndimage import gaussian_filter as gf, zoom
from PIL import Image
out,dpi=sys.argv[1],int(sys.argv[2]); W,H=312.,447.; k=dpi/25.4; nx,ny=int(W*k),int(H*k); q=2.0      # noise made at 2 px/mm, then enlarged
rng=np.random.default_rng(294); mx,my=int(W*q),int(H*q)
def noise(s): n=gf(rng.standard_normal((my,mx)),s*q); n/=n.std(); return zoom(n,(ny/my,nx/mx),order=1)[:ny,:nx]
X,Y=np.meshgrid((np.arange(nx)+.5)/k,(np.arange(ny)+.5)/k)
cx,cy,a,b=156,292,137,139
d=(1-(np.abs((X-cx)/a)**3.4+np.abs((Y-cy)/b)**3.4)**(1/3.4))*138                      # mm inside (+) or outside (-) the hole
d=d+5.2*noise(15)+2.6*noise(5.5)+1.15*noise(1.8)+.45*noise(.6)
g=noise(7); fine=noise(.5)
from scipy.ndimage import label, distance_transform_edt as edt
lb,n_=label(d<=0); big=np.unique(np.r_[lb[0],lb[-1],lb[:,0],lb[:,-1]]); hole=~((lb>0)&np.isin(lb,big)); d=np.where(hole,edt(hole)/k,d)            # no loose crumbs on the paper, and an even shadow
red=np.array([181,18,27.]); ink=np.array([20,18,17.]); col=np.zeros((ny,nx,3)); col[:]=red
scorch=np.clip(1-(-d)/np.clip(17+6*g,5,40),0,1)**1.7; char=np.clip(1-(-d)/np.clip(5.2+2.2*g,1.6,12),0,1)**.6
m=np.clip(np.maximum(scorch*.80,char)+.05*fine*(scorch>.02),0,1)[...,None]; col=col*(1-m)+ink*m
ash=np.clip(1-np.abs(d+.35)/.5,0,1)[...,None]*.55; col=col*(1-ash)+np.array([185,179,166.])*ash
al=np.clip(-d*k*.8+.5,0,1)
col=np.where((d>0)[...,None],ink,col)
sh=np.clip(np.exp(-np.clip(d,0,99)/3.2)*.20,0,1)*(d>0); al2=np.maximum(al,sh)
al2=al2[...,None]; Image.fromarray((np.clip(col,0,255)*al2+255*(1-al2)).round().astype('uint8')).save(out,quality=90,subsampling=0,dpi=(dpi,dpi))
