// Issue 002 · page 8 · THE ILLUSTRATED MAP, left half (Western Desert, the Delta, Cairo and the Nile to Luxor).

const places = `1. Great Bitter Lake, Suez Canal · front page, 2
2. Mohamed Mahmoud Khalil Museum, Dokki · front page
3. Alexandria: the Needle, the tram, the Pillar · 3, 14
4. Dendera, Qena · 3
5. Port Said · 3
6. Almaza airfield, Cairo · 3
7. Ramses Square, Cairo · 3
8. Qubbet el-Hawa, Aswan · 4
9. Oxyrhynchus (el-Bahnasa), Minya · 4
10. Wadi al-Hitan, Fayum · 5
11. Gebel Safsafa, St Katherine, South Sinai · 5
12. Dinshaway, Menoufia · 6
13. Ben Ezra Synagogue, Fustat, Old Cairo · 7
14. Sollum, Kufra road and Uweinat · 10
15. Deir el-Medina and the Valley of the Kings, Luxor · 11, 14
16. Tarkhan, near Kafr Ammar · 12
17. The Nilometer, Roda Island, Cairo · 13, 14
18. Shali, Siwa Oasis · 14
19. Wadi al-Jarf, Red Sea coast · 14
20. Tura quarries, Helwan · 14
21. Abu Simbel, Aswan · 14`;

const placesShort = `1. Great Bitter Lake · 1, 2
2. Khalil Museum, Dokki · 1
3. Alexandria · 3, 14
4. Dendera · 3
5. Port Said · 3
6. Almaza, Cairo · 3
7. Ramses Square, Cairo · 3
8. Qubbet el-Hawa, Aswan · 4
9. Oxyrhynchus · 4
10. Wadi al-Hitan · 5
11. Gebel Safsafa, Sinai · 5
12. Dinshaway · 6
13. Fustat, Old Cairo · 7
14. Sollum and Uweinat · 10
15. Deir el-Medina, Luxor · 11, 14
16. Tarkhan · 12
17. Roda Island, Cairo · 13
18. Shali, Siwa · 14
19. Wadi al-Jarf · 14
20. Tura · 14
21. Abu Simbel · 14`;

const note = `Egypt is drawn here at one scale on both pages, with the fold running north to south across the Western Desert and the Delta, a little west of Cairo and the Nile valley. Coastlines, lakes and the river follow the public-domain Natural Earth data; the roads and railways are simplified. Place names are given in the forms used in this issue. The ships of the Yellow Fleet (1) are drawn at anchor where they lay, in the Great Bitter Lake, and are not to scale.`;

const image = {
  img: 'p08-map', treatment: 'none',
  caption: 'The World Post map of Egypt, western half: the Mediterranean coast from Sollum to Alexandria, the Western Desert with Siwa, the Qattara Depression and the Great Sand Sea, the Fayum and Wadi al-Hitan, and the western Delta. Hassanein\'s camel route of 1923 runs down the far left. The numbers refer to the list below; the drawing continues across the fold.',
  placeholder: 'MAP TO COMMISSION, LEFT HALF: a two-page illustrated map of Egypt in engraving style. This half holds the Mediterranean coast from Sollum to Alexandria, the Western Desert with Siwa, the Qattara Depression and the Great Sand Sea, Uweinat in the far south-west corner, the Delta, Cairo and the Fayum, and the Nile valley south to Luxor. Mountains hachured, oases as palm symbols, the river in a double line, the numbered story sites in circles. The halves must meet exactly at the fold.',
  credit: 'MAP: THE WORLD POST · COASTLINES AND RIVERS: NATURAL EARTH, PUBLIC DOMAIN'
};

export default {
  template: 'map',
  image: [image],
  body: [places, note],
  stat: [{ number: '95%', unit: '', label: 'of Egyptians, by the usual reckoning, live on the land along the Nile and in the Delta, which is about five per cent of the country.' }],
  map: { wallmap: { image: [{ img: 'p08-map-tall', treatment: image.treatment, caption: image.caption, placeholder: image.placeholder, credit: image.credit }], body: [{ text: placesShort, columns: 2, gutter: 4, size: 8, gap: 0.2 }] } }
};
