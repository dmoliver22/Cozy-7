"""Page 14. The shadow of a metre stick at noon in Nairobi, September 2027, at actual size: 169, 76, 21 and 1 mm (our calculation, notes V6). n14_noon.py out.svg"""
import sys
R = [('1 September', 169), ('15 September', 76), ('23 September', 21), ('26 September', 1)]; o = []
for i, (d, mm) in enumerate(R):
    y = 4 + i * 10.6; o.append(f'<path d="M0,{y} H{mm}" stroke="{"#B5121B" if mm == 1 else "#141211"}" stroke-width="7.6"/>')
open(sys.argv[1], 'w').write('<svg xmlns="http://www.w3.org/2000/svg" width="172mm" height="40mm" viewBox="0 0 172 40">' + ''.join(o) + '</svg>')
