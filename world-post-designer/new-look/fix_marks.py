"""The browser made the capital Ō of WP Read and WP Deck out of a plain O and a loose bar, because the Latin files hold the loose marks (U+0300 to U+036F) but not the finished letter, which is in the latin-ext files. The bar then stood beside the letter. This takes the loose marks off the Latin files' list of characters, so that the finished letters are used.
Run after make_fonts.py: python3 -P fix_marks.py ../fonts/WP*-latin.woff2"""
import sys
from fontTools.ttLib import TTFont
for f in sys.argv[1:]:
    t = TTFont(f); n = 0
    for s in t['cmap'].tables:
        for k in [k for k in s.cmap if 0x300 <= k <= 0x36F]: del s.cmap[k]; n += 1
    if n: t.flavor = 'woff2'; t.save(f)
    print(f.split('/')[-1], n)
