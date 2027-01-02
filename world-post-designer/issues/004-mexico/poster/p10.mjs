import { fol, flood, head, set, text, note, pic, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
// Source: Andrew Grant Wood's booklet on Maria Luisa Marin and the tenants (in Spanish, archive copy read: dl-B/marin.txt), pp. 4-24, from El Dictamen of 28 February, 7-9 March, 18 September, 6-7 October 1922 and 12 May 1923; Garcia Mundo in the same; Valencia (INAH), p. 18 ("huelga de colchones"). Notes: research_notes/new-look/B, story 1.
// Not to say: they burned the furniture; they won; eleven months; exact words of Marin (the booklet's Spanish is a translation back); that the prison is the same building as in any other story. The dead are disputed.
export default [
  fol('On the strikers’ doors'),
  flood(10, 18, 312, 447, RED),
  set(['Thirty thousand', 'people stopped paying', 'rent, and it began', 'with a mattress.'], 20, 22, 300, 120, 81, { color: WHITE, leading: 1.03 }),
  pic('m10-heap', 17, 138, 296, 156),
  // the card
  flood(217, 153, 96, 56, INK), flood(215, 151, 96, 56, CREAM, { stroke: INK, strokeWidth: 1.2 }), flood(217.6, 153.6, 90.8, 50.8, 'none', { stroke: INK, strokeWidth: .4 }),
  set(['Estoy en huelga', 'y no pago renta'], 215, 157, 96, 32, 36, { color: INK, align: 'center', leading: 1.0 }),
  set(['“I am on strike and I pay no rent.”'], 215, 192, 96, 9, 16.4, { color: RED, align: 'center' }),
  pic('m10-match', 176, 285, 70, 9),
  text(['On the night of 6 March 1922, in the port of Veracruz, women carried their beds into the street. Mattresses, chairs, everything. They worked as prostitutes in a tenement yard called San Salvador, and rented their rooms, and the furniture too. They meant to make a great bonfire of it. The police stopped them. They could not stop the news.',
    'Next morning it was in the paper. A room that had cost ten pesos a month in 1910 now cost thirty or more, and often there was no water. Yard after yard came out on strike. One was called Forget Me Not. Cards like this one went up on the doors.',
    'María Luisa Marín led the women. She was in her twenties, with long black plaits, and she and her friends carried police whistles. If anybody was to be put out of a room, an alarm called the other tenants. By the end of May thirty thousand people, more than half the city, were paying nothing.',
    'One evening in July soldiers fired on the tenants, and an officer was stabbed to death. Before dawn both sides were shooting. Seventy died, said the police chief; more than a hundred and fifty, said the tenants.',
    'Marín went to prison with fifty women and ninety men. They hung the walls with red flags, and danced to a gramophone that the director had lent them. A few days later she had the women who made the prison’s tortillas out on strike.',
    'They were let go in May 1923. The women came out in cream dresses, and straw hats with red ribbons, and there were firecrackers. The tenants had to sign new contracts all the same.',
    'In January 1926 the city gave Marín a choice: prison, or Mexico City. She would leave on Monday, she said. She needed the time to sell some of her things.'], 20, 302, 292, 160, 3, { size: 17.4, leading: 1.34, color: WHITE, gutter: 8 }),
];
