import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED, WHITE } from '../../../scripts/poster-kit.mjs';
// Geysir, 14 September 1950, and the ski-Dakota. American-Scandinavian Review, March 1951, pp. 14-15 (Haukur Snorrason, with two of the rescuers); Vísir 11 December 2022 (Haukur Alfreðsson: six metres, 29 days, dug out twice, the drums, 7 May; the yoke fetched in October 2022, 300 kilos, levered up with the drums); TIME 1970, "The Hippie Carrier" ($700, $75,000); Vísindavefurinn 14955 (the wreck travels). Notes: research_notes/new-look/A, story 1.
// Not to say: that the dogs were saved; seven metres as a fact; that anybody was unhurt; whose fault it was.
export default [
  fol('Reykjavík, 7 May 1951: a crowd at the airfield'),
  pic('n10-plane', 10, 18, 312, 236),
  set(['They bought an aeroplane', 'for $700. It was under', 'six metres of snow.'], 17, 24, 302, 92, 79, { color: WHITE, leading: 1.03 }),
  text([
    'Four days after the airliner vanished, a patrol ship picked up a signal: somewhere on a glacier, and all six alive. In the night of 14 September 1950 Geysir, of the small Icelandic airline Loftleiðir, had flown into the ice of Vatnajökull in a gale. She had turned over and broken. She was carrying watches, cameras, furs and eighteen dogs.',
    'The stewardess, Ingigerður Karlsdóttir, was hurt. She sewed. “She had sewn the clothing that kept the crew from freezing,” wrote one of the rescue party. The radio operator, Bolli Gunnarsson, had worked on his broken transmitter for days.',
    'An American Dakota landed beside them on skis. Then it could not take off. It was stuck in loose snow, and there were two aeroplanes on the ice and more people to rescue. Nine Icelanders skied seven hours across the glacier and brought everybody down on foot. They pulled Ingigerður on a sledge. The dogs were killed.',
    'The Americans gave their aeroplane up. Loftleiðir had lost one, and was in trouble. It bought this one as scrap. TIME magazine later gave the price: 700 dollars.',
    'In spring the airline’s own men went up to fetch it. It lay in six metres of snow. They dug it out. Then they had to dig it out again. With a yoke nine metres long they hauled it off the ice to a plain of lava, and set out oil drums to show where it must leave the ground. When it passed the drums it was already high. It had all taken 29 days.',
    'A crowd was waiting in Reykjavík. They named the aeroplane Jökull, Glacier, and sold it, TIME says, for 75,000 dollars. The airline lived. Twenty years later it was flying young Americans to Europe so cheaply that the magazine called it “the hippie carrier”.',
    'The yoke was left behind on the lava. In 2022 the son of one of the men drove up with a companion to bring it home. It weighs 300 kilos. The oil drums were still there as well. They used those to lever it on to the trailer.',
    'Geysir is still in the ice, and moving. She should come out, in pieces, in a few hundred years, or much sooner if the ice melts fast.',
  ], 10, 262, 312, 195, 3, { size: 17.6, leading: 1.32, gutter: 7 }),
  note(['Our drawing: men, snow and aeroplane are to one scale.'], 10, 458.5, 312, 5, { size: 9.4 }),
];
