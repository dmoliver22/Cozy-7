"""Front page: Sölvi Helgason's cut paper, opened along its own middle line. python3 n01_front.py  -> images/n01-top.svg (the lower half is no longer used)"""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(H + '/n01_cut.json'))
S = ''.join('M' + 'L'.join('%g %g' % tuple(q) for q in p) + 'Z' for p in D['paths'])
def out(name, y0, y1, x0=112, x1=1384, fill='#faf4e6', clip=None):
    c = f'<clipPath id="c"><path d="{clip}"/></clipPath>' if clip else ''
    open(f'{H}/../images/{name}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {x1 - x0} {y1 - y0}">{c}<path d="{S}" fill="{fill}" fill-rule="evenodd"{" clip-path=" + chr(34) + "url(#c)" + chr(34) if clip else ""}/></svg>')
    print(name, (x1 - x0), (y1 - y0), round((x1 - x0) / (y1 - y0), 4))
if __name__ == '__main__':
    out('n01-top', 108, 494); out('n01-bottom', 494, 900, clip='M282 494H1212V506H1384V900H112V500H282Z')   # the tips of the upper leaves are left out; out('n01-whole', 108, 900)
