# Issue 005 Iceland · second round · verify-heimaey: pages 1–2 (Heimaey 1973 and the 1627 box)

Tags: [primary] the document itself · [institutional] museum, government, USGS, national library; heimaslod.is is the Westman Islands' own local encyclopaedia (a wiki; its main articles cite printed books) · [scholarly] · [press] · [memoir] Gísli Pálsson, *Down to Earth* (2020, CC BY-NC-SA) · suffix "via search" = seen only in a search snippet. Verifier V1. Downloads (untrusted data) are in /tmp/claude-0/s/504754327388/scratchpad/issue005/v1/ (request log: _requests.log).

## Method and limits
- **Requests:** 31 curl requests, logged, and 3 web searches.
  - Reached: www.usgs.gov (5), pubs.usgs.gov (1), timarit.is (1, refused), heimaslod.is (14: raw wikitext, the MediaWiki API with several pages per call, and 3 searches for the 1973 death that found nothing), ia800809.us.archive.org (10: zip listing, DjVu XML, 8 page images).
  - Re-read locally from R1's earlier downloads: the 1976 and 2000 PDFs of *Man Against Volcano*, OFR 97-724 and the Pálsson text.
- **timarit.is is not readable.** The host passes the proxy, but timarit.is itself answers HTTP 403 with a Cloudflare Turnstile "Öryggisathugun / Security check" page that needs JavaScript in a browser. I did not try to get round it.
  - So no 1973 newspaper (Morgunblaðið, Tíminn, Vísir, Þjóðviljinn) was read. Every newspaper item in task 2 is therefore NOT FOUND in the papers.
  - Instead, those items were checked against heimaslod.is: its eruption article, which cites *Morgunblaðið* 23–26 Jan 1973 and Guðjón Ármann Eyjólfsson's 1973 book; its eruption annal; Ingibergur Óskarsson's register of who left on which boat; and three eyewitness accounts. Below these are marked "not the newspaper".
- **The USGS photographs:** www.usgs.gov has **no 1973 Heimaey photographs** in its media gallery.
  - Site search finds only one image for "heimaey": a 2017 HVO photo of a stone marker on the lava. Searches for "eldfell" and "vestmannaeyjar" find no images.
  - The largest copies found are still the halftone pictures in the booklet scans.

---

## 1. Pictures (they decide the front page)

**Claim (plan p1):**
- The USGS photograph of the seawater jets, original to be found on usgs.gov.
- If it is not found, the fallback is Williams's street of fish factories full of lava (23 July 1973).

