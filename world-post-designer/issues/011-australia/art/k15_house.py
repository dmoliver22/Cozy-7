"""Page 15. A house cut open at night, with fifteen things in it: twelve that James Hardy Vaux's vocabulary of 1812 has a thief's word for, three that are not in the letter.
312 x 262 mm, in tenths; the page's own black behind it. Numbers are part of the drawing's plan: see NUM, printed for the page file."""
import sys, math
I='#141211'; C='#faf4e6'; R='#B5121B'; D='#7d0c13'; W='#ffffff'; G='#8f8a80'
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 3120 2620">']
def P(d,f='none',st='',w=0,x=''): s.append(f'<path d="{d}" fill="{f}"'+(f' stroke="{st}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' if st else '')+f' {x}/>')
def B(x,y,w,h,f,st='',sw=0,r=0): s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}"'+(f' stroke="{st}" stroke-width="{sw}"' if st else '')+'/>')
def O(x,y,r,f,st='',w=0,ry=None): s.append(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{ry or r}" fill="{f}"'+(f' stroke="{st}" stroke-width="{w}"' if st else '')+'/>')
# the Moon
s.append('<g transform="translate(62 72) scale(.83)">'); O(430,430,255,C)
for x,y,r in ((340,360,38),(500,300,24),(520,500,52),(380,560,26),(300,480,16)): O(x,y,r,'#e6dfcf')
s.append('</g>')
# the house: wall, room, ground
B(960,1060,2120,1480,C); B(1000,1100,2040,1400,R); B(0,2500,3120,120,C)
P('M0 2500 H3120',st=I,w=8)
B(940,1330,80,430,I); P('M930 1330 h100 M930 1760 h100',st=C,w=26)                     # the window, open
P('M935 1340 L780 1290 V1700 L935 1750Z',I,C,14); P('M858 1315 V1725 M785 1495 L935 1545',st=C,w=9)
# the ladder
for a in (0,92): P(f'M{300+a} 2500 L{822+a} 1560',st=C,w=24)
for k in range(1,12):
    t=k/12; P(f'M{300+522*t:.0f} {2500-940*t:.0f} h92',st=C,w=17)
# the washing line
P('M60 1060 C260 1130 640 1150 958 1090',st=C,w=8); P('M60 1000 V2500',st=C,w=22)
P('M150 1094 L360 1121 L372 1440 C330 1420 300 1462 262 1438 C220 1418 190 1456 152 1432Z',C)
P('M498 1132 L568 1140 C576 1160 606 1162 616 1142 L690 1136 C726 1142 742 1168 744 1204 L752 1500 L690 1504 L684 1262 L690 1556 C640 1574 560 1572 500 1552 L508 1262 L494 1498 L432 1490 L446 1200 C450 1164 468 1140 498 1132Z',C)
P('M592 1164 V1376',st=I,w=6); P('M566 1176 c-16 20 16 30 0 52 c-16 20 16 30 0 52 c-16 20 16 30 0 52 M618 1176 c16 20 -16 30 0 52 c16 20 -16 30 0 52 c16 20 -16 30 0 52',st=I,w=6); P('M432 1478 l62 8 M690 1490 l62 -4',st=I,w=7)
for x,y in ((160,1088),(350,1114),(520,1128),(676,1130)): B(x-7,y-26,14,46,R)
# stairs
n=8; x0=2270; w=97; h=92
d=f'M{x0} 2500'
for k in range(n): d+=f' v-{h} h{w}'
P(d+f' V2500Z',I); 
for k in range(n): P(f'M{x0+k*w} {2500-(k+1)*h} h{w}',st=C,w=12)
P(f'M{x0+30} {2500-h-190} L{x0+n*w-4} {2500-n*h-150}',st=C,w=20); 
for k in range(0,n): P(f'M{x0+48+k*w} {2500-(k+1)*h} v-{196-k*3}',st=C,w=8)
# the table
B(1130,2030,1010,34,I); 
for x in (1180,2060): P(f'M{x} 2060 h34 l-6 440 h-22Z',I)
# candle
P('M1196 2030 h120 l-22 -34 h-76Z',I); B(1236,1850,42,150,C); P('M1257 1850 C1222 1806 1250 1772 1257 1726 C1268 1772 1292 1806 1257 1850Z',C)
# loaf
s.append('<g transform="translate(-22 0)">'); P('M1350 2030 C1326 1960 1350 1916 1410 1910 C1430 1888 1500 1888 1524 1908 C1590 1908 1616 1960 1594 2030Z',C); P('M1420 1936 l34 50 M1490 1930 l34 50',st=I,w=9); s.append('</g>')
# cup and saucer, steam
s.append('<g transform="translate(-34 0)">'); P('M1650 1944 h140 c0 54 -28 74 -70 74 s-70 -20 -70 -74Z',C); P('M1790 1958 c44 -6 44 46 -8 44',st=C,w=13); B(1640,2016,164,14,C,r=7)
for x in (1690,1738): P(f'M{x} 1918 c-22 -28 22 -42 0 -74 c-16 -24 14 -36 6 -58',st=C,w=9)
s.append('</g>')
# spectacles
for x in (1858,1952): O(x,1990,36,R,C,12)
P('M1894 1982 c8 -12 14 -12 22 0 M1822 1984 l-14 -40 M1988 1984 l18 -40',st=C,w=10)
# watch on the table's edge, chain, seal
O(2082,1952,66,C,I,10); O(2082,1952,48,C,I,4); P('M2082 1952 V1918 M2082 1952 l24 14',st=I,w=8); B(2070,1862,24,24,C,I,6,r=5); O(2082,1846,17,'none',C,9)
pts=[(2100,1846),(2150,1856),(2186,1900),(2196,1960),(2198,2020),(2198,2080),(2198,2130)]
for (a,b),(c,e) in zip(pts,pts[1:]): O((a+c)/2,(b+e)/2,9+abs(c-a)*.32,'none',C,7,9+abs(e-b)*.42)
P('M2178 2150 h40 l12 44 c26 14 30 54 20 74 h-104 c-10 -20 -6 -60 20 -74Z',C,I,5); P('M2150 2268 h96',st=I,w=8)
# looking-glass
O(1300,1440,128,C,I,26,172); P('M1222 1470 L1330 1338 M1262 1520 L1386 1372',st=G,w=11); P('M1300 1268 V1180',st=I,w=8); O(1300,1176,10,I)
# shelf and pipe
B(1530,1640,420,26,I); P('M1590 1666 v44 M1890 1666 v44',st=I,w=16)
P('M1572 1560 h96 v56 c0 32 -96 32 -96 0Z',C); P('M1664 1606 C1740 1626 1800 1560 1914 1556',st=C,w=19); P('M1620 1540 c-18 -24 18 -36 0 -64',st=C,w=8)
# a flitch of bacon on a hook
P('M2064 1198 C2110 1168 2190 1174 2236 1202 C2252 1300 2226 1420 2206 1520 C2160 1552 2100 1548 2072 1520 C2040 1420 2044 1300 2064 1198Z',C,I,8)
P('M2092 1226 C2082 1320 2086 1420 2106 1508 M2176 1222 C2184 1320 2168 1420 2152 1520',st=R,w=24); P('M2136 1222 C2130 1320 2132 1420 2132 1516',st=R,w=10)
P('M2150 1104 V1208 c0 34 -44 34 -44 0',st=I,w=14)                                # the hook, in front of the meat
# handcuffs on a nail
O(2500,1216,11,I); P('M2500 1216 L2440 1300 M2500 1216 L2566 1318',st=C,w=10,x='stroke-dasharray="6 20"')
for x,y in ((2424,1372),(2584,1392)): O(x,y,66,'none',C,24); B(x-20,y-84,40,34,C,I,6,r=5)
# hat on a nail
O(2850,1206,11,I); P('M2770 1300 C2774 1214 2926 1214 2930 1300 L2934 1350 H2766Z',I); O(2850,1356,150,I,ry=26); P('M2768 1326 h164',st=C,w=10)
s.append('</svg>'); open(sys.argv[1]+'/k15-house.svg','w').write(''.join(s))
