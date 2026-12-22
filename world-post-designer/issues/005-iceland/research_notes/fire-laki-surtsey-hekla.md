# Issue 005 Iceland: fact ledger. Fire: Laki and the haze famine (1783–1786), Surtsey (1963–1967), Hekla, "gateway to hell"

Tags: [primary] the document itself · [institutional] museum, university, government, UNESCO, national archive or library · [scholarly] peer-reviewed or academic book · [press] · [Wikipedia-only] · [enthusiast/unverified] · suffix "via search" = seen only in a search snippet, page not opened · suffix "via WebFetch" = read through WebFetch (none in this file: both WebFetch attempts failed). "[our translation]" = translated by R2 from a public-domain original, which is given alongside. Where sources disagree, both are given. Researcher R2. Downloads (untrusted data) are in /tmp/claude-0/s/504754327388/scratchpad/issue005/r2/ (request log: requests.log there).

## Method and limits

Read directly (full texts, mostly OCR):
- Jón Steingrímsson, "Fullkomið skrif um Síðueld" (written 1788), in *Safn til sögu Íslands* IV (Copenhagen/Reykjavík, Hið íslenzka bókmentafélag, 1907–15), pp. 1–57, with the editor's notes and a mortality summary, plus "Einföld og sönn frásaga" (Jón and Sigurður Ólafsson, 24 Aug 1783) and an official letter of 5 Dec 1783. archive.org `safntilsgusl04cope`. OCR is good and keeps Icelandic letters.
- Jón Steingrímsson, *Æfisaga* (autobiography; Sögufélag edition, 1913–16). archive.org `AefisagaJonsProfasts`, file `AEfisaga_Jons_profasts_Bls_7-488_djvu.txt`. The OCR drops accents and turns ð to d and þ to p. Transcribe from the page images before printing Icelandic.
- Gilbert White, *The Natural History of Selborne*, Gutenberg #1408.
- Benjamin Franklin, "Meteorological Imaginations and Conjectures": the first printing, *Memoirs of the Literary and Philosophical Society of Manchester* II (1785), pp. 357–361 (archive.org `bim_eighteenth-century_memoirs-of-the-literary-_literary-and-philosophic_1785_2`, poor OCR), and Smyth's *Writings of Benjamin Franklin* IX (1906), pp. 215–218, printed from the Library of Congress manuscript (archive.org `writingsofbenjam09franuoft`, clean OCR).
- *The King's Mirror*, translated by L. M. Larson (1917), archive.org `kingsmirrorspecu00konuuoft`.
- Ólafsson & Pálsson, *Travels in Iceland* (English, London 1805), archive.org `travelsiniceland00egge`.
- Uno von Troil, *Letters on Iceland* (English, 1780), archive.org `b28755133` (Wellcome copy).
- Ebenezer Henderson, *Iceland; or the Journal of a Residence* (1818), vol. 1, archive.org `b29338979_0001`.
- Migne, *Patrologia Latina* 185, parts 1 and 2 (archive.org `bim_early-english-books-1641-1700_1855_185`, `p2patrologiaecur185mign`), searched for Herbert of Clairvaux's Iceland passage. **Not found** (see C2).
- Thordarson, Self, Óskarsson & Hulsebosch, "Sulfur, chlorine, and fluorine degassing … Laki", *Bull. Volcanol.* 58 (1996) 205–225, the full PDF on NASA NTRS (https://ntrs.nasa.gov/citations/19980018650).
- Raw wikitext of en.wikipedia "Surtsey", "Laki" and "Hekla". "Jón_Steingrímsson" returned 404 (wrong title; not a rate limit). 4 of 5 Wikipedia requests used; no 429.
- NASA Image Library (Surtsey, Westman Islands, Hekla: 0 hits; Laki: 1 irrelevant hit; "Iceland volcano": only Eyjafjallajökull, Bárðarbunga and Fagradalsfjall). NASA Earth Observatory's Surtsey page (now on science.nasa.gov) was read: it is a commercial IKONOS image and **all rights reserved** (excluded).
- iNaturalist API: Laki craters, Eldhraun, Surtsey, sea rocket, black guillemot, fulmar. Eight photo previews downloaded and looked at.
- Met API: the v1 search was retired (410); v1.1 search found nothing relevant (Hekla gave one cigarette card of the steamship *Hekla*).

Failed or blocked:
- WebFetch failed on nhess.copernicus.org and www.surtsey.is ("outside the session's allowed network"). I did not use WebFetch again.
- NOAA NGDC: one try only. The old slide-set URL returned 404.

Twelve web searches were used: all of them. Requests: 53 logged curl calls (one malformed locally before sending, curl rc=3) plus 2 failed WebFetch calls = 55.

**The biggest gaps:**
1. No picture of Surtsey erupting and no old print of Hekla could be *seen*: every candidate is on Commons or NOAA, which I may not request. Every open-licence photo I could see is a plant, moss or bird close-up.
2. The Herbert of Clairvaux "gateway to hell" text could not be found in Migne.
3. The Surtsey Research Society's own pages (latest area and species counts) were out of reach.

---

## Checking the Issue 004 teasers (Laki and Surtsey)

**Laki teaser** ("the summer of 1783, when the Laki fissure poisoned the grass and a famine followed in which about one Icelander in five died"):
- "Poisoned the grass": **yes.** Jón Steingrímsson describes it in June 1783 (A3). The fluorine in grass killed livestock; people died of the famine and disease that followed, not of fluorine directly (Wieners & Hálfdanarson 2024 [scholarly via search; also on Wikipedia]).
- "About one Icelander in five died": **defensible, but say what it means.**
  - Stephensen's contemporary count was 9,336 deaths "in the short space of two years" (Henderson 1818 [primary]). That is about 19% of a population of about 49,000.
  - The population fell from 49,609 at the start of 1783 to 40,381 at the start of 1786, a drop of 18.6% [scholarly via search: NHESS 2024].
  - But the *excess* deaths (above normal mortality) in 1784–85 were about 8,000, "1/6 of the 1783 population" [scholarly via search: Wieners].
  - So "about one in five died in the famine years" is fine. "The famine killed one in five" overstates it; "one in six" is the careful figure for deaths caused by the famine.
- "What things cost in krónur; the map": not part of my stories, not checked.

**Surtsey teaser** ("On 14 November 1963 the sea off the south coast began to smoke, and by the next day there was a new island. Surtsey went on erupting until June 1967. It was made a nature reserve while it was still growing, and no one but a few scientists may land on it."):
- 14 November 1963, smoke first seen: **yes** [Wikipedia-only, citing Þórarinsson 1965]. Note that the submarine eruption had begun earlier: tremor from 6–8 Nov, sea water 2.4 °C warmer on 13 Nov, and "no later than 13 November" per an EGU 2019 abstract [scholarly via search]. "Began to smoke" is still right for what people saw.
- "By the next day there was a new island": **supported** by NASA Earth Observatory ("Within a day, Surtsey, a new volcanic island, had formed") [institutional, read]. The primary report (Þórarinsson, Surtsey Research Progress Report I, 1965) was not read. Wikipedia only says that "after just a few days" the island was over 500 m long and 45 m high.
- "Until June 1967": **yes**, 5 June 1967 [Wikipedia-only, citing Þórarinsson 1967]. The eruption moved between vents (Syrtlingur 1965, Jólnir 1965–66), and lava flowed on Surtsey again from 19 Aug 1966.
- "Made a nature reserve while it was still growing": **yes**, 1965 [Wikipedia-only; protection notice of the Icelandic environment agency cited there]. The eruption ran until 1967.
- "No one but a few scientists may land on it": **true as of 2026**, but give it a year ("still, in 2026, …") [Wikipedia-only; UNESCO page not requested]. It is a World Heritage Site (2008).

---

## STORY A: Laki (Lakagígar, Skaftáreldar, Síðueldur), 8 June 1783 to 7 February 1784, and the "haze hardships" (Móðuharðindin)

### A1. The eruption
- Dates: 8 June 1783 to 7 February 1784, eight months. Laki produced "one of the largest recorded basaltic lava flows": 14.7 ± 1 km³ of lava plus 0.4 km³ (dense-rock equivalent) of tephra, 15.1 km³ in all. "Over 60% of the volume was erupted during the first 1.5 months of activity, and 90% by the end of the fifth month." There were ten eruption episodes in the first five months; "Each began with a seismic swarm of increasing intensity and formation of a new fissure segment", then a short explosive phase, then lava fountaining. Eruption columns reached 11–13 km at their most vigorous and stood 7–9 km high for the first five months. [scholarly, read directly: Thordarson et al. 1996, NTRS]
- Gases (same paper): **122 million tonnes of SO₂** over eight months, enough to make about 250 Mt of sulphuric-acid aerosol, about 60% of it released in the first 1.5 months. About 15.0 Mt of hydrofluoric acid (HF) and about 7.0 Mt of hydrochloric acid (HCl) also reached the atmosphere. [scholarly, read] Wikipedia gives "8 million tonnes of fluorine" and "120 million tonnes" of SO₂ [Wikipedia-only]. Use the 1996 paper's figures. The paper is in copyright: paraphrase it.
- The fissure: a 27-km-long vent complex of ten en-echelon fissures on either side of the older Laki mountain [scholarly via search: Thordarson & Self 1993, *Bull. Volcanol.* 55: 233–263]. Wikipedia instead says "a 25 km fissure of at least 130 vents" [Wikipedia-only]. The often-quoted "about 140 craters" and "about 600 km² of lava" were **not confirmed** by anything I read. Thordarson & Self 1993 is the source to check before printing a crater count or area.
- Henderson (1818, from Stephensen 1785): the volcano "consists of about twenty red conical hills, stretching in nearly a direct line, from E.N.E. to W.S.W." The lava ran about fifty miles down the Skaftá channel and about forty down the Hverfisfljót, and was up to "six hundred feet" deep in the Skaftá gorge. [primary, PD; an 18th-century estimate, not a modern figure]
- Name: Lakagígar ("the Laki craters"). Laki is the mountain the fissure cuts. Icelanders called the event Skaftáreldar ("the Skaftá fires") or Síðueldur ("the Síða fire"). The famine is Móðuharðindin, "the haze hardships". [Wikipedia-only for the glosses; the names are confirmed in Jón's text and the 1907 edition]
- Grímsvötn, under Vatnajökull, erupted at the same time, 1783–1785. [Wikipedia-only]

### A2. What the priest saw: the first days (Jón Steingrímsson, "Fullkomið skrif um Síðueld", 1788) [primary, PD]
Text from *Safn til sögu Íslands* IV (1907–15), pp. 8–10. All translations are mine.
- **8 June 1783 was Whit Sunday.** "Árið 1783 þann 8. júní, sem var hvítasunnuhátíð, í heiðríku og spöku veðri um dagmálabil kom upp fyrir norðan næstu byggðarfjöll á Síðunni svart sandmistur og mökkur svo stór, að hann á stuttum tíma breiddi sig út yfir alla Síðuna … svo þykkt að dimmt varð í húsum en sporrækt á jörðu."
  > "In the year 1783, on 8 June, which was the feast of Whitsun, in clear, calm weather at about nine in the morning, a black haze of sand and a cloud rose up north of the nearest mountains of the Síða district, so great that in a short time it spread over the whole of Síða … so thick that it grew dark indoors and footprints showed on the ground." [our translation]
  - Ink-black wet ash fell in Skaftártunga "svört bleyta, sem blek" ("black wet stuff, like ink"). A south-easterly wind then pushed the cloud back, "so that I, like the other priests here, could hold the service under a mild sky that feast day, whose joy was suddenly turned to sorrow" ("svo jeg sem aðrir prestar hjer kunnum undir blíðum himni þann hátíðisdag framflytja guðsþjónustugjörð hver gleði snögglega umbreyttist í sorg") [our translation]. That night there were great earth tremors.
- 9 June: the Skaftá, a river "70 fathoms wide" at the ferry, began to dry up (the lava was filling its gorge upstream).
- 10 June: rain that stung eyes and bare skin; some drops "made holes in the dock leaves where they fell, and burn marks on the newly shorn sheep" ("Sumir droparnir gjörðu göt á heimulublöðin þar þeir áfjellu ásamt brunabletti á klippinga sauðfjár, er nýrúið var") [our translation]. [primary]
- 12 June: the lava came out of the Skaftá gorge. "þá eldurinn datt ofan í vatnskvikurnar eða rennsli, urðu svo harðir smellir, sem mörgum fallstykkjum væri í senn afhleypt." "When the fire fell into the pools and the running water there were cracks as sharp as if many cannon were fired at once." [our translation]
- 13 June: noise from the north-west "as if a great waterfall were running, or many smithy bellows were being blown at once" ("mörgum smiðjuöflum væri blásið í eitt"). The cloud could be seen over the whole country, as far as Gullbringusýsla in the south-west. "Sólin, nær hún sást, sýndist hún sem rauður eldhnöttur, tunglið eins rautt sem blóð." "The sun, when it could be seen, looked like a red ball of fire, and the moon as red as blood." [our translation; this echoes Gilbert White's "blood-coloured" sun, A7]
- 14 June: a fall of "hairs", "black-blue and [one word garbled in the OCR], as long and thick as seal hairs" (Pele's hair). In the evening came a downpour "the colour of dishwater or light blue … so foul-smelling that people with weak chests could hardly draw breath". All the summer birds and nesting birds flew away; eggs tasted of sulphur. Small trout were found dead. Meadow pipits ("grátitlingar"), wagtails ("maríötlur") and another small bird ("skjaldberar", not identified) "were as if wild for a while, and then were found dead in flocks". Iron turned as if rust-red. [primary; bird names glossed by R2, check with an ornithologist]

### A3. The poisoned grass and the dying animals [primary + scholarly]
- Jón, § 2 (mid-June): grass "began to pale and fall". People beat the ash off it with sticks or raked it so the cattle could graze. "Some cut the grass and washed it in water and gave it to the animals, all to no avail." The flesh and milk of the livestock fell away. On his own farm the milk carried home from the fold was "8 fjórðungsskjólur" one Saturday and "only 13 merkur" the next: in old Icelandic measures, roughly a twelfth of what it had been. That conversion is approximate; check it before printing a ratio. "How the sheep went out of men's hands can hardly be put into words; no one could see what was best, to slaughter them for their own relief while there was still flesh on them" ("Hversu sauðfje fór nú úr hendi manns, verður nálega eigi orðum aðkomið; það var öllum hulið, sem bezt var, að skera það niður sjer til bjargar, meðan hold var á því"; the clause is ambiguous: it may mean that slaughter was the best course) [our translation]. "The horses were not yet so much affected." [primary]
- **The famous "more poison" passage** (§ 8, the week before 29 June 1783), original: "Þessa afliðna viku sem hinar 2 undanförnu fjell hjer meiri ólyfjan á jörðina en frá megi segja, bæði af öskunni, hárunum, brennisteins- og saltpjetursregninu, sem aldrei var fyrir utan sand með í bland. Skolptur, nasir og fætur á kvikfjenaði, sem grasið beit eða gekk um það, urðu bæði fagurgular og sárar; allt vatn varð ljósblátt og varmt; klettar og grjótskriður gráar; öll grös jarðarinnar tóku til að fölna, visna, afbrenna hvað eptir annað, eptir því sem eldurinn jókst og færðist í byggðina."
  > "This past week, like the two before it, more poison fell on the earth here than can be told: from the ash, the hairs, and the rain of brimstone and saltpetre, which never came without sand mixed in. The muzzles, nostrils and feet of the livestock that grazed the grass or walked on it turned bright yellow and raw; all the water turned pale blue and warm; the crags and screes turned grey; all the grasses of the earth began to pale, wither and burn away one after another, as the fire grew and drew nearer the settlement." [our translation]
  (Wikipedia prints Keneva Kunz's 1998 translation of this passage. That translation is **in copyright**, so use ours.)
- Jón's autobiography [primary, PD; OCR without accents, normalised here only for reading]: "Frá 12. ágúst 1783 til 24. júní árið eftir átti ég slétt engan mjólkurmat í mínu heimili … Pestin í loftinu var svo þykk, að ég vogaði aldrei að draga til mín andann til fulls." "From 12 August 1783 to 24 June the following year I had no milk food at all in my household … The pestilence in the air was so thick that I never dared draw a full breath." [our translation]
- **Livestock deaths, contemporary count**: Chief Justice Magnús Stephensen (1785), as printed by Henderson (1818): "in the short space of two years, not fewer than 9,336 human beings, 28,000 horses, 11,461 head of cattle, and 190,488 sheep perished on the island!" [primary, PD: Henderson vol. 1, footnote citing Stephensen's "Iceland in the Eighteenth Century" pp. 27–29 and "An Account of the Eruption", Copenhagen 1785]. *Encyclopaedia Britannica* 1911, "Iceland" (vol. 14 p. 229), gives the same figures, rounded on Wikipedia to 9,500 / 190,500 / 11,500 / 28,000 [Wikipedia-only; EB1911 is PD].
- **Proportions**: "About 80% of sheep … 50% of cattle … and 50% of horses died because of dental and skeletal fluorosis" [Wikipedia-only, citing EB1911, BBC Timewatch 2007 and *Science* 2004]. **Not verified**: I did not find the 1783 livestock totals needed to check these. Print the numbers (190,488 sheep and so on) rather than percentages, or check the percentages against Thordarson & Self 2003 (*JGR* 108(D1) 4011, open access).
- Henderson's (1818) picture of the famine [primary, PD]: "the wretched creatures had nothing to eat but raw hides, and old pieces of leather and ropes, which they boiled and devoured with avidity. The horses eat the flesh off one another … while the sheep devoured each other's wool." This is second-hand, written 35 years later from Stephensen. Use it as an 1818 account, not as an eyewitness.

### A4. Human deaths
- **Population, sources disagree:**
  - 49,609 at the beginning of 1783 to 40,381 at the beginning of 1786, a drop of 18.6% [scholarly via search: Wieners & Hálfdanarson, "'More poison than words can describe': what did people die of after the 1783 Laki eruption in Iceland?", *NHESS* 24 (2024) 2971–2994, open access].
  - The same authors' abstract speaks of "an almost 20% population loss".
  - A related Wieners review (via search, summary garbled) gives 48,925 to 38,368 (−21.6%) on different year-ends, and **excess mortality in 1784–85 of about 8,000, "1/6 of the 1783 population"**.
  - Wikipedia: "at least a fifth … although some have claimed a quarter" (Gunnar Karlsson, *Iceland's 1100 Years*, p. 181).
  - Stephensen (contemporary): 9,336 dead in two years.
- **Causes**: hunger and contagious disease explain the regional and time patterns; not fluorine poisoning of people [scholarly via search: NHESS 2024 abstract; also on Wikipedia].
- **Jón's own parishes**: the 1907 editor summarised Jón's death register (in which "every soul is named"): "Á þrem árum 1783–1785 deyja 37% af öllu fólki í þessum sóknum, meira en þriðji hver maður, og er það efasamt hvort mannfellirinn hefir verið mikið meiri í Svartadauða." "In the three years 1783–1785, 37% of all the people in these parishes die, more than one in three, and it is doubtful whether the death toll was much greater in the Black Death." Of 19 paupers and vagrants in Kirkjubæjarklaustur parish, "only two old women" survived. [primary: editor's note, Safn IV p. ~45; editor not named in the OCR I read, probably Jón Þorkelsson (died 1924), so PD]
- Jón's autobiography: as Christmas came and the winter wore on, "people began to die of pestilence and hunger, so that year 76 people died in my parish of hunger and the effects of the fire, dysentery and the like" ("…svo það ár dóu í sókn minni hér 76 manneskjur af hungri og eldsins verkunum, blóðsótt og þess kyns"). He lent his only horse to carry the dead to church because there was no other transport. Bodies were kept until Sunday and buried 8 or 10 at a time, "sometimes more", because there were too few people left to dig graves through the frozen ground more often, so "many had to be put in one grave" [primary, PD; OCR without accents, normalised here; lines ~11655–11670 of the download. The OCR "grata" is read as "grafa" (bury); check the page image]. A strong human detail for the page.

### A5. The "fire mass" (eldmessa), Sunday 20 July 1783, Kirkjubæjarklaustur
- **Jón's own account, "Fullkomið skrif" § 11–12** [primary, PD; Safn IV pp. 21–23]:
  - On 13–14 July the lava came east down the Skaftá channel, over the Stapafoss waterfall, as far as Töluhvammur, "a little way above Systrastapi, which is about a quarter of a mile above Kirkjubæjarklaustur". A Danish mile is about 7.5 km, so a quarter is about 1.9 km.
  - The steward, Sigurður Ólafsson, moved everything movable out of the church and the farm.
  - On 18 July "I thought nothing else but that everything would be thrown down and overturned."
  - § 12, the original: "Þann 20. júlí, sem var 5. sunnudagur eptir Trinitatis, var sama þykkviðri með skruggum, eldingum, skruðningi og undirgangi, en af því veður var spakt fór jeg og allir, sem hér voru þá á Síðunni … til kirkjunnar með þeim ugga og sorgbitnum þánka, að það kynni að verða í seinasta sinni, að í henni yrði embættað … Nær vjer þangað komum, var svo þykk hitasvæla og þoka … að kirkjan sást naumlega … skruggur með eldingum svo miklar kippum saman, að leiptraði inn í kirkjuna og sem dvergmál tæki í klukkunum, en jarðarhræringin iðugleg."
    > "On 20 July, the fifth Sunday after Trinity, there was the same thick weather with thunder, lightning, rumbling and tremors; but because the wind was still, I and everyone then here in Síða, natives and incomers, who could manage it, went to the church with the fear and sorrowful thought that it might be the last time a service would be held in it … When we got there, so thick a hot reek and fog lay over everything, coming down the river channel from the fire, that the church could scarcely be seen … the thunder and lightning came in such bursts that it flashed into the church and the bells rang with the echo, and the earth shook continually." [our translation]
  - He goes on: no one left while the service lasted, "which I made longer than usual; now the time did not seem too long to speak with God". Then he refuses credit: "Nei, ekki oss, heldur þínu nafni drottinn gefum vjer dýrðina." "No, not to us, but to your name, Lord, we give the glory" (Psalm 115:1) [our translation].
  - **What happened to the lava**, the original: "Eptir embættið, þá farið var að skoða, hvað eldinum hefði áfram miðað, þá var það ei um þverfótar, frá því hann var kominn fyrir það, heldur hafði um þann tíma og í því sama takmarki hlaðist saman og hrúgast hvað ofan á annað, þar í afhallandi farveg hjer um 70 faðma á breidd, en 20 faðma á dýpt, sem sjáanlegt verður til heimsins enda, ef þar verður ei á önnur umbreyting. Holtsá og Fjaðará hlupu fram yfir þær stíflur, er það nýja hraun hafði gjört þeim, og í mestu flugferð og boðagangi kæfðu nú eldinn …"
    > "After the service, when people went to see how far the fire had advanced, it had not moved a foot's breadth from where it had been before; instead, in that time and at that same limit, it had piled up and heaped itself one layer on another there in the sloping river bed, about 70 fathoms wide and 20 fathoms deep, and so it will be seen until the end of the world unless some other change comes there. The rivers Holtsá and Fjaðará burst over the dams the new lava had made for them, and in a great rush and surge quenched the fire …" [our translation]
  - "Fórum við svo frá kirkjunni glaðværari heim, en jeg frá geti sagt." "So we went home from the church more joyful than I can tell." [our translation]
- **His autobiography tells it again** [primary, PD; OCR normalised]. Here he says that when the other priests fled, people begged him "in God's name" not to leave, "because they had the faith that if I stayed here, praying to God for them, the fire would harm neither farm nor man here, and so it happened". The service is placed on "one Sunday, that is, the **4th** after Trinity" (in Fullkomið skrif it is the **5th**; 20 July 1783 was the 5th, because Trinity Sunday was 15 June, as Jón himself records). "The fire came not a foot's breadth further than it had been before the service, but heaped itself one on another in a single pile. Then all the rivers of the district came down on it and quenched it in great fury." He also blames the farms the fire *did* take on "sundurlyndiseldur", the "fire of discord" among the people there. [our translation]
- Corroboration (1818, from Stephensen 1785): "the eastern arm of the lava was arrested on the 20th of July, near the high rock Systrastapi, about a mile to the west of Kyrkiubæ Abbey" [primary, PD: Henderson]. Henderson does not mention the service.
- An official letter of 5 Dec 1783 (writer not checked; probably Jón) printed in Safn IV (pp. 71–72) [primary]: 23 farms burnt and laid waste, including two churches (Skál and Hólmasel; a third, at Ásar, was mostly thrown down by an earthquake). It was "God's work of almighty power that the fire did not swallow this farm and the newly built church, which lay open before it … it stood there burning like another stone wall, without coming any nearer the farm."
- The place where the lava stopped is called Eldmessutangi, "fire-mass point" [Wikipedia-only].
- **What can be printed**: Jón's own words say the lava stopped, during a service he deliberately prolonged, at a spot about 2 km above the church, and that rivers then quenched its front. He gives the glory to God and explicitly refuses it for himself. The eruption went on elsewhere: the Hverfisfljót branch flooded farms to the east in August (Henderson) [primary].

### A6. Jón Steingrímsson (1728–1791), the "fire priest" (eldklerkurinn)
- Provost (prófastur) of Vestur-Skaftafellssýsla, living at Prestsbakki, serving Kirkjubæjarklaustur [primary: 1907 edition note; Wikipedia gives 1728–1791]. The nickname "eldklerkurinn"/"eldprestur" was not checked in any source I read.
- "Fullkomið skrif um Síðueld": his autograph manuscript has no title. Other manuscripts call it "Fullkomið skrif um Síðu-eld", and the 1907 editor kept that name. Many copies exist; an abridgement was printed in *Rit um jarðelda á Íslandi*, collected by Markús Loptsson (Reykjavík 1880), pp. 41–83, "where much that is remarkable is left out". The full text was first printed in *Safn til sögu Íslands* IV (1907–15). [primary: editor's note p. 1]
- Autobiography: *Æfisaga Jóns prófasts Steingrímssonar eptir sjálfan hann*, Sögufélag, Reykjavík 1913–16 [primary: archive.org item].
- **English translations**: Keneva Kunz, *Fires of the Earth: The Laki Eruption 1783–1784* (University of Iceland Press, 1998), and Michael Fell, *A Very Present Help in Trouble: The Autobiography of the Fire-Priest* (Peter Lang, 2002) [Wikipedia-only for the details]. Both are **in copyright**. **I found no English translation before 1931.** Henderson (1818) and Hooker (1811) retell the eruption from Stephensen, not from Jón. Wikisource has a page "Icelandic volcanoes, 1783-4: contemporary reports" (linked from the Laki article); its content is unknown and it was not requested.
- Thordarson et al. (1996), Fig. 1, maps the lava fronts by date, "reconstructed according to descriptions given by Reverend Jón Steingrímsson (1783, 1788)" [scholarly, read]. The priest's diary is still the scientists' timetable. That is a good line for the story.

### A7. The haze over Europe, summer 1783
- **Gilbert White**, *The Natural History of Selborne* (1789), Letter LXV to the Hon. Daines Barrington [primary, PD; Gutenberg #1408, exact text]:
  > "The summer of the year 1783 was an amazing and portentous one, and full of horrible phaenomena; for besides the alarming meteors and tremendous thunder-storms that affrighted and distressed the different counties of this kingdom, the peculiar haze, or smokey fog, that prevailed for many weeks in this island, and in every part of Europe, and even beyond its limits, was a most extraordinary appearance, unlike anything known within the memory of man. By my journal I find that I had noticed this strange occurrence from June 23 to July 20 inclusive, during which period the wind varied to every quarter without making any alteration in the air. The sun, at noon, looked as blank as a clouded moon, and shed a rust-coloured ferruginous light on the ground, and floors of rooms; but was particularly lurid and blood-coloured at rising and setting. All the time the heat was so intense that butchers' meat could hardly be eaten on the day after it was killed; and the flies swarmed so in the lanes and hedges that they rendered the horses half frantic, and riding irksome. The country people began to look with a superstitious awe, at the red, louring aspect of the sun; and indeed there was reason for the most enlightened person to be apprehensive; for, all the while, Calabria and part of the isle of Sicily, were torn and convulsed with earthquakes; and about that juncture a volcano sprung out of the sea on the coast of Norway."
  - The letter goes on to quote Milton's "disastrous twilight" simile (*Paradise Lost* I). The Gutenberg text reads "frequency occurred to my mind", an obvious transcription error for "frequently". Check the punctuation against the 1789 first edition before printing.
  - White's "volcano … on the coast of Norway" was in fact off Iceland (A10).
  - White's dates (23 June to 20 July) **end on the very day of the fire mass**: a coincidence worth a line, not a cause.
  - Elsewhere in *Selborne*: "In 1781 we had none; in 1783 there were myriads" of wasps; "In the sultry season of 1783 honey-dews were so frequent as to deface and destroy the beauties of my garden" [primary, PD, exact].
  - Wikipedia's "White … reported 28 days of continuous frost" (winter 1783–84) is **not in *Selborne***. White's extraordinary frost letter is about December **1784**. Unverified; perhaps it comes from his journal.
- **Benjamin Franklin**, "Meteorological Imaginations and Conjectures", dated "Passy, May, 1784". Communicated by Dr Percival and read to the Manchester society on 22 December 1784; first printed in the *Memoirs of the Literary and Philosophical Society of Manchester* II (1785) 357–361 [primary, PD]. Text as printed by Smyth from the manuscript (1906, pp. 217–218):
  > "During several of the Summer Months of the Year 1783, when the Effect of the Sun's Rays to heat the Earth in these northern Regions should have been greatest, there existed a constant Fog over all Europe. This Fog was of a permanent Nature; it was dry, and the Rays of the Sun seem'd to have little Effect towards dissipating it, as they easily do a moist Fog, arising from Water. They were indeed rend'red so faint in passing thro' it, that, when collected in the Focus of a Burning-Glass, they would scarce kindle brown Paper. Of course, their Summer Effect in heating the Earth was exceedingly diminished.
  > Hence the Surface was early frozen.
  > Hence the first Snows remained on it unmelted, and received continual Additions.
  > Hence the Air was more chilled and the Winds more severely cold. Hence perhaps the Winter of 1783-4, was more severe than any that had happened for many years.
  > The Cause of this Universal Fog is not yet ascertained. Whether it was adventitious to this Earth, and merely a Smoke proceeding from the Consumption by Fire of some of those great burning Balls or Globes which we happen to meet with in our rapid Course round the Sun, and which are sometimes seen to kindle and be destroy'd in passing our Atmosphere, and whose Smoke might be attracted and retain'd by our Earth: or whether it was the vast Quantity of Smoke, long continuing to issue during the Summer from Hecla, in Iceland, and that other Volcano which arose out of the Sea near that Island, which Smoke might be spread by various Winds, over the northern Part of the World, is yet uncertain."
  - **Difference between the two texts**: the 1785 Manchester printing reads "a conſtant fog over all Europe, and great part of North America" (OCR, confirmed). Smyth's text from the manuscript has no "North America". Wikipedia prints a mixture of the two (and "greater" for "greatest"). Choose one text and cite it.
  - **What Franklin guessed**: Hekla, the wrong Icelandic volcano. Hekla did not erupt in 1783; its previous eruption was 1766 [Wikipedia-only; consistent with Eggert 1805 and von Troil]. He also named the 1783 submarine volcano off Reykjanes (A10), and as the other possibility a burning meteor. He did not claim to know: "is yet uncertain". He also proposed that summer fogs might be used to forecast hard winters.
- **Sir John Cullum**, Bury St Edmunds, letter to Sir Joseph Banks about 23 June 1783: a frost in the night, and "ice of the thickness of a crown-piece" in tubs at Barton; the barley awns "brown and withered" [Wikipedia-only, citing *Phil. Trans.* abridged 1809, vol. 15, pp. 604–5. Not read; PD if confirmed].
- **William Cowper**, *The Task* (1785), Book II, quoted by Henderson (1818) as referring to 1783 [primary, PD; check against an edition of Cowper]:
  > "Fires from beneath, and meteors from above, / Portentous, unexampled, unexplained, / Have kindled beacons in the skies; and the old / And crazy earth has had her shaking fits / More frequent, and foregone her usual rest."
- **When the haze arrived, by place**:
  - Dijon: just before midday on 14 June.
  - Paris, Salon, Turin and Padua: 18 June (de Lamanon 1783).
  - Grenoble: 21 June (*Affiches de Dauphiné*).
  - First dry fogs over western Europe: 16–18 June; by the end of June nearly every country in central and western Europe had reported it.

  [scholarly via search: Grattan et al., *Comptes Rendus Geoscience* 337 (2005), doi 10.1016/j.crte.2005.01.013, Fig. 1 "dates and sites of first appearance"; Stothers, *Climatic Change* 32 (1996) 79–89]
  - Wikipedia's chain (Bergen; Prague 17 June; Berlin 18 June; Paris 20 June; Le Havre 22 June; Britain 23 June) is cited only to a BBC Timewatch programme, and the Paris date disagrees with de Lamanon's. [Wikipedia-only, flagged "needs a better citation" in its own source]
  - A published map of first-appearance dates by city appears in Kleemann, *A Mist Connection* (De Gruyter, 2023) [scholarly via search]. That book may be open access: check its licence. If it is CC BY, the map could be adapted with credit; otherwise redraw it from the dates.
- **Hot summer, hard winter**:
  - The summer was hot: White and Franklin describe it [primary].
  - Wikipedia's "the hottest on record" (BBC) is **not verified**. A Central England Temperature figure for July 1783 would settle it; not checked.
  - Winter 1783–84 was very severe in Europe and North America. Wikipedia's claims (the Mississippi frozen at New Orleans, ice in the Gulf of Mexico; delayed delegates for the ratification of the Treaty of Paris at Annapolis) are cited to Wood 1992 [Wikipedia-only].
  - The link to Laki is debated: D'Arrigo et al. (*GRL* 2011) asked whether the winter was Laki or a natural pattern like 2009–10 [scholarly via Wikipedia].
  - Wikipedia, citing Thordarson & Self 2003: the three winters after the eruption "were the coldest in a 31 year period between 1768 and 1798". It also says the extreme winter "is estimated to have caused 8,000 additional deaths in the UK" and that the spring thaw brought severe floods in Germany and central Europe [Wikipedia-only for the last two].

### A8. Deaths in England and Europe: what scholars say, and their hedges
- England: Witham & Oppenheimer, "Mortality in England during the 1783–4 Laki Craters eruption", *Bull. Volcanol.* 67 (2004) 15–26. They found two distinct crises, in August–September 1783 and January–February 1784, which together accounted for **about 20,000 extra deaths**; the East of England was worst hit [scholarly via search: abstract]. Grattan et al. earlier estimated "at least 10,000 extra deaths, 10% above the 50-year mean" (as summarised by Courtillot 2005) [scholarly via search]. Wikipedia's "23,000 British people died from the poisoning" is from a BBC piece [Wikipedia-only; do not use].
- **Hedge**: excess deaths in a crisis year are established; how many were caused by volcanic gas, as against heat, cold and disease, is an inference. Say "scientists have linked", "a mortality crisis coincided with".
- France: Chartres death rate up 5% in August–September 1783, "with more than 40 dead" [Wikipedia-only]. Grattan et al. 2005 discuss mortality in France [scholarly via search, title only].
- Today: Schmidt et al., *PNAS* 2011 (PMC3179041), modelled the excess mortality in Europe from a future Laki-style eruption [scholarly via search, title only]. I remember a figure of about 142,000 deaths but **did not see it**: check before printing.
- Further afield (strong claims, hedge them): a weakened African monsoon, a low Nile and famine in Egypt in 1784 "roughly one-sixth of its population" (Oman et al., *GRL* 2006) [scholarly via Wikipedia]; possible effects in India and Japan [Wikipedia-only].

### A9. The Danish response and the "plan to move the Icelanders"
- A commission, Landsnefndin, was set up in **February 1785** to consider Iceland's problems. It **decided against moving any Icelanders**, and the matter was closed. The figure discussed was about 500 people; Hans Levetzow, later governor, wanted 800. The commission's records "make no mention of any proposal for the relocation of the entire Icelandic population". The story of a total evacuation to the Jutland heaths was Jón Sigurðsson's claim "in the heat of the independence struggle". The same source says the Danish government "did what it could to save the Icelandic nation in its calamity". [scholarly via search: *Saga* 1984, English summary, https://timarit.is/page/5275962 ; author not seen]
- **So**: a small resettlement of a few hundred was discussed and rejected. "Denmark planned to evacuate Iceland" is a **myth**, or at best an exaggeration.
- Other consequences, from memory, **not verified this session** (do not print without checking):
  - Relief collections in Denmark–Norway.
  - The South Iceland earthquakes of August 1784, after which the see and school moved from Skálholt to Reykjavík (1785–96).
  - The end of the Danish trade monopoly (1787).
  - The 1907 editor says the eruption led to great changes in government and trade, "some undeniably for the better" [primary].

### A10. The other new island of 1783 (a link to Story B)
- "About a month previous to the commencement of the eruption, a submarine volcano burst forth at the distance of nearly seventy miles in a south-west direction from Cape Reykianess … a new island had been thrown up, consisting of high cliffs, within which the fire was in violent action … The island was claimed by his Danish Majesty, who denominated it Ny[ö]e, or the New Island; but ere a year had elapsed, the sea resumed her ancient dominion, and the island has never been seen since." [primary, PD: Henderson 1818, from Stephensen; OCR reads "Nyde"]
- This is Franklin's "other Volcano which arose out of the Sea near that Island" and White's volcano "on the coast of Norway". It also makes a good bridge to Surtsey: Iceland grew a new island in 1783 and lost it within a year. The distance (70 miles) is Henderson's.

### A11. Myth check, Story A
- **"Laki caused the French Revolution"**: unproven. Laki is at most one factor in a decade of bad weather: hard winters 1783–84 onwards, a poor 1785 harvest, and the crisis harvest of 1788 five years later. Grímsvötn erupted until 1785, and a strong El Niño may have followed in 1789–93. Wikipedia's support is a 2010 *Guardian* feature ("may have contributed") [Wikipedia-only]. Print it only as "some historians have wondered".
- **"The priest's sermon stopped the lava"**: Jón says the lava stopped during his prolonged service, gives the glory to God alone, and notes that the rivers then quenched it. The eruption continued elsewhere until February 1784.
- **"Denmark planned to evacuate all Icelanders"**: myth (A9).
- **"One in five Icelanders died"**: right for all deaths in 1784–85; the excess deaths are about one in six (Teaser check, above).
- **"Fluorine poisoning killed the people"**: no. It killed livestock; people died of hunger and disease (NHESS 2024).
- **"Franklin identified Laki"**: he guessed Hecla (wrong), and only as one of two possible causes.
- **"23,000 Britons died"**: use the scholarly ~20,000 excess deaths in two crises, hedged.

### A12. Copyright of quotations, Story A
- Jón Steingrímsson's texts (he died 1791) and the 1907–16 editions: **PD**. Quote at length; our translations are free to use.
- White (1789) and Franklin (1784/85): PD. Smyth's 1906 edition: PD. Cowper (1785): PD. Henderson (1818): PD. EB1911: PD.
- Kunz (1998) and Fell (2002): **in copyright**. Thordarson et al. (1996), Thordarson & Self (1993, 2003), Wieners & Hálfdanarson (2024: open access, but check its CC licence before quoting more than a line), Witham & Oppenheimer, Witze & Kanipe (2014), Kleemann (2023): in copyright or of unchecked licence. Paraphrase them.

### A13. Five tests, Story A
(1) Two sentences: yes. (2) Physical reaction: yes: the sun like a red ball of fire, rain that burned holes in leaves, sheep's muzzles turning yellow, a priest keeping his people praying while lightning flashed into the church; and the scale (one in five dead). (3) Beyond page one: a great deal: the haze in Selborne and Paris, Franklin's guess, the English death crises, the vanished island of 1783, the relocation myth, the priest's diary still used by volcanologists. (4) Real document: yes, and an outstanding one: Jón's own account (1788, PD) in Icelandic with our translation, plus White and Franklin in English. (5) Evergreen: entirely historical.

Retelling: "In June 1783 a 27-kilometre crack opened in the Icelandic highlands and for eight months poured out lava and poison gas that killed most of the country's sheep and horses; in the famine that followed nearly one Icelander in five died, and a dry blue haze that turned the sun blood-red drifted over Europe as far as Gilbert White's garden and Benjamin Franklin's Paris. On 20 July, with the lava coming down the river gorge towards his church, a country priest kept his congregation at prayer longer than usual. When they came out, the fire had stopped where it was, less than two kilometres away, and he wrote: 'not to us, Lord, but to your name be the glory.'"

### A14. Pictures, Story A (ranked; those marked SEEN were downloaded and looked at)
1. **Drawing (best)**: the lava's advance day by day, from the priest's diary. Base it on Thordarson et al. 1996, Fig. 1 (flow fronts by date, reconstructed from Jón's 1783 and 1788 accounts) and Thordarson & Self 1993. Show the 27-km fissure, the Skaftá and Hverfisfljót branches, Kirkjubæjarklaustur, Systrastapi and Eldmessutangi, and the dates 12 June, 14 July, 20 July, 9 August. Redraw from the published facts; do not copy the figure.
2. **Drawing**: the haze arriving across Europe, a map with first-appearance dates (Dijon 14 June; Paris/Turin/Padua 18 June; Grenoble 21 June; Selborne 23 June per White). Complete it from Grattan et al. 2005 Fig. 1 or Kleemann 2023 (check its licence). Plus two small charts: Iceland's population 1783–86 (49,609 to 40,381, per NHESS 2024 via search; confirm) and Stephensen's dead livestock (190,488 sheep; 28,000 horses; 11,461 cattle) beside 9,336 people.
3. **iNaturalist obs. 383668985** (SEEN): close-up of a carpet of woolly fringe-moss (*Racomitrium lanuginosum*, the moss that clothes Laki's lava), grey-green with white hair-points, in soft mounds. 21 Jul 2026, at 64.0666 N 18.2484 W (Lakagígar). Item: https://www.inaturalist.org/observations/383668985 ; largest: https://inaturalist-open-data.s3.amazonaws.com/photos/702237608/original.jpg (**1536 × 2048 px**); preview seen at 768 × 1024. Licence: iNaturalist **cc0** ("no rights reserved"). A texture picture, good as a background or a one-column panel.
4. **iNaturalist obs. 359672849** (SEEN): macro of hairy grey moss studded with dozens of small orange, trumpet- or cup-shaped structures on short stalks (I cannot identify them; do not caption them as a species). 8 May 2026, at 63.6939 N 18.3287 W, which by its coordinates is in the Eldhraun lava area west of Kirkjubæjarklaustur; place label only "881 Kirkjubæjarklaustur". Item: https://www.inaturalist.org/observations/359672849 ; largest https://inaturalist-open-data.s3.amazonaws.com/photos/656254419/original.jpg (**1536 × 2048**); **cc0**. Striking colour.
5. **iNaturalist obs. 90504283** (SEEN), Sarah Kirn, 8 Aug 2021, 64.0292 N 18.3076 W (about 5 km SW of the craters): low-angle view of a bright yellow-green moss carpet with small flowering plants carrying spikes, and a dark blurred background. Item https://www.inaturalist.org/observations/90504283 ; largest https://inaturalist-open-data.s3.amazonaws.com/photos/149591736/original.jpg (**2048 × 1536**); licence **cc-by**, credit "Sarah Kirn / iNaturalist".
6. **iNaturalist obs. 121017345** (SEEN), Claude Kolwelter, 27 May 2022, 63.7922 N 18.0370 W (near Kirkjubæjarklaustur): star-shaped yellow-green moss shoots around a white, coral-like lichen tuft. Item https://www.inaturalist.org/observations/121017345 ; largest https://inaturalist-open-data.s3.amazonaws.com/photos/204741178/original.jpg (**1394 × 2048**); **cc-by**. Do not caption as Eldhraun: the location is not certain.
7. Commons candidates, NOT SEEN, licence pages not read: `File:Laki fissure (3).jpg` (Wikipedia infobox), `File:Laki fissure (2).jpg` ("Center of the Laki fissure"), `File:Laki, Iceland 2012-07 D.JPG`, `File:Kirkjubaejarklaustur.jpg`. These are the only crater-landscape candidates found. A wide view of the crater row is what the page needs, so someone must check these by hand.
8. Documents to print (PD page images; record only, not downloaded): Jón's § 12, *Safn til sögu Íslands* IV pp. 22–23 (archive.org `safntilsgusl04cope`); Franklin's page in the Manchester *Memoirs* II p. 359 (archive.org `bim_eighteenth-century_memoirs-of-the-literary-_literary-and-philosophic_1785_2`, viewer page n371); White's Letter LXV in the 1789 first edition (not located).
- Excluded or not found: no NASA or Landsat image of Laki was found in the NASA library. An ISS photo may exist in the Gateway to Astronaut Photography, which is off the allowlist.

---

## STORY B: Surtsey, 14 November 1963 to 5 June 1967

### B1. Birth
- Where: about 130 m of water in the Vestmannaeyjar (Westman Islands) volcanic system, at 63.303 N 20.605 W; Iceland's southernmost point [Wikipedia-only].
- Before: weak tremors recorded at Kirkjubæjarklaustur on 6–8 November 1963 from about 140 km WSW, and in Reykjavík on 12 Nov. People in Vík smelled hydrogen sulphide (Wikipedia's date for this is unclear, 12 or 21 Nov). On 13 Nov a herring boat measured the sea 2.4 °C warmer 3.2 km SW of the site [Wikipedia-only, citing Surtsey Research Progress Reports I–II]. The submarine eruption "started no later than on 13th of November" [scholarly via search: EGU 2019 abstract].
- **First sighting**: "At 07:15 UTC on 14 November 1963, the cook of *Ísleifur II*, a trawler sailing these same waters, spotted a rising column of dark smoke southwest of the boat. The captain thought it might have been a boat on fire, and ordered his crew to investigate." [Wikipedia-only, citing Þórarinsson 1965]
  - **Names not confirmed**: three searches found no source naming the cook or the captain. Do not print names.
  - **Time zone**: in 1963 Iceland's winter clock was, I believe, GMT−1 (Iceland moved to GMT all year in 1968). "07:15 UTC" may therefore have been 06:15 local time, or Wikipedia may have relabelled a local 07:15. Print "early in the morning" unless the primary report is checked.
- Three vents along a NE–SW fissure at first; by afternoon one column. Within days the island was over 500 m long and 45 m high; by 24 November about 900 × 650 m; by February 1964 over 1,300 m across. Explosions threw rocks up to a kilometre, and ash rose to about 10 km [Wikipedia-only].
- Name: from Surtur (Surtr), the fire giant of Norse myth, "Surts" being the genitive, + *ey*, island [Wikipedia-only]. Who chose the name (the Icelandic place-name committee is often credited) was **not verified**.
  - Surtr is the giant who at Ragnarök sets the world on fire (*Vǫluspá* and Snorri's *Gylfaginning*). Those are public-domain sources, and an 1880s–1920s translation could be quoted. Not fetched this session.

### B2. Growth, satellites, end
- Early 1964: the vent was sealed off from the sea, and lava fountains and flows built a hard cap over the loose tephra, which saved the island from erosion [Wikipedia-only].
- **Surtla**: a submarine ridge NE of Surtsey, 28 Dec 1963 to 6 Jan 1964; it never reached the surface [Wikipedia-only].
- **Syrtlingur** ("Little Surt"): an island 0.6 km off the north shore, which appeared by 28 May 1965, washed away in early June, reappeared on 14 June, was active until early October (0.15 km²) and **vanished on 24 October 1965** [Wikipedia-only, citing Þórarinsson 1966].
- **Jólnir**: 0.9 km SW. Submarine activity from December 1965 (the name evokes Yule). It came and went "several times" over eight months, reached about 70 m high and 0.3 km² in July–August 1966, stopped on 8 Aug 1966, and was gone by October 1966 [Wikipedia-only].
- Lava flowed again on Surtsey from 19 Aug 1966. **The eruption ended on 5 June 1967.** About 1 km³ was erupted in all; the highest point was then **174 m** [Wikipedia-only].

### B3. The French landing
- On **6 December 1963** three journalists from *Paris Match* landed, stayed about 15 minutes until violent explosions drove them off, and "jokingly claimed French sovereignty"; Iceland quickly asserted its own [Wikipedia-only, citing Doutreleau, *Ethnologie française* 2006].
- One name, "Gérald Géry pour Paris-Match", appears in a French web article [press/enthusiast via search]. The other two are unknown.
- A 2022 Surtsey Research paper is titled "Human boot tracks preserved in volcanic …" (*Surtsey Research* 15, pp. 99–120) [scholarly via search, title only]. These may be footprints of the earliest visitors, preserved in the tephra. Worth checking; it could be a wonderful detail.

### B4. Protection
- Declared a nature reserve in **1965**, while it was still erupting [Wikipedia-only].
- UNESCO World Heritage Site in **2008** (ID 1267, criterion ix; 3,370 ha core and 3,190 ha buffer) [Wikipedia-only; whc.unesco.org/en/list/1267 not requested].
- Only a few scientists may land (as of 2026). Visitors check themselves for seeds. There is a small research hut; a weather station and webcam were installed in 2009 [Wikipedia-only].

### B5. Size then and now (it is shrinking)
- **Area at its largest, 1967**: 2.7 km² [Wikipedia]; 2.65–2.7 km² [via search]. Wikipedia also says 2.5 km² by 1965.
- **Recent figures**: 1.3 km² in 2012 (*Iceland Review* 2013, "50 percent original size") [Wikipedia-only]. "1.3 km² in area by 2018" [scholarly via search]. The island is losing about 1 ha a year [Wikipedia-only, citing Jakobsson / Surtsey Research Society 2007]. No figure later than 2018 was found.
- **Height**: 174 m in 1967; **155 m** in the 2007 survey (Vésteinsson 2009, Surtsey Research Progress Report XII, Fig. 11) [Wikipedia-only].
- It also subsided about 1 m in 20 years: about 20 cm a year at first, 1–2 cm a year by the 1990s (Moore et al., *Bull. Volcanol.* 1992) [scholarly via Wikipedia].
- About a quarter of the original above-sea volume (0.024 km³) had been lost by about 2000 (Garvin et al. 2000) [scholarly via Wikipedia]. A sand spit, Norðurtangi, has grown on the north side [Wikipedia-only].
- **Forecasts (they disagree)**:
  - "mostly at or below sea level by 2100" if the present rate holds, but "many centuries" if erosion slows on the hard palagonite tuff core [Wikipedia-only, "Future" section]. Wikipedia's own lead contradicts this: "will remain above sea level until at least the year 2100";
  - "only 0.5 km² will remain by 2100" [scholarly via search: a 2014 paper];
  - "expected to last another 100 years" [institutional: NASA Earth Observatory 2004, read].
  
  Print: "Scientists expect the soft parts to be gone within a century or so; its hard core may survive for centuries."

### B6. Life arrives (a timeline for a drawing)
- 1964: first insects detected (flying, wind-borne) [Wikipedia-only].
- **Spring 1965: first vascular plant, sea rocket (*Cakile arctica*)**, on the northern shore [Wikipedia-only, citing the Surtsey Research Society page "Colonization of the Land"].
- 1967: first mosses (*Funaria hygrometrica*, *Bryum argenteum*) [scholarly via Wikipedia: Ingimundardóttir et al., *Biogeosciences* 2014].
- 1970: first lichens on the lava [scholarly via Wikipedia].
- **1970: first nesting birds, fulmar (*Fulmarus glacialis*) and black guillemot (*Cepphus grylle*)**, "three years after the eruptions ended" [Wikipedia-only, citing Petersen, Surtsey Research Society 2007].
- 1974: half of a grass tussock washed ashore held 663 land invertebrates, mostly mites and springtails, most of them alive [Wikipedia-only, citing Ólafsson 1978].
- 1983: seals breeding [Wikipedia-only]. 1984: gull colony; gulls proved the great drivers of plant colonisation [Wikipedia-only].
- **1993: first earthworm**, found in a soil sample and probably carried from Heimaey by a bird. The next year none were found [Wikipedia-only, citing Sigurðardóttir 2000].
- 1998: slugs; first bush, tea-leaved willow (*Salix phylicifolia*) [Wikipedia-only].
- 2004: first puffin nests. 2008: raven's nest, the 14th breeding bird species. 2009: golden plover with four eggs [Wikipedia-only].
- **Plant counts (give the year every time)**:
  - 20 species in the first 20 years, 10 established [Wikipedia-only].
  - 69 species by 2008, about 30 established (mainland Iceland has about 490) [Wikipedia-only].
  - **74 vascular species recorded in all by 2015, 64 alive that year** [scholarly via search: *Surtsey Research* 15 (2022) 9–29, "Vascular plant colonisation"].
  - **"In 2019 the 75th species … was detected"; 62 present** [scholarly via search: *Surtsey Research* 14 (2020) 115–130].
  - Since 2007 there has been a net loss of species [via search].
  
  Print "by 2019, 75 kinds of flowering plants and ferns had been found there" with the year.

### B7. People who broke the rules
- **The tomato**: found in **1969** by the botanist Ágúst Bjarnason, growing from human excrement, and pulled up. He kept quiet about it for decades and told the story in **2014** [press/enthusiast via search: Mental Floss, nowiknow.com; the 2014 interview itself not found]. Wikipedia: "An improperly managed human defecation resulted in a tomato plant taking root, which was also destroyed" [Wikipedia-only, no source]. It was **not** "boy-scientists": the brief's "boy-scientists' tomato" seems to merge this with the next story.
- **The potatoes**: "some boys who sneaked over from Heimaey by rowboat planted potatoes, which were promptly dug up once discovered" [Wikipedia-only, unsourced, "it is believed"]. Treat as legend unless a source is found.

### B8. Myth check, Story B
- "The cook saw it at 7.15 a.m.": the time zone is uncertain (B1). Names unconfirmed.
- "Surtsey rose from the sea on 14 November": it was first *seen* on 14 Nov; it began earlier underwater; "by the next day" an island existed (NASA EO).
- "French journalists claimed it for France": a joke, not a claim.
- "No human has ever interfered": false (tomato, potatoes, the hut, boot tracks).
- "It will vanish soon": forecasts range from about 2100 to "many centuries" (B5).
- "Scientists stripped off and checked for seeds": the checks are real [Wikipedia-only]; any detail beyond that is unverified.

### B9. Five tests, Story B
(1) Two sentences: yes. (2) Physical reaction: yes: smoke rising from an empty sea; journalists running from explosions; the first green seedling on black sand; the illicit tomato (a laugh). (3) Beyond page one: yes: the vanishing sister islands, the shrinking map, the arrivals of life year by year, the boot tracks. (4) Real document: weak. The primary reports (Þórarinsson's Surtsey Research Progress Reports, 1965–67) are Icelandic works in copyright (he died in 1983); no PD document. The paper's own timeline and map can carry it. (5) Evergreen: yes if every count carries its year.

Retelling: "Early one November morning in 1963 the cook on an Icelandic fishing boat saw black smoke rising from an empty sea, and within a day there was a new island, which kept erupting for three and a half years and was named after the fire giant who will burn the world at its end. Scientists closed it to everyone else so they could watch life start from nothing: a sea rocket seedling on the black sand in 1965, the first nesting birds in 1970, the first earthworm in 1993. And when a tomato plant sprouted where a scientist had relieved himself, it was pulled up."

### B10. Pictures, Story B (ranked)
1. **Drawing (best)**: Surtsey's outline in 1967 against 2007 (or later), from the survey maps in Vésteinsson 2009 (Surtsey Research Progress Report XII, Fig. 11) or the Surtsey Research Society, with the vanished Syrtlingur and Jólnir in dotted outline and a small bar chart of area (2.7 km² in 1967 to 1.3 km² by 2012/2018). Add a timeline of arrivals (1965 sea rocket, 1967 mosses, 1970 fulmar and black guillemot, 1970 lichens, 1983 seals, 1984 gulls, 1993 earthworm, 1998 willow, 2004 puffins, 2008 raven, 2019 75th plant). A Commons map, `File:Topographic map of Surtsey-fr.svg`, exists (licence page not read) and could serve as a base if its licence allows.
2. **iNaturalist obs. 801431** (SEEN), John Hibbard, 15 Jul 2014, Hornstrandir, NW Iceland (66.299 N 22.962 W): sea rocket in flower, with clusters of pale lilac-white four-petalled flowers and fleshy lobed leaves, growing out of black volcanic sand among blue-green blades of a coarse grass. Item https://www.inaturalist.org/observations/801431 ; largest https://inaturalist-open-data.s3.amazonaws.com/photos/1009338/original.JPG (**2048 × 2048**); licence **cc-by**, credit "John Hibbard / iNaturalist". It shows exactly what Surtsey's first plant looks like, but **caption it as photographed elsewhere in Iceland**. A second frame, photo 1009339, is in the same observation.
2b. **iNaturalist obs. 133353495** (SEEN), Attila Oláh, 4 Jul 2022, at 63.4057 N 20.2776 W, which is **on Heimaey**, the inhabited Westman island about 20 km from Surtsey: a sprawling sea rocket with small white flowers on dark sand, among grass blades and dry debris. Item https://www.inaturalist.org/observations/133353495 ; largest https://inaturalist-open-data.s3.amazonaws.com/photos/227134196/original.jpeg (**2048 × 1536**); **cc-by**, credit "Attila Oláh / iNaturalist". A less attractive picture than No. 2, but the place is closer to the story.
3. **iNaturalist obs. 170151037** (SEEN): a black guillemot (black bird, white wing patch, bright red feet, bill open showing a red gape) on lichen-crusted rock, with green behind and fine rain. 29 Jun 2023, Flatey. Item https://www.inaturalist.org/observations/170151037 ; largest https://inaturalist-open-data.s3.amazonaws.com/photos/295071623/original.jpeg (**2048 × 1365**); **cc0**. Caption: one of Surtsey's first two nesting species (1970), photographed elsewhere.
4. **iNaturalist obs. 127379079** (SEEN, zoomed), Attila Oláh, 4 Jul 2022, Heimaey, Vestmannaeyjar (63.3987 N 20.2918 W): a white fulmar sitting in a hollow of a dark, lichen-spotted volcanic cliff, with white flowers on the cliff top. The bird is small in the frame; zoomed, a white seabird with a dark eye patch and a stout pale bill, consistent with the research-grade fulmar ID. Item https://www.inaturalist.org/observations/127379079 ; largest https://inaturalist-open-data.s3.amazonaws.com/photos/216246923/original.jpg (**2048 × 1365**); **cc-by**.
5. Commons, NOT SEEN, licence pages not read:
   - `File:Surtsey eruption 1963.jpg` (Wikipedia infobox: "Surtsey, sixteen days after the onset of the eruption"). Commons mirrors say 30 Nov 1963, "Image: Howell Williams. Image source: NOAA", tagged public domain as NOAA work, original NGDC slide set 28, slide 580 [via search]. **Licence doubt**: Howell Williams (1898–1980) was a University of California, Berkeley, volcanologist, not a federal employee, so "NOAA image = PD" may not hold. Check the NOAA slide-set notes.
   - `File:Surtsey eruption 2.jpg` ("Surtsey's ash column rises over the forming island"; NOAA, 1963 per mirrors).
   - `File:Surtsey craters.jpg` (1999), `File:Surtsey from plane, 1999.jpg`, `File:North Spit of Surtsey Jan 2009.jpg`, `File:Surtsey Island1.jpg` (2007).
   
   US Navy photographs of the eruption were not found anywhere.
6. **Excluded**:
   - NASA Earth Observatory "The Infant Island of Surtsey, Iceland" (Image of the Day, 21 May 2004; IKONOS, 12 June 2001; https://science.nasa.gov/earth/earth-observatory/the-infant-island-of-surtsey-iceland-4499/): "© All Rights Reserved … data copyright GeoEye", **not usable**.
   - The only iNaturalist photos taken *on* Surtsey (Matthías Alfreðsson, July 2014: fulmar, sea sandwort, sea campion, oysterplant, gulls, snow bunting) are **CC BY-NC-SA / CC BY-NC**, **not allowed**. The editor could ask him for permission; they would be the only genuine on-island pictures (obs. 794839 and others, https://www.inaturalist.org/observations/794839).

---

## STORY C (shorter): Hekla, the "gateway to hell"

### C1. The mountain and its eruptions
- Height 1,491 m, after the 1947–48 eruption (1,447 m before, peak 1,503 m during) [Wikipedia-only]. The name means a short hooded cloak; an early Latin name is "Mons Casule" [Wikipedia-only].
- **Eruptions** (dates from Wikipedia unless stated; check against the Smithsonian GVP or the Icelandic Met Office before printing a table):
  - **1104** (H1): the first recorded. Wikipedia: "probably in the autumn", over 250 years after the previous one; tephra over 55,000 km², over half of Iceland. Farms in Þjórsárdalur (15 km), Hrunamannaafrétt and by Hvítárvatn were abandoned, including Stöng (a replica longhouse stands today) [Wikipedia-only; some recent research dates the end of Þjórsárdalur later, so hedge]. No source I read gives an exact day for 1104.
  - 1158; 1206; 1222.
  - 1300–01: over 500 deaths that winter in Skagafjörður.
  - 1341: livestock deaths.
  - 1389; 1510 (a man killed in Landsveit); 1597; 1636–37; 1693; 1766–68 (from about 3.30 a.m. on 5 April 1766).
  - 1845–46: from 2 Sept 1845; ash fell on Orkney.
  - **1947–48**: 29 March 1947 at 6.41 a.m. to 21 April 1948; plume to 30 km by 7.08 a.m.; ash reached Helsinki 51 hours later.
  - **1970**: 5 May to 5 July.
  - **1980–81**: 17–20 August 1980, plus a short phase in 1981.
  - **1991**: 17 January to 11 March.
  - **2000**: 26 February (18.18) to 8 March; a NASA DC-8 flew through the plume by accident.
  - No eruption since 2000, as of late 2026 [Wikipedia-only].
- The 1805 English *Travels* gives the annals' view: the first known eruption was "between the years 1004 and 1106"; "twenty-two eruptions" counted; "the last overflow of its crater was in the year 1693" [primary, PD]. The book was written before the 1766–68 eruption.

### C2. "Gateway to hell": what the old texts actually say
- **The King's Mirror** (*Konungs skuggsjá*, Norwegian, about 1250; L. M. Larson's English translation 1917, **PD**: published before 1931, translator died 1938). It does **not** name Hekla but speaks of Iceland's fire. Chapter XIII, "The Wonders of Iceland": the fire "feeds upon stone and hard rock … never is rock or stone so hard but that this fire will melt it like wax and then burn it like fat oil … Now since this fire feeds on dead things only and rejects everything that other fires devour, it must surely be said that it is a dead fire; and it seems most likely that it is the fire of hell, for in hell all things are dead." Chapter XIV: "I have no doubt that there are places of torment in Iceland … since we hear exactly the same things about the tortures of hell as those which one can see on the island called Iceland: for there are vast and boundless fire, overpowering frost and glaciers, boiling springs, and violent ice-cold streams." [primary, PD; Larson pp. 126–131, archive.org `kingsmirrorspecu00konuuoft`] The best quotable "hell" text found.
- **Herbert of Clairvaux**, *Liber miraculorum* (about 1178–80). Wikipedia quotes the following, citing Sigurður Þórarinsson, *Hekla: A Notorious Volcano* (1970), p. 5. That English is therefore Þórarinsson's translation and **in copyright**: "The renowned fiery cauldron of Sicily, which men call Hell's chimney ... that cauldron is affirmed to be like a small furnace compared to this enormous inferno", and says the text does not name Hekla. **I could not find this passage** in Migne's *Patrologia Latina* 185 (both parts searched for Islandia, Sicilia, incendium, olla, Vulcanus, infernus). Herbert's three books printed there have Norway chapters (St Olaf) but no Iceland fire. The passage is probably only in the critical edition (Legendre, *Corpus Christianorum Continuatio Mediaevalis* 277, 2005, in copyright) or in a manuscript. **Do not quote the English until the Latin is found.** The Florilegium article "Hell as a Geological Construct" (journals.lib.unb.ca, not requested) probably gives it.
- **Benedeit's *Voyage of St Brendan*** (Anglo-Norman, about 1120). Wikipedia: it "mentions Hekla as the prison of Judas". **Doubtful**: in the Brendan legend Judas sits on a rock in the sea, and the fiery island of smiths is a separate episode. Modern scholars (Selmer) only *suggested* the fiery mountain might be Hekla [scholarly via search]. Treat "Brendan saw Hekla" as a modern guess.
- **Flateyjarbók annal**: during the 1341 eruption people saw "large and small birds flying in the mountain's fire which were taken to be souls" [Wikipedia-only; the annal is PD but its text was not read].
- **Caspar Peucer** (16th century): the gates of hell in "the bottomless abyss of Hekla Fell" [Wikipedia-only, source not given].
- Legend that witches gather on Hekla at Easter [Wikipedia-only]. The Swedish curse "Dra åt Häcklefjäll!" ("go to Hekla", that is, go to hell) was **not confirmed** by search.
- **Ortelius's map *Islandia*** (Theatrum, Additamentum IV, 1590; Wikipedia's file says 1585) shows Hekla erupting with a Latin legend that Wikipedia translates "perpetually condemned to storms and snow, vomits stones under terrible noise". **Check the Latin on the map itself**: if it reads "aestibus" (as usually quoted, "Hekla perpetuis damnata aestibus et nivibus horrendo boatu lapides evomit"), *aestus* means heat or surging, not storms. Then the translation should be "condemned to everlasting fire [or heat] and snow, with a horrible roar it spews out stones" [our translation, conditional]. Not seen.
- **Local belief, 1750** (Eggert Ólafsson & Bjarni Pálsson, *Travels in Iceland*, English 1805) [primary, PD]: their host at Selsund said people thought it rash to examine the mountain, that the summit had "boiling springs, and large craters which continually propelled smoke and fire", and "that Hecla was provided with a guard of black and singular birds of the conformation of the raven, armed with beaks of iron, with which they gave a very unpleasant reception to those who had the temerity to climb the mountain". The guide "begged to be excused … under the pretence that he had a violent head-ach".

### C3. The first recorded ascent, 1750
- Eggert Ólafsson (1726–1768) and Bjarni Pálsson climbed from the west. The text, OCR corrected [primary, PD: *Travels in Iceland* 1805, pp. 137–139]: "It was on the night of the 19th June that we ascended the mountain … After a fatiguing journey up to our knees in snow, we at midnight reached the summit of mount Hecla. A perfect silence prevailed; and we could perceive nothing but ice, and neither fissures, streams of water, boiling springs, smoke, nor fire. It was as light as at noon-day, so that we had a view of an immense extent." They came down by a ravine they took to be the lava channel of 1300 and "found that he [the guide] had got rid of his head-ach; he expressed his surprise at seeing us return safe."
  - The **year (1750)** is not in this English passage. Wikipedia's infobox has "20 June 1750"; the 1805 text puts the climb on the night of 19–20 June. Check the Danish *Reise igiennem Island* (1772; archive.org `vicelavmandegge00plgoog`) for the year and the date.
- **Von Troil's false "first"**: in Letter I, first printed in the Uppsala newspapers in 1773, Uno von Troil, travelling with Joseph Banks and Daniel Solander in 1772, wrote that they "had at last the pleasure of being the first who ever reached the summit of this celebrated volcano. The cause that no one has been there before, is partly founded in superstition, and partly in the extreme difficulty of the ascent". They climbed on "the 2[4?]th of September 1772" (the OCR is unclear), found the summit snow-free in a patch where a thermometer read 24 °F in the air and 153 °F on the ground, and judged Hekla "something above five thousand feet high" [primary, PD: von Troil 1780]. **They were 22 years behind Eggert and Bjarni.** A nice myth-check sidebar.
  - **Date problem**: Letter I says the bishop of Skálholt had written that flames came from Hekla "in the night between the 5th and 6th of September, the day before our arrival", which seems to put them near Hekla in early September. The later letter on Hekla describes the mountain "on the 2[?]th of September 1772" (OCR "2qth"). Secondary sources usually give 24 September 1772. Read the page image before printing a day.

### C4. Myth check, Story C
- "Medieval Icelanders called Hekla the gateway to hell": the hell idea is in a Norwegian text (King's Mirror, Iceland's fire in general) and in foreign Cistercian writing (Herbert, unverified). No Icelandic medieval text calling it "gateway to hell" was found. Say "medieval Europe believed".
- "Herbert of Clairvaux named Hekla": no (even Wikipedia says so), and his text is unverified.
- "Brendan saw Hekla" or "Judas is imprisoned in Hekla": modern conjecture or garble.
- "Banks's party were the first up Hekla" (von Troil): false; Eggert and Bjarni climbed it in 1750.
- "Hekla erupted in 1783 and caused the haze" (Franklin): false.

### C5. Five tests, Story C
(1) Two sentences: yes. (2) Physical reaction: yes: wonder and a smile (iron-beaked ravens, the guide's convenient headache, the midnight summit in daylight). (3) Beyond page one: enough for a half page or sidebar, not more. (4) Real document: yes: the King's Mirror (1917 translation, PD) and the 1805 *Travels* (PD), and Ortelius's map if a scan is obtained. (5) Evergreen: yes. It is best as a sidebar to Laki (Franklin blamed Hekla).

Retelling: "For centuries Europe believed that Iceland's fires were the mouth of hell, and the farmers below Hekla said black ravens with iron beaks guarded its summit. On a June night in 1750 two young Icelanders climbed it anyway, waded up to their knees in snow, and reached the top at midnight in broad daylight, to find nothing but ice and silence."

### C6. Pictures, Story C (none seen)
1. **Drawing (best)**: Hekla's eruptions 1104–2000 as a timeline (bars for duration, sized by VEI), with the gaps (1104 after more than 250 years; 1845 to 1947 the longest gap since) and the four recent eruptions about ten years apart (1970, 1980, 1991, 2000). Check the data against the GVP or the Icelandic Met Office first.
2. Commons, NOT SEEN, licence pages not read: `File:Hekla (A. Ortelius) Detail from map of Iceland 1585.jpg` (old map; PD by age; the faithful-reproduction rule applies) and `File:Olaus Magnus - On Strange Properties of Some Mountains.jpg` (woodcut, *Historia de gentibus septentrionalibus*, 1555; PD by age). The Ortelius detail would make a fine picture if a large scan is obtained, and it would let the editor transcribe the Latin.
3. Commons, NOT SEEN: `File:Hecla from Westman Islands rcgl.jpg` (about 1851; creator unknown) and `File:Iceland - Approaching Hekla.jpg` (about 1893; creator unknown). Both need a creator and death date before use.
4. archive.org plates, NOT SEEN (record only; /download/ not used): the 1805 *Travels in Iceland* plate "Mount Hecla, to face p. 139" (`travelsiniceland00egge`; PD) and the copper plates of the Danish *Reise igiennem Island* (1772; `vicelavmandegge00plgoog`, `ViceLavmandEgger000099709v1EggeReyk`).
- Gaimard's *Voyage en Islande et au Groënland* atlas lithographs were not searched (no allowed host has them); exact File: names unknown.

---

## Blocked
- **nhess.copernicus.org** (WebFetch: host outside the allowed network): https://nhess.copernicus.org/articles/24/2971/2024/ . Would have given the exact Laki population and excess-mortality figures, causes of death and livestock losses. Importance **2** (search snippets supplied the key numbers).
- **www.surtsey.is** (WebFetch: outside the allowed network): https://www.surtsey.is/pp_ens/biola_1.htm . Would have given first plants, birds and earthworm, area by year and the latest species counts. Importance **2**.
- **www.ngdc.noaa.gov** (not refused; one try, HTTP 404): https://www.ngdc.noaa.gov/seg/hazard/slideset/28/28_580_slide.shtml . Would have given the credit and licence of the 1963 Surtsey eruption photograph. Importance **2**.
- **en.wikipedia.org**: 404 for title "Jón_Steingrímsson" (wrong title, not a rate limit). Importance 1.
- **Met API** /public/collection/v1/search: 410, retired. v1.1 found nothing relevant. Importance 1.
- Not requested (forbidden by the brief, or off the allowlist), each worth a person's visit:
  - commons.wikimedia.org: all the File: names above.
  - whc.unesco.org/en/list/1267 (Surtsey WHS).
  - earthobservatory.nasa.gov (now mirrored on science.nasa.gov, read).
  - english.surtsey.is/?p=1394 ("The Surtsey Eruption 1963–1967").
  - safnahus.vestmannaeyjar.is/page/surtsey-eruption_977 (Westman Islands museum).
  - timarit.is/page/5275962 (*Saga* 1984, the relocation plan).
  - founders.archives.gov (Franklin's paper; Smyth used instead).
  - volcano.si.edu (GVP: Hekla and Grímsvötn eruption lists).
  - journals.lib.unb.ca ("Hell as a Geological Construct", *Florilegium*: Herbert and Brendan).
  - en.wikisource.org ("Icelandic volcanoes, 1783-4: contemporary reports").
  - Gateway to Astronaut Photography (eol.jsc.nasa.gov) for an ISS view of the Laki craters or Surtsey.
  
  archive.org /download/ links for book plates were deliberately not used.

## Open questions
1. **Hekla's medieval "hell" text**: find Herbert of Clairvaux's Latin (Legendre's CCCM 277 edition or the *Florilegium* article). Until then, print only the King's Mirror.
2. **Surtsey pictures**: someone must open the Commons and NOAA files, settle whether the Howell Williams photo is really public domain, and measure them. Or ask Matthías Alfreðsson for permission to use his 2014 on-island photos (currently NC).
3. Surtsey's discovery: the names of the cook and the captain of *Ísleifur II*; whether "7.15" was local time or GMT (Iceland was, I believe, GMT−1 in winter until 1968); the exact day the island broke the surface. All in Þórarinsson, Surtsey Research Progress Report I (1965).
4. Surtsey now: the latest official area (after 2018) and plant count (after 2019); the "boot tracks" paper (2022); the 2014 source of the tomato story.
5. Laki: the number of craters (about 140?) and the lava area (about 600 km²?) from Thordarson & Self 1993; the livestock percentages (80/50/50) from a scholarly source; the NHESS 2024 population figures checked in the paper itself.
6. The Danish relocation: read the *Saga* 1984 article (author, exact numbers); check the relief, the bishopric move and the end of the trade monopoly before mentioning them.
7. Europe: a published first-sighting table (Grattan et al. 2005 Fig. 1; Kleemann 2023 map, and whether Kleemann is CC BY); the Schmidt et al. 2011 *PNAS* figure; whether July 1783 really was "the hottest on record"; the source of "28 days of frost" (White's journal?).
8. Hekla: the year and date of the 1750 ascent in the Danish *Reise* (1772); von Troil's day (24 September 1772?); the Latin legend on Ortelius's map (aestibus = heat).
9. Editor's decision: Laki has by far the strongest document (Jón's own account, PD, with our translations). Laki and Hekla share a hook (Franklin blamed Hekla); Laki and Surtsey share another (the vanished island of 1783). Surtsey lacks a usable picture of the eruption unless the Commons or NOAA files clear.
