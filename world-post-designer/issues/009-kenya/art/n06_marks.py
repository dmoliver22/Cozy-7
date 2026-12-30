"""Page 6, over the photograph: a ring round the island and an arrow north, off the top edge, broken for the headline: the hat was found nearly 70 miles away, and the photograph shows only about 36 of them. Page millimetres, viewBox = the picture. n06_marks.py out.svg"""
import sys
o = ['<svg xmlns="http://www.w3.org/2000/svg" width="312mm" height="447mm" viewBox="0 0 312 447"><g fill="none" stroke="#e0202b">',
 '<circle cx="150" cy="169.5" r="16" stroke-width="1.1"/>', '<path d="M151,150 C152,108 134.2,84 134.2,50M134.2,4.6V0" stroke-width="1.1" stroke-dasharray="3.2 2.4"/><path d="M129.8,54.6L134.2,49L138.6,54.6" stroke-width="1.1" stroke-linejoin="round" stroke-linecap="round"/></g>',
 '<g transform="translate(286 116) rotate(35)" fill="none" stroke="#faf4e6" stroke-width=".7" stroke-linejoin="round"><path d="M0,9V-9M-3,-4.4L0,-9.6L3,-4.4"/></g><path d="M0,0" /><g transform="translate(294.6 103.6)" fill="none" stroke="#faf4e6" stroke-width="1" stroke-linejoin="round" stroke-linecap="round"><path d="M-2.2,3V-3L2.2,3V-3"/></g></svg>']
open(sys.argv[1], 'w').write(''.join(o))
