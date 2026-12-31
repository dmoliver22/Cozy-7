"""Page 15 has an empty frame; page 16 carries the answers in mirror writing exactly behind it (page 15 x 248..322, page 16 x 10..84, both y 428..458), so that they can be read when page 15 is held up to the light. python3 -P art/n15_light.py images"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../010-china/art'))
from latin import word
out = sys.argv[1]; W, H = 74, 30; INK = '#141211'
T = ['Oldest first: B, A, D, C. That is', '245 BC, 1 BC, 9th century, 1798.', 'The copyist’s slip: question 21,', 'number 1. Asked about marriage,', 'the book speaks of an inheritance.']
svg = lambda b: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">{b}</svg>'
open(out + '/n15-frame.svg', 'w').write(svg(f'<rect x=".4" y=".4" width="{W-.8}" height="{H-.8}" fill="#ffffff" stroke="{INK}" stroke-width=".6" stroke-dasharray="2.4 1.6"/>'))
open(out + '/n16-answers.svg', 'w').write(svg(f'<g transform="translate({W} 0) scale(-1 1)">' + ''.join(word(t, 4.5, 6.5 + i * 5.2, 3.85, INK, 'start', 'WPLabel-700') for i, t in enumerate(T)) + '</g>'))
