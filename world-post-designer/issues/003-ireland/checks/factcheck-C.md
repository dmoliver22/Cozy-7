# Fact-check C — Issue 003 (Ireland), pages 12–16

Checked 15 December 2026 against `research_notes/` (file:line), the Dictionary of Irish Biography text of the Behan entry (`dib/behan-dib.txt`, line numbers), the raw files the researchers downloaded (Shields & Fitzgerald 1989 text, Hansard 1872 and 1909 texts, CELT's Statute of Kilkenny, Dunn's *Táin*, the Parting Glass wikitext, Mrs Beeton, the CSO and Met Éireann pages; all under the scratchpad's `issue003/a4`, `a6`, `a7`), and the copy of pages 1–11 for the quiz. Rainfall averages recomputed from the IIP file with a short Python script (both from the derived CSV and from the raw monthly station files in the Met Éireann zip): Armagh 818.34 mm and Valentia 1,447.59 mm a year over 1850–2010 (161 years), so the chart's "818" and "1,448" are right; Valentia/Armagh = 1.77. Weekdays and day counts computed in Python. Sunrise, sunset and the equinox were already checked and are not repeated. Web checks: 6 fetches in all. en.wikipedia.org, 4 (`action=raw` wikitext of Ardagh Hoard, Sam Maguire Cup and Gaelic Athletic Association; the fourth, Anemometer, answered HTTP 429, after which no further request went to that host, so the planned Wikipedia checks of the anemometer, Parícutin and the Mexico teaser fell back on general knowledge and are marked so); api.parliament.uk, 2 (historic Hansard people pages for James O'Mara and his 1903 contributions). www.loc.gov and www.gutenberg.org were not needed: the researchers' downloads of Hansard, Dunn's *Táin* and Mrs Beeton were on disk. Verdicts: SUPPORTED · SUPPORTED (Low confidence) (the note itself flags the source as secondary, "via search", enthusiast or OPEN) · NOT IN NOTES (with the web or general-knowledge result where one was obtained) · CONTRADICTED (by the notes, a source, arithmetic or another page). Abbreviations: found = found-chalice-leviathan-bogbodies.md; warm = warm-hurling-song-shorts-almanac.md; ledger = ledger-armagh-bigwind.md; front = front-jewels-newgrange.md; letter = letter-odonovan-bmh-famine.md; people = people-crean-moore-nature.md; place = place-blaskets-skellig.md; wrong = wrong-evictions-choctaw.md; DIB = dib/behan-dib.txt; S&F = a7/shields_fitzgerald_1989_text.txt; WP = Wikipedia (article named).

---

## Page 12 · THE OBJECT: the Ardagh Chalice

| Claim (short quote) | Verdict | Evidence | Suggested fix |
|---|---|---|---|
| Kicker "FOUND IN A POTATO FIELD, 1868"; dateline "ARDAGH, CO. LIMERICK · SEPTEMBER 1868" | SUPPORTED | found:20 ("Late September 1868"; the *Irish Examiner*'s 1858 rejected) | none |
| Headline "struck the finest thing ever made in Ireland" | NOT IN NOTES (unattributed superlative) | No note says it. WP Ardagh Hoard: the chalice "ranks with the Book of Kells as one of the finest known works of metal Insular art". | "struck one of the finest things ever made in Ireland" |
| "two young men were digging potatoes inside an old ring fort called Reerasta, on the edge of the village of Ardagh" | SUPPORTED | found:20, 22; WP Ardagh Hoard ("digging in a potato field on the south-western side of a rath ... called Reerasta, beside the village") | none |
| "Jimmy Quin, whose widowed mother rented the field; ... Paddy Flanagan, was the labourer she employed" | SUPPORTED (Low confidence) | found:21 (names from WP and press; the tenancy is from the diocesan site, "enthusiast/unverified") | none |
| "Under a flat stone, in the bank of the fort" | SUPPORTED / NOT IN NOTES ("in the bank") | found:26 ("under a stone slab"); WP "covered merely by a slab of stone". Nothing places it in the bank; found:21 has "between the roots of a thorn" (diocesan only). | "Under a flat stone, at the edge of the fort," or cut "in the bank of the fort" |
| "lay a plain bronze cup, and inside and around it four brooches and a two-handled silver chalice" | CONTRADICTED | found:26: the brooches were "all inside the chalice under a stone slab"; WP Ardagh Hoard: "The chalice held the other items". The copy puts the chalice inside or around the bronze cup. | "lay a two-handled silver chalice, and inside it a plain bronze cup and four brooches" |
| "by the look of the youngest brooch, around the year 900, when the Vikings were on the Shannon" | SUPPORTED | found:26 (thistle brooch, "about AD 900 — the Viking period"); Vikings on the Shannon in the 9th–10th centuries is general knowledge | none |
| "It was made in the eighth century, nobody knows where" | SUPPORTED | found:29; WP Ardagh Hoard (Clonmacnoise origin "unprovable", Munster "just as likely") | none |
| "it is the finest piece of metalwork to survive from early Christian Europe" | NOT IN NOTES (superlative) | WP: "one of the finest known works of metal Insular art" — Insular, not Europe, and "one of" | "one of the finest pieces of metalwork to survive from early Christian Ireland" |
| "17.8 centimetres high and 19.5 across the rim" | SUPPORTED (Low confidence on the rim) | found:29 (height 17.8, rim 19.5, from WP and the Commons infobox). The WP article text now gives 7 in high and "7.5 in" (19.1 cm) across the rim. | Confirm 19.5 with the NMI before print, or "about 19 across the rim" |
| "assembled from 354 separate pieces" (also caption) | SUPPORTED (Low confidence) | found:29 (**OPEN**: confirm on the museum page); WP Ardagh Hoard "354 separate pieces"; Dúchas 1938 (found:23) also says 354 | none; NMI confirmation still open |
| "a bowl and a foot of beaten silver, joined by a single rivet hidden under a gilt band; two handles" | SUPPORTED | found:29; WP ("two hemispheres of sheet silver joined with a rivet hidden by a gilt-bronze band") | none |
| "panels of gold filigree so fine that the wire was drawn thinner than a hair and then beaded" | NOT IN NOTES | found:29 has "gold filigree" only; WP (Stone) has "two layers of gold thread one on top of the other". "Thinner than a hair" is unsourced. | "panels of gold filigree, the wire beaded and laid in two layers" or verify in the NMI *Treasures* text |
| "studs of red and blue enamel and of glass with silver grilles set inside them" | SUPPORTED / NOT IN NOTES (grilles) | found:29 (enamel, glass); WP (Stone): "cloisonné enamel bosses of blue and red". Grilles not in any note. | none, or drop "with silver grilles set inside them" |
| "a band of lettering, lightly scratched below the girdle, giving the names of the apostles" (also caption) | SUPPORTED | found:29; WP ("incised in a frieze around the bowl, below a girdle") | none (the exact list, Judas/Paul, is OPEN at found:29 and not printed) |
| "The underside of the foot ... is the most elaborately decorated part" | NOT IN NOTES | found:51 lists a photograph of the underside only; WP says nothing of it being the most decorated | "The underside of the foot ... is decorated as richly as the rest" or verify |
| "Mrs Quin sold the hoard to George Butler, the Catholic bishop of Limerick, for £50" | SUPPORTED (Low confidence on £50) | found:33 (sale and Butler from WP; "£50 is enthusiast/unverified via search"); WP Ardagh Hoard confirms the sale, not the sum | "for a sum usually given as £50" |
| "The Earl of Dunraven, a vice-president of the Royal Irish Academy, rode over to see the fort and wrote the first account of the find in 1869" | SUPPORTED ("rode over" is colour) | found:34 (visited soon after; paper read 1869) | none |
| "In March 1872 a Member of Parliament asked ... 'secure for the nation so interesting an object'" | SUPPORTED | found:35 (HC Deb 1 March 1872, P. J. Smyth); a4/hansard_1872.html | none |
| "was told that the Treasury had declined to increase the Academy's grant" | SUPPORTED | found:35 ("declined to propose the necessary increase to the Vote for the Academy") | none |
| "the Academy bought it anyway in 1874, for a price usually given as £500" | SUPPORTED (Low confidence) | found:36: 1874 from the accession number; £500 "secondary only" and possibly a conflation with the bell-shrine "£500" in the same 1872 answer. The hedge "usually given as" covers it. | none, or cut the price |
| "when its collections passed to the new museum in Kildare Street in 1890 the chalice went with them" | SUPPORTED | found:37 (Science and Art Museum; Kildare Street building opened 29 August 1890) | none |
| "It is there now, in the Treasury room of the National Museum of Ireland, beside the Derrynaflan chalice ... and the Cross of Cong" | SUPPORTED (present tense) | found:45 | none; note under "Evergreen" below |
| "the Derrynaflan chalice that a father and son with a metal detector found in Tipperary in 1980" | NOT IN NOTES (correct) | WP Ardagh Hoard: "the 1980 discovery of the sister Derrynaflan Hoard" in Tipperary; father and son (the Webbs) is general knowledge | none |
| "Paddy Flanagan, who maintained to the end of his life that it was his spade and not Quin's" | SUPPORTED (Low confidence) | found:21 (press via search: "always claimed to be the real finder") | none |
| "died in the workhouse at Newcastle West and lies in a pauper's grave in its Famine burial ground" | SUPPORTED (Low confidence) | found:40 (press via search; "No civil record seen"); WP "Pauper's Graveyard in Newcastle West" | none |
| "Jimmy Quin emigrated to Australia and died in Melbourne in 1934" | SUPPORTED | found:41; WP Ardagh Hoard | none |
| "Ardagh re-enacted the find on the Widow Quin's land for its 150th anniversary in 2018" | SUPPORTED | found:42 | none |
| "the schoolchildren of the village had already recorded, in 1938, what their grandparents said" | SUPPORTED (Low confidence on "grandparents") | found:23: the informants were a collector's mother and James Barrett, not identified as grandparents | "what their elders said" |
| "that a priest had buried the chalice in the Penal days after saying Mass" | SUPPORTED | found:23 (vol. 0487 p. 192) | none |
| "the fort had never been dug before because 'it was not right to interfere with a fort'" | SUPPORTED (Low confidence on the quotation marks) | found:23: the Dúchas pages were "summarised by the fetch tool, not verbatim", so the quoted words may be a paraphrase | Check the wording on Dúchas vol. 0487 p. 124 before print, or drop the quotation marks |
| "The Sam Maguire Cup ... is a copy of it, two-handled, in silver, made in 1928" | CONTRADICTED | found:45 ("modelled on it"). WP Sam Maguire Cup: the 1928 cup by Matthew Staunton "is a faithful model of the Ardagh Chalice", but "The original trophy was retired in 1988" and is in the GAA Museum; the cup the captain lifts is a 1988 replica by Desmond Byrne. | "The Sam Maguire Cup, which the winning captain lifts at Croke Park, is modelled on it, two-handled, in silver; the first was made in 1928, and the one lifted now is a copy of 1988." |
| "anyone who has watched a Gaelic football final in September" | CONTRADICTED (and dated) | WP Sam Maguire Cup: the final was "traditionally played on the third or fourth Sunday in September ... In 2018, the GAA rescheduled its calendar and since then the fixture has been played at various dates"; warm:34 and the hurling column on this page put the finals in July. | "anyone who has watched an All-Ireland football final" |
| "The finest thing made in Ireland is raised above a crowd of eighty thousand once a year" | NOT IN NOTES (superlative; and it is a replica that is raised) | as above; 82,300 capacity warm:35 | "A copy of one of the finest things made in Ireland is raised above a crowd of eighty thousand once a year." |
| Caption "eighth century, 354 pieces, silver, gilt bronze, gold filigree, enamel and glass, 17.8 centimetres high" | SUPPORTED | found:29 | none |
| Credit "PHOTOGRAPH: SAILKO, 2020 · CC BY 3.0" | SUPPORTED | found:49 | none |

## Page 12 · HOW IT WORKS: hurling

| Claim (short quote) | Verdict | Evidence | Suggested fix |
|---|---|---|---|
| Headline "Fifteen a side, an ash stick and a ball at 150 kilometres an hour"; dateline "THURLES · 1 NOVEMBER 1884" | SUPPORTED | warm:18, 25, 31 | none |
| "a leather ball the size of a tennis ball" | NOT IN NOTES (fair) | warm:20 (69–72 mm); a tennis ball is about 65–69 mm (general knowledge) | none |
| "no padding to speak of but a helmet" | SUPPORTED | warm:26 | none |
| "the sliotar, leaves the stick at upwards of 150 kilometres an hour" | SUPPORTED | warm:25 ("write 'upwards of 150 km/h'") | none |
| "can travel the length of the pitch, which is 130 to 145 metres long, in one stroke" | CONTRADICTED | warm:25 gives the long strike as 110 m (press via WP); warm:19 gives the pitch as 130–145 m, so a 110 m strike does not cover it | "and can travel more than a hundred metres in one stroke, most of the length of a pitch that is 130 to 145 metres long" |
| "the whole thing is amateur, from the parish club to the man who lifts the cup in July" | SUPPORTED | warm:27 (gaa.ie: "remained an amateur Association"); warm:34 (final in July since 2022) | none; see Evergreen |
| "cut from the butt of an ash tree, where the root turns into the trunk" | SUPPORTED | warm:21 | none |
| "the bas, is about the width of a hand, twice that for the goalkeeper" | SUPPORTED (Low confidence) | warm:21 (old 13 cm limit "largely ignored"; goalkeeper's bas "about twice as wide"; WP only) | none |
| "a cork core and two panels of leather ... 69 to 72 millimetres across and 110 to 116 grams, with a raised rib" | SUPPORTED | warm:20 (OG2 4.4) | none |
| "You may not pick it up with your hand" | NOT IN NOTES (correct) | Not in warm:23; it is the familiar rule (the ball is lifted off the ground with the hurley) | none |
| "catch it in the air, carry it in the hand for four steps, run with it balanced or bouncing on the stick ... the solo, and pass it by striking it with the open hand" | SUPPORTED | warm:23 (OG2 1.3, 1.4, 1.7) | none |
| "posts ... a net below the bar, which is 2.5 metres up and 6.5 metres wide" | SUPPORTED | warm:19 | none |
| "Over the bar is a point ... white flag; under the bar is a goal, worth three points ... green one" | SUPPORTED | warm:22 | none |
| "2-17 means 23 and beats 1-19 by one" (also stat box) | SUPPORTED | arithmetic: 2×3+17 = 23; 1×3+19 = 22 | none |
| "Senior inter-county matches are seventy minutes" | SUPPORTED | warm:24 (halves of 35) | none |
| "Helmets with face guards have been compulsory at every level since 2010" (also photo caption) | SUPPORTED | warm:26 (OG2 4.2; "All levels from 1 January 2010", WP citing RTÉ) | none |
| "In the Táin, the boy Setanta kills the smith Culann's guard dog by driving his ball down its throat, and becomes Cú Chulainn" | SUPPORTED | warm:48; a6/tain_dunn.txt line 3179 ("passed through the gullet of the watch-dog's neck") | none |
| "In 1366 the Statute of Kilkenny forbade the English colonists 'the plays which men call horlings, with great sticks and a ball upon the ground, from which great evils and maims have arisen'" | SUPPORTED | warm:49; verbatim in a6/celt_T300001.txt (clause VI, addressed to "the commons of the said land of Ireland, who are in the different marches at war") | none |
| "The modern game dates from 1 November 1884, when seven men met in the billiard room of Hayes's Hotel in Thurles" | SUPPORTED (seven and billiard room from the web) | warm:31 (date, Hayes's Commercial Hotel); WP Gaelic Athletic Association: "gathered in the Hayes' Hotel billiard room" and names seven founders | none |
| "some 2,200 clubs in Ireland and 400 more abroad, nearly every one of them built on a parish" | SUPPORTED | warm:56, 27 | none |
| "The All-Ireland final is played at Croke Park in Dublin in July, in front of 82,300, for the Liam MacCarthy Cup" | SUPPORTED | warm:33–35 | none; see Evergreen |
| "Kilkenny have won it thirty-six times" | SUPPORTED as of 2026, not evergreen | warm:36 (Kilkenny 36, last 2015) | "Kilkenny had won it thirty-six times by 2026, more than any other county" |
| "a belt across the south and east, from Galway through Clare, Limerick and Tipperary to Kilkenny, Wexford and Cork" | SUPPORTED | warm:39 | none |
| "nobody has ever satisfactorily explained the line" | SUPPORTED | warm:40 | none |
| "Women have played their own version, camogie, since 1904" | SUPPORTED | warm:53 | none |
| "UNESCO put hurling on its list of the world's intangible cultural heritage in 2018" | SUPPORTED (Low confidence) | warm:36 [WP only] | none |
| Caption "A championship match at Semple Stadium, Thurles ... in July 2012" | SUPPORTED / NOT IN NOTES ("championship") | warm:59 (14 July 2012, "Match at Thurles"); nothing says it was a championship match | "A match at Semple Stadium ..." unless the fixture is identified |
| Credit "SHEILA1988, 2012 · CC BY-SA 4.0" | SUPPORTED | warm:59 | none |
| Pitch caption "130 to 145 metres by 80 to 90, with lines at 13, 20, 45 and 65 metres ... posts at least seven metres high" | SUPPORTED | warm:19 | none |

---

## Page 13 · THE LEDGER: Armagh's weather register and the Night of the Big Wind

| Claim (short quote) | Verdict | Evidence | Suggested fix |
|---|---|---|---|
| Dateline "ARMAGH, NORTHERN IRELAND · SINCE 14 JULY 1795"; deck "written by hand every day since 1795" | SUPPORTED | ledger:22 | none |
| Deck "Remembering it proved you were old" | SUPPORTED (Low confidence; stronger than the body) | ledger:197 ("Safe wording: 'committees and priests asked old people whether they remembered'"); the body says "never an official test" | "Remembering it could prove you were old" |
| "At nine o'clock every morning, Greenwich time ... a white wooden box on legs ... the rain gauge ... a book with a pen" | SUPPORTED (present tense) | ledger:22, 61 (09:00 GMT, Stevenson screen, ledger) | none; see Evergreen |
| "It has been done every day since 14 July 1795. There were measurements before that, from December 1794" | SUPPORTED (Low confidence on "every day") | ledger:22 (AOP: "unbroken sequence of daily readings began on 14 July 1795"). But the observatory's own calibrated temperature series has "a gap 1825–33 filled from Dunsink Observatory, Dublin" (ledger:22, 53). | Attribute: "The observatory counts the daily readings as unbroken since 14 July 1795"; ask AOP how the 1825–33 gap is reconciled |
| "it is the longest at any one place on the island of Ireland and among the longest anywhere on earth" | NOT IN NOTES (second half) | ledger:22: "the longest for the island of Ireland and one of the longest for any single site in the British Isles" (Butler et al. 2005); Met Office: "one of the longest daily records in the UK" | "... and one of the longest at any single place in Britain and Ireland" |
| "In 2018 the World Meteorological Organization listed Armagh among its Centennial Observing Stations" | SUPPORTED | ledger:22 | none |
| "The observatory has an automatic station too, and has had since 2004" | SUPPORTED | ledger:60 | none |
| "but the person still goes out, because the day they stop the line breaks" | SUPPORTED (as of July 2025; not evergreen) | ledger:65: automation is a "long term plan"; the hand reading was "still being taken in July 2025" | none for March 2027; see Evergreen |
| "founded in 1790 by Richard Robinson, Church of Ireland Archbishop of Armagh" | SUPPORTED | ledger:30, 45 (sources give 1789, 1790, 1793; the note recommends 1790) | none |
| "who meant it as the first piece of a university and got as far as the observatory, a library, an infirmary and a gaol" | CONTRADICTED (chronology) | ledger:30: library 1771, infirmary 1774, gaol 1780 — all before the observatory of 1790, which therefore was not "the first piece"; the infirmary and gaol were not parts of the university plan | "who had already given the city a library, an infirmary and a gaol, and meant the observatory as part of a university that was never built" |
| "appointed a clergyman, James Archibald Hamilton, as 'astronomer and keeper' on 31 July 1790" | SUPPORTED (Low confidence) | ledger:31 (WP only for Hamilton's dates) | none |
| "it was Hamilton and his assistant John Palmer who began the register" | SUPPORTED (Low confidence) | ledger:31: the observers list has "J. A. Hamilton" for 1794 and "John Palmer" for 1795 (via search); nothing calls Palmer his assistant | "Hamilton and John Palmer" |
| "rainfall has been measured continuously since 1838, daily maximum and minimum temperatures since 1843, the soil since 1904" | SUPPORTED | ledger:54, 56, 58 (AOP August 1843; a dataset title says 1844) | none |
| "from 1796 the observers kept a diary of the weather in words" | SUPPORTED | ledger:59 | none |
| "The entry for Sunday 6 January 1839 says, in its entirety, 'tremendous gale in the night'" | SUPPORTED (Low confidence) | ledger:83, 152, 177 (quoted from the observatory's storminess document "via search"; "editor should ask AOP to confirm wording"). 6 January 1839 was a Sunday (computed). | Drop "in its entirety" unless AOP confirms the register page |
| "no instrument existed anywhere in Ireland that could measure wind" | SUPPORTED (Low confidence) | ledger:150 ("No anemometers existed"); S&F's own words are "In the absence of accurate anemometer records" (S&F line 452). Pressure-plate anemometers existed elsewhere before 1839 (general knowledge). | "no instrument at Armagh could measure wind" |
| "the four-cup anemometer that spins on weather stations all over the world today, was invented at this observatory seven years later" | NOT IN NOTES (first half wrong on general knowledge) | 1846 and Armagh: ledger:33, 203 (DIB: "used worldwide"). The four-cup design was superseded by the three-cup anemometer (Patterson, 1926), now standard alongside sonic instruments; the WP check could not be made (429). 1839 + 7 = 1846. | "the cup anemometer, whose descendants spin on weather stations all over the world, was invented at this observatory seven years later" |
| "by its director, Thomas Romney Robinson. It is often said that the storm gave him the idea. No document says so." | SUPPORTED | ledger:203 | none |
| "The night itself is the best-remembered in Irish history" | NOT IN NOTES (superlative) | S&F (ledger:142) calls it "notorious"; nothing ranks it | "one of the best-remembered nights in Irish history" |
| "It was Epiphany Sunday, after days of snow, and the afternoon was strangely calm and close" | SUPPORTED (Low confidence on "days of snow") | ledger:145; S&F line 128: "mainly dull and cold, with snow showers" | "after a cold spell of snow showers" |
| "the wife of the vicar of Swords ... 'like air in a hot house'" | SUPPORTED | ledger:145; S&F lines 132–135 | none |
| "By nine o'clock a gale ... by midnight a strong gale, and between two and four in the morning ... hurricane" | SUPPORTED | ledger:146 | none |
| "Sumburgh Head in Shetland, which read 922.7 millibars at a quarter past seven on the Monday morning" | SUPPORTED | ledger:151 (27.25 in = 922.7 hPa at 0714 on 7 January); S&F line 1064 (the low passed the southern tip of Shetland on the 7th) | none |
| "two forecasters of the Irish Meteorological Service, Lisa Shields and Denis Fitzgerald, who reconstructed the storm ... in 1989" | SUPPORTED ("forecasters" not stated) | ledger:142; S&F lines 12–14 ("Lisa Shields and Denis Fitzgerald, Meteorological Service") | "two meteorologists of the Irish Meteorological Service" |
| "estimated gusts of 75 to 90 knots across the country and more than 100 in the north and west" | SUPPORTED | ledger:150 | none |
| "the Liffey came over the quay walls, and a chapel, an orphanage and five houses in Dorset Street burned down" | SUPPORTED | ledger:161 | none |
| "because nobody could fight a fire in that wind" | NOT IN NOTES (colour) | — | none, or cut |
| "the police put the damage to the city's houses at £6,405, 'or £3 per house on average', which means something over two thousand of them" | SUPPORTED | ledger:161; S&F line 234; 6,405/3 = 2,135 | none |
| "Limerick reckoned £20,000 of damage and not a public building unharmed" | SUPPORTED | ledger:162 (the £20,000 was to private buildings) | none |
| "in Newry 'hardly a house remained unstripped'; in Armagh the roofs came off" | SUPPORTED (Low confidence for Armagh) | ledger:163 (Armagh from the *Tuam Herald*, via search) | none |
| "42 ships were lost, among them the Andrew Nugent off Arranmore ... captain, pilot and crew of fourteen" | SUPPORTED (Low confidence on 42) | ledger:164 (42 is WP only), 157 | none |
| "The newspapers said three hundred dead" | SUPPORTED (Low confidence; overgeneralised) | ledger:156: the *Clonmel Herald* said "Upwards of 300"; the *Dublin Evening Post* of 15 January said "not more than forty or fifty" | "One newspaper said three hundred dead" |
| "Shields and Fitzgerald could document about ninety, more than half of them on land ... and thought the papers had overestimated" | SUPPORTED | ledger:157; S&F line 192 | none |
| "On the Wednesday the Dublin Evening Post wrote: 'We dare not call this hurricane a phenomenon ...'" | CONTRADICTED (internal and calendar) | The pullquote on this page, ledger:174 and S&F line 29 date the passage to the *Dublin Evening Post* of 12 January 1839, which was a Saturday (computed; the Wednesday was 9 January). The quotation itself is verbatim (S&F lines 26–29). | "On the Saturday the Dublin Evening Post wrote:" |
| Pullquote attribution "Dublin Evening Post, 12 January 1839" | SUPPORTED | S&F line 29 | none |
| "The night had fallen on the Epiphany, and on a Monday, the day the old prophecies gave for the end of the world" | SUPPORTED | ledger:167–168; S&F: Monday "traditionally associated in Gaelic Ireland with the Day of Judgement" | none |
| "at Bundoran, where the sea came over the town, people thought that was what it was" | SUPPORTED | ledger:163, 167 | none |
| "A hundred years later the children of Ireland's national schools ... filled 276 pages with the Big Wind" | SUPPORTED (Low confidence) | ledger:170: 276 is the count of Dúchas search results for "big wind" (1937–39), not a count of pages about the storm | "wrote about the Big Wind on more than 270 pages" (or "on hundreds of pages") |
| "a child at Mullagh in County Cavan wrote down ... fairies in every fort, and after it they were gone, swept away" | SUPPORTED | ledger:169 | none |
| "In County Galway a girl born that night was known to the end of her days as Brighdín na Gaoithe" | SUPPORTED | ledger:171 ("afterwards known as") | none |
| "On 1 January 1909 the first old-age pensions were paid in Ireland under the Act of 1908: five shillings a week to anyone over seventy whose means were small" | SUPPORTED | ledger:180; 1 January 1909 was a Friday (the note says Friday) | none (5s was the full rate; "up to five shillings" would be more exact) |
| "Civil registration of births had begun in Ireland only in 1864" | SUPPORTED | ledger:180 | none |
| "the Attorney General for Ireland told the Commons that August, accepted the census returns of 1841 and 1851 as proof of age 'in the absence of a baptismal certificate or other conclusive evidence'" | SUPPORTED | ledger:185; a7/h_written-answers_1909_aug_02 (HC Deb 2 Aug 1909 vol 8 cc1687–8W: Cherry, verbatim; the question names the 1841 and 1851 returns) | none |
| "as Shields and Fitzgerald put it, 'a convenient way of ascertaining the true age of claimants'" | SUPPORTED | ledger:191; S&F line 990 | none |
| "By the end of 1908 Ireland had granted 170,365 pensions, far more than the Treasury had budgeted for" | SUPPORTED (Low confidence on the number) | ledger:180 (170,365 by 31 Dec 1908 from *The Times* via WP only; Kettle in Hansard: "more than three times" the £700,000 estimate, confirmed in a7/h_commons_1909_may_13) | none |
| "the Board was soon refusing claims whose names could not be found in the census" | SUPPORTED | ledger:186–187 | none |
| "The Big Wind was never an official test. It was what people had instead of paper." | SUPPORTED | ledger:188, 197 | none |
| Stat "5s a week ... claimants were asked instead whether they remembered the Big Wind" | SUPPORTED (Low confidence, as the deck) | ledger:197 | "many claimants were asked instead" |
| "Robinson kept the register at Armagh for fifty-nine years, from 1823 until his death in 1882, a world record for the director of an observatory" | SUPPORTED | ledger:16, 33, 203 (DIB) | none |
| "the death of his first wife, in the year of the storm" | SUPPORTED | ledger:203 | none |
| "In 1917 the newly appointed director, Joseph Hardcastle, died before he could take up the post, and his widow Theresa ... went out to the instruments every morning for a year until the next man came" | SUPPORTED (Low confidence on "for a year") | ledger:35, 205 (press via search: until Ellison arrived in 1918; length not given) | "every morning until the next director came in 1918" |
| "The observatory's list of observers has her name between two clergymen" | NOT IN NOTES (half) | ledger:35: between "Faris" and "Ellison"; Ellison was a clergyman (ledger:36), nothing says Faris was | "has her name between Faris's and the Rev. W. F. A. Ellison's" or cut |
| "The hottest day since the readings began was 21 July 2021, at 30.5 degrees" | SUPPORTED (record; not evergreen) | ledger:73 | see Evergreen |
| "The wettest month since the rain gauge was set up in 1838 was October 2023, with 195.4 millimetres, beating October 1870 by a millimetre and a half" | SUPPORTED (1838 wording loose) | ledger:79 (193.8 mm, difference 1.6 mm); ledger:54: AOP's own 2025 release says rainfall "since 1836"; 1838 is when the continuous daily series begins | "The wettest month since daily rain records began in 1838" |
| "the warmest year, as this issue went to press, was 2023" | SUPPORTED (dated) | ledger:77–78 (2023 11.1 °C; 2025 second at 11.0) | see Evergreen; conflicts with the colophon on page 16 |
| "The coldest month in the whole run is still January 1814, which averaged two degrees below freezing" | SUPPORTED (Low confidence on the ranking) | ledger:75 (−2.2 °C; the ranking is "enthusiast") | none, or "January 1814, at two degrees below freezing, is the coldest month on record" with AOP confirmation |
| "The average year brings a little over 800 millimetres of rain" | SUPPORTED | ledger:80 (1838–2020 mean 816 mm); recomputed IIP mean 818.34 mm | none |
| "nearly twice as much falls at Valentia in Kerry" (also chart caption "nearly twice Armagh's rain") | SUPPORTED | recomputed IIP means 1,447.59 / 818.34 = 1.77; ledger:228 (WP 1991–2020: 1,646.5 mm) | none ("three-quarters as much again" would be exact for the chart's period) |
| "where the Republic's own longest record began on 8 October 1860" | NOT IN NOTES (doubtful) | ledger:221 (8 October 1860); "longest" is the researcher's view (ledger:230). Met Éireann's long-term data page (a7/met_longterm.html) lists Phoenix Park, Dublin, from 1831 and Trinity College Dublin from 1840. | "where the Republic's best-known long record began on 8 October 1860" |
| "with the first weather observation ever telegraphed in real time" | CONTRADICTED (scope) | ledger:221: the first "real time" observation telegraphed *from Valentia*, under FitzRoy's new network; telegraphed weather reports existed in Britain and America from about 1849 (general knowledge) | "with its first weather report telegraphed to London the same day" |
| "The line of ink from July 1795 is now more than 84,000 mornings long" | SUPPORTED | computed: 14 July 1795 to 1 March 2027 inclusive = 84,602 days (84,526 to today); stays true as it only grows | none |
| Caption: "four ships, the Pennsylvania, the Lockwoods, the St Andrew and the Victoria, wrecked near Liverpool on 7 and 8 January 1839 ... Hand-coloured print after Samuel Walters, published in 1839" | SUPPORTED | ledger:244 | none |
| "The only contemporary picture of the Big Wind that we could find" | SUPPORTED | ledger:244 | none |
| Credit "SAMUEL WALTERS AND THOMAS FAIRLAND, 1839 · NATIONAL MARITIME MUSEUM, GREENWICH · PUBLIC DOMAIN" | SUPPORTED | ledger:244 | none |
| Chart caption "Rain, year by year, 1850 to 2010, at Armagh ... and at Valentia Observatory ... from the homogenised Island of Ireland series. The thick line is the ten-year average"; chart labels "average 818 mm" and "average 1,448 mm" | SUPPORTED (one caveat) | ledger:108, 112; drawings/rainfall.py computes the means from the same CSV; recomputed 818.34 and 1,447.59. Caveat: the IIP station metadata (in the zip) starts Valentia's own gauge at Knightstown in 1861, so the series' Valentia values for 1850–60 are not from Valentia, while the body says its record "began on 8 October 1860". | Add to the caption: "(Valentia's line before 1861 is filled in from other records)" |
| Credit "DATA: MET ÉIREANN / MAYNOOTH UNIVERSITY (NOONE AND OTHERS, 2016)" | SUPPORTED (licence to confirm) | ledger:108 ("confirm before print") | Confirm the licence |

---

## Page 14 · THE TABLE: "The Parting Glass"

| Claim (short quote) | Verdict | Evidence | Suggested fix |
|---|---|---|---|
| Headline "Good night and joy be with you all"; dateline "1650s · 1820 · 1959" | SUPPORTED | warm:78, 80, 83 | none |
| "It is sung at the end of weddings and at the end of funerals" | NOT IN NOTES (colour) | — | none |
| "The earliest text that resembles it is a Scottish broadside of the 1650s, 'Neighbours farewel to his friends'" | SUPPORTED (Low confidence on "Scottish" and "1650s") | warm:78: "1654 or c.1670"; a6/parting_glass.wikitext line 89 gives the same two datings and does not call the broadside Scottish | "a broadside of 1654 (or about 1670, by another dating)" |
| "a fragment of the first verse was printed in David Herd's collection of Scottish songs in 1776" | SUPPORTED (loosely) | warm:78 (Herd vol. 2, p. 225); the wikitext prints Herd's fragment: it shares the "for want of wit" lines with today's first verse, but is not "the first verse" | "a fragment of it was printed ..." |
| "Sir Walter Scott printed a scrap of it as the last words of a Border reiver hanged about 1600, which is a good story with no evidence behind it" | SUPPORTED | warm:79 | none |
| "The tune, in a minor key, is first found in a Glasgow fiddler's collection of 1782 under the name 'The Peacock'" | SUPPORTED / NOT IN NOTES ("Glasgow fiddler") | warm:81 (James Aird, *Selection of Scots, English, Irish and Foreign Airs*, vol. 2, 1782, p. 6); nothing in the notes makes Aird a fiddler or places him in Glasgow | "in James Aird's collection of airs of 1782" |
| "and Robert Burns knew it as 'Good night, and joy be wi' ye a''; Haydn arranged it in 1805" | CONTRADICTED | warm:81: Burns "names the older air", which Haydn arranged; wikitext line 188: Burns's name "appears to refer to the 17th century melody", and Haydn arranged "the older melody" — not "The Peacock" | "Robert Burns and Haydn (in 1805) knew an older air of the same name, 'Good night, and joy be wi' ye a''." |
| "Until Auld Lang Syne took over, it was the song Scots sang last" | SUPPORTED | warm:80 ("Scotland's parting song before 'Auld Lang Syne'") | none |
| "the verses we sing now were printed together for the first time in a Glasgow chapbook of about 1820, then on a Cork broadside of the 1830s, and then in Dublin, where a printer in the 1840s sold it as 'A New Song caled the Parting Glass', spelling and all" | SUPPORTED | warm:80 (Duncan c.1815–22; Baird, Cork, 1830s; Birmingham, Dublin, "1840s–50s"); wikitext line 122, 152 | none (or "in the 1840s or 1850s") |
| "P. W. Joyce collected the air ... and printed it in 1909 as 'Sweet Cootehill Town'" | SUPPORTED | warm:81 | none |
| "in 1959 the Clancy Brothers and Tommy Makem, in their Aran sweaters, recorded it in New York and sang it at Carnegie Hall" | SUPPORTED / NOT IN NOTES (the sweaters) | warm:83 (1959 LP; Carnegie Hall). The Aran sweaters became their uniform about 1961 (general knowledge), after the 1959 record. | Drop "in their Aran sweaters" or move it to the Carnegie Hall clause |
| "Bob Dylan, who went to hear them in Greenwich Village, took the tune for 'Restless Farewell' in 1964" | SUPPORTED | warm:83; wikitext line 205 ("Dylan had learned the tune from the singing of the Clancys and Makem") | none |
| "sung since by Sinéad O'Connor, at the end of the film Waking Ned, by a pirate in a video game" | SUPPORTED | warm:83 (Waking Ned uses Shaun Davey's new melody, sung by Liam Ó Maonlaí) | none |
| "The fourth verse that many singers add, 'A man may drink and not be drunk', is on none of the old sheets and arrived later, so we have left it out" | CONTRADICTED (internal) | The claim is right (warm:87; wikitext line 152), but the lyrics box on this page prints that verse as its third verse | Replace the box's third verse (see next rows); keep this sentence |
| "the Dublin printer gave the chorus as 'Be with you all, be with you all, good night and joy be with you all'" | SUPPORTED | warm:87; wikitext (Birmingham text) | none |
| "Karine Polwart sang it for Margaret Atwood on the radio in 2020; boygenius sang it with Ye Vagabonds in 2023" | SUPPORTED | warm:83 | none |
| "The words are printed in the box below as they appear on the old broadsides" | CONTRADICTED | The box is the modern text that warm:85–86 takes from Wikipedia's box (Mudcat), not the broadside text: the Birmingham sheet reads "All the money that e'er I had", "And all the harm ever I done", "since it came unto me lot", "I gently rise and with a smile", and has the "Be with you all" chorus (wikitext lines 152–186) | "The words in the box are the ones most often sung, which follow the old broadsides closely; nobody owns them." |
| Lyrics box, verse 3 "A man may drink and not be drunk ... Good night and joy be with you all" | CONTRADICTED | Not on any old sheet (warm:87); the body says it was left out. The third broadside verse is "If I had money enough to spend / And leisure time to sit awhile / There is a fair maid in this town / That sorely has my heart beguiled. / Her rosy cheeks and ruby lips / I own she has my heart in thrall / Then fill to me the parting glass / Good night and joy be with you all." (warm:86) | Print that verse in its place |
| Lyrics box footer "the three verses most often sung, as printed together in a Glasgow chapbook of about 1820 and on Cork and Dublin broadsides of the 1830s and 1840s" | CONTRADICTED | The Duncan chapbook has the money, fair-maid and comrades verses and not "A man may drink" (wikitext line 122); as printed, the box's third verse is in none of these | With the fair-maid verse substituted, change to "Traditional; the three verses printed together on Dublin broadsides of the 1840s, in the words most often sung today." |
| Lyrics box verses 1–2 (text) | SUPPORTED | Match warm:86 word for word ("joy be to you all" in both) | none |

## Page 14 · THE TABLE: soda bread

| Claim (short quote) | Verdict | Evidence | Suggested fix |
|---|---|---|---|
| Dateline "NEWRY · NOVEMBER 1836 · EVERY MORNING"; headline "why it never saw yeast" | SUPPORTED | warm:92 | none |
| "The wheat that would grow in a wet, mild climate was soft and low in gluten, and a yeast dough made from it would not hold its air" | SUPPORTED (Low confidence) | warm:92 [WP only] | none |
| "for centuries the bread of the country was a flat cake of oats or wheat cooked on a griddle" | SUPPORTED | warm:92 ("griddle flatbread") | none |
| "in the 1830s, bicarbonate of soda arrived from the chemists" | SUPPORTED | warm:92 ("the 1830s–40s") | none |
| "The first recorded recipe for soda bread is in the Newry Telegraph of November 1836" | SUPPORTED (Low confidence) | warm:92 [WP only, via *The Farmer's Magazine* vol. 5 p. 328; not seen] | none |
| "by 1838 a Belfast grocer was advertising 'baking soda' in the News Letter" | SUPPORTED / NOT IN NOTES ("grocer") | warm:92: the OED's first "baking soda" is "a Belfast News Letter advertisement of 1838"; the advertiser is not identified | "by 1838 an advertisement in the Belfast News Letter was offering 'baking soda'" |
| "Mixed with buttermilk, whose lactic acid sets it fizzing" | SUPPORTED | warm:92 | none |
| Recipe "Four hundred and fifty grams of flour, a teaspoonful of bicarbonate, a teaspoonful of salt, and about 350 to 400 millilitres of buttermilk ... Forty minutes ... 200 to 220 degrees ... hollow" | SUPPORTED (Low confidence) | warm:96 ("common practice [enthusiast/unverified]"; 35–45 minutes) | none |
| "it breaks into four farls, the old word for a quarter" | SUPPORTED | warm:95 ("farl = fourth") | none |
| "The cross ... to let the fairies out, or the devil, or to bless the bread" | SUPPORTED | warm:94 | none |
| "It is best within the hour ... stale by the next day, which is why every house baked every morning" | NOT IN NOTES (colour) | — | none |
| "a bastible, a three-legged iron pot with a lid, set in the embers of the hearth with more embers heaped on the lid" (also drawing caption) | SUPPORTED | warm:93 (the hearth method is enthusiast/unverified) | none |
| "The pot hung in Irish kitchens into the 1950s and can still be bought" | NOT IN NOTES | — | Cut, or "The pot was still in Irish kitchens within living memory" |
| "Mrs Beeton, in 1861, gave an English version with tartaric acid in place of buttermilk and the instruction to 'work the whole quickly into a light dough'" | SUPPORTED | warm:96; verbatim in a6/beeton.txt line 51117 (No. 1722 "Soda Bread") | none |
| "The towns went over to the baker's yeasted loaf when cheap, strong imported flour arrived ... in the 1960s brown soda bread appeared on hotel menus" | SUPPORTED | warm:92 | none |
| "In Ulster the brown loaf is 'wheaten' and usually a little sweet ... soda farls ... fry ... in the south it is 'brown bread'" | SUPPORTED | warm:95 | none |
| "Fermanagh calls its potato version fadge. A loaf with raisins in it is a spotted dog." | SUPPORTED | warm:95 | none |
| "A website calling itself the Society for the Preservation of Irish Soda Bread, which appears to be one person, holds that anything with raisins, eggs or sugar in it is not soda bread at all, and the society is right" | SUPPORTED / NOT IN NOTES (its rule) | warm:97 (real website, apparently one person). The raisins-eggs-sugar rule is not in the notes. Also, the paper endorsing it contradicts its own sentence that Ulster wheaten is "usually a little sweet". | Verify the society's wording on sodabread.info; consider "and on the raisins, at least, the society is right" |

## Page 14 · THE MONTH AHEAD · IRELAND IN MARCH 2027 (dated panel)

| Claim (short quote) | Verdict | Evidence | Suggested fix |
|---|---|---|---|
| "St Patrick's Day falls on Wednesday 17 March" | SUPPORTED | computed: 17 March 2027 is a Wednesday | none |
| "a public holiday since an Act of 1903" | SUPPORTED (Low confidence) | warm:152 (Bank Holiday (Ireland) Act 1903; WP only) | none |
| "pushed through Parliament by a Limerick member, James O'Mara" | CONTRADICTED ("Limerick member") | warm:152 ("introduced by James O'Mara MP"). Hansard (api.parliament.uk, people/mr-james-omara): O'Mara sat for **Kilkenny South**, 1900–07 and 1918–22; his 1903 contributions include "BANK HOLIDAYS (IRELAND) BILL, (In Committee.)", 2 March 1903, so the Act and his part in it are confirmed. He was a Limerick man by birth (general knowledge), but "a Limerick member" reads as MP for Limerick. | "pushed through Parliament by James O'Mara, a Limerick man who sat for South Kilkenny" |
| "Waterford held Ireland's first parade that year, two days early, on the Sunday" | SUPPORTED (Low confidence) | warm:152 (Sunday 15 March 1903; WP only); computed: 17 March 1903 was a Tuesday, so two days early is right | none |
| "For thirty-four years, from 1927 to 1961, the pubs were shut by law on the day" | SUPPORTED | warm:152 (1927–1961); 1927 to 1960 inclusive = 34 St Patrick's Days | none |
| "Dublin's St Patrick's Festival, founded in 1995 and first held in 1996, now runs for several days around the 17th" | SUPPORTED | warm:152 | none |
| "The spring equinox is on Saturday 20 March, at 20:24 Universal Time" | SUPPORTED (already checked) | warm:150 | none |
| "The clocks go forward an hour at 1 a.m. on Sunday 28 March, which in 2027 is also Easter Sunday" | SUPPORTED | warm:149, 153; computed: last Sunday of March 2027 = 28th; Gregorian Easter 2027 = 28 March | none |
| "Mothering Sunday ... three weeks earlier, on 7 March" | NOT IN NOTES (correct) | computed: Laetare Sunday = Easter − 21 days = 7 March 2027 | none |
| "Easter Monday, 29 March, is a public holiday north and south of the border; Good Friday, 26 March, is one only in Northern Ireland" | NOT IN NOTES (correct) | dates computed; holiday status general knowledge | none |
| "pubs in the Republic have been allowed to open on it only since 2018" | NOT IN NOTES (correct) | general knowledge (Intoxicating Liquor (Amendment) Act 2018) | none |
| Sun times; "The day lengthens by more than two hours in the month" | SUPPORTED | already checked; 10 h 49 m → 12 h 56 m = 2 h 07 m | none |
| "The moon is new on 8 March and full on 22 March" | NOT IN NOTES (correct) | computed (Meeus ch. 49): new moon 8 March 2027 09:29 UT, full moon 22 March 10:43 UT | none |
| "March at Dublin Airport ... 1991 to 2020: 6.6 degrees, with 51 millimetres of rain on about sixteen days" | SUPPORTED | warm:151; a6/met_dublin_9120.htm: mean 6.6 °C, 51.4 mm, 16.5 days ≥ 0.2 mm | none ("sixteen or seventeen days" is closer) |
| "three and three-quarter hours of sun a day" | SUPPORTED (rounded up) | met_dublin_9120.htm: mean daily sunshine 3.7 h (3 h 42 m) | "about three and three-quarter hours" or "three hours and forty minutes" |
| "five or six nights of air frost" | SUPPORTED | met_dublin_9120.htm: 5.5 days of air frost | none |
| "In season: purple-sprouting broccoli ... first spring lamb for Easter" | SUPPORTED (Low confidence) | warm:153 (enthusiast; Bord Bia unreachable) | none |
| Kicker "THE MONTH AHEAD · IRELAND IN MARCH 2027" | SUPPORTED | dated by design | none |

## Page 14 · WHAT THINGS COST (dated panel)

| Claim (short quote) | Verdict | Evidence | Suggested fix |
|---|---|---|---|
| "All figures as published in late 2026" | SUPPORTED | blanket date | none |
| "A pint of stout in a pub, €6.33 (lager €6.75); a litre of petrol, €1.96 (diesel €2.16); two litres of milk, €2.37: ... November 2026, published 10 December 2026" | SUPPORTED | warm:158–160; a6/cso_cpi_nov2026.html (all five figures and the release date verbatim) | none |
| "A 90-minute adult fare ... Leap card, €2.00, capped at €6 a day" | SUPPORTED; NO DATE in the line | warm:162 (TFI pages, December 2026; NTA determination not read) | "... €2.00 in December 2026, capped at €6 a day" |
| "The minimum wage, €14.15 an hour, from 1 January 2026" | SUPPORTED (dated; will be superseded before the issue is sold) | warm:163 (S.I. 472/2025); warm:163 also reports €14.94 from 1 January 2027 (one payroll site, unconfirmed) | Confirm the 2027 rate and print "€14.94 an hour from 1 January 2027" if S.I. 533/2026 is confirmed; then redo the "measured in work" line |
| "The full contributory state pension, €299.30 a week, €309.30 at eighty" | SUPPORTED; NO DATE | warm:164 ("from Jan 2026"; 2027 rate not verifiable) | "... €299.30 a week in 2026" (or the January 2027 rate if confirmed) |
| "A television licence, €160 a year, unchanged since 2008" | SUPPORTED (Low confidence); NO "as of" date | warm:166 ("from memory — confirm") | Confirm; "€160 a year in 2026, unchanged since 2008" |
| "The median price of a house sold in the twelve months to September 2026, €400,000 ... €680,000 in Dún Laoghaire-Rathdown ... €200,000 in Longford (CSO, 18 November 2026)" | SUPPORTED (one word) | warm:165; a6/cso_rppi_september2026.html: "The median price of a dwelling purchased ... was €400,000", release 18 November 2026 | "The median price of a home bought ..." (the CSO figure covers all dwellings, not houses); likewise "the median home" in the next paragraph |
| "Consumer prices rose 4.2 per cent in the year to November 2026" | SUPPORTED | warm:169; cso_cpi_nov2026.html | none |
| "a pint is 27 minutes, two litres of milk ten, a bus fare eight and a half, and the median house about 28,300 hours ... nearly fourteen years of 39-hour weeks" | SUPPORTED (arithmetic) | 6.33/14.15 h = 26.8 min; 2.37 → 10.0 min; 2.00 → 8.5 min; 400,000/14.15 = 28,269 h; ÷ 39 = 725 weeks = 13.9 years of 52 weeks | none (recompute if the wage changes) |
| "a walk across the Ha'penny Bridge, a halfpenny (page 3)" | SUPPORTED; NO DATE | p03 ("The toll was a halfpenny ... abolished in 1919") | "a halfpenny from 1816 (page 3)" |
| "a whole skeleton of the giant deer, £38 in 1847 (page 5)" | SUPPORTED | p05 ("In 1847 ... for £38") | none |
| "the Skellig lighthouses, £41,651 in 1826 (page 11)" | SUPPORTED | p11 ("first shown on 4 December 1826, at a cost of £41,651") | none |
| "the Ardagh hoard, £50 to a bishop (page 12)" | SUPPORTED (Low confidence, see page 12); NO DATE | p12; found:33 (£50 unverified) | "£50 to a bishop, soon after its finding in 1868 (page 12)" |
| "the Crown Jewels, a reward of £1,000 in 1907, never claimed (page 2)" | SUPPORTED | p02 ("a reward of £1,000"; the jewels never recovered) | none |

---

## Page 15 · WORD SEARCH: "Fourteen words English owes to Irish"

| Claim (short quote) | Verdict | Evidence | Suggested fix |
|---|---|---|---|
| Title "FOURTEEN WORDS"; word list GALORE, WHISKEY, BROGUE, BOG, BANSHEE, SHAMROCK, SLEW, BOYCOTT, LEPRECHAUN, COLLEEN, POTEEN, KEEN, TORY, SMITHEREENS | SUPPORTED (count) | 14 words in the list = 14 in the title; plan.md:172 | none |
| GALORE, WHISKEY, BROGUE, BOG, BANSHEE, SHAMROCK, SLEW, LEPRECHAUN, COLLEEN, POTEEN, KEEN, TORY are borrowings from Irish | SUPPORTED | warm:124–132, 136 (all "secure"; whiskey shared with Scottish Gaelic, slew via the US) | none |
| BOYCOTT as a word "English owes to Irish" | CONTRADICTED (it is not from the Irish language) | warm:131: an eponym; page 3 calls Captain Boycott "an Englishman" — the word comes from his English surname, coined in Mayo in 1880. It is owed to Ireland, not to Irish. The intro's "Boycott is a Mayo land agent (page 3)" half-admits it. | Retitle "FOURTEEN WORDS ENGLISH OWES TO IRELAND" and write "Boycott is not Irish at all but an English land agent in Mayo (page 3)"; or replace BOYCOTT with PHONEY ("probably" from fáinne, warm:139) and hedge it |
| SMITHEREENS, "the doubtful one: Irish smidirín and the English word are so alike that the dictionaries cannot say which borrowed from which" | SUPPORTED | warm:137 ("unclear" which language lent to which) | none |
| "Galore is go leor, enough; whiskey is uisce beatha, the water of life; banshee is bean sí, the woman of the fairy mound" | SUPPORTED | warm:124, 125, 128 | none |
| "tory is tóraidhe, an outlaw, an insult thrown at the court party in 1681 that stuck" | SUPPORTED | warm:136 ("pursuer, outlaw"; "Whig insult from 1681"); "court party" is general knowledge | none |

## Page 15 · THE IRELAND QUIZ (questions and answers checked against the pages they cite)

| Claim (short quote) | Verdict | Evidence | Suggested fix |
|---|---|---|---|
| "Every answer is somewhere in this issue. Five easy, six harder, four for the experts" | SUPPORTED | 5 + 6 + 4 = 15 questions | none |
| Q1/A1 safe found open "Saturday 6 July 1907; four days later, on 10 July (pages 1 and 2)" | SUPPORTED | p01 ("Saturday 6 July 1907 ... found to be unlocked"; "Four days later King Edward VII ... arrived"); p02 ("The King arrived on Wednesday 10 July"); computed weekdays agree | none |
| Q2/A2 Clonycavan Man's hair: "A dressing of plant oil and pine resin, from trees of south-western France or northern Spain (page 1)" | SUPPORTED | p01 | none |
| Q3/A3 "A golden plover, on the North Slob in Wexford; the Guinness Book of Records (page 3)"; question date 10 November 1951 | SUPPORTED | p03 | none |
| Q4/A4 "A halfpenny; 1919 (page 3)" | SUPPORTED | p03 | none |
| Q5/A5 "'A flock of famishing crows' (page 4)" | SUPPORTED | p04 (Wynne's letter) | none |
| Q6/A6 "$170; a frontier newspaper reported $710 subscribed (page 4)"; question "record receiving in 1847" | SUPPORTED (wording) | p04: the committee "entered $170 in its printed accounts of 1848"; p04 stat: reached New York "in 1847" | Q6: "How much Choctaw money did the New York relief committee record in its accounts?" |
| Q7/A7 "Up to about 3.6 metres (page 5)" | CONTRADICTED (cross-page) | p05 says the antlers "spanned up to 3.6 metres" but also "The widest antlers ever measured, on a skull from Barmeath Castle ... span 4.26 metres"; so "how wide could they span" has two answers on the page | A7: "Usually up to about 3.6 metres; the widest pair measured spans 4.26 (page 5)" — and page 5 should say "usually spanned up to 3.6 metres" |
| Q8/A8 "The fallow deer (page 5)" | SUPPORTED | p05 | none |
| Q9/A9 "18 July 1888, at Michael Cleary's house at Carrowdoty (page 6)" | SUPPORTED | p06 ("Wednesday 18 July, at the house of Michael Cleary at Carrowdoty"; stat "18 July 1888"); 18 July 1888 was a Wednesday | none |
| Q10/A10 "About seventeen (page 7)" | SUPPORTED | p07 (8.58 to 9.15; "For seventeen minutes") | none |
| Q11/A11 "Thirty-five miles; a few biscuits and a stick of chocolate (page 10)" | SUPPORTED | p10 | none |
| Q12/A12 "Twenty-one; four of them women (page 11)" | SUPPORTED | p11 ("twenty-one people left, four elderly women and seventeen men") | none |
| Q13/A13 "354 (page 12)" | SUPPORTED | p12 (354 is Low confidence; see page 12) | none |
| Q14/A14 "Twenty-three; the green flag (page 12)" | SUPPORTED | p12 | none |
| Q15/A15 "'Tremendous gale in the night' (page 13)" | SUPPORTED | p13 (wording to be confirmed with AOP; see page 13) | none |

## Page 15 · HOW TO PLAY: road bowling, and the ogham panel

| Claim (short quote) | Verdict | Evidence | Suggested fix |
|---|---|---|---|
| "On the back roads of County Cork and County Armagh, and almost nowhere else on earth" | SUPPORTED (Low confidence; overstated) | warm:145 also lists Mayo, Limerick, Waterford, Louth, Tyrone, Wexford, and emigrant play in America and Canada | "mainly on the back roads of County Cork and County Armagh" |
| "The ball, called the bowl in Cork and the bullet in Armagh, is solid iron, 28 ounces, about 18 centimetres round" | SUPPORTED (regional names not in notes) | warm:145 ("The bowl, or 'bullet' ... 28 ounces (794 g), about 18 cm round") | none |
| "usually two or three kilometres with bends ... fewest throws ... farthest past it wins" | SUPPORTED | warm:145 | none |
| Butt, tuft of grass in Armagh, "broken butt", "the throw counts for nothing" | SUPPORTED (penalty not in notes) | warm:145 | none |
| Road shower, sop, "splits the sop"; loft over the bend, lost and retaken | SUPPORTED | warm:145 | none |
| "Cork players run up and whirl the arm over ... Armagh players throw underarm off a run"; "Fág an bealach!" | SUPPORTED | warm:145 (spelt "Fág a' bealach") | none |
| "A match is a score, from the twenty throws it once allowed ... a bowl of odds" | SUPPORTED | warm:145 | none |
| "at least three hundred years old; one theory brings it in with Dutch soldiers in the 1690s" | SUPPORTED | warm:145 (17th century; Williamite Dutch troops, press) | none |
| "Ból Chumann na hÉireann ... founded at Enniskeane in West Cork in 1954; Cork and Armagh first met for the All-Ireland in 1963 ... King and Queen of the Roads" | SUPPORTED | warm:145 | none |
| "Mick Barry of Cork, who died in 2014, won eight All-Irelands" | SUPPORTED | warm:145 (1919–2014) | none |
| "and once lofted a bowl clean over the Chetwynd viaduct outside the city" | NOT IN NOTES | widely told (general knowledge), not sourced in the notes | Source it (e.g. the *Irish Examiner* obituary of 2014) or "and is remembered for lofting a bowl over the Chetwynd viaduct" |
| Stat "28 ounces ... two or three kilometres" | SUPPORTED (and removed by `_layout`, so not printed) | warm:145 | none |
| "the twenty letters of the oldest Irish alphabet, cut into the edges of standing stones in the fourth to sixth centuries" | SUPPORTED | warm:117, 119 | none |
| "mostly in Cork and Kerry, where about 400 of them survive" | CONTRADICTED | warm:119: "About 400 orthodox inscriptions" in all (Ireland, Wales, Scotland, Man, Devon and Cornwall), "most in Munster (Cork and Kerry c.60 per cent)" — about 240 in Cork and Kerry, not 400 | "about 400 of them survive, most in Cork and Kerry" |
| "a group of one to five strokes set to the right of a line, to the left of it, across it, or notched on it. Start at the bottom and read upwards ... continues over the top and down" | SUPPORTED | warm:117 | none |
| "Nearly every stone says the same thing, the name of a man and of his father" | SUPPORTED | warm:118 ("X MAQI Y") | none |
| "There is no P in the old alphabet, and no J, V, W, X or Y: use ... B for P, I for J or Y, F for V or W. A C does for K, and Q is a letter of its own" | SUPPORTED (B for P differs) | warm:118: no original P ("use pín", a later letter), J (I), V (fearn), X, Y (I); K = coll, Q = ceirt; warm:117 gives fearn as "F/W" | none (B for P is a fair choice within the twenty letters) |
| "A name of six letters takes about a span of stone, which is why the kings of Munster kept theirs short" | NOT IN NOTES (invented as fact) | Nothing supports either half; reads as a joke stated as history | Cut "which is why the kings of Munster kept theirs short" |
| Ogham caption "four groups of five letters, read from the bottom up, after McManus (1991)" | SUPPORTED | warm:116 | none |
| Bowling drawing caption (butt, road shower, sop, lofted bowl) | SUPPORTED | warm:145 | none |

---

## Page 16 · Next month: Mexico (teaser, deck and picture)

No research notes exist for Issue 004 (plan.md:181, 185 say the four facts are to be confirmed before Issue 004 is planned). Checked against general knowledge only; the Wikipedia checks planned for Parícutin were blocked when en.wikipedia.org answered 429.

| Claim (short quote) | Verdict | Evidence | Suggested fix |
|---|---|---|---|
| "On the afternoon of 20 February 1943 a farmer named Dionisio Pulido was working his cornfield near the village of Parícutin in Michoacán when the ground opened and began to smoke" | NOT IN NOTES (correct) | general knowledge | none |
| "By the next morning there was a cone ten metres high" | NOT IN NOTES (uncertain) | Published figures for the first day vary (accounts give anything from about 10 to 50 metres within 24 hours) | Confirm in Issue 004's research, or "By the next morning there was a cone taller than a house" |
| "It erupted for nine years, buried two villages in lava, leaving one church tower standing out of the black rock" | NOT IN NOTES (broadly correct) | general knowledge: 1943–1952; Parícutin and San Juan Parangaricutiro; the San Juan church front and towers stand out of the lava | "leaving a church front standing out of the black rock" (it is the façade with its towers, not one tower) |
| "is the only volcano whose whole life, from birth to extinction, has been watched by scientists" | NOT IN NOTES (unattributed superlative; doubtful) | Surtsey, Iceland (1963–67), was watched by scientists from first eruption to its end; Parícutin is usually called "one of the few" or "the first" | "one of the very few volcanoes whose whole life, from birth to the end of its eruption, has been watched by scientists" |
| "When the tunnels for Mexico City's underground railway were dug in the 1960s, the workers at Pino Suárez station struck a small round Aztec temple to the wind god. The station was built around it. Passengers change trains beside it every day." | NOT IN NOTES (correct) | general knowledge: the Ehécatl temple, found 1967, in the Line 1–2 interchange | none |
| "monarch butterflies that have never been there fly thousands of kilometres south from Canada and the United States to the same few hillsides of fir forest in the mountains of Michoacán ... Scientists did not find the place until 1975" | NOT IN NOTES (correct) | general knowledge (oyamel fir forests; the 1975 finding by Brugger and Aguado, published 1976). The reserve straddles Michoacán and the State of Mexico. | "in the mountains of Michoacán and the State of Mexico" |
| "The capital stands on the bed of a lake the Aztecs built their city in ... parts of it sink by tens of centimetres a year. The cathedral leans; the opera house has gone down by the height of a room" | NOT IN NOTES (correct in substance) | general knowledge (Lake Texcoco; up to about 35–50 cm a year in the worst areas; the Palacio de Bellas Artes has sunk several metres) | "the Palacio de Bellas Artes, its opera house, ..." if precision is wanted |
| "Also in Issue 004: ... a game played with a rubber ball three thousand years ago" | NOT IN NOTES (correct) | general knowledge (Mesoamerican ballgame, rubber balls from c. 1600 BC) | none |
| Deck "Issue 004 crosses the Atlantic on 1 April"; kicker "IN ISSUE 004 · MEXICO · APRIL 2027" | SUPPORTED | plan.md:181 | none (see Evergreen) |
| Caption "Popocatépetl, 5,400 metres, the smoking mountain of the Aztecs, seventy kilometres south-east of Mexico City. It has been erupting on and off since 1994." | NOT IN NOTES (correct; present perfect) | general knowledge (about 5,400 m; Nahuatl "smoking mountain"; active since December 1994) | "It has erupted on and off since 1994" is fine; the picture itself is not yet chosen (CREDITS.md:52 "to confirm") |
| Credit "PHOTOGRAPH: SEE CREDITS" | CONTRADICTED (placeholder) | CREDITS.md:52: no photograph chosen; every picture in the issue names its author and licence | Choose the photograph and print "PHOTOGRAPH: <AUTHOR>, <YEAR> · <LICENCE>" |

## Page 16 · AT THE ANNIVERSARY · Brendan Behan, 1923–1964

| Claim (short quote) | Verdict | Evidence | Suggested fix |
|---|---|---|---|
| Kicker "BRENDAN BEHAN, 1923–1964" | SUPPORTED | DIB:3, 17 | none |
| "died in the Meath Hospital, Dublin, on 20 March 1964. He was forty-one" | SUPPORTED | DIB:17; 9 February 1923 to 20 March 1964 = 41 years | none |
| "His funeral to Glasnevin, with full IRA honours, was one of the largest the city had seen" | SUPPORTED | DIB:17 | none |
| "born on 9 February 1923 in Holles Street hospital, the eldest of the five children of a house painter then in prison as a republican" | SUPPORTED | DIB:3 | none |
| "a nephew of Peadar Kearney, who wrote the words of the national anthem" | SUPPORTED | DIB:3 | none |
| "He joined the Fianna, the IRA's junior wing, at eight and the IRA itself at sixteen" | SUPPORTED | DIB:7 | none |
| "in November 1939, without anyone's orders, took himself to Liverpool with explosives, where he was arrested within days" | SUPPORTED | DIB:7 ("without the sanction of his superiors ... quickly arrested") | none |
| "Being too young for prison, he was sent for three years to Borstal" | SUPPORTED (Low confidence; wording) | DIB:7: "held for some months in Walton gaol and then, because of his age, sentenced to three years' Borstal detention" — he was in prison, on remand, first | "After some months in Walton gaol he was sentenced, because of his age, to three years in Borstal" |
| "most of it at Hollesley Bay in Suffolk, and most of it, by his own account, he enjoyed" | SUPPORTED | DIB:7 ("most of which he enjoyed"); Suffolk is general knowledge | none |
| "Deported home in 1941, he fired shots at policemen in Dublin within six months and was sentenced to fourteen years, of which he served under five" | SUPPORTED | DIB:7 | none |
| "He came out with poems in Irish, three fine short stories and the makings of two books" | SUPPORTED (Low confidence; timing) | DIB:9: wrote "a good deal while confined"; "some dozen poems in Irish"; three short stories published 1950–53; the two projects (the Borstal novel and the execution play) | "After prison came poems in Irish, three fine short stories and the makings of two books" |
| "The Quare Fellow, a play about the night before a hanging, opened at the tiny Pike Theatre in Dublin in 1954" | SUPPORTED | DIB:11 | none |
| "the year he married the painter Beatrice Salkeld" | SUPPORTED / NOT IN NOTES ("painter") | DIB:11: Beatrice Salkeld, "daughter of the artist Cecil Salkeld"; the DIB text here does not call her a painter (she was one, general knowledge) | none, or "Beatrice Salkeld, a painter's daughter and a painter" |
| "in Joan Littlewood's London production of 1956 made him famous" | SUPPORTED | DIB:11 | none |
| "a drunken television interview that year made him more so, and taught him, the Dictionary of Irish Biography observes, 'the promotional value of alcoholic outrage'" | SUPPORTED | DIB:11 (verbatim; the DIB does not give the year, 1956 is general knowledge) | none |
| "An Giall, written in Irish in 1958, became The Hostage in London" | SUPPORTED | DIB:13 | none |
| "Borstal Boy, published the same year, is his masterpiece, and his last completed book" | SUPPORTED | DIB:15, 17 | none |
| "He drank as a diabetic knowing what it would do, signed himself out of hospitals, and was avoided in the pubs where he had once been applauded" | SUPPORTED | DIB:17 | none |
| "The books are still in print and still funny" | NOT IN NOTES (present tense) | — | none (before-press.md accepts it) |

## Page 16 · Subscribe, Corrections & Letters, How this paper is made

| Claim (short quote) | Verdict | Evidence | Suggested fix |
|---|---|---|---|
| "The first year, one country a month: Japan, Egypt, Ireland, Mexico, Iceland, ..." | SUPPORTED (internal) | Issues 001 Japan, 002 Egypt, 003 Ireland in `issues/`; 004 Mexico per plan.md:181 | none |
| "the address is printed inside the front cover of every issue"; "write to the address inside the front cover" | CONTRADICTED (internal) | No address appears anywhere in pages 1–16 of this issue's copy, and a newspaper has no front cover | Print the address on page 2 (or here) and say "on page 2", or give the address in this box |
| "No corrections to Issue 002, Egypt, have reached us" | SUPPORTED (as of press) | before-press.md | none |
| "sixteen pages of 332 by 475 millimetres" | SUPPORTED | js/core.js broadsheet 332 × 475 | none |
| "chiefly the National Library of Ireland, the Library of Congress and the photographers of Wikimedia Commons" | SUPPORTED | images/CREDITS.md (LOC p10; NLI pp. 6, 11; Commons) | none |
| "We print rumour as rumour and superlatives with their owner's name attached" | CONTRADICTED (internal) | Unattributed superlatives on these pages: p12 "the finest thing ever made in Ireland", "the finest piece of metalwork to survive from early Christian Europe", "The finest thing made in Ireland"; p13 "the best-remembered in Irish history", "the first weather observation ever telegraphed"; p16 "the only volcano whose whole life ... has been watched" | Fix those sentences (see Open items) so this one stays true |
| "Nothing in this issue depends on the month it was printed except the two dated panels on page 14" | CONTRADICTED (internal) | See Evergreen below: p13 "as this issue went to press"; p12 "Kilkenny have won it thirty-six times" and "a Gaelic football final in September"; p16 Popocatépetl caption, the corrections line | Fix the sentences listed below, or add "and the records and counts that carry their own year" |
| "Issue 003 was researched and written in December 2026 and January 2027" | SUPPORTED | research notes dated 14 December 2026 | none |

---

## Evergreen: sentences outside the two dated panels that depend on when they are read

| Page | Sentence | Risk | Suggested fix |
|---|---|---|---|
| 12 | "anyone who has watched a Gaelic football final in September" | Already out of date: the final has not been in September since 2018 (WP Sam Maguire Cup) | "anyone who has watched an All-Ireland football final" |
| 12 | "Kilkenny have won it thirty-six times" | Wrong as soon as Kilkenny win again (the 2027 final is in July, four months after this issue) | "Kilkenny had won it thirty-six times by 2026, more than any other county" |
| 12 | "the man who lifts the cup in July"; "The All-Ireland final is played at Croke Park in Dublin in July" | The July date is the GAA's calendar since 2022 (warm:34) and has changed twice since 2018 | "in high summer", or "has been played in July since 2022" |
| 12 | "now has some 2,200 clubs in Ireland and 400 more abroad"; "in front of 82,300" | Slow-moving counts (before-press.md accepts); the press already reports 500 abroad (warm:56) | "some 2,200 clubs in Ireland and hundreds more abroad" |
| 12 | "It is there now, in the Treasury room of the National Museum of Ireland" | Displays move | none, or "It is in the National Museum of Ireland" |
| 13 | "the warmest year, as this issue went to press, was 2023" | Explicitly time-bound; contradicts the colophon | "the warmest year in the record up to 2025 was 2023" |
| 13 | "The hottest day since the readings began was 21 July 2021"; "The wettest month ... was October 2023"; "The coldest month in the whole run is still January 1814" | Records that a later reading supersedes | "Up to 2025 the hottest day ... was ..." (one clause covers all three) |
| 13 | "but the person still goes out" and the opening's present tense | AOP has said automation is a "long term plan" (ledger:65) | none for now; re-check at any reprint |
| 16 | "It has been erupting on and off since 1994" (Popocatépetl) | Present perfect about an active volcano | "It reawoke in 1994" |
| 16 | "No corrections to Issue 002, Egypt, have reached us" | True only at press time (before-press.md handles it) | none |
