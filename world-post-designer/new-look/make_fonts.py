# Cuts the fixed typefaces of the Poster design from the variable originals (npm @fontsource-variable, all SIL Open Font Licence 1.1),
# so that a PDF carries real embedded fonts. Usage: python3 -P make_fonts.py <folder with the unpacked packages> <fonts folder>
import sys, os
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
SRC, OUT = sys.argv[1:3]
P = {'d': 'fontsource-variable-noto-serif-display/package/files/noto-serif-display-%s-standard-%s.woff2',
     'n': 'fontsource-variable-newsreader/package/files/newsreader-%s-standard-%s.woff2',
     's': 'fontsource-variable-schibsted-grotesk/package/files/schibsted-grotesk-%s-wght-%s.woff2'}
# file name, family as the designer calls it, css weight, italic, source, axes
CUTS = [('WPPoster-400', 'WP Poster', 400, 0, 'd', dict(wght=400, wdth=62.5)), ('WPPoster-700', 'WP Poster', 700, 0, 'd', dict(wght=700, wdth=62.5)),
        ('WPPoster-800', 'WP Poster', 800, 0, 'd', dict(wght=800, wdth=62.5)), ('WPPoster-700i', 'WP Poster', 700, 1, 'd', dict(wght=700, wdth=62.5)),
        ('WPRead-400', 'WP Read', 400, 0, 'n', dict(wght=410, opsz=14)), ('WPRead-600', 'WP Read', 600, 0, 'n', dict(wght=620, opsz=14)), ('WPRead-400i', 'WP Read', 400, 1, 'n', dict(wght=410, opsz=14)),
        ('WPDeck-400i', 'WP Deck', 400, 1, 'n', dict(wght=500, opsz=26)), ('WPDeck-400', 'WP Deck', 400, 0, 'n', dict(wght=480, opsz=26)),
        ('WPLabel-400', 'WP Label', 400, 0, 's', dict(wght=560)), ('WPLabel-700', 'WP Label', 700, 0, 's', dict(wght=760))]
css = []
R = {'latin-ext': 'U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF',
     'latin': 'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD'}
for file, fam, w, it, src, axes in CUTS:
    for sub in ('latin-ext', 'latin'):
        f = TTFont(os.path.join(SRC, P[src] % (sub, 'italic' if it else 'normal')))
        f = instancer.instantiateVariableFont(f, {k: v for k, v in axes.items() if k in {a.axisTag for a in f['fvar'].axes}}, inplace=False, updateFontNames=False)
        style = {400: 'Regular', 600: 'SemiBold', 700: 'Bold', 800: 'ExtraBold'}[w] + (' Italic' if it else ''); ps = file.split('-')[0] + '-' + style.replace(' ', '')
        n = f['name']
        for r in list(n.names):
            if r.nameID in (1, 2, 3, 4, 6, 16, 17): n.removeNames(nameID=r.nameID)
        for i, v in ((1, f'{fam} {style}'), (2, 'Italic' if it else 'Regular'), (3, ps + ':static'), (4, f'{fam} {style}'), (6, ps), (16, fam), (17, style)): n.setName(v, i, 3, 1, 0x409)
        f['OS/2'].usWeightClass = w; f.flavor = 'woff2'; f.save(os.path.join(OUT, f'{file}-{sub}.woff2'))
        css.append(f"@font-face {{\n  font-family: '{fam}';\n  font-style: {'italic' if it else 'normal'};\n  font-weight: {w};\n  font-display: swap;\n  src: url('../fonts/{file}-{sub}.woff2') format('woff2');\n  unicode-range: {R[sub]};\n}}")
print('\n/* ---- The Poster design: WP Poster (Noto Serif Display, extra condensed), WP Read and WP Deck (Newsreader), WP Label (Schibsted Grotesk). SIL Open Font License; see new-look/licences. ---- */\n' + '\n'.join(css))
