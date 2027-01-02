/* The World Post Designer — core model, constants and helpers.
   Everything on the page is measured in millimetres; type is measured in points. */
window.WP = window.WP || {};
(function (WP) {
  'use strict';

  // PRINTNEWSPAPER single-page dimensions (portrait). Not spreads.
  WP.FORMATS = {
    broadsheet: { key: 'broadsheet', name: 'Broadsheet', w: 332, h: 475, inches: '13.07 × 18.70 in', px: '3921 × 5610 px', columns: 6 },
    tabloid:    { key: 'tabloid',    name: 'Tabloid',    w: 260, h: 370, inches: '10.24 × 14.57 in', px: '3071 × 4370 px', columns: 6 }
  };
  WP.PX_PER_MM = 96 / 25.4;      // CSS pixels per millimetre
  WP.PT_TO_MM = 25.4 / 72;       // one point in millimetres
  WP.SCHEMA_VERSION = 2;

  WP.FONTS = {
    headline:    { name: 'Playfair Display (headline serif)', stack: "'Playfair Display', Georgia, 'Times New Roman', serif" },
    body:        { name: 'PT Serif (body text)',               stack: "'PT Serif', Georgia, 'Times New Roman', serif" },
    label:       { name: 'Oswald (condensed labels)',          stack: "'Oswald', 'Arial Narrow', Arial, sans-serif" },
    blackletter: { name: 'UnifrakturCook (blackletter)',       stack: "'UnifrakturCook', 'Old English Text MT', serif" },
    masthead:    { name: 'Playfair Display (masthead)',        stack: "'Playfair Display', Georgia, 'Times New Roman', serif" },
    deck:        { name: 'Playfair Display (deck)',            stack: "'Playfair Display', Georgia, 'Times New Roman', serif" }
  };

  /**
   * The first year of editions: one country a month, each with its own accent colour, a handful of
   * places the templates use for sample datelines, and one figure for the map page. Pick one under
   * Issue settings → Edition (or when starting a new issue) and the number, destination, date and
   * colour fill in together. Any other destination can still be typed by hand.
   */
  WP.EDITIONS = [
    { key: 'japan',     no: '001', month: 'January',   year: 2027, name: 'Japan',     color: 'Vermilion',    accent: '#B5121B',
      places: ['Tokyo', 'Kyoto', 'Osaka', 'Nagasaki', 'Hokkaido', 'Okinawa'], stat: { number: '14,125', unit: 'islands', label: 'Counted in 2023; the old official figure was 6,852' } },
    { key: 'egypt',     no: '002', month: 'February',  year: 2027, name: 'Egypt',     color: 'Nile blue',    accent: '#0E5C8C',
      places: ['Cairo', 'Giza', 'Luxor', 'Alexandria', 'Aswan', 'Siwa'], stat: { number: '6,650', unit: 'km', label: 'The length of the Nile, one of the two longest rivers on earth' } },
    { key: 'ireland',   no: '003', month: 'March',     year: 2027, name: 'Ireland',   color: 'Bottle green', accent: '#0F6A3A',
      places: ['Dublin', 'Cork', 'Galway', 'Newgrange', 'Skellig Michael', 'Donegal'], stat: { number: '5,200', unit: 'years', label: 'The age of Newgrange, built before the pyramids of Giza' } },
    { key: 'mexico',    no: '004', month: 'April',     year: 2027, name: 'Mexico',    color: 'Marigold',     accent: '#C98A12',
      places: ['Mexico City', 'Oaxaca', 'Yucatán', 'Chihuahua', 'Veracruz', 'Teotihuacan'], stat: { number: '68', unit: 'languages', label: 'Indigenous languages recognised alongside Spanish' } },
    { key: 'iceland',   no: '005', month: 'May',       year: 2027, name: 'Iceland',   color: 'Lava',         accent: '#C2410C',
      places: ['Reykjavík', 'Þingvellir', 'Heimaey', 'Akureyri', 'Vatnajökull', 'The Westfjords'], stat: { number: '30', unit: 'volcanic systems', label: 'Active across the island; one erupts every few years' } },
    { key: 'italy',     no: '006', month: 'June',      year: 2027, name: 'Italy',     color: 'Terracotta',   accent: '#A3442A',
      places: ['Rome', 'Venice', 'Florence', 'Naples', 'Sicily', 'Pompeii'], stat: { number: '8,300', unit: 'km of coast', label: 'At least: round the boot and all its islands' } },
    { key: 'peru',      no: '007', month: 'July',      year: 2027, name: 'Peru',      color: 'Cochineal',    accent: '#9C1F4B',
      places: ['Lima', 'Cusco', 'Machu Picchu', 'Nazca', 'Iquitos', 'Lake Titicaca'], stat: { number: '3,000+', unit: 'varieties of potato', label: 'Grown in Peru, by the agriculture ministry’s count in 2023' } },
    { key: 'india',     no: '008', month: 'August',    year: 2027, name: 'India',     color: 'Indigo',       accent: '#2F3A86',
      places: ['Delhi', 'Mumbai', 'Kolkata', 'Varanasi', 'Kerala', 'Jaipur'], stat: { number: '29,002', unit: 'feet', label: 'Peak XV, later Everest, as measured from six survey towers in 1849–50' } },
    { key: 'kenya',     no: '009', month: 'September', year: 2027, name: 'Kenya',     color: 'Turkana',      accent: '#0E7C7B',
      places: ['Nairobi', 'Mombasa', 'Lake Turkana', 'Maasai Mara', 'Mount Kenya', 'Lamu'], stat: { number: '5,199', unit: 'metres', label: 'Mount Kenya, the second-highest peak in Africa' } },
    { key: 'china',     no: '010', month: 'October',   year: 2027, name: 'China',     color: 'Plum',         accent: '#6B2D5C',
      places: ['Beijing', 'Shanghai', "Xi'an", 'Dunhuang', 'Guilin', 'Chengdu'], stat: { number: '21,196', unit: 'km', label: 'The Great Wall, as measured in a 2012 survey' } },
    { key: 'australia', no: '011', month: 'November',  year: 2027, name: 'Australia', color: 'Eucalypt',     accent: '#4F7A5B',
      places: ['Sydney', 'Melbourne', 'Uluru', 'The Great Barrier Reef', 'Tasmania', 'Perth'], stat: { number: '2,300', unit: 'km', label: 'The Great Barrier Reef, the largest living structure on earth' } },
    { key: 'ethiopia',  no: '012', month: 'December',  year: 2027, name: 'Ethiopia',  color: 'Coffee',       accent: '#5A3A22',
      places: ['Addis Ababa', 'Lalibela', 'Aksum', 'Gondar', 'The Afar region', 'Harar'], stat: { number: '3.2', unit: 'million years', label: 'The age of Lucy, found in the Afar region in 1974' } }
  ];
  WP.EDITIONS.forEach((e) => { e.destination = e.name.toUpperCase(); e.date = (e.month + ' ' + e.year).toUpperCase(); e.label = `${e.no.slice(-2)} · ${e.name} · ${e.month} ${e.year}`; });

  /** Written issues that ship with the designer, one file per design, under issues/. */
  WP.LIBRARY = [
    { key: '001-japan', title: 'Issue 001 · Japan', edition: 'japan',
      note: 'The first issue, made again in the Poster design with sixteen pages of new stories. A police chief who told a mob to finish him first; a jailer who let his prisoners out of a fire on trust; a wife who says she sent her husband her hair, and his side of it; a blind man who read with his tongue; eighty-six snowflakes caught by the lord of a castle; a dog that went on a pilgrimage alone; and a map with twenty-four ghosts on it that is also a board game. The pictures are drawn for the issue from the record, or come from old books and portraits of the National Diet Library.',
      files: { poster: 'issues/001-japan/issue-001-japan-poster.json' } },
    { key: '002-egypt', title: 'Issue 002 · Egypt', edition: 'egypt',
      note: 'The second issue, made again in the Poster design with sixteen pages of new stories. A president whose son could not find him in the schoolbook, and who comes back when page 1 is held up to the light; a sergeant whose lost language became the army’s secret code; a teacher the ministry reported to the asylum; twins hired to mourn a bull; a wanted man who preached to the prosecutor; twenty-two letters home on one map of ink; and a fortune-teller’s book of the Roman years that still answers. The pictures are drawn for the issue from the record, or come from old books, a police report and NASA.',
      files: { poster: 'issues/002-egypt/issue-002-egypt-poster.json' } },
    { key: '003-ireland', title: 'Issue 003 · Ireland', edition: 'ireland',
      note: 'The third issue, made again in the Poster design with sixteen pages of new stories. A man tried for murder in a language he could not follow, and the three words a reporter heard him say; a footballer marched out to be shot with no clothes on; a woman who started her aeroplane with a whiskey bottle; a sailor who swam down from a ship in the sky; one night of wind drawn across the whole map; a widow’s three leaps; a crew of ten and the 168 men they took out of the sea; a printed list of everybody in Cork who ought to marry; a cake at its real size on its pole; and a judge who was told fifty-one times that he was wrong. The pictures are drawn for the issue from the record, or come from old books, a magazine of 1910 and the Library of Congress.',
      files: { poster: 'issues/003-ireland/issue-003-ireland-poster.json' } },
    { key: '004-mexico', title: 'Issue 004 · Mexico', edition: 'mexico',
      note: 'The fourth issue, made again in the Poster design with sixteen pages of new stories. A prisoner who wrote to his sister on an avocado stone, and the judges who sent her a pen in a banana; a village that has fed the passing trains for thirty years; a singer married for forty-five minutes; what a midwife said to a newborn girl; the king of Spain’s fifty questions and what eighteen towns answered; a painting that was evidence in court, with twenty people on it who had been sold; a president’s wife who wanted to know the size of his shirts; a bishop, and a cup of chocolate.',
      files: { poster: 'issues/004-mexico/issue-004-mexico-poster.json' } },
    { key: '005-iceland', title: 'Issue 005 · Iceland', edition: 'iceland',
      note: 'The fifth issue, made again in the Poster design with sixteen pages of new stories. A man who forged his own passport and filled it with praise; a priest sent home from Algiers in 1627 to fetch the money for his wife; a fishing captain asked to find four robbers, two of whom were rowing in her boat; an aeroplane bought for 700 dollars and dug out of a glacier twice; a dam that 113 people said they had blown up; a song that was sure to win; a whole fairy tale with its own pictures; and a map of the neighbour who lived thirty kilometres away by a road of 1,370. The pictures are drawn for the issue, or are paintings, prints and photographs out of copyright.',
      files: { poster: 'issues/005-iceland/issue-005-iceland-poster.json' } },
    { key: '006-italy', title: 'Issue 006 · Italy', edition: 'italy',
      note: 'The sixth issue, made again in the Poster design with sixteen pages of new stories. A mother who sat down in a mountain village with a chain like her kidnapped son’s, and hoped that he hated her; a man without a name whom two wives called their husband; a woodcarver whom his friends persuaded that he was somebody else; a smear on a wall in the plague year that cost two men their lives; girls so small that they had to be lifted onto a chair to speak at their own strike; a life written on a bed sheet; the Sunday when a crowd burst through a border and went home with brooms. Across the centre, eleven towns and eleven languages wake the same lazy king.',
      files: { poster: 'issues/006-italy/issue-006-italy-poster.json' } },
    { key: '007-peru', title: 'Issue 007 · Peru', edition: 'peru',
      note: 'The seventh issue, made again in the Poster design with sixteen pages of new stories. A funeral that walked past the enemy with a cannon in the coffin; a nun who had to be dead to get out of her convent, and the woman who lies in her grave; a hatter whom a whole city came to see fly, though he had never said he would; a friar who would not go home without his friend; letters that left a sunken submarine in a pair of socks; a boy of Cusco in the sixteenth century, in his own words; a general’s wife whom nobody saw under a priest’s hat; and a flowerpot that won nothing but is still loved for it. Across the centre, twelve things hidden in Peru, and one of them stays hidden.',
      files: { poster: 'issues/007-peru/issue-007-peru-poster.json' } },
    { key: '008-india', title: 'Issue 008 · India', edition: 'india',
      note: 'The eighth issue, made again in the Poster design with sixteen pages of new stories. A cashier who gave six million rupees to a voice on the telephone; the diary of a man who knew that the governor’s victory was no victory; an astronomer who measured the sky with a stick for forty-five years and was then shown a telescope; a wife whose husband went out with their last rupee for rice and came home with an inkpot; a soldier who always ate alone; a caravan man who knew a dozen words of English and wrote a book in it; the year the women of one poor district learned to ride a bicycle. Across the centre, nine messages and how they got there, and the legend of a dot that cost a prince his eyes.',
      files: { poster: 'issues/008-india/issue-008-india-poster.json' } },
    { key: '009-kenya', title: 'Issue 009 · Kenya', edition: 'kenya',
      note: 'The first issue in the Poster design: every page is one story, one picture and one line. The mothers who faced riot police in 1992 with a curse; two men who set out for an empty island, and a hat that came back; a record at actual size; the witness who swore that he had been bribed; a fort lost to a bowl of rice; and a T-shirt for a flag. The pictures are drawn for the issue from the record, or come from NASA, old plates and one free portrait, each credited on its page. Page 14’s day without a shadow is the only dated copy.',
      files: { poster: 'issues/009-kenya/issue-009-kenya-poster.json' } },
    { key: '010-china', title: 'Issue 010 · China', edition: 'china',
      note: 'The second issue in the Poster design. A boy who was to be beheaded under another man’s name; a carter with fifty days to keep two children alive; a blind musician who put his arms round a tape recorder; an ambulance that drove past its driver’s own front door; a joke about a funeral that came true; a contract for a cat; and one map of every journey in the issue, with no borders on it. The pictures are drawn for the issue from the record, or cut again from old plates, each credited on its page. Only page 14’s four Fridays in October 2027 are dated.',
      files: { poster: 'issues/010-china/issue-010-china-poster.json' } },
    { key: '011-australia', title: 'Issue 011 · Australia', edition: 'australia',
      note: 'The third new country in the Poster design. An Aboriginal soldier whose skull was measured for science, and who had already read the books; a jailer who carried a convict’s baby 700 miles to give it back to her; two ship’s boys left on two islands; a diver who walked through a drowned gold mine; nine stories of how the coast was made, on a map of the land that the sea took; a star that vanished and is coming back; a last page written in an iron tank; the thousand people who came when a chief called; and a captain’s two families, one on each side of the sea. The pictures are old photographs, prints and documents, or drawn for the issue, each credited on its page. Only page 14’s month ahead, November and December 2027, is dated.',
      files: { poster: 'issues/011-australia/issue-011-australia-poster.json' } },
    { key: '012-ethiopia', title: 'Issue 012 · Ethiopia', edition: 'ethiopia',
      note: 'The last of the twelve, in the Poster design. A demon caught on a strip of skin to keep babies alive; a prayer at its real size with one woman’s name written over another’s; a queen, a torn page and 380 mirrors; letters in walking sticks and a baby named Freedom; the long story of a couple who chose each other by telegram and never met; a map of nine arrivals by serpent, flying rug and six wings; two mothers, two ships and two boys; the saint who sang on with a spear in his foot; the waitress, the lift and the porter; a runner who lost four finals by 9.56 seconds in all; a flat bread as wide as the page; a board to play on; and a sheet of twelve stamps, one for each country of the year.',
      files: { poster: 'issues/012-ethiopia/issue-012-ethiopia-poster.json' } }
  ];

  WP.ACCENT_PRESETS = WP.EDITIONS.map((e) => ({ name: `${e.color} (${e.name})`, hex: e.accent }))
    .concat([{ name: 'Ink black', hex: '#111111' }, { name: 'Oxford blue', hex: '#1B2A4A' }]);

  /** The planned edition an issue belongs to, by destination or number; null for a destination of your own. */
  WP.editionOf = function (issue) {
    if (!issue) return null;
    const dest = String(issue.destination || '').trim().toLowerCase();
    const no = String(parseInt(issue.issueNo, 10) || '');
    return WP.EDITIONS.find((e) => e.name.toLowerCase() === dest)
      || WP.EDITIONS.find((e) => dest === '' && no && String(parseInt(e.no, 10)) === no) || null;
  };
  /** Set an issue's number, destination, date and colour from a planned edition. */
  WP.applyEdition = function (issue, key) {
    const e = typeof key === 'string' ? WP.EDITIONS.find((x) => x.key === key) : key;
    if (!e) return issue;
    issue.issueNo = e.no; issue.destination = e.destination; issue.date = e.date; issue.accent = issue.design === 'poster' ? '#B5121B' : e.accent; // the Poster design keeps one red for every country
   
    return issue;
  };

  const uid = () => Math.random().toString(36).slice(2, 10) + Date.now().toString(36).slice(-3);
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const round = (v, step = 0.5) => Math.round(v / step) * step;
  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const deepClone = (o) => JSON.parse(JSON.stringify(o));

  WP.uid = uid; WP.clamp = clamp; WP.round = round; WP.esc = esc; WP.deepClone = deepClone;

  WP.fmt = (issue) => WP.FORMATS[issue.format] || WP.FORMATS.broadsheet;

  /** Column grid geometry for an issue (all in mm). */
  WP.grid = function (issue) {
    const f = WP.fmt(issue);
    const m = Number(issue.margin) || 10;
    const n = Math.max(1, Number(issue.columns) || f.columns);
    const g = Number(issue.gutter) || 5;
    const inner = f.w - 2 * m;
    const innerH = f.h - 2 * m;
    const cw = (inner - g * (n - 1)) / n;
    return {
      m, n, g, inner, innerH, cw, pageW: f.w, pageH: f.h, right: f.w - m, bottom: f.h - m,
      x: (i) => m + i * (cw + g),
      w: (span) => span * cw + (span - 1) * g
    };
  };

  /** Replace {tokens} in text with issue values. */
  WP.tokens = function (text, issue, pageIndex) {
    if (text == null) return '';
    const map = {
      title: issue.title, tagline: issue.tagline, issue: issue.issueNo, destination: issue.destination,
      date: issue.date, price: issue.price, page: String((pageIndex | 0) + 1), pages: String(issue.pages.length),
      issue2: String(parseInt(issue.issueNo, 10) || issue.issueNo || '').padStart(2, '0'),
      Destination: WP.titleCase(issue.destination), issueN: String(parseInt(issue.issueNo, 10) || issue.issueNo || ''),
      year: new Date().getFullYear()
    };
    return String(text).replace(/\{(\w+)\}/g, (m, k) => (k in map ? String(map[k] ?? '') : m));
  };

  WP.colorOf = function (c, issue) {
    if (!c || c === 'ink') return '#000000';
    if (c === 'accent') return issue.accent || '#B5121B';
    if (c === 'paper') return '#ffffff';
    if (c === 'grey') return '#5a5a5a';
    return c;
  };
  // WP.fontOf(role, issue) is defined in designs.js: the typeface behind a role depends on the issue's design.
  /** "TOKYO, JAPAN" → "Tokyo, Japan" for small-capital settings; mixed-case text is left as written. */
  WP.titleCase = function (s) {
    s = String(s == null ? '' : s);
    if (s !== s.toUpperCase()) return s;
    return s.toLowerCase().replace(/(^|[\s\-–—(\/"“'])(\p{L})/gu, (m, a, c) => a + c.toUpperCase());
  };
  /** Like titleCase, but word by word: "Edition No. 001: JAPAN" → "Edition No. 001: Japan". */
  WP.titleWords = (s) => String(s == null ? '' : s).split(/(\s+)/).map((w) => (w.length > 1 && w === w.toUpperCase() ? WP.titleCase(w) : w)).join('');

  const PLACEHOLDER_BODY =
    'Replace this text with your story. Every article in The World Post must earn its place through genuine fascination, so open with the single most surprising fact and let the reader catch up.\n' +
    'Press Enter once to start a new paragraph. The text flows automatically across the number of columns you choose in the panel on the right, and a red marker appears on the box if the story runs longer than the space.\n' +
    'Label every story with the original date and place of the event using the Date & place block, so a tale from 1600 can sit beside a discovery from last year without confusing anyone.\n' +
    'Keep sensational headlines truthful, separate confirmed facts from legends and open mysteries, and keep your sources in the research notes outside the paper.';

  /** Block type definitions: label, default size (mm), default props and the property fields shown in the editor. */
  const COLOR_OPTS = [['ink', 'Ink (black)'], ['accent', 'Accent colour'], ['grey', 'Grey'], ['paper', 'Paper (white)']];
  const ALIGN_OPTS = [['left', 'Left'], ['center', 'Centre'], ['right', 'Right']];
  const FONT_OPTS = [['headline', 'Playfair Display'], ['body', 'PT Serif'], ['label', 'Oswald'], ['blackletter', 'UnifrakturCook']];

  WP.BLOCKS = {
    masthead: {
      label: 'Masthead', icon: '🗞', group: 'Structure', size: { w: 'full', h: 52 }, text: false,
      defaults: { title: '{title}', tagline: '{tagline}', edition: 'Edition No. {issue}: {destination}', left: 'ISSUE NO. {issue} · {destination}', right: '{date} · {price}', style: 'classic', titleSize: 78, invert: false, color: 'ink' },
      fields: [
        ['title', 'Title', 'text'], ['tagline', 'Tagline', 'text'], ['edition', 'Edition line (nameplate style)', 'text'], ['left', 'Left ear', 'text'], ['right', 'Right ear', 'text'],
        ['style', 'Style', 'select', [['classic', 'Classic serif between double rules'], ['edition', 'Nameplate with edition line'], ['wordmark', 'Oversized wordmark'], ['blackletter', 'Blackletter'], ['modern', 'Modern condensed']]],
        ['titleSize', 'Title size (pt)', 'number', { min: 20, max: 200, step: 1 }],
        ['invert', 'White on accent colour', 'checkbox']
      ]
    },
    sectionhead: {
      label: 'Section head', icon: '▬', group: 'Structure', size: { w: 'full', h: 14 }, text: 'text',
      defaults: { text: 'STRANGE BUT TRUE', sub: 'Extraordinary, unusual and surprising real events', size: 20, style: 'rules', align: 'center', color: 'ink', font: 'label' },
      fields: [
        ['text', 'Section name', 'text'], ['sub', 'Subtitle (optional)', 'text'],
        ['style', 'Style', 'select', [['rules', 'Between rules'], ['ornament', 'Between rules, with ornaments'], ['tab', 'Solid tab on a rule'], ['banner', 'Filled banner'], ['underline', 'Heavy underline']]],
        ['size', 'Size (pt)', 'number', { min: 6, max: 80, step: 0.5 }], ['align', 'Align', 'select', ALIGN_OPTS],
        ['font', 'Font', 'select', FONT_OPTS], ['color', 'Colour', 'color']
      ]
    },
    folio: {
      label: 'Page header / footer', icon: '≡', group: 'Structure', size: { w: 'full', h: 7 }, text: false,
      defaults: { left: '{title}', center: '{destination} · ISSUE NO. {issue}', right: 'PAGE {page}', size: 8, style: 'caps', rule: 'bottom', color: 'ink' },
      fields: [['left', 'Left', 'text'], ['center', 'Centre', 'text'], ['right', 'Right', 'text'],
        ['style', 'Lettering', 'select', [['caps', 'Condensed capitals'], ['smallcaps', 'Serif small capitals']]],
        ['size', 'Size (pt)', 'number', { min: 5, max: 16, step: 0.5 }],
        ['rule', 'Rule', 'select', [['bottom', 'Below'], ['top', 'Above'], ['both', 'Above and below'], ['none', 'None']]], ['color', 'Colour', 'color']]
    },
    edition: {
      label: 'Edition number', icon: '01', group: 'Structure', size: { w: 2, h: 28 }, text: false,
      defaults: { number: '{issue2}', text: '— {destination}', size: 64, style: 'inline', color: 'accent', font: 'label', align: 'left' },
      fields: [['number', 'Number', 'text'], ['text', 'After the number', 'text'],
        ['style', 'Style', 'select', [['inline', 'On one line: 01 — JAPAN'], ['stack', 'Number above the name']]],
        ['size', 'Number size (pt)', 'number', { min: 12, max: 300, step: 1 }], ['align', 'Align', 'select', ALIGN_OPTS], ['font', 'Font', 'select', FONT_OPTS], ['color', 'Colour', 'color']]
    },
    headline: {
      label: 'Headline', icon: 'H', group: 'Text', size: { w: 'full', h: 30 }, text: 'text',
      defaults: { text: 'Your headline goes here', size: 40, align: 'left', font: 'headline', weight: 900, italic: false, upper: false, leading: 0.98, color: 'ink' },
      fields: [['text', 'Headline', 'textarea'], ['size', 'Size (pt)', 'number', { min: 6, max: 200, step: 0.5 }], ['leading', 'Line height', 'number', { min: 0.8, max: 2, step: 0.02 }],
        ['align', 'Align', 'select', ALIGN_OPTS], ['font', 'Font', 'select', FONT_OPTS], ['fit', 'Make each line fill the width', 'checkbox'],
        ['weight', 'Weight', 'select', [['400', 'Regular'], ['700', 'Bold'], ['800', 'Extra bold'], ['900', 'Black']]], ['italic', 'Italic', 'checkbox'], ['upper', 'ALL CAPS', 'checkbox'], ['color', 'Colour', 'color']]
    },
    deck: {
      label: 'Deck / subhead', icon: 'd', group: 'Text', size: { w: 'full', h: 14 }, text: 'text',
      defaults: { text: 'A one- or two-sentence summary that pulls the reader into the story and promises them something astonishing.', size: 14, align: 'left', font: 'headline', italic: true, leading: 1.25, color: 'ink' },
      fields: [['text', 'Text', 'textarea'], ['size', 'Size (pt)', 'number', { min: 6, max: 60, step: 0.5 }], ['leading', 'Line height', 'number', { min: 0.8, max: 2, step: 0.02 }],
        ['align', 'Align', 'select', ALIGN_OPTS], ['font', 'Font', 'select', FONT_OPTS], ['italic', 'Italic', 'checkbox'], ['color', 'Colour', 'color']]
    },
    kicker: {
      label: 'Kicker / label', icon: 'K', group: 'Text', size: { w: 2, h: 6 }, text: 'text',
      defaults: { text: 'STRANGE BUT TRUE', size: 10, align: 'left', color: 'accent', style: 'rule', font: 'label' },
      fields: [['text', 'Label', 'text'], ['size', 'Size (pt)', 'number', { min: 5, max: 40, step: 0.5 }], ['align', 'Align', 'select', ALIGN_OPTS],
        ['style', 'Style', 'select', [['rule', 'Rule above'], ['tab', 'Solid tab (white lettering)'], ['plain', 'Plain']]], ['font', 'Font', 'select', FONT_OPTS], ['color', 'Colour', 'color']]
    },
    dateline: {
      label: 'Date & place label', icon: '📍', group: 'Text', size: { w: 3, h: 8 }, text: false,
      defaults: { place: 'TOKYO, JAPAN', date: 'SEPTEMBER 1923', size: 9.5, style: 'bar', color: 'ink', align: 'left' },
      fields: [['place', 'Place', 'text'], ['date', 'Date or period', 'text'],
        ['style', 'Style', 'select', [['bar', 'Capitals under a rule'], ['smallcaps', 'Serif small capitals'], ['tag', 'Filled tag'], ['plain', 'Plain capitals']]],
        ['size', 'Size (pt)', 'number', { min: 5, max: 30, step: 0.5 }], ['align', 'Align', 'select', ALIGN_OPTS], ['color', 'Colour', 'color']]
    },
    byline: {
      label: 'Byline', icon: 'by', group: 'Text', size: { w: 2, h: 6 }, text: 'text',
      defaults: { text: 'By Staff Writer · Illustration by Artist Name', size: 8.5, align: 'left', color: 'ink', font: 'label' },
      fields: [['text', 'Byline', 'text'], ['size', 'Size (pt)', 'number', { min: 5, max: 30, step: 0.5 }], ['align', 'Align', 'select', ALIGN_OPTS], ['font', 'Font', 'select', FONT_OPTS], ['color', 'Colour', 'color']]
    },
    body: {
      label: 'Body text', icon: '¶', group: 'Text', size: { w: 3, h: 90 }, text: 'text',
      defaults: { text: PLACEHOLDER_BODY, size: 9.5, leading: 1.32, columns: 2, gutter: 5, justify: true, dropcap: true, columnRules: false, fill: 'balance', font: 'body', indent: true, gap: 0.9, color: 'ink' },
      fields: [['text', 'Story text (Enter = new paragraph)', 'textarea'],
        ['columns', 'Columns', 'number', { min: 1, max: 8, step: 1 }], ['gutter', 'Column gap (mm)', 'number', { min: 2, max: 15, step: 0.5 }],
        ['size', 'Size (pt)', 'number', { min: 5, max: 30, step: 0.25 }], ['leading', 'Line height', 'number', { min: 0.9, max: 2.2, step: 0.02 }],
        ['font', 'Font', 'select', FONT_OPTS], ['justify', 'Justify', 'checkbox'], ['dropcap', 'Drop cap', 'checkbox'], ['indent', 'Indent paragraphs', 'checkbox'], ['gap', 'Paragraph gap (em)', 'number', { min: 0, max: 3, step: 0.05 }],
        ['columnRules', 'Rules between columns', 'checkbox'], ['fill', 'Column fill', 'select', [['balance', 'Balanced'], ['auto', 'Fill in order']]], ['color', 'Colour', 'color']]
    },
    pullquote: {
      label: 'Pull quote', icon: '❝', group: 'Text', size: { w: 2, h: 45 }, text: 'text',
      defaults: { text: '“A line from the story so astonishing that it stops the reader turning the page.”', attribution: '— Who said it, and when', size: 18, style: 'rules', color: 'ink', font: 'headline', align: 'center' },
      fields: [['text', 'Quote', 'textarea'], ['attribution', 'Attribution', 'text'],
        ['style', 'Style', 'select', [['rules', 'Between rules'], ['bigquote', 'Big quotation mark'], ['box', 'Shaded box']]],
        ['size', 'Size (pt)', 'number', { min: 8, max: 60, step: 0.5 }], ['align', 'Align', 'select', ALIGN_OPTS], ['font', 'Font', 'select', FONT_OPTS], ['color', 'Colour', 'color']]
    },
    stat: {
      label: 'Big number', icon: '#', group: 'Text', size: { w: 2, h: 35 }, text: false,
      defaults: { number: '3,776', unit: 'm', label: 'Height of Mount Fuji, the highest peak in the country', size: 44, color: 'accent', align: 'left' },
      fields: [['number', 'Number', 'text'], ['unit', 'Unit (optional)', 'text'], ['label', 'Label', 'textarea'],
        ['size', 'Number size (pt)', 'number', { min: 10, max: 150, step: 1 }], ['align', 'Align', 'select', ALIGN_OPTS], ['color', 'Number colour', 'color']]
    },
    image: {
      label: 'Image', icon: '🖼', group: 'Visual', size: { w: 3, h: 110 }, text: false,
      defaults: { src: null, fit: 'cover', posX: 50, posY: 50, caption: 'Caption describing the picture, with the date and place it shows.', credit: 'ILLUSTRATION: ARTIST / SOURCE', border: 0, treatment: 'none', captionSize: 8, showCaption: true, naturalW: 0, naturalH: 0 },
      fields: [['treatment', 'Treatment', 'select', [['none', 'As supplied (colour)'], ['engraving', 'Engraving: black & white, crisp'], ['bw', 'Archival photo: high-contrast black & white'], ['duotone', 'Poster duotone in the accent colour']]],
        ['fit', 'Fit', 'select', [['cover', 'Fill frame (crop)'], ['contain', 'Fit inside frame']]],
        ['posX', 'Crop focus X (%)', 'range', { min: 0, max: 100, step: 1 }], ['posY', 'Crop focus Y (%)', 'range', { min: 0, max: 100, step: 1 }],
        ['showCaption', 'Show caption', 'checkbox'], ['caption', 'Caption', 'textarea'], ['credit', 'Credit', 'text'],
        ['captionSize', 'Caption size (pt)', 'number', { min: 5, max: 16, step: 0.5 }], ['border', 'Plate line / border (mm)', 'number', { min: 0, max: 3, step: 0.05 }]]
    },
    rule: {
      label: 'Rule (line)', icon: '—', group: 'Visual', size: { w: 'full', h: 2 }, text: false,
      defaults: { orientation: 'h', thickness: 0.4, style: 'solid', color: 'ink' },
      fields: [['orientation', 'Direction', 'select', [['h', 'Horizontal'], ['v', 'Vertical']]], ['thickness', 'Thickness (mm)', 'number', { min: 0.1, max: 10, step: 0.1 }],
        ['style', 'Style', 'select', [['solid', 'Solid'], ['double', 'Double'], ['dotted', 'Dotted'], ['dashed', 'Dashed']]], ['color', 'Colour', 'color']]
    },
    box: {
      label: 'Box / panel', icon: '▢', group: 'Visual', size: { w: 2, h: 80 }, text: false,
      defaults: { fill: '#efe8d8', fillAccent: false, shape: 'rect', border: 0, borderColor: 'ink', pattern: 'none', frame: 'none' },
      fields: [['fill', 'Fill colour', 'colorhex'], ['fillAccent', 'Fill with the accent colour', 'checkbox'],
        ['shape', 'Shape', 'select', [['rect', 'Rectangle'], ['circle', 'Circle / oval'], ['arch', 'Arch (rounded top)'], ['pill', 'Rounded (pill)']]],
        ['pattern', 'Pattern', 'select', [['none', 'None'], ['dots', 'Dots'], ['lines', 'Diagonal lines'], ['rules', 'Horizontal rules']]],
        ['border', 'Border (mm)', 'number', { min: 0, max: 5, step: 0.1 }], ['borderColor', 'Border colour', 'color'],
        ['frame', 'Frame', 'select', [['none', 'None'], ['double', 'Double frame'], ['corners', 'Corner marks']]]]
    },
    wordsearch: {
      label: 'Word search', icon: '▦', group: 'Games', size: { w: 3, h: 180 }, text: false,
      defaults: { title: 'WORD SEARCH', intro: 'Find the hidden words. They run forwards, backwards, up, down and diagonally.', words: 'TOKYO, KYOTO, SUSHI, SAKURA, SAMURAI, FUJI, SHINKANSEN, ORIGAMI, KIMONO, HAIKU, SUMO, TEMPLE', size: 13, seed: 1, grid: null, showList: true, color: 'accent' },
      fields: [['title', 'Title', 'text'], ['intro', 'Instructions', 'textarea'], ['words', 'Words (comma separated)', 'textarea'],
        ['size', 'Grid size', 'number', { min: 6, max: 24, step: 1 }], ['showList', 'Show word list', 'checkbox'], ['color', 'Title colour', 'color']]
    }
  };

  WP.TEXT_TYPES = Object.keys(WP.BLOCKS).filter((k) => WP.BLOCKS[k].text);

  /** Create a block of a type at a position (mm). w may be a column span or 'full'. */
  WP.newBlock = function (type, issue, over) {
    const def = WP.BLOCKS[type];
    if (!def) throw new Error('Unknown block type ' + type);
    const g = WP.grid(issue);
    const size = def.size;
    const w = size.w === 'full' ? g.inner : (typeof size.w === 'number' && size.w <= 8 ? g.w(Math.min(size.w, g.n)) : size.w);
    const dd = (WP.designOf ? WP.designOf(issue).blocks[type] : null) || {};
    const b = Object.assign({ id: uid(), type, x: g.m, y: g.m, w, h: size.h, locked: false }, deepClone(def.defaults), deepClone(dd), over || {});
    return b;
  };

  WP.defaultIssue = function (format, design) {
    const f = WP.FORMATS[format] || WP.FORMATS.broadsheet;
    return {
      version: WP.SCHEMA_VERSION,
      design: (WP.DESIGNS && WP.DESIGNS[design]) ? design : (WP.DEFAULT_DESIGN || 'expedition'),
      title: 'THE WORLD POST',
      tagline: 'THE MOST FASCINATING TRUE STORIES FROM A DIFFERENT PART OF THE WORLD',
      issueNo: '001', destination: 'JAPAN', date: 'JANUARY 2027', price: '$14.99',
      format: f.key, margin: 10, columns: f.columns, gutter: 5, accent: '#B5121B',
      pages: []
    };
  };

  /** Scale every block when the page format changes. */
  WP.rescaleIssue = function (issue, newFormat) {
    const from = WP.fmt(issue), to = WP.FORMATS[newFormat];
    if (!to || from.key === to.key) return issue;
    const sx = to.w / from.w, sy = to.h / from.h, sf = (to.w - 2 * issue.margin) / (from.w - 2 * issue.margin);
    const m = issue.margin;
    issue.pages.forEach((p) => p.blocks.forEach((b) => {
      b.x = m + (b.x - m) * sf; b.w = b.w * sf;
      b.y = m + (b.y - m) * ((to.h - 2 * m) / (from.h - 2 * m)); b.h = b.h * ((to.h - 2 * m) / (from.h - 2 * m));
      ['size', 'titleSize', 'captionSize'].forEach((k) => { if (typeof b[k] === 'number') b[k] = round(b[k] * sf, 0.5); });
      [b.x, b.y, b.w, b.h] = [b.x, b.y, b.w, b.h].map((v) => round(v, 0.1));
    }));
    issue.format = to.key;
    issue.columns = to.columns;
    void sx; void sy;
    return issue;
  };

  /** Pixel dimensions at 300 DPI for a size in mm. */
  WP.px300 = (mm) => Math.round(mm / 25.4 * 300);
})(window.WP);
