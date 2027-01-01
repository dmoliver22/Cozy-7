import { fol, set, text, note, pic, RED } from '../../../scripts/poster-kit.mjs';
// Dominga Gutierrez and Maria Hurtado, Arequipa 1831. The church file printed by M. J. Bustamante de la Fuente, La Monja Gutierrez, 2nd ed. 2005: pp. 44 (prioress's letter), 47 (the bishop's order of 10 March 1831: the shop, the tolling), 49 (nobody dared to look), 51 (the mayor), 61-64 (Dominga to Rome, 10 June 1831, and her own postscript), 68-69 (twenty signatures), 92-93 (the ruling of 16 March 1832: Maria Hurtado), 94 (Rome), 97-102 (the doctor, Maria de los Dolores, the will); Relacion del pleyto, Arequipa 1832, pp. 4, 5, 23; Flora Tristan, Peregrinations d'une paria II, 1838, p. 278. Notes: research_notes/new-look/D, story 1.
// Not to say: Santa Rosa; that she fled for love; that Dolores was, or was not, her daughter; that the city was fooled for months; that she watched the funeral; that the helper was enslaved.
// The pictures: M. A. Fuentes, Lima; or, Sketches of the Capital of Peru, Paris 1866. The nun is "a Carmelite" of Lima: Dominga's order, not Dominga. The bishop is J. S. de Goyeneche, shown as archbishop of Lima, some thirty years after the story.
const P = [
  'On the morning of 7 March 1831 the bells of the convent of Santa Teresa in Arequipa began to toll for a dead nun, Dominga Gutiérrez. In a shop across the street Dominga Gutiérrez sat and listened to them.',
  'She had been fourteen when she went in, and it was for life. Twice she meant to get out, and twice something stopped her. After ten years she found another way.',
  'Two women helped her, one inside the walls and one outside. They went to the hospital of San Juan de Dios, where a woman called María Hurtado lay dead, said that she was their relative, and took her away as if to bury her. That night they carried her into the convent. Dominga dressed the dead woman in her own habit and laid her in her own bed. Then she burned the face, so that nobody would know it. The nuns were to think that she had had a fit and knocked over the light.',
  'At eleven she walked out, and she did not go far. The women had rented that shop. There she waited, the bishop wrote, “to see whether her sisters truly believed her dead”.',
  '“Last night the Lord was pleased to take our daughter Dominga,” the prioress wrote to him. Later she swore that she had not had the courage to look at the body. Those who had looked said that it looked like Dominga, it was so wasted. On 8 March the convent buried María Hurtado with all the pomp due to a nun, and Dominga’s family in mourning. People were still weeping, says a pamphlet of the next year, when the whisper began: she is alive.',
  'The bishop opened a case against her. The mayor believed that she was not free to speak, and a judge came at night to set her free. She asked him whether they were all mad. She was with her own family and needed no rescue. Then she must sign for everything she had said, he told her. “I’ll give you twenty signatures,” said Dominga.',
  'She asked Rome to undo her vows, and gave her reasons. Under the long letter she added one more in her own hand, because she could not trust it to the clerk: “the terror, the panic, I have had of my mother”. Her family, the mayor wrote, was mourning her life more than it had mourned her death.',
  'Rome let her live outside, but held her to her vow of chastity. In 1834 the French traveller Flora Tristan, whom you will meet again on page 12, found her in a dress of pink silk. “The woollen veil I married is still there on my head,” Dominga told her. “It parts me from the world for ever.”',
  'In the end she got away to Lima. There was an old doctor there, and there was a girl, Dolores. When the girl married, the parish was told that she was the child of the doctor and of Dominga. In her will Dominga declared that she was “by divine mercy” still a virgin and had never adopted a child, and left the girl everything. Years later, in Spain, Dolores called Dominga her mother.',
  'And the woman in the grave? A judge found that to burn her body had been “no crime whatever”. No doctor had looked at her, said the pamphlet, and nobody knew what she had died of. The death and burning of a woman deserved the city’s alarm, it thought, “however poor and wretched she was”. She was buried under another woman’s name. This was hers.',
];
export default [
  fol('Arequipa, 1831. Listen for the bells'),
  pic('n04-nun', 10, 18, 138, 138 * 2240 / 1710),
  set(['To get out of', 'the convent, she', 'had to be dead.', 'So she sent', 'for a body.'], 154, 18, 168, 126, 71, { leading: 1.0 }),
  pic('n04-goyeneche', 154, 145, 47, 55.2),
  text(['Bishop Goyeneche would rather weep for her death, he wrote, than for what she had done.'], 206, 153, 116, 24, 1, { size: 16.5, leading: 1.3, gap: 0, indent: false }),
  note('Seen here some thirty years later. The nun is a Carmelite of Lima, of Dominga’s order. Both are from a book of 1866. We know of no picture of Dominga.', 206, 180, 116, 21, { size: 12, leading: 1.3 }),
  text(P, 10, 206, 312, 214, 4, { size: 14.7, leading: 1.34, indent: true, gutter: 6.5 }),
  set(['MARÍA HURTADO'], 10, 422, 312, 43, 117, { align: 'center', leading: 1 }),
  pic('n-bead', 120.9, 113.0, 4, 4),      // one of the ten lost beads (page 15)
];
