import { fol, flood, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: James Bruce, Travels, 1790, II, pp. 597-607 (Wellcome Collection, Public Domain Mark): the straws, the eleven princes, the pretended illness and death, the Lion and the Lamb, the queen's answer. The royal chronicle of Iyasu II (Guidi, Annales regum Iyasu II et Iyo'as, 1910-12), pp. 55-80 and 99-100, page images read by us for the speech, the joke and the 380 mirrors. Notes: research_notes/I, 1.
// Order in Bruce: the queen speaks while the king lies "ill"; then his death is given out, the town rejoices, and he is back on the day of the burial. Not to say: that the hunt for the name is history; that the mirrors made people ill (the chronicle says so); "first queen"; "thirty years" without Bruce.
const T = [
  'King Bakaffa lay in bed and pretended to be dying. It was a trap. Somewhere in his kingdom lived a Walatta Georgis, and he wanted to know who it was.',
  'A priest, reading the future from straws on a pool, had told him that a Walatta Georgis would rule after him for thirty years. The king said nothing to anybody. But people began to disappear. Eleven princes lost their lives over the name.',
  'Only Queen Mentewab and one officer were with him now. Strange, said the king, that this person never turned up. The officer thought that it might be a trick of the devil. Mentewab had been sitting there lost in silence. She asked her husband to tell her all of it again. Then she laughed. What she said is on the torn page.',
  'She had been baptised Walatta Georgis. It means “daughter of George”. And he had been killing princes.',
  'Still, the trap was set. The king’s death was announced, and the town was so glad that nobody tried to hide it. On the day of the funeral he was back in his usual seat, with the queen and their little son sitting below him. Everybody ran. At the palace gate stood two great drums. The Lion was beaten for war and punishment, the Lamb for peace. They waited for the Lion. They heard the Lamb. He forgave them all, and he never hunted for the name again.',
  '“This the queen often told me,” says James Bruce, a Scottish traveller. The royal chronicle has no hunt in it. But it does give her name in baptism, and it is the same one.',
  'And she did rule after him, with her small son. In 1732 rebels attacked the palace. Some of her lords wanted to march out. “By nature I am a woman,” the chronicle has her say. “But the gift I had from God equals that of the male of males.” She had sent for help, and she made them wait. The hungry fighters told each other what they would like to eat. “I should like some help,” said one. It came. Its men also burned the Muslim quarter and killed many people there.',
];
export default [
  fol('Gondar, 1720s and 1730s'),
  flood(10, 18, 312, 447, RED),
  set(['The king faked his death', 'to find out whom to fear.', 'It was his wife.'], 18, 21, 300, 84, 74, { color: CREAM, leading: 1.03 }),
  pic('e04-torn', 18, 105, 250, 100),
  note(['Queen Mentewab answers the king, in James Bruce’s book of 1790. “Welleta” is Walatta, “I doubt so” meant “I suspect so”, and the long f is an s. The other half of this page is in our Australia issue.'], 272, 124, 44, 80, { size: 12.6, color: CREAM }),
  text(T, 18, 211, 296, 134, 3, { size: 15.2, leading: 1.37, color: CREAM, gutter: 8 }),
  pic('e04-mirrors', 92, 348, 226, 117),
  text(['Then she finished her church. On its roof she had a red cloth laid, and on the cloth 380 mirrors. From far off, people asked if it was on fire. Several in the town fell ill from the glare, says the chronicle.', 'All 380 are here.'], 18, 352, 78, 110, 1, { size: 15.2, leading: 1.37, color: CREAM, indent: false, gap: .5 }),
];
