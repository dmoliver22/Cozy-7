"""The drawing hand of Issue 004: solid ink shapes, with the light cut out of them as swelling lines (like the stone on the front). Used by the m*.py files."""
import math
INK, CREAM, RED, WHITE = '#141211', '#faf4e6', '#B5121B', '#ffffff'
def d(p, close=True): return 'M' + 'L'.join('%.2f %.2f' % (q[0], q[1]) for q in p) + ('Z' if close else '')
def shape(p, fill=INK, stroke=None, w=0, extra=''): return f'<path d="{d(p)}" fill="{fill}"' + (f' stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"' if stroke else '') + f' {extra}/>'
def line(p, w=.6, color=INK, extra=''): return f'<path d="{d(p, False)}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def swell(pts, widths, least=.10):
    """A line whose width changes from point to point; broken where it is thinner than `least`. Returns path data."""
    out, run = [], []
    def flush():
        if len(run) > 3:
            up, dn = [], []
            for i, (x, y, w) in enumerate(run):
                a, b = run[max(0, i - 1)], run[min(len(run) - 1, i + 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; q = math.hypot(dx, dy) or 1
                up.append((x - dy / q * w / 2, y + dx / q * w / 2)); dn.append((x + dy / q * w / 2, y - dx / q * w / 2))
            out.append(d(up + dn[::-1]))
        run.clear()
    for (x, y), w in zip(pts, widths):
        if w > least: run.append((x, y, w))
        else: flush()
    flush(); return ''.join(out)
def light(paths, color=CREAM): return f'<path d="{"".join(paths)}" fill="{color}"/>'
def bump(x, mid, half): return max(0.0, 1 - abs(x - mid) / half)          # 1 at mid, 0 at mid +- half
def svg(w, h, items): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{"".join(items)}</svg>'
