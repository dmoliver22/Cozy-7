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

  WP.DESIGNS = {
    expedition: {
      key: 'expedition', order: 1,
      name: 'Expedition', line: 'An explorer’s field newspaper: vintage discovery meets modern editorial design',
      desc: 'A 1920s broadsheet reimagined. A Didone nameplate between double rules, tall dramatic condensed headlines, small ornaments, letterspaced capitals for every date and place, and pictures treated as black-and-white engravings with a fine plate line. Black ink on lightly textured newsprint with one signature colour per country.',
      fonts: { masthead: PLAYFAIR, headline: XCOND, deck: PLAYFAIR, body: PTSERIF, label: OSWALD, blackletter: BLACKLETTER },
      fontNames: { masthead: 'Playfair Display', headline: 'Noto Serif Display Condensed', deck: 'Playfair Display', body: 'PT Serif', label: 'Oswald', blackletter: 'UnifrakturCook' },
      weights: [['700', 'Bold'], ['900', 'Black']],
      vars: { '--f-mast': PLAYFAIR, '--f-head': XCOND, '--f-deck': PLAYFAIR, '--f-body': PTSERIF, '--f-label': OSWALD, '--f-drop': PLAYFAIR, '--f-stat': PLAYFAIR, '--paper': '#f3efe6' },
      smallcaps: false,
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
      key: 'fieldnotes', order: 2,
      name: 'Field Notes', line: 'A classic broadsheet with one bold colour per country, illustrated like an explorer’s field notes',
      desc: 'A strict column grid under a traditional Caslon nameplate with an edition line. Big, bold condensed headlines, small-caps date and place lines, and the country’s colour used as solid mid-century poster shapes: section tabs, labels and duotone pictures. Plain newsprint, black ink, no printed tint.',
      fonts: { masthead: CASLON, headline: FRANK, deck: NOTICIA, body: NOTICIA, label: OSWALD, blackletter: BLACKLETTER },
      fontNames: { masthead: 'Libre Caslon', headline: 'Frank Ruhl Libre', deck: 'Noticia Text', body: 'Noticia Text', label: 'Oswald', blackletter: 'UnifrakturCook' },
      weights: [['700', 'Bold'], ['900', 'Black']],
      vars: { '--f-mast': CASLON, '--f-head': FRANK, '--f-deck': NOTICIA, '--f-body': NOTICIA, '--f-label': OSWALD, '--f-drop': FRANK, '--f-stat': FRANK, '--paper': '#f5f2ec' },
      smallcaps: true, // labels, credits and ears are set in small capitals, so shouting capitals are title-cased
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
    }
  };
  WP.DESIGN_LIST = Object.values(WP.DESIGNS).sort((a, b) => a.order - b.order);
  WP.DEFAULT_DESIGN = 'expedition';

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
