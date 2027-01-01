import { fol, flood, head, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// W. E. Stanbridge, 1858, pp. 137 and 140 (page seen), and 1861, pp. 301-304; Hamacher and Frew 2010; Smith and Frew 2011; Damineli et al. 2019. Notes: research_notes/H, story A.
// Not to say: supernova; "the star died"; "proved"; that they told him the star was new; two old men; an extinct people; "the brightest star".
const T = [
  'One night around 1850, near Lake Tyrrell in Victoria, a sheep farmer called William Stanbridge sat by a small camp fire. Two Aboriginal people pointed at the sky and told him who lived there. Their clan, the Boorong, were proud of knowing more astronomy than any other. He never forgot “the astonishment that I felt”.',
  'In those years they showed him a star called War, the crow, who first brought fire down from the sky. In the same part of the sky was the crow’s wife, “a large red star”, with her children round her. Stanbridge wrote it all down, but not the names of the two people. Boorong descendants still live in the region.',
  'Later readers looked for the crow’s wife, and there is no large red star there. Had somebody made a mistake?',
  'In 2010 two astronomers, Duane Hamacher and David Frew, worked out who she must be. They call her Eta Carinae. As far back as the records go she was an ordinary star. In the 1840s she flared up, until only one star in the whole night sky was brighter. Then dust closed round her. By 1869 no eye could find her.',
  'She is not dead. She is the white light in the middle of this picture, which a space telescope took. And the dust is clearing. On a dark night in the south you can see her again without a telescope, and astronomers think that the last of the veil may be gone in the 2030s.',
  'Then the crow will have his wife back.',
];
export default [
  fol('Lake Tyrrell, Victoria, about 1850'),
  pic('k10-star', 10, 18, 312, 322),
  flood(10, 340, 312, 125, INK),
  head(['The red star in an Aboriginal story', 'had vanished. Now it is coming back.'], 18, 20, 296, 60, { color: CREAM, leading: 1.04 }),
  set(['“All the small stars around', 'her are her children.”'], 18, 297, 200, 38, 45, { color: CREAM, leading: 1.08 }),
  text(T, 18, 346, 296, 112, 3, { size: 16, leading: 1.36, color: CREAM, gutter: 7 }),
  note('NASA, ESA, N. Smith (University of California, Berkeley), and The Hubble Heritage Team (STScI/AURA). Darkened at the edges. The colours stand for different gases.', 18, 457.5, 296, 6, { size: 9.6, color: CREAM }),
];
