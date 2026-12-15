// Issue 003 · page 14 · THE TABLE: "The Parting Glass", soda bread, the month ahead and what things cost.
// Facts: research_notes/warm-hurling-song-shorts-almanac.md §B and §D4–D5.

const song = `There is a moment at the end of an Irish night, in a kitchen or a pub or a tent at a festival, when somebody starts it, unaccompanied and slower than you expect, and the room goes quiet, and by the last line everybody is singing. The Parting Glass is not a drinking song, though it mentions one. It is a leaving song: the singer is going away, perhaps for good, and is sorry for nothing much, and wishes you joy. It is sung at the end of weddings and at the end of funerals and it works at both, which is the test of a great song.
It is older than Ireland's claim on it. The earliest text that resembles it is a Scottish broadside of the 1650s, "Neighbours farewel to his friends", and a fragment of the first verse was printed in David Herd's collection of Scottish songs in 1776. Sir Walter Scott printed a scrap of it as the last words of a Border reiver hanged about 1600, which is a good story with no evidence behind it. The tune, in a minor key, is first found in a Glasgow fiddler's collection of 1782 under the name "The Peacock", and Robert Burns knew it as "Good night, and joy be wi' ye a'"; Haydn arranged it in 1805. Until Auld Lang Syne took over, it was the song Scots sang last.
Ireland took it in the nineteenth century, when the verses we sing now were printed together for the first time in a Glasgow chapbook of about 1820, then on a Cork broadside of the 1830s, and then in Dublin, where a printer in the 1840s sold it as "A New Song caled the Parting Glass", spelling and all. P. W. Joyce collected the air in the Irish countryside and printed it in 1909 as "Sweet Cootehill Town". And in 1959 the Clancy Brothers and Tommy Makem, in their Aran sweaters, recorded it in New York and sang it at Carnegie Hall, after which the world assumed it was Irish, and Ireland let it. Bob Dylan, who went to hear them in Greenwich Village, took the tune for "Restless Farewell" in 1964. It has been sung since by Sinéad O'Connor, at the end of the film Waking Ned, by a pirate in a video game, and by almost everyone who has ever left anywhere.
Two things about the words. The fourth verse that many singers add, "A man may drink and not be drunk", is on none of the old sheets and arrived later, so we have left it out; and the Dublin printer gave the chorus as "Be with you all, be with you all, good night and joy be with you all", which is how a room sings it when nobody is sure of the line. The tune has outlasted every argument about where it came from. Karine Polwart sang it for Margaret Atwood on the radio in 2020; boygenius sang it with Ye Vagabonds in 2023; somebody is singing it tonight.
The words are printed in the box below as they appear on the old broadsides, which means nobody owns them. Sing them slowly, let the last line of each verse fall, and do not be surprised if the room joins in before you have asked.`;

const bread = `Irish bread does not rise with yeast, and the reason is the weather. The wheat that would grow in a wet, mild climate was soft and low in gluten, and a yeast dough made from it would not hold its air, so for centuries the bread of the country was a flat cake of oats or wheat cooked on a griddle over the fire. Then, in the 1830s, bicarbonate of soda arrived from the chemists. The first recorded recipe for soda bread is in the Newry Telegraph of November 1836, and by 1838 a Belfast grocer was advertising "baking soda" in the News Letter. Mixed with buttermilk, whose lactic acid sets it fizzing, a spoonful of soda did in minutes what yeast would not do in hours.
That is still the whole recipe: flour, soda, salt and buttermilk, and nothing else. Four hundred and fifty grams of flour, a teaspoonful of bicarbonate, a teaspoonful of salt, and about 350 to 400 millilitres of buttermilk, mixed with a hand or a knife for as short a time as will bring it together, because the gas is already escaping and kneading knocks it out. The dough is shaped into a round, set on a floured tray, and cut across the top with a deep cross, nearly to the board. The cross is practical: it lets the heat into the middle and the loaf open as it bakes, and when it comes out it breaks into four farls, the old word for a quarter. The cross is also, the country says, to let the fairies out, or the devil, or to bless the bread, and you may believe whichever you like while you cut it. Forty minutes in a hot oven, 200 to 220 degrees, and it is done when the bottom sounds hollow when you knock it. It is best within the hour, with butter, and it is stale by the next day, which is why every house baked every morning.
Before ovens it was baked in a bastible, a three-legged iron pot with a lid, set in the embers of the hearth with more embers heaped on the lid, so that the loaf cooked from both sides. The pot hung in Irish kitchens into the 1950s and can still be bought. Mrs Beeton, in 1861, gave an English version with tartaric acid in place of buttermilk and the instruction to "work the whole quickly into a light dough", which is the only instruction that matters.
The towns went over to the baker's yeasted loaf when cheap, strong imported flour arrived, and soda bread became what people ate at home and what hotels were faintly ashamed of. Then in the 1960s brown soda bread appeared on hotel menus as the national bread, which it had been all along, and it has not come off them since. The rule is still speed: a child can make it in five minutes, and a trained baker, who cannot help kneading, often cannot.
North and south disagree about it, as about most things. In Ulster the brown loaf is "wheaten" and usually a little sweet, and the white dough is flattened, quartered and cooked on the griddle as soda farls, which go into the fry with the bacon; in the south it is "brown bread" and comes as a loaf. Fermanagh calls its potato version fadge. A loaf with raisins in it is a spotted dog. A website calling itself the Society for the Preservation of Irish Soda Bread, which appears to be one person, holds that anything with raisins, eggs or sugar in it is not soda bread at all, and the society is right.`;

