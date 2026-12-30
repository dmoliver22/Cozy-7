"""Page 3. A lady of Lamu goes for a walk: two cloths on sticks, a bearer in front and one behind, and nothing of her to be seen but her feet (C. H. Stigand, The Land of Zinj, 1913, p. 153). n03_tent.py out.svg"""
import sys, math
W, H = 92, 60; INK, RED, CREAM, WHITE = '#141211', '#B5121B', '#faf4e6', '#ffffff'; o = []; a = o.append
def path(d, fill='none', st=None, w=.5, ex=''): a(f'<path d="{d}" fill="{fill}"' + (f' stroke="{st}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if st else '') + f' {ex}/>')
G = 57.0
path(f'M1,{G}H91', st=INK, w=.45)
def foot(x, y, f=-1, lift=0): path(f'M{x},{y-1.6} C{x+f*1.2},{y-1.8} {x+f*3.6},{y-1.2} {x+f*4.2},{y-.3} C{x+f*4.2},{y} {x-f*1.2},{y} {x-f*1.1},{y-.6} C{x-f*1.1},{y-1.2} {x-f*.6},{y-1.6} {x},{y-1.6}Z', INK, ex=f'transform="rotate({lift} {x} {y})"')
def bearer(x, back):                                                   # a man in a long white gown and a cap, walking to the left; back = the one behind
    for dx, lf in ((-3.4, 0), (3.2, 26)): path(f'M{x+dx*.55},{G-13} L{x+dx},{G-1.4}', st=INK, w=2.1); foot(x + dx, G, -1, lf)
    path(f'M{x-3.6},{G-37.4} C{x-5.2},{G-28} {x-6.6},{G-16} {x-6.8},{G-7.2} L{x+6.4},{G-7.6} C{x+6},{G-18} {x+5.4},{G-29} {x+3.4},{G-37.4} C{x+1.6},{G-39.4} {x-1.8},{G-39.4} {x-3.6},{G-37.4}Z', WHITE, INK, .6)
    for k, (p, q) in enumerate(((-3.2, -4.4), (-.4, -.9), (2.4, 3.4))): path(f'M{x+p*.7},{G-24+k} C{x+p*.9},{G-18} {x+q},{G-13} {x+q},{G-8.6}', st=INK, w=.35)
    path(f'M{x-1.1},{G-38.4} V{G-41}h2.4v2.6Z', INK); path(f'M{x-3},{G-43.4} C{x-3.5},{G-47.6} {x+3.2},{G-48.4} {x+3},{G-43.4} C{x+2.8},{G-40} {x-.4},{G-39.2} {x-1.8},{G-40} C{x-2.9},{G-40.7} {x-2.8},{G-41.6} {x-3.5},{G-41.9} C{x-3.6},{G-42.4} {x-3.1},{G-42.8} {x-3},{G-43.4}Z', INK)
    path(f'M{x-3.1},{G-45} C{x-3.3},{G-49.8} {x+3.2},{G-50.2} {x+3.1},{G-45.2} C{x+1},{G-46.2} {x-1.2},{G-46} {x-3.1},{G-45}Z', WHITE, INK, .5); path(f'M{x-3},{G-46.2} C{x-1},{G-47.2} {x+1.2},{G-47.4} {x+3},{G-46.4}', st=INK, w=.3)
X0, X1 = 24.5, 67.5                                                     # the sticks
bearer(14.5, False); bearer(78, True)
# her feet, under the hem
for x, lf in ((44.6, 0), (50.2, 24)): path(f'M{x},{G-6} V{G-1.5}', st=INK, w=1.9); path(f'M{x-1.5},{G-3.4}h3', st=RED, w=.8); foot(x, G, -1, lf)
# the cloth: a pair of printed cottons, slung between the sticks
top = lambda x: 10.5 + 3.2 * math.sin(math.pi * (x - X0) / (X1 - X0)); hem = lambda x: 50.4 + .9 * math.sin((x - X0) * .62) + .5 * math.sin((x - X0) * 1.5)
xs = [X0 + i * (X1 - X0) / 60 for i in range(61)]
P = lambda f, X: 'L'.join(f'{x:.2f},{f(x):.2f}' for x in X)
at = lambda x, t: top(x) + (hem(x) - top(x)) * t
path('M' + P(top, xs) + 'L' + P(hem, xs[::-1]) + 'Z', RED, INK, .6)
b = lambda t: (lambda x: at(x, t)); xi = [X0 + 5 + i * (X1 - X0 - 10) / 50 for i in range(51)]
path('M' + P(b(.13), xi) + 'L' + P(b(.87), xi[::-1]) + 'Z', CREAM, INK, .4)
for t in (.035, .095, .905, .965):                                      # the border
    for i in range(29):
        x = X0 + 1.4 + i * (X1 - X0 - 2.8) / 28; a(f'<circle cx="{x:.2f}" cy="{at(x,t):.2f}" r=".5" fill="{CREAM}"/>')
for x in (X0 + 1.4, X0 + 3.6, X1 - 3.6, X1 - 1.4):
    for j in range(17): a(f'<circle cx="{x:.2f}" cy="{at(x,.14+j*.045):.2f}" r=".5" fill="{CREAM}"/>')
for r in range(5):                                                      # the middle: big spots, as on a leso
    for c in range(6 if r % 2 == 0 else 5):
        x = X0 + 9 + (c + (.5 if r % 2 else 0)) * 5.0; y = at(x, .23 + r * .135); a(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.75" fill="{RED if (r+c)%2 else INK}"/><circle cx="{x:.2f}" cy="{y:.2f}" r=".62" fill="{CREAM}"/>')
for x, w in ((31.5, 1.2), (38.4, -.9), (54.6, 1.0), (61.4, -1.1)): path(f'M{x},{top(x)+1.2:.2f} C{x+w},{top(x)+14:.2f} {x-w},{hem(x)-14:.2f} {x+w*.6},{hem(x)-.9:.2f}', st=INK, w=.4)
for x, s in ((X0, -1), (X1, 1)):                                        # sticks, and the hands on them
    path(f'M{x},5.4 V45', st=INK, w=1.5); path(f'M{x-1.3},{top(x)-1} l2.6,1.7M{x-1.3},{top(x)+.9} l2.6,1.7', st=CREAM, w=.45)
    sh = 14.5 + 2.6 if s < 0 else 78 - 2.8; el = (sh + x) / 2
    path(f'M{sh},{G-35.4} C{sh+(1.6 if s<0 else -1.6)},{G-28} {el},{G-25.4} {x-s*-1.2},{27.6}', st=INK, w=4.3); path(f'M{sh},{G-35.4} C{sh+(1.6 if s<0 else -1.6)},{G-28} {el},{G-25.4} {x-s*-2.6},{27.9}', st=WHITE, w=3.1); a(f'<circle cx="{x}" cy="27.5" r="1.75" fill="{INK}"/>')
open(sys.argv[1], 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">' + ''.join(o) + '</svg>')
