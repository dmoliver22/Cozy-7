import { fol, flood, set, head, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
// Sources, read on the page (research_notes/new-look/F, "The shorts for page 3"): camels: Central Narcotics Intelligence Bureau, Annual Report for 1939, pp. 44-47 and plate (its Arabic caption: men of the Frontiers Administration open the belly of a camel to look for cylinders). Pigeons: Quatremere, Histoire des sultans mamlouks, II, 2, pp. 115-120. Balloon: al-Jabarti, French translation VI, pp. 68-69. Captive: al-Jabarti VIII, p. 118.
// Absence list: British Museum EA 5634 after Erman, Life in Ancient Egypt, p. 124, the Hamburg note and Janssen (1980), in our own words. Ships: Hansard, Commons, 17 June 1968, cols. 872-882.
// 27 tins is the first camel only. Never "rattled"; no home town of the smugglers; what the captive's paper said is not told. The tin (art/n03_tin.py) must stay 53.75 mm wide (the box): then the tin itself is 15 cm long, its real size.
const T = { size: 13.4, leading: 1.3, gap: .45, indent: false };
export default [
  fol('The tin is printed at its real size. The first camel held 27.'),
  head(['There were 27 tins of', 'drugs inside the camel.'], 10, 19, 250, 60, { leading: 1.04, maxSize: 78 }),
  pic('n03-camel', 10, 80, 220, 132.2),
  pic('n03-tin', 267, 17, 53.75, 158.7),
  note(['A sample tin, from the', 'police report.'], 267, 177, 55, 12, { size: 11, leading: 1.36 }),
  note(['Men of the Frontiers Administration open a camel to look for tins. Those they have found lie on its stomach.'], 236, 195.5, 86, 18, { size: 11, leading: 1.36 }),
  text(['In 1939 the police heard that drugs were crossing Sinai inside camels. Which camels? Some thirty thousand came that way each year. One owner refused ten pounds for a miserable animal not worth three. That was a clue. But camels cost money, so the police slaughtered just one. If they were wrong, they would sell the meat. On 3 October they opened it. The 27 tins inside were full of hashish or opium. Seventeen more camels were carrying tins too. Eleven men went to prison, with fines of up to a thousand pounds. “Of course they cannot pay,” says the police report.'], 10, 216, 312, 32, 3, { ...T, gutter: 6 }),
  flood(10, 251, 150, 114, RED),
  set(['Ten pigeons, one message:', '“The pigeons have arrived.”'], 15, 254, 142, 27, 33.5, { color: WHITE, leading: 1.06 }),
  text(['The sultan in Cairo had a pigeon post. Only he was allowed to take the letter off the bird. If one came while he slept, they woke him.', 'In the autumn of 1289 some forty pigeons came to Cairo from a castle in Syria. Nothing happened that was worth a letter. But the birds had to fly home. So ten set off to report that they had come.', 'Two came down too soon. Their letters were opened, and everybody laughed.'], 15, 283, 82, 81, 1, { ...T, size: 13, color: WHITE }),
  pic('n03-slips', 102, 284, 52.5, 77),
  set('Why the men were not at work, about 1250 BC', 168, 251, 154, 11, 23, {}),
  set(['Brewing beer.', 'Stung by a scorpion.', 'Embalming his brother.', 'Sacrificing to the god.', 'His daughter was bleeding.', 'Ill. Ill. Ill. Ill.'], 168, 262.5, 154, 78, 34, { color: RED, leading: 1.07 }),
  text(['A foreman wrote this list on a slab of limestone. His men were probably cutting the king’s tomb. The red ink was his. Bleeding means what it says: when a wife or a daughter had her period, a man could stay at home.'], 168, 341, 154, 25, 2, { ...T, size: 13, gutter: 6 }),
  rule(10, 370, 100, { weight: 1.2 }), rule(116, 370, 100, { weight: 1.2 }), rule(222, 370, 100, { weight: 1.2 }),
  set(['The French promised', 'Cairo a flying ship,', 'and Cairo saw a kite.'], 10, 373, 102, 31, 27.5, { leading: 1.05 }),
  text(['The posters went up in 1798, when Napoleon’s army held the city: tomorrow a ship will sail through the air. The historian al-Jabarti went to look. A cloth like a tent, in three colours, filled with smoke and rose. Then the cup of fire fell off, proclamations rained down, and the balloon came after them. The French went red with shame. It was a kite, he wrote, like the ones that servants fly at weddings.'], 10, 404.5, 100, 60.5, 1, T),
  set(['A captive invented a', 'fortune, just to meet', 'the ruler of Egypt.'], 116, 373, 102, 31, 27.5, { leading: 1.05 }),
  text(['In 1807 captured British soldiers were sold in Cairo. One showed his owner a paper: the French consul, he said, would pay a fortune for it. The owner hurried there with the paper, meaning to keep the money. The consul would pay only in front of the ruler, the Pasha, who sent for the soldier. He confessed. He had done it, he said, just to get to the Pasha. The Pasha gave him money and sent him to his comrades.'], 116, 404.5, 100, 60.5, 1, T),
  set(['A six-day war left', 'fourteen ships in a lake', 'for eight years.'], 222, 373, 100, 31, 27.5, { leading: 1.05 }),
  text(['They were passing through the Suez Canal in June 1967 when war broke out on its banks. The canal was closed, and they dropped anchor in a lake halfway. (A fifteenth lay in a smaller one.) The canal stayed shut until 1975. After the first year a British minister said who was paying for it. He named the shipowners, and then “private citizens unfortunate enough to have luggage in the holds”.'], 222, 404.5, 100, 60.5, 1, T),
];
