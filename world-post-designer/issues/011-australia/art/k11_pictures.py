"""Page 11: Mary Watson (Louis Buderus, State Library of Queensland 67193) and the last page of her diary (OM81-120); the tank drawn from the museum's measurements (1,300 x 610 mm, H43028), not from its photograph."""
import sys
from PIL import Image, ImageOps
D='/tmp/claude-0/s/504754327388/scratchpad/australia/dl-F/'; o=sys.argv[1]
a=Image.open(D+'portrait.jpg').convert('L').crop((14,0,1104,1570)); ImageOps.autocontrast(a,cutoff=(.2,.2)).save(o+'/k11-watson.jpg',quality=92); print(a.size)
b=Image.open(D+'diary3.jpg').convert('RGB').crop((1104,0,2101,1600)); b.save(o+'/k11-diary.jpg',quality=93); print(b.size)
W,H=1300,610; C='#57534c'
s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">']
s.append(f'<path d="M0 0H{W}V{H-46}Q{W} {H} {W-46} {H}H46Q0 {H} 0 {H-46}Z" fill="#141211"/>')
s.append(f'<path d="M0 34H{W}" stroke="{C}" stroke-width="2.4" fill="none"/>')
n=33
for i in range(n):
    x=26+i*(W-52)/(n-1); s.append(f'<circle cx="{x:.1f}" cy="17" r="6.6" fill="{C}"/>')
for i in range(1,n-1):
    x=26+i*(W-52)/(n-1); s.append(f'<circle cx="{x:.1f}" cy="{H-20}" r="6.6" fill="{C}"/>')
for i in range(1,15):
    y=17+i*(H-37)/15
    if y<H-50:
        for x in (22,W-22): s.append(f'<circle cx="{x}" cy="{y:.1f}" r="6.6" fill="{C}"/>')
s.append('</svg>'); open(o+'/k11-tank.svg','w').write(''.join(s))
