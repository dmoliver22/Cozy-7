import { fol, flood, set, text, note, pic, RED, INK, CREAM } from '../../../scripts/poster-kit.mjs';
// BAP Pacocha, 26 and 27 August 1988. R = C. A. Harvey and J. Carson, The B.A.P. Pacocha (SS-48) Collision, US Navy, NSMRL SP89-1, 1989, pp. 1-11, 14 and Appendix 3; EC = El Comercio, 12 October 2020 (Franz Gomez's own account: the cake, the 13 bottles, the notes in his socks); El Comercio 2018 and La Republica (Cotrina and the nun); the Vatican's text of the beatification, Dubrovnik, 6 June 2003. Notes: research_notes/new-look/H, story 1.
// Not to say: that he shut the hatch by strength; that the Pope spoke of the submarine; who was to blame; medical notes, or who argued; "all survived".
const P = [
  'Friday 26 August 1988, just after sunset. The submarine Pacocha is going home to Callao, on the surface, with her hatches open. In ten minutes she will be in port. A Japanese fishing ship, “lit up like a Christmas tree”, runs into her from behind. In about five minutes she is on the bottom of the sea, forty-three metres down.',
  'There were forty-nine men aboard. Twenty-three got out into the cold water, and twenty of those lived. The captain, Daniel Nieva, died closing the hatch of the bridge, and three men in the flooded rooms at the stern.',
  'The navy was searching, and knew nothing for certain. At ten to nine a red flare came up from the bottom. Its light showed swimmers in the water, and no submarine. Down there, in the dark of the forward rooms, somebody called the roll. Twenty-two men answered.',
  'Divers came and knocked on the hull. The men knocked back. Nobody could make out what was meant, so in the night they began to push notes out through the signal tube.',
  'At six they had breakfast: a cake and thirteen bottles of pop. It was all there was.',
  'A rescue bell was on its way from the United States, and kept on being on its way. By ten the air was so foul that the men were panting. They voted, and all but one were for swimming.',
  'Lieutenant Franz Gómez was the most experienced diver among them, and would go first. “It was simple,” he said. “We died below or we died above.” So the others wrote to their families, on scraps of paper, and gave them all to him. He put them in his socks.',
  'To get out, you stood in a small chamber while the sea came in, and then opened the door and went up with no air but what was in you. The water was so cold that the first men were sure it would kill them. They stood there and argued for at least ten minutes about who should go. Then they went.',
  'There were six groups, and it took until evening. Lieutenant Roger Cotrina brought up two men who could not swim. “I saw only bubbles,” he said. The last three reached the light at five past six. All twenty-two were out, twenty-three hours after the ship went down.',
  'What became of the letters in the socks we could not find out. But all the men who had written them came up too.',
  'Twenty of the twenty-two were ill from coming up too fast. Carlos Grande died the next day, and Alberto Reyes two years later.',
  'And one question stayed behind. When the sea came in, Cotrina had been on the ladder, trying to shut the hatch over those twenty-two men. Open, it would have drowned them all. The water threw him down. Then the hatch shut.',
  'The American navy doctors who questioned the survivors think that the sea slammed it. Cotrina, as he fell, had called on a dead Croatian nun he had read about, Marija Petković. “Lieutenant Cotrina considered this a miracle,” the Americans wrote in their report. The Church came to think so too. In 2003 John Paul II declared her blessed.',
  'The doctors say the sea. Cotrina says the nun. They agree on one thing. It shut.',
];
export default [
  fol('Off Callao, 1988. Twenty-three hours'),
  flood(10, 18, 312, 447, INK),
  set(['A lieutenant swam up from the', 'sunken submarine with everyone’s', 'letters in his socks.'], 18, 22, 296, 62, 53, { color: CREAM, leading: 1.08 }),
  pic('n10-swimmer', 190, 92, 124, 366),
  text(P, 18, 92, 168, 368, 2, { size: 15.2, leading: 1.36, indent: true, color: CREAM, gutter: 6 }),
  pic('n-bead', 276, 386, 4, 4),      // one of the ten lost beads (page 15)
];
