import { fol, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// Novella del Grasso legnajuolo, ed. Moreni, Florence 1820, pp. 1-53 (scan). Katalin Prajda, "Manetto di Jacopo Amannatini, the Fat Woodcarver", Acta Historiae Artium 57 (2016), pp. 5-21: in Pippo Scolari's service; "Manetto da Osora, bene che sia fiorentino", 1426; died between 1450 and 1452. Notes: research_notes/new-look/B, story 2.
// Not to say: that the joke is proved; that he went mad; that he never spoke to Brunelleschi again; an exact date.
const P = [
  'One winter evening in 1409 a woodcarver came home and found the door bolted. He knocked. “Who is there?” somebody called, and it was his own voice. “I am the Fat One,” he said. All Florence called him that. But the voice spoke as if it were the Fat One, and told him to go away. It called him Matteo.',
  'A friend strolled past in the dusk. “Good evening, Matteo.” It was Donatello, the sculptor. So the woodcarver went to the square of San Giovanni, to wait for anybody who knew him. Instead the officers came and arrested Matteo for Matteo’s debts.',
  'He spent the night in prison. In the morning he saw a customer through the window, and smiled. The man looked at him as one looks at a stranger. Two strangers came, called him brother, paid his debt and scolded him. A priest held his hand and begged him to stop saying that he was the Fat One. He promised, “unless I should turn back into the Fat One”.',
  'They gave him something in his drink. He woke in his own bed, with his feet on the pillow. “This is surely my room, from when I was Matteo,” he thought. “But when did I come in here?” In the workshop every saw lay with its teeth the wrong way.',
  'It was a joke. He had missed a supper, and his friend Filippo Brunelleschi, whose dome now stands over Florence, had planned it all, and had done the voice. When the woodcarver saw through it, he hired a horse. He heard the city laughing as he rode away, as far as Hungary. There he became a master builder, and rich.',
  'Years later he told Filippo everything that had gone on inside his head. That is how we know it. But once he also said to his face: “You know it better than I do, you who mocked me so in the cathedral.”',
  'The rest we have from men who had heard Brunelleschi tell it, again and again. But the woodcarver was real. His name was Manetto Ammannatini. In 1426 an envoy from Florence met him in Hungary, and wrote down who he was. “Manetto of Ozora,” he put, “although he is a Florentine.”',
];
export default [
  fol('Florence, 1409. A man with somebody else’s name.'),
  set(['“I will stand here until someone passes who knows me, and will say who I am.”'], 10, 24, 312, 13, 27.5, { color: RED, align: 'center' }),
  set(['He knocked at his own door, and', 'his own voice told him to go away.'], 10, 42, 312, 52, 61, { leading: 1.08 }),
  text(P, 10, 99, 312, 118, 4, { size: 14.6, leading: 1.33, indent: true, gutter: 6 }),
  pic('n05-grasso', 76, 216, 246, 246 * 3423 / 3387),
  note('Manetto Ammannatini, the Fat Woodcarver, as an engraver in Florence imagined him in 1820. From the book that we quote here; this copy is at the Getty Research Institute.', 10, 232, 78, 22, { size: 10.5 }),
];
