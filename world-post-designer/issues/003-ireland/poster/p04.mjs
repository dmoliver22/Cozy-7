import { fol, head, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// Source: Thomas Ryan's statement to the Bureau of Military History, WS 783, signed 20 January 1953, pp. 16-18, 30-39, read on the page images; short quotations. Notes: research_notes/new-look/B, story 1.
// He was no bystander: he carried revolvers and volunteered. Who fired first is disputed: both sides stand on page 5. Not an All-Ireland final. Two Hogans: only Mick is named. The accuser is not named, and is not known.
// Fourteen dead that morning, and that nine were in pyjamas and not all were agents: Century Ireland. Conway's childhood: Sean Ua Cearnaigh, Irish Democrat, February 1987.
// The train: his account; Century Ireland thinks the soldiers and the window "most likely a gilding".
const T = { size: 15.8, leading: 1.32, gap: 5 };
export default [
  fol('A long story. The end is worth it.'),
  head(['They wanted to shoot a spy.', 'A footballer asked for proof.'], 10, 19, 312, 56, { leading: 1.05, maxSize: 70 }),
  pic('n04-wall-L', 10, 78, 322, 176, { fold: true }),
  note(['Tipperary’s football team against the railway wall in Croke Park, Dublin, 21 November 1920. Fifteen had come out to play. The gap at the fold is Mick Hogan’s.'], 10, 257, 312, 6, { size: 10 }),
  text(['The officer had no proof. He was only sure. A man called Chris Conway, once a British soldier, lived in his part of the hills, in south Tipperary, and Conway, he said, was a British spy.',
    'It was 1919 or 1920, and the IRA was fighting a hidden war against British rule. It shot spies. It also shot people whom it took for spies.',
    'His commander was a farmer in his early twenties called Thomas Ryan. Ryan called a meeting and asked for the evidence. There was none. So he put one question to the officer who was so sure. Would he take the responsibility for Conway’s death himself?',
    'He would not. But he still thought that Conway was a spy.',
    'So the matter was left there. Ryan was not happy with that, and went to see the man. Conway told him that he had been so poor that he joined the British army, and that he had run away from several of its regiments, because he did not want to fight for England. He would like to fight for Ireland. He had grown up in a poorhouse. Ryan let him live, and had him watched.',
    'On Saturday 20 November 1920 Ryan took the train to Dublin. He was a footballer too, and Tipperary had a match there. On the way some soldiers insulted a priest who was sitting with one of the players, and by Ryan’s own account he and another player threw two of them out of the window.',
    'He had not only come to play. That evening he carried revolvers through the streets for the IRA. He heard of a plan to kill British intelligence officers, a “big job coming off in the morning”, and he offered to take part. Later they told him that it had been called off.',
    'It had not. On Sunday morning IRA men went to eight addresses in Dublin and shot men whom they took for British spies, some of them in their pyjamas. Fourteen people died. Not all of them had been spies.',
    'A friend sent Ryan a message: stay away from the match. Ryan put on his football boots.',
    'The match was about ten minutes old when an aeroplane came over and dropped a signal light. Then the shooting began. Lorries of armed police had come to look for the killers of that morning. They were shot at first, said the government. A commission of the British Labour Party looked for a witness to that, and found none.',
    'Ryan and five other players lay down flat on the grass. Then, one by one, they ran for the fence. Mick Hogan was hit in the back. “I am done!” he said, when Ryan tried to lift him. A Wexford man in the crowd, also in the IRA, knelt down to pray in his ear, and was shot as well. His name, too, was Thomas Ryan.',
    'Fourteen people died of that minute and a half of firing. The youngest was ten.'], 10, 269, 312, 196, 3, T),
];
