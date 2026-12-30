"""Check that the paper's own fonts can print every character of an issue.

A character prints in a family only if one of the family's @font-face rules in css/fonts.css lists it in its
unicode-range AND that face's woff2 file has a glyph for it. Anything else falls back to a system font in the
browser and in the PDF (Issue 008 found five such characters only at PDF export).

Body text, decks, captions, pull quotes, sub-heads: Newsreader (roman and italic).
Headlines and stat numbers: Fraunces. Kickers, section heads, credits and stat labels: Oswald, upper-cased.
Prints one line per problem: page, block, field, the character and a little text around it. Exit status 1 if any.

Usage (from world-post-designer):  python3 -P scripts/check-glyphs.py issues/008-india/issue-008-india-society.json
Needs fontTools with brotli (for woff2)."""
import json, os, re, sys
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = os.path.join(HERE, 'css', 'fonts.css')


def ranges(spec):
    out = []
    for part in spec.split(','):
        part = part.strip().upper().replace('U+', '')
        if not part:
            continue
        a, _, b = part.partition('-')
        out.append((int(a, 16), int(b or a, 16)))
    return out


def faces():
    css = open(CSS, encoding='utf-8').read()
    fam = {}
    for block in re.findall(r'@font-face\s*{(.*?)}', css, re.S):
        name = re.search(r"font-family:\s*'([^']+)'", block).group(1)
        style = re.search(r'font-style:\s*(\w+)', block).group(1)
        url = re.search(r"url\('\.\./([^']+)'\)", block).group(1)
        ur = re.search(r'unicode-range:\s*([^;]+);', block)
        rng = ranges(ur.group(1)) if ur else [(0, 0x10FFFF)]
        cmap = set(TTFont(os.path.join(HERE, url)).getBestCmap().keys())
        fam.setdefault((name, style), []).append((rng, cmap))
    return fam


FACES = faces()


def prints(family, style, ch):
    c = ord(ch)
    for rng, cmap in FACES.get((family, style), []):
        if any(a <= c <= b for a, b in rng) and c in cmap:
            return True
    return False


BODY = [('Newsreader', 'normal'), ('Newsreader', 'italic')]
FIELDS = {
    'headline': {'text': [('Fraunces', 'normal')]},
    'stat': {'number': [('Fraunces', 'normal')], 'unit': BODY, 'label': [('Oswald', 'normal')]},
    'kicker': {'text': [('Oswald', 'normal')]},
    'sectionhead': {'text': [('Oswald', 'normal')], 'sub': BODY},
    'image': {'caption': BODY, 'credit': [('Oswald', 'normal')]},
    'pullquote': {'text': BODY, 'attribution': [('Oswald', 'normal')]},
}
UPPER = {('kicker', 'text'), ('sectionhead', 'text'), ('image', 'credit'), ('stat', 'label'), ('pullquote', 'attribution')}
SKIP = {'id', 'type', 'img', 'src', 'fit', 'treatment', 'color', 'style', 'orientation', 'fill', 'border', 'borderColor',
        'font', 'align', 'frame', 'pattern', 'shape', 'edition', 'rule'}


# The Poster design (Issue 009 on): each block names its own role
ROLES = {'headline': [('WP Poster', 'normal')], 'body': [('WP Read', 'normal')], 'label': [('WP Label', 'normal')], 'deck': [('WP Deck', 'normal'), ('WP Deck', 'italic')]}


def poster(issue):
    bad = 0
    for pi, page in enumerate(issue['pages'], 1):
        for b in page.get('blocks', []):
            t = b.get('type')
            fields = {'headline': ['text'], 'deck': ['text'], 'body': ['text'], 'kicker': ['text'], 'folio': ['left', 'center', 'right'], 'image': ['caption', 'credit'], 'masthead': ['left', 'right', 'tagline']}.get(t, [])
            role = b.get('font') if t in ('headline', 'deck', 'body', 'kicker') else 'body' if t == 'image' else 'label'
            for k in fields:
                for i, ch in enumerate(b.get(k) or ''):
                    if ord(ch) < 32:
                        continue
                    miss = [f'{f} {st}' for f, st in ROLES[role] if not prints(f, st, ch)]
                    if miss:
                        bad += 1
                        print(f"GLYPH p{pi} {t}.{k}: {ch!r} U+{ord(ch):04X} not in {', '.join(miss)} … {b[k][max(0, i - 25):i + 15]!r} …")
    print(f'glyphs: {bad} character(s) the paper\'s fonts cannot print')
    return 1 if bad else 0


def main(path):
    issue = json.load(open(path, encoding='utf-8'))
    if issue.get('design') == 'poster':
        return poster(issue)
    bad = 0
    for pi, page in enumerate(issue['pages'], 1):
        for b in page.get('blocks', []):
            t = b.get('type')
            for k, v in b.items():
                if k in SKIP or not isinstance(v, str) or not v:
                    continue
                need = FIELDS.get(t, {}).get(k, BODY)
                text = v.upper() if (t, k) in UPPER else v
                for i, ch in enumerate(text):
                    if ch in '\n\t' or ord(ch) < 32:
                        continue
                    miss = [f'{f} {s}' for f, s in need if not prints(f, s, ch)]
                    if miss:
                        bad += 1
                        ctx = v[max(0, i - 25):i + 15].replace('\n', ' ')
                        print(f'GLYPH p{pi} {t}.{k}: {ch!r} U+{ord(ch):04X} not in {", ".join(miss)} … {ctx} …')
    print(f'glyphs: {bad} character(s) the paper\'s fonts cannot print')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
