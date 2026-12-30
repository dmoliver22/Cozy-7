"""Page 6, over the photograph: a ring round the island and an arrow up the page to where the hat came ashore. Page millimetres, viewBox = the picture. n06_marks.py out.svg"""
import sys
o = ['<svg xmlns="http://www.w3.org/2000/svg" width="312mm" height="447mm" viewBox="0 0 312 447"><g fill="none" stroke="#e0202b">',
 '<circle cx="150" cy="169.5" r="16" stroke-width="1.1"/>', '<path d="M154,152.5 L166,66" stroke-width="1.1" stroke-dasharray="3.2 2.4"/><path d="M161.2,71.6 L166.6,63.4 L170,72.8" stroke-width="1.1"/></g></svg>']
open(sys.argv[1], 'w').write(''.join(o))
