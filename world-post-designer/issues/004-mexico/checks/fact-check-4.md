# Issue 004 · Mexico: fact check 4, the lines changed since check 3

31 December 2026. Only the lines in the word diff after fact check 3 (saved at 12:36) were checked, against the pages as they stand now. Two small later changes were found and checked too: page 8, "This shape is a hill", and page 15, "the night sky". While I was checking, three headlines were changed again (pages 2, 3 and 13, seen at 12:41); those new headlines are checked here too. Only files on disk were used; nothing was looked up on the web. I changed no page.

**Counts, by changed statement: WRONG 1 (small) · STRETCHED 3 (S1 matters most) · UNCLEAR 6 (all light) · fine 39.**

| Page | WRONG | STRETCHED | UNCLEAR |
|---|---|---|---|
| 2 | | 1 | |
| 3 | | 1 | |
| 5 | | | 1 |
| 9 | | | 1 |
| 10 | | | 1 |
| 12 | | 1 | 2 |
| 16 | 1 | | 1 |
| 1, 4, 6, 7, 8, 13, 14, 15 | | | |

**State at 12:42.** W1, S2, S3 and U1 to U6 had already been put into the page files, in the words given here or nearly so; read again there, they agree with the sources. S1, the headline of page 2, was still open.

**Short names** are those of fact check 3. Folders dl-A to dl-M are in `/tmp/claude-0/s/504754327388/scratchpad/mexico/`. HK = `dl-A/harkness.txt`; "p." is its printed page, "l." the line in the file.

---

## WRONG

**W1 · page 16, "How we know" (small).** "The English is ours, except on pages 12 and 14."
There is one more exception. On page 3, "I am going" is the English of Edward Thompson, who printed the talk in English in 1932. The Maya word stands beside it.
Source: `dl-E/serpent.txt`, l. 3043-3044 (Thompson, p. 70): "my father's people said each to his Batad, 'Shickanic' — 'I am going'".
All other quotations in the issue were looked through. Pages 2, 3 (Peralta), 5, 6, 7, 8-9, 10, 11, 13, 15 and 16 are put into English from Spanish or Icelandic by the paper. No other exception was found.
Correction: **"The English is ours, except on pages 12 and 14, and “I am going” on page 3."**

---

## STRETCHED

**S1 · page 2, the newest headline (12:41). Please change this before printing.** "There was a pen in her banana. The judges had put it there."
Only the order is on record. No source says that the jailer carried it out, or that a pen ever reached Leonor. The text under the headline says it rightly: "they gave the jailer another order". There is even a sign against it: on 30 May, five days after her answer, Luis is still telling her how to write without pen and ink, with soot and a straw.
Source, the order: `dl-A/librorojo.txt`, l. 14792-14795, p. 299: "con la mayor disimulación en algun plántano ó plántanos ... le dé tambien á la dicha Da Leonor un pliego de papel blanco y pluma". The letter of 30 May: `dl-A/carv-thesis.txt`, l. 3704-3709: "quema en la candela un plato y luego toma un popote, y con el tizne screbiras como con tinta".
Correction, two lines of about the same length: **"Hide a pen in her banana, / the judges told the jailer."**
(The headline before it, "The judges' order: hide a pen in a banana, and send it to the prisoner's sister.", was right.)

**S2 · page 12, fifth paragraph.** "It was Hernán Cortés who had gone to court, because the town's taxes were his."
Two faults. First, that the taxes were his is his own claim, and it was the very thing in dispute: the other side said that the town was the king's. Second, the reason is gone. He did not go to court because the taxes were his, but because these men had taken them.
Source, his complaint: HK p. 73, l. 6222-6229: "the said Nuno de Guzman and licentiates did in fact and against all right ... take from my said party the said town". The defence: HK p. 77, l. 6414-6433: "the said Marques never had nor possessed the said town of Huejotzingo ... the said town was placed under tribute to Your Majesty". The judgment found for Cortés: HK pp. 175-177, l. 11755-11830.
Correction: **"It was Hernán Cortés who had gone to court. They had taken the town's taxes, he said, and those were his."**

