// Issue 009 · page 5 · TWO CHILDREN · custom: the ladder of years. One scale of years runs down the middle of the page, today at the top, and
// two stories hang on it: the boy of 1.5 million years at the left, his lake and his height on a door frame first; the cave child of 78,000 years at the right, story first and
// the drawn grave at the foot.
// Sources (V5, Q1, Q2; D):
// - J. M. Harris, Terra 24:4 (1986), pp. 21-24, an eyewitness [read]; Jeni Anindo, Jerusalem Star, 5 Dec 1985, p. 7 [page image];
//   Leakey Foundation, "Kamoya Kimeu"; Smithsonian Human Origins, KNM-WT 15000 [all read].
// - Max Planck Institute, 5 May 2021; Armitage; Crowther and Faulkner; Martinon-Torres (Spanish; our translation), The Conversation [all read].
// - The lake: NASA GIBS, MODIS Terra corrected reflectance (true colour), 3 January 2025, 2.1-4.9 N, 35.30-36.84 E; the place: 4.11 N, 35.87 E (I, V5).
// - Heights of today: WHO growth reference 2007, boys, median: 116.0 at six, 121.7, 127.3, 132.6 at nine, 159.7 at 13 years 6 months [table read 30 Dec 2026].
// Not printed: 108 bones; 22 August; the words of the radio call; a mother's curse; "he" for Mtoto; a pillow as found; "oldest in the world".
const BOY = `It was washing day, in August 1984, in a camp to the west of Lake Turkana, and Kamoya Kimeu was bored. He led a team that looked for fossils. “I gave my men the day off to wash their clothes,” he told a reporter the next year. “Since I have someone to do this for me, I went for a walk.”
He crossed the dry bed of a river. About two hundred yards from the camp, on a goat track, among broken pebbles of lava, he saw a piece of bone. The black disc below is the size of an American fifty-cent coin, and the bone was no larger. He piled up some stones to mark the place. Then he went back and showed a colleague what was in his hand. “What do you make of that?”
It was a bit of a skull. They “made a celebratory pot of tea”. Kimeu told Richard Leakey by radio-telephone that it might be Homo erectus, which is one of the early kinds of human being.
When the digging started there was nothing for an hour or so, and then there was a great deal. The roof of the mouth lay in the ground with a small acacia tree growing through it. Schoolboys came at weekends and carried earth to the sieves, for five shillings a day “and all they could eat”.
What came out was a boy of eight or nine. He was already 1.6 metres tall, which is the average for a boy of thirteen and a half today. He had been there for about a million and a half years, and nobody knows how he died.
Kimeu’s father kept goats. When Leakey’s father hired him in 1960 he was 21. “I thought we were coming to dig some graves of dead people,” he said, and to his people, the Kamba, touching the dead was a serious wrong. He went. By 1985 a newspaper in Jordan was calling him “the world’s greatest fossil finder”.
In 1994, at a place called Kanapoi, he held some teeth that were older still, about four million years old. This is what he said.`;
const CHILD = `In 2017 Emmanuel Ndiema’s team came to a small round patch of earth that was the wrong colour. It was three metres down in Panga ya Saidi, a cave fifteen kilometres from the sea. The Mijikenda, who live there, hold the cave sacred, and the people of the place had said that the team might dig.
There were bones in the patch, and they were too soft to lift. “We weren’t sure what we had found,” says Ndiema, who is at the National Museums of Kenya. “The bones were just too delicate to study in the field.”
So they lifted the ground. They covered the whole patch in plaster and took it out in one block. It went to Nairobi, and later to a laboratory at Burgos, in Spain. When two teeth came to light, they began to think that this was a person.
It was a child of two and a half or three. Nobody can tell if it was a girl or a boy. They called the child Mtoto, which is the Swahili for child.
Mtoto was buried about 78,000 years ago. When the news came out in 2021 it was the oldest burial that anybody had found in Africa.
Look at how it was done. The child lay on the right side with the knees drawn up. The bones of the back and the ribs were still in order, so the body had been covered quickly. It had probably been wrapped, in a hide or in leaves. And the head had turned, as a head does when something soft underneath it rots away. Somebody, probably, had put a pillow there.
María Martinón-Torres, who studied the bones at Burgos, wrote about it in Spanish. “It is a grave, yes,” she said, “but the child has been tucked in and laid out as if in bed, asleep.” Why would you do that, she asked, if it is no longer of any use? For that very reason. “That it is of no use is what gives it all its worth.”`;
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'TWO CHILDREN', sub: 'One was lost, and one was laid to rest' } },
    { add: { type: 'kicker', x: 10, y: 38, w: 136, h: 5, color: '#B5121B', text: 'ABOUT 1.5 MILLION YEARS AGO' } },
    { add: { type: 'headline', x: 10, y: 44, w: 136, h: 43, size: 51, leading: 1.0, text: 'He went for a walk on washing day' } },
    { add: { type: 'image', x: 10, y: 90, w: 76, h: 148, img: 'p05-lake', fit: 'cover',
      caption: 'Lake Turkana from NASA’s Terra satellite on 3 January 2025.', credit: 'NASA GIBS · PUBLIC DOMAIN' } },
    { add: { type: 'body', x: 14, y: 116, w: 18, h: 13.5, columns: 1, size: 11, leading: 1.15, justify: false, dropcap: false, indent: false, color: '#ffffff', text: 'The boy lay here' } },
    { add: { type: 'image', x: 90, y: 90, w: 56, h: 148, img: 'p05-door', fit: 'cover',
      caption: 'To scale. Heights of today: World Health Organization.', credit: 'DRAWN BY THE WORLD POST' } },
    { add: { type: 'body', x: 10, y: 242, w: 136, h: 159, columns: 2, gutter: 4, size: 11, leading: 1.38, justify: false, dropcap: true, text: BOY } },
    { add: { type: 'headline', x: 10, y: 399, w: 100, h: 39, size: 36, leading: 1.0, color: '#B5121B', text: '“Surely this\nis where we\ncome from.”' } },
    { add: { type: 'image', x: 115.4, y: 405, w: 30.6, h: 30.6, img: 'p05-disc', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'body', x: 10, y: 438.5, w: 136, h: 7, columns: 1, size: 11, leading: 1.3, justify: false, dropcap: false, text: 'Kamoya Kimeu, who died in July 2022' } },
    { add: { type: 'image', x: 150, y: 37, w: 32, h: 408, img: 'p05-years', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'kicker', x: 186, y: 38, w: 136, h: 5, color: '#B5121B', text: 'ABOUT 78,000 YEARS AGO' } },
    { add: { type: 'headline', x: 186, y: 44, w: 136, h: 43, size: 51, leading: 1.0, text: 'Somebody tucked the child in' } },
    { add: { type: 'body', x: 186, y: 90, w: 136, h: 153, columns: 2, gutter: 4, size: 11, leading: 1.38, justify: false, dropcap: true, text: CHILD } },
    { add: { type: 'image', x: 186, y: 247, w: 136, h: 198, img: 'p05-grave', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'image', x: 10, y: 449, w: 312, h: 16, img: 'p05-kanga', fit: 'cover', showCaption: false, caption: '', credit: '' } },
  ],
};
