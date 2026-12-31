import { fol, head, set, deck, text, note, pic, rule, RED } from '../../../scripts/poster-kit.mjs';
// Sources: F. Ll. Griffith, Catalogue of the Demotic Papyri in the John Rylands Library, vol. III (1909), pp. 65-70, read on the page (public domain); picture: vol. I, plate XXIV, column 2.
// His words are cut (...) and put into today's English: thou/you, "As Pre liveth" = By the sun god, "slew me with beating" = killed me with beating (a common way of speaking, Griffith p. 67 n. 11).
// Line 3 of column 2 holds "Said I, Lo, I have told thee ... these priests will slay me. (Then) he sealed the papyrus, he caused me to seal it" (p. 67). Not "his handwriting": a scribe's copy or a draft is possible.
// The headline is the red line itself. One side only; some scholars take it for literature or a draft. Nobody is said to have died. "Governor" is Griffith's word. About 513 BC (Griffith: 512).
const T = { size: 16.6, leading: 1.29, gap: 5 };
export default [
  fol('He asks you to read it to the end.'),
  head(['“I have told you,', 'and these priests', 'will kill me.”'], 10, 19, 312, 106.5, { leading: 1.03, color: RED, maxSize: 98 }),
  deck('Egypt, about 513 BC. An official finds a temple’s grain store empty and asks who ruined the town. Only old Petiese, the temple scribe, will tell him the truth, people say. This is Petiese’s own account.', 10, 130, 312, 18, 19.5, { leading: 1.22 }),
  pic('n11-petiese', 10, 151, 156.5, 158),
  rule(165, 181.6, 16, { color: RED, thickness: 0.6 }),
  set(['It is the red line.', 'By his own account,', 'they very nearly did.'], 185, 170, 137, 52, 41, { leading: 1.06 }),
  note(['The petition is written on a roll more than four metres long, and reads from right to left. The red line is the third.', 'Petiese’s is the only side we have. Some scholars take the roll for a draft, some for a story. It was found, we are told, in a pot in the same town.', 'Translated by F. Ll. Griffith, 1909. We have cut it, and changed “thou” to “you”.'], 185, 230, 137, 76, { size: 13, leading: 1.36, gap: .8 }),
  text(['Ahmosi, the official, said to me: “Tell me, I pray, how this town was ruined.” I said: “I shall not be able to tell you.” He had me put on to his ship. He said: “I have refrained from beating you because you are an old man, and you would have died.”',
    'He set two men to keep me: “Let him stay in the sun until he tells me everything.” I suffered great fatigue in the sun, and I said: “Let me have a sheet of papyrus, that I may write for you everything that happened.” I wrote everything that was done to ruin Teuzoi.',
    'Ahmosi read it. He cried aloud: “By the sun god, it is you who were in the right!” I said: “I have told you, and these priests will kill me.” He sealed the papyrus and had it sent to the Governor.',
    'Only a few days had passed when Pkoip came to Teuzoi, and brought the papyrus to the priests.',
    'I was seized, with my son and four brothers of mine. On the day of the festival everyone in the town was drinking beer, and our guards drank beer and went to sleep. The new head of the temple came with his brothers and their staves. They killed me with beating. Then they stopped, saying: “They are dead.” They carried us to an old tower and threw us in, to pull it down on top of us.',
    'A man came, crying aloud: “Are you about to murder men in broad daylight?” They took us out. I spent four days not knowing where in the land I was, and three months in the hands of the doctors.',
    'I went aboard a timber boat by night and came to Memphis. Seven months I pleaded with the Governor and his great men. The priests were given fifty strokes each, and left. They paid a great man at court, and he had them sent home. I did not know it.',
    'On my way home, travellers asked me: “Are you Petiese? Are you going to Teuzoi? Do not tire yourself. Your house has been set on fire.”'], 10, 317, 312, 147, 3, T),
];
