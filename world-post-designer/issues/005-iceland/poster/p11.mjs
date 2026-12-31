import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED, WHITE } from '../../../scripts/poster-kit.mjs';
// The dam at Miðkvísl, 25 August 1970. S. B. Sigurjónsdóttir, What changed in 43 years? (Lund, 2013), pp. 2-5; Vísir 26 January 2013, 2017, 2018, February 2024; Grapevine 3 June 2013. Notes: research_notes/new-look/A, story 2.
// Not to say: 43 years; that 113 were convicted; the two other names; that the whole valley agreed; that the big dam was blown up.
export default [
  fol('Everybody did it'),
  flood(10, 18, 312, 447, INK),
  pic('n11-matches', 10, 18, 122, 447),
  set(['Three men', 'blew up the', 'dam. A hundred', 'and thirteen', 'said they had.'], 138, 24, 181, 150, 77, { color: WHITE, leading: 1.02 }),
  text([
    'They had brought shovels. On the evening of 25 August 1970 a crowd of neighbours stood on a small dam in the north of Iceland, where the river Laxá leaves the lake Mývatn, and took it apart by hand. Then they struck concrete. But there was dynamite lying about. It belonged to the power company.',
    'Nobody was hurt. In a way it was the wrong dam. The one they feared had not been built yet. The town of Akureyri and the state wanted cheap electricity for the north, and planned a wall up to 57 metres high farther down the river. It would have put a valley under water. Men from the company had driven from farm to farm with the dates by which people must be gone.',
    'The farmers had sued, and written, and driven to Akureyri in a great convoy. The small dam had been built without the permits, one of them said, and so it “lay well for the blow”.',
    'Many people were questioned. In the end 113 of them said that they had done it. Sixty-five were given suspended sentences. There were fines as well. They were never collected.',
    'But who had set the charge? Nobody told the police that. It came out in January 2013, with a film: three men. Two were dead. The third, Arngrímur Geirsson, was asked whether history had proved them right. “I am not going to judge how large a part this one event had in it,” he said, “but people’s whole way of thinking about these things has changed a great deal. Though not enough.”',
    'The big dam was never built. In the rock there is a hall, blasted for a second turbine, that has stood empty ever since. River and lake have been protected by law since 1974, and the valley is still farmed. The argument is alive too. In 2024 a company that wants to build a small power station on the next river asked the people of the district: 57 in a hundred were for it, 24 against.',
  ], 138, 182, 176, 276, 2, { size: 17.2, leading: 1.32, gutter: 7, color: WHITE }),
  note(['113 matches.', 'Three are lit.'], 110.5, 446, 26, 10, { size: 9.4, color: WHITE }),
];
