import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED, WHITE } from '../../../scripts/poster-kit.mjs';
// Geysir, 14 September 1950, and the ski-Dakota. American-Scandinavian Review, March 1951, pp. 14-15 (Haukur Snorrason, with two of the rescuers); Vísir 11 December 2022 (Haukur Alfreðsson: six metres, 29 days, dug out twice, the drums, 7 May; the yoke fetched in October 2022, 300 kilos, levered up with the drums); TIME 1970, "The Hippie Carrier" ($700, $75,000); Vísindavefurinn 14955 (the wreck travels). Notes: research_notes/new-look/A, story 1.
// Not to say: that the dogs were saved; seven metres as a fact; that anybody was unhurt; whose fault it was.
export default [
  fol('Reykjavík, 7 May 1951: a crowd at the airfield'),
  pic('n11-plane', 10, 18, 312, 236),
  flood(16.8, 170.4, 13, 9, WHITE), set(['6 m'], 17.5, 171, 24, 10, 22, { color: INK }),
  note(['Our drawing. Men, snow and aeroplane are to one scale.'], 10.5, 251, 200, 5, { size: 9.4 }),
  set(['They bought an aeroplane', 'for $700. Then they had to', 'dig six metres down for it.'], 17, 24, 302, 92, 79, { color: WHITE, leading: 1.03 }),
  set(['6 people'], 10, 258, 100, 26, 62, { color: RED }), set(['29 days'], 115.7, 258, 100, 26, 62, { color: RED }), set(['$75,000'], 221.3, 258, 100, 26, 62, { color: RED }),
  note(['were on the aeroplane it had come to help. All lived.'], 10.5, 282, 100, 6, { size: 11 }), note(['is how long it took to get it off the ice.'], 116.2, 282, 100, 6, { size: 11 }), note(['is what the next buyer paid them for it.'], 221.8, 282, 100, 6, { size: 11 }),
  text([
    'In the spring of 1951 some men from an Icelandic airline went up on the glacier Vatnajökull with shovels, to get the aeroplane they had bought. It was a Dakota on skis, and a winter’s snow had come down on it. They dug it out. Then they had to dig it out again. (Nobody says why. We suspect the wind.)',
    'It was there because of another aeroplane. In the night of 14 September 1950 the airline’s own Geysir, with six people on board, had flown into the ice in a gale and turned over. The radio operator, Bolli Gunnarsson, worked for days on his broken transmitter. The stewardess, Ingigerður Karlsdóttir, was hurt, and sat and sewed: it was the clothing she made, one of the rescuers wrote, “that kept the crew from freezing”. On the fourth day a patrol ship picked up a signal. They were somewhere on a glacier, and all alive.',
    'An American Dakota landed on skis to fetch them, and there it stuck. Nine Icelanders skied seven hours across the ice and brought everybody down on foot, the airmen who had come to the rescue as well. They pulled Ingigerður on a sledge.',
    'The Americans gave their aeroplane up. The airline, Loftleiðir, had lost one and was in trouble, and so it bought this one as scrap. When the snow was off, the men hauled it down to a plain of lava, and set out oil drums to show where it must leave the ground. It was high in the air before it passed them.',
    'A crowd was waiting in Reykjavík. The airline named it Jökull, Glacier, and sold it for a hundred times what it had paid. The airline lived. Twenty years later it was flying young Americans to Europe so cheaply that TIME called it “the hippie carrier”.',
    'Geysir is still in the ice, and still travelling: about two and a half kilometres so far. She should come out, in pieces, in a few hundred years, or much sooner if the ice melts fast.',
  ], 10, 293, 312, 168, 3, { size: 17.4, leading: 1.33, gutter: 7, hyphens: false }),
];
