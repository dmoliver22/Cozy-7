# Fact check 1b · pages 8, 9 (the map, ten stories), 12, 13 · Issue 011 Australia

Read against the sources on disk; no network. Words: `r1/words/`; proofs: `r1/proofs/`. All `dl-…` paths are under `/tmp/claude-0/s/504754327388/scratchpad/australia/`. Line numbers are lines of the downloaded text file.
**WRONG 5 · STRETCHED 16 · UNCLEAR 9**

## WRONG (must be changed)

**W1 · p. 9, story 6.** "A boy had stolen fire from her, and she never caught him."
She did catch him. Petrie 1904, pp. 134-135 (`dl-Q/petrie.txt` 9379-9412): he "took just one [firestick] from the fire"; she "followed and picked him out from amongst the lot, and, shoving him into a huge dilly, so carried him back again". He then got free and left her to drift in a canoe. Petrie says "a young fellow", not a boy.
→ "A young man took fire from her. She caught him, but he got away."

**W2 · p. 8, text.** "Then the ice melted, and the sea took all the land that is red on this map."
Red is everything less than 200 m deep (our own note at the foot; `art/k08_map.py`). The sea stood "more than a hundred metres lower" (our first sentence; notes H: 120 to 130 m). The red between about 130 m and 200 m was never dry. Notes H give the safe wording: "Most of it was dry".
→ "Then the ice melted, and the sea took most of what is red on this map."

**W3 · p. 9, story 4.** "He lay down in the sea at Mer and sneezed out two islands."
Not in the sea. Library page (`dl-Q/slqretold.html` 618-632): "Gelam went to stay at Mer. He laid facing the Naiger wind … he buried himself into the ground until he couldn't move … and he sneezed, two seeds came out of his nose … which is the two Islands".
→ "He lay down on Mer, the wind tickled his nose, and he sneezed out two islands."

**W4 · p. 13, red box.** "Then the two families made an opera about it."
Ganter: "a trepang opera scripted by theatre director Andrish Saint-Clare", played by "six actors and musicians from Sulawesi and ten artists from Galiwin'ku" (`dl-R/latrobe89.txt` 512-520; `dl-D/machh.txt` 6143-6152). Blair and Hall: "developed with input from both Aboriginal and Makassar-based artists and musicians" (`machh.txt` 13727). Mansyur took part; no source says that the families made it.
→ "Then artists from both shores made an opera about it."

**W5 · p. 9, the map itself.** A white patch (about 7 x 10 mm) in the red, just south-east of number 10, says "deeper than 200 m" off the Coorong.
It is a hole in the one Natural Earth file (138.8-139.55 E, 36.0-36.8 S; 40.1 mm² on the sheet). Natural Earth's other file, `dl-H/ob_aus.png`, shows the ordinary shelf tone there (129,182,218, the same as Bass Strait; deep sea is 109,159,197). `k08_map.py` closes holes up to 30 mm², so this one slipped through.
→ in `k08_map.py`, `Polygon(h).area > 30` → `> 45`, and draw both sheets again.

## STRETCHED

**S1 · p. 8, heading.** "Can a story last that long?" … "think so." The only time named on the page is twenty thousand years. Nunn and Reid's own title says "More than 7000 Years Ago", and their range is 7250 to 13 070 years (notes H). → "Can a story last 7,000 years?"

**S2 · p. 8.** "Other scholars answer that nobody can prove it." The doubter named in the notes (Henige) wrote in 2009, before their paper of 2016, so he did not answer it. → "Other scholars say that nobody can prove it."

**S3 · p. 8.** "Ask the peoples who live round the coast how it happened, and they will tell you whose fault it was." Story 6 blames nobody, in 2 the sea goes away, 4 and 8 tell of islands, and 7 does not say that it was the sea. → "Ask the peoples who live round the coast, and some of them will tell you whose fault it was."

