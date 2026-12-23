# Issue 005 · Verification V2 · Laki and Hekla (p4), Surtsey (p5)

Second round. This checks the plan (`plan.md`, pages 4–5) and the first-round ledger (`fire-laki-surtsey-hekla.md`) against sources read in full.

## Method and limits

- **Requests:** 27 curl requests (log: `/tmp/claude-0/s/504754327388/scratchpad/issue005/v2/requests.log`) and 9 web searches. One request at a time. No host answered 429.
- **Tags:** as in the research brief.
  - [primary] · [institutional] · [scholarly] · [press] · [Wikipedia-only] · [enthusiast/unverified]
  - "via search" means seen only in a search snippet.
- **Downloads:** all in `/tmp/claude-0/s/504754327388/scratchpad/issue005/v2/`, each source in its own folder.
- **surtsey.is:**
  - `https://www.surtsey.is/pp_ens/biola_1.htm` redirects to the bare host `surtsey.is`, which the proxy refuses. I did not retry that file.
  - The allowed host `www.surtsey.is` answers its own WordPress REST API (`/wp-json/wp/v2/pages`). I read the institutional pages there, in Icelandic, and fetched the *Surtsey Research* PDFs from `www.surtsey.is/wp-content/uploads/`. The page texts are the Society's own; only the route differs.
- **Copyright:**
  - Free to quote: NHESS 2024 and Kleemann 2023 are CC BY 4.0. Larson 1917, Henderson 1818, the English Eggert & Bjarni of 1805 and *Safn til sögu Íslands* IV are public domain.
  - Quoted briefly: the *Surtsey Research* papers (Society publications, no licence statement seen).
- **Icelandic quotations:** each has [our translation] beside it.

---

## Item 1 · Laki numbers

**Main source:** C. E. Wieners & G. Hálfdanarson, "'More poison than words can describe': what did people die of after the 1783 Laki eruption in Iceland?", *Natural Hazards and Earth System Sciences* 24, 2971–2994 (2024), CC BY 4.0. https://nhess.copernicus.org/articles/24/2971/2024/nhess-24-2971-2024.pdf [scholarly]. Read in full.

**Second source:** Katrin Kleemann, *A Mist Connection: An Environmental History of the Laki Eruption of 1783 and Its Legacy* (De Gruyter 2023), CC BY 4.0, archive.org item `oapen-20.500.12657-63753` (text via /stream/) [scholarly]. Page numbers are the book's own.

### 1a. Population, start of 1783 and of 1786
- **Claim (plan p4):** 49,609 and 40,381, "to be checked".
- **Source (NHESS, Introduction):** "The Icelandic population dropped from 49 609 at the beginning of 1783 to 40 381 at the beginning of 1786 (Jónsson and Magnússon, 1997) due to excess mortality and a reduction in childbirth."
- **NHESS Table 1** (population at 1 January; deaths, with % of population):

  | Year | Population | Deaths |
  |---|---|---|
  | 1782 | 49 611 | 1231 (2.5) |
  | 1783 | 49 609 | 1227 (2.5) |
  | 1784 | 49 753 | 5429 (10.9) |
  | 1785 | 45 428 | 5649 (12.4) |
  | 1786 | 40 381 | 2128 (5.3) |
  | 1787 | 39 190 | 920 |

  Births: 1371 (1783), 1104 (1784), 602 (1785).
- **Different series (Kleemann p. 80):** "Guðmundur Pétursson and his colleagues estimate that Iceland had a population of 48,884 before the eruption … In 1786, Iceland had a population of 38,363."
- **Verdict: CONFIRMED** (49,609 → 40,381). For the chart, cite Jónsson & Magnússon 1997 via NHESS 2024. Do not mix in Kleemann's other series.

### 1b. Deaths and excess deaths
- **Claim (plan p4):** "about one Icelander in five dead between 1783 and 1786, about one in six of them deaths the famine caused".
- **Source (NHESS §4.1):** "no excess mortality can be discerned for the eruption year, 1783. In the 2 peak years, about 11 000 persons died in Iceland, amounting to an excess mortality of around 8000 persons, given that the average annual mortality in 18th-century Iceland was just over 1500 … The excess mortality during these 2 years was therefore one-sixth of the pre-crisis population. Mortality remained elevated in 1786, but this was mainly caused by a smallpox epidemic largely unrelated to the eruption."
- **Abstract:** "The 1783 Laki eruption in Iceland was followed by an almost 20 % population loss".
- **Kleemann p. 80:** "by which time 20 to 25 percent of the population had perished; around 10,000 people lost their lives". Footnote 344: "19 to 22 percent … Other estimates put the figure at around 22 percent, such as THORDARSON, SELF 1993: 261."
- **Kleemann p. 284:** "around 10,000 Icelanders, one-fifth of the population, perished".
- **Schmidt et al. 2011, *PNAS*** (PMC3179041) [scholarly]: "In Iceland itself, around 21% of the human population and 75% of livestock perished".
- **Verdict: CORRECTED wording.** The plan's "one in six of them" is garbled. The right wording:
  > In 1784 and 1785 about 11,000 Icelanders died, some 8,000 more than in ordinary years: one in six of the people alive before the eruption. Between the start of 1783 and the start of 1786 the population fell from 49,609 to 40,381, almost one in five, because of these deaths and because fewer children were born.

  NHESS states that 1783 itself shows no excess deaths.

