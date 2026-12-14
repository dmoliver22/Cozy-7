const lead = `On the morning of 5 June 1967 fourteen cargo ships were passing through the Suez Canal, the ordinary traffic of an ordinary Monday. By evening Israel and Egypt were at war. Egypt closed the canal at both ends and told the fourteen crews to anchor in the widest water on the route: the Great Bitter Lake, about halfway between Port Said and Suez.
The war lasted six days. The ships stayed eight years.
There were two West German ships, two Swedish, two Polish, four British, one French, one Bulgarian, one Czechoslovak and one American. A fifteenth, the American freighter Observer, waited alone in Lake Timsah to the north. Their holds, by the lists compiled since, carried eggs and fruit, T-shirts, wool and hides, and plastic toys for Woolworths. Nobody imagined that the toys would be out of fashion before they moved again.
The desert did what it does. Sand blew across the lake and settled on the decks, and the ships turned yellow. They became known as the Yellow Fleet.
In October 1967 the officers met aboard the British ship Melampus and founded a club, the Great Bitter Lake Association, with its own yacht club and, in time, its own postage stamps. In the autumn of 1968, while the world's athletes gathered in Mexico City, the fourteen crews held the Bitter Lake Olympic Games.
When the canal finally reopened, the two West German ships, Münsterland and Nordwind, were the only ones still able to sail under their own power. On 24 May 1975 they came up the Elbe into Hamburg, where about 30,000 people were waiting on the quay. Münsterland's voyage to Australia and back had taken more than eight years: by one reckoning, eight years, three months and five days.
Continued on page 2.`;

const leadShort = `On the morning of 5 June 1967 fourteen cargo ships were passing through the Suez Canal. By evening Israel and Egypt were at war. Egypt closed the canal at both ends and told the crews to anchor in the widest water on the route, the Great Bitter Lake, about halfway between Port Said and Suez.
The war lasted six days. The ships stayed eight years.
Sand blew across the lake and settled on the decks, and the ships turned yellow: the Yellow Fleet. In October 1967 the officers met aboard the British ship Melampus and founded the Great Bitter Lake Association, with its own yacht club and, in time, its own postage stamps. In the autumn of 1968, while the world's athletes gathered in Mexico City, the crews held the Bitter Lake Olympic Games.
When the canal reopened at last, only the two West German ships, Münsterland and Nordwind, could sail out under their own power. On 24 May 1975 they came up the Elbe into Hamburg, where about 30,000 people were waiting on the quays. Münsterland's voyage to Australia and back had taken, by one reckoning, eight years, three months and five days.
Continued on page 2.`;

const vangogh = `On Saturday 21 August 2010 somebody walked into the Mohamed Mahmoud Khalil Museum in Cairo during opening hours, cut a small painting out of its frame with a knife, and walked out again. The painting was Vincent van Gogh's Poppy Flowers, a vase of blooms about 65 by 54 centimetres, painted around 1886 or 1887. Egypt's culture minister put its value at about US$50 million; other reports said 55.
Nobody saw it go. The museum's alarms were not working, the BBC reported, and Al Jazeera quoted a description of the security as “a facade”. Within hours the police announced that the painting had been recovered from two Italians stopped at Cairo airport. Within hours again the minister took it back. The information had been wrong, and the search went on. The two Italians turned out to have nothing to do with it, and nobody has been charged with the theft itself.
It had happened before. The same painting was stolen from the same museum on 4 June 1977. It was recovered in Kuwait about ten years later, in circumstances that were little reported, and came back to the collection. For a quarter of a century it was a painting with a story. Then it became a painting with two.
In October 2010 a court in Dokki sentenced the deputy culture minister, Mohsen Shaalan, and ten ministry employees to three years in prison for negligence. On appeal the next year Shaalan's sentence was cut to one year, four others got six months and six were acquitted. He served his time, painted in prison, and was released in 2013. The businessman Naguib Sawiris offered a reward of a million Egyptian pounds, about US$175,000 at the time. Nobody has claimed it.
The painting has not been seen since. Its photograph sits in the registers of stolen art that police forces and auction houses consult before a sale, and nothing has matched it. It appears on most lists of the world's most wanted missing pictures, under its several names: Poppy Flowers, Vase with Viscaria, Vase with Flowers. The people who follow art crime for a living say the odds of recovery shrink with every year, and sixteen have now passed. In Cairo it has become something else as well: the story of the museum that lost the same painting twice.
The Khalil museum, a collector's mansion on the west bank of the Nile, closed after the theft and did not open its doors again until April 2021. Its Monets and its Gauguins are back on the walls. The poppies are not. Stolen paintings do come back. They turn up in attics, in bank vaults, in the boots of cars at border crossings, sometimes decades later, and the thieves usually find that a famous picture is almost impossible to sell. A Van Gogh cut from its frame in Cairo is not a thing anyone can hang on a wall. If you know where the poppies are, the Egyptian police would like to hear from you. So would we.`;

