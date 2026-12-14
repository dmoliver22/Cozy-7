// Issue 002 · page 9 · THE ILLUSTRATED MAP, right half (the Nile from Luxor to Abu Simbel, the Red Sea coast, Suez and Sinai).

const key = `Hachured peak: mountain, with its height in metres
Palm symbol: oasis
Double line: the Nile and the Suez Canal
Single line: main railway
Dotted line: governorate boundary
Number in a circle: where a story in this issue happened
Small dot: other place named in this issue
Stipple: sand sea and desert plateau
Scale bar and compass at the foot of the fold`;

const keyShort = `Hachured peak: mountain, height in metres
Palm: oasis
Double line: Nile and Suez Canal
Single line: main railway
Dotted line: governorate boundary
Number in a circle: a story in this issue
Small dot: other place named in this issue
Scale bar and compass at the foot of the fold`;

const geography = `How far. Egypt covers about a million square kilometres, four times the area of the United Kingdom, and nearly all of it is desert. The Nile crosses the country from the Sudanese border to the sea in some 1,550 kilometres, and almost everyone lives within sight of it. The Suez Canal, opened on 17 November 1869, is 193 kilometres long from Port Said to Suez and has no locks; it is the lake in the middle of it, the Great Bitter Lake, that held fourteen ships for eight years (page 2). From Sollum on the Libyan border to El Obeid in Sudan, by way of Kufra and Uweinat in the far south-west, Ahmed Hassanein's camels covered some 3,500 kilometres (page 10).
How high. The highest point is Mount Catherine in South Sinai, 2,629 metres by the usual figure; its neighbour Gebel Safsafa holds the whole world of a butterfly (page 5). The lowest is the floor of the Qattara Depression in the Western Desert, 133 metres below the sea, among the lowest places in Africa. The Great Pyramid of Khufu stood about 147 metres high when Merer's boats were bringing its casing stones from Tura (page 14); it has lost about eight metres from the top since. The Nile at Cairo once rose by several metres every summer, and the column on Roda Island measured exactly how many (page 13).
How old. The whales of Wadi al-Hitan swam here some 37 to 40 million years ago (page 5). The linen dress from Tarkhan was woven more than 5,000 years ago (page 12), and Merer's papyri were written about 2560 BC (page 14). The tomb-builders' village at Deir el-Medina was lived in for about four centuries from around 1500 BC (page 11). The Nile record kept on Roda Island begins in AD 622 (page 13), the letters of the Cairo Geniza mostly between the eleventh and thirteenth centuries (page 7), and the tram of Alexandria, which ran until last April, in 1863 (page 14).`;

const image = {
  img: 'p09-map', treatment: 'none',
  caption: 'Eastern half: Cairo and the Delta, the Nile valley south through Minya and Luxor to Aswan and Abu Simbel, the Eastern Desert, the Red Sea coast with Wadi al-Jarf, the Suez Canal and its lakes, and the Sinai peninsula, with a plan of Greater Cairo inset. The numbered places are listed on the facing page.',
  placeholder: 'MAP TO COMMISSION, RIGHT HALF: the Nile from Luxor to Aswan, Lake Nasser and Abu Simbel; the Eastern Desert and Red Sea coast with Wadi al-Jarf and Wadi al-Hitan on the facing half; the Suez Canal with Port Said, the Great Bitter Lake and Suez; Sinai with Mount Catherine and St Katherine. Same style and scale as the left half, meeting it exactly at the fold.',
  credit: 'MAP: THE WORLD POST · COASTLINES AND RIVERS: NATURAL EARTH, PUBLIC DOMAIN'
};

export default {
  template: 'map',
  image: [image],
  body: [key, geography],
  map: { wallmap: { image: [{ img: 'p09-map-tall', treatment: image.treatment, caption: image.caption, placeholder: image.placeholder, credit: image.credit }], body: [keyShort] } }
};
