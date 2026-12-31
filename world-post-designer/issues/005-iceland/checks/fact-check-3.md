# Fact check 3 · Issue 005, Iceland (all sixteen pages)

31 December 2026. Checked: the frozen words in `scratchpad/iceland/r2/words/*.mjs` and the proofs beside them, against the sources on disk (`dl-A` to `dl-M`, `r7/egil.txt`) and fact checks 1 and 2. No network was used. Line numbers after a file of ours are lines in the frozen file; paths beginning `dl-` are in `scratchpad/iceland/`.

After the freeze commit 8801647 changed pages 1, 3, 7, 13, 14 and 16. I read those changes too: see "Changed after the freeze".

**Counts: 2 WRONG, 9 STRETCHED (7 of them small), 7 UNCLEAR.**

---

## WRONG

**W1. Page 7, stroke 8 (`p07.mjs` 13): "The four are flogged, and sent to hard labour in Denmark."**
An old mistake come back (fact check 1, page 7, no. 2). The order is turned round. The book says that they were *not* to be punished in Iceland: `dl-D/saga_clean.txt` 5684-5685, p. 219, „var Kambsránsmönnum eigi ætlað að líða hegninguna hjer á landi". They sailed in 1830; the flogging is told after the crossing, in Denmark (6020-6040, pp. 231-232), and the hard labour after that (6041-6046). Still unchanged in the working copy.
→ **"The four are sent to Denmark, flogged, and put to hard labour."**

**W2. `images/CREDITS.md` 23: "n13-swan, -feeding, -lake, -weeping, -thrones | five paintings by Guðmundur Thorsteinsson".**
Page 13 prints six. `n13-prince` (`p13.mjs`, the list of pictures) is in the folder and on the proof, and has no credit.
→ **"n13-swan, -feeding, -lake, -weeping, -prince, -thrones | six paintings by Guðmundur Thorsteinsson"**

---

## STRETCHED

**S1. Page 10, last sentence (`p10.mjs` 17): "She should come out, in pieces, in a few hundred years."**
Point 10-1 of fact check 2, not done. The glaciologist says it only for a glacier that stays as it is: `dl-A/vv-geysir.html` 521, „Það gæti tekið nokkur hundruð ár ef afkoma og hreyfing jökulsins héldust óbreytt … En rýrni jökullinn hratt á næstu áratugum kæmi flakið mun fyrr í ljós, jafnvel á næstu öld" (much sooner, even in the next century). There is room in the column.
→ **"She should come out, in pieces, in a few hundred years, or much sooner if the ice melts fast."**

**S2. Page 3, the photograph (`p03.mjs` 29-30): "Somebody in this picture would not stand still. / It was the horse."**
The horse's head is blurred, but so are two people with buckets on the left, behind the cart. They can be seen in the printed crop (`images/n03-street.jpg`; full scan `dl-M/hw_vesturgata.jpg`). A sharp reader will write in.
→ **"The horse, for one."** (instead of "It was the horse."; the headline may stay)

**S3. Page 7, stroke 8 (`p07.mjs` 13): "The farmer gets back so much silver, it is said, that he falls down under the sack."** (small)
The sack held all his money, and it was the *lesser* coins that weighed: „að geyma alla hina smærri og verðminni peninga, því í þeim voru þyngslin mest; en silfur allt hafði hann heim með sjer" (`dl-D/saga_clean.txt` 4831-4834, p. 186). The silver was what he could carry.
→ **"The farmer gets back so much money, it is said, that he falls down under the sack."**

**S4. Page 7, stroke 3 (`p07.mjs` 8): "there is a hand of its own in it.”"** (small; a cut not marked)
Her sentence goes on: „það er sjerstakt handbragð á honum, og hefi jeg sjeð …" (`saga_clean.txt` 3717-3718, p. 143), and there the scan breaks off. The full stop is ours.
→ **"there is a hand of its own in it …”"**

**S5. Page 14, second story (`p14.mjs` 18): "The poet Egil comes over a ridge in deep snow"** (small)
Point 14-2 of fact check 2, not done, and not among the exceptions in `review-response.md`. After a hungry year "in Iceland" everybody will think that this is Iceland too. He is on the road from Norway to Värmland, now in Sweden (`r7/egil.txt` 9488, "Journey to Vermaland").
→ **"The poet Egil, on the road to Sweden, comes over a ridge in deep snow"**

**S6. Page 16 (`p16.mjs` 32): "Soldiers climbed to her fortress"** (small)
The fortress is the town's: „in arcem Puteolanam ascendimus", we climbed to the fortress of Pozzuoli (`dl-H/petrLat.txt` 28047-28048).
→ **"Soldiers climbed to a fortress"**. The working copy now has "Soldiers climbed a hill to test the strength of one woman": that is right.

