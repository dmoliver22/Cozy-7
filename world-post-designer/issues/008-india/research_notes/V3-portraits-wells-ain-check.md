# V3 — checking round: Ramanujan, Anandibai Joshee, Adalaj, chaupar, the Ain-i-Akbari

Checker V3, Issue 008 · India. Every page was read as a page image on an archive.org server that the item's own metadata names and that the brief allows.

- Download folder: /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V3/
- Scripts: /tmp/claude-0/s/504754327388/scratchpad/issue008/scripts/V3_*
- Request log: dl-V3/_requests.log

**Two URL patterns are used throughout.** NNNN is the leaf number, and leaves were found from each item's page_numbers.json, scandata or djvu.xml.

- BookReader page image:
  `https://<server>/BookReader/BookReaderImages.php?zip=<dir>/<file>_jp2.zip&file=<file>_jp2/<file>_NNNN.jp2&id=<identifier>&scale=1`
  (scale=2 is half size)
- Item files:
  `https://<server><dir>/<file>`

Two-country test, as defined in G §0: free in India AND in the US in August 2027.

---

## Q1. Ramanujan: 1927 *Collected Papers* frontispiece, the first letter (p. xxiii) and the taxi (p. xxxv)

**Item.**
- Identifier: `collected-papers-of-srinivasa-ramanujan` (Trivandrum Public Library copy, 2025 upload, 600 ppi).
- Server ia801003 (d1 ia601003, d2 ia801003); dir /10/items/collected-papers-of-srinivasa-ramanujan.
- The file stem is "Collected Papers of Srinivasa Ramanujan" (URL-encoded with %20).

### Q1a. Is there a frontispiece portrait?

The question as asked: does the 1927 *Collected Papers* have a frontispiece portrait? If so, download it at full size and read its caption and credit.

**Answer: No. There is no frontispiece and no portrait plate in this copy.** [page image seen]

- The page map (…/Collected%20Papers%20of%20Srinivasa%20Ramanujan_page_numbers.json) runs straight on: leaf 0 = p. i, leaf 1 = p. ii, leaf 2 = p. iii (title), and on to leaf 24 = p. xxv. No plate leaf comes between them.
- **Leaf 1** (scale=8) is p. ii: the Cambridge University Press agents list, ending "All Rights Reserved". It is not a plate.
- **Leaf 2** (scale=4) is the title page, stamped "TRIVANDRUM PUBLIC LIBRARY" and "DATA ENTERED". There is no facing plate.
- The book's contents list no portrait. The round-one OCR of the 1927 printing (pli.kerala.rare.28155) has neither "portrait" nor "frontispiece" anywhere.
- next-india.md's reading of the other scan (`g.-h.-hardy-…`) also found none.
- **Caveat:** a plate lost from a library copy cannot be excluded completely. But two copies agree, and the front matter mentions none.

**Corrects B-letters-and-firsts.md:**
- §2 Pictures 6 says it is "unknown" whether the 1927 *Collected Papers* has a frontispiece. It has none, so the portrait cannot be dated or licensed from this book.

**Still open [not settled: no first publication found].**
- The usual portrait (the 1919 passport photograph; Commons "File:Srinivasa Ramanujan - OPC - 1.jpg", named in round one) has not been traced to a publication before 1931. Its Commons source line was not read, because Commons is a banned host.
- Until someone establishes its first publication, the paper should run instead:
  - the printed letter (p. xxiii); and
  - the drawn "1729" graphic.
- If the paper wants the photograph anyway, the publisher must fetch the Commons file by hand and check its source and date line.

### Q1b. The first letter as printed: p. xxiii [page image seen]

- **URL:** https://ia801003.us.archive.org/BookReader/BookReaderImages.php?zip=/10/items/collected-papers-of-srinivasa-ramanujan/Collected%20Papers%20of%20Srinivasa%20Ramanujan_jp2.zip&file=Collected%20Papers%20of%20Srinivasa%20Ramanujan_jp2/Collected%20Papers%20of%20Srinivasa%20Ramanujan_0022.jp2&id=collected-papers-of-srinivasa-ramanujan&scale=1
- **Saved:** dl-V3/cp_0022_pxxiii_s1.jpg, 1717×2209, greyscale.

**B's quotations are all confirmed word for word:**
- "MADRAS, 16th January 1913."
- "I beg to introduce myself to you as a clerk in the Accounts Department of the Port Trust Office at Madras on a salary of only £20 per annum. I am now about 23 years of age."
  - Worn type makes "beg" look like "heg" on the scan. The word is "beg".
- "I have had no University education but I have undergone the ordinary school course."
- divergent series "… termed by the local mathematicians as "startling"."
  - Double quotation marks; the full stop is outside them.
- "a meaning to Eulerian Second Integral for all values of n"
- "so much so that the local mathematicians are not able to understand me in my higher flights."
- "Very recently I came across a tract published by you styled Orders of Infinity in page 36 of which I find a statement that no definite expression has been as yet found for the number of prime numbers less than any given number. I have found an expression which very nearly approximates to the real result, the error being negligible."
- "I remain, Dear Sir, Yours truly, S. RAMANUJAN."
- "P.S. My address is S. Ramanujan, Clerk Accounts Department, Port Trust, Madras, India."
- Hardy, just above the letter: "However, it was the mathematics that mattered, and that was very emphatically his."
- Footnote: "* [See Appendix II for parts of the letters not printed here.]". Signature mark "b 2".

### Q1c. The 1729 story in the 1927 printing: p. xxxv (leaf 34) [page image seen]

- **URL:** as above with …_0034.jp2 … &scale=1
- **Saved:** dl-V3/cp_0034_pxxxv_s1.jpg, 1734×2225, greyscale.

