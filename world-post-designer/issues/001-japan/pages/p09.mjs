const key = `Filled triangle: mountain, with its height in metres
Open triangle: active volcano (111 in Japan)
Double line: Shinkansen, the high-speed railway
Dotted line: prefectural boundary
Number in a circle: where a story in this issue happened
Small dot: other place named in this issue
Hatching offshore: the Japan Trench, where the Pacific floor dives under the islands
Scale bar and compass at the foot of the fold`;

const keyShort = `Filled triangle: mountain, height in metres
Open triangle: active volcano (111 in Japan)
Double line: Shinkansen railway
Dotted line: prefectural boundary
Number in a circle: a story in this issue
Small dot: other place named in this issue
Scale bar and compass at the foot of the fold`;

const geography = `How far. From the north of Hokkaido to the last of the Ryūkyū islands the archipelago runs more than 3,200 kilometres. The land area is 377,975 square kilometres, a little more than Germany, and the coastline, counting every inlet, is close to 30,000 kilometres. The first Shinkansen ran from Tokyo to Shin-Osaka on 1 October 1964, nine days before the Tokyo Olympics opened, at 210 kilometres an hour and in about four hours; that one line has since carried about seven billion passengers.
How high. Mount Fuji, 3,776 metres at the Kengamine summit, is the highest point, and one of 111 volcanoes that the Japan Meteorological Agency counts as active. The deadliest of them is not Fuji but Unzen, in Nagasaki Prefecture: on 21 May 1792 the flank of its Mayuyama dome collapsed into the sea at Shimabara, and the wave that followed crossed the bay to the Higo shore and came back, killing about 15,000 people. The highest a tsunami has ever been measured in Japan is 38.9 metres, at Aneyoshi on 11 March 2011 (front page).
How old. The oldest firmly dated pots in Japan are the 16,500-year-old sherds of Ōdai Yamamoto in Aomori (page 4). Among the oldest wooden buildings in the world are the halls and pagoda of Hōryū-ji in Nara, raised in the late seventh and early eighth centuries around a pillar felled in 594 (page 4). The oldest named tree is the cedar Jōmon Sugi on the island of Yakushima, 25.3 metres high and 16.4 metres round: radiocarbon dating puts it at more than 2,000 years, and the figure of 7,200 that named it is not supported. The oldest record is a diary entry. Kyoto has written down the day its cherries bloomed since the year 812 (page 13).`;

const image = {
  img: 'p09-map', treatment: 'none',
  caption: 'Eastern half: Honshu from Nagoya through Tokyo to Aomori, and Hokkaido. The numbered places are listed on the facing page.',
  placeholder: 'MAP TO COMMISSION, RIGHT HALF: Honshu from Nagoya through Tokyo and the Kantō plain to Tōhoku and Aomori, and Hokkaido, with the Sanriku coast and Aneyoshi (1) marked prominently; same style and scale as the left half, meeting it exactly at the fold.',
  credit: 'MAP: THE WORLD POST · COASTLINES AND BOUNDARIES: NATURAL EARTH, PUBLIC DOMAIN'
};

export default {
  image: [image],
  body: [key, geography],
  map: { wallmap: { image: [{ img: 'p09-map-tall', treatment: image.treatment, caption: image.caption, placeholder: image.placeholder, credit: image.credit }], body: [keyShort] } }
};