**S3 · page 3, the book.** "In the 1740s the Spanish governors took it from the man who had collected it."
"The Spanish governors" goes beyond what was read. The article has only that it was "confiscated on his expulsion from New Spain in the mid-1740s". It names no governors, and more than one governor is not to be found in it. The part that is known, that he was thrown out of the country, is left out. (The Wikipedia text is not on disk. I judged by the words quoted to me, and by the comment in p03.mjs, l. 9.)
Correction: **"In the 1740s the Spanish authorities took it from its collector, and expelled him."**
The rest of the new passage does not go beyond the article: 1841, a Frenchman (Aubin), "bought", "in time" (1898), the national library.

---

## UNCLEAR (all light)

- **U1 · page 5.** "Leonila's granddaughter Sandra, who was about twelve, ran to the line". Since the student is no longer named here, nothing gives the date, and page 4 has just said "February 1995". The reader will put Sandra in 1995. The thesis tells it as a scene of its own time, and lists its interviews, Sandra's among them, under October 2009 to February 2010 (`dl-M/patronas.txt`, l. 819-828 and 2549-2583). The act itself is right: "corre a las vías y mientras sus pies perciben la vibración del tren ... ella regresa gritando". → **"One day, years later, Leonila's granddaughter Sandra, about twelve, ran to the line to feel it tremble under her feet."**
- **U2 · page 9.** "In town after town the old people were called together, and asked. Here are twelve of the answers." Not all twelve are the old people's. By the page's own words Spaniards speak in nos 1 and 6, and a scribe in no. 5 (`n08-voices.mjs`, head, l. 5; notes D, l. 83 and 118). "Not all of them are about dying" is right. → **"Here is what twelve towns sent back. Not all of it is about dying."**
- **U3 · page 10.** "A room that had cost ten pesos a month now cost thirty or more". The ten pesos were the rent of 1910, twelve years earlier. Straight after "Next morning it was in the paper" it can sound like a sudden rise. Source: `dl-B/marin-clean.txt`, l. 450-451 and 465-466: "Una habitación valorada en 10 pesos en 1910 se alquilaba por 30 a 35 en 1922". → **"A room that had cost ten pesos a month in 1910 now cost thirty or more"**
- **U4 · page 12, third paragraph.** "The lord's brother was to go along, and since he could not go on foot, the town bought him a horse. And it gave Guzmán a Virgin Mary". The facts are right. But "the lord" comes straight after Guzmán and can be read as Guzmán, and "it gave" comes straight after the horse. Source: HK p. 62, l. 5937-5938 ("Don Tome, a principal and brother of Don Juan, lord of Huejotzingo"). → **"The brother of the town's lord was to go along, and since he could not go on foot, the town bought him a horse. The town also gave Guzmán a Virgin Mary made of gold"**
- **U5 · page 12, label on the painting.** "21 pieces of gold, for his horse". The label stands beside the Virgin, far from "banner for the lord's brother", so "his" points to nobody. Source: HK p. 62, H: "21 small gold plaques ... to purchase a horse for Don Tome". → **"21 pieces / of gold, / for the / brother's / horse"**, or shorter **"21 pieces / of gold, / for a / horse"**.
- **U6 · page 16, note 12.** "How the appeal ended is not known." True (HK p. 50, l. 5600-5602). But page 12 no longer says that anybody appealed, so the reader does not know which appeal. → **"The two men appealed; how that ended is not known."**

---

## THE POINTS ASKED ABOUT, AND FOUND RIGHT

**Page 1.** "What the stone says in English, and the answer: page 2". Both are there.

**Page 2.** **The judges ordered the banana itself**, not only that pen and paper be got to her: the words stand in their order (see S1). But an order is all that is on record. *Ana, about thirteen:* 19 at the auto of March 1601 and 67 in 1649 (`dl-A/toro2.txt`, l. 17842-17844), so 13 in 1595. It agrees with "about sixty-seven" on the page. *"Nearly all of them, or copies":* Toro, l. 12979-12982: "casi toda la correspondencia ... aparece copiada u original en el segundo proceso".

