"""Clean ink from the 1661 pages: paper levelled, faint print from the back dropped, each half squared up. python3 -I ink.py <look dir>"""
import sys, numpy as np
from PIL import Image, ImageFilter
Image.MAX_IMAGE_PIXELS=None; D=sys.argv[1]
def ink(im):
    g=np.asarray(im.convert('RGB'),float); v=g[...,0]*.75+g[...,1]*.25          # red light: blue-grey show-through fades, black ink stays
    s=Image.fromarray(v.clip(0,255).astype('uint8')); small=s.resize((s.width//12,s.height//12),Image.BILINEAR).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(9)).resize(s.size,Image.BILINEAR)
    r=v/np.maximum(np.asarray(small,float),1); a=((.72-r)/.20).clip(0,1); return Image.fromarray((a*255).astype('uint8'))
def quad(a,q,size): return a.transform(size,Image.QUAD,[c for p in (q[0],q[3],q[2],q[1]) for c in p],Image.BICUBIC)
if __name__=='__main__':
    for n in ('16','13'):
        im=Image.open(f'{D}/full{n}.png'); a=ink(im); a.save(f'{D}/ink{n}.png'); p=Image.new('L',a.size,255); p.paste(0,mask=a); q=p.copy(); q.thumbnail((1500,1500)); q.save(f'{D}/v{n}.png'); print(n,a.size,round(np.asarray(a).mean()/255,3))
