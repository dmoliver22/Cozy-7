"""Page 12: Kaawirn Kuunawarn, the photograph at the front of James Dawson's Australian Aborigines, 1881 (McGill University Library copy, archive.org), in greys;
and a thousand notches, ours and not copied from his stick: twenty rows of fifty, coming from both sides as Dawson describes them, four of them cream, the rest red."""
import sys, random
from PIL import Image, ImageOps
S='/tmp/claude-0/s/504754327388/scratchpad/australia/dl-P/daw_0003.jpg'; o=sys.argv[1]
im=Image.open(S).convert('RGB'); k=3505/1100
im=im.crop((round(330*k),round(988*k)-round(474*k*196/155),round(804*k),round(988*k))); g=ImageOps.grayscale(im); g=ImageOps.autocontrast(g,cutoff=(.3,.4)); g.save(o+'/k12-chief.jpg',quality=93); print(g.size)
R=random.Random(1881); W,H=296,98
def notch(x,y,f,h=7.2,w=1.25):
    a,b,c,d=[R.uniform(-.14,.14) for _ in range(4)]; t=R.uniform(-.5,.5)
    return f'<path d="M{x-w/2+a:.2f} {y+b:.2f}L{x+w/2+c:.2f} {y+d:.2f}L{x+.22+a:.2f} {y+h+t:.2f}L{x-.22+a:.2f} {y+h+t:.2f}Z" fill="{f}"/>'
s=[]; n=0
for r in range(10):
    for side in (0,1):
        for c in range(50):
            x=(1.4+c*2.72) if side==0 else (W-1.4-c*2.72)
            if c==49 and r in (4,5): continue                       # these four walk on, in cream
            s.append(notch(x,r*9.9+.3,'#B5121B',7.6,1.5)); n+=1
for x,r in ((143.2,4),(152.8,4),(143.2,5),(152.8,5)): s.append(notch(x,r*9.9+.3,'#faf4e6',8.2,2.2)); n+=1
print(n)
open(o+'/k12-notches.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">'+''.join(s)+'</svg>')
