"""Pages 6-7: F. Martyn's two photographs of March 1907 (State Library of Western Australia, 4941B/5 and 3881B/137), cropped and set to greys. No retouching beyond levels."""
import sys
from PIL import Image, ImageOps
D='/tmp/claude-0/s/504754327388/scratchpad/australia/dl-B/'; out=sys.argv[1]
a=Image.open(D+'slwa_4941B_17.jpg').convert('L').crop((8,98,1812,98+round(1804*184/312))); a=ImageOps.autocontrast(a,cutoff=(.6,.25)).point([round(255*(i/255)**.94) for i in range(256)])
a=a.resize((1920,round(1920*184/312)),Image.LANCZOS); a.save(out+'/k06-under.jpg',quality=92); print(a.size)
b=Image.open(D+'slwa_divers.jpg').convert('L'); w=1438; h=round(1438*184/230); b=b.crop((0,0,w,h)); b=ImageOps.autocontrast(b,cutoff=(.3,.3)); b.save(out+'/k07-five.jpg',quality=93); print(b.size)