const lyrics = `Of all the money that e'er I had,
I spent it in good company;
And all the harm I've ever done,
Alas, it was to none but me.
And all I've done for want of wit
To mem'ry now I can't recall;
So fill to me the parting glass,
Good night and joy be to you all.

Of all the comrades that e'er I had,
They're sorry for my going away;
And all the sweethearts that e'er I had,
They'd wish me one more day to stay.
But since it falls unto my lot
That I should rise and you should not,
I gently rise and softly call,
Good night and joy be to you all.

A man may drink and not be drunk,
A man may fight and not be slain,
A man may court a pretty girl
And perhaps be welcomed back again;
But since it has so ought to be,
By a time to rise and a time to fall,
Come fill to me the parting glass,
Good night and joy be with you all.

Traditional; the three verses most often sung, as printed together in a Glasgow chapbook of about 1820 and on Cork and Dublin broadsides of the 1830s and 1840s.`;

const almanac = `St Patrick's Day falls on Wednesday 17 March. It has been a public holiday since an Act of 1903, pushed through Parliament by a Limerick member, James O'Mara; Waterford held Ireland's first parade that year, two days early, on the Sunday. For thirty-four years, from 1927 to 1961, the pubs were shut by law on the day. Dublin's St Patrick's Festival, founded in 1995 and first held in 1996, now runs for several days around the 17th; every town has a parade, and the smallest are the best.
The spring equinox is on Saturday 20 March, at 20:24 Universal Time. The clocks go forward an hour at 1 a.m. on Sunday 28 March, which in 2027 is also Easter Sunday. Mothering Sunday, Ireland's Mother's Day, is three weeks earlier, on 7 March. Easter Monday, 29 March, is a public holiday north and south of the border; Good Friday, 26 March, is one only in Northern Ireland, and pubs in the Republic have been allowed to open on it only since 2018.
The sun rises in Dublin at 7.13 on 1 March and sets at 6.02; on 31 March, in summer time, it rises at 7.01 and sets at 7.57. The day lengthens by more than two hours in the month. The moon is new on 8 March and full on 22 March.
March at Dublin Airport, by the thirty-year averages of 1991 to 2020: 6.6 degrees, with 51 millimetres of rain on about sixteen days, three and three-quarter hours of sun a day, and five or six nights of air frost.
In season: purple-sprouting broccoli, leeks, kale, the last of the parsnips and swedes, forced rhubarb, wild garlic in the woods, mussels and oysters, Dublin Bay prawns, and the first spring lamb for Easter.`;

