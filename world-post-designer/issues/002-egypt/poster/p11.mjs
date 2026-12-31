import { fol, flood, head, set, deck, text, note, pic, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Source: F. Ll. Griffith, Catalogue of the Demotic Papyri in the John Rylands Library, vol. III (1909), pp. 65-70 (his own case), 82-91 (the family story that the Governor ordered him to write), read on the page (public domain). Picture: vol. I, plates XXIII to XXVI (art/n11_roll.py).
// Cut, and put into today's English after Griffith. Line 3 of column 2 holds the headline (p. 67). The fifth share: p. 85-86, given to the daughter's husband. The two boys: pp. 86-87. The island and the corn: 16/9-14 and 18/1-4 (about half was given back on the mainland). His father's house, the mason and the tablet: 18/14-18, "Let it alone: behold, no man seeth it". The fifty strokes were for not coming when sent for (p. 69).
// One side only: said once. Some scholars take it for literature or a draft; Griffith doubts the early history. Nobody is said to have died in the beating of 513. "Governor" is Griffith's word. About 513 BC (Griffith: 512). Pkoip: "evidently an officer sent by the Governor" (p. 67, n. 4).
const T = { size: 15.8, leading: 1.3, gap: 5 };
export default [
  fol('He asks you to read it to the end.'),
  pic('n11-roll', 10, 19, 312, 76.6),
  flood(157.75, 33.6, .7, 74, RED),
  note(['Four columns of a roll that is more than four metres long, read from right to left. The line in red says: “I have told you, and these priests will kill me.”'], 166, 98, 156, 11, { size: 11.4, leading: 1.34 }),
  head(['“I have told you, and', 'these priests will kill me.”'], 10, 110, 312, 80, { leading: 1.06, color: RED }),
  deck('Teuzoi, Egypt, about 513 BC. An official comes to a temple for his pay, and finds the grain store empty. What has ruined this town? Only the old scribe Petiese will tell you, says the chief priest. This is what Petiese wrote.', 10, 190, 312, 19, 20.5, { leading: 1.22 }),
  text(['Ahmosi, the official, had me called. “Tell me, I pray, how this town was ruined.” I said: “I shall not be able to tell you.” He set two men to keep me: “Let him stay in the sun until he tells me everything.” I suffered greatly in the sun, and I said: “Let me have a sheet of papyrus, that I may write it for you.”',
    'Ahmosi read it. He cried aloud: “By the sun god, it is you who were in the right!” I said: “I have told you, and these priests will kill me.” He sealed the papyrus and had it sent to the Governor. But another officer brought that same papyrus to our town, and to the priests.',
    'I was seized, with my son and my four brothers. On a feast day our guards drank beer and went to sleep. The new head of the temple came with his brothers and their staves. They beat us until they said: “They are dead.” They carried us to an old tower and threw us in, to pull it down on top of us.',
    'A man came, crying aloud: “Are you about to murder men in broad daylight?” So I was carried to my house. For three months I was in the hands of the doctors.',
    'I went aboard a timber boat by night, and came to Memphis. For seven months I pleaded with the Governor and his great men. The priests were sent for. The things I told were many, said the Governor. I was to go into a house and write down everything that had happened to my fathers.'], 10, 213, 312, 97, 3, T),
  flood(10, 311, 312, 96, CREAM),
  set('What he wrote in that house', 16, 314.5, 300, 14, 32, { color: RED }),
  text(['More than a hundred years ago my forefather raised this temple up again, and a fifth of its income went to his daughter’s husband. One harvest the priests said: “Shall he still take the fifth?” They told some young men: “Come in the evening with your staves. Lie down on the heap of grain, and bury your staves in it till the morning.”',
    'In the morning the daughter’s two boys, who were grown up, came to the temple. “Let the fifth part be measured,” they said. The young men drew their staves out of the grain. The boys fled up to the holy place, and at the entrance of the shrine they were beaten to death.',
    'In my father’s time the king’s officer took away the temple’s island and its corn. Only part of it came back. And the priests pulled down my father’s house. They brought a stonemason to deface my forefather’s tablet. “Leave it,” said a priest about the second one. “Nobody sees it.”'], 16, 331, 300, 73.5, 3, T),
  text(['When I had written it all, the priests were gone. They had paid a great man at court, and he had had them sent home. I wept before him. I did not know that he was the one. I was on my way home when travellers asked me:'], 10, 410, 97, 46, 1, T),
  set(['“Are you Petiese? Are you going to Teuzoi?', 'Do not tire yourself. Your house', 'has been set on fire.”'], 117, 411, 205, 42, 34, { color: RED, leading: 1.09 }),
  note(['Nobody has found the priests’ side of the story, and some scholars take the roll for a draft, or for a story. After F. Ll. Griffith, 1909, cut and put into today’s English.'], 10, 458, 312, 6, { size: 11, leading: 1.34 }),
];
