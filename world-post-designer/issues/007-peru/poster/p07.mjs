import { fol, head, set, text, note, pic, rule, flood, RED, INK } from '../../../scripts/poster-kit.mjs';
// THE LONG STORY, right half. Sources: see p06. The picture: "Landing Place", E. E. Vidal, Picturesque Illustrations of Buenos Ayres and Monte Video, London 1820, facing p. 15 (aquatint; copy of the Getty Research Institute). Vidal p. 15: carts fetch the passengers.
const P = [
  'In August 1822 Juan Bautista lay dying on the deck of a ship in the Atlantic. He was seventy-five or so, and seasick, and could not chew the ship’s biscuit. The captain had built a shelter for his dog, and none for him. The friar went to the captain and begged, and begged again, and came back with an egg.',
  '“It restored me to life,” says Juan Bautista. The captain asked the others on board what great personage this was, to deserve so much from his companion.',
  'The companion need not have been there at all. In 1820 there was a revolution in Spain, and the new parliament let the Americans go: everyone who was locked up for his opinions. The friar was free. He gave up his own freedom until his friend should have the same. The old man asked, and was refused.',
  'But as a sick man he was given leave to cross the strait to Algeciras, and the friar with him. On the way to the quay Juan Bautista fell down eleven steep steps and broke his arm. Go, he told the friar, go without me. The friar was offended. How could he be asked to rob his friend of his care at the very moment when he needed it most? He would never go back to America, he said, if it meant leaving him among his enemies, and losing the pleasure of serving him. For twenty days he cooked, and carried the food to the hospital.',
  'In Algeciras a man sold them promises for eighteen months. Then they wrote one letter to a politician who had been a prisoner in Ceuta himself. The licence came by return of post. They sailed on 3 August 1822. Their stores for the voyage were five pounds of tobacco.',
  'After seventy days, and one egg, they came to Buenos Aires, where the river is so shallow that the passengers were fetched from their boats in carts.',
  'They were free.',
  'The government gave Juan Bautista a house, food and a pension, on condition that he tell his life. In 1781 he had not been able to sign his name; now the friar helped him. He told it in thirty-eight pages. They are full of anger at Spain and its kings, and of wonder at one man. “He has given me back to life.”',
  'He was still not home. In May 1825 he wrote to Simón Bolívar that he hoped to breathe the air of his own country, and was only waiting for the road over the mountains to open. We have found no answer. He died in Buenos Aires on 2 September 1827, about eighty years old, and nobody knows where in the cemetery he lies.',
  'What became of the friar we could not find out. When we last see him he has been granted a house, food and a pension together with the old man, and he is still at his friend’s side.',
];
export default [
  fol('Buenos Aires, 1822'),
  set(['They freed the friar but not his friend,', 'so the friar stayed.'], 10, 18, 312, 48, 57, { leading: 1.06 }),
  pic('n07-landing', 10, 68, 312, 210),
  note('The landing place at Buenos Aires, in a book of 1820, two years before they came. Aquatint after Emeric Essex Vidal.', 10, 279.5, 312, 8, { size: 11, align: 'right' }),
  text(P, 10, 290, 312, 175, 4, { size: 15.2, leading: 1.355, indent: true, gutter: 6.5 }),
  pic('n-bead', 186.2, 199.6, 4, 4),      // one of the ten lost beads (page 15)
];
