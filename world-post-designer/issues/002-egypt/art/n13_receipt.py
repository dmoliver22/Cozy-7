"""Page 13: the paper of the bill, torn off at the bottom; the words are page text.   python3 -I art/n13_receipt.py images"""
import sys
W, H, t = 140, 447, 7
z = ' '.join(f'L{W - i*t/2:.2f} {H - 9 if i % 2 == 0 else H - 4.5}' for i in range(int(W / t * 2) + 1))
lines = ''.join(f'<path d="M8 {y} H{W-8}" stroke="#141211" stroke-width=".5" stroke-dasharray="1.6 1.6"/>' for y in (55, 236, 280))
open(sys.argv[1] + '/n13-receipt.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm"><path d="M0 0 H{W} {z} L0 0 Z" fill="#ffffff"/>{lines}</svg>')
