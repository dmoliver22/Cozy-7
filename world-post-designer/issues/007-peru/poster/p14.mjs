import { fol, set, text, note, pic, rule, RED, INK } from '../../../scripts/poster-kit.mjs';
// J. M. Gorriti, Cocina eclectica, Buenos Aires 1890: "Sopa teologa" (Clorinda Matto de Turner) and "Sopa de te para desayuno" (Eulalia Deheza de Carreno); S. B. Guardia in Las mujeres en la Guerra del Pacifico, CEMHAL 2023, pp. 27-29 (archbishop 23 August 1890; attack March 1895; departure 25 April 1895). July 2027: Andina; DL 713 and Ley 31822; the sky computed by us with PyEphem. Notes: research_notes/new-look/M, sections 2 and 3.
// Not to say: that the soup was her answer to the archbishop; that she was certainly excommunicated; that anybody has cooked it.
const A = ['TURKEY', 'HEN', 'PIGEONS', 'BEEF', 'LAMB'];
const MONTH = [
  ['Tuesday 6 July', 'Teacher’s Day. At nightfall a thin Moon stands two fingers from Jupiter, west-north-west.', 110, 369, 15],
  ['Thursday 15 to Sunday 18', 'Paucartambo, near Cusco, dances in masks for the Virgin of Carmen. Friday is the great day.', 110, 389, 15],
  ['Friday 23', 'Air Force Day, a public holiday.', 110, 409, 9],
  ['Sunday 25', 'Pisco Day.', 110, 423, 9],
  ['Wednesday 28 and Thursday 29', 'Independence, declared in Lima in 1821. Two days off.', 110, 437, 15],
  ['The sun in Lima', 'On the first it is up from 6:29 to 17:55, on the last from 6:27 to 18:02. July is winter.', 220, 369, 15],
  ['And on 10 August, the Moon hides a star', 'Red Antares, the heart of the Scorpion, goes out over Cusco at 22:19 and comes back at 23:12. In Arequipa it is gone from 22:11 to 23:16. In Lima the Moon only just covers it. In Trujillo, Piura and Iquitos it misses.', 220, 389, 33],
];
export default [
  fol('The table, and the month ahead'),
  set(['Five kinds of animal went into this', 'soup, to help the friars explain God.'], 10, 20, 312, 46, 55, { leading: 1.1 }),
  ...A.map((t, i) => set([t], 10, 72 + i * 29.2, 118, 34, 88, { align: 'center', leading: 1, ...(i === 9 ? { color: RED } : {}) })),
  pic('n14-tureen', 10, 207, 118, 72),
  pic('n14-matto', 228, 74, 94, 94 * 2010 / 1560),
  note('Clorinda Matto de Turner in El Perú Ilustrado, Lima, 8 October 1887. Drawn by E. San Cristóval.', 228, 197, 94, 14, { size: 11.5 }),
  text(['Clorinda Matto de Turner of Cusco edited a weekly in Lima, and had written a novel about a village ill-treated by its own priests and officials. In August 1890 her magazine printed a Brazilian story about Christ and Mary Magdalene. The archbishop condemned her and forbade people to read it.',
    'That October a cookbook came out in Buenos Aires. Her friend Juana Manuela Gorriti had asked women for their best dishes. Clorinda sent a soup. We do not know if she sent it before the trouble, or after.'], 140, 74, 80, 136, 1, { size: 15, leading: 1.36, indent: true }),
  rule(140, 214, 182, { thickness: 1.2 }),
  set(['Soup for theologians'], 140, 217, 182, 12, 26),
  text(['“Here goes the richest and most substantial confection that ever left the hands of a cook. It was part of the sumptuous feasts with which the Augustinian Fathers of Lima entertained the guests invited to their theological conferences …',
    'It is made of a broth of turkey, hen, pigeons, beef and lamb, the head and feet of the same, and a handful of chickpeas: all this, salted to taste, cooked over a slow fire in a covered pot.',
    'Put into the tureen beforehand small pieces of bread cut in the shape of dice and fried in lard or butter; carrots, green peas, cabbage (all cooked in a separate broth); onions soaked in salt and hot water. Besides, all the giblets of the birds … chopped small, with slices of hard-boiled egg.',
    'Over all this pour the broth, boiling hot; cover the tureen again, let it rest ten minutes, and serve.',
    'This nourishing food … must have strengthened the brains of those illustrious gentlemen to explore the nebulae of that science, so holy in name and yet so vain, and to flutter like great blundering flies, without understanding it, around the eternal light: God.',
    'Meanwhile I beg you: make use, yourself, of this powerful agent of life, so that, with me, this Lima may see you again, which loves you and misses you.”'], 140, 230, 182, 116, 2, { size: 13.6, leading: 1.33, indent: true, gutter: 7 }),
  text(['Her letter begs Gorriti to come back to Lima. In March 1895, in a civil war, Clorinda’s house was attacked and her press destroyed. In April she left Peru. She went to live in Buenos Aires.'], 10, 285, 118, 50, 1, { size: 15, leading: 1.36, indent: false }),
  rule(10, 350, 312, { thickness: 1.2 }),
  set(['For breakfast,', 'tea with a spoon'], 10, 355, 90, 24, 27, { leading: 1.08 }),
  text(['Eulalia Deheza de Carreño of Lima sent this one to the same book. Cover the bottom of the tureen with slices of bread and fresh butter. Sprinkle them with sugar, cinnamon and a very little clove. Pour on a very strong tea, and twice as much good milk.',
    'Gorriti had once been given a tea so fine that she could drink no other. “You shall take it in this soup,” Eulalia told her.'], 10, 380, 90, 85, 1, { size: 13.6, leading: 1.33, indent: true }),
  set(['July 2027: look up, then dance'], 110, 355, 212, 12, 27),
  ...MONTH.flatMap(([d, t, x, y, h]) => [note(d, x, y, 102, 8, { size: 13, weight: 700 }), text([t], x, y + 5.6, 102, h, 1, { size: 13.6, leading: 1.3, indent: false, gap: 0 })]),
  pic('n-bead', 91.8, 233.0, 4, 4),      // one of the ten lost beads (page 15)
];
