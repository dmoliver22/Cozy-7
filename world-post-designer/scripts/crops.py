# list the pictures whose frame cuts more than 1.5 per cent off a drawing or photograph
import json,sys,re
from PIL import Image
import glob
root=sys.argv[1].rstrip('/')+'/'                       # usage: python3 -I scripts/crops.py issues/009-kenya
J=json.load(open(glob.glob(root+'issue-*-society.json')[0]))
def walk(o,pg=None):
    if isinstance(o,dict):
        if o.get('type')=='image' or 'img' in o or 'src' in o: yield pg,o
        for k,v in o.items(): yield from walk(v,pg)
    elif isinstance(o,list):
        for v in o: yield from walk(v,pg)
for i,p in enumerate(J['pages']):
    for _,b in walk(p):
        s=json.dumps(b); m=re.search(r'images/([\w-]+\.jpg)',s) or re.search(r'"img": ?"([\w-]+)"',s)
        if not m or 'w' not in b or 'h' not in b: continue
        n=m[1] if m[1].endswith('.jpg') else m[1]+'.jpg'
        try: im=Image.open(root+'images/'+n)
        except Exception as e: print('missing',n); continue
        pr=b.get('props',b); cap=pr.get('showCaption',True) and (pr.get('caption') or pr.get('credit'))
        r=(im.width/im.height)/(b['w']/b['h']); 
        print(f"p{i+1:<3}{n:24}{b['w']:7.1f} x {b['h']:6.1f} mm  picture/frame shape {r:5.2f} {'+caption' if cap else ''}{'   <-- cut' if (not cap and abs(r-1)>0.015 and pr.get('fit')!='contain') else ''}")