const inside = `Strange but True · 3, 14
The Yellow Fleet, continued · 2
Two boys write, 2,500 years apart · 4
Whales with feet; a very small butterfly · 5
Dinshaway, 1906 · 6
A room full of paper · 7
The illustrated map of Egypt · 8–9
Ahmed Hassanein, explorer · 10
The first recorded strike · 11
The oldest dress; the daily loaf · 12
1,300 years of Nile floods · 13
Almanac, prices and briefs · 14
Games and the hieroglyph alphabet · 15
Letters, an obituary, next month · 16`;

const insideShort = `Strange but True · 3, 14
The Yellow Fleet · 2
Two boys write · 4
Whales with feet · 5
Dinshaway, 1906 · 6
A room full of paper · 7
The map · 8–9
Ahmed Hassanein · 10
The first strike · 11
The oldest dress · 12
1,300 years of floods · 13
Almanac and prices · 14
Games · 15
Next month: Ireland · 16`;

const image = {
  img: 'p01-apollo',
  caption: 'The Suez Canal from 230 kilometres up, photographed from Apollo 7 on 12 October 1968. Port Said and the Mediterranean are at the top left, the Sinai desert to the right. The dark water halfway down the canal is the Great Bitter Lake, where fourteen ships had by then been at anchor for sixteen months.',
  credit: 'PHOTOGRAPH: NASA · APOLLO 7, AS07-11-2008 · PUBLIC DOMAIN'
};
const dateline = { place: 'GREAT BITTER LAKE, SUEZ CANAL', date: '5 JUNE 1967 TO 24 MAY 1975' };
const datelineShort = { place: 'GREAT BITTER LAKE, SUEZ', date: '1967–1975' };
const deck = 'A war that lasted six days shut the Suez Canal with fourteen cargo ships inside it. Their crews spent eight years at anchor, founded a club, printed their own stamps and held their own Olympic Games.';

export default {
  front: {
    classic: {
      headline: ['The war lasted six days. The ships it trapped stayed eight years.', 'Sixteen years on, Cairo\'s Van Gogh is still missing'],
      deck: [deck],
      image: [image],
      dateline: [datelineShort, { place: 'MAHMOUD KHALIL MUSEUM, CAIRO', date: '21 AUGUST 2010' }],
      body: [lead, vangogh, inside]
    },
    monumental: {
      dateline: [dateline],
      deck: [deck],
      headline: ['Six days of war. Eight years at anchor.'],
      image: [image],
      body: [leadShort, insideShort],
      _layout: [
        { find: { type: 'headline', nth: 0 }, set: { h: 60 } },
        { find: { type: 'image', nth: 0 }, set: { y: 154, h: 234 } }
      ]
    },
    sentence: {
      headline: ['Fourteen ships sailed into the Suez Canal in June 1967. They came out in 1975.'],
      dateline: [dateline],
      body: [lead, inside],
      image: [image]
    }
  }
};
