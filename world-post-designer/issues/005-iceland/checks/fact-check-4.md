# Fact check 4 · Issue 005, Iceland (what changed after the second review)

31 December 2026. Checked: the frozen words in `scratchpad/iceland/r4/words/*.mjs` and the proofs beside them, against the sources on disk. No network was used. A number after one of our files is a line in the frozen file; paths beginning `dl-` are in `scratchpad/iceland/`.

While I read, the working copy moved on (commit c671921 and before). I read those changes too: see "Changed after the freeze". None of them touches a point below.

**Counts: 4 WRONG, 8 STRETCHED (5 of them small), 4 UNCLEAR.**

---

## WRONG

**W1. Page 7, stroke 5 (`p07.mjs` 10): "Two other smiths have studied the iron rod, and are not sure."**
They were sure, and against him. `dl-D/saga_clean.txt` 3843-3847, p. 148: „Þóttust þeir eigi betur sjá, en sömu hamarsför væri á öllum teinunum", as far as they could see the same hammer had marked all the rods. What they missed was the mark of the anvil, and that is her triumph.
→ **"Two other smiths have studied the iron rod, and seen only hammer marks like his."**

**W2. Page 5, the box of gifts (`p05.mjs` 4): "Italy | A bed, from an old widow. Five dollars in small coins, from merchants".**
The widow did not live in Italy. `dl-E/olafur1852.txt` 1040-1042, p. 33: „nú vorum við komnir inn í Þýskaland, svo sem eina bæjarleið, og fengum náttstað hjá gamalli ekkju"; the Danish print says the same (`dl-E/dk.txt` 1060-1064, p. 40). The money came first, in Livorno (1026, p. 32).
→ heading **"Livorno, and the road north"**, text **"Five dollars in small coins, from merchants. A bed, from an old widow"**

**W3. Page 2, the pass (`p02.mjs` 19): "modesty and frankness. He is loved by every man, of whatever rank, as is right."**
A cut that is not marked, on a page that says "The dots stand for what we left out". `dl-C/ws_passi.html` 503: „hógværð og hreinskilni, greiði og gjafmildi og fl. Fyrir þessar dyggðir og listir, sem hann er útbúinn með … þá er hann elskaður af hverjum manni".
→ **"modesty and frankness … He is loved by every man, of whatever rank, as is right."**

**W4. Page 2, the pass (`p02.mjs` 20): "to go as fast and as slowly about the country as he pleases."**
The same. The sentence goes on for many lines: 509, „sem honum þóknast, á þessu tímabili, sem hér er fyr frásagt í passanum …".
→ **"as he pleases …"**

---

## STRETCHED

**S1. Page 2 (`p02.mjs` 26): "Where the seal should be he put two letters, as a copying clerk does: here was the seal."**
The "(l.s)" stands in the print of 1849 (`dl-C/ws_passi.html` 517). No file says that Sölvi wrote it; it may be the printer's, or the court's copy.
→ **"Where the seal should be, the print of 1849 has two letters, as a clerk’s copy does: here was the seal."**

**S2. Page 6 (`p06.mjs` 14): "The farewell ball for the whole expedition cost 240."**
The other way about: the French gave it to the ladies of the town. `dl-G/v7.clean.txt` 4759-4760, „Nous avons promis aux dames de leur donner un bal avant notre départ"; 4779-4781, „bal que nous donnons, le soir même, aux dames de la ville"; 4823-4825, „notre bal, qui monte à deux cent quarante francs".
→ **"The farewell ball that the French gave the town cost 240."**

**S3. Page 12 (`p12.mjs` 14): "In 1988 it promised that this time would be better. By then it had won sixteenth place outright, some said, to keep."**
The order is turned round. When it promised, it had come sixteenth twice. The joke was made after the third time: `dl-B/ruv_hatara.html`, under 1988, „Að keppni lokinni sögðu sumir að Íslendingar hefðu unnið sextánda sætið til eignar með því að hafna í því þriðja árið í röð".
→ **"In 1988 it promised that this time would be better. Afterwards, some said, it had won sixteenth place outright, to keep."**

