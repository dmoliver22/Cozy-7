"""Shared header for the Issue 006 drawings: page colours, the SVG opener and a text helper. Not run on its own."""
import os
INK = '#1d1b18'; RED = '#B5121B'; SOFT = '#6b665c'; PALE = '#b9b3a6'; SAND = '#f3eee2'; CRUMB = '#faf7ef'
CLAY = '#e6dcc6'; GRAVEL = '#d3cbbb'; PINK = '#f2d7d3'
def start(default_size):
    W, H = (float(v) for v in os.environ.get('SIZE', default_size).split('x'))
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Newsreader" fill="{INK}" stroke-linecap="round" stroke-linejoin="round">',
         f'<rect width="{W}" height="{H}" fill="#fff"/>', f'<rect x="0.3" y="0.3" width="{W-0.6}" height="{H-0.6}" fill="none" stroke="{INK}" stroke-width="0.3"/>']
    return W, H, o
def text(o, x, y, s, size=2.4, anchor='start', fam='Newsreader', weight=400, fill=INK, italic=False, ls=0, rotate=None, halo=None, hw=0.6):
    st = ' font-style="italic"' if italic else ''
    tr = f' transform="rotate({rotate} {x:.2f} {y:.2f})"' if rotate is not None else ''
    if halo:
        hc = halo if isinstance(halo, str) else '#fff'
        o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" font-family="{fam}" font-weight="{weight}" fill="{hc}" stroke="{hc}" stroke-width="{hw}" letter-spacing="{ls}"{st}{tr}>{s}</text>')
    o.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" font-family="{fam}" font-weight="{weight}" fill="{fill}" letter-spacing="{ls}"{st}{tr}>{s}</text>')
def P(pts): return ' '.join(f'{x:.2f},{y:.2f}' for x, y in pts)
def finish(o, path, name):
    o.append('</svg>'); open(path, 'w', encoding='utf-8').write('\n'.join(o)); print(name, 'ok')