**S7. Page 16 (`p16.mjs` 39 and 16): "The English is ours, except in the sagas …" / "Egil’s saga, W. C. Green, 1893, against the Icelandic of 1910."** (small)
On page 14 "He is spewing with all his might, no less than I" and the sick in eyes, nose and mouth are not Green's; he left them out (`r7/egil.txt` 9587-9591). They are our own English from `dl-M/egil_is.html` 11790-11801.
→ line 14 of the list: **"Egil’s saga, W. C. Green, 1893; what he leaves out, from the Icelandic of 1910 in our English."**

**S8. Page 16, picture credits (`p16.mjs` 42): "traced in our three colours"** (small)
The drawing has four tones: ink, red, cream and a grey-beige, #d9d2c4 (`images/n01-man.svg`). The same in `CREDITS.md` 7, "the paper's ink, red and cream".
→ **"traced in our own colours"**; CREDITS: **"the paper's ink, red and cream, with one grey tint"**

**S9. Page 12 (`p12.mjs` 17): "By then it had won sixteenth place outright, people said, to keep."** (small)
„sögðu sumir", *some* said (`dl-B/ruv_hatara.html`, the paragraph on 1988).
→ **"By then it had won sixteenth place outright, some said, to keep."**

---

## UNCLEAR

**U1. Page 6 (`p06.mjs` 17): "That year Marmier brought out his letters from Iceland."**
It follows the farewell ball and the drawing, which belong to 1836, so "that year" reads as 1836, or as the year of the print in Paris. The book is of 1837 (the editor's note, `p06.mjs` line 2; notes G). "In August" two sentences later hangs on the same year.
→ **"In 1837 Marmier brought out his letters from Iceland."**

**U2. Page 10 (`p10.mjs` 16): "A crowd was waiting in Reykjavík. They named it Jökull, Glacier, and sold it …"**
By the grammar the crowd names and sells the aeroplane. It was the airline's men: „Loftleiðamenn gáfu henni nafnið Jökull" (`dl-A/visir-2022.html`).
→ **"A crowd was waiting in Reykjavík. The airline named it Jökull, Glacier, and sold it for a hundred times what it had paid."**

**U3. Pages 8 and 9, stop 3 (`n08-voices.mjs` 9): "In the morning the guest-room was full of sleeping men. The two women took out the window"**
The mother has just been dropped, so which two? The page never says that E. J. Oswald was a woman. And the source has only "the guest-room being full of men" (`dl-F/oswald.txt` 6332-6333).
→ **"In the morning the guest-room was full of men. She and the traveller, a woman too, took out the window"**

**U4. Pages 8 and 9 (`p09.mjs` 11): "1,370 km"**, the largest number on the sheet, is our own sum: a ring of "just over 1,400" kilometres in 1974 (`dl-F/visir2026.txt` 175) less 30. The sum is fair. Nobody is told that it is one, and page 16 does say so for the nights.
→ page 16, 8 and 9, add: **"The 1,370 km: our own sum."**

**U5. Pages 8 and 9, stop 9: the court of 1802, the widow, the marriage, the shop.** No file on disk names Hans Jónatan. The words agree with what the brief gives from Wikipedia. Page 16 names no source for them, only that the reading is ours.
→ page 16, 8 and 9: **"Hans Jónatan: Wikipedia, after Gísli Pálsson’s book. That Henderson’s Jonathan was he is our reading."**

**U6. Page 3 (`p03.mjs` 30): "The photographer, Frederick Howell, drowned in an Icelandic river in 1901."** Not checkable on disk: only "died in 1901" stands in notes F. `before-press.md` gives Wikipedia, from the Shepton Mallet Journal of 19 July 1901. Page 16 does not.
→ page 16, 3, add: **"Howell: Wikipedia."**

**U7. Page 3, working copy only (`poster/p03.mjs` 45): "But he led Iceland’s fight for self-government"**. The sentence about the degree has gone from the text into the headline, and "But" now follows "That September they were married."
→ **"He led Iceland’s fight for self-government, without a gun, and his birthday is the national day."**

---

## Not checkable on disk, known, and kept by the editor
- Page 2: that a man needed a pass (no text of the law read).
- Page 12: 19, 28 and 20 points (from the brief). Only 124 and "4. sæti" are in a file. 19 + 28 + 20 + 0 = 67, and 124 is 1.85 times that: "nearly twice" is right.
- Page 15: gluggaveður. No file has it.

---

## Page by page: what is right

- **1.** Both lines of the pass (`dl-C/ws_passi.html` 503, 511), the four small headlines, and the caption: the library does not say who the man is.
- **2.** The pass sentence by sentence; every cut is marked; the order is the source's; it ends "F.Ch. Valsnöe (l.s)" (516-517). About seven hundred words. The six bills of 1843-44 and the letter of 27 September 1845 (`dl-C/lovs.txt` 21988-22022). Life, trades, three museums, captions.
- **3.** Fiske, "four days"; the hatter: exactly four changes; the bishop, the oath, nine months, the king of Egypt; the aliens, 21.07 and "earthlings and aliens"; the boy's question and the twelve years; six short ones.
- **4, 5.** No old mistake has come back. Spears, every eighth, 1,200, the widow, Livorno, "Come with me", the prince who rides to church, thirty-four bought and twenty-seven home, the gifts.
- **6.** The plate is the great Geysir *and* Strokkur: no. 42, "Eruption simultanée du grand Geysir et du Strockur" (`dl-G/table1.txt` 403), and the picture is that plate. "Between 1838 and 1852" is right for the atlas. 21 April 1837, the names, 240 and 60 francs, the dress, the letter, fifteen weeks.
- **7.** Geirmundsson: shoe, tears, wife (`saga_clean.txt` 3848-3852, 4239). The rod, the chisel mark, "The smiths did not look closely!" (p. 151). Jón Kolbeinsson: butter, mitten, arrest (pp. 160, 165). Hafliði: in her boat (pp. 156-157), taken at the landing, "As this man's captain" (p. 170). Gottsvinsson: leader (p. 168); "attacks somebody in the prison, and is beheaded" is the right wording, since the three stories differ on whom (pp. 242-245). The shoe quotation, word for word up to the cut. The permit (p. 234). "In her late sixties": born 1777, May 1845, so 67 or 68. The whip and the guide on foot (`dl-D/pfeiffer.txt` 1696-1705).
- **8, 9.** All nine stops against Henderson, Oswald, heimaslod.is and nat.is, except as above. 30 km; 1967, 1974, 904 metres, 1,300 hot dogs (`dl-F/fr2026-3.txt` 374), seventeen days (`dl-F/fr727.txt` 950-968). "By the only road there was" is right for 1967 to 1974.
- **10.** The order of events; 29 days covers both diggings and the way down off the ice; the airline's men dig; the drums mark where the aeroplane must be in the air; "that kept the crew from freezing" (`dl-A/asr.txt` 3103, 3151); the airmen brought down too (3158); two and a half kilometres: "just over a quarter" of ten; 75,000 is 107 times 700; "The Hippie Carrier" is TIME's headline.
- **11.** All of it. Shovels, concrete, dynamite; midnight "by one account" (the Grapevine; the Lund thesis has a sunny night); 57 metres; 113 and 65; fines never collected; three men; the quotation is whole at last; the act of 1974; the empty hall.
- **12.** 287 songs, the smile, both headlines, the operation, sixteenth of twenty, last in 1989, fourth in 1990.
- **13.** The tale has lost nothing: compared by script with the text that fact check 2 read, and by eye with the book (`dl-C/dimma_ocr.txt`). The one change is the last rhyme, as check 2 asked. Introduction and foot are right; six story pictures, each over its own part.
- **14.** Njáls saga against Dasent, I, 149-156 and 244-246: every step and all three quotations. Egil: curds, daughter, verse, blow, horns, shoulders, eyes, nose and mouth, beard, eye; "spat in his face" is Green's. The nights: I ran the script in a folder of my own; the table agrees with check 2 and the drawing is the printed one. Last black, 18 to 19 May, 00:57 to 01:51.
- **15.** A script over all names and boots finds exactly **one** answer, the printed one. Without "Björn is older than Einar" there would be two, so the clue is needed. The drawing fits: C longest, D patched, E smallest. The boy has his great-grandfather's name. Five second names on the door. Seven of the eight words are in the sources; the eighth is gluggaveður.
- **16.** 44170, 1926, both wives, "are hopelessly confused" (`dl-H/trove1927.html`), Milan "about" half past four, 21 June 1630. The list fits the pages except as above. Small: "the votes of 1980" (13) names no source.

**Pages against each other:** no contradiction left. **Quotation marks:** none round words nobody wrote. **Cuts not marked:** S4 only. **English:** U2 and U7 only.

## Changed after the freeze (`poster/`, commit 8801647)
Right: "The slavers kept the priest’s family, and sent him home for the money"; "Change four words"; "9.07 pm"; "She waited twelve years for a student who never took his degree"; the boy's question, now quoted (`dl-B/vv_jon.html`); "The princess in this fairy tale grew up to work in a bookshop"; "The last dark night ends on 19 May" (with its caption, which says what dark means); "Soldiers climbed a hill". To mend: U7. **W1 still stands in the working copy.**
