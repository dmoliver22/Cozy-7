# Issue 008 India: the regular pages. Strange but True (p. 3), The Table, What Things Cost and The Month Ahead (p. 14), Games (p. 15)

**Tags**
- [primary] the document itself, or a translation of it published by its first editor (Blochmann's Ain, Fleet's inscriptions).
- [institutional] museum, university, government, NASA, national library. Archive.org and Wellcome catalogue records count here.
- [scholarly] a peer-reviewed paper or an academic book.
- [press]
- [Wikipedia-only]
- [enthusiast/unverified]
- Suffix "via search": seen only in a search-engine snippet or summary; the page was not opened.
- Suffix "via WebFetch": my only WebFetch attempt failed (see Blocked), so no fact here rests on WebFetch.
- [from memory]: my own background knowledge, not checked in this session. Do not print it without a check.
- "[OCR]" after a quotation: read only in archive.org's OCR text, not on a page image. A quotation without that mark was read on a page image. Only Mann pp. 17–18 and the Hobson-Jobson title page were seen as page images.
- "[our calculation]": I worked it out myself. The method and script are given.

Researcher F. Where sources disagree, both are given.

**Files**
- Downloads (untrusted data): /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-F/. The request log is _requests.log there: 65 requests, all HTTP 200.
- Scripts in /tmp/claude-0/s/504754327388/scratchpad/issue008/scripts/:
  - F_get.sh: one logged request after a 3-second pause, without -L.
  - F_pre.py: pulls the text out of an archive.org stream page.
  - F_hj.sh
  - F_crop.py
  - F_almanac.py: Moon phases, Delhi sun times, the Perseids and the eclipses.
  - F_eclipse.py: eclipse contact times for nine cities.
  - F_onam.py: Chingam and Thiruvonam.
  - F_kaprekar.py
- OCR texts used, in dl-F:

| File | Book |
|---|---|
| hj1886.txt | Hobson-Jobson, 1903 edition |
| ainB.txt | Ain vol. I, Blochmann |
| ain1.txt | Ain vol. II, Jarrett |
| strachey.txt | Strachey |
| shamp.txt | Dean Mahomed, *Shampooing* |
| travels.txt | Dean Mahomed, *Travels* |
| cong27.txt | Congreve 1827 |
| dirom.txt | Dirom 1793 |
| kaye.txt | Kaye 1918 |
| robinson.txt | Robinson 1841 |
| cu441.txt | Mann 1918 |
| bomgaz1.txt | Bombay Gazetteer 1909 |
| fleet.txt | Fleet, CII III |
| murray.txt | Murray 1913 |
| culin.txt | Culin 1898 |
| riddell.txt | Riddell 1852 |

## Method and limits

**Read directly (archive.org stream OCR unless stated)**
- **Abu'l-Fazl, *Ain-i-Akbari*, vol. I, tr. H. Blochmann (Calcutta: Asiatic Society, 1873).**
  - Copy: archive.org `in.ernet.dli.2015.32526`, https://archive.org/details/in.ernet.dli.2015.32526.
  - Sections read: Ain 22 (water, pp. 55–57); Ain 23 (kitchen, pp. 57–59); Ain 24 (recipes, pp. 59–60); the copper coins (dam); Ain 51 (the ser); chaupar (pp. 303–304); the List of Plates.
  - All [OCR]. The page images are on a server that is not on the allowlist.
- **Ain vol. II, tr. H. S. Jarrett (1891).** archive.org `ainiakbarivolum00mubgoog`. Lonar and the black-boned fowls. [OCR]
- **Hobson-Jobson, Yule & Burnell, new edition by W. Crooke (London: John Murray, 1903).**
  - archive.org `hobsonjobsonbein00yuleuoft`, https://archive.org/details/hobsonjobsonbein00yuleuoft.
  - **The record says 1886, but the title page (viewed) reads "NEW EDITION EDITED BY WILLIAM CROOKE, B.A. … LONDON JOHN MURRAY … 1903".** Crooke's additions are in square brackets, and unbracketed text is the 1886 text.
  - Page numbers come from the OCR running heads; the entry pages were not seen as images.
- **Sir John and Richard Strachey, *The Finances and Public Works of India from 1869 to 1881* (London: Kegan Paul, 1882), pp. 218–225.** archive.org `financespublicwo00strauoft`.
- **Sake Dean Mahomed:**
  - *The Travels of Dean Mahomet* (Cork, 1794), vol. I. Wellcome copy on archive.org, `b28742898`.
  - *Shampooing; or, Benefits Resulting from the Use of the Indian Medicated Vapour Bath*, 3rd edn (Brighton, 1838). archive.org `shampooingorben00mahogoog`.
- **Sir William Congreve:**
  - *A Treatise on the General Principles, Powers, and Facility of Application of the Congreve Rocket System* (London, 1827). archive.org `10220954bsb`.
  - *The Details of the Rocket System* (1814; British Aircraft Corporation facsimile). archive.org `detailsrocketsy00Cong`. No India passage.
- **Alexander Dirom, *A Narrative of the Campaign in India which terminated the War with Tippoo Sultan, in 1792* (London, 1793).** archive.org `10359696bsb`. The glossary and the night attack on Seringapatam.
- **G. R. Kaye, *The Astronomical Observatories of Jai Singh* (Calcutta: ASI, 1918).** archive.org `in.gov.ignca.29270`, pp. 12, 52, 57.
- **Major Wm. Robinson, *A Descriptive Account of Asam* (Calcutta, 1841), pp. 133–140.** archive.org `india.history.resource.40285`.
- **Harold H. Mann, *The Early History of the Tea Industry in North-East India* (Calcutta, 1918).**
  - archive.org `cu31924013772441`.
  - pp. 6–7 [OCR]; **pp. 17 and 18 read on page images** (BookReader, leaves 0018–0019).
- ***Gazetteer of Bombay City and Island*, vol. I (Bombay, 1909).** archive.org `in.gov.ignca.30445`. The railway passage. The OCR is badly garbled.
- **J. F. Fleet, *Corpus Inscriptionum Indicarum* vol. III, *Inscriptions of the Early Gupta Kings* (Calcutta, 1888), No. 32, pp. 139–142.** archive.org `dli.csl.8714`.
- **H. J. R. Murray, *A History of Chess* (Oxford, 1913), pp. 51–53.** archive.org `AHistoryOfChessHJRMurray`.
- **Stewart Culin, "Chess and Playing-Cards", *Report of the U.S. National Museum for 1896* (Washington, 1898), pp. 851–854.** archive.org `chessplayingcard00culi`. A US federal work, quoting Herklots, *Qanoon-e-Islam* (1832).
- **R. Riddell, *Indian Domestic Economy and Receipt Book*.**
  - Wellcome copy on archive.org, `b21529942`.
  - archive.org dates it 1852, and the text carries a "Preface to the Third Edition".
  - "Kitcherie" is on p. 406 [OCR].
- **Wellcome Collection API, picture searches:** "snakes and ladders", "Mahomed shampooing", "tea Assam", "cook India gouache", "observatory Delhi", "Seringapatam", "railway Bombay", "Akbar" and "Qutb".
  - Three searches returned nothing: "iron pillar Delhi", "pachisi" and "chaupar".
  - The OR query returned 0, and "Kutub" returned junk.
  - Seven pictures were viewed and zoomed: L0079473, V0003787, b11831224_0001, V0024773, V0046057, V0046171, and the NASA Lonar image.
- **NASA Images API:** "Lonar". **archive.org:** NASA Earth Observatory mirror `lonar_ast_2004334`.
- **Local calculations, with no network:**
  - Moon phases, sunrise and sunset, the Perseid solar longitude, the solar eclipse of 2 August 2027 for nine cities, and the penumbral lunar eclipse of 17 August 2027. PyEphem 4.2.1.
  - Thiruvonam 2027 (Lahiri ayanamsa, approximated).
  - Kaprekar's routine over all 10,000 numbers.
  - Akbar's ser in grams.
