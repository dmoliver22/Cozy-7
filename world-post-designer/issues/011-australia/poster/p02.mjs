import { fol, head, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources (all read): Murray and Howes, "Douglas Grant and Rudolf Marcuse", 2019 (ANU repository); Aaron Pegram, Australian War Memorial, "Under the Kaiser's crescent moon"; AWM Learn page on Douglas Grant. Notes: research_notes/A, story 2.
// Not to say: "rescued" without Ernie Raymont's words; which massacre; "a tribal fight"; bagpipes in the camp; that he was recorded; that he died in hospital. Elected: AWM only. Left the pub: June Madge, of the family.
const T = [
  'The Indian prisoners needed more clothes, and they needed curry powder. So the president of the camp’s Help Committee wrote letters for them, in a fine clear hand. He could recite Shakespeare. He spoke with a thick Scottish accent. He was Douglas Grant, an Aboriginal man from the rainforest of north Queensland.',
  'In 1887, when he was about two, he survived a massacre, says the Australian War Memorial. Robert and Elizabeth Grant, two Scots who were collecting birds and animals for a museum, took him away to Sydney. It was against the law. They brought him up as their son. “They meant well,” said Ernie Raymont, a Mamu-Ngadjon elder, in our own time, but “what they did was completely wrong.”',
  'The boy drew well. In 1897 his drawing of a bust of Queen Victoria won first prize. He became a draughtsman, and in 1916 a soldier. He was a sergeant, ready to sail, when officials noticed that no Aboriginal person could leave the country without permission. By the time he had it, he was a private.',
  'In April 1917, in the snow at Bullecourt in France, he was wounded and captured.',
  'Then he came to Wünsdorf, near Berlin. It was a strange camp, with a mosque, for the Germans hoped to win over Muslim soldiers. It held men from half the world, close to Berlin’s university. So the scholars came. They measured skulls, and his was one of them.',
  'Grant was “the prize piece”, his comrade Roy Kinghorne said later. Leonhard Adam, a lawyer who studied faraway peoples, questioned him and learned almost nothing new. What Grant could tell them about his people they already knew from books. He had read the anthropologists Spencer and Gillen too.',
  'His fellow prisoners saw a different man. They elected him president. When a group of Sikhs, Hindus, Muslims and Gurkhas was sent to a potash works more than 150 kilometres away, he made sure that what they received suited their religions. In June and July 1918 the Muslims kept Ramadan there, thanks to him.',
  'A sculptor, Rudolf Marcuse, modelled his head in bronze. For most of a century nobody in Australia knew where it was. In 2016 it turned up beside a fireplace in an English village. The owner had been told that it was an “African Negro”. He was thrilled to learn who it was.',
  'Grant himself went home. “The colour line was never drawn in the trenches,” he wrote in 1929. In Australia it was. He was asked to leave a pub, because other drinkers had told the police that an Aboriginal man was there. He urged the government to protect his people’s lives. In 1931 he broke down, and he spent most of ten years in a mental hospital. There he built a small Sydney Harbour Bridge in memory of the dead. It is still standing.',
  'Years later, on the day when Australia remembers its soldiers, Roy Kinghorne found him outside the service. “I’ve lived long enough to see that I don’t belong anywhere,” Grant said, “and they don’t want me.”',
  'Kinghorne took him by the hand, and they went in together.',
];
export default [
  fol('Wünsdorf, near Berlin, 1918'),
  head(['Fellow prisoners elected him president,', 'but at home he was asked to leave a pub.'], 10, 18, 312, 45, { leading: 1.05 }),
  text(T, 10, 68, 176, 397, 2, { size: 15.9, leading: 1.39, gutter: 7 }),
  pic('k02-calliper', 194, 66, 128, 262),
  set(['The scholars', 'learned almost', 'nothing from', 'him “that we', 'did not already', 'know from the', 'literature”.'], 207, 153, 102, 101, 36, { color: RED, align: 'center', leading: 1.1 }),
  note('Leonhard Adam, who questioned him', 207, 255, 102, 8, { size: 12, weight: 700, color: RED, align: 'center' }),
  set(['The Native Tribes', 'of Central Australia'], 211, 287.5, 94, 27, 26, { color: CREAM, align: 'center', leading: 1.05 }),
  note('In the calliper: a book by Spencer and Gillen, whom he had read', 194, 329, 128, 7, { size: 11, color: INK, align: 'center' }),
  pic('k02-grant', 224.5, 337.6, 97.5, 127),
  note('The photograph behind our front page. Otto Stiehl, an officer of the camp, took it at Wünsdorf.', 194, 424, 28, 41, { size: 11, leading: 1.3, color: INK }),
];