**S4 · p. 9, story 2.** "A woman was so angry with her neighbour that she threw the hot stones from her oven into the sea and told it to go." Spencer 1914, pp. 323-324 (`dl-Q/spencer14.txt` 21540-21570) gives no such cause: she struck the neighbour and sent her away; then, alone, she threw the stones. → "A woman quarrelled with her neighbour and drove her away. Then she threw the hot stones from her oven into the sea and told it to go."

**S5 · p. 9, story 3.** "Thunder, who makes people," Roth: "In the beginning men and women used to be made by Thunder" (`dl-Q/rothnq.txt` 17500). → "Thunder, who made people then,"

**S6 · p. 9, story 5, place.** "Fitzroy Island. Yidinji". Meringie Fourmile's text names no island; the page says only "Yidinji Country" and "the Great Barrier Reef" (`dl-H/sea2.html` 9-13). No file on disk puts the telling at Fitzroy Island, and notes H give that place to "Yidinji / Gunggandji". → "Great Barrier Reef. Yidinji"

**S7 · p. 9, story 5.** "People once walked where the reef is … As told by Meringie Fourmile". That sentence is the museum's introduction ("when people once walked on the Great Barrier Reef"). In Fourmile's own words the hunter and his wife are in a canoe "out on the reef". → begin "People once walked where the reef is, the Yidinji Dancers say. A hunter in a canoe saw a shadow in the water and speared it." and end "As told by Meringie Fourmile."

**S8 · p. 9, story 6, title.** "Nobody will say" sounds like a refusal. Petrie only records that "long ago there was no passage at all, but the two islands were one" (7661). → "Nobody is blamed"

**S9 · p. 9, story 10.** "Ngurunderi's two wives left him. He followed them until he was tired". The cut leaves out why they ran again. Meyer: "At length he found his two wives at Toppong. After beating them they endeavoured again to escape. Now tired of pursuing them, he ordered the sea to flow and drown them" (`dl-H/nativesa.txt` 15371-15374). → "Ngurunderi's two wives left him. He found them and beat them, and they ran again. So he ordered the sea to drown them. They are rocks now. You can see them at low water."

**S10 · p. 9, number 10 on the map.** The dot stands at 138.3 E, 35.75 S, in the strait beside Kangaroo Island. That is the 20th-century version of the story, which our source does not have (notes H). Encounter Bay is about 138.7 E, 35.6 S. → `ngurunderi=(138.7, -35.6)` in `k08_map.py` and `10: [392.4, 329.6]` in `map-stops.mjs` (4.5 mm to the right).

**S11 · p. 12.** "Nobody was allowed to make puns when Kaawirn Kuunawarn was in the room. The room was in the west of Victoria". Dawson mentions no room (preface pp. iii-iv, `dl-P/dawson.txt` 2764-2785). As a figure of speech the first is fine; the second makes it a fact. → "This was in the west of Victoria, in the years before 1881."

**S12 · p. 12.** "a book of the old languages". They were being spoken at that table. Dawson: "The Languages and Customs of Several Tribes". → "a book of the languages of that country"

**S13 · p. 13, headline.** "At 81 she asked a newspaper to find her brothers and sisters across the sea." Cleland: she "appealed … through the Northern Territory News for contact with her Australian relatives" (`dl-R/cleland.txt` 2970-2972). The one she asked to *find* them was Peter Spillett, and it was "her Aboriginal family" (`dl-D/indmob.txt` 16728-16731). → "At 81 she asked through a newspaper / for news of her family across the sea."

**S14 · p. 13, red box.** "A scholar who was there wrote that the sailors were welcomed “as if they were coming home after a long absence”." The quotation is exact (McIntosh, `dl-D/machh.txt` 7919-7923), but he stood on the beach at **Elcho Island**. Mansyur and Matjuwi met at the first landing, at Gove (Spillett, `dl-D/spillett.txt` 2800-2830). The page makes one beach of two. → "At Elcho Island, the next stop, a scholar saw the sailors welcomed “as if they were coming home after a long absence”."

