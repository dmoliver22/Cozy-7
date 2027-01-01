import { fol, flood, head, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// W. E. Stanbridge, 1858, pp. 137 and 140 (page seen), and 1861, pp. 301-304; Hamacher and Frew 2010; Smith and Frew 2011; Damineli et al. 2019. Notes: research_notes/H, story A.
// Not to say: supernova; "the star died"; "proved"; that they told him the star was new; two old men; an extinct people; "the brightest star".
const T = [
  'The crow’s wife was “a large red star”. An old paper said so, and it said where to look for her. Readers looked, and there is no large red star there. Had somebody made a mistake?',
  'It had all begun around 1850, near Lake Tyrrell in Victoria. A sheep farmer called William Stanbridge sat one night by a small camp fire, and two Aboriginal people pointed at the sky and told him who lived there. Their clan, the Boorong, were proud of knowing more astronomy than any other. In those years they showed him a crow called War, who first brought fire down from the sky, and the crow’s wife, with her children round her. Stanbridge wrote it all down, but not the names of the two. Boorong descendants still live in the region.',
  'In 2010 two astronomers, Duane Hamacher and David Frew, worked out who she must be. They call her Eta Carinae. In the oldest records she is an ordinary star. In the 1840s she flared up, orange or red, until only one star in the whole night sky was brighter. Then dust closed round her. By 1869 no eye could find her.',
  'She is not dead. She is in the middle of this picture, which a space telescope took. And the dust is clearing. On a dark night in the southern half of the world you can see her again without a telescope, and astronomers think that the last of the veil may be gone in the 2030s.',
  'Then the crow will have his wife back.',
];
export default [
  fol('Lake Tyrrell, Victoria, about 1850'),
  pic('k10-star', 10, 18, 312, 322),
  flood(10, 340, 312, 125, INK),
  head(['This star vanished, and now she is', 'coming back. She is the crow’s wife.'], 18, 20, 296, 60, { color: CREAM, leading: 1.04 }),
  flood(165.7, 192, .5, 22, CREAM),
  set('She is here', 126, 214, 80, 12, 27, { color: CREAM, align: 'center' }),
  set(['“All the small stars around', 'her are her children.”'], 18, 288, 200, 38, 45, { color: CREAM, leading: 1.08 }),
  note('What the Boorong told William Stanbridge. The children lie farther out than this picture shows.', 18, 326, 296, 8, { size: 12, weight: 700, color: CREAM }),
  text(T, 18, 344.5, 296, 112, 3, { size: 16, leading: 1.36, color: CREAM, gutter: 7 }),
  note('NASA, ESA, N. Smith (University of California, Berkeley), and The Hubble Heritage Team (STScI/AURA). Darkened at the edges. The colours stand for different gases.', 18, 455.5, 296, 8, { size: 9.6, color: CREAM }),
];
