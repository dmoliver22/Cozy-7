// Issue 009 · page 7 · A BOWL FROM TSAVO · custom: the bowl story over a panorama of the railway's workmen, the words of the bowl in a spiral;
// beneath the picture, the lion lights of Richard Turere, with a drawn circuit.
// Sources (V4, sections 2 and 3):
// - J. H. Patterson, The Man-Eaters of Tsavo (London, 1907), pp. 46-60 (the quarry, 6 September 1898; "be hung and shot for me"; piecework, fines; the
//   second plot; chain-gangs), 73-103 (9 December; the second lion on 28 or 29 December: V4, G fact 6), 103-104 (the inscription, "my most highly prized"),
//   332-338 (the poem, 29 January 1899; "not taking a pice"; "moon and sun") [page images of 33, 47, 103, 104, 337, 338; the rest in the text].
//   Twenty-eight Indian workers and uncounted Africans: Patterson p. 107 or so [text]. The men who stopped a train: ch. VII [text].
// - Turere: TED talk, February 2013 [transcript read]; Lesilau and others, PLOS ONE 13(1), 31 January 2018 [read]: eleven years old; 43 pens; 184 and 7;
//   scarecrows and fire no protection; daytime raids. Portrait: WIPO Magazine, 2023, CC BY 4.0.
// Not printed: that all the men plotted, or that the givers were the plotters; where the bowl was made; that the railhead photograph is Tsavo;
// Patterson's names for the men; "no attacks since"; "first in the world".
const BOWL = `On the morning of 6 September 1898 J. H. Patterson was walking to a quarry when his head mason crept out of the bushes and told him to go back. The mason’s name was Heera Singh. He said that it was not safe.
Patterson was an engineer, and he was building a railway bridge over the river Tsavo. His men had been brought from India, many of them from the Punjab, to lay a line from the sea to Lake Victoria. He had put the masons on piecework and fined them heavily. The night before, some of them had met in secret. He was to be murdered at the quarry and thrown into the bush, and everybody would say that a lion had eaten him. Each man put his finger-mark on a strip of paper.
Nobody would have doubted it. Two lions were coming into the camp at night, through the thorn fences and past the fires, and carrying men off.
Patterson went on to the quarry. More than a hundred men closed in on him with crowbars and hammers. One took him by the wrists and shouted that he was going to “be hung and shot for me”. Patterson jumped on a rock and made a speech in Hindustani. Then he asked everyone who would go back to work to put up a hand, and every hand went up. There was a second plot that night. The police came, and the leaders went to prison.
The lions stayed. By December hundreds of men had lain down on the rails to stop a train, climbed on to it and gone. The lions had eaten at least twenty-eight of the workmen from India, and Africans whom nobody had counted. Patterson sat up for them night after night, and before the month was out he had shot them both.
The men collected hundreds of rupees and brought them to him. He would not take a pice, says a poem that one of them wrote, a foreman mason called Roshan. So they talked it over, and sent the money to England for a present that he could not refuse. It must be the colour, says the poem, of “moon and sun”.
Less than five months after the morning at the quarry they gave him a silver bowl. He won other trophies in his life. That one, he wrote, was “my most highly prized and hardest won”.`;
const LIGHTS = `Richard Turere had the same trouble, more than a hundred years later. He was eleven. He looked after his father’s cows, and home was beside Nairobi National Park, where the lions live.
He tried fire. It only helped the lions to see the cows. He tried a scarecrow. By the second night they had understood that “this thing is not moving here, it’s always here”. Then he walked round the cowshed one night with a torch, and no lions came. They were afraid, he worked out, of a light that moved.
He knew some electronics, because he had taken his mother’s new radio to pieces (“that day she almost killed me”). He found an old car battery, some torch bulbs, and the box that makes a motorcycle’s indicators blink. He wired them round the pen. Now the lions saw somebody walking about all night with a torch. “But I was sleeping in my bed.”
Other families asked for the lights. A study published in 2018 looked at forty-three pens near the park. Before the lights, lions had attacked them 184 times. Afterwards, seven. The lions did not give up. They went to pens with no lights, and they began to come by day.
In 2013 he told all this to an audience in California, and was asked what he would invent next. An electric fence, he said. “I know electric fences are already invented, but I want to make mine.” He had tried once already. “I stopped because it gave me a shock.”`;
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'A BOWL FROM TSAVO', sub: 'the railway camp, 1898 and 1899' } },
    { add: { type: 'headline', x: 10, y: 36.5, w: 206.67, h: 45, size: 55, leading: 1, text: 'They planned to kill him.\nThen they gave him a bowl' } },
    { add: { type: 'body', x: 10, y: 85, w: 206.67, h: 126, columns: 4, gutter: 4, size: 10.5, leading: 1.38, justify: false, dropcap: true, text: BOWL } },
    { add: { type: 'image', x: 220.67, y: 37, w: 101.33, h: 101.33, img: 'p07-bowl', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'body', x: 220.67, y: 139.5, w: 101.33, h: 9, columns: 1, size: 8.4, leading: 1.3, justify: false, dropcap: false, color: '#6b665c', text: 'What the bowl says, read from the rim inwards. Turn the page as you go. The words are the men’s. The shape is ours: we have not seen the bowl.' } },
    { add: { type: 'image', x: 220.67, y: 150, w: 101.33, h: 60, img: 'p07-stone', fit: 'cover',
      caption: 'The instant before the splash. Heera Singh, the mason who gave the warning, on a block of stone that is about to fall into the river. About 1898.', credit: 'J. H. PATTERSON, 1907' } },
    { add: { type: 'image', x: 10, y: 214, w: 312, h: 128, img: 'p07-camp', fit: 'cover',
      caption: '“Railhead Camp, with its two or three thousand workmen.” That is all that Patterson’s book says about this picture. It names none of the men.', credit: 'THE MAN-EATERS OF TSAVO, LONDON, 1907 · PUBLIC DOMAIN' } },
    { add: { type: 'kicker', x: 10, y: 347, w: 206.67, h: 5, color: '#B5121B', text: 'THE SAME TROUBLE, ABOUT 2011' } },
    { add: { type: 'headline', x: 10, y: 353, w: 206.67, h: 13, size: 28, leading: 1, text: 'The boy who kept lions off in his sleep' } },
    { add: { type: 'image', x: 10, y: 369, w: 48.67, h: 76, img: 'p07-turere', fit: 'cover', caption: 'Richard Turere, grown up.', credit: 'LION LIGHTS · CC BY 4.0' } },
    { add: { type: 'body', x: 62.67, y: 369, w: 154, h: 77, columns: 3, gutter: 4, size: 9.4, leading: 1.35, justify: false, dropcap: false, text: LIGHTS } },
    { add: { type: 'image', x: 220.67, y: 347, w: 101.33, h: 74, img: 'p07-lights', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'headline', x: 220.67, y: 424, w: 101.33, h: 21, size: 19, leading: 1.08, color: '#B5121B', text: '“I know electric fences are already invented, but I want to make mine.”' } },
    { add: { type: 'image', x: 10, y: 449, w: 312, h: 16, img: 'p07-kanga', fit: 'cover', showCaption: false, caption: '', credit: '' } },
  ],
};