**Page 3.** *Butterflies, the newest headline:* "How do you count 6,230 butterflies on one branch? With stones." It fits: 3,800 grams of stones, and the number is a sum (`dl-E/urq.txt`, l. 116-124). *Ants:* spring of 1848, the winged ants, the planting, the children, "said one man after another" (`dl-E/serpent.txt`, l. 3029-3050); "a chief's son gave this one" keeps it his story. *Waltz:* "heard that he still owed six pesos ninety" (`dl-C/rosas-anales.txt`, l. 386-394); the sponge fisher and thirty-six years, 1894 to 1931 (l. 395-402). *The book:* "there", under his clothes, a few days, no Mexican let in "for a time" (`dl-B/codex2.txt`, l. 94). *Muñoz:* fourth at 100 metres, that is halfway, then up, then the shout (`dl-C/ot.html`, l. 257 ff.).

**Page 4.** The new line at the top.

**Page 6.** "This is what she said". Both shortened places have their dots, and the words left out are only repetition and "in their hands and their keeping" (`dl-D/sahagun2.clean`, l. 7258-7272).

**Page 7.** **He spoke first.** `dl-E/cds.txt`, l. 43554-43562: "les dixo primero que ellos le hablasen: ¿Son mis compañeros los que vienen?" They had come upon the man they had left.

**Page 8.** *Cuitzeo:* an Indian calling his father-in-law, lost in the fight; "tarasco" means "ha suegro"; the Spaniards called them so from then on; before that they were Purépecha (`dl-D/mich2.clean`, l. 1287-1296). "From the north we know of no answer" now stands above Fresnillo, in the right part of the map. The footprints do run from hill to hill. The hill sign is a hill.

**Page 10.** The order of events holds: bonfire meant, police, "they could not stop the news" (`dl-B/marin-clean.txt`, l. 532-539: "no pudieron prevenir que la noticia ... se difundiera"), the paper next day, the yards, the cards, Marín at the head of the women (l. 554-557: "encabezadas por María Luisa Marín"), thirty thousand by the end of May, more than half the city (l. 235 and 245-246). **The dancing did go with the gramophone:** the director lent it "en esta ocasión", for the evening of the "baile rojo", with the red flags (l. 724-734).

**Page 12.** **"The lord's brother was to go along" is right:** "Don Tome, Indian, brother of the said lord of Huejotzingo, was going with him to the war and he could not go on foot, they gave him a horse" (HK p. 119, l. 8741-8745). He did go (HK p. 109, l. 8196-8203). The town paid, with 21 small pieces of gold. The golden Virgin went to Guzmán, more than half an arm long. Only Cortés's witnesses are on record (HK p. 50, l. 5598-5599). Two colleagues, Matienzo and Delgadillo, had to pay Cortés three thousand pesos of gold (HK pp. 175-177). The town was given nothing.

**Page 13.** **The headline agrees with the dates, in both forms** ("An army drove the president into the desert. His wife asked his shirt size." and, since 12:41, "An army chased the president. His wife wrote: what size are your shirts?"). The new one gives her words in short and without quotation marks, which is right. The introduction still has "north, into the desert", and that is right too. Juárez was writing from El Paso del Norte by 15 September 1865 (`dl-C/cj.txt`, l. 1234), ten weeks before the letter about the shirts, 29 November. Sierra says of that flight: "Juárez se internó hacia el desierto" (`dl-M/sierra1.txt`, l. 19102-19103). Juárez uses the word himself on 5 January 1866 (cj.txt, l. 1592). In November he had gone back to the city of Chihuahua, and he was in El Paso again by 5 January. *The boys:* "también los muchachos creo no son ni parientes de los que inventaron la pólvora" are the sons of the envoy Carbajal (cj.txt, l. 2047-2057). The dots stand where words are left out, and the sense is kept: she wants somebody better, and thinks no more of the sons than of the father.

**Page 14.** "By the local clock" is right. All seven days and minutes were worked out again (clock six hours behind Greenwich) and agree to the minute; on each day the noon sun is within a quarter of a degree of straight overhead.

**Page 15.** Numbers 13 and 14 are the butterfly and the louse, and neither is drawn. "A bone with notches" and "the night sky" are right.

**Page 16.** "1974, in its English" and "1648, in his own English" are right.

---

## COULD NOT BE CHECKED

- Page 3: the Wikipedia article on the Aubin Tonalamatl is not on disk, so the 1740s, 1841, 1898 and Tlaxcala rest on what the other agent read.
- Page 5: "So they pack milk and biscuits". What Norma said in 2026 was seen only as a search summary. The "so" is the paper's own link.
