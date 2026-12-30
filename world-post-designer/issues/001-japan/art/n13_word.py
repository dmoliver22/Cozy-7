"""Page 13: the word he crossed out, and the word he wrote. Yuji Boku (SIL OFL 1.1). PYTHONPATH=../010-china/art python3 -P art/n13_word.py images"""
import sys, brush
O = sys.argv[1]; INK, CREAM = '#141211', '#faf4e6'
def save(n, w, h, s): open(f'{O}/{n}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}mm" height="{h}mm">{s}</svg>')
save('n13-mad', 64, 64, brush.put('狂', 1, 0, 62, INK) + f'<path d="M.8 58.2 C1.6 54.8 5.2 53.4 8.6 50.6 C22 39.6 35.5 26.8 47 15.2 C50.6 11.6 54 7.2 58.4 4.2 C60.4 2.9 62.8 4.4 62.6 6.9 C62.2 10.4 57.6 13.6 54.6 16.6 C42 29.2 27.6 42.6 13.4 54.4 C10 57.2 7 61.4 3.4 61.6 C1.4 61.6 .4 60 .8 58.2 Z" fill="{CREAM}"/>')
save('n13-utter', 64, 64, brush.put('至', 1, 0, 62, CREAM))
