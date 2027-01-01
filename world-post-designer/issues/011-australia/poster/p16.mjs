import { fol, flood, head, set, text, note, pic, rule, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// James Bruce, Travels to Discover the Source of the Nile, 1790, vol. II, pp. 597-607 (p. 606 in the picture). Notes: research_notes/N. Issue 012 must carry all four.
// The empress Mentewab told it to Bruce "often"; the royal chronicle tells her marriage and crowning otherwise, and Bruce's editor Murray doubted it in 1805. So: "this is how she told it", and never as a proved fact. Do not print the answer, or crop the picture lower.
// Promises: 1 Flad, 60 Jahre, pp. 164-202; Blanc 1868; Rassam 1869. 2 Workneh Eshete: Clark 1904, pp. 78-79; Garretson 2012. 3 St Yared: Budge 1928, pp. 875-877 ("the Church tells").
// Answers: Vaux 1812 (OLIVER IS IN TOWN: moonlight, "unfavourable to depredation"). Gaelic: Report of the Highland Society, 1805, p. 276; English, Blackie 1876, p. 221; Kisch 1937, p. 398.
const p = { size: 24, leading: 1.08 };
export default [
  fol('Next month: Ethiopia'),
  flood(10, 18, 312, 292, INK),
  head(['The king feared one name.', 'His wife went very quiet.'], 18, 20, 296, 62, { color: CREAM, leading: 1.02 }),
  pic('k16-torn', 25, 85, 282, 151.84),
  flood(207, 217.2, 66.4, .7, RED), flood(68.6, 226.8, 82, .7, RED),
  note(['Iteghé:', 'the queen'], 277, 209, 26, 13, { size: 12, weight: 700, color: RED }),
  text('This is how an empress of Ethiopia told the story to James Bruce, a Scottish traveller, and it was about herself. Her husband had heard a prophecy. When he was gone, somebody called Walatta Giyorgis (Welleta Georgis, in this old book) would rule his country. So he had people hunted for that name. One day, pretending to be ill, he wondered aloud why the right one had never been found. She asked him to tell her all of it again.', 18, 243, 190, 66, 1, { size: 17, color: CREAM, leading: 1.36, gap: 0, indent: false, hyphens: false }),
  set(['We tore the', 'page here.', 'The rest comes', 'next month.'], 216, 243, 98, 72, 38, { color: CREAM, leading: 1.08 }),
  set(['The emperor sent him to', 'London with a letter, and', 'kept his wife and children.'], 10, 315, 93, 32, p.size, { leading: p.leading }),
  set(['British soldiers took him', 'away as a small child.', 'He came home a surgeon.'], 105, 315, 98, 32, p.size, { color: RED, leading: p.leading }),
  set(['With a spear in his foot,', 'the singer finished his song.', 'So the Church says.'], 208, 315, 112, 32, p.size, { leading: p.leading }),
  rule(10, 352, 312, { thickness: .5 }),
  head('Ethiopia', 10, 354, 86, 32, {}),
  set('Issue 12. December 2027.', 10, 388, 86, 10, 22, { color: RED }),
  text(['Sixteen big pages of true stories, with a map to pin up. Japan, Egypt, Ireland, Mexico, Iceland, Italy, Peru, India, Kenya and China are out.', 'Every issue is made to be kept. Ask for the next one where you found this one.'], 10, 400, 86, 64, 1, { size: 14, leading: 1.31 }),
  set('The answers to page 15', 105, 356, 94, 12, 25),
  text(['The thief’s letter: Oliver 1, the Moon. Snow 2, clean linen. Jacob 3. Dancers 4. Shiner 5. Steamer 6. Sawney 7. Ruffles 9. Slop 12, tea. Barnacles 13. Thimble 14. Onion 15, a seal. The hat, the candle and the loaf are not in it. Tom should stay at home because the Moon is out, and everybody can see him.',
    'The Gaelic: “He remembers that his father had a book which was called the Red Book …” It held the history of the clans, and poems. By Kisch’s account his test came from this passage. The man who spoke these words, in 1800, signed them with a mark.'], 105, 369, 94, 96, 1, { size: 12.6, leading: 1.31 }),
  set('How we know', 208, 356, 114, 12, 25),
  text(['Our stories come from the record. We print legend as legend. Translations are ours, or from these books.',
    'Pages 1 and 2: T. Murray and H. Howes, 2019; Australian War Memorial. 3: Perth Gazette, 1867; Table Talk, 1888; Sydney Gazette, 1803; C. Pybus, 2008; State Library of Queensland; Hansard; Suffrage Annual, 1913. 4: Gentleman’s Magazine, 1786; Historical Records of New South Wales. 5: Jan Steijns and Adriaen van der Graeff, 1727 and 1728; Western Australian Museum. 6 and 7: Wide World Magazine, 1907; The West Australian. 8 and 9: the books of Moore, Spencer, Roth, Smyth, Smith and Meyer; State Library of Queensland; Australian National Maritime Museum; M. Gantevoort and others, 2016; P. Nunn and N. Reid, 2016. 10: W. E. Stanbridge; D. Hamacher and D. Frew, 2010. 11: State Library of Queensland; Queensland Museum. 12: James Dawson, 1881. 13: R. Ganter, 2018; Macassan History and Heritage, 2013; P. Spillett, 1989. 14: L. A. Meredith, 1852; the sky is our own calculation. 15: the Acts of 1901 and 1905; Highland Society of Scotland, 1805; E. E. Kisch, 1937; J. H. Vaux, 1812. 16: James Bruce, 1790.'], 208, 369, 114, 96, 1, { size: 11, leading: 1.29 }),
];
