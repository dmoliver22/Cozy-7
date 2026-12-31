import { fol, flood, head, set, text, note, pic, rule, RED, INK, CREAM } from '../../../scripts/poster-kit.mjs';
// The dance: Sir Henry Piers, A Chorographical Description of the County of West-Meath, written 1682, as reprinted in Brand, Popular Antiquities, 1841 (country wakes). Not to say: what kind of cake it was; "danced for a barmbrack"; where "take the cake" comes from; still done today.
// The recipe: after May Byron, Pot-Luck, 1915, nos. 743 and 744, p. 294; quantities, milk, times and heat ours, NOT BAKED YET (say so in the record). "Speckled cake", specially baked for Hallow-eve: P. W. Joyce, English as We Speak It in Ireland, 1910; the cold stone: the same.
// Dates: checks/before-press.md. Dog show: only as "the story goes" (Irish Times). Loughcrew: chamber closed since 2018 (meath.ie, newgrange.com).
const T = { size: 16.4, leading: 1.33, gap: 0 };
export default [
  fol('Our cake is printed at its real size.'),
  pic('n14-cake', 10, 72, 312, 322),
  head(['Put a cake on top of a ten-foot pole,', 'and a whole village will dance for it.'], 10, 19, 312, 52, { leading: 1.04 }),
  text(['Easter in County Westmeath, in the middle of Ireland, about 1680. The woman who keeps the alehouse has paid for a cake. It stands on a round board on top of a pole ten feet high, which is three metres. There is a garland of meadow flowers round it. Everybody can see it and nobody can reach it.',
    'The piper starts. The couples go round the pole in one large ring, a man and a woman, a man and a woman. Nobody judges their steps. They dance “as long as they are able to hold out”. The last ones still dancing win the cake.',
    '“And then,” wrote Sir Henry Piers, a landlord in the county, “the Alewife’s trade goes on.” She had paid for one cake. Now she had a whole parish with a thirst.'], 10, 205, 138, 130, 1, { ...T, size: 17 }),
  text(['Nobody wrote down what kind of cake it was. This is the one we would dance for: speckled cake, which in Ireland belongs to Hallowe’en.',
    'Warm 150 g of currants in two tablespoons of whiskey. Rub 50 g of butter into 500 g of strong white flour. Stir in 7 g of dried yeast, 8 g of salt, 75 g of brown sugar and a teaspoon of caraway seeds. Add an egg and about 250 ml of warm milk. Knead for ten minutes, then work in the currants.',
    'Let it rise until it has doubled, about two hours. Put it into a buttered round tin 20 cm across and at least 7 cm deep, and let it rise to the rim. Bake it for 45 to 50 minutes at 180°C, or 160°C with a fan. It is done when it sounds hollow underneath. Eat it with butter.'], 184, 205, 138, 130, 1, T),
  rule(10, 398, 312, { thickness: .8 }),
  note('MARCH 2027', 10, 401, 60, 6, { color: RED, size: 10 }),
  set(['“The cold stone leaves the', 'water on St Patrick’s Day.”'], 10, 407, 108, 26, 24.5, { leading: 1.08 }),
  text(['An old Irish saying, printed in 1910. By the middle of March the worst of the cold is over.'], 10, 435, 100, 26, 1, { size: 13, leading: 1.31, gap: 0 }),
  text(['Sunday 7. Mother’s Day in Ireland, three weeks before Easter.',
    'Wednesday 17. St Patrick’s Day. The pubs were once shut for it by law. The story goes that the only bar open in Dublin was at the dog show, and that the city discovered a great love of dogs.',
    'Saturday 20. The equinox. At Loughcrew in County Meath the rising sun shines into a tomb about five thousand years old, and lights a carved stone at the back. The chamber has been shut for years, but the hill is open.',
    'Sunday 28. Easter Sunday. The clocks go forward the same morning, so there is an hour less to sleep before the dancing.'], 124, 402, 198, 62, 2, { size: 13, leading: 1.31, gap: .35, indent: false }),
];
