"""The front: Douglas Grant, Wünsdorf 1917-18, after the photograph by Otto Stiehl (d. 1940), built of large printing dots.
His own tones are kept as in the photograph; only the pale wall behind him goes to paper white. Usage: python3 -P art/k01_grant.py images"""
import sys, math, os
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
out=sys.argv[1]; here=os.path.dirname(os.path.abspath(__file__))
src=Image.open(here+'/grant-source.png').convert('L')
W,H,P=312.0,354.0,2.1
X0,X1,Y0=6,580,108; S=W/(X1-X0)   # crop of the source, in its pixels; S = mm per pixel
im=src.crop((0,0)+src.size); sm=np.asarray(im.filter(ImageFilter.GaussianBlur(1.6)),float)/255
g=np.hypot(nd.sobel(sm,0),nd.sobel(sm,1)); ok=(sm>.60)&(g<.17); lab,_=nd.label(ok)
ids={lab[y,x] for y,x in [(72,20),(172,20),(352,20),(552,20),(532,580),(582,575),(62,585),(90,586),(130,589)]}-{0}
m=np.isin(lab,list(ids)); m=np.pad(m,6,mode='edge'); m=nd.binary_closing(m,iterations=3); m=nd.binary_dilation(m,iterations=1)[6:-6,6:-6]; m=m|nd.binary_fill_holes(m)
# below the cheekbone the wall is as pale as he is: this outline was traced by hand on an enlargement (left: face, chin, shoulder; right: ear, neck, collar, shoulder)
L=[(378,97),(392,92),(412,89),(437,88),(452,87),(472,84),(492,80),(512,78),(537,78),(552,80),(567,86),(582,92),(594,98),(604,111),(612,126),(618,135),(624,134),(630,127),(643,82),(655,36),(667,0),(780,0)]
R=[(440,484),(452,478),(462,469),(472,462),(482,454),(492,446),(499,439),(512,437),(532,435),(544,430),(553,426),(562,440),(572,451),(582,461),(597,473),(620,476),(645,483),(660,493),(670,507),(679,533),(697,592),(780,592)]
yy=np.arange(m.shape[0]); l=np.interp(yy,*zip(*L)); r=np.interp(yy,*zip(*R)); X=np.arange(m.shape[1])
for y in yy:
    if y>=378: m[y,:300]=X[:300]<l[y]
    if y>=448: m[y,300:]=X[300:]>r[y]
box=(X0,Y0,X1,Y0+H/S); size=(int(W*8),int(H*8))
a=np.asarray(im.resize(size,Image.LANCZOS,box=box),float)/255
mk=np.asarray(Image.fromarray((m*255).astype('uint8')).resize(size,Image.BICUBIC,box=box).filter(ImageFilter.GaussianBlur(3)),float)/255
bl=np.asarray(Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.GaussianBlur(70)),float)/255
a=np.clip(a+(a-bl)*.16,0,1)
a=np.interp(a,[0,.06,.35,.63,.80,.95,1],[0,0,.18,.47,.71,.97,1])   # from screen values to ink on paper
a=a*(1-mk)+mk
k=np.asarray(Image.fromarray((a*255).astype('uint8')).filter(ImageFilter.GaussianBlur(P*8*.33)),float)/255
n=[]; c=math.sqrt(.5)*P
for i in range(int(H/c)+2):
    y=i*c; x=(i%2)*c
    while x<=W:
        d=1-k[min(int(y*8),k.shape[0]-1),min(int(x*8),k.shape[1]-1)]; d=max(0,min(1,(d-.04)/.92))*min(1,(y+.5)/17)**1.25      # the cap fades into the paper under the headline
        if d>=.03: n.append((x,y,P*math.sqrt(d/math.pi) if d<=math.pi/4 else P*(.5+(d-math.pi/4)/(1-math.pi/4)*.2071)))
        x+=2*c
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:g} {H:g}"><defs><clipPath id="c"><rect width="{W:g}" height="{H:g}"/></clipPath></defs><g clip-path="url(#c)" fill="#141211">']
s+=[f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}"/>' for x,y,r in n]+['</g></svg>']
open(out+'/k01-grant.svg','w').write('\n'.join(s)); print(len(n),'dots; picture needs source to y',round(Y0+H/S),'of',src.size[1])
