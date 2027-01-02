import { fol, set, text, note, pic, deck, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: Pereira, Historia de Minas, 1888, pp. 22 and 36-43 (Ge'ez read on the page image; Portuguese; our English); short chronicle, Basset 1881, pp. 101-110; Castanhoso in Whiteway 1902, pp. 82-86. Notes: research_notes/D, 1.
// Not to say: that each mother held the other's son; that the mothers met; "1543" for the exchange; that the price of the second marriage is history ("they say").
export default [
  fol('The sea off Massawa, about 1544'),
  set(['Two ships met at sea,', 'each with the other’s son'], 10, 18.5, 312, 48, 61, { leading: 1.02 }),
  text(['Two ships came together until they lay side by side. In each of them stood a boy from the other side of a war. Oaths had been sworn. Now both boys had to be handed over in the same moment, “neither first nor last, for fear of treachery and deceit”. Their mothers were not on board. Nobody says that they ever met.'], 10, 65, 312, 30, 2, { size: 16, leading: 1.34, gutter: 10 }),
  pic('e10-ships', 10, 92, 312, 236),
  set('Minas is in this one', 73, 114, 110, 11, 24, { color: CREAM }),
  text([
    'He was a Christian king’s son. In 1539 he was caught by the Muslim army that held most of Ethiopia. Its leader, Imam Ahmad, ordered him and two cousins to be castrated. The cousins were. Minas was spared, because, the chronicle says, God softened the imam’s heart, “and the heart of his wife”. Her name was Bati del Wambara. She had a boy of her own.',
    '“Let us do him good,” the two of them said, “so that the Lord may give our son a good reward.” Later the imam needed soldiers with guns, and he sent Minas to the Turkish pasha in Yemen as a present. On the way a camel ran off with him, and he was lost for six days. In Del Wambara’s house there was loud crying on the day he left, “because she looked on him as her son”.',
  ], 73, 126, 226, 72, 2, { size: 14.6, leading: 1.33, color: CREAM, gutter: 9 }),
  set('Muhammad is in this one', 32, 230, 130, 11, 24, { color: CREAM }),
  text([
    'He was Del Wambara’s eldest. In 1543 the imam was killed in battle. She got away, and her boy did not. The king, who was Minas’s brother, had him guarded in his house and did not harm him.',
    'Now each mother’s son was in the hands of the other side. Del Wambara sent the message that you see below. Queen Sabla Wangel answered “with joy and gladness”. But the pasha still had Minas, and did not want to part with him. Del Wambara had to win over the pasha, and the sultan too. Then the pasha asked for a thousand ounces of gold as well. The queen got it from the lords of Tigray.',
  ], 32, 242, 226, 72, 2, { size: 14.6, leading: 1.33, color: CREAM, gutter: 9 }),
  pic('e10-message', 18, 333, 296, 15.65),
  note('“Send me my son; I will send you your son.” One mother to the other, as the chronicle has it in Ge’ez', 18, 350, 296, 8, { size: 14, weight: 700 }),
  text([
    'They crossed. The two cousins came home as well.',
    'Minas’s mother had tents put up and carpets laid. She threw her arms round his neck and kissed him all over, “weeping tears like water”. “This my son was dead and lives again,” she told her guests. The feast lasted seven days.',
    'How the other mother met her son, we have not found written down. Our story comes from the Christian court. Even there, it is Del Wambara who saves the boy.',
    'It did not end the war. They say that she named a price for marrying again: the head of the king who had killed her husband. He had once promised his own sister to the man who brought him the imam’s. In 1559 the army of the man who wanted her killed that king.',
    'So Ethiopia needed another one. It took his brother Minas, the boy from the first ship.',
  ], 10, 364, 312, 100, 3, { size: 16.6, leading: 1.36, gutter: 8 }),
];