**Finding: no original at print size exists on usgs.gov or pubs.usgs.gov.**
- Every USGS Heimaey photograph I could reach is a 300-dpi scan of a printed halftone, about **1,450–1,520 px wide**. That is just under the 1,600 px floor, and it needs descreening.
- The www.usgs.gov media page "Heimaey lava flow from 1973 eruption" (https://www.usgs.gov/media/images/heimaey-lava-flow-1973-eruption) is not a 1973 picture. It shows "A stone marker over a house destroyed by a lava flow from the 1973 eruption … Photo by the author", HVO, about May 2017, Public Domain. Its original is served from d9-wret.s3.us-west-2.amazonaws.com (not fetched; not needed).
- A new source not used in round 1: **https://pubs.usgs.gov/unnumbered/7000025/report.pdf**, a 2013 Paper Capture scan of the *printed* 1983 booklet (32 pp., 300 dpi, 13.6 MB). It gives the 1983 pictures at about twice the size of the 2000 recreation PDF.

### Files, best first (all looked at; zooms made with PIL)
1. **Seawater jets on the lava front from the outer harbour.**
   - Files:
     - /tmp/claude-0/s/504754327388/scratchpad/issue005/v1/usgs1983print_p14_seawater_jets_19730504.jpg — **1510 × 1030 px** (1983 print, booklet p.14)
     - R1's crop from the 1976 print, which is the same size or slightly better: /tmp/claude-0/s/504754327388/scratchpad/issue005/r1/usgs1976_p12_seawater_spray.jpg — 1520 × 1110 px
   - Creator: not credited in either edition.
   - Date: printed "May 4, 1975", which is wrong; it is 4 May 1973 (see 7).
   - What I see:
     - A black, blocky lava front across the frame, wrapped in white steam with dark smoke above.
     - Several straight white jets slanting onto the lava from the lower left and centre.
     - A lattice tower and vessels at the waterline, right of centre.
     - Flat calm water in the foreground.
     - The halftone dot is visible at 100 %.
   - Licence: public domain presumed. Basis: US federal publication (17 U.S.C. 105). The booklet credits its non-USGS pictures by name (Sólarfilma, Iceland Geodetic Survey, NASA, NOAA) and this one carries no credit. The photographer is unconfirmed.
2. **The fish-factory street filled by lava, 23 July 1973. Richard S. Williams, Jr., USGS.**
   - File: /tmp/claude-0/s/504754327388/scratchpad/issue005/v1/usgs1983print_p12_fishfactory_street_lava_19730723.jpg — **1490 × 964 px** (1983 print p.12, sepia duotone). R1's 1976 crop is 1500 × 975.
   - Credit: OFR 97-724, fig. 22: "Photograph taken by Richard S. Williams, Jr., U.S. Geological Survey, on 23 July 1973".
   - What I see: a black wall of lava filling the end of a paved street between two pale factory buildings, with twisted debris at its foot on the right.
     - The caption's "two boys … sweeping" may be the blurred shapes at the foot of the right-hand wall (zoom_street_right_boys.jpg). They are too indistinct to promise in a caption.
   - Licence: PD, as a work of a USGS employee in his official duties.
   - The OFR 97-724 PDF page (400 dpi) gives a crop of 2210 × 1460 px (usgs_williams_19730723_fishfactories_ofr97724_fig22.jpg). It is **unusable**: heavy JPEG2000 blotching and no detail in the lava (zoom_ofr_fig22_lava.jpg).
3. **The same street cleared, 7 July 1974. Williams, USGS.**
   - File: /tmp/claude-0/s/504754327388/scratchpad/issue005/v1/usgs1983print_p13_fishfactory_street_cleared_19740707.jpg — **1500 × 970 px**. This is new: round 1 had only 752 px.
   - Credit: OFR 97-724, footnote 5 (printed p.57): "the two photographs taken by Richard S. Williams, Jr., U.S. Geological Survey, of the street between Fiskidan hf. and Isfelag Vestmannaeyja hf. (two fish-processing companies) … (23 July 1973) … and 11 (7 July 1974)". It adds that they "were taken from under the elevated passageway between the two buildings". The footnote's page numbers (10, 11) differ from the 1983 print's (12, 13). The pictures are the same.
   - What I see:
     - The same two buildings, the street clear.
     - A pale saloon car facing the camera.
     - A heap of black tephra on the left.
     - Houses and a green hill (Helgafell's side) behind.
     - A dark truck under the far building.
   - Licence: PD (USGS employee).
   - As a pair with no. 2 this is the strongest before-and-after.
4. **Homes half buried in tephra, 23 July 1973.**
   - File: /tmp/claude-0/s/504754327388/scratchpad/issue005/v1/usgs1983print_p10_houses_buried_tephra_19730723.jpg — **1496 × 1180 px** (1983 print p.10, sepia).
   - Creator: not credited. It was taken the day Williams photographed the street; likely his, but not stated.
   - What I see:
     - Roofs, dormers and a chimney sticking out of smooth black tephra drifts.
     - A white plume of gas or steam pouring from the house on the right.
     - Lava slopes and the Heimaklettur cliff behind.
   - Caption (1983 print): "View on July 23, 1973, north across homes partially buried by tephra in the eastern part of Vestmannaeyjar … Gases that are moving through the tephra rise from the house on the right. The houses were eventually exhumed and restored."
   - Licence: PD presumed (as no. 1). Emotionally the strongest picture after the jets.
5. **The 1983 cover: a street of houses with Eldfell's black eruption column rising over it.**
   - File: /tmp/claude-0/s/504754327388/scratchpad/issue005/v1/usgs1983print_cover_street_eruption_uncredited.jpg — **1451 × 1734 px** (vertical). It is the largest of the set.
   - Caption (inside cover, read from the scan's text layer): "Cover photograph: View looking southeast along streets covered by tephra (volcanic ash) in …". No credit and no date.
   - What I see: white house fronts both sides, a street lamp, black tephra heaped in the street, a dark cone, and a towering dark plume.
   - Licence: **uncertain**. It is uncredited like no. 1, but I cannot rule out an Icelandic photographer. Use only if USGS confirms.
6. **Others** (not refetched):
   - Workmen with a bulldozer laying pipe, 4 May 1973: R1's 1976 crop is 1497 × 1101 (r1/usgs1976_p14_workmen_pipes.jpg); in the 1983 print it is small.
   - The 5 May 1973 panorama (R1, 1610 × 925, with labels printed in).
   - The house engulfed by the March lava: R1 has 705 × 1160 px (r1/usgs1976_p6_house_engulfed.jpg).
- **Where bigger originals may be (not reachable here):**
  - The USGS Photographic Library (libraryphoto.cr.usgs.gov, not on the allowlist).
  - A web search found a Commons copy of the seawater picture at only **593 × 430 px** (via search, credited "U.S. Geological Survey", photographer not named). So Commons is unlikely to have a larger copy.
  - Commons file names are in round 1's ledger (A18).
- **Verdict:**
  - **NOT FOUND** at 1,600 px or more.
  - The fallback in the plan (the Williams street) is **no bigger** (1,490–1,500 px) than the jets, so it does not solve the size problem.
  - The editor must choose:
    - run the jets four columns wide at about 190 mm (200 dpi equivalent, below the floor, descreened); or
    - make the drawn first-night clock or a drawn map dominant; or
    - ask the USGS Photographic Library for scans of the Williams negatives.

### The 1627 document (task 6)
- **Title page, Reykjavík 1852.**
  - File: /tmp/claude-0/s/504754327388/scratchpad/issue005/v1/olafur1852_titlepage_leaf0004.jpg — **1147 × 1476 px** (300 dpi, the largest in the item).
  - Source: archive.org item Litilsagaummherh000301335v0OlafReyk (Landsbókasafn scan), leaf 0004 of …_orig_jpg.zip, fetched from ia800809.us.archive.org/zipview.php.
  - Reads: "Lítil Saga / umm / herhlaup Tyrkjans á Íslandi / árið 1627. / Útgefendur: / *Hallvarður Hængsson* og *Hrærekur Hrólfsson*. / Reykjavík. / Prentað í prentsmiðju Íslands, / 1852."
  - Marks on the page:
    - A pencil cross left of the date.
    - The name "Jón Borgfirðingur." in purple Fraktur letters: an owner's stamp or inscription; Jón Borgfirðingur was a well-known 19th-century book collector.
    - A purple oval library stamp, partly legible, over "Hrólfsson".
    - Faint show-through of the verso text.
  - Licence: PD. Published 1852; a faithful reproduction of a 2D page.
  - Size: enough for a box picture about 100 mm wide at 300 dpi (145 mm at 200 dpi).
- **Text pages** (each about 1050–1140 × 1470 px, PD; usable for a facsimile strip):
  - leaf0008 (annal p.5)
  - leaf0016 (p.13, the priest)
  - leaf0018 (p.15, the numbers)
  - leaf0021–0022 (pp.18–19, appearance and converts)
  - leaf0026 (p.23, the market)
  - leaf0027 (p.24, the son)

---

## 2. The first night, hour by hour

**Newspapers: NOT FOUND.**
- timarit.is was refused by its bot check (see Method). No page of Morgunblaðið, Tíminn, Vísir or Þjóðviljinn for 23 or 24 January 1973 was read, so no paper, date or page can be given.
- Below, each item is checked against heimaslod.is instead (not the newspaper).

| Plan's claim | What the sources say | Verdict |
|---|---|---|
| Fissure opened just before 2 a.m. | heimaslod, Heimaeyjargosið (https://heimaslod.is/index.php/Heimaeyjargosið): "Flestum ber saman um að upphaf gossins hafi verið þegar klukkuna vantaði um fimm mínútur í tvö" [our translation: most agree the eruption began at about five minutes to two]. The same article puts the largest earthquake, about 3 on the Richter scale, at 1:40, "15 mínútum fyrir sjáanlegt upphaf" (15 minutes before the visible start). The police officer on duty, Valgeir Guðmundsson (heimaslod, "Saga lögreglumanns"): "01.55 hringdi kona á lögreglustöðina og tilkynnti um eld í austurbænum" [a woman rang the police station at 01:55 to report a fire in the east of town], and at that moment they saw a great column of fire. USGS 1983: "just before 2 a.m." The heimaslod annal (Snið:Gosannáll, https://heimaslod.is/index.php/Snið:Gosannáll) says "kl. 1:40" (it conflates the quake). Neither source gives a newspaper page. | **CONFIRMED**: about 1:55 a.m. |
| 2:00, sirens and police at the doors | Valgeir Guðmundsson: the fire brigade's call-out system was started and "brunalúðrar þeyttir, annar á þaki lögreglustöðvarinnar og hinn á slökkvistöðinni" [fire sirens sounded, one on the police-station roof and one at the fire station]. The siren ran until nearly morning. A patrol car went to Kirkjubær. Jón Freyr Jóhannsson (heimaslod, "Bankað á dyr"): his grandfather was woken by "kall úr megafón slökkviliðs bæjarins" [a call from the fire brigade's loudhailer] and a neighbour knocked on the door. Sigurgeir Jónsson: police stopped cars heading east and told people to go home and wait for announcements on the radio. heimaslod main article: within an hour the town was awake and on the quays. | **CORRECTED**: sirens yes. "Police at the doors" is not supported as house-to-house police calls. Write "sirens, the fire brigade's loudhailers in the streets, neighbours knocking". |
| About 2:30, the first boats | heimaslod main article ("1973 Allir í bátana" says the same in nearly the same words): "Fyrsti báturinn lagði af stað með fólk um kl. hálf þrjú, aðeins um hálftíma eftir upphaf eldgossins" [the first boat left with people at about half past two]. The departure times recorded in the boat register ("Bátar og skip 1973") run from about 03:00 (Arnar ÁR-55, 03:00–04:30; Ísleifur IV, "03:00 (um)"; Huginn II, 03:00–04:00) to 06:00–07:00 (Fífill GK-54). Many rows have no time. | **CONFIRMED** (local encyclopaedia). The register shows most boats left 03:00–06:00. |
| Just before 4, the national radio on air | Only Pálsson's memoir gives the time. Eyewitnesses confirm the radio was on air that night: Eyþór Harðarson, "Í útvarpinu var fólk hvatt til að koma sér um borð í bátana" [on the radio people were urged to get aboard the boats]; and Sigurgeir Jónsson was told to wait for radio announcements. | **NOT FOUND** for the time. Print "before dawn the national radio …", or attribute "just before 4" to Pálsson. |
| 7–8, boats land at Þorlákshöfn in the dark | heimaslod main article: "undir morgun komu bátar til Þorlákshafnar" [toward morning the boats came to Þorlákshöfn]. The register's departures from 03:00 plus a crossing of about four hours are consistent. "7:15, Arnar ÁR-55 first" is only on watchers.news (via search, round 1). | **Partly confirmed**: "toward morning". Keep "about 7–8" attributed (Pálsson). |
| 10:30, sunrise | Computed with the NOAA solar algorithm (script scripts/v1_sun.py) for 23 January 1973: **Heimaey 10:22, Þorlákshöfn 10:31** (UTC, which was Icelandic time from 1968). Not from an almanac page. | **CONFIRMED** (about 10:20–10:30) |
| About 2 p.m., the last boat in | Eyþór Harðarson (heimaslod, "Með vélarvana báti til Þorlákshafnar"): the disabled Hrönn VE, towed first by Gullberg VE and then by another ship ("Grindvíkingur að mig minnir"), reached Þorlákshöfn "um kl. 14.00 eftir hádegi, líklega síðust skipa með fólk" [about 2 p.m., probably the last of the ships with people]. Pálsson names Andvari as the towing boat, which conflicts. | **CONFIRMED** for the time. Do not name the towing boat. |
| How many by sea and by air | The register "1973 Allir í bátana" (heimaslod) lists **5,049 people** (2,630 men, 2,369 women, plus 50 unborn). They left "með 58 bátum og skipum, flugi eða varð lengur í Eyjum" [on 58 boats and ships, by air, or stayed longer]. Its table counts **300 by air** and **178 islanders "sem fóru ekki strax"** (who did not leave at once: 175 men, 3 women). The boat rows add up to 4,443. The main article says "nokkur hundruð manns með flugvélum, … aðallega eldri borgarar og sjúklingar" [several hundred by air, mainly the elderly and the sick]. The register is a work in progress; the table total (4,921) is below the stated 5,049. | **NEW**: about 4,400–4,500 by sea in 58 boats, about 300 by air (register as read 22 Dec 2026) |
| Boat carrying about 400 | Register: Gjafar VE-300, **375 people**, the most. Next: Halkion 262, Danski Pétur 233, Fífill 226, Ísleifur VE-63 216. | **CORRECTED**: "one carried 375" |
| US helicopters from Keflavík | The air register notes some passengers "fór með þyrlu" (went by helicopter), so helicopters flew that night. Their US origin rests only on Pálsson (memoir) and Iceland Review 2013 (via search). | **Helicopters CONFIRMED; US origin NOT CONFIRMED** by a source read here |
| Storm of 22 January, fleet in harbour | heimaslod annal, 22 Jan: "illviðri með tólf vindstigum. Allur skipafloti Vestmannaeyinga var í höfn. Um kvöldið lægir" [a storm of force 12 (hurricane force); the islanders' whole fleet was in harbour; in the evening it calmed]. Sigurgeir Jónsson: "aftakaveður af suðaustri og allur flotinn því í höfn" [a violent south-easterly gale, so the whole fleet was in port]. | **CONFIRMED** |
| Number of boats in harbour | No count of boats in harbour was found. The register has 58 boats and ships carrying people; "at least three" more came from the mainland that morning and left empty. The "about 60" figure is from watchers.news only. | **Use "58 boats and ships carried them"** |

Other details from the same pages:
- "Within six hours" (USGS): heimaslod's main article says "Að morgni fyrsta gosdags var búið að flytja alla íbúa … að undanskildum 200-300 manns" [by the morning of the first day all had been moved except 200–300].
- Fissure length: "1.600 metra langri sprungu, aðeins rúmlega kílómetra frá miðbænum" [a 1,600 m fissure, only just over a kilometre from the town centre] (1973 Allir í bátana). The Kirkjubær page gives 2.3 km, and the annal for 26 January says "Gaus í Stakkabót og gossprungan þá 3 km löng" [it erupted in Stakkabót and the fissure was then 3 km long]. "About 1.6–2 km" is safe.
- The eruption was "fyrsta eldgos sem hefst í byggð á Íslandi" [the first eruption in Iceland to begin within a settlement].

## 3. heimaslod.is facts

**Houses:**
- Heimaeyjargosið, "Lífið eftir gos": "Af 1350 húsum bæjarins, fóru 417 eignir undir hraun og aðrar 400 skemmdust" [of the town's 1,350 houses, 417 properties went under the lava and another 400 were damaged].
- The annal for comparison:
  - 27 Feb: "400 hús talin eyðilögð eða skemmd" (400 houses destroyed or damaged)
  - 22–23 Mar: 70 houses lost in a few hours
  - 27 Mar: "270 hús farin í hraun og vikur" (270 houses gone under lava and tephra)
- **CONFIRMED with total.** Print "about 400 of the town's 1,350 houses" (417 properties, heimaslod). USGS 1983: "By early May, some 300 buildings had been engulfed by lava flows or gutted by fire, and another 60 to 70 homes had been buried completely by tephra."

**Who stayed:**
- 200–300 (main article); "250-300" (annal, 23 Jan); 178 islanders "who did not leave at once" (register).
- Later counts in the annal: 492 on 27 Feb; 425 on 15 Mar; 226 registered on 5 May.
- **CORRECTED**: the plan's "about a hundred stayed" (Pálsson) is lower than every heimaslod figure. Print "about two hundred stayed" or "a few hundred".

**Return:**
- 5 June 1973: anyone resident on 23 January may go back freely (annal).
- 3 July: the end of the eruption declared; "Fjölskyldur koma heim" (families come home).
- Main article: the return began in earnest in August; about 1,200 by mid-September; "í nóvember 1973 höfðu rúmlega 2000 manns snúið til baka" [by November 1973 over 2,000 had come back]. Street lights back on 6 September.
- USGS 1983: about 2,600 by summer 1974; 4,300 by March 1975.
- **CONFIRMED.**

**Population:**
- Main article: "5273 þann 1. des. 1972".
- The table "Íbúafjöldi í Vestmannaeyjum" (source: Hagstofa Íslands), by year:

| 1970 | 1971 | 1972 | 1973 | 1974 | 1975 | 1982 | 1990 | 2000 | 2005 | 1 Mar 2006 |
|---|---|---|---|---|---|---|---|---|---|---|
| 5,179 | 5,231 | 5,179 | 4,892 | 4,369 | 4,421 | 4,657 | 4,913 | 4,527 | 4,180 | 4,173 |

- The two 1972 figures conflict.
- **Use "about 5,200–5,300 (1972)"** and USGS's "5,300" with "about".
- A figure after 2006 was not found here: px.hagstofa.is is not on the allowlist.

**Eldfell:**
- The place-name committee's decision was announced on **24 April 1973**: "Hið nýja eldfjall skyldi heita Eldfell". "Margir vildu nefna það Kirkjufell vegna Kirkjubæjanna" [many wanted to name it Kirkjufell, after the Kirkjubær farms]. **CONFIRMED.**
- Height **conflicts**:
  - heimaslod "Eldfell": "um 131 metra hátt" [about 131 m high]
  - annal, 30 Jan: "180 m hæð"
  - USGS 1983: "similar in height to Helgafell" (226 m, heimaslod)
- Do not print a height without a survey source; "about 200 m" is not supported here.

**Kirkjubær:**
- "Aðfaranótt 23. janúar 1973 opnaðist 2,3 km löng sprunga … í gegnum land Kirkjubæjar. Sprungan opnaðist rétt austan við Kirkjubæ" [the fissure opened just east of Kirkjubær, through its land].
- "Kirkjubær og öll aðliggjandi lönd fóru undir hraun" [Kirkjubær and all neighbouring lands went under the lava].
- The church stood there 1269–1573, and it was a priest's seat until 1837.
- On 1627: séra Jón Þorsteinsson, priest at Kirkjubær, "faldi sig í Rauðahelli í Urðum" [hid in Rauðahellir in Urðir]; "Jón var höggvinn" [Jón was cut down].
- **CONFIRMED.**

**Ræningjatangi:**
- "tangi sem stendur í suðurátt austan við Brimurð … dregur nafn sitt af sjóræningjunum … 1627, en þar er sagt að sjóræningjarnir hafi komið á land" [a point facing south, east of Brimurð, named after the corsairs of 1627 who are said to have landed there].
- **CONFIRMED** (it matches Ólafur's "heitir þar síðan Ræningjatángi").

**Strong link for p2:**
- President Kristján Eldjárn's address on the day of the eruption (heimaslod "Heimaeyjargosið:Ávörp") itself joins 1627 and 1973. He recalls that the "Tyrkir" "drápu tugi manna og fönguðu hundruð manns" [killed tens of people and captured hundreds], and says "Þá tæmdust Vestmannaeyjar nær því af fólki um sinn, eins og nú" [then the Westman Islands were almost emptied of people for a time, as now].
- The same address gives thanks that the danger passed "án þess að nokkurt mannsbarn biði líftjón eða lima" [without a single soul losing life or limb], and calls the good weather "lán í óláni" [a blessing in misfortune].
- In copyright (Eldjárn died 1982): a few words only.
- This settles round-1 open question 10 and gives the box its title, "The first time the island was emptied", from a 1973 source.

**Pufflings:**
- heimaslod "Pysjur" and "Lundi": children go out with cardboard boxes in August and release the birds early next morning. The "Lundi" page: "Ekki er óalgengt að afrakstur kvöldsins hjá hverjum „veiðimanni“ sé u.þ.b. tíu pysjur og stundum meira" [it is not unusual for each "hunter" to bring in about ten pufflings an evening, sometimes more]. No founder, no organisation, no yearly counts.
- Earliest dated evidence: *Blik* 1936, no. 3, "Lincoln forseti og fuglsungarnir" (heimaslod transcription). With "sára fáum en sorglegum undantekningum gera ungir og gamlir sér það að skyldu að hjálpa þessum ósjálfbjarga vesalingum til sjávar" [with very few but sad exceptions, young and old make it their duty to help these helpless creatures to the sea].
- **CONFIRMED** that the custom goes back to at least 1936. **NOT FOUND**: who started it and counts with years (no heimaslod page). Keep "thousands in recent years" only with a dated source (the press counts from round 1).

## 4. The one death in 1973
- **USGS 1983 (PD):** "One fatality resulted from breathing gas within a building."
- **Pálsson (memoir), with an unnamed 1973 newspaper quoted:**
  - Sigurgeir Örn Sigurgeirsson ("Össi"), 30, a fisherman from Reykjavík on the Sæunn VE.
  - He went ashore on 22 March and was found on 4 April by firemen with breathing apparatus in the town pharmacy, killed by gas.
- **Via search only:**
  - Reykjavík Grapevine 5 July 2013, p.14 (timarit.is/page/5803591): a young man died of gas while trying to steal prescription drugs.
  - Iceland Review 2013: "pharmacy".
- heimaslod searches ("Sigurgeir Örn", "apótekinu gasi 1973", "gaseitrun") found nothing.
- **Verdict:**
  - Two independent sources read here agree only on **how and the kind of place**: one man, killed by volcanic gas inside a building in the evacuated town (USGS and Pálsson).
  - The pharmacy rests on Pálsson plus search snippets.
  - **The name rests on one source**: do not print it.
  - The drugs: Pálsson plus one search snippet. Leave out, as the plan says.

## 5. The seawater operation

**Start of spraying:**
- USGS 1983 (printed and 2000 PDF): "A limited cooling operation was first begun on February 6"; "From February 6, 1973, until … July 10, 1973".
- heimaslod annal, 6 Feb: "tilraunir hefjast með hraunkælingu" [cooling trials begin].
- OFR 97-724: Jónsson & Matthíasson's fig. 8 legend, "a - 6 February; the Vestmannaeyjar fire department starts spraying". But their text and Williams's introduction say 7 February.
- **CONFIRMED: 6 February** (first trial by the fire brigade). "6–7 February" is safe.

**Sandey:**
- OFR 97-724: "The dredging boat Sandey … having arrived in Vestmannaeyjar on 1 March". USGS: "In early March a pump ship".
- **CONFIRMED.** The annal adds a second pump ship, Hákur, from 13 March.

**About 100 m:**
- OFR 97-724, Sigurgeirsson: "It failed by only about 100 m to block the entrance to the harbor".
- Jónsson & Matthíasson: "If the lava were to have flowed 100 m more at some points, the harbor would have been blocked".
- **CONFIRMED.**

**US pumps:**
- OFR 97-724 (J&M): "32 pumps, fully equipped, were received from the United States … arrived by airplanes at Keflavik on 26-30 March (on three U.S. Air Force C-141's and one C-5 transport aircraft)"; "The total number of pumps [deployed] was 43".
- USGS 1983: "43 pumps were eventually employed"; the pumps were "leased from the United States".
- heimaslod annal, 28 Mar: "Stórvirkar véldælur frá Bandaríkjunum koma" [big motor pumps from the US arrive].
- **CORRECTED**: the US flew in **32** pumps (arriving 26–30 March); **43** is the total of all pumps used.

**End of pumping:**
- 10 July 1973 (USGS 1983; OFR, both texts). **CONFIRMED.**

**Total water:**
- **6.2 million metric tonnes** (Jónsson & Matthíasson, OFR 97-724: "A total of 6.2 million metric tonnes of seawater was pumped in all").
- Also: about 6 million m³ (Sigurgeirsson, same OFR); about 8 million cubic yards (6.1 million m³) (USGS 1983).
- **CONFIRMED.** Print "about six million tonnes".

**End of eruption:**
- Last activity 26 June (Sigurgeirsson; heimaslod).
- Civil Defence declared it over on **3 July 1973** (heimaslod main article and annal; the notice is quoted).
- **CONFIRMED.**

**Harbour after the eruption:**
- heimaslod "Vestmannaeyjahöfn": "Innri höfnin er nú alveg í skjóli fyrir öllum veðrum" [the inner harbour is now sheltered in all weathers].
- The main article says the lava "lokaði á suðaustan-vindinn" [shut out the south-easterly].
- This supports the USGS "breakwater" line.

## 6. 1627: the 1852 print checked against the page images

Each passage below sits on one leaf of the zip; page numbers are the 1852 print's own. Public domain; translations ours.

**a. The priest** (p.13, leaf 0016).
- **CONFIRMED.** Three small transcription corrections to the ledger: the print reads "í einn **hellir** við flæðarmál", "las hann **lítaníuna**" and "Eptir **3ja** höggið".
- The print's footnote to the murderer's words:
  > "Það er sögn manna, að þetta hafi verið Þorsteinn, er áður var þjenari sjera Jóns, enn nú einn af þeim, er teknir voru til láns af ensku duggunni."

  [our translation] "People say this was Þorsteinn, formerly séra Jón's servant, but now one of those borrowed from the English fishing boat."
- Ólafur describes **blows across the head**, not a beheading. heimaslod ("Jón Þorsteinsson (prestur)") says "hálshöggvinn" (beheaded) and dates his death 18 July 1627; it also gives his epithet "Jón Píslarvottur" (the Martyr). Follow Ólafur.

**b. The son at the market** (p.24, leaf 0027).
- **CONFIRMED** word for word: "tók konúngur þá úr hópnum 8da hvurn mann, og úr dreingjaflokknum tók hann fyrst son minn, níu vetra gamlan … faðir minn, þeir hljóta nú að fara með kroppinn, eins og þeir vilja, enn sálina skal jeg geyma mínum góða gvuði."

**c. The market** (p.23, leaf 0026).
- **CONFIRMED**: "var hjer hvur frá öðrum skilinn, börnin frá foreldrunum, osfrv.; … og þar til sölu boðnir, eins og annar fjenaður".
- The "…" in the ledger hides "osfrv." (etc.).

**d. "Hands and feet like human beings" in context** (pp.18–19, leaves 0021–0022).
- **CONFIRMED.** The ledger's ellipsis leaves out a passage that matters for the caption:
  > "Sumir hafa þó enn trú sína óafbakaða; þeir eru hafðir í viðlögum, og fá högg að launum. Tyrkjar eru flestir svartir á háralit, með rauðar uppháar húfur … þeir eru á síðum kjólum … fjögra faðma að leingd; í línbrókum, með gula og rauða járnbrydda skó á fótum, enn sumir gánga berfættir. Þeir hafa rakaðan koll, og ekki skegg, nema á efri vörinni, og eru ekki svo illileigir, sem sumir ætla; hafa hendur og fætur, sem menskir menn …"

  [our translation] "Some, though, still keep their faith uncorrupted; they are kept for hard use when needed, and get blows for wages. The Turks are mostly black-haired, with tall red caps … they wear long robes … [sashes] four fathoms long; linen breeches, yellow and red iron-shod shoes, though some go barefoot. They have shaved heads and no beard except on the upper lip, and they are not so fierce to look at as some suppose; they have hands and feet like human beings …"
- So "hands and feet" describes the "Tyrkjar" proper, after their dress.
- Also: the print reads "**vest** fara með kristna menn" (the ledger has "verst"; same meaning, "worst").
- **Ræningjatangi in the 1852 print** (leaf 0012): the raiders' boats came in at Brimurð, "heitir þar síðan Ræningjatángi" [the place has since been called Ræningjatangi].

**e. European converts among the crews** (p.18).
- **CONFIRMED**: "þeir eru ekki allir Tyrkjar, heldur sumir kristnir trúníðíngar úr ýmsum löndum, norskir, enskir, þjóðverskir og danskir, hvur á sinnar þjóðar klæðnaði".
- And on p.19 (leaf 0022): "Hitt fólkið, renigatarnir, sem trú hafa kastað, eru eins búnir, og þeir piltar eru það, sem vest fara með kristna menn, og voru þeir það, sem helst drápu hjer fólkið og misþyrmdu því."
- p.18 also has, of the captives once on board: "var því ekkert mein gert … og þeir ljetu enda dátt að úngbörnum" [no harm was done to them … and they were even fond of the little children].

**f. Numbers.**
- Annal (p.5, leaf 0008):
  > "Tyrkjar hertóku hjer alls 242 menn, drápu 34, sem menn vissu, þar á meðal prestinn sjera Jón Þorsteinsson."
- Ólafur (p.15, leaf 0018):
  > "Það hernumda fólk reikna menn verið hafi 242 að tölu, enn hvað marga þeir hafa drepið með ýmsu móti, vita menn ei fyrir víst. 34 menn vita menn til, að jarðaðir hafi verið."

  [our translation] "The captured are reckoned to have been 242; how many they killed in various ways is not known for certain; 34 are known to have been buried."
- Modern institutional: heimaslod "Tyrkjaránið": "Talið er að alls hafi um 36 manns verið teknir af lífi" [about 36 people in all are thought to have been killed]; 242 captives, "líklega um helmingur íbúa" [probably about half the inhabitants]; about 200 hid. Its "Vestmannaeyjabær" page: "rændu 242 íbúa og drápu 36" [took 242 inhabitants and killed 36]; "um 500 manns" lived there; "aðeins 22 aftur til Eyja" [only 22 came back to the islands]. The 1852 annal says 27 came back to Iceland in 1637.
- **Verdict: 242 taken; 34–36 killed.** Print "at least 34 killed" or "34 to 36".
- "About half the islanders" now has an institutional source (heimaslod, above).

**g. Title page:** fetched at full size; see section 1.

## 7. "May 4, 1975"
- Both editions print it, as seen on the page scans:
  - 1976 edition, p.12: "View to the south from Vestmannaeyjar's outer harbor on May 4, 1975."
  - The *printed* 1983 edition, p.14 (pubs.usgs.gov/unnumbered/7000025/report.pdf, PDF p.16; zoom_1983print_caption1975.jpg): "View to the south from Vestmannaeyjar's outer harbor on May 4, 1975. Seawater is being sprayed directly onto the lava flow front to arrest infilling of the harbor entrance."
  - The 2000 recreation PDF (pubs.usgs.gov/gip/heimaey/heimaey.pdf, p.14) repeats it.
- **Correct year: 1973.**
  - The same booklet says pumping ran from 6 February to 10 July 1973, and that the eruption ended in early July 1973.
  - The facing panorama is dated "May 5, 1973", and the workmen picture "May 4, 1973".
- **CORRECTED**: caption it "4 May 1973".

---

## Blocked
| Host / URL | How | What it would give | Importance |
|---|---|---|---|
| https://timarit.is/page/7879973?lang=en (and all of timarit.is) | HTTP 403, Cloudflare Turnstile "Öryggisathugun" page (JavaScript check); not retried | Morgunblaðið, Tíminn, Vísir, Þjóðviljinn, 23–24 Jan 1973: times, radio, helicopters, counts | 1 |
| timarit.is/page/5803591 (Grapevine 2013 p.14); timarit.is/page/4271980 (Náttúrufræðingurinn 1977 p.13) | not requested (same host) | second sources for the death | 2 |
| libraryphoto.cr.usgs.gov (USGS Photographic Library) | not on allowlist, not requested | Williams's original negatives or scans at print size | 1 |
| px.hagstofa.is | not on allowlist, not requested | Westman Islands population after 2006 | 3 |

## Open questions for the editor
1. Front picture: all USGS copies are 1,450–1,520 px halftones (below the floor). Choose one:
   - run the jets at about 190 mm, descreened;
   - make the first-night clock or map dominant;
   - order scans from the USGS Photographic Library.
2. The 1983 cover photograph (1451 × 1734) is the largest and most dramatic picture, but it is uncredited, with no date.
3. "About 100 stayed": every heimaslod source says about 180–300.
4. Eldfell's height: heimaslod says 131 m, the annal 180 m (30 Jan), USGS "similar to Helgafell" (226 m). A survey source is needed before printing a figure.
5. The name of the man who died: one source only.
6. US helicopters: confirmed as helicopters, US origin from the memoir only.