**The 1927 text, verbatim:**
> "It was Mr Littlewood (I believe) who remarked that "every positive integer was one of his personal friends." I remember once going to see him when he was lying ill at Putney. I had ridden in taxi-cab No. 1729, and remarked that the number (7.13.19) seemed to me rather a dull one, and that I hoped it was not an unfavourable omen: "No," he replied, "it is a very interesting number; it is the smallest number expressible as a sum of two cubes in two different ways." I asked him, naturally, whether he knew the answer to the corresponding problem for fourth powers; and he replied, after a moment's thought, that he could see no obvious example, and thought that the first such number must be very large.*"

- The upper dot of the colon after "omen" is faint.
- Footnote: "* Euler gave 158⁴+59⁴=134⁴+133⁴ as an example. For other solutions see L. E. Dickson, History of the Theory of Numbers, Vol. 2, pp. 644—647."
- Also on the page:
  - "could not reasonably be called "abnormal"."
  - "Major MacMahon was, in general, slightly the quicker and more accurate of the two."
  - "On this side most certainly I have never met his equal, and I can compare him only with Euler or Jacobi."

**Corrects B-letters-and-firsts.md §1.8:** the 1927 text differs from the 1921 text in more places than the two B lists ("taxi-cab"; "omen:"):
- "Mr" has no full stop;
- every quotation is in double quotation marks;
- "abnormal" is followed by a quotation mark and then the full stop;
- Euler's footnote continues with the Dickson reference.

If the paper quotes the 1921 first printing, use B's text. If it reproduces the 1927 page, quote it exactly as above.

### Pictures, Q1

| File | Pixels | Licence | Print |
|---|---|---|---|
| dl-V3/cp_0022_pxxiii_s1.jpg (the letter) | 1717×2209 | Cambridge 1927. Ramanujan d. 1920; Hardy d. 1947 [from memory]. US: published before 1931. India: authors dead more than 60 years. **Passes both.** | A document image at 2–3 columns (≈280 dpi at 3 columns). Not 6. |
| dl-V3/cp_0034_pxxxv_s1.jpg (the taxi) | 1734×2225 | Same | Same. Crop to the taxi paragraph for 2 columns. |

---

## Q2. Anandibai Joshee: Dall, *The Life of Dr. Anandabai Joshee* (Boston, 1888)

**Item.**
- Identifier: `lifeofdranandaba00dalluoft`. Server ia903100, d2 ia803100 (used); dir /3/items/lifeofdranandaba00dalluoft.
- Leaf = printed page + 14 for pp. ≥ 28 (from page_numbers.json and scandata.xml).
- Page images: https://ia803100.us.archive.org/BookReader/BookReaderImages.php?zip=/3/items/lifeofdranandaba00dalluoft/lifeofdranandaba00dalluoft_jp2.zip&file=lifeofdranandaba00dalluoft_jp2/lifeofdranandaba00dalluoft_NNNN.jp2&id=lifeofdranandaba00dalluoft&scale=1
- Leaves read: 0008 (frontispiece), 0023 (p. xiii), 0094–0101 (pp. 80–87), 0104–0105 (pp. 90–91), 0148–0149 (pp. 134–135), 0199 (p. 185).

### Q2a. The frontispiece [page image seen]

**Where it is.** Leaf 8. Scandata marks leaves 9–10 as "Tissue" (the guard sheet, not in the access formats) and leaf 11 as Title.

**What it is.** A photograph, not an engraving. It is continuous tone, with no engraved line and no visible halftone screen: probably a collotype or photogravure.

**What it shows.** A full-length studio portrait of a young woman, standing and facing the camera.
- She wears a pale sari or shawl with dark embroidered borders and large paisley (boteh) motifs, drawn over one shoulder.
- Jewellery: a prominent nose ring, earrings and a choker. A dark mark on the forehead.
- Her hair is parted in the centre and drawn back.
- Her hands are folded at the waist, holding flowers; a ring and a bangle are visible.
- Behind her is a painted studio backdrop of trees and water with lilies. There are mats or props on the floor.

**Caption.** There is no caption, credit or photographer's name on the plate. The book's List of Illustrations reads: "Full-length Portrait of Dr. Joshee in her Mahratta Dress … Frontispiece" [OCR of dl-B/dall.txt; that page was not fetched].

**Files.**
- dl-V3/dall_0008_frontis_s1.jpg: the whole leaf, 1649×2854.
- dl-V3/dall_frontis_photo_crop.jpg: the photograph only, **1618×2286**.

