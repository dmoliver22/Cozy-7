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
    // Sample datelines and the map figure follow the planned edition; a destination of your own gets neutral text.
    const ed = WP.editionOf ? WP.editionOf(issue) : null, dest = String(issue.destination || '').toUpperCase() || 'THE COUNTRY';
    const places = (ed && ed.places) || [dest];
    const P = (i) => { const pl = String(places[i % places.length]).toUpperCase(); return pl === dest ? dest : `${pl}, ${dest}`; };
    const stat = (ed && ed.stat) || { number: '1,234', unit: 'units', label: 'Replace with one astonishing figure about this country' };
    const placeList = (pages) => places.slice(0, 6).map((pl, i) => `${i + 1}. ${pl} · the story on page ${pages[i % pages.length]}`).join('\n') + '\nNumber each place on the map to match this list.';
    const mk = (type, x, y, w, h, props) => {
      const b = WP.newBlock(type, issue, props || {});
      if (type === 'dateline' && !(props && props.place)) b.place = P(0);
      b.x = WP.round(x, 0.1); b.y = WP.round(g.m + y * vy, 0.1); b.w = WP.round(w, 0.1); b.h = WP.round(h * vy, 0.1);
      ['size', 'titleSize', 'captionSize'].forEach((k) => { if (typeof b[k] === 'number' && sx !== 1) b[k] = WP.round(b[k] * sx, 0.5); });
      if (sx < 1) { // never scale reading text below what prints legibly on newsprint
        if (type === 'body') b.size = Math.max(8, b.size);
        if (type === 'image') b.captionSize = Math.max(6.5, b.captionSize);
      }
      return b;
    };
    return { g, mk, X: g.x, W: g.w, m: g.m, inner: g.inner, s: sx, issue, places, P, stat, placeList };
  }

  const folio = (L) => L.mk('folio', L.m, 0, L.inner, 7);
  const section = (L, name, y, hint) => L.mk('sectionhead', L.m, y, L.inner, 15, { text: name, sub: SECTIONS[name] || '', style: WP.sectionStyle(L.issue, hint) });

  const T = {};

  const INSIDE = 'Strange but True · page 3\nHistory · page 4\nScience & Discovery · page 6\nThe illustrated map · pages 8–9\nPeople · page 10\nCulture & Everyday Life · page 12\nThe Natural World · page 13\nGames & Activities · page 15\nNext month · page 16';

  /* Front pages differ by design: 'classic' (Expedition, Field Notes), 'monumental' (Society) and 'sentence' (Headline). */
  function frontClassic(issue) {
      const L = layout(issue); const { mk, X, W, m, inner } = L;
      const blocks = [];
      blocks.push(mk('masthead', m, 0, inner, 54));
      blocks.push(mk('kicker', m, 58, W(4), 7, { text: 'THE MOST ASTONISHING TRUE STORY IN THIS ISSUE', style: 'plain' }));
      blocks.push(mk('headline', m, 66, inner, 40, { text: 'Headline of the story people will tell their friends about', size: 56 }));
      blocks.push(mk('deck', m, 108, inner, 15, { size: 15 }));
      blocks.push(mk('image', m, 126, W(4), 160));
      blocks.push(mk('dateline', X(4), 126, W(2), 8));
      blocks.push(mk('body', X(4), 136, W(2), 150, { columns: 2, size: 9.5, dropcap: true }));
      blocks.push(mk('rule', m, 292, inner, 1, { thickness: 0.6 }));
      blocks.push(mk('kicker', m, 296, W(4), 7, { text: 'ALSO IN THIS ISSUE' }));
      blocks.push(mk('headline', m, 304, W(4), 24, { text: 'A second extraordinary story earns its place on the front', size: 28 }));
      blocks.push(mk('dateline', m, 330, W(2), 8, { place: L.P(2), date: '1970' }));
      blocks.push(mk('body', m, 340, W(4), 115, { columns: 4, dropcap: false, size: 9.25 }));
      blocks.push(mk('box', X(4), 296, W(2), 159));
      blocks.push(mk('kicker', X(4) + 4, 302, W(2) - 8, 8, { text: 'INSIDE THIS ISSUE', color: 'ink' }));
      blocks.push(mk('body', X(4) + 4, 314, W(2) - 8, 136, { columns: 1, dropcap: false, indent: false, justify: false, size: 10, gap: 0.3, leading: 1.6, text: INSIDE }));
      return blocks;
  }

  /* Society: oversized wordmark, a big edition number, one monumental headline and one oversized illustration. */
  function frontMonumental(issue) {
    const L = layout(issue); const { mk, X, W, m, inner } = L;
    return [
      mk('masthead', m, 0, inner, 46),
      mk('edition', m, 50, W(3), 28, { size: 66 }),
      mk('dateline', X(3), 52, W(3), 8, { align: 'right' }),
      mk('deck', X(3), 63, W(3), 15, { size: 11.5, align: 'right', text: 'The single most astonishing true story in this issue, told in one monumental headline and one extraordinary picture.' }),
      mk('headline', m, 84, inner, 90, { text: 'Headline of the story people will tell their friends about', size: 84, leading: 0.92 }),
      mk('image', m, 180, inner, 208, { caption: 'One extraordinary, oversized illustration: an engraving, a scientific diagram or a map detail from the story.', credit: 'ENGRAVING: ARTIST / SOURCE' }),
      mk('body', m, 394, W(4), 61, { columns: 3, size: 9.5, dropcap: false, text: 'The opening of the story: the single most surprising fact first, then the evidence. The story continues inside, where the reader is told the page.\nContinued on page 2.' }),
      mk('box', X(4), 394, W(2), 61),
      mk('kicker', X(4) + 4, 398, W(2) - 8, 7, { text: 'INSIDE THIS ISSUE', color: 'ink' }),
      mk('body', X(4) + 4, 407, W(2) - 8, 46, { columns: 2, dropcap: false, indent: false, justify: false, size: 8.5, gap: 0.3, leading: 1.45, text: 'Strange but True · 3\nHistory · 4\nScience & Discovery · 6\nThe map · 8–9\nPeople · 10\nCulture · 12\nGames · 15' })
    ];
  }

  /* Headline: the front page is one giant sentence, a short opening paragraph and one small drawing.
     With band=true the sentence is shortened to fit a solid band of the accent colour across the top. */
  function frontSentence(issue, band) {
    const L = layout(issue); const { mk, X, W, m, inner } = L;
    const hh = band ? 100 : 206, size = band ? 76 : 108;
    const y0 = 54 + hh + 6;
    const blocks = [
      mk('masthead', m, 0, inner, 50),
      mk('headline', m, 54, inner, hh, { text: 'The night a volcano swallowed a village, and the morning it gave it back', size, leading: 0.88 }),
      mk('dateline', m, y0, W(4), 8),
      mk('body', m, y0 + 10, W(4), 100, { columns: 2, size: 10.5, leading: 1.36, text: 'A short opening paragraph, no more than this box holds: the single most surprising fact, who saw it, and why it matters. The full story runs inside; say which page.\nContinued on page 2.' }),
      mk('image', X(4), y0, W(2), 110, { caption: 'One small drawing.', credit: 'DRAWING: ARTIST' })
    ];
    const y1 = y0 + 116;
    if (band) {
      blocks.push(mk('rule', m, y1, inner, 1, { thickness: 0.4 }));
      blocks.push(mk('kicker', m, y1 + 4, W(4), 7, { text: 'ALSO IN THIS ISSUE' }));
      blocks.push(mk('headline', m, y1 + 12, W(4), 26, { text: 'A second story earns its place on the front', size: 30 }));
      blocks.push(mk('dateline', m, y1 + 40, W(2), 8, { place: L.P(2), date: '1970' }));
      blocks.push(mk('body', m, y1 + 50, W(4), 455 - (y1 + 50), { columns: 4, dropcap: false, size: 9.25 }));
      blocks.push(mk('kicker', X(4), y1 + 4, W(2), 7, { text: 'INSIDE THIS ISSUE', color: 'ink' }));
      blocks.push(mk('body', X(4), y1 + 13, W(2), 455 - (y1 + 13), { columns: 1, dropcap: false, indent: false, justify: false, size: 9.5, gap: 0.3, leading: 1.6, text: INSIDE }));
    } else {
      blocks.push(mk('rule', m, y1, inner, 1, { thickness: 0.4 }));
      blocks.push(mk('kicker', m, y1 + 4, inner, 7, { text: 'INSIDE THIS ISSUE', color: 'ink' }));
      blocks.push(mk('body', m, y1 + 13, inner, 455 - (y1 + 13), { columns: 3, dropcap: false, indent: false, justify: false, size: 9.5, gap: 0.3, leading: 1.6, text: INSIDE }));
    }
    return blocks;
  }

  function buildFront(issue, band) {
    const v = WP.designOf(issue).front;
    if (v === 'sentence') return frontSentence(issue, band);
    if (v === 'monumental') return frontMonumental(issue);
    return frontClassic(issue);
  }

  /* Lay a solid band of the accent colour behind the masthead and the top of the front page, white lettering on it. */
  function bandify(issue, blocks) {
    const f = WP.fmt(issue);
    const firstText = Math.min(...blocks.filter((b) => b.type === 'image' || b.type === 'body').map((b) => b.y));
    const inBand = blocks.filter((b) => ['masthead', 'kicker', 'headline', 'deck', 'edition', 'dateline', 'byline'].includes(b.type) && b.y < firstText);
    let bottom = 0;
    inBand.forEach((b) => {
      bottom = Math.max(bottom, b.y + b.h);
      if (b.type === 'masthead') b.invert = true;
      else if (b.type === 'kicker' || b.type === 'dateline') { b.style = 'plain'; b.color = 'paper'; }
      else b.color = 'paper';
    });
    const band = WP.newBlock('box', issue, { x: 0, y: 0, w: f.w, h: WP.round(bottom + 3, 0.1), fillAccent: true, frame: 'none', shape: 'rect', pattern: 'none', border: 0, locked: true });
    return [band, ...blocks];
  }

  T.front = {
    name: 'Front page', desc: 'The front page of the current design: Society (the house design) with a monumental headline, an oversized picture and the edition number; Expedition and Field Notes with the lead story and a second story; Headline with one giant sentence. Each of the three layouts is also offered on its own below, for any design.',
    build(issue) { return buildFront(issue, false); }
  };
  T.frontband = {
    name: 'Front page with accent band', desc: 'The same front page with a solid band of the accent colour across the top and white lettering on it. Use it only if a test copy from the printer shows the colour prints cleanly.',
    build(issue) { return bandify(issue, buildFront(issue, true)); }
  };
  /* The three front-page layouts, offered on their own so any design (Society, the house design, above all) can use the one
     that suits the issue's best picture or best sentence. */
  T.frontmonumental = {
    name: 'Front page · monumental', desc: 'A monumental headline, the edition number and one oversized picture across the page: for an issue whose best picture can carry the front.',
    build(issue) { return frontMonumental(issue); }
  };
  T.frontstory = {
    name: 'Front page · lead story and second story', desc: 'The lead story with a big picture and its opening beside it, then a second story across the foot of the page: for an issue with two front-page stories.',
    build(issue) { return frontClassic(issue); }
  };
  T.frontsentence = {
    name: 'Front page · one giant sentence', desc: 'One “wait, that happened?” sentence filling half the page in huge type, a short opening and one small picture: for an issue whose best story is best told in a single sentence.',
    build(issue) { return frontSentence(issue, false); }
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
        mk('dateline', X(2), 278, W(2), 8, { place: L.P(1), date: 'CIRCA 1600' }),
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
    name: 'Strange but True (short items)', desc: 'Eight short, punchy items in two columns, each with its own date and place.',
    build(issue, o) {
      const L = layout(issue); const { mk, X, W, m, inner } = L; const sec = (o && o.section) || 'STRANGE BUT TRUE';
      const blocks = [folio(L), section(L, sec, 11, 'banner')];
      const years = ['1902', '1998', '1634', '2014', '1945', '752', '1889', '2023'];
      const colW = W(3), rowH = 106, top = 31;
      for (let i = 0; i < 8; i++) {
        const cx = i % 2 ? X(3) : m, cy = top + Math.floor(i / 2) * rowH;
        blocks.push(mk('dateline', cx, cy, colW, 8, { place: L.P(i), date: years[i], style: 'bar' }));
        blocks.push(mk('headline', cx, cy + 9, colW, 18, { text: `Short item ${i + 1}: a true story that sounds invented`, size: 20, weight: 700 }));
        blocks.push(mk('body', cx, cy + 29, colW, 71, { columns: 2, size: 9.5, dropcap: false, text: 'Each short item is 180 to 230 words: the surprising fact first, the evidence second, and one line on why it matters.\nIf a story is disputed or a legend, say so plainly in the text.' }));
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
        mk('dateline', X(2), 113, W(2), 8, { place: issue.destination, date: '1850 – 1920' }),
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
        mk('body', X(3) + 5, 49, W(3) - 10, 176, { columns: 1, dropcap: false, indent: false, justify: false, size: 9.5, gap: 0.3, leading: 1.5, text: '1. Write ten questions that can all be answered from stories in this issue.\n2. Number them and leave room for the reader to write.\n3. Put the answers upside down at the foot of the page, or on the back page.\n4. Keep every answer verifiable.' }),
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

  /* Headline design: the centre spread is a pull-out wall map. No page furniture, a title strip, the map to the margins,
     and a small key laid over one corner. Every issue's map keeps this format, so a year of them hangs as a set. */
  function wallMap(issue, o) {
    const L = layout(issue); const { mk, X, W, m, inner } = L;
    const right = (o && o.half) === 'right';
    const blocks = [];
    if (!right) {
      blocks.push(mk('headline', m, 0, W(4), 26, { text: '{destination}', size: 64, leading: 0.9, color: 'accent' }));
      blocks.push(mk('kicker', X(4), 0, W(2), 26, { text: '{title} · PULL-OUT WALL MAP', style: 'plain', align: 'right', size: 11 }));
    } else {
      blocks.push(mk('kicker', m, 0, W(3), 26, { text: 'EDITION NO. {issue} · {date}', style: 'plain', size: 11 }));
      blocks.push(mk('headline', X(3), 0, W(3), 26, { text: 'An illustrated map', size: 40, leading: 0.9, align: 'right' }));
    }
    blocks.push(mk('image', m, 30, inner, 425, {
      placeholder: right ? 'Right half of the wall map' : 'Left half of the wall map', showCaption: false, border: 0.3, treatment: 'none',
      caption: right ? 'Right half of the wall map.' : 'Left half of the wall map: the right half is on the next page and the drawing continues across the fold.'
    }));
    if (!right) {
      blocks.push(mk('box', m + 4, 338, W(2), 113, { fill: '#ffffff', border: 0.3, borderColor: 'ink', frame: 'none' }));
      blocks.push(mk('kicker', m + 8, 343, W(2) - 8, 7, { text: 'PLACES IN THIS ISSUE', color: 'ink' }));
      blocks.push(mk('body', m + 8, 352, W(2) - 8, 96, { columns: 1, dropcap: false, indent: false, justify: false, size: 8.5, gap: 0.3, leading: 1.45, text: L.placeList([2, 4, 6, 10, 12, 13]) }));
    } else {
      blocks.push(mk('box', X(4) - 4, 338, W(2), 113, { fill: '#ffffff', border: 0.3, borderColor: 'ink', frame: 'none' }));
      blocks.push(mk('kicker', X(4), 343, W(2) - 8, 7, { text: 'KEY', color: 'ink' }));
      blocks.push(mk('body', X(4), 352, W(2) - 8, 60, { columns: 1, dropcap: false, indent: false, justify: false, size: 8.5, gap: 0.3, leading: 1.45, text: 'Mountains and volcanoes\nRailways, old and new\nSites of stories in this issue (numbered)\nScale and compass' }));
      blocks.push(mk('stat', X(4), 414, W(2) - 8, 34, Object.assign({ size: 26 }, L.stat)));
    }
    return blocks;
  }

  T.map = {
    name: 'Map spread (one half)', desc: 'The centre spread: one giant illustrated map of the country across two facing pages, with every place from this issue marked and listed. Apply it to the two middle pages (8 and 9 of 16), left half then right half. In the Headline design this is the pull-out wall map.',
    build(issue, o) {
      if (WP.designOf(issue).map === 'wallmap') return wallMap(issue, o);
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
        blocks.push(mk('body', m, 366, W(4), 89, { columns: 2, dropcap: false, indent: false, justify: false, size: 9.5, gap: 0.3, leading: 1.45, text: L.placeList([2, 4, 6, 10, 12, 13]) }));
        blocks.push(mk('stat', X(4), 356, W(2), 44, L.stat));
        blocks.push(mk('body', X(4), 404, W(2), 51, { columns: 1, dropcap: false, size: 9, text: 'Add scale, compass and a line or two on how the map was drawn: which historical maps it follows, and what was invented.' }));
      } else {
        blocks.push(mk('kicker', m, 356, W(2), 8, { text: 'KEY TO THE MAP' }));
        blocks.push(mk('body', m, 366, W(2), 89, { columns: 1, dropcap: false, indent: false, justify: false, size: 9.5, gap: 0.3, leading: 1.45, text: 'Mountains and volcanoes\nRailways, old and new\nSites of stories in this issue (numbered)\nPlaces mentioned in passing\nDraw the symbols beside each line.' }));
        blocks.push(mk('kicker', X(2), 356, W(4), 8, { text: 'HOW FAR, HOW HIGH, HOW OLD' }));
        blocks.push(mk('body', X(2), 366, W(4), 89, { columns: 3, dropcap: false, size: 9.5, text: 'Three short paragraphs of geography that readers can check against the map: the longest distance you can travel in a straight line, the highest point, and the oldest thing on the map.\nKeep every figure sourced.' }));
      }
      return blocks;
    }
  };

  T.wallmap = {
    name: 'Wall map (one half)', desc: 'The centre spread as a pull-out wall map in any design: a title strip, the map to the margins and a small key over one corner, with no page furniture. Apply it to the two middle pages, left half then right half.',
    build(issue, o) { return wallMap(issue, o); }
  };

  T.blank = { name: 'Blank page', desc: 'Just a page header. Build your own layout.', build(issue) { const L = layout(issue); return [folio(L)]; } };

  WP.TEMPLATES = T;
  WP.applyTemplate = function (issue, pageIndex, key, opts) {
    const t = T[key]; if (!t) return;
    issue.pages[pageIndex].blocks = t.build(issue, opts || {});
  };
  WP.templateOptions = function (key, section, pageIndex, issue) {
    if (key !== 'map' && key !== 'wallmap') return { section };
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
  WP.buildDefaultIssue = function (format, design, edition) {
    const issue = WP.defaultIssue(format, design);
    if (edition && WP.applyEdition) WP.applyEdition(issue, edition);
    WP.DEFAULT_PLAN.forEach(([key, arg]) => {
      issue.pages.push({ id: WP.uid(), blocks: [] });
      WP.applyTemplate(issue, issue.pages.length - 1, key, key === 'map' ? { half: arg } : { section: arg });
    });
    return issue;
  };
})(window.WP);
