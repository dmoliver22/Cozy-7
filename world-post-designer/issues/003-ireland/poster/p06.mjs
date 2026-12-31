import { fol, head, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// Source: Lilian Bland's letters in Flight, 19 February, 16 July and 10 September 1910 (page images; pp. 129, 561, 741-742) and her article of 17 December 1910. She died in 1971: her words are quoted briefly, with credit. Notes: research_notes/new-look/C, story 1.
// Not to say: thirty feet high (thirty feet is the run on the ground); the first woman in the world; a deaf aunt. The date, 31 August 1910, is the press's: "at the end of August".
const T = { size: 14.6, leading: 1.31, gap: 5 };
export default [
  fol('This page is happy from beginning to end.'),
  head(['She started her aeroplane’s', 'engine with a whiskey bottle', 'and her aunt’s ear trumpet.'], 10, 19, 312, 92, { leading: 1.04, maxSize: 80 }),
  text(['The engine had come, but not the petrol tank. It was a wet night in July 1910, at Carnmoney in the north of Ireland, and Lilian Bland could not wait. She filled a whiskey bottle with petrol, and looked for a pipe. The only one she could find was her aunt’s ear trumpet.',
    'It worked. It was “like a cat-fight on a very enlarged scale”, she wrote. The neighbours thought that a mill had blown up. Then the mechanic, who could not take his eyes off the engine, poured the petrol over the wing instead of down the trumpet, and the engine stopped “with a sigh”.',
    'She was a sports reporter, thirty-one years old. The summer before, a Frenchman had flown across the Channel, and she had decided to build an aeroplane of her own. She made it of spruce, bamboo and calico, and steered it with the handlebars of a bicycle. She called it the Mayfly.',
    'Before it had an engine she tried it on ropes, in the wind, with three men to hold it. It pulled the ropes through the hands of two of them and shot up twenty feet. Luckily Lilian Bland and the third man had hold of a long one.',
    'Then somebody lent her a field of 800 acres. It had a loose bull in it. If he charged, she wrote, “I shall have every inducement to fly!”',
    'For five weeks it rained and blew. At the end of August the air was still at last. She drove across the soaking grass with her eyes on the engine and her hands on the levers, and nothing much seemed to happen. She stopped, and walked back to look at the marks of the wheels.',
    'They went on for thirty feet. Then they stopped. She had been in the air.',
    '“I have flown!” she told the magazine Flight. The cattle were a bother, she added. They did not run away from an aeroplane. They charged it.',
    'The editor had only one question. Why still call it the Mayfly? “Why not now ‘Has flown’?”'], 10, 114, 312, 112, 3, T),
  head(['“I did not know I was off the ground!”'], 10, 228, 312, 28, { color: RED }),
  pic('n-grass', 10, 260, 196, 205),
  // the photograph: Flight, 16 July 1910, p. 561, photographer not named; she stands in it herself (art/n06_bland.py)
  pic('n06-bland', 214, 260, 108, 132.5),
  note(['Lilian Bland, in overalls, and her engine, July 1910. On the left, the marks of her wheels, drawn by us.'], 214, 394.5, 108, 10, { size: 9.6 }),
  set(['“Skirts are out of the', 'question with all the', 'wires, &c., not to', 'speak of oil.”'], 214, 409, 108, 56, 36.5, { leading: 1.07 }),
];
