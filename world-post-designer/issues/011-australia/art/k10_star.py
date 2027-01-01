"""Page 10: the Carina Nebula with Eta Carinae (ESA/Hubble heic0707a, CC BY 4.0), cropped; the top and the left foot are darkened a little so that the headline and the quotation can be read."""
import sys
import numpy as np
from PIL import Image
im=Image.open('/tmp/claude-0/s/504754327388/scratchpad/australia/dl-H/carina_portrait_crop.jpg').convert('RGB')
W,H=312,322; h=round(3390*H/W); y0=640; im=im.crop((0,y0,3390,y0+h)); a=np.asarray(im,float)
n,m=a.shape[:2]; y=np.linspace(0,1,n)[:,None]; x=np.linspace(0,1,m)[None,:]
top=np.clip(1-y/.30,0,1)**.8*.62
foot=np.clip((y-.74)/.16,0,1)*np.clip((.86-x)/.5,0,1)*.42
a=a*(1-np.maximum(top,foot))[...,None]
Image.fromarray(a.clip(0,255).astype('uint8')).resize((2600,round(2600*H/W)),Image.LANCZOS).save(sys.argv[1]+'/k10-star.jpg',quality=90); print(h)
