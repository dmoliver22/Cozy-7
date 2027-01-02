# Fact check of the changes r3 → r4 · Issue 012 Ethiopia
Checked: every changed or new printed string (own word diff r3/words against r4/words, plus work/changes.txt), against the sources on disk and the proofs in r4/proofs. The live poster folder is the same as r4/words. Base of all paths: /tmp/claude-0/s/504754327388/scratchpad/ethiopia/. No network. My two small scripts are r4/fc/geb.py (the game) and r4/fc/sky.py (Venus).
**Counts: WRONG 1, STRETCHED 4, UNCLEAR 11.**

## WRONG
**W1. p5, caption under the red quotation: "From a missionary’s report of 1881. It must mean him."**
It was not a missionary. Clark 1904, p. 78 (dl-Z/clark1904.txt, search "Brooke Deedes"): "what was written by the Rev. Brooke Deedes, chaplain of the Bishop of Calcutta …, when the Metropolitan visited Batala with the Bishop of Lahore … in November, 1881". The mistake comes from our notes (B, line 199); until now the page said only "a report of 1881".
-> "A bishop’s chaplain on a boy in an Indian school, 1881. It must be him." (71 characters for 54; still two lines)

## STRETCHED
**S1. p5, the red quotation ends "… to be made the / soldiers’ pet”".** Every printed word is exact (Clark pp. 78-79), but the sentence goes on: "soldiers’ pet, and then to find a home at Batala". In running text the cut was small. Now it is the largest line in the column, and the lost half is the kind half.
-> last line: "soldiers’ pet …”" (W1's caption then tells of the school)

**S2. p11, the long quotation, with p16 "11: Budge, 1928;".** Budge III p. 876 (dl-Z/saints.txt) has "the king (died A.D. 1344) was so deeply absorbed [in listening to] his voice". The date is cut and the brackets are gone without a sign. Page 16 said so until now ("his date for the king left out"); the polishing took that out, so the cut is now declared nowhere. It was S7 in r2/fact-last-B.md.
-> p11, credit line: "From the Book of the Saints, in the English of 1928, one date left out" (about 135 mm in a box of 150 mm)

**S3. p16, "12: … press reports. 13: … reports of the vote of 2024, seen only through a search."** The new words say it for 13 only, so the reader must think that we read the press reports for 12. We did not: Hirut’s archive, her age, Canada and 1990 are "search summaries only" (notes Q, page 12), and so are the feasts on page 14 (notes Q).
-> "12: hearings of the US Senate, 2007 and 2009; Wikipedia; press reports. 13: results tables; Wikipedia; AFP, 2008; reports of the vote of 2024. 14: Bruce; Pearce; Wikipedia, for the dishes; the sky is our own calculation. 15: Cohen, 1911; Cerulli. Press reports and feasts: seen only through a search." (26 characters more; the last line of that paragraph is a third empty, and there is room for one line more)

**S4. p7, caption: "Araya’s face above is drawn from this photograph".** The origins are right (art/e06_wire.py: his from Heruy’s scan 163, hers from Costantino fig. 3, Asahi, 20 January 1934). But the face above this caption is Masako’s. Araya’s is on page 6.
-> "Araya’s drawn face is from this photograph, Masako’s from a newspaper of 1934."

## UNCLEAR (none must be changed)
U1. p5, "They are in the third window of this one." Right from the top (1 one roll, 2 two rolls, 3 the coins, 4 to 6 rolls). The note stands at the foot of the page, and from below it is the fourth. -> "They are in the third window of this one, from the top."
U2. p5, "as an orphan baby", now large and red, beside "How they lost him, nobody knows" and an uncle who is found. Nothing says that his parents were dead (notes B, line 199). W1's caption at least says whose words they are.
U3. p4, “Suppose it should be me, your own wife.” Bruce p. 606, printed just above it, has no comma: "suppose it should be me your own wife". Same words, same sense. If the two should agree: “Suppose it should be me your own wife.”
U4. p2, "It has the story in it." True. That the sister, the tree and the spear through her side come from another copy now stands only on page 16, as "Budge, 1930, for some details". -> p16: "Budge, 1930, for details from another copy."
U5. p2, "This one is only 1.2 metres long." Without "We do not know why", straight after "as long as its owner was tall", it hints at a very small woman; the editor’s own comment forbids that. -> "This one is 1.2 metres long."
U6. p6, "Some wrote in blood." True (Costantino n. 41). But the note cites the Yomiuri of 20 January 1934, the same morning on which another paper printed her face, so "Then the post came" is a little too neat for these letters. Costantino puts them together as we do. Can stand.
U7. p8, story 4, "The Baro river. The Anywaa live on both sides of the border". True (notes H, line 116), but the caption no longer says that it is their story; only page 9 does. -> "The Baro river. The Anywaa, on both sides of the border, tell it" goes too far (Seligman p. 109 collected in Sudan); better "The Baro river. An Anywaa story; they live on both sides of the border".
U8. p14, “The greater the man would seem to be …” has lost its speaker, now that "and wrote it down" is gone. -> "James Bruce, from page 4, sat at their tables about 1770 and wrote it down." (shorter than now)
U9. p14, "Venus is the bright one low in the west or south-west". Right for Europe (London, 40 minutes after sunset: 14 degrees high on 29 December, 22 on 20 January). In Addis Ababa it stands 24 to 29 degrees high. -> leave out "low".
U10. p15, rule 4, "any other hole that had beans in it": a marked hole has beans too, and there rule 6 holds. -> "4. Did it fall in any other unmarked hole with beans in it?"
U11. p16, "We have not read Krestos Samra’s Life, only others on it, Wikipedia among them." Short to the point of stumbling. -> "We have not read Krestos Samra’s Life, only what others say, Wikipedia among them."

## CHANGED, CHECKED AND RIGHT
- **p1**: only sizes. The three lines agree with pages 4, 6 and 8.
- **p2**: the red lines and the joins; the two marks stand on the middle piece at the lines of Walatta Mikael and Walatta Hanna Tekku.
- **p3**: seven items counted. Buh: Le Roux pp. 171-172 ("J’envoie mes lettres à la côte par un de nos Issas, Buh … tout seul … nouée dans un coin de la couverture"); the next camp is dated 30 January 1901.
- **p4** (Bruce pp. 597-607, dl-Z/bruce2.txt): "harboured it in his breast without communicating it to any one" = "The king said nothing"; "perhaps in the palace"; the queen laughs; "was killing" is right, he stopped only after this talk. Baptismal name: Guidi (dl-I/g1.txt, lines 8413 and 9089) "fut appelée, au baptême, Walatta Giyorgis". The church: Guidi, line 9086, "l’église de Dabra Sahay"; line 8737, "Est-ce que Dabra Sahay a pris feu?"; 380 mirrors, people ill. The English of the name: Bruce III p. 381, "Debra Tzai, or the Mountain of the Sun". Bruce uses it of the hill above, the chronicle of the church: the sentence holds.
- **p5**: "The king was Emperor Tewodros" joins up; missionaries; folio 1866 to 1935.
- **p6, p7** (dl-E/ora_c.txt): telegram 19 January, face and telegram together in the Asahi of 20 January, dozens of letters a day, nurse, maid, bodyguard, silk, azuki beans, dolls, Bible, 21, four years with others, her family against it: right, and the new order reads well. 1975: "he and his second wife made a spectacular escape on foot to Kenya". Born 1909, so 65 or 66: "about 66". Never met: "never had the chance to meet in person". The faces: 14 cm from hair to hair, 15.6 from cheek to cheek.
- **p8, p9**: numbers, headings and places agree, one by one: 1 Lake Tana, 2 Debre Damo, 3 Selale, 4 Baro, 5 Guma, 6 Dirre Sheikh Hussein, 7 Harar; the red lines lead to the right texts. "Seven ways of coming and going" agrees with the folio. Nur "on the next page": right.
- **p10**: "Del Wambara for short": Whiteway has "Bati Del Wanbara" and then "Del Wanbara" (dl-D/whiteway.txt, lines 3957-4001).
- **p11**: "European notes"; the sentence about the grave is gone without a gap.
- **p12**: Wikipedia, read for us only (notes Q): "from dishwasher to bellhop", so dishes, then bags. "Entitled to a new trial": S07 p. 47. 2009: dl-E/chrg111.html, "he is now serving a life sentence".
- **p14**: Bruce and Pearce are the same men as on pages 4 and 3; the Ras died in 1816, so "forty years later" fits. Feasts counted again from 1 Maskaram = 12 September 2027: 19 Tahsas = 29 December, 28 Tahsas = 7 January, 11 Ter = 20 January. Venus: 35 to 39 degrees east of the Sun, magnitude -3.9, sets two to four hours after it on all these evenings, from Oslo to Sydney.
- **p15**, rules 3, 4 and 7 against Cohen pp. 492-494 (dl-P/ja18.txt, lines 27479-27540): still the same game. 3: four in the other row, the turn stops, the hole is his. 4: takes up all the beans, the last one too, and the worked example (4, then 5) follows. 7 is ours, and page 16 says so. Played with my own program from the printed rules: the other holes end in an empty hole after 30, 29, 12, 21 and 5 beans; **the fifth gives 2, 11, 7, 11 = 31 beans, last in the top left hole, which makes four: Wegg.** With the new rule 7, 20,000 random games: first 6,804, second 12,662, draw 534 = 1.86 to 1, so "almost twice as often" still holds. Rule 7 came in 237 games, no bean was lost and no game ran on for ever.
- **p16**: Ōkawa 1, Casella 6, Laínez 7, Joyce 3, Aster Ganno 12: all agree with the stamps above and with the old issues. "Ask for the others where you found this one" is the formula of our earlier issues. The sentence on the Somali country, Afar and the far south agrees with notes H, line 53.
- No page contradicts another, and I found no plain error of English. Sentences that join up less well after the change: U4, U5, U7, U8.

## NOT CHECKABLE ON DISK
The hotel jobs (p12), the customs of the feasts (p14), the press reports for 12 and 13. (The names Sudan, Kenya and Eritrea on the map now stand exactly where r2/fact-last-B.md asked for them, W1, W2 and U3.)