- **Web searches: 12** (the brief's budget):
  - the iron pillar;
  - dabbawala Six Sigma;
  - Kaprekar;
  - gyan chaupar;
  - the RBI reference rate;
  - CPI;
  - the minimum wage;
  - the DoPT holiday list (twice);
  - the Taj Mahal fee and Delhi Metro fare;
  - the 1839 tea sale;
  - A. O. Hume and the customs hedge.

  **One WebFetch** (old.iupac.org) failed with ENOTFOUND. I did not retry it.

**Limits and honesty notes**
- **Every price in Part C is "via search".** Every official host for prices is outside the allowlist, so none was opened. All of Part C needs the second round.
- **Two requests went outside the brief's pattern, though both were on listed storage servers.** The brief allows archive.org stream text, metadata, advancedsearch and BookReader page images.
  - Request #27 fetched an item file directly: `ia903201…/lonar_ast_2004334_lrg.jpg`.
  - Request #52 fetched `ia801606…/cu31924013772441_scandata.xml` directly.
  - Neither was a /download/ link. I note them in case the coordinator counts them as breaches. I made no further requests of this kind.
- Not read at all:
  - Wikipedia and Commons (banned). No Commons File: names are given here, because I did not search Commons.
  - Moxham, *The Great Hedge of India* (2001, in copyright).
  - Schmidt-Madsen's thesis.
  - Topsfield.
  - Balasubramaniam's papers on the iron pillar.
  - The Cleveland and Met images. Their archive.org servers are not on the allowlist, and the Met API is banned.
  - The Art Institute of Chicago (host not on the allowlist, so not requested).
- No proxy refusals, no 429s.

---

# PART A — STRANGE BUT TRUE (p. 3): 17 candidates, ranked

The ranking weighs the quality of the source, then surprise, then the picture. Nos. 1–9 are my suggested nine; Nos. 10–17 are reserves.

## A1. The Great Hedge: a customs line across India, 2,300 miles long, to tax salt

**Facts**
1. Strachey 1882, p. 219 [primary: Sir John Strachey was a finance member of the Government of India] [OCR]. Salt was taxed at different rates in different provinces. From 1869 to 1877 the duty was "Rs. 3-4 per maund (82 lbs.)" in Lower Bengal, Rs. 3 in the upper provinces, and Rs. 1-13 in Madras and Bombay. To stop cheaper salt crossing, "there grew up gradually a monstrous system to which it would be almost impossible to find a parallel in any tolerably civilised country." https://archive.org/details/financespublicwo00strauoft
2. Same page: "A customs line was established, which stretched across the whole of India, which in 1869 extended from the Indus to the Mahanadi in Madras, a distance of 2,300 miles; and it was guarded by nearly 12,000 men and petty officers, at an annual cost of 162,000l." [primary, OCR]
3. Same page, quoting the Commissioner of Inland Customs' report for 1869–70 [primary, OCR]: "'The line … is divided into 110 beats, each presided over by a patrol, and watched from 1,727 guard-posts. A very perfect system of patrolling exists, and, except in some wild portions of the Central Provinces (where tigers bar the way alike to smuggler and customs officer after dark), goes on with unabated vigilance night and day.'"
4. pp. 219–220 [primary, OCR]:
   - Before the last changes it still ran "from a point north of Attock on the Indus to the frontier of Berar, a distance of more than 1,500 miles, and was guarded by some 8,000 men. If put down in Europe, it would have stretched from London to Constantinople."
   - "Along the greater part of its extent it consisted of a huge material barrier, which Mr. Grant Duff, speaking from personal observation, said could be compared to nothing else in the world except the great wall of China; it consisted principally of an immense impenetrable hedge of thorny trees and bushes, supplemented by stone walls and ditches, across which no human being or beast of burden or vehicle could pass without being subjected to detention and search."
5. p. 220: "A similar line, 280 miles in length", ran in the Bombay Presidency "from Dohud to the Runn of Cutch" [primary, OCR].
6. p. 225: "on April 1, 1879, the whole customs line, with a small exception on the Indus, was abolished" [primary, OCR].
7. A. O. Hume (later a founder of the Indian National Congress [from memory]) was Commissioner of Inland Customs. One source says from 1867 to 1870, another 1868 [Wikipedia-only via search; amusingplanet/livehistoryindia via search: press/enthusiast]. G. H. M. Batten succeeded him in 1870 [via search]. **Strachey does not name him.**
8. Roy Moxham's *The Great Hedge of India* (2001) re-found the hedge's line and a surviving fragment [from memory]. He cites the annual "Report on the Administration of the Inland Customs Department" (Allahabad, 1868–1878) [via search: Avery Review].

**Myth check**
- **"2,300-mile hedge" is wrong.** 2,300 miles is the whole customs line of 1869. Strachey says only that the barrier was a hedge "along the greater part of its extent" of the later, reduced line of more than 1,500 miles. The hedge alone is often given as about 1,100 miles [press via search; not checked].
- Write "a customs line 2,300 miles long, much of it a thorn hedge".
- "Visible from space" or "as long as the Great Wall" are modern embroideries. Grant Duff compared it to the Great Wall in kind, not length.
- Moxham's claim of a surviving fragment is [from memory].

**Quotations:** Strachey 1882, public domain everywhere, so long quotation is fine. Moxham is in copyright: paraphrase only, with credit.

**Emotion:** astonishment.

**Five tests:** two sentences ✔; physical reaction ✔ (the tigers); beyond page one ✔; real document ✔ (Strachey p. 219, and the Commissioner's report quoted there); evergreen ✔.

**Retelling:** In 1869 the British ran a customs line 2,300 miles across India, guarded by nearly 12,000 men, to stop untaxed salt crossing from one province to another; much of it was "an immense impenetrable hedge of thorny trees and bushes". Its own commissioner reported that in parts of the Central Provinces tigers barred the way "alike to smuggler and customs officer after dark".

**Pictures**
1. **Drawn by the paper (recommended).** A plain strip diagram: a line labelled "1,500 miles", laid from London to Constantinople. This is Strachey's own comparison, and a map of Europe avoids any map of India's borders. Or a cross-section of a thorn hedge with ditch and guard-post, unlabelled as to place.
2. Strachey p. 219 as a page image of the document. **Blocked:** the item is on ia600903/ia800903, not on the allowlist.
3. No contemporary photograph or drawing found. Wellcome has nothing under these terms; I did not search other hosts.

## A2. Akbar's chaupar marathon: sixteen games, three months, and a cup of wine for the restless

**Facts**
1. Ain-i-Akbari, Blochmann vol. I, pp. 303–304 [primary in translation, OCR]:
   - "From times of old, the people of Hindustan have been fond of this game." Sixteen pieces in four colours, and three dice.
   - A piece home is "pukhtah (ripe)"; "rasidah, or arrived".
   - Of the grandees: "often as many as two hundred players, and no one was allowed to go home before he had finished sixteen games, which in some cases lasted three months. If any of them lost his patience and got restless, he had to drink a cup of wine."
2. Same: "His Majesty … weighs the talents of a man, and teaches kindness" through play [primary, OCR]. Akbar invented a variant, "Chandal Mandal", for 16 players with 64 pieces [primary, OCR].
3. Abu'l-Fazl completed the Ain around 1595–1598 [from memory]. Blochmann's translation is 1873 (PD).

**Myth check**
- **"Akbar played with slave girls as living pieces on the giant board at Fatehpur Sikri" is not in Abu'l-Fazl.** It appears in Blochmann's own 1873 List of Plates, note to Plate XVII: "some were made of inlaid stones on the ground in an open court yard, as in Fathpur Sikri, and slave girls were used instead of pieces" [primary for Blochmann's statement, OCR].
- Grade: a 19th-century tradition reported by the translator, not attested by the Ain. A paved chaupar board in a courtyard at Fatehpur Sikri does exist [from memory]; any photograph of it is "ASI: check".
- The marathon and the wine come from Abu'l-Fazl himself. They are about the grandees, not about Akbar's own play.

**Quotations:** Blochmann 1873, PD.

**Emotion:** laughter.

**Five tests:** ✔ two sentences; ✔ laugh; ✔ beyond page one; ✔ real document (the Ain); ✔ evergreen.

**Retelling:** Akbar's court historian records that the grandees played chaupar, often two hundred at a time, and nobody could go home before finishing sixteen games, which "in some cases lasted three months". Anyone who "lost his patience and got restless" had to drink a cup of wine.

**Pictures**
1. **Drawn by the paper.** A chaupar/pachisi cross board. Culin 1898, pp. 852–853, quoting Herklots 1832 [primary, OCR; US federal work]: four rectangles of "three rows of eight squares each" around a central square, and "twelve privileged squares … marked with a cross". This is easy to draw exactly.
2. Cleveland Museum of Art, "Couple Playing Chaupar on a Terrace", c. 1790–1800, Pahari (Kangra).
   - CC0, item `clevelandart-1936.683-couple-playing-chaup`, file 1936.683_full.jpg.
   - **Not viewed:** it is on ia600100/ia800100, not on the allowlist. Cannot be recommended until viewed.
3. Wellcome V0046057 (see E3): a board game on a palace terrace, but **it is chess, not chaupar**. Do not use it for this story.

## A3. The first Assam tea sold in London for 34 shillings a pound

**Facts**
1. The Tea Committee announced that "the tea shrub is beyond all doubt indigenous in Upper Assam, being found there through an extent of country of one month's march … from Sadiya and Beesa to the Chinese frontier province of Yunnan". They called it "by far the most important and valuable [discovery] that has ever been made in matters connected with the agricultural or commercial resources of this empire". Source: Letter to the Government of India, 24 December 1834, quoted in Mann 1918, p. 7 [primary quoted in scholarly, OCR].
2. Mann p. 6 [scholarly, OCR]:
   - Tea was known in the Singpho country "at least since 1815" (Latter), in 1818 (Gardner), and in 1824 (Bruce, who grew it at Sadiya in 1826).
   - "there seems to have been an extraordinary reluctance on the part of the botanical authorities in Calcutta to acknowledge the existence of tea in India."
   - Lieutenant Charlton sent seed, fruit and leaves on 8 November 1834, and the plants were identified "with certainty as tea".
3. Robinson 1841, pp. 133–140 [primary, OCR]:
   - "The Singphos have long known and drank the tea". They sun-dried the leaves and rammed them into hollow bamboos, which were smoked, and the tea was "said to keep good for years".
   - Twelve boxes of the 1838 manufacture went to England.
4. **Mann p. 17, read on the page image** [scholarly, quoting the *Asiatic Journal*, 1839]:
   - The tea was "put up by the East India Company to public sale in the commercial sale rooms, Mincing Lane, on the 10th January, 1839". "The lots were eight, three of Assam souchong, and five of Assam pekoe."
   - "The first bid was 5s. per lb … After much competition it was knocked down for 21s. per lb., the purchaser being Captain Pidding."
   - The other souchong lots went for 20s and 16s. The pekoe went for 24s, 25s, 27s 6d and 28s 6d.
   - "For the last lot (pekoe) a most exciting competition took place,—there were nearly sixty bids made for it. It was at last knocked down at the extraordinary price of 34s. per lb."
   - Pidding "has therefore become the sole proprietor of the first importation of Assam tea. This gentleman, we understand, has been induced to give this enormous price for an article that may be produced at 1s. per lb., by the public-spirited motive of securing a fair trial to this valuable product of British Assam."
   - (The 16s reading is now confirmed on the image.)
5. Mann p. 17 [scholarly, page image]: "the prices given were purely for the sake of advertisement. The tea was not good but it was a curiosity". A second lot of 95 packages followed, and 85 were sold on 17 March 1840.
6. Mann p. 18 [page image]: the 1840 tea was "valued from 2s. 11d. to 3s. 3d. per lb" but still went for "a fancy price nearly all going between 8s. and 11s." Messrs Twinings (letter of 12 February 1840) judged that Assam "is capable of producing an article well suited to this market".
7. "Eight chests, containing about 350 lbs." [summary of the *Asiatic Journal* via Mann, OCR, from my earlier reading]. 350 lb ≈ 159 kg [our calculation].

**Myth check**
- "The British discovered tea in India" is wrong: the Singpho were already making and drinking it (Robinson; Mann).
- "Robert Bruce discovered Assam tea in 1823" is a family tradition [from memory]. Mann gives 1824 for Bruce, and cites earlier reports from 1815.
- The 34s price was an advertising stunt (Mann's own words), not a market price.
- Maniram Dewan's role is [from memory]; not in the pages read.

**Quotations:** Mann 1918. Mann died in 1961, so the work is PD in India (60 years after death) and in the US (published before 1930). The *Asiatic Journal* of 1839 is PD.

**Emotion:** surprise.

**Five tests:** ✔ two sentences; ✔ (the absurd price); ✔ beyond page one; ✔ real document (page image of Mann p. 17); ✔ evergreen.

**Retelling:** On 10 January 1839 the first Assam tea was auctioned at Mincing Lane, and after "nearly sixty bids" the last lot went for "the extraordinary price of 34s. per lb." The buyer, Captain Pidding, paid it for tea that "may be produced at 1s. per lb."

**Pictures**
1. **Mann p. 17, the page itself.**
   - Item page: https://archive.org/details/cu31924013772441 (leaf 0018).
   - Direct file: https://ia801606.us.archive.org/BookReader/BookReaderImages.php?zip=/31/items/cu31924013772441/cu31924013772441_jp2.zip&file=cu31924013772441_jp2/cu31924013772441_0018.jpg&id=cu31924013772441&scale=1. I fetched scale=2, 919×1348 grey. Scale 1 should be about 1838×2696 [estimate].
   - Shows the printed page "( 17 )" with the sale account.
   - PD (Mann d. 1961; Calcutta 1918). Good as a one-column clipping.
2. **Wellcome mv3s3bt6**, "Nine scenes showing tea cultivation and preparation on an Indian plantation".
   - Engraving by T. Brown after J. L. Williams (Blackie & Son), dated 1850 by Wellcome.
   - Item page: https://wellcomecollection.org/works/mv3s3bt6. Direct file: https://iiif.wellcomecollection.org/image/b11831224_0001.jp2/full/max/0/default.jpg, **6855×5427**.
   - Public Domain Mark (19th-century engraving). Viewed.
   - The plate heading reads "TEA—ITS CULTIVATION AND PREPARATION". Most panels show stereotyped Chinese workers.
   - One panel is captioned "NEW STATION, ROSEKANDY, COOLIE LINES ASSAM": thatched long houses, rows of bushes, Europeans in pith helmets in front. A crop is about 2720×1800 px.
   - Another panel is captioned "COOLIES ASSAM".
   - **Editor: the captions use "coolie", a slur today, and the panels depict indentured labour.** Use only with a caption that says so. The "1850" date is Wellcome's, and the Rosekandy station suggests later (Cachar) [from memory]: treat the date as uncertain.
3. Drawn: a hollow bamboo of Singpho tea (Robinson), or a tea chest stencilled "ASSAM 1839". No animals.

## A4. Pyjamas with feet "because of the White Ants" (and other Hobson-Jobson words)

**Facts** (Hobson-Jobson 1903; unbracketed text is from the 1886 first edition) [primary, OCR; page from running heads]
1. **PYJAMMAS**, p. 748–749:
   - "Hind. pāe-jāma … lit. 'leg-clothing.' A pair of loose drawers or trowsers, tied round the waist."
   - "It was adopted from the Mahommedans by Europeans as an article of dishabille and of night attire".
   - "It is probable that we English took the habit like a good many others from the Portuguese."
   - "The word is now used in London shops. A friend furnishes the following reminiscence: 'The late Mr. B——, tailor in Jermyn Street, some 40 years ago, in reply to a question why pyjammas had feet sewn on to them (as was sometimes the case with those furnished by London outfitters) answered: "I believe, Sir, it is because of the White Ants!"'"
2. **SHAMPOO**, p. 821:
   - "To knead and press the muscles with the view of relieving fatigue". From Hindi chāmpnā, imperative chāmpo.
   - Edward Terry, 1616: "It is a pleasing wantonnesse, and much valued in these hot climes."
   - Beatson 1800 on Tipu: "The Sultan generally rose at break of day: after being champoed, and rubbed, he washed himself, and read the Koran for an hour."
3. **BUNGALOW**, p. 128: Hindi banglā, "of Bengal"; one storey with a pyramidal thatched roof.
4. **JUNGLE**, p. 470: jangal, from Sanskrit jaṅgala, "in strictness only waste, uncultivated ground".
5. **LOOT**, p. 519: lūṭ (Sanskrit lotra). Already in Stockdale's *Vocabulary* of 1788, and English slang by the 1840s–50s.
6. **CHIT**, p. 203: "a letter or note". Fryer 1673: "his Master's Chitty, or Pass". **COT**, p. 263: "a light bedstead". **THUG**, p. 915. **PUNCH**, p. ~737: see B4.
7. **HOBSON-JOBSON**, p. 419: "A native festal excitement … especially the Moharram ceremonies", the British soldiers' version of the mourners' cry "Yā Hasan! Yā Hosain!".

**Myth check**
- "Shampoo is a Hindi word for washing hair" is wrong: the original sense is massage, and hair-washing came later [from memory for the hair sense; HJ gives only massage].
- "Pyjamas were invented by the British" is wrong (HJ: adopted from Indian dress, probably via the Portuguese).
- The White Ants line is a tailor's joke reported second-hand ("a friend furnishes"). Present it as an anecdote, not a fact about termites.

**Quotations:** Hobson-Jobson. Yule d. 1889, Burnell d. 1882, Crooke d. 1923, published 1903: PD in India and the US.

**Emotion:** laughter.

**Five tests:** ✔; ✔ laugh; ✔; ✔ (dictionary entry); ✔.

**Retelling:** Asked why the pyjamas he sold had feet sewn on, a Jermyn Street tailor of the 1840s answered: "I believe, Sir, it is because of the White Ants!" The word, Hobson-Jobson explains, is Hindustani pāe-jāma, "leg-clothing".

**Pictures**
1. **Hobson-Jobson title page, 1903 edition**, viewed.
   - Item page: https://archive.org/details/hobsonjobsonbein00yuleuoft (leaf 0009).
   - Direct file: https://ia800605.us.archive.org/BookReader/BookReaderImages.php?zip=/5/items/hobsonjobsonbein00yuleuoft/hobsonjobsonbein00yuleuoft_jp2.zip&file=hobsonjobsonbein00yuleuoft_jp2/hobsonjobsonbein00yuleuoft_0009.jp2&id=hobsonjobsonbein00yuleuoft&scale=2. **880×1550** at scale 2; scale 1 would be about 1760×3100 [estimate].
   - Shows "HOBSON-JOBSON" in red capitals, then the subtitle, "BY COL. HENRY YULE, R.E., C.B. AND A. C. BURNELL, PH.D., C.I.E.", "NEW EDITION EDITED BY WILLIAM CROOKE, B.A.", "LONDON JOHN MURRAY, ALBEMARLE STREET 1903".
   - A handwritten library accession mark sits at right; crop it out. PD.
2. Drawn: a pair of pyjamas with feet. A line drawing, no animals; leave out the ants.
3. The PYJAMMAS entry page (p. 748/749) as an image: leaf number not identified; same allowed server. A second-round item.

## A5. Sake Dean Mahomed, "Shampooing Surgeon" of Brighton, and the staircase of crutches

**Facts**
1. *Travels of Dean Mahomet* (Cork, 1794), vol. I, Letter I, p. 5: "I was born in the year 1759, in Patna" [primary, OCR].
2. *Shampooing* (3rd edn, Brighton, 1838), Preface (dated Brighton, 1 February 1823) [primary, OCR]:
   - He calls himself "a native of India, and was born in the year 1749, at Patna".
   - He served the East India Company as a surgeon, then a soldier, and left the service in 1784.
3. Same, case III (Brighton, 31 July 1819): "I, Alfred Lucas … have left my crutches with Mr. Mahomed." Another patient writes of "seeing my crutches arranged amongst numerous others on your staircase" [primary, OCR].
4. Same, quoting *The British Traveller*, 6 January 1823: shampooing was "first introduced into this country, in the year 1784 … 'The Brighton Shampooing Surgeon'" [primary, OCR].
5. Wellcome holds Public Domain copies of *Shampooing* from 1822 (b31930682), 1826 (b29315062, b3348725x, b22374632) and 1838 (b29303540), and Horatio Mahomed's *The Bath* (1843, b29324051) [institutional].
6. *Travels* (1794) is often called the first book written in English by an Indian (M. H. Fisher) [from memory]. His Hindoostanee Coffee House in London, 1810, is [from memory].

**Myth check**
- **The two birth years conflict: 1759 (Travels) and 1749 (Shampooing preface).** Print "born in Patna in about 1759" or note both.
- "First Indian restaurant in Britain" is [from memory]: unverified here.
- "Invented shampoo" is wrong. He brought the Indian massage ("champooing") and medicated vapour bath to Brighton. The hair sense of the word came later.

**Quotations:** PD.

**Emotion:** delight.

**Five tests:** ✔; ✔ (the crutches); ✔; ✔ (his own book); ✔.

**Retelling:** Born in Patna, Sake Dean Mahomed became Brighton's "Shampooing Surgeon", treating patients with Indian massage and vapour baths. Cured patients left their crutches behind, and he hung them on his staircase as advertisement.

**Pictures**
1. **Wellcome waz4fmmp, "Sake Deen Mahomed"**, viewed.
   - Coloured lithograph by T. M. Baynes, "Drawn on Stone from the life", printed by C. Hullmandel, between 1820 and 1829.
   - Item page: https://wellcomecollection.org/works/waz4fmmp. Direct file: https://iiif.wellcomecollection.org/image/V0003787/full/max/0/default.jpg, **3780×4649**.
   - Public Domain Mark (Baynes d. 1854 [from memory]; 1820s print).
   - Visible: a standing man in a turban, a red waistcoat and a long white flowered robe, holding yellow gloves. Behind him is a domed building with minarets (perhaps the Royal Pavilion; not certain) and the sea at right.
   - Caption: "SAKE DEEN MAHOMED. SHAMPOOING SURGEON. BRIGHTON." **Best picture on p. 3.**
2. The title page of *Shampooing* (Wellcome b29303540, 1838). Not viewed.
3. Drawn: a staircase hung with crutches.

## A6. The rocket that went back to India

**Facts**
1. Dirom 1793, Glossary, s.v. "Rocket" [primary, OCR]:
   - "A missile weapon, consisting of an iron tube of about a foot long, and an inch in diameter, fixed to a bamboo rod of ten or twelve feet long … directed by the hand, flies like an arrow, to the distance of upwards of a thousand yards."
   - "Some of the rockets have a chamber, and burst like a shell; others, called the ground rockets, have a serpentine motion, and on striking the ground, rise again, and bound along till their force be spent."
   - They "exceedingly annoy the native cavalry … but are easily avoided, or seldom take effect against our troops".
2. Dirom, the night attack before Seringapatam (February 1792 [date from memory]): Tipu's cavalry came "with rocket boys to disturb our camp". "They threw numberless rockets, that, like the flashes of distant lightning which precede a storm, were effectual only in [showing] our approach" [primary, OCR; one word garbled].
3. Congreve 1827, p. 15ff [primary, OCR]: "In the year 1804 it first occurred to me … I knew that rockets were used for military purposes in India; but that their magnitude was inconsiderable, and their range not exceeding 1000 yards."
4. Congreve 1827 [primary, OCR]: "in 1817, I established a manufactory from which Rockets have from time to time been sent to India". An East India Company officer then "succeeded … in imitating my Rockets", the Government in India set up its own factory, "although I myself have hitherto received no remuneration".
5. Blochmann's List of Plates in Ain vol. I names "The rocket, bān" among Akbar's weapons [primary, OCR]. Rockets were in Indian use long before Tipu.

**Myth check**
- "Congreve copied captured Mysore rockets at Woolwich" is [from memory] and not in the sources read. Congreve himself says only that he knew of the Indian rockets and thought them small.
- "Tipu invented the military rocket" is wrong (the Ain plate list, the 1590s; Chinese rockets earlier [from memory]).
- Safe wording: "Indian rockets, which British officers met in the Mysore wars, were known to Congreve when he began his own in 1804."

**Quotations:** PD.

**Emotion:** irony.

**Five tests:** ✔; ✔ (the bouncing "ground rockets"); ✔; ✔; ✔.

**Retelling:** British officers fighting Tipu Sultan in 1792 met iron-tubed rockets on bamboo poles that flew over a thousand yards and bounced along the ground. William Congreve built Britain's war rockets from 1804, shipped them back to India from 1817, and then complained that a Company officer had copied his and paid him nothing.

**Pictures**
1. **Drawn by the paper (recommended):** Dirom's rocket to scale: a tube 1 ft long and 1 in wide on a 10–12 ft bamboo.
2. Congreve, *Details of the Rocket System* (1814) plates. On ia601604, not on the allowlist. Not viewed.
3. Wellcome kptq8xtz, "The coming-on of the monsoons;—or—the retreat from Seringapatam" (1830, PDM). A satirical print; not viewed; probably unsuitable.

## A7. Jantar Mantar: built to read seconds, read two minutes out

**Facts**
1. Kaye 1918, p. 52 [institutional (ASI), OCR], on the Jaipur Samrat Yantra:
   - "nearly 90 feet high and 147 feet long, the radius of each quadrant being 49 feet 10 inches."
   - "It is graduated to read to seconds, but this is impossible in practice, owing to the ill-defined shadow (i.e., due to the size of penumbra)."
   - "The readings of the quadrants appear to be slightly inconsistent, the eastern quadrant giving readings that are about two minutes out, as compared with the time registered on the western quadrant."
2. Kaye p. 57, on Ujjain: "Originally the instruments were by no means the best devised by Jai Singh, and they never were instruments of accuracy in the modern sense" [OCR].
3. Kaye p. 12: "According to Jai Singh, the Samrat Yantra was built of stone and lime" [OCR]. Jai Singh chose masonry over brass for stability.
4. The Delhi Samrat Yantra: foundations below ground level. The OCR of its height is garbled; do not print a figure.

**Myth check**
- The popular "accurate to two seconds" claim is wrong. It is graduated finely, but in 1918 the ASI's own author judged seconds "impossible in practice", and found the two quadrants two minutes apart.
- Wording for the World Heritage status (Jaipur, 2010 [from memory]) must not come from whc.unesco (banned). Leave it out or check it in round 2.

**Quotations:** Kaye (d. 1929), 1918: PD.

**Emotion:** wry amusement.

**Five tests:** ✔; ✔ (mild); ✔; ✔; ✔.

**Retelling:** Jai Singh's giant stone sundial at Jaipur, almost 90 feet high, is marked to read time to the second. The Archaeological Survey's own expert wrote in 1918 that seconds were "impossible in practice", because the shadow is fuzzy, and that its two halves disagreed by about two minutes.

**Pictures**
1. **Wellcome s3dpx599, "The Observatory at Delhi"**, viewed.
   - Item page: https://wellcomecollection.org/works/s3dpx599. Direct file: https://iiif.wellcomecollection.org/image/V0024773/full/max/0/default.jpg, **2935×2120** (picture area about 2,290 px wide).
   - Coloured aquatint by Thomas and William Daniell. The plate imprint reads "Published by Thos & Wm Daniell, No 9 Cleveland Street, Fitzroy Square London, May 1 1815" (read on a zoom). **The record also gives a production date of January 1797: a conflict, so print "published 1815".** Plate number 19.
   - Visible: the great triangular gnomon with its stair at right; the curved quadrant sweeping left to a ruined wall; a hemispherical instrument in the distance; two tiny figures by the quadrant; ruins and scrub.
   - Public Domain Mark (Daniells d. 1840/1837 [from memory]).
   - Note: this is **Delhi**, not Jaipur. Kaye's seconds/two-minutes passage is about Jaipur, so use the Delhi picture with a caption about the type, or change the story to Delhi.
2. Kaye's plates (1918). Item on ia801608, not on the allowlist. Not viewed.
3. A modern photograph would be "ASI: check".

## A8. The iron pillar: 1,600 years in the open, and it does rust (a little)

**Facts**
1. Fleet, CII III (1888), No. 32, pp. 139–142 [primary/scholarly, OCR], "Meharauli posthumous iron pillar inscription of Chandra":
   - The column is "sixteen inches in diameter at the base and twelve at the top, and twenty-three feet eight inches high".
   - The writing "is in a state of excellent preservation throughout, owing, of course, to the nature of the substance on which it is engraved."
   - First brought to notice by Prinsep in 1834. The king's name was read correctly as Chandra by Bhau Daji (1875). Undated.
2. Fleet's translation: the king "having the name of Chandra, carried a beauty of countenance like (the beauty of) the full-moon"; "this lofty standard of the divine Vishnu was set up on the hill (called) Vishnupada" [primary in translation, OCR]. **So the pillar was first set up elsewhere, on a hill, and moved to Mehrauli later.** The tradition credits Anangapala in the 8th century [Fleet, OCR; dating from memory].
3. The usual identification is Chandragupta II, c. 375–415 [from memory].
4. R. Balasubramaniam (IIT Kanpur), *Current Science* 2000–2004 [scholarly via search]: a thin protective "passive" film, with high phosphorus at the metal–scale interface and crystalline iron hydrogen phosphate hydrate. The pillar corrodes very slowly but is not rust-free.

**Myth check**
- "Never rusts" and "no one knows why" are wrong. It rusts very slowly, and the phosphorus-rich iron and the dry climate explain most of it (Balasubramaniam via search).
- "Hug it backwards for luck" is [from memory]; a fence now stops it.
- Do not say "1,600 years at the Qutb". It was moved there.

**Quotations:** Fleet 1888, PD. Balasubramaniam: paraphrase only.

**Emotion:** wonder.

**Five tests:** ✔; ✔ (mild); ✔; ✔ (the inscription); ✔.

**Retelling:** An iron column more than 23 feet high, cast for a king named Chandra about 1,600 years ago, still stands in Delhi with its inscription "in a state of excellent preservation". It does rust, very slowly: phosphorus in the old iron helps form a thin protective film.

**Pictures**
1. **Drawn by the paper (recommended):** the pillar's profile to Fleet's dimensions (23 ft 8 in; 16 in at the base, 12 in at the top) beside a human figure for scale.
2. Fleet Plate XXI A (rubbing of the inscription). Item `dli.csl.8714` is on the allowed server ia903201; leaf not identified. A second-round item, needing 2–4 BookReader guesses.
3. No Wellcome picture found. A modern photograph would be "ASI: check".

## A9. Akbar drank only Ganges water, and iced his drinks

**Facts** (Ain 22, Blochmann vol. I, pp. 55–57 [primary in translation, OCR])
1. Akbar "calls this source of life 'the water of immortality'". "Both at home and on travels, he drinks Ganges water." It came in sealed jars, at first from "the district of Sarun" (p. 55). **Blochmann's own errata correct this to "Soron", a town on the Ganges (cf. p. 515), so it is not Saran in Bihar.** When the court was in the Panjab, the water came from Hardwar [OCR].
2. Food is cooked in rain water, or Jumna or Chenab water "mixed with a little Ganges water". On journeys, trusted men taste the water.
3. Cooling with saltpetre: 2½ sers of saltpetre in 5 sers of water; a sealed goglet of drinking water is stirred in it for "a quarter of an hour".
4. Ice has been used since the 30th year of the Divine Era. It came from the Panhan mountains, about 45 kos from Lahore, by land and boat in fourteen stages. "All ranks use ice in summer; the nobles use it throughout the whole year."
5. Blochmann's footnote (1873): "Here, in Calcutta, one ser of American ice costs two annas." The ice came by ship from New England (Tudor) [from memory].

**Myth check:** "Akbar was illiterate, so he can't have…" is irrelevant here. The Ain is a court document and may flatter. Say "his historian records".

**Emotion:** wonder.

**Five tests:** ✔; ✔ (cold drinks in 1590s Lahore); ✔; ✔; ✔.

**Retelling:** Akbar's historian records that the emperor drank only Ganges water, "the water of immortality", carried to him in sealed jars wherever he was. His summer drinks were chilled with saltpetre, or with ice brought from mountains fourteen stages away.

**Pictures:** drawn (a goglet in a basin, with the 2½-to-5 proportion). No Akbar-period picture was found on allowed hosts. The Cleveland Akbar portrait (`clevelandart-1971.78-portrait-of-the-aged`) was not viewed (server not on the allowlist).

## A10. Lonar: a meteorite crater in the Ain, on NASA's pages, and on Mars

**Facts**
1. Ain vol. II, tr. Jarrett (1891), pp. ~230–231 [primary in translation, OCR]:
   - "Lonar is a division of Mahkar and a place of great sanctity. The Brahmans call it Bishan Gaya … a reservoir, having a spring in it of great depth, and measuring a kos in length and in breadth, and surrounded by lofty hills."
   - "The water is brackish, but when taken from the centre or at its sides, it is sweet. It contains the essential materials for the manufacture of glass and soap and saltpetre is here produced and yields a considerable revenue."
2. NASA Earth Observatory, Image of the Day, 29 November 2004 (ASTER) [institutional], mirrored on archive.org as `lonar_ast_2004334` (original http://earthobservatory.nasa.gov/IOTD/view.php?id=8654):
   - identified in 1823 by C. J. E. Alexander;
   - formed "between 35,000 and 50,000 years ago";
   - about 150 m deep and almost 1,830 m across, with a rim about 20 m high;
   - impact proven by maskelynite, shock-melted glass (Fredriksson et al., *Science* 180, 862–864, 1973).
3. NASA Photojournal lists Mars craters named Lonar: PIA18541 (2014), PIA20257 (2016), PIA22386 (2018) [institutional; titles only via the NASA API]. Mars craters of this size take names of small towns on Earth [from memory: IAU rule].
4. A later argon–argon date of about 570,000 years (Jourdan et al. 2011) is [from memory]. **The age is disputed.**

**Myth check**
- "50,000 years old" is NASA 2004; newer work may say much older. Print "tens of thousands of years at least" or give both.
- The lake turned pink in June 2020 (algae/haloarchaea) [from memory]: dated, and not checked.

**Quotations:** Jarrett 1891 PD. NASA text is a US federal work.

**Emotion:** wonder.

**Five tests:** ✔; ✔; ✔; ✔ (the Ain); ✔.

**Retelling:** Around 1595 Akbar's survey of his empire described Lonar, a deep salty lake "surrounded by lofty hills" that yielded soap and saltpetre. It is a crater blasted by a meteorite, and there is now a Lonar crater on Mars.

**Pictures**
1. **NASA ASTER image, viewed.**
   - Item page: https://archive.org/details/lonar_ast_2004334. Direct file: https://ia903201.us.archive.org/29/items/lonar_ast_2004334/lonar_ast_2004334_lrg.jpg, **2000×2000**.
   - Visible: a dark blue round lake inside a green ring with a pale rim; a town to the north-east; farmland; a river at lower left.
   - Credit "NASA/GSFC/METI/ERSDAC/JAROS, and U.S./Japan ASTER Science Team". NASA images are US federal works, but ASTER is joint with Japan's METI: **"ASTER: check"**.
2. Mars "Lonar" crater images PIA18541/PIA20257/PIA22386 (photojournal.jpl.nasa.gov or images-assets). Not downloaded or viewed.
3. Drawn: a cross-section of the crater (150 m deep, 1.8 km across).

## A11. The first passenger train: Bombay to Thane, 16 April 1853, a public holiday

**Facts**
1. *Gazetteer of Bombay City and Island* vol. I (1909) [institutional, OCR badly garbled]:
   - "On April the [16th], [1853], the first twenty-one miles of rail from Bombay to Thana were opened for traffic. The day was kept as a public holiday, and the Commander-in-Chief placed the garrison band at the disposal of the Company and arranged for the firing of salutes."
   - **The day and year are illegible in the OCR ("tha Mith, rS^j^").** 16 April 1853 is the standard date [from memory] and must be confirmed on the page image.
2. Same, footnote: "The first locomotive seen in India was one employed by contractors for ballasting purposes. It was christened 'Falkland' in honour of the Governor of Bombay" and began work "on the 18th February" (1852 [from memory]). "It exercised a remarkable effect upon the native population" (citing the *Bombay Quarterly Review*, April 1855) [OCR].
3. Same: the extension to Kalyan opened on 1 May 1854; the Bhor Ghat incline on 21 April 1863, "amid great rejoicing", with Sir Bartle Frere present [OCR].

**Myth check**
- "The first train in India" is too broad. Goods and construction locomotives ran earlier (the Falkland in 1852; Roorkee 1851 [from memory]). Say "the first passenger train".
- The "three engines named Sahib, Sultan and Sindh" and "400 passengers" details are [from memory] and not in the source read.

**Emotion:** celebration.

**Five tests:** ✔; ✔ (salutes); ✔; ✔ (Gazetteer, if the page is checked); ✔.

**Retelling:** On 16 April 1853 India's first passenger line, 21 miles from Bombay to Thane, opened to gun salutes and a military band, and the day was declared a public holiday. The year before, the first locomotive seen in India, the Falkland, had "exercised a remarkable effect" on onlookers.

**Pictures:** drawn (an early locomotive outline, no animals). The Gazetteer page image: server not checked; open question. Wellcome has only 1897 plague photographs at Sion station, which are unsuitable.

## A12. 6174: Kaprekar's number

See Part E4 for full facts.

**Retelling:** Take any four-digit number whose digits are not all the same, sort its digits largest-first and smallest-first, and subtract; repeat, and within seven steps you always reach 6174. The schoolteacher D. R. Kaprekar of Devlali found this in the 1940s.

**Emotion:** delight.

**Five tests:** ✔; ✔ (the reader tries it); ✔; partial (the paper's own arithmetic; the 1949/1955 citation is via search); ✔.

**Picture:** drawn (the chain for 2027).

## A13. Monsoon frogs as chessmen: the oldest Indian mention of chess

See E3.

**Retelling:** About 1,400 years ago the Sanskrit writer Subandhu described the rainy season playing a game "with frogs for chessmen", yellow and green, leaping on the black squares of the fields. It is among the earliest Indian references to the board game that became chess.

**Emotion:** charm.

**Pictures:** drawn, without animals: a board only. Or Wellcome V0046057 (E3).

## A14. The dabbawalas and "Six Sigma"

**Facts** [all via search: press/Wikipedia-only]
- Mumbai's lunchbox carriers are often said to be "Six Sigma certified by Forbes" with an error rate of 1 in 16 million.
- No certification exists. Forbes Global (1998) reported a figure of about 1 error in 8 million deliveries. It came from an informal estimate attributed to Raghunath Medge of the association. Figures of 1 in 6 million, 8 million and 16 million all circulate.

**Myth check:** the item *is* a myth check. "Never audited" is the honest wording.

**Weakness:** no primary or institutional source read.

**Emotion:** surprise.

**Five tests:** ✔; –; ✔; ✘ (no document); ✔.

**Picture:** drawn (a tiffin carrier).

## A15. Black-boned chickens in the Ain

Ain vol. II, Jarrett (1891) [primary in translation, OCR]: in Indore (Indur) and Nirmal, "strangely enough, the domestic cocks are observed to have bones and blood of a black colour". This matches the Kadaknath breed of today [from memory].

**Weakness:** the paper will not draw animals, and no free picture was found.

**Emotion:** curiosity.

## A16. Hobson-Jobson's own name

HJ p. 419 [primary, OCR]: the title of the dictionary is British soldiers' slang for "A native festal excitement … especially the Moharram ceremonies", from the cry "Yā Hasan! Yā Hosain!".

**Editor:** this is respectful enough to print. It is a reserve because it explains a book rather than telling a story.

## A17. Juggernaut: the immolations were "greatly exaggerated"

HJ JUGGURNAUT p. 466 [primary, OCR]:
- Jagannātha, "Lord of the Universe", at Puri.
- HJ quotes Stirling and W. W. Hunter that deaths under the car were few and "greatly exaggerated" by missionary writers.

**Editor:** religious sensitivity. Recommend not using it.

---

# PART B — THE TABLE (p. 14)

## B1. Akbar's kitchen (Ain 23, pp. 57–59) [primary in translation, OCR]

1. "In the course of twenty-four hours his Majesty eats but once, and leaves off before he is fully satisfied."
2. When he orders a meal, "a hundred dishes are served up" within an hour. The question "What dinner has been prepared to-day?" never passes his tongue.
3. "Cooks from all countries".
4. Supplies, gathered at the start of every quarter:
   - "Sukhdas rice from Bharaij" (errata: read "Bahraich"); "Dewzirah rice from Gwaliar"; "Jinjin rice from Rajori and Nimlah";
   - ghee from Hisar Firuzah;
   - "ducks, water-fowls, and certain vegetables from Kashmir";
   - the kitchen has its own garden;
   - "fowls are never kept longer than a month" [OCR, partly garbled].
5. Service:
   - Gold and silver dishes are tied up in red cloths, copper and china in white. The Mir Bakawal seals them.
   - The cooks and tasters "hold their hands before their mouths and noses" while the food is carried.
   - A meal begins with milk or curds.
6. Copper pots are tinned twice a month.

## B2. Recipes (Ain 24, pp. 59–60) [primary in translation, OCR]

**Three kinds of dish**
- Abu'l-Fazl divides cooked food into three kinds:
  - "first, such in which no meat is used, called now-a-days ṣúfiyánah";
  - "such in which meat and rice, &c., are used";
  - "meats with spices".
- He gives ten recipes of each kind. Units: s. = ser, d. = dam, m. = misqal.

**First kind (no meat), p. 59**
1. Zard birinj: 10 s. rice, 5 s. sugarcandy, 3½ s. ghee, raisins and almonds, saffron, cinnamon.
2. Khushkah (plain rice).
3. **"K'hichri. Rice, split dal, and g'hi 5 s. of each; ½ s. salt: this gives seven dishes."**
4. Shirbirinj (rice in milk).
5. Thuli.
6. Chikhi.
7. Badinjan.
8. Pahit: dal with ghee, cumin and asafoetida, "mostly eaten with Khushkah".
9. Sāg: "made of spinach, and other greens, and is one of the most pleasant dishes."
10. **Halwa: "Flour, sugarcandy, g'hi, 10 s. of each, which will give fifteen dishes".**

**Second kind (meat and rice), p. 60**
- Qabuli, Duzdbiryan, Qimah Palao, Shullah, Bughra, Qimah Shurba, Harisah, Kashk, Halim.
- **"Quṭáb, which the people of Hindustan call sanbúsah"** (OCR "nanbusah": almost certainly *sanbúsah*, the samosa). "This can be cooked in twenty different ways."
- A good one-liner: **the samosa is in the Ain.**

**Copyright:** all PD (Blochmann 1873). The page images are on a server outside the allowlist, so all quotations are [OCR] and need checking against an image in round 2.

## B3. One dish in today's measures: Akbar's khichri [our calculation]

**Converting the ser**
- Ain 51 [OCR]: "Now that the ser is fixed at thirty dams".
- Copper coins [OCR]: "The Dam weighs 5 tanks, i.e., 1 tolah, 8 máshahs, and 7 surkhs."
- With 12 masha to the tola and 8 surkh to the masha, a dam ≈ 1.7396 tola.
- At the British tola of 11.6638 g, a dam ≈ 20.3 g, so **Akbar's ser ≈ 609 g**.
- Scholarly estimates run to about 0.6–0.63 kg [from memory]. Say "about 600 grams".

**The recipe**
- **5 ser each of rice, split dal and ghee ≈ 3 kg each; ½ ser of salt ≈ 300 g; "seven dishes".** Each dish would hold about 435 g each of rice, dal and ghee.
- **A home version at 1/20 scale:** 150 g rice, 150 g split dal, 150 g ghee, 15 g salt. Equal weights of rice, dal and ghee.
- Abu'l-Fazl does not say which dal. Moong is a guess: mark it so.
- **Editor:** the ghee is authentic and startling (as much ghee as rice). Present it as "Akbar's proportions", not a recommended recipe.

**Alternative: halwa**
- Flour, sugar and ghee in equal weights, 10 ser each (≈ 6 kg each), for 15 dishes.
- That is the same 1:1:1 as many modern atta halwa recipes [from memory].

## B4. From khichri to kedgeree, and curry, mulligatawny, punch (Hobson-Jobson) [primary, OCR; PD]

**KEDGEREE, KITCHERY, p. 476**
- Khichrī: rice cooked with dāl and butter.
- "In England … a mess of re-cooked fish … but this is inaccurate. Fish is frequently eaten with kedgeree, but is no part of it."
- Ibn Battuta, c. 1340: "on this dish they breakfast every day".
- Abdurrazzak, c. 1443: "The elephants of the palace are fed upon Kitchri".
- HJ cites the Ain, i. 59.

**CURRY, p. 281**
- From Tamil kari, "sauce".
- The proper office of curry is as "kitchen", a relish to rice: "In England the proportions of rice and 'kitchen' are usually reversed".
- Chilli came via the Portuguese.
- **Avoid HJ's 1502 Vasco da Gama quotation:** it is violent.

**MULLIGATAWNY, p. 595**
- Tamil milagu-tannīr, "pepper-water".
- HJ quotes a 1784 song by one of Hyder Ali's prisoners.

**PUNCH, p. ~737**
- "Hind. pānch, 'five'", from the five ingredients.
- Fryer 1673: "Paunch (which is Indostan for Five)". Mandelslo 1638: "Palepunzen".
- Myth check: this etymology is the traditional one; HJ prints it, and it remains debated [from memory].

**CHUTNY, pp. ~220–222:** chatnī.

**TEA, p. 905:** from the Fujian (Amoy) "te". Pope rhymed it with "obey" ("tay").

## B5. The missing link: Riddell's kitcherie with eggs

*Indian Domestic Economy and Receipt Book* (archive.org dates the copy 1852; "Preface to the Third Edition"), "Kitcherie", p. 406 [primary, OCR; PD; Wellcome copy b21529942 via archive.org]:

> "Steep half of a pint of split dhall or dry peas in water; and half a pound of picked and washed rice with a little ginger, mace, and salt; boil till the peas or dhall and rice is swollen and tender; stir the whole till the water has evaporated; have ready some hard boiled eggs cut in halves, and an onion or two sliced and fried in ghee to garnish with … Obs.—To be well dressed, the dhall and rice should not be clammy."

**The arc:**
1. Akbar's khichri: rice, dal and ghee (1590s).
2. Anglo-India adds hard-boiled eggs (1850s).
3. In England it becomes "a mess of re-cooked fish" (HJ 1886).

This is a strong Table story. HJ itself says the fish "is no part of it".

## B6. Assam tea, 1815–1840

See A3. For The Table, use Mann pp. 6–7 and 17–18, and Robinson 1841. Put the 1839 sale in the Table if it is not used on p. 3.

## B7. Pictures for The Table (ranked)

1. **Wellcome nzxucwkr, "A man cooking meat on an Indian barbeque"**, viewed.
   - Gouache on mica by an Indian artist, 19th century ("between 1800 and 1899?").
   - Item page: https://wellcomecollection.org/works/nzxucwkr. Direct file: https://iiif.wellcomecollection.org/image/V0046171/full/max/0/default.jpg, **2337×3018**.
   - Public Domain Mark.
   - Visible:
     - A man in a white turban and white clothes squats by a box-shaped charcoal grill. He fans it with a woven fan in one hand and turns a skewer with the other; smoke rises.
     - Round him are a clay pot, blue-and-white bowls, a dish with a cooked fish, a brass mortar and pestle, and a tall wooden cupboard at right.
     - The number "16" is at top right.
   - Good at 200 mm.
2. **Wellcome tea engraving** (A3, item 2), with the "coolie" caveat.
3. **Mann p. 17 page** (A3, item 1).
4. Cleveland Museum of Art, "Hulagu Khan giving a feast", from a Chingiz-nama, c. 1596–1600, by Lal, Dharam Das and Padarath.
   - CC0, item `clevelandart-2013.304-hulagu-khan-giving-a`.
   - Akbar's own studio: ideal, but **not viewed** (ia600903, not on the allowlist).
5. Drawn: three equal heaps (rice, dal, ghee) with a 600 g ser weight.

---

# PART C — WHAT THINGS COST, end of 2026 (all via search; re-check every figure in round 2)

| Item | Figure found | Date | Source and tag | Exact URL for round 2 |
|---|---|---|---|---|
| RBI reference rate, USD | ₹92.3659 | 18 Dec 2026 | MSEI archive of RBI reference rates [institutional via search] | https://www.msei.in/markets/Currency/Historical-Data/RBIReferenceRateArchives.aspx ; RBI: https://www.rbi.org.in/scripts/ReferenceRateArchive.aspx |
| RBI reference rate, EUR | ₹99.2022 | 18 Dec 2026 | same | same |
| CPI, all-India, year on year | 6.17% (provisional); Oct 6.09%; rural 6.74%, urban 5.46%; food 9.04% | Nov 2026, new series, base 2024=100 | MoSPI press release [institutional via search]; PIB PRID 2349348 | https://www.mospi.gov.in/uploads/latestReleases/latest_release_1797244360891_8394876e-f412-48b4-b0b5-0ebbf643aa45_Press_Release_of_CPI_for_November_2026.pdf ; https://www.pib.gov.in/PressReleasePage.aspx?PRID=2349348 |
| Minimum wage, Delhi, unskilled | ₹18,456 a month (₹710 a day) from 1 Apr 2025; a conflicting ₹19,846 for Apr 2026 | 2025–26 | [press via search] | https://labour.delhi.gov.in (minimum wages orders) |
| National floor-level minimum wage | **not found**. ₹176 a day in 2017 [from memory]. Under the Code on Wages the "floor wage" is to be notified; status unknown | — | — | https://clc.gov.in ; https://labour.gov.in |
| Taj Mahal entry | Indians ₹50; SAARC/BIMSTEC ₹540; foreigners ₹1,100; plus ₹200 for the main mausoleum; under-15s free | 2026 | tajmahal.gov.in [institutional via search]. **India TV (28 May 2026) reported that prices are to rise [press via search]** | https://www.tajmahal.gov.in/ticketing.aspx ; https://asi.payumoney.com or https://asi.nic.in |
| Delhi Metro fare | ₹11 minimum to ₹64 maximum (revised 25 Aug 2025); slab list garbled in the snippet | 2025 | [press via search] | https://www.delhimetrorail.com/fare |
| Postage stamp | **not searched.** Postcard 50 paise; inland letter card ₹2.50; ordinary letter up to 20 g ₹5 [from memory] | — | — | https://www.indiapost.gov.in (tariff) |
| Tea | **No official retail price found.** The Tea Board publishes auction averages [from memory] | — | — | https://www.teaboard.gov.in |

**Notes**
- Brief rule: every figure must carry its date in print, e.g. "₹92.37 to the dollar (RBI, 18 December 2026)".
- The CPI series changed base in 2026 [via search]. Say "new series" or give no comparison with old years.
- The Taj fee: give the year, and confirm it is still current at press time.

---

# PART D — THE MONTH AHEAD, August 2027

**Calendar**
- **Sunday 15 August 2027: Independence Day** [our calculation: weekday].
  - **Numbering: 15 August 2027 is the 80th anniversary of 1947. The Government of India normally numbers the celebrations so that 2027 would be the "81st Independence Day"** (2024 was styled the "78th" [from memory]).
  - **Editor: write "80 years of independence", not "the 80th Independence Day", unless PIB confirms its own numbering.**

**DoPT holiday list for 2027** [institutional via search: OM of 16 July 2026, F.No. 12/2/2023-JCA, as reported by staffnews.in and others]

| Date | Holiday | Notes |
|---|---|---|
| Sun 15 Aug | Independence Day | gazetted |
| Sun 15 Aug | Milad-un-Nabi (Id-e-Milad) | gazetted; date subject to moon sighting. Consistent with our calculation: new moon 2 Aug 15:35 IST, crescent 3 Aug, so 1 Rabi' al-awwal ≈ 4 Aug and the 12th ≈ 15 Aug |
| Sun 15 Aug | Parsi New Year (Navroz, Shahenshahi) | restricted |
| Tue 17 Aug | Raksha Bandhan | restricted. Consistent with the full moon at 12:58 IST on 17 Aug [our calculation] |
| Wed 25 Aug | Janmashtami | gazetted. Consistent with the last quarter at 07:57 IST on 25 Aug, i.e. Ashtami [our calculation] |

So **three holidays fall on one Sunday, 15 August**. That suits a box or a Strange-but-True reserve.

**Onam is not in August 2027 [our calculation, F_onam.py]**
- Thiruvonam is the day in the Malayalam month of Chingam when the Moon is in Śravaṇa nakshatra at sunrise.
- With PyEphem and an approximate Lahiri ayanamsa:
  - Chingam begins with the Sun's entry into sidereal Leo at about 14:00 IST on Tuesday 17 August 2027.
  - The Moon is in Śravaṇa on 16 August, the day before Chingam begins, so that day is not Onam.
  - In Chingam, the Moon is in Śravaṇa from about 03:00 IST on Sunday 12 September to about 06:10 IST on 13 September. At Kochi sunrise on 12 September it is in Śravaṇa (281.6°).
  - **So Thiruvonam ≈ Sunday 12 September 2027.**
- Confirm with the Kerala Government holiday list (round 2). Do not print Onam in "August".

**Sky** [our calculation unless stated; PyEphem 4.2.1; IST = UTC+5:30]

**Moon phases**

| Phase | IST |
|---|---|
| New moon | Mon 2 Aug, 15:35 |
| First quarter | Mon 9 Aug, 10:24 |
| Full moon | Tue 17 Aug, 12:58 |
| Last quarter | Wed 25 Aug, 07:57 |
| New moon | Tue 31 Aug, 23:11 |

**Partial solar eclipse, Monday 2 August 2027, in the late afternoon across India** [our calculation, F_eclipse.py; topocentric, 10-second steps]

| City | Begins | Greatest | Ends | Fraction of the Sun's diameter covered |
|---|---|---|---|---|
| Kanyakumari | 16:01 | 16:59 | 17:52 | 0.61 |
| Bengaluru | 15:58 | 16:53 | 17:43 | 0.49 |
| Chennai | 16:02 | 16:54 | 17:41 | 0.45 |
| Mumbai | 15:47 | 16:41 | 17:31 | 0.43 |
| Ahmedabad | 15:44 | 16:35 | 17:21 | 0.35 |
| Delhi | 15:53 | 16:29 | 17:02 | 0.17 |
| Kolkata | 16:14 | 16:43 | 17:12 | 0.14 |
| Srinagar | 15:49 | 16:18 | 16:46 | 0.11 |
| Guwahati | 16:26 | 16:39 | 16:52 | 0.03 |

- The Sun is still well up everywhere (10°–40°) when the eclipse ends.
- The total eclipse is seen elsewhere: along a path through Spain, North Africa (Luxor) and Arabia, with over six minutes of totality near Luxor [from memory].
- **Check against NASA's eclipse pages (eclipse.gsfc.nasa.gov, not on the allowlist) before printing.**
- Print a safety line: never look at the Sun without a certified filter.

**Perseid meteors**
- The usual peak is at solar longitude 140.0° (J2000) [from memory: IMO]. That falls at about **13:41 IST on Friday 13 August 2027**, which is daytime in India.
- So the best Indian nights are **12–13 and 13–14 August, before dawn**.
- **A waxing gibbous Moon (about 87% lit at the peak) sets at about 01:58 on the 13th and 02:53 on the 14th (Delhi)**. That leaves only about two dark hours before dawn twilight: a modest year.
- The monsoon cloud is a bigger problem.

**Penumbral lunar eclipse, Tuesday 17 August 2027, at about 12:44 IST** [our rough calculation; penumbral magnitude ≈ 0.57]: in daytime, so **not visible from India**. Omit it, or say so.

**Delhi sunrise and sunset**

| Date | Sunrise | Sunset | Daylight |
|---|---|---|---|
| 1 Aug | 05:42 | 19:12 | 13 h 30 m |
| 8 Aug | 05:46 | 19:06 | — |
| 15 Aug | 05:50 | 19:00 | 13 h 11 m |
| 22 Aug | 05:53 | 18:53 | — |
| 31 Aug | 05:58 | 18:44 | 12 h 46 m |

[our calculation: India Gate, 28.613°N 77.230°E; upper limb; 34′ refraction]. Cross-check with the IMD/Positional Astronomy Centre tables if available.

**Other anniversaries in August 2027** [all from memory; check before use]
- 9 August: 85th anniversary of the Quit India movement (resolution 8 August 1942).
- 29 August: National Sports Day (Dhyan Chand's birthday).
- 7 August: National Handloom Day.

---

# PART E — GAMES (p. 15)

## E1. Snakes and ladders: gyan chaupar, the game of knowledge

**Facts**
1. Wellcome fdua4ev9 / geydgvms, MS Indic Alpha 276 [institutional]: "Game of Heaven and Hell (Jnana Bagi). This old Indian game, known to us as 'Snakes and Ladders', was originally a vehicle for teaching ethics. Each square has not only a number but a legend which comprises the names of various virtues and vices. The longest ladder reaches from square 17 'Compassionate Love' to 69 'The World of the Absolute'." **No date in the record.**
2. My own reading of the board (L0079473, zoomed). Devanagari readings are mine and approximate; the paper needs a Hindi/Marathi reader before printing square names.
   - The board has 8 rows of 9 squares, numbered boustrophedon from bottom left.
   - Bottom row:
     1. जन्म (birth)
     2. मद (intoxication/pride)
     3. क्रोध (anger)
     4. लोभ (greed)
     5. भूरलोक (bhūrloka, the earth plane)
     6. मोह (delusion)
     7. अभिमान (conceit)
     8. मिथ्या (falsehood)
     9. काम (desire)
   - Top row, right to left:
     - 72 तमोगुण, 71 रजोगुण, 70 सतोगुण (the three gunas)
     - 69 ब्रह्मलोक (Brahma-loka)
     - **68 वैकुंठ धाम (Vaikuntha, Vishnu's heaven), drawn as an arched shrine: the goal**
     - 67 रुद्रलोक, 66 आनंद लोक, 65 (illegible) लोक, 64 प्रकृत लोक
   - Square 55 अहंकार (ego) holds the head of a long snake that runs down to about square 2. Square 17 (दया…, compassion) holds the foot of the longest ladder.
   - The ladders are drawn red and yellow, the snakes black.
3. Andrew Topsfield, *Artibus Asiae* (1985; 2006) and Jacob Schmidt-Madsen, *The Game of Knowledge* (PhD, Copenhagen, 2019) are the scholarly sources [scholarly via search; not read]. The oldest dated board traced is in Richard Johnson's album in the British Library, Lucknow 1780s [press via search: Scroll.in]. Jain, Hindu, Sufi and later Victorian versions exist [via search].
4. "Moksha patam" is the south Indian name [from memory]. Victorian "Snakes and Ladders" (Jaques, 1890s) and US "Chutes and Ladders" (Milton Bradley, 1943) are [from memory].

**Myth check**
- **"Invented by the 13th-century saint Gyandev (Dnyaneshwar)" has no source** [via search: Schmidt-Madsen finds no evidence]. Avoid it.
- "Thousands of years old" is unsupported; the boards traced are 18th–19th century.
- **Safe wording:** "an Indian game of moral instruction, known in boards from the 18th century".

**Pictures**
1. **Wellcome fdua4ev9, L0079473**, viewed.
   - Item page: https://wellcomecollection.org/works/fdua4ev9. Direct file: https://iiif.wellcomecollection.org/image/L0079473/full/max/0/default.jpg (info.json gives **5259×5553**; I fetched the 1600-px version).
   - **CC BY 4.0, credit "Wellcome Collection"** (the photograph); the board itself is old and anonymous.
2. **Wellcome geydgvms, L0035004**, 3760×3952, the same board in a different photograph. Same licence. Not separately viewed.
3. Wellcome t7s2yshk (L0075289, Raghavan M.17): "Intact Snakes and Ladders board … Possibly 84/85-square Maharashtrian boards". Same licence. Not viewed.
4. **Drawn by the paper (for play):**
   - a 72-square board, 8×9, boustrophedon;
   - a goal square for Vaikuntha;
   - five ladders and five snakes labelled with virtues and vices, e.g. ladder 17 "Compassion" → 69 "Highest heaven"; snake 55 "Ego" → 2.
   - Mark it "after a 19th-century Indian board (Wellcome Collection)". Snakes are animals: **draw the snakes as plain wavy black bands with no heads**, or as "slides" (editor's call). The brief bans animals in drawings.

## E2. Pachisi and chaupar

1. The Ain (A2) and Culin/Herklots on the board and the pieces (A2, picture 1).
2. Culin 1898, pp. 852–853, quoting Herklots (1832) [primary/institutional; US federal work; OCR]: cowrie throws.

| Openings up | Score |
|---|---|
| 1 | 10 |
| 2 | 2 |
| 3 | 3 |
| 4 | 4 |
| 5 | 25 |
| 6 | 30 |
| 7 | 12 |
| none | 6? (OCR) |

   - "The game is generally played with six cowries, making the highest throw twenty-five … hence it is termed Pachisi (from pachis, twenty-five)."
   - "They never play for money" (Herklots).
3. **Living pieces at Fatehpur Sikri:** a translator's tradition (Blochmann 1873), not in the Ain. See A2. **Grade: unproven tradition.**
4. Ludo is a British patent version, 1896 [from memory].

## E3. Chaturanga and chess: careful wording

1. Murray 1913, pp. 51–53 [scholarly, PD; OCR].
   - **Subandhu, *Vāsavadattā* (early 7th century):** "The time of the rains played its game with frogs for chessmen (nayadyutair), which, yellow and green in colour, as if mottled with lac, leapt up on the black field (or garden-bed) squares (koshthikā)."
   - **Bāṇa, *Harshacharita* (on King Harsha, r. 606–648), Cowell & Thomas translation p. 65:** "under this monarch … only bees quarrel in collecting dews [dues]; the only feet cut off are those in metre: only ashṭāpadas teach the positions of the chaturanga."
   - The pun: chaturanga, the "four-limbed" army, also means the game, and the ashtapada is the 8×8 board. So under Harsha the only "army drill" was on a game board.
2. Murray (line ~15608 of the OCR) dates the Persian *Kārnāmak*, c. 600, as "the earliest reference to chess in all literature" in his view.
3. Murray: the Asian board was "only begun to be chequered … in our own time as the result of European influences".

**Safe wording:** "The first clear references to chess in Indian writing date from the early 600s AD. The game is generally thought to have arisen in northern India not long before [scholarly consensus, from memory]."

**Myth check:** not "5,000 years old", not "invented by a Brahmin who asked for grains of rice on the squares" (a later legend; the wheat-and-chessboard story appears first in Persian/Arabic sources [from memory]). The rice story can run as a puzzle, labelled "legend": 2⁶⁴ − 1 grains.

**Pictures**
1. **Wellcome mqauctga**, viewed.
   - Catalogue title: "Emperor Akbar (?) holding a hookah pipe, sitting with three women and playing a board game while a female attendant stands behind him with a fan". Gouache, India, "between 1800 and 1899?"; image 59.5 × 44.4 cm.
   - Item page: https://wellcomecollection.org/works/mqauctga. Direct file: https://iiif.wellcomecollection.org/image/V0046057/full/max/0/default.jpg, **2404×3032**. Public Domain Mark.
   - Visible:
     - A man in a jewelled turban and gold-spotted coat sits on a terrace holding a hookah; three women sit with him.
     - **A black-and-white chequered board with small gold pieces (chess)** lies between them.
     - Behind, a long water channel leads to a white pavilion, flanked by domed kiosks with red curtains. A floral border frames it all.
   - **The cartouche below carries a Persian line in which I read the name جهانگیر (Jahangir) and the word شطرنج (shatranj, chess). So the painting's own label may name Jahangir, not Akbar.** This is my reading, not a published one; a Persian reader must check it before any caption uses it.
   - A good chess picture; the 19th-century date fits the chequered board (Murray).
2. Drawn: an 8×8 ashtāpada board, unchequered (Murray), with chaturanga pieces named: rāja, mantrī, gaja, aśva, ratha, padāti. **Name the pieces in text only**: the elephant and horse are animals, so do not draw them.

## E4. Kaprekar's 6174 as a puzzle [our calculation, F_kaprekar.py]

**The routine**
- Take any four-digit number whose digits are not all equal; leading zeros are allowed, so 1000 becomes 1000 − 0001.
- Arrange the digits in descending and ascending order and subtract. Repeat.
- **All 9,990 such numbers reach 6174 within 7 steps.** Then 6174 repeats: 7641 − 1467 = 6174.

**How many steps they take**

| Steps | Numbers |
|---|---|
| 0 | 1 (6174 itself) |
| 1 | 383 |
| 2 | 576 |
| 3 | 2,400 |
| 4 | 1,272 |
| 5 | 1,518 |
| 6 | 1,656 |
| 7 | 2,184 |

**Worked examples for the page**
- **2027:**
  - 7220 − 0227 = 6993
  - 9963 − 3699 = 6264
  - 6642 − 2466 = 4176
  - 7641 − 1467 = **6174** (4 steps)
- **1947:**
  - 9741 − 1479 = 8262
  - 8622 − 2268 = 6354
  - 6543 − 3456 = 3087
  - 8730 − 0378 = 8352
  - 8532 − 2358 = **6174** (5 steps)
- **1729 (Ramanujan's taxi number, promised from Issue 007)** takes the full 7 steps:
  - 9721 − 1279 = 8442
  - 8442 − 2448 = 5994
  - 9954 − 4599 = 5355
  - 5553 − 3555 = 1998
  - 9981 − 1899 = 8082
  - 8820 − 0288 = 8532
  - 8532 − 2358 = **6174**
- **Bonus:** with three digits every number ends at **495**.

**Source facts** [via search]
- D. R. Kaprekar (1905–1986) was a schoolteacher at Devlali, Maharashtra [MacTutor, scholarly/institutional via search].
- He found the routine around 1946 and presented it at the Madras conference in 1949.
- Publication citations conflict: *Scripta Mathematica* 15 (1949), "Another solitaire game", or 1955, "An interesting property of the number 6174".

**Myth check:** "every number" needs the exclusion of repdigits (1111, 2222 …) [our calculation].

**Puzzle answers:** upside down, as in Issue 007 p. 15.

## E5. Other puzzle seeds (all checkable)
- The rice on the chessboard (legend): 2⁶⁴ − 1 = 18,446,744,073,709,551,615 grains [our calculation, exact].
- Akbar's ser: "If a ser is 30 dams and a dam weighs about 20.3 g, how heavy is 5 ser of rice?" Answer: about 3 kg.
- Hobson-Jobson quiz: shampoo, pyjamas, bungalow, jungle, loot, chit, punch (five), mulligatawny (pepper-water), bandicoot (Telugu pandi-kokku, "pig-rat", HJ p. 58).

---

# Blocked (not on the allowlist, or a disallowed storage server; not requested unless stated)

| Host | Exact URL | What it would give | Importance (1 = high) |
|---|---|---|---|
| rbi.org.in | https://www.rbi.org.in/scripts/ReferenceRateArchive.aspx | USD/EUR reference rate, end of Dec 2026 | 1 |
| www.mospi.gov.in | https://www.mospi.gov.in/uploads/latestReleases/latest_release_1797244360891_8394876e-f412-48b4-b0b5-0ebbf643aa45_Press_Release_of_CPI_for_November_2026.pdf | CPI, Nov 2026 (and the Dec 2026 release, due mid-Jan 2027) | 1 |
| www.pib.gov.in | https://www.pib.gov.in/PressReleasePage.aspx?PRID=2349348 | CPI press note; Independence Day numbering | 2 |
| labour.delhi.gov.in | https://labour.delhi.gov.in (minimum wage orders, Oct 2026) | Delhi minimum wage | 1 |
| clc.gov.in / labour.gov.in | https://clc.gov.in ; https://labour.gov.in | national floor-level wage | 2 |
| www.tajmahal.gov.in | https://www.tajmahal.gov.in/ticketing.aspx | Taj fees for Indians and foreigners | 1 |
| www.delhimetrorail.com | https://www.delhimetrorail.com/fare | Metro fare slabs | 2 |
| www.indiapost.gov.in | https://www.indiapost.gov.in (postal tariff) | stamp price | 2 |
| dopt.gov.in | https://dopt.gov.in (holidays 2027 OM, 16 Jul 2026) | the official 2027 holiday list (seen only via staffnews.in snippets) | 1 |
| kerala.gov.in | Kerala general holidays 2027 | confirm Thiruvonam = 12 Sep 2027 | 3 |
| eclipse.gsfc.nasa.gov | https://eclipse.gsfc.nasa.gov/SEsearch/SEsearchmap.php?Ecl=20270802 | check our 2 Aug 2027 eclipse times | 2 |
| www.imo.net | Perseid 2027 predictions | the peak time | 3 |
| www.teaboard.gov.in | auction prices | a tea price | 3 |
| home.iitk.ac.in / www.currentscience.ac.in | Balasubramaniam's iron-pillar papers | the scholarly rust explanation | 2 |
| old.iupac.org | Chemistry International article on the Delhi iron pillar (WebFetch: ENOTFOUND, one attempt) | same | 3 |
| themathesontrust.org | Schmidt-Madsen, "Road Maps for the Soul" (PDF) | gyan chaupar scholarship | 2 |
| www.bl.uk | Richard Johnson album board (Lucknow 1780s) | the oldest board; picture licence | 2 |
| ia600100 / ia800100 .us.archive.org | https://ia800100.us.archive.org/29/items/clevelandart-1936.683-couple-playing-chaup/1936.683_full.jpg | Cleveland CC0 "Couple Playing Chaupar", c. 1790–1800 | 1 (best chaupar picture) |
| ia600903 / ia800903 | https://archive.org/details/clevelandart-2013.304-hulagu-khan-giving-a (files on ia600903) | Cleveland CC0 Akbar-studio feast, c. 1596–1600 | 2 |
| ia600903 / ia800903 | https://archive.org/details/financespublicwo00strauoft (page images, leaves for pp. 219–220) | Strachey page image | 2 |
| ia801403 / ia601403; ia601407 / ia801407 | https://archive.org/details/in.ernet.dli.2015.32526 ; https://archive.org/details/india.history.resource.117529 | Blochmann page images: check Ain recipe and chaupar quotations | 1 |
| ia801608 / ia601608 | https://archive.org/details/in.gov.ignca.29270 | Kaye's plates and page images | 2 |
| ia601604 / ia801604 | https://archive.org/details/detailsrocketsy00Cong | Congreve 1814 plates | 3 |
| ia800607 / ia600607 | https://archive.org/details/india.history.resource.40285 | Robinson page images | 3 |
| ia800701 / ia600701 | https://archive.org/details/AHistoryOfChessHJRMurray | Murray page images | 3 |
| api.artic.edu; Met mirrors | — | further CC0 Mughal pictures | 3 (not requested) |

Not tried: the page images of the Bombay Gazetteer (`in.gov.ignca.30445`, server not looked up), and the Fleet Plate XXI A leaf (allowed server, leaf unknown). Both are cheap round-2 items.

# Open questions

1. **Bombay–Thane:** the date 16 April 1853 is illegible in the OCR read. Confirm it on the Gazetteer page image, or with another primary source.
2. **Ain quotations** are all from OCR. Check them on Blochmann page images, especially the khichri line, the chaupar marathon and "sanbúsah".
3. **Dean Mahomed's birth year:** 1759 (Travels, 1794) or 1749 (Shampooing, 1838 edition)? Fisher's biography settles it [from memory: 1759].
4. **Lonar's age:** NASA 2004 (35,000–50,000 years) or Ar–Ar about 570,000 years (2011, from memory)?
5. **Wellcome V0046057:** does the Persian cartouche name Jahangir? A Persian reader is needed.
6. **The tea engraving's date** (Wellcome "1850"; the Rosekandy station may be later).
7. **Independence Day numbering** (80th anniversary or "81st Independence Day").
8. **All Part C prices** must be re-checked on the official sites, with dates.
9. **The Hume tenure** (1867 or 1868 to 1870): from a primary source, e.g. the Inland Customs reports.
10. **Square names on the gyan chaupar board:** a reader of Devanagari (Hindi/Marathi) should confirm squares 5, 16, 17, 55, 56, 65 and 69.
11. **The snakes in a drawn board:** the brief bans animal drawings. Use plain bands, or label them "slides". Editor's call.
