import { fol, set, text, note, pic, rule, RED, INK } from '../../../scripts/poster-kit.mjs';
// J. M. Gorriti, Cocina eclectica, Buenos Aires 1890: "Sopa teologa" (Clorinda Matto de Turner) and "Sopa de te para desayuno" (Eulalia Deheza de Carreno); S. B. Guardia in Las mujeres en la Guerra del Pacifico, CEMHAL 2023, pp. 27-29 (archbishop 23 August 1890; attack March 1895; departure 25 April 1895). July 2027: Andina; DL 713 and Ley 31822; the sky computed by us with PyEphem. Notes: research_notes/new-look/M, sections 2 and 3.
// Not to say: that the soup was her answer to the archbishop; that she was certainly excommunicated; that anybody has cooked it.
const A = ['TURKEY', 'HEN', 'PIGEONS', 'BEEF', 'LAMB'];
const MONTH = [
  ['Tuesday 6 July', 'At nightfall a thin Moon stands two fingers from Jupiter, west-north-west.', 15],
  ['Thursday 15 to Sunday 18', 'Paucartambo, near Cusco, dances in masks for the Virgin of Carmen.', 15],
  ['Wednesday 28 and Thursday 29', 'Independence, declared in Lima in 1821. Two days off.', 15],
  ['Tuesday 10 August', 'The Moon hides a star. Red Antares, the heart of the Scorpion, goes out over Cusco at 22:19 and comes back at 23:12.', 21],
];
export default [
  fol('The table, and the month ahead'),
  set(['Full of this soup, the theologians', 'fluttered around God like flies.'], 10, 19, 312, 47, 57, { leading: 1.06 }),
  ...A.map((t, i) => set([t], 10, 69 + i * 28.6, 118, 34, 88, { align: 'center', leading: 1, ...(i === 9 ? { color: RED } : {}) })),
  pic('n14-tureen', 10, 212, 118, 72),
  pic('n14-matto', 228, 74, 94, 94 * 2010 / 1560),
  note('Clorinda Matto de Turner in El Perú Ilustrado, Lima, 8 October 1887. Drawn by E. San Cristóval.', 228, 197, 94, 14, { size: 11.5 }),
  text(['Clorinda Matto de Turner of Cusco edited a weekly in Lima, and had written a novel about a village ill-treated by its own priests and officials. Her magazine printed a Brazilian story about Christ and Mary Magdalene. In August 1890 the archbishop condemned her and forbade people to read the magazine.',
    'That October a cookbook came out in Buenos Aires. Her friend there, the old writer Juana Manuela Gorriti, had asked women for their best dishes. Clorinda sent a soup. We do not know if she sent it before the trouble, or after.'], 140, 74, 80, 136, 1, { size: 15, leading: 1.36, indent: true }),
  rule(140, 210, 182, { thickness: 1.2 }),
  set(['Soup for theologians'], 140, 212.5, 182, 12, 26),
  text(['“Here goes … the richest and most substantial confection that ever left the hands of a cook. It was part of the sumptuous feasts with which the Augustinian Fathers of Lima entertained the guests invited to their theological conferences …',
    'It is made of a broth of turkey, hen, pigeons, beef and lamb, the head and feet of the same, and a handful of chickpeas: all this, salted to taste, cooked over a slow fire in a covered pot.',
    'Put into the tureen beforehand small pieces of bread cut in the shape of dice and fried in lard or butter; carrots, green peas, cabbage (all cooked in a separate broth); onions soaked in salt and hot water. Besides, all the giblets of the birds … chopped small, with slices of hard-boiled egg.',
    'Over all this pour the broth, boiling hot; cover the tureen again, let it rest ten minutes, and serve.',
    'This nourishing food … must have strengthened the brains of those illustrious gentlemen to explore the nebulae of that science, so holy in name and yet so vain, and to flutter like bluebottles, without understanding it, around the eternal light: God.',
    'Meanwhile I beg you: make use, yourself, of this powerful agent of life, so that, with me, this Lima may see you again, which loves you and misses you.”'], 140, 224.5, 182, 112, 2, { size: 13.4, leading: 1.33, indent: true, gutter: 7 }),
  text(['In the end it was Clorinda who went to Buenos Aires. In March 1895, in a civil war, her house was attacked and her press destroyed. In April she left Peru.'], 140, 335, 182, 17, 1, { size: 14.2, leading: 1.34, indent: false, gap: 0 }),
  pic('n14-gorriti', 10, 290, 118, 118 * 1976 / 1396),
  note('Juana Manuela Gorriti at her desk, from her own book of 1892.', 10, 457.5, 118, 7.5, { size: 10.5 }),
  rule(140, 354, 182, { thickness: 1.2 }),
  set(['The old writer refused', 'ordinary tea. Her friend', 'sent her soup instead:', 'tea soup.'], 140, 358, 87, 40, 23.5, { leading: 1.08 }),
  text(['Eulalia Deheza de Carreño of Lima sent this one to the same book. Cover the bottom of the tureen with slices of buttered bread. Sprinkle them with sugar, cinnamon and a very little clove. Pour on a very strong tea, and twice as much good milk.',
    'Gorriti had once tasted a tea so fine that she could drink no other. “You shall take it in this soup,” Eulalia told her.'], 140, 399, 87, 66, 1, { size: 13.8, leading: 1.33, indent: true }),
  set(['July and August 2027'], 235, 358, 87, 11, 23.5, { leading: 1.08 }),
  ...MONTH.reduce(([o, y], [d, x, h]) => [[...o, note(d, 235, y, 87, 7, { size: 13, weight: 700 }), text([x], 235, y + 6, 87, h, 1, { size: 13.6, leading: 1.3, indent: false, gap: 0 })], y + h + 6.6], [[], 370.5])[0],
  pic('n-bead', 91.8, 233.0, 4, 4),      // one of the ten lost beads (page 15)
];
