import { fol, set, text, note, pic, rule, INK, RED } from '../../../scripts/poster-kit.mjs';
// Sources: J. M. Flad, 60 Jahre in der Mission unter den Falaschas (with Pauline Flad's diary), pp. 164-239; H. A. Stern, The Captive Missionary, 1868, pp. 283, 311; Illustrated London News, 6 June 1868, pp. 552, 566. Workneh: R. Clark, Missions of the C.M.S. in the Punjab, 1904, pp. 78-79; P. H. G. Powell-Cotton, A Sporting Trip through Abyssinia, 1902, pp. 97-101; P. Garretson, A Victorian Gentleman and Ethiopian Nationalist, 2012 (summaries). Notes: research_notes/B, 1 and 3.
// Not to say: which figure in the engraving is Pauline; "mad king"; that Sahhelu died "for her"; that the money was hers; "rescued", "stolen", "orphan" (outside the quotation); the scars and the grandmother.
const A = [
  '“The king is here. Open!” It was eleven at night. Pauline Flad lay behind a curtain with her children. An officer with a sword and a spear pulled it back, searched the house, found nothing, and wished her “be comforted”. “The king may keep his ‘be comforted’ for himself,” she answered.',
  'She had plenty to hide. She ran the prisoners’ secret post, says her son. Letters went out in hollow walking sticks, between the soles of sandals, and round the necks of donkeys, sewn up in leather like charms.',
  'She was a nurse, married to a missionary, Martin Flad. They had come to turn the Beta Israel, the Jews of Ethiopia, into Christians. Then Emperor Tewodros wrote to Queen Victoria and got no answer. He put her consul in chains, and other Europeans too.',
  'In April 1866 he wanted a man to take a letter to London and come back. Nobody comes back for love of me, he said, but Mr Flad will come back for his wife and children. So Flad went, and they were kept. “Shall we ever see each other again?” she asked herself that night.',
  'The people who helped her risked more than she did. Debtera Sahhelu hid a prisoner’s money. When he was caught, he told the king that it was his own. His hands and feet were cut off, and he died. “The Lord will not forget this act of loyalty,” says her diary.',
  'After a year and ten days Flad was back, and the Queen’s answer was no. “You came back into this fire,” the emperor told him, “not for my sake, but for your wife and children.”',
  'At Easter 1868 a British army stood under the fortress of Maqdala, and Tewodros let his captives go. Flad was already down in the camp, and safe. His family was not. He climbed back up and fetched them.',
  'Some ten days after the fortress fell, on the long march to the sea, Pauline Flad had a little girl. They named her Arnatie. Her father says what it means: my freedom.',
];
const B = [
  'There was another child on that mountain. His name was Workneh, and he was two or three. His parents were the emperor’s prisoners. After the battle he was alone, and nobody knows how that came about. A British colonel picked him up and took him along to India.',
  'The colonel died three years later. A second one, Charles Martin, paid for his schools, and the boy was called Charles Martin too. A report of 1881 must mean him: “an Abyssinian lad, picked up during the war as an orphan baby, to be made the soldiers’ pet”.',
  'He studied medicine in Lahore and in Scotland, and became a surgeon in Burma. There, in 1896, he read that Ethiopia had beaten an Italian army at Adwa. He made up his mind to go home.',
  'It took three years. After a night of rain an Englishman rode with him to Emperor Menelik’s palace. They laughed and talked about dogs. Then somebody said “Maqdala”, and the emperor looked serious for a few minutes.',
  'He became the emperor’s doctor. He found an uncle, a merchant, and so a family.',
  'In 1935 Italy was about to attack again, and Ethiopia needed somebody to speak for it in London. It sent the child that the British army had carried away.',
];
export default [
  fol('Ethiopia, 1866 to 1868'),
  set(['She hid letters', 'in walking sticks,', 'and named her', 'baby Freedom'], 10, 16, 190, 92, 60, { leading: 1.03 }),
  pic('e05-freed', 10, 112, 186, 113.3),
  note('The freed prisoners leave the British camp in April 1868. Mr and Mrs Flad are here somewhere, says the London paper. It does not say which they are.', 10, 227.5, 186, 12, { size: 11.4 }),
  text(A, 10, 243, 186, 222, 2, { size: 14.8, leading: 1.37, gutter: 7 }),
  pic('e05-cane', 200, 18, 30, 447),
  set(['How does a small', 'child carried off', 'by soldiers come', 'home a surgeon?'], 234, 17, 88, 56, 33, { leading: 1.06 }),
  text(B, 234, 74, 88, 290, 1, { size: 14.8, leading: 1.37 }),
  rule(234, 356, 88, { thickness: .3 }),
  note(['Other hiding places: between the soles of a sandal, and in a leather case for a donkey’s neck.'], 234, 360, 88, 20, { size: 12.6, weight: 700 }),
  pic('e05-hiding', 234, 380, 88, 60),
  note(['About 25 gold pieces were once sent to the prisoners inside a bamboo cane.'], 234, 449, 88, 16, { size: 12.6, weight: 700 }),
];