**Licence.**
- Published Boston (Roberts Brothers) 1888; the photographer is unknown.
- US: published before 1931, so public domain.
- India: a photograph published in 1888 is far beyond 60 years from publication.
- **Passes both.**
- archive.org metadata: possible-copyright-status NOT_IN_COPYRIGHT (dl-B/m_dall_uoft.json, https://archive.org/metadata/lifeofdranandaba00dalluoft).

**Print.**
- Good at 2 columns.
- Acceptable at 3 columns (≈265 dpi at 155 mm).
- Not for 6 columns.

**Corrects B-letters-and-firsts.md:** B's source line says "I have not seen the frontispiece". It is now seen and fetched: a full-length photograph in Maratha dress, uncaptioned.

### Q2b. Quotations checked on the page images [page image seen; all PD]

- **p. xiii (Synopsis):** a single page.
  - "Born in Poonah, India, March 31st, 1865. Child name, Yumna, popularly Jumna, or "Daughter of the Sun.""
  - "Graduated from the Woman's Medical College of Pennsylvania, March 11th, 1886, being the first Hindu woman to receive the degree of medicine in any country."
  - All of B's Synopsis lines match.
  - **Corrects B §2.1:** cite "p. xiii", not "pp. xiii–xiv". The contents also say "Synopsis of her Life xiii".
- **p. 80:**
  - "He was very much surprised to find that Anandabai preferred to make the statement herself, but he yielded."
- **p. 81:**
  - "the 24th of February, 1883" (a Saturday [our calculation]).
  - "It is not likely that any woman, either native or European, had ever addressed a public audience in that place."
  - "The Rev. Mr. Summers, of the Baptist College, presided at the meeting. Anandabai made no preparation and had no notes."
  - "Col. Hans Mattison, American Consul General in India".
- **p. 82:**
  - "Omitting her Sanscrit quotations from Manu, and dropping a few paragraphs consisting of repetitions, I copy here the little pamphlet issued by the "Native Opinion Press," of Bombay."
  - "LADIES AND GENTLEMEN,—I stand here to fail, as I am not likely to succeed." (The opening words are in small capitals.)
  - "…Many of those who are present here, are mere school-boys who will rejoice to find that I am not equal to themselves: the young will laugh and the old will pity my ignorance."
- **p. 83:**
  - "Our subject to-day is, "My future visit to America, and public inquiries regarding it.""
  - The six questions are printed exactly as B gives them; the question marks are set in an odd font.
  - "1. I go to America because I wish to study medicine."
- **p. 84:**
  - "In my humble opinion there is a growing need for Hindu lady doctors in India, and I volunteer to qualify myself for one."
- **p. 85:**
  - "Others walking in the streets stood laughing, and crying out so that I could hear: — "What is this? Who is this lady who is going to school with boots and stockings on?"" (in Bombay, on her way to school).
- **p. 86:**
  - "Once it happened that I was obliged to stay in school for some time, and go twice a day for my meals to the house of a relation. Passers-by … Others, sitting respectably in their verandahs, made ridiculous remarks, and did not feel ashamed to throw pebbles at me. The shopkeepers and venders spit at the sight of me, and made gestures too indecent to describe."
  - The next paragraph calls both episodes "the instances I have given from Bombay".
  - **Corrects B §2.3:** B runs these lines together as if they all happened on her walk to school, and puts the spitting before the pebbles.
    - On the page, the pebbles and spitting belong to a second episode: her walks twice a day to a relation's house for meals.
    - The pebbles come before the spitting.
    - Both episodes were in Bombay.
- **p. 87:**
  - "My husband has his aged parent and younger brothers and sisters to support."
  - "Therefore I go alone."
  - Question 4 is reworded when she answers it: "Shall I not be excommunicated when I return to India?"
  - "I will go as a Hindu, and come back here to live as a Hindu."
- **p. 90:**
  - "I take my Almighty Father for my staff, who will examine the path before He leads me further."
- **pp. 90–91:**
  - "Manu has divided people into three classes. The meanest are those who never attempt anything for fear of failure. Those who begin, and are disheartened by the first obstacles, come next; but those who begin, and persevere through failure and obstacle, are those who win. The greater the difficulty, the greater our courage. Never let us desist from what we once begin. I have done."
  - Paragraph breaks fall before "The greater" and before "I have done."
  - Then: "I am afraid I have exhausted your patience for which I beg to be excused."
- **p. 91:** her letter of Feb. 27th, 1883:
  - "I gave a lecture on the 24th instant at the Serampore College, concerning my journey, and the public inquiries regarding it. There was a large gathering of natives, and a few Europeans."
  - The page names the "Director General of the Post Offices of India".
  - **Corrects B §2.3 Aftermath:** "Post Offices", not "Post Office". p. 92 was not fetched.
- **p. 134:**
  - "Mrs. Joshee wore a pure white saree richly bordered with gold. Although not in the least beautiful, she is the sweetest impersonation of pure womanliness that I have ever seen. All eyes were on her. Ramabai, who wears the plain white 'Chudda' of the Mahratta widow…"
- **p. 135:**
  - "There was not a vacant seat in the Academy when the exercises began."
  - "…nor could she have been deaf to the applause of that immense audience when she went forward to take her Diploma, but not even the quiver of her lips betrayed her."
- **p. 185:**
  - "It was at midnight on the 26th of February, 1887, that the final call came."
  - "Her last audible words were, "I have done all that I could.""
  - Gopal's account follows ("The family then bathed the body…").
  - **Warning:** the first OCR hit for "done all that I could" is Dall's own preface, p. viii ("have done all that I could to prevent such errors"). That is not Anandibai's last words.

---

## Q3. Adalaj stepwell: Burgess, *The Muhammadan Architecture of Ahmadabad*, Part I (ASI, London 1905)

**Item.**
- Identifier: `india.history.resource.92917`. Server ia800901 (d1 ia600901, d2 ia800901); dir /35/items/india.history.resource.92917; file stem "92917".
- Leaves were found from 92917_page_numbers.json and a search-inside for "ADALAJ".
- Page images: https://ia800901.us.archive.org/BookReader/BookReaderImages.php?zip=/35/items/india.history.resource.92917/92917_jp2.zip&file=92917_jp2/92917_NNNN.jp2&id=india.history.resource.92917&scale=1
- Leaves read:
  - 0031 = p. 10
  - 0032 = Plate VI
  - 0034 = p. 11
  - 0035 = p. 12
  - 0036 = p. 13
  - 0148 = Plate XXII

### Q3a. The text [page image seen]

**p. 10:**
- "PERHAPS the finest of the Gujarât Wâvs is that at the village of Adâlaj, about twelve miles north from Ahmadâbâd, built almost at the same time as, and not very materially differing in plan and dimensions from that of Bâî Harîr."
- "…for here the entrance to the head of the stair is from both sides, and is reached by a few steps from the ground level, landing on platforms 23 and 26 feet across, from which again are descents of 11 feet on three sides to a spacious landing which measures 41 feet each way. This wâv runs from south to north, and the stair from the north side of the landing leads down to the reservoir (Plate XXII)."
- "twelve pillars, forming a square 22½ feet across, between their centres". E's reading of 22½ (against the OCR's "224") is confirmed.
- "four small rooms—each only about 4 feet square inside".
- "The descents of the stairs are gentle, every fifth step being of double breadth, and the height of the galleries from floor to floor is about 11 feet 6 inches."
- The Navagraha frieze is "In the second gallery on the right side of the octagonal well, over a door leading to the spiral stair that comes down from the ground level (Plate VI, fig. 2)".

