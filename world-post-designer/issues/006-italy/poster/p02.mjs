import { fol, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// Angela and Cesare Casella. l'Unità: 13 June 1989 p. 7; 14 June p. 6; 15 June pp. 1, 7; 16 June p. 5; 17 June printed p. 9; 20 June; 31 January 1990 pp. 1, 3; 1 February p. 3; 2 February p. 7. Barbieri and Mete, Modern Italy, 2021 (CC BY 4.0). Il Giorno, 29 January 2020. Notes: research_notes/new-look/A, story 1.
// Not to say: that her protest freed him; that she was chained at San Luca; the tent for weeks; names of the girl, the arrested man, any family; "sanctuary"; the longest kidnapping. 510 is the card's figure; the count was 513.
const P = [
  'It was market day in Platì, a village in the mountains of Calabria, in the far south of Italy. Beside a telephone box that nobody used any more, a thin woman from the north sat down. Round her neck was a heavy chain, fastened with a big padlock. Next to her stood a card.',
  'Her name was Angela Casella. Her son Cesare, a student of eighteen, had been seized at the gate of the family’s house in Pavia, near Milan. At Easter the kidnappers had sent a photograph. In it he wore the same kind of chain.',
  'His parents had already paid a billion lire, at a lonely crossroads in these mountains. When would he see his son, the father asked. “Tomorrow.” Then came silence, and the price went up and up: five billion, or he dies.',
  'For most of seventeen months she had sat at home and waited for a call. Now she had come to fetch him herself. A reporter had asked whether the kidnappers might have turned Cesare against his own family. “I know it is horrible,” she said, “but I hope they have done it. My hope is that the strength of despair, and hatred of us, will keep him alive … Let him hate us … I say it with my mouth, not with my heart.”',
  'The market stopped. Hundreds of people came into the street to put their arms round her. The women wept. So did she.',
  'She spoke to the women of Calabria, “because a mother understands me”. The day before, in San Luca, a little girl whose own father was in prison had read a letter to the kidnappers aloud: “Free him! Give the son back to the mother!”',
  'The morning after Platì, in Ciminà, she chained her ankle to the one big tree in the square. Only thirteen people signed her notebook. But the old men at the bar said that their wives had been crying in front of the television. And a mother came, with a small child on her arm. Many had wanted to come, she said. They had been ashamed.',
  'That night Angela Casella slept in a tent in the flower beds of the town hall at Locri. The prime minister spoke on television of a “strange handling by the family”. She answered: “His children are in Rome, and safe. Mine is on the mountain.”',
  'After little more than a week she was persuaded to leave, without her son. “I no longer feel alone,” she said.',
  'At Christmas the carabinieri set a trap for the men who came to collect more money, and caught one of them. Five weeks later the others walked Cesare ten kilometres through the dark, tied him to a tree and ran. He worked himself loose. Two cars did not stop for him. Then he found a house. “I am Casella,” he said. “The one who was kidnapped.”',
  'The telephone rang at last. “My Cesare, is it really you?” “It’s me, Mamma. I’m coming home.”',
  'Had he learned to hate her? His guards had torn pages out of the newspapers before they let him read. They never thought of the magazines. So one day, in a hole in the mountain, with a chain round his neck, he had turned a page and seen his mother, in chains.',
];
const ev = (t, x, y, w, o = {}) => note(t, x, y, w, o.h || 7, { size: 12.4, color: RED, weight: 700, ...o });
export default [
  fol('Italy, 1988 to 1990. One link for every day that he was gone.'),
  pic('n02-days', 10, 18, 312, 444),
  ev('18 January 1988: seized at the gate', 29.5, 24.4, 110), ev(['30 January', '1990: free'], 17.5, 30.2, 34, { h: 13 }),
  ev(['14 August', '1988:', 'the ransom', 'is paid'], 287, 130, 28.6, { align: 'right', h: 24 }),
  ev('Easter 1989: the photograph', 141, 450.8, 100, { align: 'center' }),
  ev('14 June 1989: her chain', 22, 450.8, 80),
  ev(['Christmas', '1989:', 'the trap'], 17.5, 84, 30, { h: 19 }),
  set(['Kidnappers chained up her son. She went', 'to find him, and chained herself up too.'], 18, 41.5, 296, 50, 46, { align: 'center', leading: 1.12 }),
  pic('n02-card', 73, 92, 186, 186 * 84 / 196, { }),
  note('“My son has been chained like this for 510 days.” Her card, in our lettering. The true count was 513.', 66, 173.5, 200, 12, { size: 11, align: 'center' }),
  text(P, 24, 187, 284, 251, 4, { size: 16.1, leading: 1.33, indent: true, gap: 0, gutter: 6 }),
  note('On his first day home Cesare Casella gave his mother most of the credit for his freedom; the magistrate gave it to the arrest at Christmas. From reports in l’Unità, then the Communist Party’s daily, whose reporter was there, from “Modern Italy” (2021) and from his interview in Il Giorno (2020).', 24, 440.5, 284, 10, { size: 9.4 }),
];
