"""Page 16. James Bruce, Travels to Discover the Source of the Nile, 1790, vol. II, p. 606 (Wellcome Collection, Public Domain Mark): the page torn across just before the next line gives the answer.
Printed words untouched; paper set to the issue's cream, the tear drawn. 296 x 158 mm, transparent above and below."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
rng=np.random.default_rng(4)
a=np.asarray(Image.open('/tmp/claude-0/s/504754327388/scratchpad/australia/dl-N/bruce_0624.jpg').convert('L'),float)
W=2420; x0=90; y0=1226; yb=2529; H=yb-y0
g=a[y0:yb,x0:x0+W]
paper=ndi.gaussian_filter(ndi.grey_closing(ndi.zoom(g,.2,order=1),size=(17,17)),10); paper=ndi.zoom(paper,(H/paper.shape[0],W/paper.shape[1]),order=1)
t=np.clip((g/paper-.34)/(.80-.34),0,1)**1.15          # the show-through of the other side goes, the type stays
ink=np.array([20,18,17.]); cream=np.array([250,244,230.])
grain=1-.03*ndi.gaussian_filter(rng.random((H,W)),1.6)/.1*.1
rgb=(ink*(1-t[...,None])+cream*t[...,None])*grain[...,None]
def edge(n,amp,rough):                                 # a torn line: slow waves, fast fibres
    s=ndi.gaussian_filter1d(rng.normal(size=n),150); s=s/s.std()*amp; f=ndi.gaussian_filter1d(rng.normal(size=n),5); return s+f/f.std()*rough
yy=np.arange(H)[:,None]
base=1268                                              # last line of type stands at about 1,240-1,290
bot=np.minimum(H-1+0*edge(W,1,1), 1295+edge(W,2,2.2)); top=14+np.abs(edge(W,9,4)); left=10+np.abs(edge(H,8,3)); right=W-10-np.abs(edge(H,8,3))
xx=np.arange(W)[None,:]
al=((yy>top)&(yy<bot)&(xx>left[:,None])&(xx<right[:,None])).astype(float)
inner=((yy>top+9)&(yy<bot-7)&(xx>left[:,None]+8)&(xx<right[:,None]-8)).astype(float)
lip=al-inner; rgb=np.where((lip>0)[...,None]&(t[...,None]>.6),np.array([255,255,255.]),rgb)   # the white lip of torn paper
al=ndi.gaussian_filter(al,.8)
bg=np.array([20,18,17.]); out=rgb*al[...,None]+bg*(1-al[...,None])
Image.fromarray(out.clip(0,255).astype('uint8')).save(sys.argv[1]+'/k16-torn.jpg',quality=92); print(out.shape, W/296*25.4)
