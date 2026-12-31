import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED, WHITE } from '../../../scripts/poster-kit.mjs';
// The dam at Miðkvísl, 25 August 1970. S. B. Sigurjónsdóttir, What changed in 43 years? (Lund, 2013), pp. 2-5; Vísir 26 January 2013, 2017, 2018, February 2024; Grapevine 3 June 2013. Notes: research_notes/new-look/A, story 2.
// Not to say: 43 years; that 113 were convicted; the two other names; that the whole valley agreed; that the big dam was blown up.
export default [
  fol('Everybody did it'),
  pic('n10-matches', 10, 18, 134, 447),
  set(['Three men', 'blew up the', 'dam. A hundred', 'and thirteen', 'said they had.'], 146, 20, 176, 150, 75, { leading: 1.03 }),
  text([
    'They had brought shovels. On the evening of 25 August 1970 a crowd of neighbours stood on a small dam in the north of Iceland, where the river Laxá leaves the lake Mývatn, and took it apart by hand. Then they struck concrete. But there was dynamite lying about. It belonged to the power company. Around midnight, by one account, the dam went up. The film about it is called Hvellur: Bang.',
    'Nobody was hurt. Who had set the charge? Many people were questioned, and in the end 113 of them said that they had done it. Sixty-five were given suspended sentences. There were fines as well. They were never collected. But nobody told the police who it really was.',
    'In a way it was the wrong dam. The one they feared had not been built yet. The town of Akureyri and the state wanted cheap electricity for the north, and planned a wall up to 57 metres high farther down the river, which would have put a valley under water. Men from the company had driven from farm to farm with the dates by which people must be gone.',
    'The farmers had sued, and written, and driven to Akureyri in a great convoy. The small dam was an easy target, one of them said: it had been built without the permits.',
    'The big dam was never built. River and lake have been protected by law since 1974, and the valley is still farmed. Inside the rock there is a hall, blasted for a turbine that never came. It stands empty.',
    'The secret lasted until January 2013, when the film came out: three men. Two were dead. The third, Arngrímur Geirsson, was asked whether history had proved them right. “I am not going to judge how large a part this one event had in it,” he said, “but people’s whole way of thinking about these things has changed a great deal. Though not enough.”',
  ], 146, 178, 176, 282, 2, { size: 17.6, leading: 1.33, gutter: 7, hyphens: false }),
  note(['113 matches. Three are lit.'], 146, 459, 90, 5, { size: 9.4 }),
];
