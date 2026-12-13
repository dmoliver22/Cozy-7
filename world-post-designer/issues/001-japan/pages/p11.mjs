const body = `Under the Wave off Kanagawa is the most reproduced image in Japanese art and, by any sensible measure, one of the most reproduced images in the world. It began life as a cheap print. Katsushika Hokusai designed it around 1831, when he was about seventy, as one of his Thirty-six Views of Mount Fuji. It was cut into cherry-wood blocks and printed by hand, sheet after sheet, for as long as it sold.
How many were printed nobody knows. The British Museum, which owns three impressions, says as many as 8,000 of each design in the series may have been made. Wear on the later impressions shows that the publisher kept the blocks working until they were worn out. And the price, in the museum's words, was such that “for little more than the price of a double helping of noodles, anyone in Edo could purchase their own impression.” The deep blue that makes the picture is Prussian blue, a synthetic pigment that had only just become cheap in Japan, and the Fuji series was the first to use it freely.
Hokusai was not satisfied. In 1834, aged 75, he wrote that he had been copying the forms of things since the age of six and had published a great many pictures since fifty, but that until seventy nothing he drew was worthy of notice. He hoped to understand things better by ninety and to reach a divine stage by a hundred. He died in 1849, aged 88, having signed his work with some thirty different names and moved house, by the usual count, 93 times.
The noodle comparison no longer holds. On 21 March 2023 an early impression of the Great Wave sold at Christie's in New York for US$2.76 million, a record for any Hokusai print. Another sold at Christie's Paris on 10 June 2026 for €1,646,000.
The impression on this page belongs to the Metropolitan Museum of Art in New York. It came to the museum in 1929 in the bequest of Louisine Havemeyer, whose husband, the sugar refiner Henry Osborne Havemeyer, had begun buying Japanese things at the Philadelphia Centennial Exhibition of 1876. In 2017 the Met released its photographs of the works it holds that are out of copyright under a Creative Commons Zero dedication, which means that anyone may copy, print or sell them without asking. The Great Wave was among them. Anyone, anywhere, can have it again for rather less than a double helping of noodles, which is roughly what Hokusai's publisher intended.`;

export default {
  image: [{ img: 'p11-wave', treatment: 'none',
    caption: 'Under the Wave off Kanagawa, from Katsushika Hokusai\'s Thirty-six Views of Mount Fuji, published in Edo about 1831. This impression came to the Metropolitan Museum of Art, New York, in the Havemeyer bequest of 1929.',
    credit: 'THE METROPOLITAN MUSEUM OF ART, NEW YORK · H. O. HAVEMEYER COLLECTION, BEQUEST OF MRS. H. O. HAVEMEYER, 1929 · OPEN ACCESS (CC0)' }],
  _layout: [
    { find: { type: 'image', nth: 0 }, set: { h: 220 } },
    { find: { type: 'headline', nth: 0 }, set: { y: 255 } },
    { find: { type: 'dateline', nth: 0 }, set: { y: 255 } },
    { find: { type: 'stat', nth: 0 }, set: { y: 267 } },
    { find: { type: 'body', nth: 0 }, set: { y: 295, h: 160 } },
    { find: { type: 'pullquote', nth: 0 }, set: { y: 307, h: 148, size: 19 } }
  ],
  headline: ['The print that cost a bowl of noodles, now worth millions'],
  dateline: [{ place: 'EDO, NOW TOKYO', date: 'ABOUT 1831' }],
  stat: [{ number: '8,000', unit: 'impressions', label: 'The British Museum\'s upper estimate of how many copies of each design in the Thirty-six Views were printed' }],
  body: [body],
  pullquote: [{ text: '“From the age of six, I had a penchant for copying the form of things, and from about 50 large numbers of pictures were published; but until I reached the age of 70, nothing I drew was worthy of notice.”', attribution: '— Katsushika Hokusai, aged 75, postscript to One Hundred Views of Mount Fuji, 1834' }]
};
