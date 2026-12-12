/* Page templates. Positions are described for a broadsheet inner area and scaled to the live format. */
window.WP = window.WP || {};
(function (WP) {
  'use strict';

  const SECTIONS = {
    'STRANGE BUT TRUE': 'Extraordinary, unusual and surprising real events',
    'HISTORY': 'Remarkable events, forgotten people and extraordinary episodes from the past',
    'SCIENCE & DISCOVERY': 'Breakthroughs, inventions, archaeology and unusual research',
    'THE NATURAL WORLD': 'Astonishing animals, landscapes and natural phenomena',
    'PEOPLE': 'Real individuals with unforgettable stories',
    'CULTURE & EVERYDAY LIFE': 'Traditions, celebrations, food, language and daily life',
    'GAMES & ACTIVITIES': 'Traditional games, quizzes and challenges from {destination}',
    'NEXT MONTH': 'Where in the world are we going next?'
  };
  WP.SECTIONS = SECTIONS;

  /** Helper that converts a broadsheet-based layout (inner 312 × 455 mm) to the live grid. */
  function layout(issue) {
    // Templates are drawn on a six-column grid. If the issue uses another column count, the same six-column
    // geometry is laid over the live inner width, so every block still lands inside the safe margins.
    const g = WP.grid(Object.assign({}, issue, { columns: 6 }));
    const vy = g.innerH / 455, sx = g.inner / 312;
    const mk = (type, x, y, w, h, props) => {
      const b = WP.newBlock(type, issue, props || {});
      b.x = WP.round(x, 0.1); b.y = WP.round(g.m + y * vy, 0.1); b.w = WP.round(w, 0.1); b.h = WP.round(h * vy, 0.1);
      ['size', 'titleSize', 'captionSize'].forEach((k) => { if (typeof b[k] === 'number' && sx !== 1) b[k] = WP.round(b[k] * sx, 0.5); });
      return b;
    };
    return { g, mk, X: g.x, W: g.w, m: g.m, inner: g.inner, s: sx, issue };
  }

  const folio = (L) => L.mk('folio', L.m, 0, L.inner, 7);
  const section = (L, name, y, hint) => L.mk('sectionhead', L.m, y, L.inner, 15, { text: name, sub: SECTIONS[name] || '', style: WP.sectionStyle(L.issue, hint) });

  const T = {};

  T.front = {
    name: 'Front page', desc: 'Masthead, the single most astonishing story with a big picture, a second story and an "inside this issue" panel.',
    build(issue) {
      const L = layout(issue); const { mk, X, W, m, inner } = L;
      const blocks = [];
      blocks.push(mk('masthead', m, 0, inner, 54, { titleSize: 78 }));
      blocks.push(mk('kicker', m, 58, W(4), 7, { text: 'THE MOST ASTONISHING TRUE STORY IN THIS ISSUE', style: 'plain' }));
      blocks.push(mk('headline', m, 66, inner, 40, { text: 'Headline of the story people will tell their friends about', size: 56 }));
      blocks.push(mk('deck', m, 108, inner, 15, { size: 15 }));
      blocks.push(mk('image', m, 126, W(4), 160));
      blocks.push(mk('dateline', X(4), 126, W(2), 8));
      blocks.push(mk('body', X(4), 136, W(2), 150, { columns: 2, size: 9.5, dropcap: true }));
      blocks.push(mk('rule', m, 292, inner, 1, { thickness: 0.6 }));
      blocks.push(mk('kicker', m, 296, W(4), 7, { text: 'ALSO IN THIS ISSUE' }));
      blocks.push(mk('headline', m, 304, W(4), 24, { text: 'A second extraordinary story earns its place on the front', size: 28 }));
      blocks.push(mk('dateline', m, 330, W(2), 8, { place: 'OSAKA, JAPAN', date: '1970' }));
      blocks.push(mk('body', m, 340, W(4), 115, { columns: 4, dropcap: false, size: 9.25 }));
      blocks.push(mk('box', X(4), 296, W(2), 159));
      blocks.push(mk('kicker', X(4) + 4, 302, W(2) - 8, 8, { text: 'INSIDE THIS ISSUE', color: 'ink' }));
      blocks.push(mk('body', X(4) + 4, 314, W(2) - 8, 136, { columns: 1, dropcap: false, indent: false, justify: false, size: 10, leading: 1.6, text: 'Strange but True · page 3\nHistory · page 4\nScience & Discovery · page 6\nThe illustrated map · pages 8–9\nPeople · page 10\nCulture & Everyday Life · page 12\nThe Natural World · page 13\nGames & Activities · page 15\nNext month · page 16' }));
      return blocks;
    }
  };

  T.lead = {
    name: 'Lead story', desc: 'Section head, one long story with a picture, a pull quote and a big number.',
    build(issue, o) {
      const L = layout(issue); const { mk, X, W, m, inner } = L; const sec = (o && o.section) || 'HISTORY';
      return [
        folio(L), section(L, sec, 11),
        mk('headline', m, 30, inner, 32, { text: 'A headline that makes the reader stop and ask: wait, that really happened?', size: 44 }),
        mk('deck', m, 64, W(4), 14),
        mk('dateline', X(4), 64, W(2), 8, { align: 'right', style: 'bar' }),
        mk('byline', m, 80, W(3), 6),
        mk('image', X(3), 89, W(3), 118),
        mk('body', m, 89, W(3), 118, { columns: 3, size: 9.5 }),
        mk('body', m, 212, W(4), 243, { columns: 4, dropcap: false, size: 9.5 }),
        mk('pullquote', X(4), 212, W(2), 55),
        mk('stat', X(4), 275, W(2), 40),
        mk('image', X(4), 322, W(2), 133)
      ];
    }
  };

  T.two = {
    name: 'Two stories', desc: 'Two medium stories stacked, each with its own picture.',
    build(issue, o) {
      const L = layout(issue); const { mk, X, W, m, inner } = L; const sec = (o && o.section) || 'SCIENCE & DISCOVERY';
      return [
        folio(L), section(L, sec, 11),
        mk('kicker', m, 31, W(4), 7, { text: sec }),
        mk('headline', m, 39, W(4), 28, { text: 'First story headline, two lines long', size: 34 }),
        mk('dateline', m, 69, W(2), 8),
        mk('image', X(4), 31, W(2), 100),
        mk('body', m, 80, W(4), 148, { columns: 4, size: 9.5 }),
        mk('body', X(4), 134, W(2), 94, { columns: 2, dropcap: false, size: 9.5 }),
        mk('rule', m, 234, inner, 1, { thickness: 0.6 }),
        mk('image', m, 240, W(2), 110, { caption: 'Caption for the second story picture.' }),
        mk('kicker', X(2), 240, W(4), 7, { text: sec }),
        mk('headline', X(2), 248, W(4), 28, { text: 'Second story headline sits beside its picture', size: 32 }),
        mk('dateline', X(2), 278, W(2), 8, { place: 'KYOTO, JAPAN', date: 'CIRCA 1600' }),
        mk('body', X(2), 289, W(4), 166, { columns: 4, size: 9.5 }),
        mk('stat', m, 356, W(2), 40, { number: '47', unit: '', label: 'Prefectures in the country' }),
        mk('body', m, 400, W(2), 55, { columns: 1, dropcap: false, size: 9, text: 'A short sidebar note, a timeline, or a "did you know" fact belongs here.' })
      ];
    }
  };

  T.photo = {
    name: 'Photo feature', desc: 'A huge picture across the page with a story underneath.',
    build(issue, o) {
      const L = layout(issue); const { mk, X, W, m, inner } = L; const sec = (o && o.section) || 'THE NATURAL WORLD';
      return [
        folio(L), section(L, sec, 11, 'underline'),
        mk('image', m, 30, inner, 265, { caption: 'A caption that tells the reader exactly what they are looking at, where and when.' }),
        mk('headline', m, 300, W(4), 34, { text: 'The picture tells half the story. This headline tells the rest.', size: 40 }),
        mk('dateline', X(4), 300, W(2), 8, { align: 'right' }),
        mk('stat', X(4), 312, W(2), 36, { number: '110', unit: 'active', label: 'Volcanoes, about a tenth of the world total' }),
        mk('body', m, 340, W(4), 115, { columns: 4, size: 9.5 }),
        mk('pullquote', X(4), 352, W(2), 103, { style: 'bigquote', size: 16 })
      ];
    }
  };

  T.shorts = {
    name: 'Strange but True (short items)', desc: 'Six short, punchy items in two columns, each with its own date and place.',
    build(issue, o) {
      const L = layout(issue); const { mk, X, W, m, inner } = L; const sec = (o && o.section) || 'STRANGE BUT TRUE';
      const blocks = [folio(L), section(L, sec, 11, 'banner')];
      const places = [['HOKKAIDO, JAPAN', '1902'], ['TOKYO, JAPAN', '1998'], ['NAGASAKI, JAPAN', '1634'], ['NAGANO, JAPAN', '2014'], ['OKINAWA, JAPAN', '1945'], ['NARA, JAPAN', '752']];
      const colW = W(3), rowH = 140, top = 31;
      for (let i = 0; i < 6; i++) {
        const cx = i % 2 ? X(3) : m, cy = top + Math.floor(i / 2) * rowH;
        blocks.push(mk('dateline', cx, cy, colW, 8, { place: places[i][0], date: places[i][1], style: 'bar' }));
        blocks.push(mk('headline', cx, cy + 10, colW, 20, { text: `Short item ${i + 1}: a true story that sounds invented`, size: 22, weight: 700 }));
        blocks.push(mk('body', cx, cy + 32, colW, 100, { columns: 2, size: 9.25, dropcap: false, text: 'Each short item is 120 to 180 words: the surprising fact first, the evidence second, and one line on why it matters.\nIf a story is disputed or a legend, say so plainly in the text.' }));
      }
      blocks.push(mk('rule', X(3) - 2.5, 31, 1, 424, { orientation: 'v', thickness: 0.3 }));
      return blocks;
    }
  };

  T.people = {
    name: 'People profile', desc: 'A portrait, a strong headline and a long profile with a pull quote.',
    build(issue, o) {
      const L = layout(issue); const { mk, X, W, m, inner } = L; const sec = (o && o.section) || 'PEOPLE';
      return [
        folio(L), section(L, sec, 11),
        mk('image', m, 31, W(2), 128, { caption: 'Portrait caption with name, place and date.' }),
        mk('kicker', X(2), 31, W(4), 7, { text: 'A REMARKABLE LIFE' }),
        mk('headline', X(2), 39, W(4), 48, { text: 'The person history forgot, and why it should not have', size: 42 }),
        mk('deck', X(2), 89, W(4), 20, { size: 14 }),
        mk('dateline', X(2), 113, W(2), 8, { place: 'JAPAN', date: '1850 – 1920' }),
        mk('byline', X(4), 113, W(2), 8, { align: 'right' }),
        mk('pullquote', X(2), 125, W(4), 34, { style: 'rules', size: 16 }),
        mk('body', m, 166, inner, 289, { columns: 5, size: 9.5 })
      ];
    }
  };

  T.games = {
    name: 'Games & activities', desc: 'Word search, a quiz panel and the rules of a traditional game.',
    build(issue, o) {
      const L = layout(issue); const { mk, X, W, m, inner } = L; const sec = (o && o.section) || 'GAMES & ACTIVITIES';
      return [
        folio(L), section(L, sec, 11),
        mk('wordsearch', m, 31, W(3), 200),
        mk('box', X(3), 31, W(3), 200),
        mk('kicker', X(3) + 5, 37, W(3) - 10, 8, { text: 'THE {destination} QUIZ', color: 'ink' }),
        mk('body', X(3) + 5, 49, W(3) - 10, 176, { columns: 1, dropcap: false, indent: false, justify: false, size: 9.5, leading: 1.5, text: '1. Write ten questions that can all be answered from stories in this issue.\n2. Number them and leave room for the reader to write.\n3. Put the answers upside down at the foot of the page, or on the back page.\n4. Keep every answer verifiable.' }),
        mk('sectionhead', m, 238, inner, 12, { text: 'HOW TO PLAY: A TRADITIONAL GAME', sub: '', style: 'underline', size: 14, align: 'left' }),
        mk('image', m, 256, W(2), 100, { caption: 'Illustrate the board, pieces or playing area.' }),
        mk('body', X(2), 256, W(4), 100, { columns: 3, size: 9.5, dropcap: false, text: 'Describe where the game comes from and how it is played, step by step. Pick a game readers can actually try at home with paper, stones or cards.' }),
        mk('stat', m, 362, W(2), 40, { number: '2', unit: 'players', label: 'All you need to play' }),
        mk('body', X(2), 362, W(4), 93, { columns: 2, dropcap: false, size: 9.5, text: 'Answers to the quiz, a map challenge, or a "spot the difference" between two photographs can go here.' })
      ];
    }
  };

  T.back = {
    name: 'Back page', desc: 'Next month teaser, how to subscribe and collect every edition.',
    build(issue) {
      const L = layout(issue); const { mk, X, W, m, inner } = L;
      return [
        folio(L), section(L, 'NEXT MONTH', 11, 'banner'),
        mk('headline', m, 32, inner, 44, { text: 'Where in the world are we going next?', size: 58, align: 'center' }),
        mk('deck', m, 78, inner, 14, { align: 'center', text: 'Every month, {title} explores a different part of the world through its most extraordinary true stories.' }),
        mk('image', m, 98, inner, 210, { caption: 'A teasing picture of next month\'s destination, without giving the whole game away.' }),
        mk('box', m, 316, W(3), 139),
        mk('kicker', m + 5, 322, W(3) - 10, 8, { text: 'SUBSCRIBE', color: 'ink' }),
        mk('body', m + 5, 334, W(3) - 10, 116, { columns: 1, dropcap: false, indent: false, justify: false, size: 10, leading: 1.5, text: 'One country. One newspaper. A thousand unbelievable stories.\nA new destination arrives in your mailbox every month. Back issues of every destination stay available, so you can collect the whole world.\nYour website, price and ordering instructions go here.' }),
        mk('kicker', X(3), 316, W(3), 8, { text: 'COLLECT EVERY EDITION' }),
        mk('body', X(3), 328, W(3), 127, { columns: 2, dropcap: false, size: 9.5, text: 'List the destinations published so far, with issue numbers, and how to order them individually or as a bundle.\nRemind readers that every story in this paper was researched and sourced, and tell them how to write in with corrections or story tips.' })
      ];
    }
  };

  T.map = {
    name: 'Map spread (one half)', desc: 'The centre spread: one giant illustrated map of the country across two facing pages, with every place from this issue marked and listed. Apply it to the two middle pages (8 and 9 of 16), left half then right half.',
    build(issue, o) {
      const L = layout(issue); const { mk, X, W, m, inner } = L;
      const right = (o && o.half) === 'right';
      const blocks = [folio(L), section(L, 'THE ILLUSTRATED MAP', 11)];
      blocks.push(mk('image', m, 31, inner, 318, {
        placeholder: right ? 'Right half of the map' : 'Left half of the map',
        caption: right ? 'Right half of the centre-spread map: the two halves meet at the fold. Number every place that appears in this issue and list it in the key.' : 'Left half of the centre-spread map: place the right half on the next page so the drawing continues across the fold.',
        credit: 'MAP: ILLUSTRATOR / SOURCES', treatment: 'none', border: 0.25
      }));
      if (!right) {
        blocks.push(mk('kicker', m, 356, W(4), 8, { text: 'PLACES IN THIS ISSUE' }));
        blocks.push(mk('body', m, 366, W(4), 89, { columns: 2, dropcap: false, indent: false, justify: false, size: 9.5, leading: 1.45, text: '1. Tokyo · the great earthquake of 1923 · page 2\n2. Kyoto · the temple that burned twice · page 4\n3. Osaka · the world fair of 1970 · page 6\n4. Nagasaki · a Dutch island in a closed country · page 10\n5. Hokkaido · the drift ice · page 12\n6. Okinawa · the oldest people on earth · page 13\nNumber each place on the map to match this list.' }));
        blocks.push(mk('stat', X(4), 356, W(2), 44, { number: '6,852', unit: 'islands', label: 'Make up the country, only about 430 of them inhabited' }));
        blocks.push(mk('body', X(4), 404, W(2), 51, { columns: 1, dropcap: false, size: 9, text: 'Add scale, compass and a line or two on how the map was drawn: which historical maps it follows, and what was invented.' }));
      } else {
        blocks.push(mk('kicker', m, 356, W(2), 8, { text: 'KEY TO THE MAP' }));
        blocks.push(mk('body', m, 366, W(2), 89, { columns: 1, dropcap: false, indent: false, justify: false, size: 9.5, leading: 1.45, text: 'Mountains and volcanoes\nRailways, old and new\nSites of stories in this issue (numbered)\nPlaces mentioned in passing\nDraw the symbols beside each line.' }));
        blocks.push(mk('kicker', X(2), 356, W(4), 8, { text: 'HOW FAR, HOW HIGH, HOW OLD' }));
        blocks.push(mk('body', X(2), 366, W(4), 89, { columns: 3, dropcap: false, size: 9.5, text: 'Three short paragraphs of geography that readers can check against the map: the longest distance you can travel in a straight line, the highest point, and the oldest thing on the map.\nKeep every figure sourced.' }));
      }
      return blocks;
    }
  };

  T.blank = { name: 'Blank page', desc: 'Just a page header. Build your own layout.', build(issue) { const L = layout(issue); return [folio(L)]; } };

  WP.TEMPLATES = T;
  WP.applyTemplate = function (issue, pageIndex, key, opts) {
    const t = T[key]; if (!t) return;
    issue.pages[pageIndex].blocks = t.build(issue, opts || {});
  };
  WP.templateOptions = function (key, section, pageIndex, issue) {
    if (key !== 'map') return { section };
    const n = issue ? issue.pages.length : 0;
    return { half: n && pageIndex === Math.floor(n / 2) ? 'right' : 'left' };
  };

  /** The default 16-page issue. */
  WP.DEFAULT_PLAN = [
    ['front'], ['lead', 'HISTORY'], ['shorts', 'STRANGE BUT TRUE'], ['two', 'HISTORY'],
    ['photo', 'THE NATURAL WORLD'], ['lead', 'SCIENCE & DISCOVERY'], ['two', 'SCIENCE & DISCOVERY'], ['map', 'left'],
    ['map', 'right'], ['people', 'PEOPLE'], ['photo', 'CULTURE & EVERYDAY LIFE'], ['lead', 'CULTURE & EVERYDAY LIFE'],
    ['lead', 'THE NATURAL WORLD'], ['shorts', 'STRANGE BUT TRUE'], ['games', 'GAMES & ACTIVITIES'], ['back']
  ];
  WP.buildDefaultIssue = function (format, design) {
    const issue = WP.defaultIssue(format, design);
    WP.DEFAULT_PLAN.forEach(([key, arg]) => {
      issue.pages.push({ id: WP.uid(), blocks: [] });
      WP.applyTemplate(issue, issue.pages.length - 1, key, key === 'map' ? { half: arg } : { section: arg });
    });
    return issue;
  };
})(window.WP);
