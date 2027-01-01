"""Page 7: the mine cut open, 76 x 31 mm. Black: rock. White: air. Red: water, the colour of the sea on the map. Not to scale.
Varischetti's narrow shaft goes up from level 10; the water stood some 70 feet higher in the main shaft (Sunday Times, 24 March 1907); the other Italian knocked on level 9, above it."""
import sys
I, C, R = '#141211', '#faf4e6', '#B5121B'
s = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 76 31"><rect width="76" height="31" fill="{I}"/>
<path d="M-1 2.6 H62 V-1 H71 V13 H62 V9.2 H-1Z" fill="#fff"/>
<path d="M62 13 H71 V31 H62 V29 H0 V22.4 H9 V19.4 H17 V22.4 H62Z" fill="{R}"/>
<path d="M9 13.4 H17 V19.4 H9Z" fill="#fff"/>
<circle cx="13" cy="16.6" r="1.5" fill="{I}"/></svg>'''
open(sys.argv[1] + '/k07-section.svg', 'w').write(s)