**p. 11:** an illustration in the text, "2. THE NAVA GRAHA IN ADÂLAJ WÂV.", with a 2-foot scale (see Pictures).

**p. 12:**
- The inscription: "Samvat 1558 (A.D. 1502)".
- The queen's name is printed **"Rûjhâ (or Rûdâ)"**, with no dots under the letters.
- "…dedicated at the time when the sun is in the north, in the month Mâgha, the bright fortnight, the fifth day, Wednesday, the lunar asterism Uttarâ, the karana Bava, the yoga being Siddhi."
- "the cost is stated at 5,00,111 ṭankas". Footnote: *Architecture and Scenery in Gujarat and Rajputana*, p. 7.
- "…from the back of the irrigation shaft, at the north end to the extreme south of the masonry is 251 feet, or a little in excess of the length of Bâî Harîr's. The shaft is 17 feet in diameter; the width of the landing platform 23 feet, and of that round the main shaft is 28 feet."
- A spiral stair descends on each side; there are "no canopies or chhatris".

**p. 13:**
- "The depth of this reservoir from the top of its upper frieze is fully 53 feet, and this is also about the depth of the draw-well at the north end."
- "Two turrets, each 14 feet 4 inches high, stood at the sides of the two entrances from east and west. Those on the west have been more or less ruined; but the two on the east are still entire."
- The frieze round the octagonal opening is carved with "the Buddhist rail (see Plate XXII B)".

**Corrects E-rains-and-water.md §2.3:** the 1905 name is "Rûjhâ (or Rûdâ)", not "Rūḍhā (or Rūḍā)". The round-one OCR's "Rijha (or Rida)" was the closer reading.

### Q3b. The inscription date [our calculation]

**Method.** PyEphem 4.2.1 at Ahmedabad (23.03° N, 72.58° E). Lahiri ayanamsa taken as 23.853° at J2000, moving 50.29″ a year. Dates are Julian. Scripts: V3_adalaj_date.py and V3_adalaj_day.py.