### 1c. Livestock: shares and contemporary counts
- **Claim (ledger, from Wikipedia):** "About 80% of sheep … 50% of cattle … and 50% of horses died".
- **Source (Kleemann p. 80):** "Between 1783 and 1785, about 76 percent of Iceland's horses, 79 percent of the sheep, and half of the cattle perished." Cited to Pétursson, Pálsson & Georgsson 1984: 97 and Vasey 1991: 333. Repeated on p. 284.
- **Contemporary count** (Henderson, *Iceland*, 1818, vol. 1, pp. 275–276, public domain; local copy from the first round) [primary-derived, citing Stephensen]: "not fewer than 9,336 human beings, 28,000 horses, 11,461 head of cattle, and 190,488 sheep perished on the island!"
- **NHESS:** gives no national percentages. It compares the livestock censuses of 1703 and 1785 in cow-equivalents.
- **Verdict: CORRECTED.** Print "about four in five sheep, three in four horses and half the cattle died in 1783–85" [scholarly, Kleemann citing Pétursson et al. 1984]. Wikipedia's "50% of horses" is wrong. Henderson's counts may be printed as the contemporary tally.

### 1d. Fissure, craters, lava volume and area
- **Claims (plan and ledger):** a 27 km fissure; "about 140" craters (Wikipedia: "25 km … at least 130 vents"); "about 600 km²".
- **Source (Kleemann p. 2):** "a 27-kilometer-long fissure, which would eventually consist of 140 craters and cones".
- **Kleemann p. 66:**
  - "ten eruptive episodes, and with each one, a new fissure segment opened … These fissure segments are en echelon … and consist of 140 craters, vents, and cones."
  - "The fissure, which may extend further underneath the glacier, measures 27 kilometers over its entire subaerial length."
  - "its highest craters reach 100 to 120 meters above the surrounding landscape".
- **Kleemann p. 71:** "By February 1784, the lava measured 14.7 cubic kilometers and covered an area of 599 square kilometers".
- **Kleemann p. 253:** "The Laki fissure consists of around 140 craters, not 20, as PÁLSSON claims".
- **Thordarson et al. 1996**, *Bull. Volcanol.* 58: 205–225 (NASA NTRS 19980018650) [scholarly]: "lasted for 8 months, from 8 June 1783 to 7 February 1784, and produced one of the largest recorded basaltic lava flows, 14.7±1 km3 … 0.4 km3 (dense rock equivalent) of tephra, giving the total volume of 15.1 km3".
- **Verdict: CONFIRMED** [scholarly, Kleemann, citing Thordarson & Self 1993/2003]:
  - 27 km fissure (above ground)
  - about 140 craters
  - ten fissure segments
  - 14.7 km³ of lava over about 600 km² (599 km²)

  Thordarson & Self 1993 and 2003 themselves were not reached.

### 1e. Dates
- **Source (NHESS §2.2):** "The eruption lasted from 8 June 1783 to 7 February 1784, although volcanic activity was greatest in the first months (Thordarson and Self, 1993)." Thordarson et al. 1996 says the same.
- **Fissure segments VI–X**, from Kleemann p. 70 n. 246 (citing Thordarson & Self 2003: 3):
  - VI: 29 July – 9 August
  - VII: 31 August – 4 September
  - VIII: 7–14 September
  - IX: 24–29 September
  - X: 25–30 October
- **Verdict: CONFIRMED.**

### 1f. How NHESS describes the causes of death
- **Abstract:** the population loss was "traditionally attributed to famine (caused by fluorine poisoning of livestock) and contagious diseases" and "regional and temporal patterns in Icelandic excess mortality can be satisfactorily explained by hunger and disease … the evidence for significant direct contributions from pollution to human mortality is weak."
- **Conclusion:** "While it is quite possible that some individuals died of air pollution or fluorine poisoning, there is no compelling evidence that either made a significant direct contribution to the large death toll in Iceland and to elevated mortality in northwestern Europe."
- **Other details in the paper:**
  - "Animals, especially sheep, started to die within 2 weeks of the onset of the eruption in nearby parishes (Steingrímsson, 1788)".
  - "≈ 8 Mt of fluorine was released".
  - "About 500 out of 1964 inhabitants fled Vestur-Skaftafellsýsla, most going to the west".
  - 42 farmsteads and cottages (≈ 0.8 % of all farms) were given up because of lava, floods, tephra and sand.
  - The smallpox of 1785–87 came with a Danish ship.
  - Danish relief amounted to "about 2 weeks of additional provisions for the whole of Iceland in 1784".
- **Verdict:** print that people died of **hunger and disease after the livestock died**. Do not say the gas killed people in Iceland.

### 1g. Europe (ledger's open question)
- **Schmidt et al. 2011 (PNAS):** a modern Laki-type eruption would cause "approximately 142,000 additional cardiopulmonary fatalities (with a 95% confidence interval of 52,000–228,000)" in Europe.
- **Verdict: CONFIRMED.** This is a model for today, not a 1783 death toll.

---

## Item 2 · The lava's advance by date (for the drawn map)

### Sources
1. **Thordarson et al. 1996, Fig. 1.** The caption says the dated flow fronts are "reconstructed according to descriptions given by Reverend Jón Steingrímsson (1783, 1788)" [scholarly; figure © Springer: redraw, do not copy].
   - Reference crops: `/tmp/claude-0/s/504754327388/scratchpad/issue005/v2/thordarson1996/fig1.png` (1297×1384) and `fig1_full.png` (1037×1134).
   - What it shows:
     - the fissure segments running NE–SW, with Vatnajökull at the NE end
     - **western (Skaftá) branch:** an 18 June front upstream; 12 June at the mouth of the gorge; 14 June spreading onto the lowland; 21 and 22 June fronts further SE; 12 July fronts on the eastern lobe (towards Kirkjubæjarklaustur) and the SW lobe
     - **eastern (Hverfisfljót) branch:** 3, 7 and 9 August
     - a 5 km scale bar
   - There is **no 20 July label** and Kirkjubæjarklaustur is not named.
2. **Jón Steingrímsson, "Fullkomið skrif um Síðueld"** (1788), in *Safn til sögu Íslands* IV (public domain; archive.org text read in round 1) [primary].
3. **The joint report of 1783**, "Einföld og sönn frásaga um Jarðeldshlaupið í Skaftafellssýslu", *Safn* IV, *Skýrslur um Skaptárgosin* no. 2, pp. ~58–65 [primary].
4. **Henderson 1818** [primary-derived].
5. **Kleemann 2023**, pp. 66–70 [scholarly].

