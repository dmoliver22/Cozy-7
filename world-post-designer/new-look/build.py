import json,re,html
N='/tmp/claude-0/s/504754327388/scratchpad/newlook/'; F='fonts/x/'
T=open(N+'audit/text-009-Kenya.txt').read()
def body(start,end):
    i=T.index(start); j=T.index(end,i)+len(end); return T[i:j].split('\n')
def paras(ps): return ''.join(f'<p>{html.escape(p,False)}</p>' for p in ps if p.strip())
css='''
@font-face{font-family:D;src:url(%sfontsource-variable-noto-serif-display/package/files/noto-serif-display-latin-standard-normal.woff2);font-weight:100 900;font-stretch:62.5%% 100%%}
@font-face{font-family:D;font-style:italic;src:url(%sfontsource-variable-noto-serif-display/package/files/noto-serif-display-latin-standard-italic.woff2);font-weight:100 900;font-stretch:62.5%% 100%%}
@font-face{font-family:B;src:url(%sfontsource-variable-newsreader/package/files/newsreader-latin-standard-normal.woff2);font-weight:200 800}
@font-face{font-family:B;font-style:italic;src:url(%sfontsource-variable-newsreader/package/files/newsreader-latin-standard-italic.woff2);font-weight:200 800}
@font-face{font-family:S;src:url(%sfontsource-variable-schibsted-grotesk/package/files/schibsted-grotesk-latin-wght-normal.woff2);font-weight:400 900}
@page{size:332mm 475mm;margin:0}*{box-sizing:border-box;margin:0;padding:0}
:root{--ink:#141211;--red:#B5121B;--paper:#fff;--cream:#faf4e6}
body{background:#fff;color:var(--ink);-webkit-print-color-adjust:exact}
.pg{position:relative;width:332mm;height:475mm;overflow:hidden;page-break-after:always;background:var(--paper)}
.a{position:absolute}.d{font-family:D;font-stretch:62.5%%;font-weight:700;line-height:.92;letter-spacing:-.018em}
.fit{white-space:nowrap;display:block;width:max-content}
.s{font-family:S;font-weight:600;font-size:8.4pt;line-height:1.35;letter-spacing:.005em}
.b{font-family:B;font-size:10.6pt;line-height:14.2pt;font-weight:400;hyphens:auto;hanging-punctuation:first}
.b p+p{text-indent:1.1em}.fol{left:10mm;right:10mm;top:10mm;display:flex;justify-content:space-between;border-top:.5mm solid var(--ink);padding-top:1.6mm}
.w{color:var(--cream)}.r{color:var(--red)}
'''%((F,)*5)
fol=lambda n,mood:f'<div class="a fol s"><span>The World Post</span><span>{mood}</span><span>Kenya&ensp;{n}</span></div>'
P=[]
# 1 COVER
P.append(f'''<section class="pg">
<div class="a d" style="left:10mm;top:6mm;width:312mm" data-fit="312"><span class="fit" style="font-weight:800">The World Post <span class="r">Kenya</span></span></div>
<div class="a s" style="left:10mm;right:10mm;top:48.5mm;display:flex;justify-content:space-between"><span>True stories you will not have heard, from one country at a time</span><span>Issue 9</span></div>
<div class="a" style="left:10mm;top:55.5mm;width:312mm;height:384.5mm;background:#141211;overflow:hidden">
 <img src="candles.jpg" style="position:absolute;left:0;bottom:0;width:312mm;height:262mm"><div style="position:absolute;left:0;bottom:222mm;width:312mm;height:41mm;background:linear-gradient(#141211 15%,#14121100)"></div>
 <div class="a d w" style="left:8mm;top:3mm;width:296mm" data-fit="296"><span class="fit">The police had clubs.</span><span class="fit">The mothers had a curse.</span></div>
 <div class="a w" style="left:9mm;top:78mm;width:192mm;font:italic 500 23pt/27pt B">Nairobi, 1992. Riot police closed in on mothers who wanted their sons back. Then some of them did the most terrible thing they knew.</div>
 <div class="a s w" style="right:9mm;top:80mm;text-align:right;width:58mm">The story starts on page 2.<br><span style="opacity:.75">Fifty-two candles, one for each name on the list the mothers carried.</span></div>
</div>
<div class="a" style="left:10mm;right:10mm;top:444mm;display:grid;grid-template-columns:1.12fr 1fr 1fr;gap:7mm">
 <div class="d" style="font-size:19.5pt;line-height:1;letter-spacing:-.005em">They broke out of prison to climb a mountain. Then they broke back in. <span class="s r">10</span></div>
 <div class="d" style="font-size:19.5pt;line-height:1;letter-spacing:-.005em">Someone tucked this child in 78,000 years ago. <span class="s r">5</span></div>
 <div class="d" style="font-size:19.5pt;line-height:1;letter-spacing:-.005em">The boy who scared off lions while he slept. <span class="s r">7</span></div>
</div></section>''')
# 5 CHILD
D=json.load(open(N+'child_dots.json'))['p']; bins={}
import math
red=min(range(len(D)),key=lambda i:(D[i][0]-228)**2+(D[i][1]-226)**2)
for i,(x,y,r) in enumerate(D):
    if i!=red: bins.setdefault(round(r,2),[]).append(f'M{x:g},{y:g}h0')
