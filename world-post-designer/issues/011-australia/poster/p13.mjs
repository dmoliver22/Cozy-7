import { fol, flood, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Ganter 2018, pp. 255-264 (Saribanong, born 1904: two names, "implored Spillett to find her Aboriginal family for her, which he did; the following year she met Laklak Burarrwanga and her cousins"; the students "finally realised that the stories they had been told were real histories, not legends"), and La Trobe Journal 89, pp. 59-60 (the bag of rice); Macassan History and Heritage, 2013, chs 1, 2, 3, 6, 10, 12; Spillett, The Beagle 6(1), 1989, p. 242 (he was on board; the dances; "initiated into the ... family in a highly emotional ceremony"); McIntosh (he was on the beach); Cleland, Muslims in Australia (the newspaper, 1985, aged 81; the eleven students).
// Why the boats were stopped: Ganter, in both ("to claim a thriving trading opportunity with China for the European colonisers"); Clark and May, 2013, ch. 1 (licences refused to "non-Australian operators").
// Notes: research_notes/D, story 2, and R, hole 4. Not to say: what the captain said on hearing; who waited on the beach in 1907; "golden age"; that one law in one day ended the trade; that she had never met any of them; what was said in 1986 or 1988; 16 January; Garngarr's story; that Laklak was the captain's grandchild.
// "Eighty years late": the boats came in December and January; the last season was 1906-07; the next boat came in January 1988.
const T = [
  'Saribanong was 81, and she knew that she had brothers and sisters in Australia. She could still name two of them.',
  'It was 1985, and she lived in Makassar, a port in Indonesia. That year she asked for help through a newspaper in Darwin, in the north of Australia. Did anybody know her relatives? And she begged a historian from the museum there, Peter Spillett, to find them.',
  'Her father, Husein Daeng Rangka, had been a captain. For more than a century the boats had sailed from Makassar to Australia on the December wind, and home again when it turned. All summer the crews camped on the beaches of Arnhem Land, where they boiled and dried sea cucumbers to sell to China. Some of them married there. Saribanong’s father had about ten children on that shore.',
  'In 1906 the Australians decided to stop the boats. One reason was that they wanted the trade for themselves. “I cannot believe it is really true,” a merchant in Makassar wrote. He sent one boat to find out. Its captain was Saribanong’s father. It was true. Before he sailed for home he and his friend Dayngmangu, a leader of the Yolngu people, exchanged gifts, so that they “would remember each other”. Saribanong was about three.',
  'In Arnhem Land the captain’s children had children, and grandchildren. Old people told them about the men who used to come in boats. It sounded like a legend.',
  'Then Spillett did what she had asked. In 1986, in Makassar, Saribanong met Laklak Burarrwanga and her cousins. They were her family, from the other side of the sea.',
  'Then a boat was built in the old way, out of wood. In December 1987 it sailed for Australia, with thirteen sailors and Spillett on board. Whether Saribanong lived to hear of it, our books do not say. One of the sailors was Mansyur, the captain’s grandson. He brought a bag of rice, as the boats used to. On a beach in Arnhem Land he was introduced to Matjuwi, the captain’s great-grandson. There were dances to welcome the crew. “A great family re-union took place,” Spillett wrote. At the next stop, Elcho Island, the Yolngu took Mansyur into the Yirritja family “in a highly emotional ceremony”.',
  'It was January, the right time of year for the boats. This one was eighty years late.',
];
export default [
  fol('Makassar and Arnhem Land, 1906 to 1988. Read it to somebody'),
  pic('k13-boat', 10, 18, 312, 184),
  set(['Her father had two families.', 'At 81 she went looking', 'for the other one.'], 17, 18.6, 298, 84, 70, { leading: 1.02 }),
  note('Crews from Makassar, like her father’s, at work in Raffles Bay, on the north coast of Australia, in 1839. They boiled the sea cucumbers in the big pots, and dried and smoked them in houses like these. Drawn by Louis\u00a0Le\u00a0Breton, who was there with French ships. National Library of Australia.', 10, 204, 312, 12, { size: 11.4 }),
  text(T, 10, 219, 312, 186, 3, { size: 16.5, leading: 1.42, gutter: 7 }),
  flood(10, 408, 312, 57, RED),
  set(['The sailors were welcomed “as if they were', 'coming home after a long absence”.'], 18, 410, 298, 40, 47, { color: CREAM, leading: 1.06 }),
  note('Ian McIntosh, an anthropologist who was on the beach at Elcho Island. In 1997 the story was sung as an opera in Makassar.', 18.2, 453.6, 294, 7, { size: 11.4, color: CREAM }),
];