### Flow fronts by date

**12 June: the lava leaves the Skaftá gorge.**
- Jón [primary]: "Þann 12. var heiðríkt veður með sunnanvindi, kom nú eldflóðið fram úr Skaptárgljúfri með ógna framrás, brestum, undirgangi og skruðningum" ("On the 12th the weather was clear with a south wind; now the fire-flood came out of the Skaftá gorge with a terrible rush, cracks, rumbling and crashing") [our translation].
- It "first followed the river's main channel" ("Hjelt nú eldsflóð þetta fyrst fram eptir aðalfarveg árinnar") [our translation], then spread into the old lava fields on both sides.
- The joint report says the same: "12ta Junii kom eldflóðið fyrst fram úr Skaptárgljúfri".
- **CONFIRMED.**

**13–14 July and the following week ("mid-July"): down over Stapafoss towards Systrastapi.**
- Jón §11 [primary]: "Þann 13. júli færðist eldurinn að vestan eptir Skaptárfarvegi í þrengslin fyrir ofan svo kallaðan Stapafoss … Þann 14. fór eldurinn ofan fyrir greindan Stapafoss, hjelt svo farveginn fram þá viku allt í Töluhvamm, sem er lítinn spöl fyrir ofan Systrastapa, sem er hjer um 4. part úr mílu fyrir ofan Kirkjubæjarklaustur."
- [Our translation]: "On 13 July the fire moved from the west along the Skaftá channel into the narrows above the so-called Stapafoss … On the 14th the fire went down over that Stapafoss, and that week kept on down the channel all the way to Töluhvammur, which is a short way above Systrastapi, which is about a quarter of a mile above Kirkjubæjarklaustur."
- The lava piled so high in the channel that the sun could not be seen over it at noon from Hunkubakkar. The farm buildings at Dalbær were burnt.
- A Danish mile is about 7.5 km, so a quarter is about 1.9 km.
- The joint report adds that on 13 July the lava dammed the Fjarðará and burnt Holt.

**20 July: the lava stops.**
- Jón §12 [primary]: "Eptir embættið, þá farið var að skoða, hvað eldinum hefði áfram miðað, þá var það ei um þverfótar, frá því hann var kominn fyrir það, heldur hafði … hlaðist saman og hrúgast hvað ofan á annað, þar í afhallandi farveg hjer um 70 faðma á breidd, en 20 faðma á dýpt".
- [Our translation]: "After the service, when we went to see how far the fire had advanced, it had not moved a foot's breadth since before it began, but had piled up layer on layer in the sloping channel, about 70 fathoms wide and 20 fathoms deep".
- Jón then says the rivers Holtsá and Fjaðará ran over the new dams and quenched the fire.
- He refuses the credit: "Nei, ekki oss, heldur þínu nafni drottinn gefum vjer dýrðina" ("No, not to us, but to thy name, Lord, we give the glory") [our translation].
- Henderson 1818: "the eastern arm of the lava was arrested on the 20th of July, near the high rock Systrastapi, about a mile to the west of Kyrkiubœ Abbey."
- Sigurður Ólafsson's summary (*Safn* IV p. 71) [primary]: "Skaptá … stöðvaðist við Systrastapa" ("[the fire in the] Skaftá … stopped at Systrastapi") [our translation].
- Kleemann p. 69: "The lava surges in the Skaftá riverbed ended with the fire sermon." Footnote 232: Jón also called the day the fourth Sunday after Trinity, but "The date 20 July is believed to be the correct date".
- **CONFIRMED:** stopped on 20 July, near Systrastapi, about 2 km above (west of) the church at Kirkjubæjarklaustur.

**31 July – 9 August: the eastern branch (Hverfisfljót).**
- Jón [primary]:
  - "31. færðist mokkurinn og gufan fram eptir Hverfisfljótsgljúfrinu" ("On the 31st the haze and steam moved down the Hverfisfljót gorge") [our translation].
  - On 4 August the river was so low that "mann gat vaðið hann … og veiddum því þar 26 seli" ("one could wade it … and so we caught 26 seals there") [our translation].
  - "Þann 7. kom fyrst sýnilegur eldstraumur fram úr Hverfisfljótsgljúfrinu. Þann 8. og 9. hjelt honum fram eptir farvegnum, sem hjer Síðumegin lá til suðurs útsuðurs langt á sand fram fyrir svo kallaðan Orustuhól … En að austanverðu fór hann lítið fram fyrir Dalshöfða." ("On the 7th a visible stream of fire first came out of the Hverfisfljót gorge. On the 8th and 9th it kept on down the channel, which on this, the Síða side, ran south-south-west far out onto the sand beyond the so-called Orustuhóll … but on the east side it went only a little beyond Dalshöfði.") [our translation]
- Kleemann p. 70 gives 6 August for the first surge down the Hverfisfljót, then 1 and 10 September, late September, and 25 October ("the tenth and largest surge"). Thordarson Fig. 1 labels 3, 7 and 9 August.
- **CONFIRMED:** early August, with first visible lava on 7 August per Jón. The surge dates differ by a day or two between sources: label the map "7–9 August".