const prices = `All figures as published in late 2026; they will have moved by the time you read this, which is why they are dated.
A pint of stout in a pub, €6.33 (lager €6.75); a litre of petrol, €1.96 (diesel €2.16); two litres of milk, €2.37: the Central Statistics Office's national average prices for November 2026, published 10 December 2026.
A 90-minute adult fare on Dublin's buses, trams and trains with a Leap card, €2.00, capped at €6 a day.
The minimum wage, €14.15 an hour, from 1 January 2026. The full contributory state pension, €299.30 a week, €309.30 at eighty. A television licence, €160 a year, unchanged since 2008.
The median price of a house sold in the twelve months to September 2026, €400,000 across the state: €680,000 in Dún Laoghaire-Rathdown, the dearest county, and €200,000 in Longford, the cheapest (CSO, 18 November 2026).
Consumer prices rose 4.2 per cent in the year to November 2026.
Measured in work at that minimum wage, before tax: a pint is 27 minutes, two litres of milk ten, a bus fare eight and a half, and the median house about 28,300 hours, which is nearly fourteen years of 39-hour weeks without a holiday.
And some prices from the stories in this issue: a walk across the Ha'penny Bridge, a halfpenny (page 3); a whole skeleton of the giant deer, £38 in 1847 (page 5); the Skellig lighthouses, £41,651 in 1826 (page 11); the Ardagh hoard, £50 to a bishop (page 12); and the Crown Jewels, a reward of £1,000 in 1907, never claimed (page 2).`;

export default {
  template: 'shorts',
  section: 'THE TABLE',
  dateline: [
    { place: 'EVERY KITCHEN, AT THE END OF THE NIGHT', date: '1650s · 1820 · 1959' },
    { place: 'NEWRY', date: 'NOVEMBER 1836 · EVERY MORNING' }
  ],
  headline: [
    'Good night and joy be with you all: the song for the end of the night',
    'The loaf with a cross cut in it, and why it never saw yeast'
  ],
  body: [song, bread],
  _layout: [
    { remove: { type: 'body', nth: 7 } }, { remove: { type: 'headline', nth: 7 } }, { remove: { type: 'dateline', nth: 7 } },
    { remove: { type: 'body', nth: 6 } }, { remove: { type: 'headline', nth: 6 } }, { remove: { type: 'dateline', nth: 6 } },
    { remove: { type: 'body', nth: 5 } }, { remove: { type: 'headline', nth: 5 } }, { remove: { type: 'dateline', nth: 5 } },
    { remove: { type: 'body', nth: 4 } }, { remove: { type: 'headline', nth: 4 } }, { remove: { type: 'dateline', nth: 4 } },
    { remove: { type: 'body', nth: 3 } }, { remove: { type: 'headline', nth: 3 } }, { remove: { type: 'dateline', nth: 3 } },
    { remove: { type: 'body', nth: 2 } }, { remove: { type: 'headline', nth: 2 } }, { remove: { type: 'dateline', nth: 2 } },
    { find: { type: 'body', nth: 0 }, set: { h: 177 } },
    { find: { type: 'body', nth: 1 }, set: { h: 177 } },
    { add: { type: 'box', x: 10, y: 243, w: 154, h: 100, fill: '#ffffff', border: 0.3, borderColor: 'ink', pattern: 'rules' } },
    { add: { type: 'kicker', x: 14, y: 247, w: 146, h: 7, text: 'THE WORDS · THE PARTING GLASS', color: 'ink' } },
    { add: { type: 'body', x: 14, y: 255.5, w: 146, h: 84, columns: 2, size: 8.8, leading: 1.36, gap: 0.2, dropcap: false, indent: false, justify: false, text: lyrics } },
    { add: { type: 'image', x: 168, y: 243, w: 154, h: 100, img: 'p14-loaf', treatment: 'none', fit: 'contain',
      caption: 'A soda loaf cut into its four farls, and the bastible it was baked in: a lidded iron pot set in the embers of the hearth, with more embers on the lid. Drawn for this issue.',
      credit: 'DRAWING: THE WORLD POST' } },
    { add: { type: 'box', x: 10, y: 349, w: 154, h: 106, fill: '#efe8d8', border: 0 } },
    { add: { type: 'kicker', x: 14, y: 353, w: 146, h: 7, text: 'THE MONTH AHEAD · IRELAND IN MARCH 2027', color: 'ink' } },
    { add: { type: 'body', x: 14, y: 361.5, w: 146, h: 91, columns: 2, size: 8.6, leading: 1.38, gap: 0.2, dropcap: false, indent: false, justify: false, text: almanac } },
    { add: { type: 'box', x: 168, y: 349, w: 154, h: 106, fill: '#ffffff', border: 0.3, borderColor: 'ink', pattern: 'rules' } },
    { add: { type: 'kicker', x: 172, y: 353, w: 146, h: 7, text: 'WHAT THINGS COST', color: 'ink' } },
    { add: { type: 'body', x: 172, y: 361.5, w: 146, h: 91, columns: 2, size: 8.6, leading: 1.38, gap: 0.2, dropcap: false, indent: false, justify: false, text: prices } }
  ]
};
