import { fol, flood, head, deck, text, note, pic, RED } from '../../../scripts/poster-kit.mjs';
// Source: F. Ll. Griffith, Catalogue of the Demotic Papyri in the John Rylands Library, vol. III (1909), pp. 65-70 (his own case), 82-91 (the family story that the Governor ordered him to write), read on the page (public domain). Picture: vol. I, plates XXIII to XXVI (art/n11_roll.py).
// Cut, and put into today's English after Griffith. Line 3 of column 2 holds the headline (p. 67). The fifth share: p. 85-86, given to the daughter's husband. The two boys: pp. 86-87. "A time may come": p. 91. The lament: p. 91. The fifty strokes were for not coming when sent for (p. 69).
// One side only: said once. Some scholars take it for literature or a draft; Griffith doubts the early history. Nobody is said to have died in the beating of 513. "Governor" is Griffith's word. About 513 BC (Griffith: 512). Pkoip: "evidently an officer sent by the Governor" (p. 67, n. 4).
const T = { size: 16.7, leading: 1.31, gap: 5 };
export default [
  fol('He asks you to read it to the end.'),
  pic('n11-roll', 10, 19, 312, 76.6),
  flood(157.75, 33.6, .7, 74, RED),
  note(['Four columns of a roll that is more than four metres long. It reads from right to left. We have printed one line in red.'], 166, 98, 156, 11, { size: 11.4, leading: 1.34 }),
  head(['“I have told you, and', 'these priests will kill me.”'], 10, 110, 312, 80, { leading: 1.06, color: RED }),
  deck('Egypt, about 513 BC. An official finds a temple’s grain store empty, and asks how the town was ruined. Only old Petiese, the temple scribe, will tell him the truth, says the chief priest. Here is what Petiese wrote.', 10, 190, 312, 19, 20.5, { leading: 1.22 }),
  text(['Ahmosi, the official, had me called. “Tell me, I pray, how this town was ruined.” I said: “I shall not be able to tell you.” He had me put on to his ship. He said: “I have not beaten you, because you are an old man, and you would have died.”',
    'He set two men to keep me: “Let him stay in the sun until he tells me everything.” I suffered greatly in the sun, and I said: “Let me have a sheet of papyrus, that I may write for you everything that happened.”',
    'Ahmosi read it. He cried aloud: “By the sun god, it is you who were in the right!” I said: “I have told you, and these priests will kill me.” He sealed the papyrus and had it sent to the Governor.',
    'Only a few days had passed when another officer, Pkoip, came to our town, Teuzoi, and brought that same papyrus to the priests.',
    'I was seized, with my son and my four brothers. On a feast day everyone was drinking beer, and our guards drank beer and went to sleep. The new head of the temple came with his brothers and their staves. They beat us until they said: “They are dead.” They carried us to an old tower and threw us in, to pull it down on top of us.',
    'A man came, crying aloud: “Are you about to murder men in broad daylight?” So I was carried to my house. For four days I did not know where in the land I was. For three months I was in the hands of the doctors.',
    'I went aboard a timber boat by night, and came to Memphis. For seven months I pleaded with the Governor and his great men. The priests were sent for, and were given fifty strokes each, for coming late. The things I told were many, said the Governor. I was to go into a house and write down everything that had happened to my fathers.',
    'So I wrote. More than a hundred years ago my forefather raised this temple up again, and a fifth part of its income was given to his daughter’s husband. One harvest the priests said: “Shall he still take the fifth?” They told some young men: “Come in the evening with your staves. Lie down on the heap of grain, and bury your staves in it till the morning.”',
    'In the morning the daughter’s two boys came to the temple. “Let the fifth part be measured,” they said. The young men drew their staves out of the grain. The boys fled up to the holy place, and at the entrance of the shrine they were beaten to death.',
    'My forefather had two old priests punished, and let the others go. “A time may come,” he told them, “when a son of mine who is here is weaker than you.” He was going down to his ship when his daughter wept before him. “The boys who were killed are in the temple,” she said. “They have not been brought out.”',
    'When I had written it all, the priests were gone. They had paid a great man at court, and he had had them sent home. I wept before him. I did not know that he was the one.',
    'On my way home, travellers asked me: “Are you Petiese? Are you going to Teuzoi? Do not tire yourself. Your house has been set on fire.”'], 10, 215, 312, 236, 3, T),
  note(['Nobody has found the other side, and some scholars take the roll for a draft, or for a story. It was dug up, we are told, in a pot in the same town. After F. Ll. Griffith, 1909. We have cut his translation and put it into today’s English.'], 10, 453, 312, 11, { size: 11.4, leading: 1.34 }),
];
