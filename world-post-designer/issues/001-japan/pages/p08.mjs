const places = `1. Aneyoshi, Miyako, Iwate · front page
2. Ōura Church and Urakami, Nagasaki · 2, 14
3. Tsukuba, Ibaraki · 3, 14
4. Akashi Strait, Hyōgo · 3
5. Mount Fuji, Shizuoka and Yamanashi · 3, 14
6. Minami-Nagareyama, Chiba · 3
7. Tokyo: Hibiya, Shinjuku, Ginza, Iidabashi · 3, 11, 12, 14
8. Sapporo and Yūbari, Hokkaido · 3
9. Hōryū-ji, Ikaruga, Nara · 4
10. Ōdai Yamamoto, Aomori · 4
11. Takashima, Imari Bay, Nagasaki · 4
12. Kushiro Marsh, Hokkaido · 5
13. Sagamihara, Kanagawa · 6
14. Kii Province, now Wakayama · 7
15. Kamioka, Hida, Gifu · 7
16. Shimabara and Unzen, Nagasaki · 9
17. Yakushima, Kagoshima · 9
18. Sawara, Katori, Chiba · 10
19. Kyoto · 13
20. Hiroshima · 14
21. Ōkunoshima, Hiroshima · 14
22. Kawasaki, Kanagawa · 14
23. Aoshima, Ehime · 14
24. Zentsūji, Kagawa · 14`;

const placesShort = `1. Aneyoshi, Iwate · front page
2. Nagasaki city · 2, 14
3. Tsukuba, Ibaraki · 3, 14
4. Akashi Strait · 3
5. Mount Fuji · 3, 14
6. Nagareyama, Chiba · 3
7. Tokyo · 3, 11, 12, 14
8. Sapporo and Yūbari · 3
9. Hōryū-ji, Nara · 4
10. Ōdai Yamamoto · 4
11. Takashima · 4
12. Kushiro Marsh · 5
13. Sagamihara · 6
14. Kii (Wakayama) · 7
15. Kamioka, Gifu · 7
16. Unzen · 9
17. Yakushima · 9
18. Sawara, Chiba · 10
19. Kyoto · 13
20. Hiroshima · 14
21. Ōkunoshima · 14
22. Kawasaki · 14
23. Aoshima, Ehime · 14
24. Zentsūji, Kagawa · 14`;

const note = `Japan's islands stretch more than 3,200 kilometres from north-east to south-west, between about 20 and 45 degrees north and 123 and 154 degrees east: in European terms, from the latitude of the Sahara to that of Venice. There are 14,125 of them with a coastline of 100 metres or more, by the Geospatial Information Authority's count of 2023 (page 3), and 111 active volcanoes. Coastlines follow Natural Earth, the public-domain world map, at about one to 4,400,000; the Ryūkyū chain, running south-west towards Taiwan, is an inset at half that scale. Mountains carry their height in metres. The numbers in circles mark where this issue's stories happened, and are listed on the left.`;

const image = {
  img: 'p08-map', treatment: 'none',
  caption: 'The World Post map of Japan, western half: the Ryūkyū islands, Kyushu, Shikoku and Honshu as far as Nagoya. The numbers refer to the list below; the drawing continues across the fold.',
  placeholder: 'MAP TO COMMISSION, LEFT HALF: a two-page illustrated map of Japan in engraving style. This half holds Okinawa and the Ryūkyū chain (as an inset if the scale needs it), Kyushu, Shikoku and western Honshu to about Nagoya, with named mountains and volcanoes, the Shinkansen lines, prefectural boundaries and the numbered story sites listed below. The halves must meet exactly at the fold.',
  credit: 'MAP: THE WORLD POST · COASTLINES AND BOUNDARIES: NATURAL EARTH, PUBLIC DOMAIN'
};

export default {
  image: [image],
  body: [places, note],
  map: { wallmap: { image: [{ img: 'p08-map-tall', treatment: image.treatment, caption: image.caption, placeholder: image.placeholder, credit: image.credit }], body: [{ text: placesShort, columns: 2, gutter: 4, size: 8, gap: 0.2 }] } }
};
