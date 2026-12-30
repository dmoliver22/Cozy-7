"""Page 6, over the photograph: a ring round the island and an arrow towards the west shore, where the hat was found. Page millimetres, viewBox = the picture. n06_marks.py out.svg"""
import sys
o = ['<svg xmlns="http://www.w3.org/2000/svg" width="312mm" height="447mm" viewBox="0 0 312 447"><g fill="none" stroke="#e0202b">',
 '<circle cx="150" cy="169.5" r="16" stroke-width="1.1"/>', '<path d="M153.6,152.2 C164,112 160,72 131,50" stroke-width="1.1" stroke-dasharray="3.2 2.4"/><path d="M139.4,51.6 L129.6,49 L134.2,58" stroke-width="1.1"/></g></svg>']
open(sys.argv[1], 'w').write(''.join(o))
