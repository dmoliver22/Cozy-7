import { fol, set, text, note, pic, RED, INK } from '../../../scripts/poster-kit.mjs';
// The flowerpot of Leon, 2 June 1970. EC70 = El Comercio, 3 June 1970, reprinted 23 July 2021 (times, goals, Aramburu in the dressing room, the streets of Lima); EP = El Peruano, June 2020 (Chale, Cubillas "en parte contentos", Fernandez: they heard the next day); Somos = El Comercio, 2020 (safety pins, the torn shirt, the nephew's version, the earth from the gardens); Andina, 2 June 2015 (Chale); INDECI for the dead. Notes: research_notes/new-look/G, story 1.
// Not to say: that the earth won the match; that they learned of the earthquake just before kick-off; the size of the pot; who cheered in the ruins.
const P = [
  'On Sunday 31 May 1970, at 3.23 in the afternoon, the earth shook in the north of Peru, and more than seventy thousand people died. In Mexico that same day the World Cup began. Peru was playing in it for the first time in forty years.',
  'The players were shut away in their camp and heard of it only the next day. On the Tuesday they had to play Bulgaria. They fastened black ribbon to their red sleeves with safety pins, and stood for a minute’s silence.',
  'At half-time they were losing 1–0.',
  'Then Javier Aramburú Menchaca, who was travelling with the team, came into the dressing room with soil in his hands. “Lads,” he said, as the midfielder Roberto Chale remembered it, “soil of Peru: kiss it!” They were hardly more than boys. They kissed it. “And we went out,” said Chale, “and played like beasts.”',
  'The soil took its time. Five minutes after the break Bulgaria had a free kick. The ball slid through the hands of Peru’s goalkeeper and rolled slowly, slowly into the net. 2–0.',
  'One minute later Alberto Gallardo scored. Five minutes after that, Héctor Chumpitaz scored. And in the seventy-third minute young Teófilo Cubillas went past three men and it was 3–2. His team-mates pulled at him so hard that they tore his shirt.',
  'In Lima people ran out into the streets. Cars hooted, and lorries went by full of people shouting “Arriba Perú!”, “Up with Peru!” It was two days after the earthquake. “Thank God we could give that joy back to the people of Peru,” Cubillas said long afterwards. “That made us, in part, happy.”',
  'Some time later the players found out about the soil. There had been a flowerpot outside the dressing-room door.',
  'They have told the story for years, laughing, and never quite the same way twice. In one version Aramburú smashes the pot on the floor and shouts at them to step on it. In another he tells them that it comes from the ruins. Only one thing never changes. It was from Mexico.',
];
export default [
  fol('León, Mexico, 1970. Ninety minutes'),
  set(['The players kissed the soil of Peru.', 'It came from a flowerpot in Mexico.'], 10, 19, 312, 47, 59, { leading: 1.06 }),
  pic('n13-pot', 128, 68, 194, 397),
  note('13', 130, 344, 36, 9, { size: 17, weight: 700, align: 'left' }), note('Dermendzhiev', 130, 350.6, 36, 7, { size: 13, align: 'left' }),
  note('50', 130, 199, 42, 9, { size: 17, weight: 700, align: 'left' }), note('Bonev', 130, 205.6, 42, 7, { size: 13, align: 'left' }),
  note('51', 297, 163, 25, 9, { size: 17, weight: 700, align: 'left' }), note('Gallardo', 297, 169.6, 25, 7, { size: 13, align: 'left' }),
  note('56', 262, 157, 32, 9, { size: 17, weight: 700, align: 'left' }), note('Chumpitaz', 262, 163.6, 32, 7, { size: 13, align: 'left' }),
  note('73', 250, 112, 50, 9, { size: 17, weight: 700, align: 'left' }), note('Cubillas', 250, 118.6, 50, 7, { size: 13, align: 'left' }),
  note('Half-time', 130, 225, 40, 7, { size: 13, weight: 700 }),
  note('Every goal stands at its minute. Black: Bulgaria. Red: Peru.', 130, 420, 44, 36, { size: 13, leading: 1.35 }),
  text(P, 10, 76, 112, 389, 1, { size: 15.9, leading: 1.37, hyphens: false, indent: true }),
  pic('n-bead', 165.0, 371.0, 4, 4),      // one of the ten lost beads (page 15)
];