**S15 · p. 13.** "In 1997 they performed it near Makassar". The source of the 9,000 says "staged **in** Makassar" (`machh.txt` 6148); Blair and Hall too (13727 ff.). Only Cleland names the neighbouring town Gowa, for the anniversary. → "in Makassar". Also "as the boats **always** used to": Ganter has "like olden times". → "as the boats used to".

**S16 · p. 1 (not my page; clashes with p. 12).** "Why would the old chief allow no puns? Page 12". Page 12 says "Dawson does not say why". → "The old chief allowed no puns. Page 12"

## UNCLEAR

**U1 · pp. 8-9. Who told, and who wrote it down.** Only stories 4 and 5 say so. A reader will take the other eight for tellings of today. The foot note on p. 8 has room. → add: "Stories 1, 2, 3, 6, 7, 9 and 10 were printed between 1842 and 1914 by white authors who did not name the teller. Story 8 comes from a white official's notes of the 1830s."
**U2 · p. 9, story 6.** "these two islands": which? → "Old people said that Moreton and Stradbroke Islands were once one."
**U3 · p. 9, story 8.** Nothing says why it stands at Cox Bight. The source does: "When Moinee died, he was turned into a stone found at Cox Bight" (`dl-Q/tas.txt` 396-401). → "… and Moinee fell out of the sky. He is a stone at Cox Bight now."
**U4 · p. 8, top line.** "Ten answers, in order as you sail round" is not good English. → "Ten answers, in the order you would sail past them"
**U5 · p. 12, caption.** "One mark for each person." can be taken for the chief's own stick. → "Our drawing: one mark for each person."
**U6 · p. 12. A living people.** "By 1881 there were four", with no word about today, can read as the end of the people. Dawson speaks only of those at that one meeting, some 45 years before. Add, when confirmed: "The Kirrae Whurrong are there today." Nothing on disk proves it (notes P name the Framlingham Aboriginal Trust from memory only).
**U7 · p. 13, opening.** The page never says that Arnhem Land is in the north of Australia, that the wives were Aboriginal, or who the Yolngu are. → "… came every year from Makassar, now in Indonesia, to Arnhem Land in the north of Australia." and "Some of them married Yolngu women, of the people who live there."
**U8 · p. 13, red box.** "On the beach was Matjuwi, his great-grandson": whose? → "Matjuwi, the captain's great-grandson"
**U9 · p. 13, "1927".** "She could still name two of them." She did so in 1985, not in 1927 (Ganter). → "At 81 she could still name two of them." Also missing: Peter Spillett of the museum in Darwin, who did find the family (Ganter: "which he did"). If there is room in "1986": "A museum man, Peter Spillett, found her family."

## Quotations, one by one
| Page | Printed | Original | Verdict |
|---|---|---|---|
| 8, no. 1 | "the ground split asunder with a great noise" | Moore 1842, `dl-H/moore.txt` 21922: "burned with such intensity that the ground split asunder with a great noise" | exact |
| 9, headline | "Go back long way, salt water." | Spencer p. 324, line 21564: "aworkai breikul kadjira, go back long way salt water" | words exact; comma, capital and stop are ours; the English is Spencer's rendering |
| 9, no. 7 | "a great flood" | Smyth 1878, I, p. 478, `dl-H/smyth1.txt` 35506: "There was a great flood" | exact |
| 9, no. 9 | "returned no more to its former bed" | Smith 1880, p. 23, `dl-H/booandik.txt` 3944: "It returned no more to its former bed" | exact |
| 12 | "the sedate old chief, Kaawirn Kuunawarn, at once reproved the wag" | `dl-P/dawson.txt` 2778, goes on "and restored order" | exact, honest cut |
| 12 | "there are only four individuals now alive" | line 6350, goes on "viz," and four names | exact, honest cut |
| 13 | "I cannot believe it is really true," | `dl-D/indmob.txt` 16808, goes on "but for prudential reasons, now send only one prow" | exact, honest cut |
| 13 | "would remember each other" | 16878: "as a sign that each had an agreement and were friends and would remember each other" | exact |
| 13 | "as if they were coming home after a long absence" | `dl-D/machh.txt` 7922 | exact; wrong beach, see S14 |

