# a photograph as an engraving: horizontal lines that swell where it is dark and lift where it is bright. lines.py in.jpg out.svgfrag Wmm pitch
import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf, map_coordinates
src,out,W,pitch=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
im=np.asarray(Image.open(src).convert('L')).astype(float)/255; ny,nx=im.shape; H=W*ny/nx; mm=W/nx
loc=gf(im,9/mm); im=np.clip(im+0.55*(gf(im,.35/mm)-gf(im,3.5/mm))+0.18*(loc.mean()-loc),0,1)
lo,hi=np.percentile(im,[2,97]); im=np.clip((im-lo)/(hi-lo),0,1)
from scipy.ndimage import label
s2=gf(im,.9/mm); run=(s2<.57); first=np.where(run.any(0),run.argmax(0),ny)                      # each column: the first dark thing below the sky
from scipy.ndimage import median_filter as mf
first=mf(first,size=int(9/mm)); sky=np.arange(ny)[:,None]<(first-int(.5/mm))[None]; xx=(np.arange(nx)*mm)[None]; yy_=(np.arange(ny)*mm)[:,None]; gap=(gf(im,.7/mm)>.70)&(xx>240)&(xx<286)&(yy_<168); lb,_=label(gap|(sky&(xx>240)&(xx<286))); ids=np.unique(lb[sky&(xx>240)&(xx<286)]); sky=sky|(np.isin(lb,ids[ids>0])&gap)      # the sky between the two ridges
im=np.where(gf(sky.astype(float),.25/mm)>.5,1.,im)
S_=gf(sky.astype(float),.25/mm); sm=gf(im,.45/mm); lift=gf(im,3.0/mm); P=[]; xs=np.arange(0,W+.01,.42)
rows=np.arange(pitch*.5,H,pitch)
for y0 in rows:
    yy=y0-1.9*(map_coordinates(lift,[np.full_like(xs,y0/mm),xs/mm],order=1,mode='nearest')-.5)
    v=map_coordinates(sm,[yy/mm,xs/mm],order=1,mode='nearest'); q_=map_coordinates(S_,[yy/mm,xs/mm],order=1,mode='nearest'); v=np.where(q_>.35,1,np.minimum(v,.885))      # snow keeps a hair line: only the sky is bare
    fade=np.clip((H-y0)/46,0,1)**.8
    w=pitch*np.clip((1-v)**1.05*1.02,0,.93)*fade; w=np.where(w<.075,0,w); on=False; top=[];bot=[]
    def flush():
        if len(top)>2: P.append('M'+' '.join(f'{a:.2f},{b:.2f}' for a,b in top)+' L'+' '.join(f'{a:.2f},{b:.2f}' for a,b in reversed(bot))+'Z')
    for x,y,q in zip(xs,yy,w):
        if q>0: top.append((x,y-q/2)); bot.append((x,y+q/2))
        elif top: flush(); top=[];bot=[]
    flush()
open(out,'w').write(f'<path d="{" ".join(P)}"/>'); print(len(P),'strokes',round(H,1),'mm high')
