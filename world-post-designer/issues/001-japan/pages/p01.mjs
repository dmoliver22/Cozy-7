const lead = `Aneyoshi is a fishing hamlet on the Omoe peninsula, on the Sanriku coast of Iwate. The sea has destroyed it twice: in 1896, and again on 3 March 1933. By the accounts in The New York Times and Smithsonian magazine, the second wave left four survivors. They moved the village uphill for good. Just above the line the water had reached, they set a stone tablet a little over a metre high.
Its inscription, as The New York Times translated it in 2011, says that high dwellings mean peace and happiness for descendants. It asks them to remember the calamity of the great tsunamis. Then it gives an order: do not build your homes below this point. Hundreds of old tsunami stones stand along this coast. Aneyoshi's is said to be the only one that draws a building line.
At 2.46 in the afternoon of 11 March 2011 a magnitude-9 earthquake struck off the Tōhoku coast. The wave ran up the narrow Aneyoshi valley to 38.9 metres above the sea, by the survey made afterwards: the highest tsunami water level ever recorded in Japan. It stopped about 90 metres short of the stone. The houses above it were untouched, and the people in them lived.
Along the same coast, towns whose streets had crept downhill past their own old stones were devastated. “They knew the horrors of tsunamis, so they erected that stone to warn us,” the hamlet's leader, Tamishige Kimura, told the newspaper that spring.`;

const inside = `Strange but True · 3, 14
Hidden Christians · 2
A pillar felled in 594 · 4
The cranes of Kushiro · 5
Dust from an asteroid · 6
Anaesthesia, 1804 · 7
The illustrated map · 8–9
Inō Tadataka's 40,000 km · 10
The Great Wave · 11
¥4.49 billion handed in · 12
1,200 years of blossom · 13
Quiz and word search · 15
Next month: Egypt · 16`;

const insideShort = `Strange but True · 3, 14
Hidden Christians · 2
Hōryū-ji's pillar · 4
Kushiro's cranes · 5
Asteroid dust · 6
Anaesthesia, 1804 · 7
The map · 8–9
Inō Tadataka · 10
The Great Wave · 11
¥4.49bn handed in · 12
1,200 years of blossom · 13
Quiz and puzzles · 15
Next month: Egypt · 16`;

const leadShort = `Aneyoshi is a fishing hamlet on the Omoe peninsula, on the Sanriku coast of Iwate. The sea destroyed it in 1896 and again on 3 March 1933. By the accounts of The New York Times and the Smithsonian, the second wave left four survivors. They moved the hamlet uphill for good and set a stone tablet, a little over a metre high, on the slope just above the 1933 high-water mark.
Its inscription, as The New York Times translated it in 2011, says that high dwellings mean peace and happiness for descendants. It asks them to remember the calamity of the great tsunamis. Then it gives an order: do not build your homes below this point. Of the hundreds of old tsunami stones along the Sanriku coast, Aneyoshi's is said to be the only one that draws an exact line.
At 2.46 in the afternoon of 11 March 2011 a magnitude-9 earthquake struck off the Tōhoku coast. In the Aneyoshi valley the water reached 38.9 metres above the sea, the highest ever measured for a tsunami in Japan. It stopped about 90 metres below the stone. The houses above it were untouched, and the people in them lived.
The story continues on page 7, where the day is measured, and on page 14, where the stones get their map symbol.`;

const image = {
  img: 'p01-stone',
  caption: 'The Aneyoshi tsunami stone on its hillside on the Omoe peninsula, Iwate. In 2011 the water stopped about 90 metres below it.',
  credit: 'PHOTOGRAPH: T. KISHIMOTO · WIKIMEDIA COMMONS · CC BY-SA 4.0'
};
const dateline = { place: 'ANEYOSHI, MIYAKO, IWATE', date: '11 MARCH 2011 · STONE SET UP AFTER 1933' };
const datelineShort = { place: 'ANEYOSHI, IWATE', date: '11 MARCH 2011 · STONE, 1930s' };
const deck = 'After 1933 the survivors of Aneyoshi moved uphill and set a stone above the high-water mark. In 2011 the highest tsunami ever measured in Japan stopped about 90 metres below it.';

const tuna = `Every January, in the first days of the year, Tokyo's wholesale fish market holds its first auction. One bluefin tuna sells for a sum that has nothing to do with fish. The “number one tuna” is a publicity contest between restaurant chains, and the winning bid is the first business story of the Japanese year.
On 5 January 2026 the contest was won by Kiyoshi Kimura, president of the company behind the Sushi Zanmai chain. He paid ¥510.3 million, about US$3.2 million, for a Pacific bluefin landed at Ōma, at the northern tip of Honshu. The fish weighed 243 kilograms. It was wheeled off to be served at ordinary menu prices, a few hundred yen a piece, so the purchase was an advertisement. Kimura said as much. He had hoped to pay less, but “the price shot up before you knew it.”
The ritual moved with the market. The old market at Tsukiji closed in October 2018 and the trade crossed the water to Toyosu. There, at the first New Year auction in January 2019, Kimura set the earlier record: ¥333.6 million for a 278-kilogram fish. For the next five years the top fish went to a rival, the Onodera Group, which paid ¥207 million in January 2025. Then Kimura came back.
The press calls him the sushi king, and the January sale has become his theatre. In 2019 he summed up the morning for reporters in five words: “I bought a good tuna.” The Pacific bluefin is a species whose numbers have worried conservationists for years. None of that is visible on the auction floor.
None of these prices has anything to do with what bluefin fetches on an ordinary morning at Toyosu, when the same fish is sold by the kilogram to people who intend to make a living from it. The January bid buys a day of television cameras, a photograph of a man in a cap beside a fish the length of a motorcycle, and the right to say that your restaurants served the first tuna of the year.
It is not the only auction of its kind. On page 3 a pair of Hokkaido melons goes for ¥5.8 million at the first sale of their season, for the same reason. Paying an absurd price for the first of anything, hatsu, is an old habit in Japan. The bidder is buying luck, attention, and the honour of beginning.
By the time this issue reaches you the 2027 auction will have been held, and somebody will have paid a great deal of money for one fish. Whether it beat ¥510.3 million, you will already know.`;

export default {
  front: {
    classic: {
      headline: ['The stone that said: do not build below this point', 'A fish for ¥510 million: the first auction of the year at Toyosu'],
      deck: [deck],
      image: [image],
      dateline: [datelineShort, { place: 'TOYOSU MARKET, TOKYO', date: '5 JANUARY 2026' }],
      body: [lead, tuna, inside]
    },
    monumental: {
      dateline: [dateline],
      deck: [deck],
      headline: ['The stone that said: do not build below this point'],
      image: [image],
      body: [leadShort, insideShort],
      // the headline runs to two lines at 84 pt, so the oversized illustration moves up to meet it
      _layout: [
        { find: { type: 'headline', nth: 0 }, set: { h: 60 } },
        { find: { type: 'image', nth: 0 }, set: { y: 148, h: 240 } }
      ]
    },
    sentence: {
      headline: ['After 1933 a village carved a warning in stone. In 2011 the wave stopped below it.'],
      dateline: [dateline],
      body: [lead, inside],
      image: [image]
    }
  }
};