**Result.**
- **Samvat 1555:** Māgha śukla 5 falls on **Wednesday 16 January 1499 (Julian)**.
  - At sunrise every element in the inscription holds: tithi śukla 5; karana Bava; nakshatra Uttara Bhadrapada (the "Uttarâ"); yoga Siddha (the 21st yoga, Burgess's "Siddhi").
- **Samvat 1558:** Wednesday 12 January 1502 was still śukla 4 at sunrise. Tithi 5 began about 10 hours later, and the yoga was Śiva all day. The civil day of śukla 5 was **Thursday** 13 January 1502.
  - So Burgess's 1905 "1558 (A.D. 1502)" fails the weekday test.
- Bhandarkar's 1874 "Samvat 1555 (A.D. 1498)" has the right Samvat year but a simple subtraction for A.D. Māgha of VS 1555 fell in January–February 1499.
- **Caveat:** this uses a modern ephemeris and an approximate ayanamsa. The weekday and the tithi do not depend on the ayanamsa.

**Recommendation:** print "1499" or "January 1499, by its inscription". The 1905 "1502" is almost certainly a misprint or misreading of 1555.

**Corrects E-rains-and-water.md §2.3:** E calls the date "Unresolved". It is now settled by calculation as Samvat 1555, January 1499. Drop "1502", and do not print "about 1500".

### Q3c. Plate XXII: dimensions for drawing the section to scale [page image seen; our measurement]

**Plate.** "THE WAV AT ADALAJ", "PLATE XXII", signed "H. Cousens del."

**What the plate contains:**
- a long SECTION, with a scale of 10–0–100 feet;
- a PLAN with its own scale. North is at the left. It shows the circular draw-well, the octagonal "principal well", gallery bays, the octagonal landing and the cross-shaped entrance. The plan's labels cannot be read at this resolution.
- B: the rail pattern;
- C: a window, in plan, section and elevation;
- "PILLAR AT D".

**Scale.** The bar runs from 10 at x≈1092 px to 100 at x≈1986 px, so 8.12 px per foot, with 0 at x≈1174. Accuracy is about ±0.5 ft.

**Horizontal, in feet from the north (back) face of the draw-well wall:**

| Feature | From (ft) | To (ft) | Notes |
|---|---|---|---|
| draw-well wall | 0 | 2.5 | |
| draw-well interior | 2.5 | 20 | ≈17.5 ft (text: 17 ft) |
| masonry between the shafts | 20 | 36.9 | |
| octagonal reservoir | 36.9 | 59.2 | ≈22.3 ft across |
| lowest pillared galleries | 59 | ≈90 | |
| foot of the lowest flight | 90.4 | | |
| lowest flight, up to landing 3 | 90.4 | 102.7 | |
| landing 3 | 102.7 | 121 | |
| flight 3 | 121 | 144 | |
| landing 2 | 144 | 162 | |
| flight 2 | 162 | 185 | |
| landing 1 | 185 | 220 | ≈34.5 ft of floor cut by the section (text: 41 ft each way) |
| flight 1 | 220 | 244 | |
| south entrance platform | 244 | ≈253.6 | |

- **Overall length ≈ 253 ft** (text: 251 ft).

**Vertical, in feet, with the entrance-platform level = 0:**

| Level | Height (ft) | Notes |
|---|---|---|
| turret tops | +14.3 | text: 14 ft 4 in |
| side coping | ≈ +3.7 | |
| north well-head top | ≈ +2.5 | |
| outside ground at both ends | ≈ −5.5 | interpretation uncertain |
| landing 1 | −11.7 | |
| landing 2 | −22.9 | |
| landing 3 | −34.1 | 11.2–11.7 ft floor to floor (text: about 11 ft 6 in) |
| foot of the stair | −40.6 | |
| lowest floor round the reservoir (dotted) | −45.6 | |
| bottoms of both shafts (dotted) | ≈ −50.7 | |

- From the top frieze to the bottom: ≈ 53 ft (text: "fully 53 feet").

**Storeys.** The section draws four tiers of pillars round the main shaft below the entrance level (two solid, two dotted). With the entrance level that makes five levels, which is consistent with the modern "five storeys" [our reading of the plate].

**Corrects E-rains-and-water.md:**
- On storeys, E's "Unresolved" becomes: five levels (four pillared tiers below the entrance level), per Plate XXII.
- The paper's section drawing can now use the table above in place of the rough sequence E suggested.
- E's "Not reachable: Plate VI and Plate XXII" no longer applies: both have been fetched and looked at.

### Pictures, Q3

**All three are free in both countries.** Government of India (ASI) publication, London 1905. Photographs, drawings and text are all more than 60 years from publication, and published before 1931 for the US. Cousens died 1933 [from memory]. **Passes both.**

**1. Plate VI** (collotypes, photographer not named): dl-V3/bur_0032_plVI_s1.jpg, 2500×3342.
- **Fig. 1**, "1. THE WAV FROM THE NORTH PLATFORM.": dl-V3/bur_plVI_fig1.jpg, **1820×1072**.
  - Shows the carved parapet round the head of the octagonal shaft, with small finial kiosks and pillared galleries below.
  - Behind: ruined masonry blocks and a tree, on flat ground.
  - A small blurred upright shape in a lower gallery may be a person. Do not caption it as one.
- **Fig. 2**, "2. ACROSS THE OCTAGONAL WELL.": dl-V3/bur_plVI_fig2.jpg, **1954×1406**.
  - Shows a gallery face with two carved pillars and a doorway (a ladder inside) leading to the spiral stair.
  - Above the door, the dark carved Navagraha frieze.
  - At the left, a row of small carved animals on the string-course, probably elephants.
  - In the foreground, a parapet carved with lattice.
- **Print:** 3 columns (≈300 dpi). The collotype is soft. Not 6 columns.

**2. Plate XXII** (drawing, "H. Cousens del."): dl-V3/bur_0148_plXXII_s1.jpg, **2500×1548**, a single wide leaf.
- URL: https://ia800901.us.archive.org/BookReader/BookReaderImages.php?zip=/35/items/india.history.resource.92917/92917_jp2.zip&file=92917_jp2/92917_0148.jp2&id=india.history.resource.92917&scale=1
- **Print:**
  - The whole plate works at 3 columns.
  - The section strip alone is about 2400×560 px, about 195 dpi across 6 columns. That is borderline.
  - Better: the paper redraws the section from the measurements above.

**3. p. 11 text illustration**, "2. THE NAVA GRAHA IN ADÂLAJ WÂV." (a halftone block): dl-V3/bur_p11_navagraha.jpg, **1800×479**, cropped from dl-V3/bur_0034.jpg (2500×3501).
- Shows the nine planetary deities in niches under a cornice.
- Per Burgess, pp. 11–12, the carver set a seated, Buddha-like figure (fourth niche) where Budha (Mercury) belongs. E §2.3 already has this story.
- **Print:** 3 columns (≈295 dpi) as a strip.

---

## Q4. Chaupar: Cleveland Museum of Art 1936.683

**Item.** `clevelandart-1936.683-couple-playing-chaup`. d1 ia600100, d2 ia800100.

**Metadata** [read at source: https://archive.org/metadata/clevelandart-1936.683-couple-playing-chaup]
- Title: "Couple Playing Chaupar on a Terrace"
- Date: "c. 1790–1800"
- Culture: "India, Pahari, Kangra school, late 18th Century"
- Medium: "drawing with red ochre underdrawing"
- Dimensions: "Overall: 19.4 x 13.2 cm (7 5/8 x 5 3/16 in.)"
- Credit: "Edward L. Whittemore Fund"
- Provenance: "Ananda K. Coomaraswamy [1877–1947] sold to the Cleveland Museum of Art (?–1936)"
- licenseurl: **https://creativecommons.org/publicdomain/zero/1.0/**
- source_url: https://www.clevelandart.org/art/1936.683 (not opened)
- Uploader: openaccess@clevelandart.org

**The file.**
- URL: https://ia800100.us.archive.org/29/items/clevelandart-1936.683-couple-playing-chaup/1936.683_full.jpg
- Saved: dl-V3/cma_1936.683_full.jpg, **4704×6909**, RGB, 9,455,923 bytes. EXIF: Sinar camera, 2014.
- It covers the whole sheet; the aspect ratio matches 19.4 × 13.2 cm.

**Licence.**
- CC0 from the museum, and the drawing dates from the 1790s.
- **Passes both countries.**

**What it shows** [looked at whole; zoomed on the players' hands, the board and the attendants].
- **The medium.** An unfinished drawing: grey line over red-ochre underdrawing on a beige sheet. It is not a painting.
- **The setting.** A pavilion with a sloping roof decorated with scrolls, ruled frame lines, and bare tree trunks sketched behind. Low parapets run across the foreground.
- **The players.** A woman (left) and a man (right) sit facing each other on the terrace.
  - The man wears a turban with a plume and a sash. He reaches down to the board.
  - The woman raises one hand. Her other hand holds a small rod-like object, perhaps one of the long dice (pāsā) [our reading].
- **The board.** Between them lies the cross-shaped chaupar cloth, drawn in perspective as two long crossing rectangles. **No squares are drawn on it.**
- **Beside the board:** a shallow tray with rounded corners. In front: a covered box on a dish.
- **Attendants:**
  - top left, a woman holding a cloth and a small flask;
  - top right, a woman holding a long curved object on a stick, probably a fan or fly-whisk [our reading], and a small vessel;
  - bottom left, a seated woman gesturing;
  - bottom right, a woman leaning on the parapet, holding a round fruit or vessel.

**Caption warning:**
- Call it a "drawing", not a painting.
- Do not say the board shows squares or that pieces are visible: none are drawn.

**Print.**
- Enough pixels for any width, up to 6 columns (≈383 dpi at 312 mm wide). Portrait format: at 3 columns it is about 228 mm tall.
- The lines are faint. Use 2 columns or more, and adjust levels/contrast (CC0 allows it).
- At 1 column the drawing will disappear.

**Corrects F-regulars.md A2 Pictures 2:**
- "Not viewed … Cannot be recommended until viewed" no longer applies. It is viewed and fetched.
- Recommended as the chaupar picture, captioned as a drawing.

---

## Q5. The Ain-i-Akbari: Blochmann's translation, vol. I (Calcutta 1873)

**Item.**
- Identifier: `in.ernet.dli.2015.32526`. Server ia801403 (d1 ia601403, d2 ia801403); dir /21/items/in.ernet.dli.2015.32526.
- File stem: "2015.32526.Ain-i-akbari--Vol-1". Metadata reused from round one (dl-F/m_32526.json).
- Leaves were found from the item's djvu.xml (request #35). Leaf = page + 62 in this range.
- Page images: https://ia801403.us.archive.org/BookReader/BookReaderImages.php?zip=/21/items/in.ernet.dli.2015.32526/2015.32526.Ain-i-akbari--Vol-1_jp2.zip&file=2015.32526.Ain-i-akbari--Vol-1_jp2/2015.32526.Ain-i-akbari--Vol-1_NNNN.jp2&id=in.ernet.dli.2015.32526&scale=2
  - scale=2 gives 1500×2416. p. 59 was also fetched at scale=1 (3000×4832) to read a fraction.
- Leaves read:
  - 0025 = Errata
  - 0117–0122 = pp. 55–60
  - 0365–0366 = pp. 303–304

**Licence:** Blochmann d. 1878; Calcutta 1873. **Passes both.** All quotations below are [page image seen].

### Q5a. Ain 22, "The Ábdár Khánah": Ganges water and ice, pp. 55–56

**p. 55:**
> "His Majesty calls this source of life "the water of immortality," and has committed the care of this department to proper persons. He does not drink much, but pays much attention to this matter. Both at home and on travels, he drinks Ganges water. Some trustworthy persons are stationed on the banks of that river, who dispatch the water in sealed jars. When the court was at the capital Ágrah and in Fathpúr, the water came from the district of Sárún;² but now³ that his Majesty is in the Panjáb, the water is brought from Hardwár. For the cooking of the food, rain water or water taken from the Jamnah and the Chanáb is used, mixed with a little Ganges water. On journeys and hunting parties his Majesty, from his predilection for good water, appoints experienced men as water-tasters."

- Footnote 2: "The nearest station on the Ganges from Ágrah."
- Footnote 3: "A. D. 1596. As in 1586 Fathpúr had ceased to be the capital, Akbar resided mostly in the Panjáb."

**Saltpetre, pp. 55–56:**
> "Saltpetre, which in gunpowder produces the explosive heat, is used by his Majesty as a means for cooling water, and is thus a source of joy for great and small. … One sér of water is then put into a goglet of pewter, or silver, or any other such metal, and the mouth closed. Then two and a half sérs of saltpetre are thrown into a vessel, together with five sérs of water, and in this mixture the goglet is stirred about for a quarter of an hour, when the water in the goglet will become cold. The price of saltpetre varies from ¾ to 4 mans per rupee."

**Ice, p. 56:**
> "Since the thirtieth year¹ of the Divine Era, when the imperial standards were erected in the Panjáb, snow and ice have come into use. Ice is brought by land and water, by post carriages or bearers, from the district of Panhán, in the northern mountains, about forty-five kós from Láhór. The dealers derive a considerable profit, two to three sérs of ice being sold per rupee."

> "Out of the ten boats employed for the transport of ice, one arrives daily at the capital, each being manned by four boatmen. The ice bundles contain from six to twelve sérs, according to the temperature. A carriage brings two loads. There are fourteen stages, where the horses are changed; and besides, one elephant is used. … If it is brought by bearers, twenty-eight men are required for the fourteen stages."

> "All ranks use ice in summer; the nobles use it throughout the whole year."

- Footnote 1: "A. D. 1586."
- Footnote 2:
  > "The text has sarásarí, which may mean the average; but the price given by Abulfazl is not an average. The charges for ice, at the time of Akbar, may be compared to the prices of the present age. Here, in Calcutta, one sér of American ice costs two annas, or ⅛ rupee, i. e., 40/8 = 5 dáms of Akbar."
  - The "40/8" is printed as a stacked fraction.

**Errata page** (leaf 25), verbatim:
- "55, … line 24, for Sárún read Sorún, vide p. 615."
- "57, line 2 from below, for Bharáij read Bahráich."

**Corrects F-regulars.md A9:**
- **The errata spelling and page.** The errata give **"Sorún"** and point to **"vide p. 615"**. F has "Soron" and "cf. p. 515"; its 515 is an OCR misreading.
- **The date of "now".** Blochmann's footnote dates the Panjab passage to A.D. 1596. Ice came into use from the thirtieth year of the Divine Era, which Blochmann dates to A.D. 1586.
- **Where the ice came from.** "The district of Panhán, in the northern mountains". F wrote "the Panhan mountains".
- **The fourteen stages.** These are the land route: horses were changed at fourteen stages, and bearers needed 28 men for them. The boats are a separate service (ten boats, one arriving daily). Correct F's "by land and boat in fourteen stages".
- **"Drank only Ganges water"** in F's retelling overstates the page. The page says "Both at home and on travels, he drinks Ganges water". Cooking water was other water "mixed with a little Ganges water". Say "drank Ganges water at home and on his travels".
- **A possible extra line [our reading]:** Blochmann's footnote equates Calcutta's American ice in 1873 to "5 dáms of Akbar" a sér. That is close to the average carriage price Abu'l-Fazl gives, "5 d. 15½ j." a sér.

### Q5b. Ain 23, "The Imperial Kitchen", pp. 57–58

**p. 57:**
- "…the question, "What dinner has been prepared to-day?" never passes over his tongue. In the course of twenty-four hours his Majesty eats but once, and leaves off before he is fully satisfied; neither is there any fixed time for this meal, but the servants have always things so far ready, that in the space of an hour, after the order has been given, a hundred dishes are served up."
- "Cooks from all countries prepare a great variety of dishes of all kinds of grains, greens, meats; also oily, sweet and spicy dishes."
- The supplies: "e. g., Suk'hdás rice from Bharáij, Déwzírah rice from Gwáliár, Jinjin rice from Rájórí and Nímlah, g'hí from Hiçár Fírúzah; ducks, water-fowls, and certain vegetables from Kashmír."

**p. 58:**
- "The sheep, goats, berberies, fowls, ducks, &c., are fattened by the cooks; fowls are never kept longer than a month."
- "A place is also told off as a kitchen garden, that there may be a continual supply of fresh greens."
- "The cooks tuck up their sleeves, and the hems of their garments, and hold their hands before their mouths and noses when the food is taken out; the cook and the Bakáwal taste it, after which it is tasted by the Mír Bakáwal, and then put into the dishes. The gold and silver dishes are tied up in red cloths, and those of copper and china in white ones."
- "first, the share of the derwishes is put apart, when his Majesty commences with milk or curds."

**Corrects F-regulars.md B1:**
- "never passes **over** his tongue".
- The hands-before-mouths line is about the cooks **when the food is taken out**, not "cooks and tasters … while the food is carried".
- "fowls are never kept longer than a month" reads cleanly on the page; it is not garbled.
- The page spellings: "Suk'hdás … Bharáij" (errata: Bahráich), "Déwzírah", "Rájórí and Nímlah", "Hiçár Fírúzah".

### Q5c. Ain 24, "Recipes for Dishes", pp. 59–60

**p. 59, the opening:**
> "There are many dishes, but the description is difficult. I shall give some particulars. Cooked victuals may be arranged under three heads, first, such in which no meat is used, called now-a-days çúfiyánah; secondly, such in which meat and rice, &c., are used; thirdly, meats with spices. I shall give ten recipes of each kind."

- s. = sér, d. = dám, m. = misqál.

**Zard birinj:**
> "First, 1. Zard birinj. 10 s. of rice; 5 s. of sugarcandy; 3½ s. of g'hí; raisins, almonds, and pistachios, ½ s. of each; ¼ s. of salt; ⅛ s. of fresh ginger; 1½ dáms saffron, 2½ misqáls of cinnamon. This will make four ordinary dishes."

**Khichri:**
> "3. K'hichri. Rice, split dal, and g'hí 5 s. of each; **⅓** s. salt: this gives seven dishes."

- The salt fraction was checked on the scale=1 image, enlarged and set beside other fractions on the same page (dl-V3/z_glyphs.png).
- Its lower figure is the flat-topped old-style **3**: the same glyph as the "⅓ s. salt" in recipe 5, T'húlí.
- It is clearly different from the **8** of "⅛ s. of fresh ginger" and the **2** of "½ s. salt" in Khushkah.

**Pahit and Ság:**
> "8. Pahit. For ten sérs of dál, or vetches, or gram, or skinned lentils, &c., take 2½ s. g'hí; ½ s. of salt and fresh ginger; 2 m. cuminseed; 1½ m. assafœtida: this yields fifteen dishes. It is mostly eaten with Khushkah. 9. Ság: It is made of spinach, and other greens, and is one of the most pleasant dishes. 10 s. spinach, fennel, &c., 1½ s. g'hí; 1 s. onions; ½ s. fresh ginger; 5½ m. of pepper; ½ m. of cardamums and cloves: this gives six dishes."

**Halwá:**
> "10. Halwá. Flour, sugarcandy, g'hí, 10 s. of each, which will give fifteen dishes; it is eaten in various ways."

**p. 60, the samosa** (the tenth recipe of the second kind, "Secondly"):
> "10. Quṭáb, which the people of Hindústán call sanbúsah. This is made several ways. 10 s. meat; 4 s. flour; 2 s. g'hí; 1 s. onions; ¼ s. fresh ginger; ½ s. salt; 2 d. pepper and coriander seed; cardamum, cuminseed, cloves, 1 d. of each; ¼ s. of summáq. This can be cooked in twenty different ways, and gives four full dishes."

- The page has "sanbúsah". The round-one OCR's "nanbusah" was wrong, as F guessed.
- The filling is meat. The spices include summáq (sumac).

**Corrects F-regulars.md:**
- **B2:** the khichri has **"⅓ s. salt"**, not "½ s. salt".
  - "Hindústán" and "g'hí" carry accents on the page.
  - Zard birinj also has pistachios, ¼ s. salt and ⅛ s. ginger, and makes "four ordinary dishes".
  - The samosa recipe ends "and gives four full dishes".
- **B3** [our calculation, with F's ser ≈ 609 g]:
  - The salt is ⅓ ser ≈ **200 g**, not 300 g.
  - In the 1/20 home version the salt is **10 g**, not 15 g.
  - Everything else stands: 5 ser ≈ 3 kg each of rice, dal and ghee; seven dishes; about 435 g of each per dish.

### Q5d. Chaupar, pp. 303–304

**p. 303, "The game of Chaupar.":**
- "From times of old, the people of Hindústán have been fond of this game. It is played with sixteen pieces of the same shape; but every four of them must have the same colour. The pieces all move in the same direction. The players use three dice. Four of the six sides of each dice are greater than the remaining two, the four long sides being marked with one, two, five, and six dots respectively."
- "…the four rectangles adjoining the sides of the square are each divided into twenty-four equal spaces in three rows, each of eight equal spaces, as shown in figure (XVII)."
- "Each player has four pieces, of which he puts two in the sixth and seventh spaces of the middle row of the parallelogram before him, and the other two in the seventh and eighth spaces of the right row."
- "When arrived at the latter place, he is pukhtah (ripe), and from here, he must throw for each of his pieces the exact number which will carry them to the empty square in the centre of the figure. He is now rasídah, or arrived."
- "A throw consisting of a six, a five, and a one, is called khám (raw)".

**p. 304:**
> "Formerly many grandees took part in this game; there were often as many as two hundred players, and no one was allowed to go home before he had finished sixteen games, which in some cases lasted three months. If any of them lost his patience and got restless, he had to drink a cup of wine."

> "Superficially considered, all this is mere play; but His Majesty has higher aims: he weighs the talents of a man, and teaches kindness."

- "The game of Chandal Mandal. This game was invented by His Majesty. … The number of pieces is sixty-four, and four dice are used … The number of players is sixteen."
- Blochmann's footnote 1 gives the Persian of a passage he could not translate: "which words are not clear to me."

**Corrects F-regulars.md A2:**
- The marathon sentence begins **"Formerly many grandees took part in this game;"**. F's retelling should keep "formerly"; it was past practice when Abu'l-Fazl wrote.
- The page spells it "rasídah".
- The "weighs the talents" sentence opens "Superficially considered, all this is mere play; but His Majesty has higher aims:".
- **For the paper's board drawing,** the Ain itself (p. 303) is a primary source to use alongside Culin. It gives:
  - the 3 × 8 arms;
  - the starting squares;
  - the long dice marked 1, 2, 5 and 6.

---

## Pictures fetched: summary

| Path (in dl-V3/) | Pixels | Two-country | Print verdict |
|---|---|---|---|
| cma_1936.683_full.jpg (chaupar drawing, CC0) | 4704×6909 | passes | any width up to 6 columns. Faint: use 2 columns or more and lift the contrast. **Recommended.** |
| dall_frontis_photo_crop.jpg (Anandibai Joshee, photograph, 1888) | 1618×2286 | passes | 2 columns good; 3 columns acceptable. **Recommended.** |
| dall_0008_frontis_s1.jpg (the whole leaf) | 1649×2854 | passes | as above |
| bur_plVI_fig1.jpg (Adalaj from the north platform) | 1820×1072 | passes | 3 columns |
| bur_plVI_fig2.jpg (across the octagonal well) | 1954×1406 | passes | 3 columns |
| bur_0032_plVI_s1.jpg (the whole Plate VI) | 2500×3342 | passes | 3 columns |
| bur_0148_plXXII_s1.jpg (plan and section) | 2500×1548 | passes | 3 columns. 6 columns is borderline: redraw from the measurements instead. |
| bur_p11_navagraha.jpg (Navagraha frieze) | 1800×479 | passes | a 3-column strip |
| cp_0022_pxxiii_s1.jpg (the 1913 letter as printed) | 1717×2209 | passes | a 2–3-column document image |
| cp_0034_pxxxv_s1.jpg (1729, 1927 printing) | 1734×2225 | passes | a 2–3-column document image (crop) |
| ain_0121_s1.jpg (Ain p. 59, the khichri) | 3000×4832 | passes | a document crop at any width |

---

## Blocked

**None.** No 429, no bot page, no proxy refusal.

Two requests did not give what was wanted:
- **#9**, a 404 caused by my own typo (".jpg2" for ".jp2"). It was redone correctly.
- **#34**, the search-inside on ia801403, https://ia801403.us.archive.org/fulltext/inside.php?item_id=in.ernet.dli.2015.32526&doc=2015.32526.Ain-i-akbari--Vol-1&path=/21/items/in.ernet.dli.2015.32526&q=%22seven%20dishes%22
  - It returned HTTP 200 with a server-side Python traceback in place of results.
  - It was not retried. I used the item's djvu.xml instead.

## Request count

**45 requests**, all to archive.org hosts that the items' own metadata names and the brief allows:
- 44 returned HTTP 200 and 1 returned 404.
- Hosts: ia801003, ia803100, ia800901, archive.org (metadata), ia800100, ia801403.

No WebSearch or WebFetch. Every page image was looked at with Read and zoomed where a quotation or caption depends on it.