### Eldmessutangi
- **Status:** [Wikipedia-only] in the ledger.
- **Search** (klaustur.is, guidetoiceland.is) [press/enthusiast via search]: the 1783 lava stopped "where the spot is now called Eldmessutangi", at Systrastapi just west of Kirkjubæjarklaustur. One guide notes it "is not marked correctly on Google Maps".
- **Coordinates: NOT FOUND.** No gazetteer or Land Survey source was reached.
- **For the drawing:** put the 20 July front in the Skaftá channel just upstream (W/NW) of Systrastapi, about 2 km W of the church at Kirkjubæjarklaustur. The map-maker should place Systrastapi and Kirkjubæjarklaustur from an open topographic map (National Land Survey of Iceland, CC BY 4.0, per Kleemann's credits).

### Fissure for the map
- **Kleemann p. 66:** "The eruption began in the Úlfarsdalur valley, near the Hnúta Mountain, and continued in a northeast direction in an almost straight line toward the pre-existing Mount Laki. The mountain divides the fissure into two nearly equal parts. Eventually, the fissure continued past Mount Laki, reaching all the way to the tip of Vatnajökull." Altitude about 600 m.

---

## Item 3 · The haze over Europe: first sightings, June 1783

**Source:** Kleemann 2023, Figure 28 (p. 116), "The beginning of the haze in Europe in June 1783. The numbers represent the date of the first mention of the dry fog in different cities around Europe in June."
- The dates are listed with their sources in the List of Illustrations, pp. 310–311 [scholarly, CC BY 4.0 text].
- **The map itself is NOT under the CC licence:** "Map created by Jack WALSH. Used with permission", and the book says CC terms do not cover third-party content. Redraw it from the dates below; do not copy it.
- The idea for the map comes from Grattan et al. 2005: 647.

**Dates, exactly as listed (pp. 310–311):**

| Date (June 1783) | Places |
|---|---|
| 14 | Dijon |
| 15 | Edinburgh (Prestonpans) |
| 16 | Mannheim; Würzburg; Bündten; Rome; Prague |
| 17 | Scotland; Middelburg; Oberrhein/Obernai; Erfurt; Munich; Saxony (Ore Mountains); Sagan; Le Vivier (Pyrénées-Orientales) |
| 18 | Göttingen; Frankfurt am Main; Mark Brandenburg; Regensburg; Saint Gotthard; Andechs; Tegernsee; Bern |
| 19 | Berlin; Franeker; Peißenberg; Gdańsk |
| 20 | Perthshire; Lyon; Ofen (Buda) |
| 21 | Metz; Arras; Suffolk |
| 22 | Oslo; Spydeberg; Leicestershire; Lausanne |
| 23 | Buda; **Selborne** (Gilbert White's journal) |
| 24 | Grampians (Gordon Castle) |
| 25 | London; Weston Longville, Norfolk; Moscow ("unclear whether 25 June is O.S. or N.S."); North Sea |
| 26 | Lisbon (Stothers 1996). Note: "DEMARÉE, OGILVIE 2001: 231–232, state the dry fog reached Lisbon on 22 June 1783." |
| 27 | **Padua** (Societas Meteorologica Palatina 1783: 555) |

The list itself has two inconsistencies:
- Ofen is given as 20 June and Buda as 23 June, though they are the same city.
- It says "The dry fog might have reached St. Petersburg as early as June 15".

**Kleemann pp. 115–116, the text:**
- "On 10 June 1783, the dry fog reached the Faroe Islands … only two days after the volcanic activity at the Laki fissure commenced", and western Norway and northern Scotland about the same time.
- "Around 14 June 1783, faint manifestations of the dry fog appeared above the European continent … by the end of the month, a continent-wide veil".
- "On 30 June, the dry fog reached Aleppo … one day later, it was visible above Baghdad and the Altai Mountains".
- Footnote 143: possible earlier sightings on 24 May (Copenhagen) and 6–7 June (La Rochelle), from Kiessling 1888: "either a transcription mistake or occurrences of a 'normal' fog", or haze from Grímsvötn activity in May.

**Gilbert White's Selborne, 23 June:**
- Kleemann p. 120, quoting White's journal: on 23 June White noted "the first appearance of the dry fog in his area". **CONFIRMED.**
- The ledger has White's printed letter LXV [primary, PD].

**Verdicts:**
- Dijon 14 June: **CONFIRMED**.
- Selborne 23 June: **CONFIRMED**.
- **Paris:** not in Kleemann's list. The ledger's "Paris, Salon, Turin and Padua: 18 June (de Lamanon 1783)" is echoed by the Royal Society's Krakatoa report (Symons 1888, quoted by Kleemann p. 270): "about the same day (18 June) at places distant from each other, such as Paris, Avignon, Turin, and Padua".
- **Padua CONFLICTS:** 18 June (de Lamanon, via Symons 1888) against 27 June (Kleemann's dated observer record).
- **Recommendation:** draw the map from Kleemann's list and leave Paris and Padua off, or give Padua as 27 June with the source.

---

## Item 4 · Surtsey

### 4a. First sighting
- **Claim (ledger, from Wikipedia):** "At 07:15 UTC on 14 November 1963, the cook of *Ísleifur II* … spotted a rising column of dark smoke".
- **Þórarinsson 1965**, "The Surtsey eruption: course of events and the development of the new island", *Surtsey Research Progress Report* I: 51–55, `www.surtsey.is/wp-content/uploads/2019/08/1965_I_5_01.pdf` [scholarly; in copyright, brief quote]:
  - "The Surtsey eruption started visibly at 07h15m Icelandic mean time Nov. 14, 1963. This was witnessed by the crew of the fishing vessel Isleifur II of the Vestmann Islands."
  - Position 63°18'N 20°36.5'W.
- **Vésteinsson 2009**, *Surtsey Research* 12: 49–53 [scholarly]: "at approx. 07:15, fishermen from the Heimaey island saw black smoke".
- **surtsey.is, Surtseyjareldar page** [institutional]: "Fyrst varð vart við gosið snemma morguns 14. nóvember 1963, á stað 18 km suðvestur af Heimaey" ("The eruption was first noticed early in the morning of 14 November 1963, 18 km south-west of Heimaey") [our translation].
- **Time zone:** Almanak Háskóla Íslands, "Klukkan á Íslandi", http://almanak.hi.is/klukkan.html [institutional]:
  - Icelandic standard time from 1908 was "einni stund á eftir miðtíma Greenwich" ("one hour behind Greenwich mean time") [our translation].
  - 1963 summer time ran 7 April – 27 October.
  - GMT all year only from 7 April 1968.
  - So 14 November 1963 was on winter time, GMT−1.
- **The cook's and captain's names:** NOT FOUND.
  - Morgunblaðið (timarit.is) answered with a Cloudflare bot check (403, "Öryggisathugun"), so I could not read the issue of 15 November 1963. Not retried.
  - Searches gave no reliable names. Do not print names.
- **Verdict: CORRECTED.**
  - It was 07:15 *Icelandic time*, which is 08:15 GMT. Wikipedia's "07:15 UTC" is wrong.
  - Seen by "the crew" of the fishing boat *Ísleifur II*. "The cook" is unconfirmed.
  - Suggested wording: "at a quarter past seven in the morning, the crew of the fishing boat *Ísleifur II*…"

### 4b. Birth of the island and the French landing
- **The island appeared overnight:**
  - Þórarinsson 1965: "The following night the island was born. In the morning of Nov. 15 it had reached a height of 10 m".
  - surtsey.is: "eyja myndaðist þegar 15. nóvember" ("an island had formed already on 15 November") [our translation].
- **Claim (plan):** French journalists landed on 6 December, "as a joke, not a claim".
- **Esperante & Óskarsson 2022**, "Human (boot) tracks preserved in volcanic deposits of Surtsey", *Surtsey Research* 15: 99–120 [scholarly]:
  - Text: "The first landing on Surtsey took place on December 6th, 1963, made by three French visitors but lasted ashore only a quarter of an hour".
  - Its Table 1: "Three French journalists sponsored by weekly Paris Match landed on the beach and placed a flag on the island. Residence about 45 min."
  - 13 Dec 1963: Westman Islanders landed and put up a sign "Vesturey".
  - 16 Dec: Þórarinsson and Þorbjörn Sigurgeirsson landed from the *Óðinn*.
- **Verdict: date CONFIRMED (6 December 1963, three French journalists, *Paris Match*).**
  - The paper contradicts itself on the stay (15 minutes in the text, 45 minutes in its table). Print "a short stay".
  - The "joke claim of sovereignty" is NOT in the source read. It says only that they placed a flag. Print "planted a flag" and leave the joke out unless another source is found.

### 4c. Protection and landing rules
- **surtsey.is, "Friðun Surtseyjar"** [institutional]:
  - "Vegna þeirra vísindarannsókna er fara fram í Surtsey var eyjan upphaflega friðlýst árið 1965." ("Because of the scientific research on Surtsey, the island was first protected in 1965.") [our translation]
  - Renewed 1974 ("Þessi friðlýsing var endurnýjuð árið 1974") and again at the end of January 2006.
  - The 2006 reserve covers the island and the submarine craters Jólnir, Syrtlingur and Surtla, about 65.6 km².
- **Rules:**
  - "Óheimilt er að fara í land í Surtsey eða kafa við eyna nema til rannsókna og verkefna þeim tengdum og þá með skriflegu leyfi Umhverfisstofnunar." ("No one may go ashore on Surtsey or dive near it except for research and related work, and then only with written permission from the Environment Agency.") [our translation]
  - "Óheimilt er að flytja í eyna lifandi dýr, plöntur, fræ eða plöntuhluta og aðrar lífverur." ("It is forbidden to bring to the island live animals, plants, seeds or plant parts or other living things.") [our translation]
  - "Brot gegn friðlýsingu þessari varðar sektum eða fangelsi allt að tveimur árum." ("Breaking this protection is punishable by fines or prison for up to two years.") [our translation]
- **Verdict: CONFIRMED.** It was protected in 1965, while the eruption still ran (it ended in June 1967). The plan's "checks for seeds on boots" is not described in any source read: only the ban on bringing seeds. Word it as the rule, not as a described procedure.

### 4d. Area and height by year
| Date | Area | Height | Source |
|---|---|---|---|
| 15 Nov 1963 | 0 (8 ha on 16 Nov) | 10 m | Þórarinsson 1965; Þórarinsson 1966 Table I |
| 1 / 7 Dec 1963 | 37 ha / 60 ha | | Þórarinsson 1966 Table I |
| 17 Dec 1963 | | 106 m | Esperante 2022 Table 1 |
| end Jan 1964 | 90 ha (31 Jan) | 174 m | surtsey.is: "í lok janúar 1964 var hæð hennar orðin 174 m, eða rúmlega 300 m frá sjávarbotni" ("by the end of January 1964 its height was 174 m, more than 300 m from the sea floor") [our translation]; Table I |
| 11 Apr 1964 | 133 ha | 173 m | Esperante 2022 Table 1; Table I |
| 25 Aug 1964 | 182 ha | | Table I |
| 15 Dec 1964 | 213 ha | | Table I |
| 23 Feb 1965 | 234 ha | | Table I; Þórarinsson 1965 (2.3 km²) |
| 17 May 1965 (lava stops) | 2.45 km² | crater rim 118 m, dome 100 m | Þórarinsson 1966 ("Lava was for the last time seen flowing in Surtsey May 17"); surtsey.is gives 2.4 km² |
| 24 Aug 1965 | 245 ha | 169 m | Table I; Esperante 2022 |
| June 1967 (end of eruption) | 2.65–2.7 km² | 173–175 m | Esperante 2022 "Area 2.65 km2 and highest point at 175 m"; Óskarsson 2020 "173 m a.s.l."; surtsey.is 2.7 km² |
| 18 Jul 1967 | 2,659,034 m² | | Óskarsson et al. 2020, Table 2 |
| 16 Jul 1974 | 2,117,962 m² | | Óskarsson 2020 |
| 1975 | 2.0 km² | | surtsey.is (Rof) |
| 2002 | 1.4 km² | | surtsey.is: "Árið 2002 mældist flatarmál Surtseyjar 1,4 km² sem er aðeins 52% af mestu stærð árið 1967" ("In 2002 Surtsey's area was measured at 1.4 km², only 52% of its greatest size in 1967") [our translation] |
| 2018 | 1.3 km² | | Magnússon et al. 2020: "area of 2.7 km2 in 1967 to 1.3 km2 in 2018" |
| **19–21 Jul 2019 (latest survey found)** | **1,251,310 m² (≈1.25 km²)** | NOT FOUND | Óskarsson et al. 2020, *Surtsey Research* 14: 63–77, Table 2 |

- The Surtungur crest fell "from about 169 m a.s.l. in 1965 … to approximately 150 m a.s.l. in 1968" (Óskarsson 2020). No current height was found.
- **Forecasts:**
  - Óskarsson 2020, abstract: "The 2019 area of 1.2 km2 … fits well with the projected erosion curve of Jakobsson et al. (2000) with the island becoming a tuff crag after approximately 100 years."
  - surtsey.is: "Reiknilíkön benda til þess að móbergskjarni eyjarinnar muni standa einn eftir um 160 ár" ("Models suggest that the island's tuff core will stand alone in about 160 years") [our translation], and "Surtsey mun sennilega líkjast Bjarnarey þegar tímar líða" ("Surtsey will probably come to resemble Bjarnarey in time") [our translation].
- **Verdict on "from about 2.7 km² to about 1.3 km²": CONFIRMED.** The latest survey is 1.25 km² in 2019. The forecast range is roughly 100 to 160 years for a bare tuff crag.

### 4e. Syrtlingur and Jólnir
- **Syrtlingur:**
  - surtsey.is: surfaced 28 May 1965, 0.6 km ENE; "gaus sprengigosum fram í byrjun október 1965" ("erupted explosively until early October 1965") [our translation].
  - "Syrtlingur mældist mest rúmlega 70 m á hæð og um 0,15 km² að flatarmáli" ("at most a little over 70 m high and about 0.15 km² in area") [our translation].
  - Gone by 24 October 1965.
  - Þórarinsson 1966 (*Progress Report* II: 117–123) [scholarly]: vapour seen 22 May (possibly 11 May); "May 28 the submarine cone … protruded the sea level for the first time"; last seen active 17 Oct; "completely disappeared Oct. 24".
- **Jólnir:**
  - surtsey.is: "Önnur lítil eyja, Jólnir, myndaðist við neðansjávargos 0,9 km suðvestur af Surtsey, á jólum 1965" ("Another small island, Jólnir, formed in a submarine eruption 0.9 km south-west of Surtsey at Christmas 1965") [our translation].
  - About 70 m high, up to 0.3 km²; last seen erupting 10 August 1966; gone by the end of October 1966.
  - Esperante 2022 Table 1: eruption began 26 Dec 1965; "Jólnir Island washed away by Oct. 31" 1966.
- **Today:**
  - surtsey.is: "Syrtlingur hvarf í október 1965 en þar er nú minnst 34 m dýpi, Jólnir hvarf í október 1966 og þar er nú 39 m dýpi" ("Syrtlingur vanished in October 1965 and the shallowest depth there is now 34 m; Jólnir vanished in October 1966 and the depth there is now 39 m") [our translation].
  - Surtla (28 Dec 1963 – 6 Jan 1964) never reached the surface.
- **Verdict: CONFIRMED.**

### 4f. Arrivals of life
- **Claim (plan's timeline):** insects 1964; sea rocket 1965; mosses 1967; fulmar and black guillemot 1970; seals 1983; gulls 1984; earthworm 1993; willow 1998; puffins 2004; raven 2008; 75 plant species by 2019.

| Plan | Source | Verdict |
|---|---|---|
| insects 1964 | surtsey.is (Skordýr): "Fyrsta skordýrið fannst í Surtsey í maí 1964" ("The first insect was found on Surtsey in May 1964") [our translation] | CONFIRMED |
| sea rocket 1965 | surtsey.is (Háplöntur): first vascular plant, fjörukál (sea rocket), 1965; it flowered in 1967 | CONFIRMED |
| mosses 1967 | surtsey.is (Lágplöntur): first mosses 1967 (*Funaria hygrometrica*, *Bryum argenteum*) at steam vents | CONFIRMED |
| fulmar and black guillemot 1970 | surtsey.is (Fuglar): 1970, "tvö hreiður teistu og eitt fýlshreiður" ("two black guillemot nests and one fulmar nest") [our translation] | CONFIRMED |
| seals 1983 | surtsey.is (Selir): seals did not pup regularly "fyrr en um 1983" ("until about 1983") [our translation]; Magnússon 2020 "as early as 1983" (grey seals) | CONFIRMED, "about 1983" |
| gulls 1984 | surtsey.is: "Árið 1974 bættist svartbakur við, rita árið 1975 og silfurmáfur árið 1981" ("In 1974 the great black-backed gull was added, the kittiwake in 1975 and the herring gull in 1981") [our translation]; "Árið 1986 fannst sílamáfur í fyrsta sinn verpandi í Surtsey og var þá tekin að myndast lítil máfabyggð" ("In 1986 the lesser black-backed gull was first found nesting on Surtsey, and a small gull colony had begun to form") [our translation]; another surtsey.is page says "sílamáfur um 1985" and that the beginnings of the colony were there in summer 1984 | **CORRECTED:** the first gull nested in 1974; the gull colony (the "gardeners") began 1984–86 |
| earthworm 1993 | surtsey.is: 1993, *Lumbricus castaneus*, juveniles in the gull colony | CONFIRMED |
| **willow 1998** | surtsey.is (Háplöntur): "Grasvíðir fannst í Surtsey árið 1995 og var hann fyrstur víðitegunda til að nema þar land." ("Dwarf willow was found on Surtsey in 1995 and was the first willow species to settle there.") [our translation]. Tea-leaved and woolly willow came later | **CORRECTED: 1995, dwarf willow** (*Salix herbacea*). Wikipedia's "1998 tea-leaved willow" is wrong as the first willow |
| puffins 2004 | surtsey.is: "… þúfutittlingur 2002 og lundi 2004" ("… meadow pipit 2002 and puffin 2004") [our translation]; puffins tried to dig burrows in 2001 and 2003 | CONFIRMED |
| raven 2008 | Auhage 2025, *Surtsey Research* 16: 73–83: "Since 2008, one raven pair (Corvus corax) has been breeding regularly in crater Surtungur". surtsey.is: "hafa hrafnar oft byggt sér laup án þess nokkrum sinnum að verpa, fyrst árið 1986" ("ravens have often built nests without ever laying, first in 1986") [our translation] | CONFIRMED as "ravens breeding regularly since 2008 (empty nests from 1986)". Auhage's table may shade breeding from 2006: my reading, uncertain |
| 75 plant species by 2019 | Magnússon et al. 2020, *Surtsey Research* 14: 115–130: "In 2019, the 75th species of vascular plants was detected on the island, 62 species were present and about 40 species had established viable populations." | CONFIRMED. This is the latest count found; nothing after 2019 was checked |

- Other birds, from the same surtsey.is sentence: "rita og kría 1975 … hvítmáfur 1993, snjótittlingur 1996, grágæs og maríuerla 2001" (kittiwake and arctic tern 1975; glaucous gull 1993; snow bunting 1996; greylag goose and white wagtail 2001) [our translation].
- **Gulls as gardeners:**
  - surtsey.is: "Þegar svo sílamáfur nam land og valdi þann kostinn að verpa í þéttri byggð varð stökkbreyting í gróðurfari og næringarauðgun jarðvegs" ("When the lesser black-backed gull settled and chose to nest in a dense colony, the plant cover and soil enrichment changed by leaps") [our translation].
  - Magnússon 2020: the grassland in the gull colony covered 13 ha in 2018.
  - **CONFIRMED.**

### 4g. The tomato
- **Claim:** 1969, Ágúst Bjarnason, told in 2014.
- **Found:** only in search snippets (Eyjafréttir, Iceland Review, Mental Floss) [press/enthusiast via search]: a tomato plant about 15 cm tall, growing from human excrement in summer 1969, pulled up; told about 45 years later.
- **Verdict: NOT VERIFIED** from a primary or institutional source. Print as "a botanist later told…", or cut it.

### 4h. Morgunblaðið, 15 November 1963
- **NOT FOUND:** timarit.is blocked (bot check).
- Candidate pages from search, not opened: timarit.is/page/4262864, 4262987, 4262988, 4263017, 4263018, 4269870.
- The publisher could open them in a browser.

---

## Item 5 · Surtsey outlines for the drawn strip

No public-domain or CC-licensed outline map was found. All the outlines below are in Surtsey Research Society publications with no licence statement, so **redraw in our own style**. Island shapes are survey facts; do not trace the published line art.

- **Þórarinsson 1966**, "The Surtsey eruption: course of events and the development of Surtsey and other new islands", *Surtsey Research Progress Report* II: 117–123, https://www.surtsey.is/wp-content/uploads/2019/08/1966_II_4_01.pdf (downloaded).
  - **Fig. 3:** "the outlines of Surtsey at various time[s]", "worked out by the Icelandic Survey Department". Nine labelled outlines:
    - 17 Feb 1964
    - 11 Apr 1964
    - 16 June 1964
    - 25 Aug 1964
    - 23 Oct 1964
    - 15 Dec 1964
    - 23 Feb 1965
    - 24 Apr 1965
    - 24 Aug 1965
  - The 1964 outline grows southwards as the lava advances. There is a 500 m scale bar and no north arrow on that figure.
  - Render: `/tmp/claude-0/s/504754327388/scratchpad/issue005/v2/surtsey_fig/th66_fig3-10.png` (1200×1712).
  - **Fig. 2:** contour map "SURTSEY 24. ágúst 1965", with Syrtlingur beside it (its summit labelled 45 m), a 0–300 m scale and a compass mark. This suits "1965 with Syrtlingur".
  - Render (page printed sideways): `.../surtsey_fig/th66_fig2-09.png` (880×1256).
  - **Table I:** areas in hectares, 15 Nov 1963 – 24 Aug 1965 (used in 4d).
- **Óskarsson et al. 2020, Fig. 3:** dotted outlines for 1967, 1968, 1974 and 2019, with a 250 m scale bar. Suits "1967 at its largest" and "latest". Render: `.../surtsey_fig/osk_p7-07.png` (910×1287).
- **Vésteinsson 2009:** nautical-chart outlines. Contact sheet: `.../surtsey_fig/vest_sheet.png` (2010×556).
  - Fig. 2: January 1964 chart
  - Fig. 3: 1964 Notice to Mariners
  - Fig. 5: 1966 chart with Jólnir
  - Fig. 6: October 1966
  - Fig. 7: 1967 UKHO survey
- **December 1963:** no outline found. The earliest is the January 1964 chart (Vésteinsson Fig. 2) or 17 Feb 1964 (Þórarinsson Fig. 3). Suggest the strip start at "February 1964", or draw December 1963 as a small schematic crescent from the description (about 600 m long and 60 m high on 19 Nov; 1100 m across on 30 Dec).

These renders are reference only, not for print.

---

## Item 6 · The NOAA photograph (Howell Williams, 1963)

- **One try:** `https://www.ngdc.noaa.gov/hazel/hazard-service/api/v1/images?search=Surtsey&itemsPerPage=50` answered **503 Service Unavailable**. Not retried.
- **Verdict:** no NOAA statement could be read. **Treat as NOT public domain**: Williams was a University of California, Berkeley professor, not a federal employee.
- Commons File names for the publisher: `File:Surtsey eruption 1963.jpg` and `File:Surtsey eruption 2.jpg` (credited "Image: Howell Williams. Image source: NOAA", dated 30 Nov 1963) [via search].
- Following the plan, page 5 has no eruption photograph.

---

## Item 7 · Hekla

### 7a. The King's Mirror
- **Source:** L. M. Larson (trans.), *The King's Mirror (Speculum regale – Konungs skuggsjá)*, New York 1917 (public domain; archive.org `kingsmirrorspecu00konuuoft`) [primary, PD translation].
- **Ch. XIII, "The Wonders of Iceland", pp. 126–128:** "The fire of Iceland, however, will burn neither earth nor wood, though these be cast upon it; but it feeds upon stone and hard rock and draws vigor from these as other fires do from dry wood. And never is rock or stone so hard but that this fire will melt it like wax and then burn it like fat oil. But when a tree is cast upon the fire, it will not burn but be scorched only. Now since this fire feeds on dead things only and rejects everything that other fires devour, it must surely be said that it is a dead fire; and it seems most likely that it is the fire of hell, for in hell all things are dead."
- **Also pp. 126–127:** "I have also heard that Saint Gregory has stated in his Dialogues that there are places of torment in the fires of Sicily. But men are much more inclined to believe that there must be such places of torment in those fires in Iceland."
- **Ch. XIV, pp. 130–131:** "since we hear exactly the same things about the tortures of hell as those which one can see on the island called Iceland: for there are vast and boundless fire, overpowering frost and glaciers, boiling springs, and violent ice-cold streams."
- **Verdict: CONFIRMED.** The text says "the fire of Iceland" and does **not name Hekla**. The sidebar should not put Hekla's name in its mouth.

### 7b. The first ascent, 1750
- **Eggert Ólafsson & Bjarni Pálsson**, *Travels in Iceland* (English 1805, pp. 137–139; public domain) [primary]:
  - "It was on the night of the 19th June that we ascended the mountain".
  - Snow to the knees; "at the summit of the crater it was a foot and a half".
  - "A perfect silence prevailed; and we could perceive nothing but ice, and neither fissures, streams of water, boiling springs, smoke, nor fire. It was as light as at noon-day".
  - The year is not stated in this passage.
- **Kleemann p. 242:** "In June 1750, Icelandic students Eggert ÓLAFSSON (1726–1768) and Bjarni PÁLSSON (1719–1779) … made the first recorded summit of Hekla. The volcanic peak had been known to Europeans as the gate to hell since medieval times, but ÓLAFSSON and PÁLSSON did not find any evidence of this at its peak." [scholarly]
- **Danish *Reise igiennem Island* (1772):** the archive.org metadata was read, but the text file's storage server (ia800103.us.archive.org) was refused by the proxy. Not retried.
- **Verdict: CONFIRMED.** First recorded ascent on the night of 19–20 June 1750. They found ice, snow and silence, with no fire, smoke or hot springs.

---

## Item 8 · Pictures of Laki

**No picture fetched.** Hosts were refused, as listed under Blocked below. Candidates for the publisher, all unverified:
- `File:Row of Craters on Laki Fissure in Iceland.jpg` (Commons). Anne Schöpa, 19 Aug 2015, **CC BY 3.0**, from EGU Imaggeo https://imaggeo.egu.eu/view/5212/ [via search]. Best candidate for a wide view of the crater row; the licence must be checked on the file page.
- Flickr "IMG_3536", https://www.flickr.com/photos/60070307@N02/5485011841, Lakagígar, August 2010, CC BY-SA 2.0 [via search]. Not opened.
- From the ledger: `File:Laki fissure (3).jpg`, `File:Laki fissure (2).jpg`, `File:Laki, Iceland 2012-07 D.JPG`, `File:Kirkjubaejarklaustur.jpg`.
- **Public-domain 18th-century maps of the Laki lava** (credits as given in Kleemann's List of Illustrations, pp. 317–318). They would suit page 4 if the publisher can fetch them:
  - Magnús Stephensen's map, 1784, National and University Library of Iceland, https://baekur.is/skra/JPG/2821948. The proxy refused this host.
  - Sveinn Pálsson's map, 1794, Landsbókasafn ÍB 23 fol. handrit.is answered with a bot check.
  - Sæmundur Magnússon Hólm's map, about 1785, https://islandskort.is/en/map/show/1130. Not tried.
- **Must be drawn:** the lava-by-date map (Item 2) and the haze map (Item 3).

---

## Blocked (recorded once, not retried)
- `https://www.surtsey.is/pp_ens/biola_1.htm`: redirect to `surtsey.is`, refused by the proxy (connect_rejected 403).
- `https://timarit.is/page/4262864`: Cloudflare Turnstile bot check (403).
- `https://handrit.is/manuscript/view/is/IB02-0023`: Cloudflare Turnstile bot check (403).
- `https://baekur.is/skra/JPG/2821948`: refused by the proxy.
- `https://imaggeo.egu.eu/view/5212/`: refused by the proxy.
- `https://ia800103.us.archive.org/.../vicelavmandegge00plgoog_djvu.txt`: storage server refused by the proxy.
- NOAA hazel API: 503.
- `https://almanak.hi.is/klukkan.html` over https: connection reset; plain http worked.

No fetched page contained instructions to me.

## Open questions for the editor
1. **Laki deaths:** use the corrected sentence in 1b: one in six excess deaths; the population fell by almost one in five.
2. **Livestock:** "four in five sheep, three in four horses, half the cattle", not Wikipedia's 80/50/50.
3. **The haze map:**
   - Paris has no date in Kleemann.
   - Padua is 18 June (de Lamanon/Symons) or 27 June (Kleemann). Pick one or leave it off.
4. **Surtsey:**
   - "the cook" and both names are unconfirmed. Use "the crew".
   - The time is 07:15 Icelandic time (08:15 GMT).
5. **French landing:** "planted a flag" is sourced; the joke claim is not.
6. **The tomato:** search-only. Keep it hedged or cut it.
7. **Timeline:** willow 1995 (not 1998); gulls first in 1974 and the colony from 1984–86; ravens regular from 2008.
8. **Outline strip:** no December 1963 outline exists in the sources reached. Start at February 1964, or draw a schematic.
9. **Eldmessutangi:** no coordinates were found. Place the stop "just above Systrastapi, about 2 km west of the church" from an open topographic map.
