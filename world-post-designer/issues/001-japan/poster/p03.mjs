import { fol, set, head, text, note, pic, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/E, nos. 1, 3, 4, 5, 6 and 9. Shoku Nihon koki, vol. 9 (NDL 991093); Ota Nanpo, Go-Suichoki (NDL 1913031, frames 277-279); Kenko, about 1330, sections 31 and 45, in W. N. Porter's translation of 1914 (his words are quoted); Terada Torahiko, Shiso, September 1922, and Natsume Soseki, Asahi, 15 April 1911 (both aozora.gr.jp).
// "The priests' answer was": never the goddess as fact, nor that her title stopped the fire. Nanpo is a comic writer: "he wrote". The friend of the snow is neither he nor she. Mats: x 10, 114.4, 218.8; y 18, 130.05, 242.1, 354.15.
const T = { size: 13.2, leading: 1.28, gap: .4, indent: false };
export default [
  fol('Rooms in Japan are measured in mats. This is a room of six.'),
  pic('n03-room', 10, 18, 312, 447),
  set(['The volcano', 'wanted', 'a promotion.'], 16, 21.5, 94, 44, 38, { color: CREAM, leading: 1.0 }),
  text(['One night in the summer of 838 the sea burned round the island of Kōzu. Twelve children, says the court’s own chronicle, walked out over the tide with torches as if it were land. Ash fell like rain.', 'Who was angry? The priests’ answer was the goddess of the island. Her husband’s later wife had been given a rank at court. She, the first, had got nothing.', 'In 840 the government made her junior fifth rank, lower grade.'], 16, 64.5, 91, 77, 1, { ...T, color: CREAM, weight: 500 }),
  set(['Party today.', 'Non-drinkers', 'keep out.'], 119, 21.5, 86, 44, 34, { leading: 1.06 }),
  text(['“Bad guests (non-drinkers, arguers) are not allowed.” The sign hung at a birthday party near Edo, now Tokyo, in 1815. The poet Ōta Nanpo wrote it, and the story too. One man, stopped by his wife, came the next day, very sorry, and drank five litres. The host had hired bearers to carry everybody home. But the bearers found a barrel, and nobody was left to carry.'], 119, 63.5, 84.5, 63.5, 1, T),
  pic('n03-gate', 206, 25, 112, 84.97),
  note('The sign, and two guests. Printed in 1916 after an old scroll.', 206, 111.5, 112, 5, { size: 9 }),
  head('He timed 38 trams to prove you should miss yours.', 119, 135.4, 198, 17, {}),
  text(['Terada Torahiko was a physicist, and ill, and he wanted a seat. On the evening of 19 June 1922 he stood at a Tokyo tram stop with a pocket watch. A late tram, he saw, finds more people waiting, so it gets later, and fuller. The one behind it finds nobody. Most passengers “are themselves looking for the full tram and choosing to ride in it”, he wrote, even if they do not know it. So let the full one go. One with a seat for you is not far behind.'], 119, 151.5, 198, 38, 3, { ...T, gutter: 6 }),
  note('8.06: crammed', 131, 190.5, 40, 5, { size: 10, color: RED }), note(['8.09:', 'seats'], 145.6, 216.2, 14, 11, { size: 10, leading: 1.15, color: RED }),
  note('The twenty that went south. The other eighteen went north. The taller, the fuller. White top: free seats.', 212, 192.5, 105, 10, { size: 9.4 }),
  note('8.10', 139.7, 230.6, 12, 4.5, { size: 9, align: 'center' }), note('8.20', 196, 230.6, 12, 4.5, { size: 9, align: 'center' }), note('8.30', 252.4, 230.6, 12, 4.5, { size: 9, align: 'center' }),
  head('The bishop dug up a stump to lose his nickname.', 15, 247.6, 198, 17, {}),
  text(['A hackberry tree grew by the house of an angry bishop, so people called him'], 15, 321, 60, 20, 1, T), text(['He had it cut down, to be rid of the name. After that they called him'], 81, 321, 60, 20, 1, T), text(['He had the stump dug up. The hole filled with water. They called him'], 148, 321, 62, 20, 1, T),
  set('Bishop Hackberry.', 15, 340.6, 62, 9, 22, { color: RED }), set('Bishop Stump.', 81, 340.6, 62, 9, 22, { color: RED }), set('Bishop Pond.', 148, 340.6, 62, 9, 22, { color: RED }),
  set(['You wrote to me', 'and never mentioned the snow.'], 16, 361, 200, 36, 42, { color: CREAM, leading: 1.02 }),
  text(['It was the morning after a beautiful snowfall. The monk Kenkō had sent a friend a letter about some business. “How can I listen”, came the answer, “to a man so base that his pen in writing did not make the least reference to the snow!”', 'Kenkō wrote it down in about 1330, in the same book as the bishop. His friend was dead by then, he says, and so he could not forget even so small a thing.'], 16, 401, 196, 42, 2, { ...T, size: 13.6, color: CREAM, weight: 500, gutter: 8 }),
  pic('n03-soseki', 221.8, 242.1, 97.2, 118),
  set(['They sent him', 'a doctorate.', 'He sent it back.', 'They sent', 'it again.'], 224, 363, 94, 55, 29.5, { leading: 1.06 }),
  text(['In 1911 the ministry made the novelist Natsume Sōseki a doctor. He declined. Too late, it said, and posted him the diploma again. “The Minister says he will not take back the award, and I say I will not take back my refusal. That is all.”'], 224, 422, 92, 42, 1, T),
];
