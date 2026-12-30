// Issue 009 · page 6 · THE CLOTH THAT TALKS · custom: a washing line. Nine drawn kangas, each with a saying recorded on a real one, hang across two thirds of the
// page; the story runs below in three columns, with an empty cloth for the reader. (Made after the first review; the old page 6 is in git, commit d0a7f9b.)
// Sources (research_notes/K-kanga-page.md), both read whole:
// - Rose Marie Beck, "Ambiguous signs", Swahili Forum 8 (2001), pp. 157-169: Ms Hafswa and Ms Yasmin, p. 158 (told in June 1996, "about fifteen years ago"; the
//   names are Beck's); women know "up to several hundreds of names", p. 163; "never ever" said aloud, and inside out, pp. 164-165.
// - Saida Yahya-Othman, "If the cap fits", Swahili Forum 4 (1997), pp. 135-149: the other sayings, pp. 139 and 143-145 (page images seen); Hawa, pp. 143-144;
//   the wedding, which she attended, p. 145; "the message gets home…", pp. 145-146. All in Zanzibar town.
// The patterns are drawings of ours. Not printed: that the Zanzibar sayings were worn in Kenya; the date or the inventor of the first printed saying (Beck and the
// University of Illinois disagree; page 15 says "people say").
const STORY = `In about 1981 a neighbour gave a woman in Mombasa a new kanga, the printed cotton cloth that women wear all along this coast. She unfolded it. Low down in the middle, where a kanga usually has a line of writing, it said: Who wants all, usually loses all.
Her marriage to a distinguished man was coming to an end, and she knew what she was being told. It was her own fault, everybody was talking about it, and the neighbour was delighted. She went round to ask why she had been given this cloth and not some other.
The neighbour said that she had no idea what it said. She couldn’t read.
There is no answer to that. Women who can’t read know the sayings as well as anybody, hundreds of them, by heart, and both women knew it. But nobody can prove what a present means. She had to go home again, fuming.
Fifteen years later she told the story to Rose Marie Beck, who was studying the cloths, and who changed the names. The one who got the present is Ms Hafswa. The one who gave it is Ms Yasmin.
This is what a kanga can do. There are things that a respectable woman may not say out loud: that she is jealous, that she has been cheated, that she knows. The cloth says it, and all she did was put it on. If anyone asks, she bought it for the colours.
Some enjoy it more than others. In Zanzibar, farther down the coast, the linguist Saida Yahya-Othman met a woman whom she calls Hawa. Hawa was a second wife, and her husband still had his first. She sent for her kangas to Kenya and the Emirates, for the words, and wore them as “missiles”. His love is my medicine. It’s not witchcraft, I’m just lucky.
The first wife was fifteen years older, quiet and religious. She hardly ever went to parties, and so she hardly ever saw one. That didn’t matter, said Hawa. Her friends were always there, and the news would get home. The cloths were meant for her husband too, in case he had thoughts of a third.
At one wedding in Zanzibar the bride’s whole party came in the same kanga: You’ve already started gossiping so early in the morning. The bridegroom’s family had been against the match. They arrived later, dancing, and all in another: What you don’t know will nag at you. Everybody kept their distance, and everybody could say that it was meant for nobody. The wedding went well.
And if a woman wants it to be quite clear that she is saying nothing at all? She wears her kanga inside out. People notice that at once.`;
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE CLOTH THAT TALKS', sub: 'What a kanga says, so that nobody has to' } },
    { add: { type: 'headline', x: 10, y: 34.5, w: 312, h: 42, size: 96, leading: 1, align: 'center', text: 'Don’t say it. Wear it.' } },
    { add: { type: 'image', x: 10, y: 77, w: 312, h: 224.5, img: 'p06-line', fit: 'cover',
      caption: 'Every line here was printed on a real cloth, the big one in Mombasa and the rest in Zanzibar. The patterns are ours. Ms Yasmin, Ms Hafswa, Hawa and Salama are not their real names.', credit: 'DRAWN BY THE WORLD POST' } },
    { add: { type: 'body', x: 10, y: 305, w: 206.67, h: 141, columns: 3, gutter: 5, size: 10.9, leading: 1.37, justify: false, dropcap: true, text: STORY } },
    { add: { type: 'headline', x: 220.67, y: 306, w: 101.33, h: 42, size: 31, leading: 1.05, color: '#B5121B', text: '“The message gets home without physical entanglement.”' } },
    { add: { type: 'body', x: 220.67, y: 343, w: 101.33, h: 10, columns: 1, size: 10.9, leading: 1.3, justify: false, dropcap: false, color: '#6b665c', text: 'A woman in Zanzibar, on the use of cloth in a quarrel' } },
    { add: { type: 'image', x: 220.67, y: 357, w: 101.33, h: 70, img: 'p06-blank', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'body', x: 220.67, y: 429, w: 101.33, h: 16, columns: 1, size: 10.9, leading: 1.37, justify: false, dropcap: false, text: 'This one is yours. Write in it what you have been wanting to say, and leave the paper open where somebody will see it.' } },
    { add: { type: 'image', x: 10, y: 449, w: 312, h: 16, img: 'p06-kanga', fit: 'cover', showCaption: false, caption: '', credit: '' } },
  ],
};
