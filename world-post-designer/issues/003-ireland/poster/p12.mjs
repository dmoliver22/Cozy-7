import { fol, head, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// Sources: Richard Fitzpatrick, Irish Examiner, 2013 (arid-20253556) and Irish Examiner, 2023 (arid-41299033); Dermot Bolger, Irish Times, 14 May 2016; National Maritime Museum of Ireland, sheet on the Kerlogue. All in copyright: short credited quotations only. Notes: research_notes/new-look/B, section 2.
// Not to say: the German ships were bombed (they were sunk by the guns of two British cruisers); the oranges saved lives; the Germans tried to take the ship; everybody was saved. The captain wounded in October was not Donohue.
// Drawing: length 142 ft (43.3 m) = 240 mm. Depth, decks and rooms are ours; 57 in the engine room and 14 in the wheelhouse are on record, the places of the other 97 are a guess: the note says so.
const T = { size: 15.8, leading: 1.33, gap: 0, color: '#ffffff' };
export default [
  fol('Count them. There are 168 in black and ten in red.'),
  head(['An Irish crew of ten pulled', '168 Germans out of the sea,', 'and had to leave the rest.'], 10, 19, 312, 100, { leading: 1.04 }),
  pic('n12-ship', 10, 122, 312, 343),
  text(['The aeroplane was German, and it was circling. The men on the Kerlogue waited for the bombs. Two months before, British pilots had taken the little Irish ship for a French one, and shot at her for twenty-five minutes. The captain’s legs were broken. She had a new captain now, Tom Donohue.',
    'No bombs fell. The aeroplane dropped flares. It was asking for help.',
    'It was 29 December 1943, in the Bay of Biscay. Ireland was neutral. The Kerlogue was going home from Lisbon with oranges. She turned aside. On the tops of the waves her crew saw rafts, with men on them, and men holding on to the sides. “At first we did not know if they were Allied or Axis,” the chief officer said. Then somebody saw the long ribbons on a sailor’s cap. They were Germans.',
    'British cruisers had sunk three German warships the day before. More than 700 men had gone into the water.',
    'For ten hours the Irish pulled them out, with their hands and with hooks, and let each wave lift the next man to the rail. The dead were put back, to make room for the living. Fifty-seven men stood in the engine room. The engineer could not get to his engine any more. He made signs, and the Germans worked the engine for him.',
    'At last the ship could hold no more, and there were still men in the water. “Comrade! Comrade!” they called. Gary Roche of the engine room heard them in his sleep for the rest of his life.',
    'The senior German officer asked for a port in France. Donohue refused. The British told him to make for a port in Wales. He did not go there either. He took them to Ireland. Four men had died on the way. The rest were kept in a camp until the war was over.',
    'In 2023 a woman stood at the memorial in Wexford. Her grandfather, Richard Langer, had been one of them. He had two children, three grandchildren and six great-grandchildren. “All of us,” she said, “owe our existence to Captain Donohue and his crew.”'], 18, 230, 296, 158, 3, T),
  head(['“Comrade! Comrade!”'], 18, 376, 200, 34, { color: '#ffffff' }),
  note(['The Kerlogue was 43 metres long. Fifty-seven men stood in her engine room and fourteen in the wheelhouse. Where the others stood, and how the rooms lay, is our guess. The circles are the oranges. The men in the water are drawn, not counted.'], 18, 453, 296, 9, { size: 9.6, leading: 1.3, color: '#ffffff' }),
];
