import { fol, set, text, pic, note, INK, RED } from '../../../scripts/poster-kit.mjs';
// Pages 6-7. C. A. Jenkins, "Nine Days Entombed", Wide World Magazine XIX, 1907, pp. 536-544; The West Australian, 21-30 March 1907; Sunday Times, Perth, 24 and 31 March 1907 (texts downloaded for Issue 010); L. Zunini, L'Australia attuale, 1910. Notes: research_notes/B, story 1.
// Not to say: reached on the sixth day; taken for the devil; nine days in total darkness; that he prayed or did not; Hoover; that Hughes came on the train or worked alone; that the letters were written in English; exact depths of water; dates for the letters.
const T = [
  'What caught Modesto Varischetti’s attention first was the noise of a candle box. It was floating past him, along a tunnel a thousand feet under the ground.',
  'It was Tuesday 19 March 1907, in a gold mine at Bonnievale, Western Australia. He was alone, cutting a narrow shaft upwards from the tenth level. He was 32, a widower with five children in Italy, and, a newspaper said, a jovial man. This was not even his job. Because of the weather he had taken another man’s place.',
  'Then the weather came down after him. A cloudburst put a river into the mine. Varischetti climbed down and made for the way out. He got twenty feet. The water rose until it nearly filled the tunnel, and he had to go back to his hole. His matches were soaked. He had a watch, but it stopped several times, and he did not know for how long. He simply wound it up and set it going again. That evening every man came up but one.',
  'By now the water in the mine stood far above his head. He was alive because he was sitting in a bubble. The air trapped at the top of his hole held the water down. When the engineers saw that it was leaking, they pumped more air to him through the pipe of his own drill.',
  'Down there he “knocked and knocked and knocked”. But nobody knew if he was alive. Another Italian went along level nine until he stood above the hole, and knocked nine times on the rock. Ten knocks came back.',
  '“That’s why I knocked ten,” Varischetti explained later, “as I was in No. 10 level.”',
  'They bailed for a day and a night. The water fell nine inches. So the inspector of mines sent for divers, and a special train left Perth with two diving suits. Nearer by, a miner called Frank Hughes heard about it at work. He had been a diver once. He gave his name, and then went down to work as usual, for he did not want to lose a day’s pay for nothing. “I’ll do my best,” he said. “That’s all a man can do.”',
  'On Friday he went down in a suit that weighed 180 pounds. Tom Hearne, who was about 60, stood in the flooded passage and minded his lines. Hughes walked on alone in black water, with mud to his knees. He found the hose of the lost man’s drill. He shook it three times. Nothing. He shook it again, and the hose shook back.',
  'That afternoon he tried once more. Varischetti, in the dark, saw the water move. He saw bubbles, and then a lamp, and under the lamp a diver. He was not frightened, he said. He had seen divers at sea. They shook hands. He took the lamp and held it all round the strange suit, and stared. Hughes, inside his helmet, could not say a word.',
];
export default [
  fol('Bonnievale, Western Australia, March 1907'),
  pic('k06-under', 10, 18, 312, 184),
  note('Under the ground by candlelight, 900 feet down, 1907. Two of the men at the back are in diving suits. Photograph by F. Martyn, State Library of Western Australia.', 10, 204, 312, 7, { size: 11, color: INK }),
  set('Knock knock knock knock knock knock knock knock knock', 10, 212, 312, 17, 33.4),
  set(['One miner did not come up.', 'So they knocked.'], 10, 228, 312, 65, 78.5, { leading: 1.09 }),
  text(T, 10, 295, 312, 170, 4, { size: 15.25, leading: 1.355, gutter: 6 }),
];
