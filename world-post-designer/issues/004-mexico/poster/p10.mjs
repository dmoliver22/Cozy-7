import { fol, head, set, text, note, pic, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
// Source: Andrew Grant Wood's booklet on Maria Luisa Marin and the tenants (in Spanish, archive copy read: dl-B/marin.txt), pp. 4-24, from El Dictamen of 28 February, 7-9 March, 18 September, 6-7 October 1922 and 12 May 1923; Garcia Mundo in the same; Valencia (INAH), p. 18 ("huelga de colchones"). Notes: research_notes/new-look/B, story 1.
// Not to say: they burned the furniture; they won; eleven months; exact words of Marin (the booklet's Spanish is a translation back); that the prison is the same building as in any other story. The dead are disputed.
export default [
  fol('On every door'),
  pic('m10-door', 10, 18, 312, 447),
  head(['Estoy en huelga', 'y no pago renta'], 46, 45, 240, 92, { color: INK, leading: .98 }),
  set(['“I am on strike and I pay no rent.”'], 46, 149, 240, 14, 35, { color: RED, align: 'center' }),
  set(['They dragged their beds', 'into the street. Then half', 'the city stopped paying rent.'], 22, 191, 240, 78, 58.5, { color: WHITE, leading: 1.12 }),
  pic('m10-whistle', 249, 175, 70, 90),
  text(['A room in the port of Veracruz had cost ten pesos a month. By 1922 it cost thirty or more, and often there was no water in the yard. On 27 February some eighty women were walking home from a speech about it when they met the man who collected the rent. They threw stones at him.',
    'A week later, at night, women who worked in the brothels carried what they had to rent out of their rooms, mattresses, chairs, all of it, and into the street. They meant to make a great bonfire. The police stopped them. But next morning it was in the paper, and yard after yard came out on strike. One yard was called Forget Me Not. Cards like this one went up on the doors.',
    'By the end of May about thirty thousand people were paying nothing: more than half the city.',
    'María Luisa Marín was in her twenties, with long black plaits. She and her friends carried police whistles. When somebody was to be put out of a room they blew, and the neighbours came running.',
    'In July soldiers fired on the tenants. Seventy died, said the police chief; more than a hundred and fifty, said the tenants. An officer was stabbed to death. Marín went to prison with fifty women and ninety men. In September the director lent them his gramophone. They hung the walls with red flags, and danced. A few days later she had the women who made the prison’s tortillas out on strike.',
    'They were let go in May 1923. The women came out in cream dresses, and straw hats with red ribbons, and there were firecrackers.',
    'In the end the tenants had to sign new contracts. By then the police had come for Marín again. In January 1926 they gave her a choice, prison or exile. She would leave on Monday, she said. She needed the time to sell some of her things.'], 22, 270, 288, 191, 3, { size: 17.9, leading: 1.35, color: WHITE, gutter: 9 }),
];
