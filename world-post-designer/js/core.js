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
      note: 'The second issue, made again in the Poster design with sixteen pages of new stories. A president whose son could not find him in the schoolbook, and who comes back when page 1 is held up to the light; a sergeant whose lost language became the army’s secret code; a teacher the ministry reported to the asylum; twins hired to mourn a bull; a wanted man who preached to the prosecutor; twenty-five letters home on one map of ink; and a fortune-teller’s book of the Roman years that still answers. The pictures are drawn for the issue from the record, or come from old books, a police report and NASA.',
      files: { poster: 'issues/002-egypt/issue-002-egypt-poster.json' } },
    { key: '003-ireland', title: 'Issue 003 · Ireland', edition: 'ireland',
      note: 'The third written edition: sixteen pages on Ireland, from the jewels that vanished from Dublin Castle in 1907 to the weather written down at Armagh every morning since 1795. Every frame is filled: photographs and prints from the National Library of Ireland, the Library of Congress, NASA and the photographers of Wikimedia Commons, each credited under the picture, and the drawings made for the issue: the wall map with its islands and Atlantic panels, the giant deer to scale, the Newgrange section, the hurling pitch, the Armagh rain chart, the soda loaf, the ogham alphabet and the road-bowling score.',
      files: { society: 'issues/003-ireland/issue-003-ireland-society.json', expedition: 'issues/003-ireland/issue-003-ireland-expedition.json',
        fieldnotes: 'issues/003-ireland/issue-003-ireland-fieldnotes.json', headline: 'issues/003-ireland/issue-003-ireland-headline.json' } },
    { key: '004-mexico', title: 'Issue 004 · Mexico', edition: 'mexico',
      note: 'The fourth written edition, and the first made for the Society design alone, with sections of its own: sixteen pages on Mexico, from the cornfield that became a volcano in 1943 to the ring the end of the dinosaurs left under Yucatán. Every frame is filled: the US Geological Survey’s photographs of Parícutin, W. H. Jackson’s Mexico and the Huexotzinco Codex of 1531 from the Library of Congress, objects from the Metropolitan Museum of Art, and monarchs and gray whales photographed by the people of iNaturalist, each credited under the picture. The drawings made for the issue: the map across the centre spread with the Valley of Mexico and the two long journeys, the volcano’s first week, the stones under the Zócalo to scale, the sinking lake bed, the codex and its key, the ball court, the branch of butterflies weighed, the whale timeline, Sor Juana’s Reply marked on the page, the crater edge, the cacao-bean prices, a patolli board to play on and next month’s Iceland.',
      files: { society: 'issues/004-mexico/issue-004-mexico-society.json' } },
    { key: '005-iceland', title: 'Issue 005 · Iceland', edition: 'iceland',
      note: 'The fifth written edition, in the Society design with sections of its own: sixteen pages on Iceland, from the winter of 1973, when Heimaey fought its volcano with the sea, to the shark in Arctic waters older than the Laki fires. Every frame is filled: the US Geological Survey’s photographs of Heimaey, NASA’s astronauts in training, the Reagan Library’s pictures of Höfði, scans of old books from Iceland’s National and University Library and other libraries, and puffins, plants and a Greenland shark photographed by the people of iNaturalist, each credited under the picture. The drawings made for the issue: the first night hour by hour, the lava of 1783 and the haze over Europe, Surtsey’s shrinking coast, the map across the centre spread, the North Atlantic crossings, the day off as a clock, the great auk’s rock, the shark’s lifetime, a tablut board to play on and next month’s Pompeii.',
      files: { society: 'issues/005-iceland/issue-005-iceland-society.json' } },
    { key: '006-italy', title: 'Issue 006 · Italy', edition: 'italy',
      note: 'The sixth written edition, in the Society design with sections of its own: sixteen pages on Italy, from the messages scratched on the walls of Pompeii to the day Padua’s cathedral filled to hear a woman examined for her doctorate. Every frame is filled: old prints and books from the Wellcome Collection, the Smithsonian Libraries, McGill University and a Polish academic library, Carlo Naya’s Venice from the Metropolitan Museum of Art, NASA’s Bay of Naples and Moon, Artusi’s cookbook of 1891 and Bingham’s Machu Picchu, each credited under the picture. Where photographing an Italian monument might have needed the state’s permission, the issue draws it. The drawings made for the issue: the wall of Pompeii, the bay and the hollows of the casts, the road of the lava at Catania, Galileo’s moons, logbook and finger, the leaning tower and its tilt, how to read a burnt scroll, the map across the centre spread with Venice’s high water, the Iceman and his kit, the road from Solferino, how Italy voted in 1946 and its June, and Fibonacci’s rabbits.',
      files: { society: 'issues/006-italy/issue-006-italy-society.json' } },
    { key: '007-peru', title: 'Issue 007 · Peru', edition: 'peru',
      note: 'The seventh written edition, in the Society design with sections of its own: sixteen pages on Peru, from the farmers already living at Machu Picchu when the explorer came in 1911 to the knotted cords that kept an empire’s accounts. Every frame is filled: Bingham’s and Eaton’s photographs of 1911–12, Guaman Poma’s drawings from the Royal Danish Library, Squier’s engravings and old prints from the Wellcome Collection, Fuentes’s street sellers of Lima, a khipu from the Cleveland Museum of Art, the US Geological Survey’s Yungay and NASA’s Peru from orbit, each credited under the picture. Peru protects photographs for seventy years, so every photograph is old, American government work or given to everyone by its museum; where none would do, the issue draws. The drawings made for the issue: the khipu that holds Strange but True, how to read a cord, the runners’ huts and the bridge three men measured, the frost nights of chuño, Carrión’s last days and Chávez’s flight, Peru cut through from the Pacific to the forest, the map, the two seas of the Niño, the medal of 1821, a causa on its plate and a khipu puzzle.',
      files: { society: 'issues/007-peru/issue-007-peru-society.json' } },
    { key: '008-india', title: 'Issue 008 · India', edition: 'india',
      note: 'The eighth written edition, in the Society design with sections of its own: sixteen pages on India, from the Assembly that met at eleven at night on 14 August 1947 and watched the clock to the samosa in Akbar’s kitchen. Every frame is filled: old prints, paintings and photographs from the Wellcome Collection, Yule’s and Hooker’s living bridges, the Gwalior zero from Epigraphia Indica, Bourne & Shepherd’s Adalaj of 1874, Schlagintweit’s watercolour of the snows, the pundit’s road to Lhasa, Anandibai Joshee’s portrait of 1888 and a Kangra drawing from the Cleveland Museum of Art, each credited under the picture. India now protects a photograph for its maker’s life and sixty years, so no photograph of 1947 is used; where none would do, the issue draws. The drawings made for the issue: the clock at half a minute to twelve, the day in two cities, the nine squares of Strange but True, 1729 in cubes, the rain gauge of Cherrapunji, the zero under two glasses, the stepwell cut in half, the map of India across the centre spread with the three lines in the north, the six towers and Peak XV, the pundit’s rosary, Anandibai’s six questions, a little Hobson-Jobson, Akbar’s khichri, a chaupar board to play on and next month’s Kenya.',
      files: { society: 'issues/008-india/issue-008-india-society.json' } },
    { key: '009-kenya', title: 'Issue 009 · Kenya', edition: 'kenya',
      note: 'The first issue in the Poster design: every page is one story, one picture and one line. The mothers who faced riot police in 1992 with a curse; two men who set out for an empty island, and a hat that came back; a record at actual size; the witness who swore that he had been bribed; a fort lost to a bowl of rice; and a T-shirt for a flag. The pictures are drawn for the issue from the record, or come from NASA, old plates and one free portrait, each credited on its page. Page 14’s day without a shadow is the only dated copy.',
      files: { poster: 'issues/009-kenya/issue-009-kenya-poster.json' } },
    { key: '010-china', title: 'Issue 010 · China', edition: 'china',
      note: 'The second issue in the Poster design. A boy who was to be beheaded under another man’s name; a carter with fifty days to keep two children alive; a blind musician who put his arms round a tape recorder; an ambulance that drove past its driver’s own front door; a joke about a funeral that came true; a contract for a cat; and one map of every journey in the issue, with no borders on it. The pictures are drawn for the issue from the record, or cut again from old plates, each credited on its page. Only page 14’s four Fridays in October 2027 are dated.',
      files: { poster: 'issues/010-china/issue-010-china-poster.json' } }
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
