"""Page 13: William Westall, The English Company's Islands, Malay proa, pencil, 1803 (National Library of Australia, nla.obj-138887942), cropped to the boat; the paper made white and the pencil made darker."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
a=np.asarray(Image.open('/tmp/claude-0/s/504754327388/scratchpad/australia/dl-D/westall-proa.jpg').convert('L'),float)
h=round(2300*176/312); a=a[150:150+h,70:2370]
paper=ndi.gaussian_filter(ndi.grey_closing(ndi.zoom(a,.25,order=1),size=(25,25)),12); paper=ndi.zoom(paper,(a.shape[0]/paper.shape[0],a.shape[1]/paper.shape[1]),order=1)
d=np.clip((paper-a-13)/88,0,1)**.7                      # how much pencil
ink=np.array([20,18,17.]); out=255*(1-d[...,None])+ink*d[...,None]
Image.fromarray(out.clip(0,255).astype('uint8')).save(sys.argv[1]+'/k13-boat.jpg',quality=92); print(out.shape)
