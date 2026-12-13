const intro = `At nine minutes to eleven on the night of 13 June 2010, Japanese time, a streak of light crossed the sky above the Woomera Prohibited Area in the South Australian desert. Most of it was a spacecraft burning up. The probe Hayabusa, seven years out from Earth and more than once given up for lost, had come home and was destroying itself in the upper air, as planned. Beside the fireball, hard to see, fell a small intact dot: the sample capsule it had released three hours earlier, coming down under its heat shield towards a parachute and the scrub.
JAXA, Japan's space agency, recovered the capsule the following afternoon. NASA had flown a laboratory aircraft over the desert to watch. What nobody knew, as the capsule was sealed and flown to the space science institute at Sagamihara, outside Tokyo, was whether there was anything inside it.
Hayabusa, whose name means peregrine falcon, had reached the asteroid Itokawa, a potato-shaped rock about 500 metres long, in 2005, and had touched down on it twice that November. The device that was supposed to fire a pellet into the surface and catch the spray of fragments had failed to fire. If anything had been collected, it was whatever dust had drifted into the sample catcher when the craft bumped the ground. The engineers opened the capsule in a clean room, took what they could from one compartment, and put it under an electron microscope.
On 16 November 2010 the agency announced the result. About 1,500 grains had been identified as rocky particles, most of them smaller than a hundredth of a millimetre. Their minerals matched what the probe's instruments had measured on the asteroid itself, and did not match the rocks of Earth. Most of the grains, JAXA said, were definitely from Itokawa. It was the first material ever brought back from an asteroid.`;

const main = `The mission had very nearly not come back at all. After the landings in November 2005 the spacecraft was damaged, lost control of its attitude and fell silent for weeks. When contact was regained, the window for a return had closed. The engineers at Sagamihara spent the following years coaxing a crippled craft, on failing ion engines, through an orbit that would bring it home three years late. Among Japanese schoolchildren it became a national story before anything was known of what it carried: the little falcon that would not give up.
What it carried turned out to be small and priceless. By March 2011 about fifty of the grains had been through detailed analysis. Their surfaces showed the slow battering by solar wind and micrometeorites that only happens to material lying exposed on an airless body, and the gases trapped in them were the gases of the solar wind. These grains had lain on Itokawa's surface, not inside it. No organic matter was found, and none was expected. Itokawa is a stony asteroid, a lump of the ordinary rock that most meteorites are made of, and the point of going there was to hold under the microscope the kind of rock that meteorites fall from, and to know for certain which asteroid it came from. Meteorites are free samples of the solar system, but they arrive without an address. Hayabusa's grains had one.
Asteroids matter because they are leftovers. The planets formed from a disc of dust and rubble around the young Sun four and a half billion years ago, and they have been cooking, melting and reworking that material ever since. The small bodies that never grew into planets have not. Some of them, the carbon-rich asteroids, are thought to have kept the water and the organic chemistry of the early solar system more or less as they received it, and to have delivered a share of both to the young Earth. To test that, you need a sample from one of them.
So JAXA built a second falcon. Hayabusa2 flew to Ryugu, a dark, carbon-rich asteroid, and this time everything worked. It collected one sample from the surface. Then it fired a copper projectile into the asteroid to blast a crater, and collected a second sample from the fresh material inside. On 6 December 2020 its capsule came down at Woomera, in the same desert as the first, carrying 5.4 grams of Ryugu: a teaspoonful, and thousands of times the first mission's haul.
The results have been arriving ever since. In February 2023 a team led by Hiroshi Naraoka reported in the journal Science that the Ryugu grains held amino acids, the building blocks of proteins. They came in equal left-handed and right-handed forms, which is the signature of chemistry without life: living things make and use one hand only. JAXA was careful to note that Ryugu is not unusually rich in them; the Murchison meteorite, which fell in Australia in 1969, holds more. In March 2023 Yasuhiro Oba of Hokkaido University and colleagues reported in Nature Communications that the samples contained uracil, one of the four letters of RNA, at a few parts per billion. It is a building block of life, found in a rock that has never been near a living thing. It is not evidence of life, and nobody involved has said it is.
The grains of Itokawa are kept at Sagamihara, in nitrogen, under glass, each one catalogued. Portions of both asteroids have gone out to laboratories around the world, and some of the Ryugu material is being kept untouched for instruments that have not yet been invented. Half a century after the Moon rocks came back, it is still rare to hold a piece of another world whose origin is known to the metre. Japan has done it twice, from a desert on the other side of the planet, with a spacecraft that was not supposed to make it.`;

const timeline = `November 2005 · Hayabusa lands twice on Itokawa; the sampler fails to fire
13 June 2010 · Capsule down at Woomera; the spacecraft burns up beside it
16 November 2010 · About 1,500 grains confirmed as Itokawa's
March 2011 · First 50 grains analysed: space-weathered, no organics
6 December 2020 · Hayabusa2 returns 5.4 g of Ryugu to Woomera
February 2023 · Amino acids reported in Ryugu (Science)
March 2023 · Uracil, an RNA base, found in Ryugu (Nature Communications)`;

export default {
  headline: ['The crippled probe that limped home with 1,500 grains of an asteroid'],
  deck: ['Hayabusa touched the asteroid Itokawa in 2005 and came home years late and half dead. Its capsule fell into the Australian desert carrying dust from another world.'],
  dateline: [{ place: 'WOOMERA, SOUTH AUSTRALIA', date: '13 JUNE 2010' }],
  byline: ['Written and researched by The World Post'],
  image: [
    { img: 'p06-nasa',
      caption: 'The re-entry over the Woomera Prohibited Area, South Australia, 13 June 2010, photographed from NASA\'s observation aircraft: the spacecraft breaks up in a train of fragments while the small, intact capsule carrying the samples flies on ahead of it.',
      credit: 'PHOTOGRAPH: NASA / ED SCHILLING · PUBLIC DOMAIN' },
    { img: 'p06-itokawa', treatment: 'none',
      caption: 'Itokawa as an artist imagines it: a loose pile of rubble about 535 metres long, which Hayabusa reached in September 2005 after more than two years in flight.',
      credit: 'ILLUSTRATION: JAXA / ESO / L. CALÇADA / M. KORNMESSER / N. RISINGER · CC BY 4.0' }
  ],
  body: [intro, main],
  pullquote: [{ text: '“About 1,500 grains were identified as rocky particles, and most of them were judged to be of extraterrestrial origin, and definitely from Asteroid Itokawa.”', attribution: '— JAXA, 16 November 2010' }],
  stat: [{ number: '5.4', unit: 'grams', label: 'Of the asteroid Ryugu, returned by Hayabusa2 on 6 December 2020: thousands of times the first mission\'s haul' }],
  _layout: [
    { find: { type: 'body', nth: 1 }, set: { h: 190 } },
    { add: { type: 'box', x: 10, y: 406, w: 206, h: 49 } },
    { add: { type: 'kicker', x: 14, y: 409, w: 198, h: 7, text: 'TWO FALCONS IN DATES', color: 'ink' } },
    { add: { type: 'body', x: 14, y: 418, w: 198, h: 35, columns: 2, gutter: 5, size: 8.25, leading: 1.35, gap: 0.25, dropcap: false, indent: false, justify: false, text: timeline } }
  ]
};