**S4. Page 6 (`p06.mjs` 14), small: "sold it to the expedition’s doctor".**
Robert was a doctor of medicine („docteur en médecine … ce naturaliste", `dl-G/v6.clean.txt` 404-406), but he went as its geologist: „le docteur Robert, géologue" (`dl-G/v0.clean.txt` 566-567). The surgeon of the expedition was Gaimard (`v6` 302-305), and Robert himself writes of „notre docteur" as another man (8189).
→ **"sold it to the expedition’s geologist"**

**S5. Page 2 (`p02.mjs` 30), small: "He signed them with other men’s names added to his own."**
"Them" is the pictures. The names stand on the cover of a notebook (page 2, top left; notes C, no. 14). No file on disk shows or tells of a picture signed so.
→ **"He added other men’s names to his own."**

**S6. Page 3 (`p03.mjs` 25), small: "one of the verses was about another hatter".**
An old point come back (fact check 1, page 3, no. 8). The bishop does not say whom the verse was about: `dl-G/safn5.clean.txt` 6561, „Hann orti Hattamakara-vísuna og var stefnt fyrir". Pétur was himself a hatter.
→ **"one of the verses was about a hatter, another one, it seems."**

**S7. Pages 8 and 9, stop 3 (`n08-voices.mjs` 9), small: "Some years later a company wanted the falls for a power station."**
"Later" than the photograph of about 1900 is not in the sources. `dl-M/sig2.html` (Vísir 2013): „um aldamótin 1900"; `dl-M/sig3.html` (nat.is): "Early in the 20th century".
→ **"In those years a company wanted the falls for a power station."**

**S8. Page 16, Pictures (`p16.mjs` 42), small: "Page 1 is his picture, traced in our own colours."**
So is the lettering on page 2: green on blue in the original (`dl-C/lbs_solvi_1.jpg`), red on page 2, and traced (`images/CREDITS.md`, row n02-name).
→ **"Page 1 and the lettering on page 2 are traced in our own colours."**

---

## UNCLEAR

**U1. Page 2, under the picture (`p02.mjs` 34): "He drew the man on our front page too."** It reads as if there were two men. It is the same picture.
→ **"The man on our front page, in his own colours. National Library of Iceland"**

**U2. Page 11 (`p11.mjs` 15): "An American Dakota landed beside them on skis".** The files say only that it came down on the same glacier to fetch them (`dl-A/trove1.html`; `dl-A/visir-2022.html`: on Bárðarbunga). None says how near.
→ **"An American Dakota landed on the ice on skis to fetch them, and there it stuck."**

**U3. Page 16, Pictures: "3, 8: Fiske’s Chess in Iceland, 1905; F. W. W. Howell, courtesy of Cornell University Library."** Page 8 has nothing from Fiske's book.
→ **"3: Fiske’s Chess in Iceland, 1905. 3, 8: F. W. W. Howell, courtesy of Cornell University Library."**

**U4. `images/CREDITS.md`, row n08-brattholt: "no known copyright restrictions", in quotation marks.** The record says "no known U.S. copyright restrictions" (`dl-M/4558947206_771e288d5a_o.json`), as the row for page 3 has it. Its accession number is 1923.2.44; the note at the top of `n08-voices.mjs` says "1923.1" (not printed).
→ **"no known U.S. copyright restrictions"**, and add **"accession 1923.2.44"**

---

## Changed after the freeze

- **2, headline**, "His passport says he can cartwheel faster than a horse can run.": fair to „borið langt af" (`ws_passi.html` 501).
- **3**, "Summoned for a rude rhyme, he changed four words and went home.": right; the case was dropped (`safn5.clean.txt` 6568-6574). "17 June": right (`dl-B/vv_jon.html`). "Now all Iceland gets his birthday off": no file on disk says that the national day is a day off. I believe it, but could not check it here.
- **6**, "The maid called her baby Xavier, after a Frenchman who had already sailed home.": right. **12**, headline: right.
- **13**, headline and the new order of the introduction: right. "Helga kept the book" is not said in so many words; the sources have the gift of 1921 and the printing of 1942 through her.
- **7**: only the breaking of words changed.

---

## Not to be checked on disk

- Page 2: that a man needed a pass from the sheriff to walk about Iceland.
- Page 3: 1833 as the year of Jón's sailing and engagement (notes B only, from a search).
- Page 7: the two names. Page 144 is missing in the scan; pp. 150-153 show that Sigurður Gottsvinsson was one.

---

## Page by page: what is right

- **1.** The four small lines, the line under the headline, the foot note, and page numbers 4, 7, 10 and 12.
- **2.** The rest of the pass and its order, date, name and length (seven hundred words); the six bills; the sentences, three years in Copenhagen; death and age.
- **3.** Fiske; both rhymes; the oath, the nine months, the judges and the king of Egypt; the twelve years, September 1845, nine days; the aliens; Howell and his source.
- **4.** The talk in the cave, marked as hearsay; "more than thirty", 240, the spears, the captain's two and the ruler's eighth, 20 September. No old mistake has come back.
- **5.** The lions' water, Livorno, "Let Luther help you", the woman and the German, sixteen weeks and a day, the angel, 6 July; 34, 500, 60, 27 and 1637; Tunis; the pass; all other gifts.
- **6.** 21 April 1837, "she said", the letter of August with its "etc.", fifteen weeks, sixty francs, the name under the print, the letters of 1837, no answer found, the caption.
- **7.** The robbery; the shoe and its dots; whom she feared and what she said (`saga_clean.txt` 3773, „að drepa mig"); foot, tears and wife; the mark of the anvil and "The smiths did not look closely!"; mitten and butter; the beach; the order at the end; the beheading for an attack in prison; the permit; how the book was made; Pfeiffer.
- **8, 9.** All nine stops, their quotations, and their order: it is truly the driving order, clockwise from Núpsstaður. Hans Jónatan ("surely" here and "our reading" on page 16 agree); minus 38 in January 1918; 1967, 904 m, 14 July 1974, 1,300 hot dogs, seventeen days. The reference to page 4 is right.
- **10.** Everything. The new order makes no new claim. Geirsson's words are whole and exact.
- **11.** "6 people … All lived"; six metres (Vísir; TIME has 18 feet); 29 days; $700 and $75,000. Dug out twice: no file on disk gives a reason, so "Nobody says why" holds. The drawing is to scale and agrees with the words.
- **12.** The juror, the headlines (no false order is claimed), the surgery, 287 songs, sixth, sixteenth of twenty, last in 1989, fourth in 1990.
- **13.** The tale is whole against the book of 1942: nothing lost, nothing gained. Muggur in 1919; the cargo ship; the bookshop; Pétur the model, and fourth of four in 1980.
- **14.** The talk about the bowstring is fair, plain English of both Icelandic prints (`dl-E/njala1894.html`, `dl-M/njal_is.html` 3131-3147). "He wounds eight more men" is „særir nú aðra átta menn". Egil's dinner is right, and so is Green's "spat in his face" (`r7/egil.txt` 9590-9591).
- **15.** Solved by hand and by a small program: exactly one answer, the printed one. "An hour later there were six of us" fits.
- **16.** Page numbers are right after the swap (10 the dam, 11 the aeroplane), and the sources fit the pages. The other picture credits agree with `images/CREDITS.md`.
