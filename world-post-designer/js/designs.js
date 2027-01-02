/* The two visual designs of The World Post.
   A design chooses the typeface for each role, the default style of every block type and a few page-wide
   details (rules, ornaments, the paper tint shown on screen). Blocks store roles ('headline', 'body'…),
   never typeface names, so an issue can switch design in one step and keep its layout. */
window.WP = window.WP || {};
(function (WP) {
  'use strict';
  const PLAYFAIR = "'Playfair Display', Georgia, 'Times New Roman', serif";
  const XCOND = "'Noto Serif Display ExtraCondensed', 'Playfair Display', Georgia, serif";
  const PTSERIF = "'PT Serif', Georgia, 'Times New Roman', serif";
  const OSWALD = "'Oswald', 'Arial Narrow', Arial, sans-serif";
  const CASLON = "'Libre Caslon Text', 'Playfair Display', Georgia, serif";
  const FRANK = "'Frank Ruhl Libre', 'Playfair Display', Georgia, serif";
  const NOTICIA = "'Noticia Text', 'PT Serif', Georgia, serif";
  const BLACKLETTER = "'UnifrakturCook', 'Old English Text MT', serif";
  const FRAUNCES = "'Fraunces', 'Playfair Display', Georgia, serif";
  const NEWSREADER = "'Newsreader', 'PT Serif', Georgia, serif";
  const POSTER = "'WP Poster', 'Noto Serif Display ExtraCondensed', Georgia, serif";
  const READ = "'WP Read', 'Newsreader', Georgia, serif";
  const DECK = "'WP Deck', 'Newsreader', Georgia, serif";
  const LABEL = "'WP Label', Arial, sans-serif";
  // A faint paper grain for the screen preview of the textured designs. Never printed.
  const GRAIN = "url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='g'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0.30 0 0 0 0 0.26 0 0 0 0 0.20 0 0 0 0.10 0'/></filter><rect width='100%25' height='100%25' filter='url(%23g)'/></svg>\")";

  WP.DESIGNS = {
    poster: {
      key: 'poster', order: 0,
      name: 'Poster', line: 'The house design from Issue 009. Every page is a poster first and a story second',
      desc: 'One story, one picture and one line to a page. Tall condensed headlines fitted to the full width of the sheet, black, red and white pages that take turns, and a masthead whose last word is the country. A thin line at the head of each page says how long the story takes and how it feels.',
      fonts: { masthead: POSTER, headline: POSTER, deck: DECK, body: READ, label: LABEL, blackletter: BLACKLETTER },
      fontNames: { masthead: 'Noto Serif Display Condensed', headline: 'Noto Serif Display Condensed', deck: 'Newsreader Display', body: 'Newsreader', label: 'Schibsted Grotesk', blackletter: 'UnifrakturCook' },
      weights: [['400', 'Regular'], ['700', 'Bold'], ['800', 'Extra bold']],
      load: ["400 20px 'WP Poster'", "700 20px 'WP Poster'", "800 20px 'WP Poster'"],
      vars: { '--f-mast': POSTER, '--f-head': POSTER, '--f-deck': DECK, '--f-body': READ, '--f-label': LABEL, '--f-drop': POSTER, '--f-stat': POSTER, '--paper': '#f6f3ec', '--paper-grain': GRAIN },
      smallcaps: false, front: 'monumental', map: 'spread',
      sectionStyles: { default: 'underline', banner: 'banner', underline: 'underline' },
      blocks: {
        masthead: { style: 'poster', title: 'The World Post', titleSize: 110, left: 'Issue {issueN}. True stories you will not have heard, from one country at a time', right: '', tagline: '' },
        sectionhead: { style: 'underline', font: 'label', color: 'ink' },
        folio: { style: 'poster', rule: 'top', left: 'The World Post', center: '', right: '{Destination} {page}', size: 8.4 },
        headline: { font: 'headline', weight: 700, leading: 0.92, fit: true },
        deck: { font: 'deck', italic: true, size: 20, leading: 1.2 },
        kicker: { style: 'plain', font: 'label' },
        dateline: { style: 'plain' },
        byline: { font: 'label' },
        body: { font: 'body', size: 11.5, leading: 1.3, dropcap: false, justify: false, indent: true, gutter: 7 },
        pullquote: { style: 'rules', font: 'headline' },
        stat: { color: 'accent' },
        image: { treatment: 'none', border: 0, showCaption: false },
        box: { fill: '#141211', frame: 'none', shape: 'rect' },
        edition: { color: 'accent', font: 'label', style: 'inline' }
      }
    },
    expedition: {
      key: 'expedition', order: 2,
      name: 'Expedition', line: 'An explorer’s field newspaper: vintage discovery meets modern editorial design',
      desc: 'A 1920s broadsheet reimagined. A Didone nameplate between double rules, tall dramatic condensed headlines, small ornaments, letterspaced capitals for every date and place, and pictures treated as black-and-white engravings with a fine plate line. Black ink on lightly textured newsprint with one signature colour per country.',
      fonts: { masthead: PLAYFAIR, headline: XCOND, deck: PLAYFAIR, body: PTSERIF, label: OSWALD, blackletter: BLACKLETTER },
      fontNames: { masthead: 'Playfair Display', headline: 'Noto Serif Display Condensed', deck: 'Playfair Display', body: 'PT Serif', label: 'Oswald', blackletter: 'UnifrakturCook' },
      weights: [['700', 'Bold'], ['900', 'Black']],
      vars: { '--f-mast': PLAYFAIR, '--f-head': XCOND, '--f-deck': PLAYFAIR, '--f-body': PTSERIF, '--f-label': OSWALD, '--f-drop': PLAYFAIR, '--f-stat': PLAYFAIR, '--paper': '#f3efe6', '--paper-grain': GRAIN },
      smallcaps: false, front: 'classic', map: 'spread',
      sectionStyles: { default: 'ornament', banner: 'banner', underline: 'underline' },
      blocks: {
        masthead: { style: 'classic', titleSize: 78, left: 'ISSUE NO. {issue} · {destination}', right: '{date} · {price}' },
        sectionhead: { style: 'ornament', font: 'label', color: 'ink' },
        folio: { style: 'caps', rule: 'bottom' },
        headline: { font: 'headline', weight: 900, leading: 0.96 },
        deck: { font: 'deck', italic: true, size: 14 },
        kicker: { style: 'rule', font: 'label' },
        dateline: { style: 'bar' },
        byline: { font: 'label' },
        body: { font: 'body', size: 9.5, leading: 1.32 },
        pullquote: { style: 'rules', font: 'deck' },
        stat: { color: 'accent' },
        image: { treatment: 'engraving', border: 0.25 },
        box: { fill: '#efe8d8', frame: 'double', shape: 'rect' }
      }
    },
    fieldnotes: {
      key: 'fieldnotes', order: 3,
      name: 'Field Notes', line: 'A classic broadsheet with one bold colour per country, illustrated like an explorer’s field notes',
      desc: 'A strict column grid under a traditional Caslon nameplate with an edition line. Big, bold condensed headlines, small-caps date and place lines, and the country’s colour used as solid mid-century poster shapes: section tabs, labels and duotone pictures. Plain newsprint, black ink, no printed tint.',
      fonts: { masthead: CASLON, headline: FRANK, deck: NOTICIA, body: NOTICIA, label: OSWALD, blackletter: BLACKLETTER },
      fontNames: { masthead: 'Libre Caslon', headline: 'Frank Ruhl Libre', deck: 'Noticia Text', body: 'Noticia Text', label: 'Oswald', blackletter: 'UnifrakturCook' },
      weights: [['700', 'Bold'], ['900', 'Black']],
      vars: { '--f-mast': CASLON, '--f-head': FRANK, '--f-deck': NOTICIA, '--f-body': NOTICIA, '--f-label': OSWALD, '--f-drop': FRANK, '--f-stat': FRANK, '--paper': '#f5f2ec', '--paper-grain': 'none' },
      smallcaps: true, // labels, credits and ears are set in small capitals, so shouting capitals are title-cased
      front: 'classic', map: 'spread',
      sectionStyles: { default: 'tab', banner: 'banner', underline: 'tab' },
      blocks: {
        masthead: { style: 'edition', titleSize: 74, left: '{date}', right: '{price}' },
        sectionhead: { style: 'tab', font: 'label', color: 'accent' },
        folio: { style: 'smallcaps', rule: 'top' },
        headline: { font: 'headline', weight: 900, leading: 1.0 },
        deck: { font: 'deck', italic: false, size: 13 },
        kicker: { style: 'tab', font: 'label' },
        dateline: { style: 'smallcaps' },
        byline: { font: 'body' },
        body: { font: 'body', size: 9.25, leading: 1.3 },
        pullquote: { style: 'bigquote', font: 'headline' },
        stat: { color: 'accent' },
        image: { treatment: 'none', border: 0 },
        box: { fill: '#ecebe4', frame: 'none', shape: 'rect' }
      }
    },
    society: {
      key: 'society', order: 1,
      name: 'Society', line: 'The house design. A modern explorer\u2019s newspaper: historic in spirit, iconic in execution',
      desc: 'The newspaper of an imaginary exploration society, designed by a contemporary editorial studio. An oversized soft-serif wordmark, monumental headlines with generous white space, and a big edition number (01 \u2014 JAPAN) on every front page. The colour is used in large graphic elements, pictures are black-ink engravings, and the paper is lightly textured on screen. Half classic authority, a third explorer\u2019s wonder, a fifth bold contemporary design.',
      fonts: { masthead: FRAUNCES, headline: FRAUNCES, deck: NEWSREADER, body: NEWSREADER, label: OSWALD, blackletter: BLACKLETTER },
      fontNames: { masthead: 'Fraunces', headline: 'Fraunces', deck: 'Newsreader', body: 'Newsreader', label: 'Oswald', blackletter: 'UnifrakturCook' },
      weights: [['700', 'Bold'], ['900', 'Black']],
      vars: { '--f-mast': FRAUNCES, '--f-head': FRAUNCES, '--f-deck': NEWSREADER, '--f-body': NEWSREADER, '--f-label': OSWALD, '--f-drop': FRAUNCES, '--f-stat': FRAUNCES, '--paper': '#f3efe6', '--paper-grain': GRAIN },
      smallcaps: false, front: 'monumental', map: 'spread',
      sectionStyles: { default: 'underline', banner: 'banner', underline: 'underline' },
      blocks: {
        masthead: { style: 'wordmark', titleSize: 96, left: 'ISSUE NO. {issue} · {destination}', right: '{date} · {price}' },
        sectionhead: { style: 'underline', font: 'label', color: 'accent' },
        folio: { style: 'caps', rule: 'bottom' },
        headline: { font: 'headline', weight: 900, leading: 0.94 },
        deck: { font: 'deck', italic: true, size: 14 },
        kicker: { style: 'rule', font: 'label' },
        dateline: { style: 'tag' },
        byline: { font: 'label' },
        body: { font: 'body', size: 9.5, leading: 1.34 },
        pullquote: { style: 'box', font: 'headline' },
        stat: { color: 'accent' },
        image: { treatment: 'engraving', border: 0 },
        box: { fill: '#f1ede4', frame: 'none', shape: 'rect' },
        edition: { color: 'accent', font: 'label', style: 'inline' }
      }
    },
    headline: {
      key: 'headline', order: 4,
      name: 'Headline', line: 'A classic broadsheet whose front page is one giant sentence, with a pull-out wall map in the middle',
      desc: 'Version two of the Field Notes identity, with two signatures: the front page is a single \u201cwait, that happened?\u201d sentence filling half the page in huge condensed black type, over a short opening paragraph and one small drawing; and the centre spread is a pull-out wall map in a format that stays the same from issue to issue. Caslon nameplate with an edition line, small-caps date and place lines, plain newsprint and one colour per country. An optional accent band across the top of the front page is a template of its own.',
      fonts: { masthead: CASLON, headline: XCOND, deck: NOTICIA, body: NOTICIA, label: OSWALD, blackletter: BLACKLETTER },
      fontNames: { masthead: 'Libre Caslon', headline: 'Noto Serif Display Condensed', deck: 'Noticia Text', body: 'Noticia Text', label: 'Oswald', blackletter: 'UnifrakturCook' },
      weights: [['700', 'Bold'], ['900', 'Black']],
      vars: { '--f-mast': CASLON, '--f-head': XCOND, '--f-deck': NOTICIA, '--f-body': NOTICIA, '--f-label': OSWALD, '--f-drop': XCOND, '--f-stat': XCOND, '--paper': '#f5f2ec', '--paper-grain': 'none' },
      smallcaps: true, front: 'sentence', map: 'wallmap',
      sectionStyles: { default: 'rules', banner: 'banner', underline: 'underline' },
      blocks: {
        masthead: { style: 'edition', titleSize: 74, left: '{date}', right: '{price}' },
        sectionhead: { style: 'rules', font: 'label', color: 'ink' },
        folio: { style: 'smallcaps', rule: 'top' },
        headline: { font: 'headline', weight: 900, leading: 0.94 },
        deck: { font: 'deck', italic: false, size: 13 },
        kicker: { style: 'rule', font: 'label' },
        dateline: { style: 'smallcaps' },
        byline: { font: 'body' },
        body: { font: 'body', size: 9.25, leading: 1.3 },
        pullquote: { style: 'rules', font: 'headline' },
        stat: { color: 'accent' },
        image: { treatment: 'none', border: 0 },
        box: { fill: '#ecebe4', frame: 'none', shape: 'rect' },
        edition: { color: 'accent', font: 'headline', style: 'inline' }
      }
    }
  };
  WP.DESIGN_LIST = Object.values(WP.DESIGNS).sort((a, b) => a.order - b.order);
  WP.DEFAULT_DESIGN = 'poster'; // the house design since Issue 009; Society (004 to 008) and the older three are kept

  WP.designOf = (issue) => WP.DESIGNS[issue && issue.design] || WP.DESIGNS[WP.DEFAULT_DESIGN];

  /** Typeface stack for a role ('headline', 'body', 'label', 'deck', 'masthead', 'blackletter') in this issue's design. */
  WP.fontOf = function (role, issue) {
    const d = WP.designOf(issue);
    if (role && d.fonts[role]) return d.fonts[role];
    if (WP.FONTS[role]) return WP.FONTS[role].stack;
    return role || d.fonts.body;
  };
  WP.FONT_ROLES = [['headline', 'Headline face'], ['deck', 'Deck face'], ['body', 'Body face'], ['label', 'Label face'], ['masthead', 'Masthead face'], ['blackletter', 'Blackletter']];
  WP.fontOptions = (issue) => { const d = WP.designOf(issue); return WP.FONT_ROLES.map(([k, l]) => [k, `${l} · ${d.fontNames[k] || k}`]); };
  WP.headWeights = (issue) => WP.designOf(issue).weights;
  WP.sectionStyle = (issue, hint) => { const d = WP.designOf(issue); return d.sectionStyles[hint || 'default'] || d.sectionStyles.default; };

  /** CSS custom properties that carry the design into the page styles. */
  WP.designVars = function (issue) {
    const d = WP.designOf(issue);
    return Object.entries(d.vars).map(([k, v]) => `${k}:${v}`).join(';') + `;--accent:${issue.accent || '#B5121B'}`;
  };

  /** Switch an issue to another design. Block settings that still hold the old design's default move to the
      new design's default; anything the user changed by hand is left alone. */
  WP.applyDesign = function (issue, key) {
    const to = WP.DESIGNS[key]; if (!to) return issue;
    const from = WP.designOf(issue);
    if (from.key === to.key) { issue.design = key; return issue; }
    const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
    issue.pages.forEach((p) => p.blocks.forEach((b) => {
      const def = WP.BLOCKS[b.type]; if (!def) return;
      const fb = from.blocks[b.type] || {}, tb = to.blocks[b.type] || {};
      new Set([...Object.keys(fb), ...Object.keys(tb)]).forEach((k) => {
        const was = k in fb ? fb[k] : def.defaults[k];
        const next = k in tb ? tb[k] : def.defaults[k];
        if (same(b[k], was)) b[k] = WP.deepClone(next);
      });
      if (b.type === 'sectionhead') {
        const hint = Object.keys(from.sectionStyles).find((h) => from.sectionStyles[h] === b.style);
        if (hint) b.style = to.sectionStyles[hint];
      }
    }));
    issue.design = key;
    return issue;
  };
})(window.WP);
