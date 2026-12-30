"""Page 6, over the photograph: a ring round the island and an arrow north, off the top edge: the hat was found nearly 70 miles away, and the photograph shows only about 36 of them. Page millimetres, viewBox = the picture. n06_marks.py out.svg"""
import sys
o = ['<svg xmlns="http://www.w3.org/2000/svg" width="312mm" height="447mm" viewBox="0 0 312 447"><g fill="none" stroke="#e0202b">',
 '<circle cx="150" cy="169.5" r="16" stroke-width="1.1"/>', '<path d="M151,138 C152,104 148,72 140,53" stroke-width="1.1" stroke-dasharray="3.2 2.4"/><path d="M146.2,59.4 L139.4,51 L138,61.8" stroke-width="1.1"/></g></svg>']
open(sys.argv[1], 'w').write(''.join(o))
