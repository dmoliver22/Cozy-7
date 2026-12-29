"""Issue 007 page 13: the words on the silver medals thrown to the crowd in Lima on 28 July 1821, as Basil Hall copied
them (Extracts from a Journal…, Edinburgh 1824, pp. 259-260): "Lima libre juro su Independencia, en 28 de Julio de
1821" and, on the reverse, "Baxo la proteccion del exercito Libertador del Peru mandado por San Martin". Only the words
are Hall's; the discs and the way the words are laid out are ours, and the caption says so.
Run: python3 p13_medal.py out.svg"""
import sys, math
from common import INK, SOFT, PALE, GRAVEL, start, text, finish
W, H, o = start('101.33x50'); del o[2]
R = 23.2
def disc(cx, cy, rim, centre, tag):
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{GRAVEL}" stroke="{INK}" stroke-width="0.35"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R - 1.3}" fill="none" stroke="{SOFT}" stroke-width="0.2"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{R - 7.6}" fill="none" stroke="{SOFT}" stroke-width="0.2"/>')
    r = R - 4.8                                   # a full circle, clockwise from the bottom, so the words centre on the top
    o.append(f'<path id="{tag}" d="M{cx},{cy + r} A{r},{r} 0 1 1 {cx},{cy - r} A{r},{r} 0 1 1 {cx},{cy + r}" fill="none"/>')
    o.append(f'<text font-size="2.75" font-family="Newsreader" font-weight="600" letter-spacing="0.32" fill="{INK}">'
             f'<textPath href="#{tag}" startOffset="50%" text-anchor="middle">{rim}</textPath></text>')
    n = len(centre)
    for i, line in enumerate(centre):
        text(o, cx, cy + 1.0 + (i - (n - 1) / 2) * 3.9, line, size=2.85, anchor='middle', weight=600, ls=0.2)
disc(25.2, 25, '· LIMA LIBRE JURO SU INDEPENDENCIA ·', ['EN 28', 'DE JULIO', 'DE 1821'], 'm1')
disc(76.13, 25, '· BAXO LA PROTECCION DEL EXERCITO LIBERTADOR ·', ['DEL PERU', 'MANDADO POR', 'SAN MARTIN'], 'm2')
finish(o, sys.argv[1], 'p13_medal')
