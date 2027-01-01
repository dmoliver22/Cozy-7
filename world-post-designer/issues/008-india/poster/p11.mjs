import { fol, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// "Jooruor Sing,h" (Zorawar Singh). T. D. Broughton, Letters Written in a Mahratta Camp during the Year 1809 (1813), Letter XXIV, Roopahelee, 8 September; 1892 edition, pp. 196-198. One witness, who met her. Notes: research_notes/new-look/A, section 2.
// Not to say: her own name; the size of the debt; that she fought in a battle; that the brother was freed; that she is in the picture; "India's first woman soldier".
export default [
  fol('Scindia’s camp, 1808'),
  pic('n11-camp', 10, 18, 312, 228),
  set(['She became', 'a soldier', 'to buy her', 'brother out', 'of prison.'], 10, 255, 146, 156, 80, { color: RED, leading: 1.08 }),
  note(['“A Bazar in Seendhiya’s Camp”, from Captain', 'Broughton’s book, 1813. We know of no', 'picture of her.'], 10, 444, 144, 20, { size: 12, color: INK, leading: 1.36 }),
  text([
    'In 1808 a young soldier followed another one to the bathing place. He was curious. For two or three years Jooruor Singh had served beside him in the army of Daulat Rao Scindia, one of the great rulers of India. Singh was quiet, did his duty, and was liked by officers and men. But Singh always cooked alone, ate alone and washed alone. Now the young man saw why. Jooruor Singh was a woman.',
    'The whole camp talked of it, and she went on serving. “From the moment when her sex was discovered,” wrote Captain Thomas Broughton, an Englishman who lived in the camp, “she met only with increased respect and attention from her comrades, not an individual presuming to utter a word that might insult her (…).”',
    'Scindia’s wife offered her a place in her own household. She declined. Scindia offered her promotion. She declined. Broughton asked to see her, and one of his soldiers, who knew her, brought her to his tent. She was about twenty-two, and spoke freely of her work, neither bashful nor bold.',
    'In the end the reason came out. She had one brother, and he was in prison in Bhopal, for debt. She had taken a man’s name and a soldier’s pay to buy him free.',
    'When Scindia heard this he let her go, with a handsome present of money and a letter to the ruler of Bhopal, asking him to look after them both. That is the last we hear of her. The captain did not write down her real name.',
  ], 168, 257, 154, 207, 1, { size: 16, leading: 1.38, gap: 0 }),
];