assert sum(map(len,bins.values()))==77999 and len(D)==78000
dots=''.join(f'<path d="{"".join(v)}" stroke-width="{2*r:.2f}"/>' for r,v in sorted(bins.items()))
rx,ry,_=D[red]
ch=body('In 2017 Emmanuel Ndiema','all its worth.”')
P.append(f'''<section class="pg">{fol(5,'Four minutes. Read it slowly.')}
<div class="a" style="left:10mm;top:18mm;width:312mm;height:348mm;background:#141211;overflow:hidden">
<svg class="a" style="left:0;top:46mm" width="312mm" height="300mm" viewBox="0 0 312 300"><g fill="none" stroke="#faf4e6" stroke-linecap="round">{dots}</g><circle cx="{rx}" cy="{ry}" r=".62" fill="#e0202b"/></svg>
<div class="a" style="left:0;top:0;width:312mm;height:66mm;background:linear-gradient(#141211 82%,#14121100)"></div>
<div class="a d w" style="left:8mm;top:2mm;width:296mm" data-fit="296"><span class="fit">Someone tucked this child</span><span class="fit" data-same="1">in 78,000 years ago.</span></div>

</div>
<div class="a b" style="left:10mm;right:10mm;top:373mm;width:234mm;height:92mm;columns:4;column-gap:5.5mm;column-fill:balance;font-size:11pt;line-height:14.4pt">{paras(ch)}</div>
<div class="a" style="left:255mm;right:10mm;top:373mm"><div class="d r" style="font-size:23.5pt;line-height:1.02">There are 78,000 dots in this picture: one for every year since. Find the red one. That is the year you are reading this.</div><div class="s" style="margin-top:4mm">The cloth and the pillow are worked out from the way the bones lay. Drawn by The World Post.</div></div></section>''')
# 10 MOUNTAIN
mt=open(N+'mountain.frag').read(); es=body('At five past twelve on Sunday','could see the mountain.')
P.append(f'''<section class="pg">{fol(10,'Five minutes. You will want to go outside.')}
<svg class="a" style="left:10mm;top:52mm" width="312mm" height="266mm" viewBox="0 0 312 266"><g fill="#141211">{mt}</g></svg>
<div class="a d" style="left:10mm;top:16mm;width:312mm" data-fit="312"><span class="fit">They broke out of prison</span></div>
<div class="a d" style="left:150mm;top:60mm;width:171mm;text-align:right"><span style="font-size:101pt;line-height:.9">to climb a<br>mountain.</span></div>
<div class="a" style="left:10mm;right:10mm;top:318mm;height:157mm;background:#fff"></div>
<div class="a b" style="left:10mm;right:10mm;top:329mm;height:92mm;columns:4;column-gap:7mm;column-fill:balance;font-size:11.8pt;line-height:15.2pt">{paras(es)}</div>
<div class="a s" style="left:10mm;top:321mm;right:10mm">Mount Kenya from the east. Engraved by The World Post from a photograph by J. D. Melhuish, 1921.</div>
<div class="a" style="left:277mm;top:226mm;width:46mm;display:flex;gap:3mm;align-items:center"><svg width="11mm" height="12mm" viewBox="0 0 11 12"><path d="M1.2,1.6 L9.3,.7 L10.3,7.9 L8.8,8.6 L8.9,10.4 L6.6,10.2 L5.8,11.3 L3.9,10.5 L2.2,11 L.8,8.9 Z" fill="#B5121B"/><g fill="#fff"><circle cx="3.4" cy="3.8" r=".42"/><circle cx="6.9" cy="3.4" r=".42"/><circle cx="3.6" cy="7.3" r=".42"/><circle cx="7.2" cy="6.9" r=".42"/></g></svg><div class="s" style="line-height:1.25">Actual size: one man’s share of the last biscuit</div></div>
<div class="a d r" style="left:10mm;top:424mm;width:312mm" data-fit="312"><span class="fit">Then they broke back in.</span></div></section>''')
# 3 STRANGE
def sec(start,end): return paras(body(start,end))
tele='<div class="tel d">Lion fighting with station. Send urgent succour.</div>'
items=[('A lion was tearing off the roof. The clerk below sent this.',tele+sec('One night on the new railway','the clerk’s name.'),1),
('She named her satellite Freedom. Then it found a black hole.',sec('Marjorie Townsend ran','“probably the first black hole”.'),0),
('This bird will lead you to honey. It is out for revenge.',sec('A small bird, the honeyguide','“now stinks!”'),0),
('The doctor will see you now. He came by zebra.',sec('Dr Rosendo Ayres Ribeiro','800 rupees.'),0),
('His friends warned him about Little Rock. He flew there anyway.',sec('On 9 September 1959','go to school together.'),0),
('She never went for a walk without her tent.',sec('In Lamu, about 1910','under the tablecloth”.'),0)]
rows=''
for k,(h,t,big) in enumerate(items):
    rows+=f'<div class="row{" big" if big else ""}"><div class="d hh">{h}</div><div class="b tt">{t}</div></div>'
