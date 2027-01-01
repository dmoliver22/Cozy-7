"""Which words of a headline are missing from its story? python3 -I scripts/headline-words.py issues/006-italy/issue-006-italy-poster.json
For every headline of 17 points or more: the words of four letters and more that stand nowhere in the running text of the same page (or, on page 1, of any page).
A word that is missing is not always a mistake, but each one is looked at: a reader who came for the haylofts must find the haylofts."""
import json, re, sys
STOP = set('about after again also another because before both came come could does down each even every find first from have hers himself herself into just like made make many more most much nobody once only other over said same says see some somebody such take than that their theirs them then there these they thing things this those though three through under until upon very want wanted were what when where which while whose will with would your yours'.split())
stem = lambda w: re.sub(r'(ies|ied|ing|ed|es|s|d|y|e)$', '', w)
words = lambda t: re.findall(r"[a-zà-ž]+", re.sub(r'\[/?\w+\]', '', t).lower().replace('’s', ''))
pages = json.load(open(sys.argv[1]))['pages']
body = [' '.join(b.get('text') or '' for b in p['blocks'] if b['type'] in ('body', 'deck')) for p in pages]
for i, p in enumerate(pages):
    have = {stem(w) for w in words(' '.join(body) if i == 0 else body[i] + (body[i + 1] if i == 7 else body[i - 1] if i == 8 else ''))}
    for b in p['blocks']:
        if b['type'] != 'headline' or (b.get('size') or 99) < 17: continue
        miss = [w for w in dict.fromkeys(words(b['text'])) if len(w) > 3 and w not in STOP and stem(w) not in have]
        if miss: print(f"p{i + 1}: {', '.join(miss)}   <- {' '.join(b['text'].split())}")