## Places on the map, worked out again with the script's own projection (sheet mm)
1 Wadjemup 32.0 S 115.5 E → 153.9, 297.9: right. 2 East Alligator 12.3 S 133.0 E → 332.9, 39.8: printed 5.6 mm (50 km) further east to clear the fold; acceptable. 3 Pennefather → 440.1, 41.8: right. 4 Mer → 470.9, 16.0: right. 5 Fitzroy Island → 487.1, 103.0: right for that island, but see S6. 6 South Passage → 554.9, 242.2: right. 7 Port Albert → 468.6, 372.6: right. 8 Cox Bight → 458.5, 430.2: printed 2.7 mm (24 km) north; acceptable. 9 Port MacDonnell → 410.8, 360.6: right. 10: see S10. The order 1 to 10 is one clean voyage round the coast, clockwise from Perth.

## What I checked and found right
- **Page 8:** story 1 (the trees grew on the ground between the islands and the mainland; our short form is fair); the professions of Nunn and Reid and "21 places" agree with notes H; the caption on the red.
- **Page 9:** story 2's snake and dry plains; all of story 3 but S5; story 4's fat and lean birds, ghost, flight, Father Elimo Tapim of Mer; story 5's shadow, spear, wings and waves; story 6's sandbar of bones; story 7 whole; story 8 whole (tail, no knee joints, the brother, the fight, "cast from the sky", rivers and islands "said" to be his); story 9 whole; the rocks at low water in story 10. Names of peoples: Noongar, Gaagudju (Spencer's "Kakadu"), Meriam, Yidinji, Gunaikurnai, Palawa (the paper itself uses it), Boandik and Ngarrindjeri fit their sources. "Quandamooka" is not in Petrie, who says only "the old natives"; it is the modern name from the notes.
- **Page 12:** the daughter, the shared questions, every word approved, several years, four dialects besides English; very young chief, three other tribes, swamp on the Hopkins, circle, hand, *munya*, one notch one person, a thousand as Dawson's reckoning, a copy made by the chief; "considerably over sixty"; just before the white occupation; four alive, he among them. The frontispiece says "KAAWIRN KUUNAWARN (HISSING SWAN), Chief of the Kirræ Wuurong": our spelling is his. The puns are nowhere given. **The drawing: 1,000 marks counted, 996 red and 4 cream, none lying on another.** The photograph is above, as the caption says.
- **Page 13:** more than a century (about 1780 to 1907); sea cucumbers for China; one boat in the season 1906-07, under Husein; the gifts; 1927 (ADB: 1845-1927); born 1904, 81 in 1985; ten other children, two names; students in 1986, words and names like their own; "Mangatharra"; Mansyur as grandson and Matjuwi as great-grandson follow Spillett, who was aboard (Ganter calls Mansyur a great-grandson); rice; 9,000 (Ganter alone). The picture is the middle of Westall's sheet; the shore in front is cut off, and the caption does not claim the whole.
- **The notice** on people who have died is on page 1.

## Could not be checked on disk
- Nunn and Reid: the 21 places, the years and both doubters stand in notes H from search summaries only. Neither the paper nor Henige is on disk.
- "More than a hundred metres lower" and the walk from Tasmania to New Guinea: notes H give them from memory as textbook matter. They agree with what I know, but no file here proves them.
- "1803" for Westall's drawing: no catalogue page on disk, but Flinders met the boats in those islands in 1803 with Westall aboard (`machh.txt`, chs 5 and 12).
- One source (Ganter, *La Trobe*, `latrobe89.txt` 465) reports that Husein abducted a wife of his "friend" Dayngmangu; another says she was given. "Friend" is in the Yolngu account, so it may stand, but the editor should know.