P.append(f'''<style>.row{{display:grid;grid-template-columns:196mm 1fr;gap:8mm;border-top:.25mm solid var(--ink);padding:2.6mm 0 0;align-items:start}}.hh{{font-size:63pt;line-height:.92}}.tt{{font-size:11pt;line-height:14.4pt}}.tel{{background:var(--red);color:#fff;font-size:25pt;line-height:1;padding:3.4mm 4mm 4.2mm;margin:.6mm 0 3mm}}.row:nth-child(even) .hh{{font-weight:400}}</style>
<section class="pg">{fol(3,'Six things. All true.')}
<div class="a d r" style="left:10mm;top:17mm;width:312mm" data-fit="312"><span class="fit">You will tell someone one of these tonight.</span></div>
<div class="a" style="left:10mm;right:10mm;top:47mm;height:418mm;display:grid;align-content:space-between">{rows}</div></section>''')
f1=body('In March 1959 a doctor','“at the hands of the Colonial Administration”.'); f2=body('Where was the proof','had said no.'); f3=body('Independence was coming','sent to Britain.'); f4=body('The killing was not all','forbidden to meet.'); f5=body('Wambugu wa Nyingi had asked','the word “sorry”.')
P.append(f'''<section class="pg">{fol(11,'Five minutes. Anger, then something else.')}
<img class="a" src="burn.png" style="left:10mm;top:18mm;width:312mm;height:447mm">
<div class="a d w" style="left:18mm;top:21mm;width:296mm" data-fit="296"><span class="fit">These files were meant to vanish.</span></div>
<div class="a w" style="left:19mm;top:63mm;width:250mm;font:italic 500 23pt/28pt B">“The waste should be reduced to ash and the ashes broken up.”<br>From the rules for British officials who were leaving the colonies</div>
<div class="a d" style="left:50mm;top:197mm;width:226mm" data-fit="226"><span class="fit">294 boxes survived.</span></div>
<div class="a b" style="left:47mm;top:246mm;width:238mm;height:176mm;columns:3;column-gap:7mm;font-size:13.2pt;line-height:17pt;column-fill:balance">{paras(f1+f2+f3+f4+f5)}</div></section>''')
js='''document.fonts.ready.then(()=>{const mm=96/25.4;document.querySelectorAll('[data-fit]').forEach(b=>{const w=+b.dataset.fit*mm;let last=0;b.querySelectorAll(':scope>.fit').forEach(l=>{if(l.dataset.same){l.style.fontSize=last+'px';return}l.style.fontSize='100px';const f=100*w/l.getBoundingClientRect().width;last=f;l.style.fontSize=f+'px';l.style.marginLeft='-0.02em'})});document.body.dataset.ok=1})'''
open(N+'pages.html','w').write(f'<!doctype html><html lang="en"><meta charset="utf8"><style>{css}</style><body>{"".join(P)}<script>{js}</script></body></html>')
