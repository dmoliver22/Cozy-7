const lead = `On the afternoon of Saturday 6 July 1907 a safe in the library of the Office of Arms, in the Bedford Tower of Dublin Castle, was found to be unlocked. Inside it should have been the jewelled star and badge of the Grand Master of the Order of St Patrick, the regalia a Lord Lieutenant of Ireland wore on state occasions, made in 1831 from 394 stones that had belonged to Queen Charlotte. The box was there. The jewels were not.
Four days later King Edward VII and Queen Alexandra arrived in Dublin to open the Irish International Exhibition. The investiture of a new knight, which needed the jewels, was quietly cancelled. The King, by every account, was furious.
The man responsible for the regalia was Sir Arthur Vicars, Ulster King of Arms, a genealogist of forty-two who had moved his office into the Bedford Tower four years earlier. A strongroom had been built for the jewels in 1903. When the new safe arrived it was too wide to go through the strongroom door, so it stayed in Vicars's library, and the two keys that opened it stayed with Vicars. The jewels had last been seen inside it on 11 June. Whoever took them had, in the words of the Chief Secretary for Ireland, done so "between 11th June and 6th July".
A reward of £1,000 was posted. Scotland Yard sent its Chief Inspector Kane, who wrote a report that has never been published. Nobody was charged. Nobody has ever been charged. The jewels have not been seen since, and the questions about them went on being asked in the House of Commons for six years.
Continued on page 2.`;

const leadShort = `On Saturday 6 July 1907 a safe in the library of the Office of Arms, in the Bedford Tower of Dublin Castle, was found unlocked. Inside it should have been the jewelled star and badge of the Order of St Patrick, the regalia a Lord Lieutenant wore on state occasions, made in 1831 from 394 of Queen Charlotte's stones. The box was there. The jewels were not.
Four days later King Edward VII arrived in Dublin for the Irish International Exhibition. The investiture that needed the jewels was quietly cancelled. The King was furious.
The jewels were the charge of Sir Arthur Vicars, Ulster King of Arms. A strongroom had been built for them in 1903, but the new safe was too wide for its door, so it stayed in Vicars's library, and both keys stayed with Vicars. The jewels had last been seen on 11 June.
A reward of £1,000 was posted. Scotland Yard sent a chief inspector, whose report has never been published. Nobody was charged, then or since. The jewels have not been seen again.
Continued on page 2.`;

const bog = `In February 2003 a Bord na Móna excavator at Ballivor, County Meath, lifted a block of peat on to the screening machine, and the men working it saw that there was a person in it. He was small, about 1.57 metres, in his early twenties, and he had been dead for something over two thousand years. His hair stood up in a crest, held in place with a dressing of plant oil and pine resin. The resin came from trees that grow in south-western France or northern Spain. Three centuries before Christ, a young man in the Irish midlands was wearing imported hair gel.
Three months later, in May, men cutting a drain in a bog at the foot of Croghan Hill, County Offaly, about 40 kilometres to the south-west, found another. This one was a giant. From the span of his arms he had stood about 1.98 metres. His fingernails were neatly kept, he wore a plaited leather armband with bronze mounts, and his last meal had been wheat and buttermilk after a winter of meat. He had been stabbed in the chest, and holes had been cut through his upper arms and hazel rods threaded through them, to hold him.
Both men had been killed with care. The small man, Clonycavan Man, had been struck across the face and the top of the head, probably with an axe. The tall one, Old Croghan Man, had been cut under each nipple, beheaded and halved. Radiocarbon dates put the first between about 392 and 201 BC and the second between 362 and 175 BC.
The National Museum of Ireland assembled thirty-five specialists to study them. Its Keeper of Irish Antiquities, Eamonn Kelly, noticed that these and older bog bodies had all been laid down on what were, long afterwards, the boundaries of baronies, the lines that fossilise the old tribal kingdoms. His reading, which he has always called a theory, is that they were kings, or men who had tried to be kings, killed in bad years and given to the goddess of the land at the edges of their territory. To suck a king's nipples was a gesture of submission; to cut them was to unmake him. "In Ireland, the king is the pivotal member of society," Kelly told the Smithsonian magazine in 2017, "so when things go wrong, he pays the price."
The two men lie today in a quiet, darkened room of the museum in Kildare Street, Dublin, in an exhibition called Kingship and Sacrifice, with an older neighbour: Gallagh Man, dug up in County Galway in 1821 by a family who, for eight years, dug him up again for anyone who paid and put him back afterwards. Bord na Móna stopped cutting peat for fuel in 2021. Whatever else the bogs hold, they are likely to keep.`;

const inside = `Strange but True · 3
The jewels, continued · 2
A letter from Christmas Eve 1846 · 4
The largest deer that ever lived · 5
Kilrush, July 1888 · 6
The window in the roof at Newgrange · 7
The illustrated map of Ireland · 8–9
Tom Crean and Annie Moore · 10
Two islands at the edge · 11
A chalice from a potato field; hurling · 12
Nine o'clock at Armagh since 1795 · 13
A song, a loaf and the month ahead · 14
Games and your name in ogham · 15
Letters, an obituary, next month · 16`;

const insideShort = `Strange but True · 3
The jewels, continued · 2
Christmas Eve 1846 · 4
The largest deer · 5
Kilrush, 1888 · 6
Newgrange · 7
The map · 8–9
Tom Crean · 10
Two islands · 11
The chalice; hurling · 12
Armagh since 1795 · 13
A song and a loaf · 14
Games · 15
Next month: Mexico · 16`;

const image = {
  img: 'p01-castle',
  caption: 'The Upper Castle Yard of Dublin Castle at about the time of the theft. The Bedford Tower, with the clock, is the range on the north side of the yard; the Office of Arms, its library and the safe were on its ground floor. The sentries are at the Cork Hill gate.',
  credit: 'PHOTOGRAPH: UNKNOWN, c. 1905 · PUBLIC DOMAIN'
};
const dateline = { place: 'DUBLIN CASTLE', date: '11 JUNE TO 6 JULY 1907' };
const datelineShort = { place: 'DUBLIN CASTLE', date: '6 JULY 1907' };
const deck = 'Four days before the King arrived in Dublin, the jewelled regalia of the Order of St Patrick vanished from a safe that had been too big for its strongroom. Nobody was ever charged, and they have never been found.';

export default {
  front: {
    classic: {
      headline: ['The safe was too big for the strongroom. Then it was empty.', 'He wore hair gel from France, 2,300 years ago'],
      deck: [deck],
      image: [image],
      dateline: [datelineShort, { place: 'BALLIVOR, MEATH · CROGHAN HILL, OFFALY', date: 'FEBRUARY AND MAY 2003' }],
      body: [lead, bog, inside]
    },
    monumental: {
      dateline: [dateline],
      deck: [deck],
      headline: ['Missing since 1907: the Crown Jewels of Ireland'],
      image: [image],
      body: [leadShort, insideShort],
      _layout: [
        { find: { type: 'headline', nth: 0 }, set: { h: 60 } },
        { find: { type: 'image', nth: 0 }, set: { y: 154, h: 234 } }
      ]
    },
    sentence: {
      headline: ['On 6 July 1907 the jewels of the Order of St Patrick were gone from Dublin Castle. They still are.'],
      dateline: [dateline],
      body: [lead, inside],
      image: [image]
    }
  }
};
