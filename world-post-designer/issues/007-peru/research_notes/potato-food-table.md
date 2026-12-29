# Issue 007 Peru: the potato (feature page) and THE TABLE (page 14). Chuño, how many kinds, the potato's journey, the Potato Park, causa and ceviche, the guinea pig at the Last Supper

**Tags**
- [primary] the document itself
- [institutional] museum, university, government, UN agency (FAO), CGIAR centre (CIP), NASA, national library
- [scholarly] a peer-reviewed paper or an academic book
- [press]
- [Wikipedia-only]
- [enthusiast/unverified]
- Suffix "via search": seen only in a search-engine snippet or summary; the page was not opened.
- Suffix "via WebFetch": read through WebFetch. My one WebFetch attempt failed, so no fact here rests on WebFetch.
- [from memory]: my own background knowledge, not checked in this session. Do not print it without a check.
- "[our translation]": my translation of a public-domain Spanish or Latin original, which is given beside it.

Where sources disagree, both are given. Researcher C.

**Files**
- Downloads (untrusted data) are in /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/C/. The request log is reqlog.txt in that folder.
- Scripts: /tmp/claude-0/s/504754327388/scratchpad/issue007/scripts/C_get.sh (one logged request, then a 3-second pause) and C_html2txt.py.
- Reused without new requests: round one's Gutenberg text of Cieza (/tmp/claude-0/s/504754327388/scratchpad/issue006/dl-F/cieza_pg48770.txt) and its notes on the Met's Moche potato bottle (Met 308533).

## Method and limits

**Read directly (full text or the page itself)**
- **Pedro de Cieza de León, *Crónica del Perú*, part 1 (Seville, 1553).** Read in Markham's English, *The Travels of Pedro de Cieza de León* (Hakluyt Society, 1864), Gutenberg #48770, from round one's copy: ch. XL (Quito: the potato "as tender as a cooked chestnut"), ch. XCIX (the Collao: chuño and Potosí), and Markham's notes 485 and 486. Public domain.
- **Bernabé Cobo, *Historia del Nuevo Mundo* (finished 1653; first printed Seville, Sociedad de Bibliófilos Andaluces, 1890, ed. Marcos Jiménez de la Espada), vol. I, book IV, ch. XIII "De las Papas", pp. 360–362.** archive.org `historiadelnuev00cobogoog` (OCR). Public domain: Cobo died 1657 and Jiménez de la Espada in 1898.
- **José de Acosta, *Historia natural y moral de las Indias* (Seville, 1590), in Edward Grimston's English of 1604, ed. Markham (Hakluyt Society, 1880), vol. I, book IV, ch. XVII, pp. 233–234, and book III, p. 166.** archive.org `naturalmoralhist60acosrich` (OCR). Public domain.
- **John Gerard, *The Herball, or Generall Historie of Plantes* (London, 1597), book II, ch. 334 "Of Potatoes" (the sweet potato) and ch. 335 "Of Potatoes of Virginia", pp. 780–782.**
  - Seen as page images: two Wellcome copies, b30330944_0001 (copy 1, intact) and b30330944_0002 (copy 2; the foot of p. 781 is torn away).
  - Text read in the OCR of the Getty copy, archive.org `herballorgeneral00gera_2`.
  - Wellcome licence: Public Domain Mark.
- **Carolus Clusius, *Rariorum plantarum historia* (Antwerp, Plantin/Moretus, 1601), book IV, ch. LII "Arachidna Theoph. forte; Papas Peruanorum", pp. lxxix–lxxx.** Wellcome b11143277, page images only (no OCR). Licence: Public Domain Mark.
- **Redcliffe N. Salaman, *The History and Social Influence of the Potato* (Cambridge, 1949).** archive.org `dli.ernet.469972` (OCR). Read for the Seville hospital record, Clusius, Gerard and Parmentier.
  - Copyright: Salaman died in 1955, so the book is public domain in life + 70 countries from 2026. In the US it is probably protected until the end of 2044 (published 1949, copyright restored). **Paraphrase only.**
- **Manuel Atanasio Fuentes, *Lima; or, Sketches of the Capital of Peru* (London: Trübner, and Paris: Didot, 1866).** archive.org `limaorsketchesof00fuen` (OCR, Library of Congress copy): national dishes, picantes, seviche, chupe, chicha. Public domain: Fuentes died in 1889, and the English was published in 1866.
- **Juana Manuela Gorriti, *Cocina ecléctica* (Buenos Aires, 1890).** Read only in a modern transcription uploaded to archive.org by a private user: `cocina-eclectica-juana-manuela-gorriti`, a 676 KB PDF with no date and no source named. The recipes for SEVICHE and CAUSA were read there.
  - The 1890 text is public domain (Gorriti died in 1892).
  - This transcription has lost the contributors' signatures, and its wording is [enthusiast/unverified]. Check it against an 1890 scan before print.
- **CIP (International Potato Center, Lima), cipotato.org:**
  - "Potato Facts and Figures" (published 21 Sep 2017, modified 2 Nov 2017);
  - genebank pages /genebankcip/potato/ and /genebankcip/potato-cultivated/ (undated);
  - blog "Finding new markets for a pre-Columbian potato product in Peru" (14 Dec 2017);
  - press release "Indicators show potatoes can grow on Mars" (8 Mar 2017);
  - the Open Access page;
  - fact sheet "CIP and its work in Peru and the world" (PDF, May 2019).
- **FAO, www.fao.org:**
  - *International Year of the Potato 2008* brochure, ch. "The potato" (i0500e02.pdf; the PDF was made in Feb 2009);
  - newsroom story "The potato's travel through ages and continents" (30 May 2024);
  - International Treaty (Plant Treaty) news, "International Treaty celebrates International Potato Day in Potato Park" (2 June 2025);
  - *Traditional High Andean Cuisine: Allin Mikuy / Sumak Mikuy* (FAO, 2013, i1466e.pdf): its glossary and its huancaína recipe.
- **Peru's agriculture ministry (MIDAGRI), gob.pe:** press note "El Perú es el primer productor de papa en América Latina…" (29 May 2023).
- **NASA Image Library:** a search for "potato"; KSC-95pc1197 (the 1995 potato harvest), PIA21908 (Axomama crater on Ceres), and the captions of the MSFC Astroculture images 9804669 and 9804670.
- **Wellcome catalogue and IIIF:**
  - searches for "potato" (pictures), "Solanum tuberosum", Clusius, and Peru/Lima (pictures);
  - work nwqtpa46 (John Leech, *Dr Jenner and the Potato*).

**Requests:** 60 curl requests (log in reqlog.txt), 13 web searches (one over the budget of about 12), and 1 failed WebFetch.
- Refused: www.pnas.org (proxy 403, connect_rejected) and www5.kb.dk (proxy 502: allowed, but the host was unreachable).
- No 429s.
- One gob.pe PDF (MINAM's *Recetario costeño*) had no text layer, so it was not used.

**Not read:**
- the Spooner 2005 paper at pnas.org (blocked);
- the Guaman Poma website (unreachable);
- Hawkes and Francisco-Ortega 1993 (via search only);
- the late-blight papers (via search only);
- UNESCO's ceviche listing (not searched; from memory);
- any 1890 scan of Gorriti;
- any old printed recipe for causa, huancaína or ají de gallina other than Gorriti's.

---

## 1. CHUÑO: THE POTATO THEY FREEZE-DRIED, AND THE SPANIARDS WHO WENT HOME RICH ON IT (warmth; a laugh; wonder). Feature page lead

### 1.1 The teaser "The potato": checked
Issue 006 printed: "The potato was first grown in Peru, a genetic study concluded in 2005. In the high Collao, Cieza wrote, people dried theirs in the sun to keep from one harvest to the next, and Spaniards went home rich 'by merely taking these chuñus to sell at the mines of Potosi'."

- **The 2005 study.**
  - Spooner, McLean, Ramsay, Waugh and Bryan, "A single domestication for potato based on multilocus amplified fragment length polymorphism genotyping", *PNAS* 102:41 (2005), 14694–14699. The abstract says "our data support a monophyletic origin of the landrace cultivars from the northern component of this complex in Peru, rather than from multiple independent origins" [scholarly; abstract read by round one through PubMed].
  - pnas.org was **blocked** this round (see Blocked), so the abstract was not re-read at source.
  - **The teaser stands**, with one nuance. "First grown in Peru" fits the abstract. The study points to the wild species of *southern* Peru [scholarly via round one's reading], while CIP puts the "primary center of origin and diversity" on the Collao plateau and the Titicaca basin, "corresponding to the territories of Peru and Bolivia" [institutional: https://cipotato.org/genebankcip/potato/, read].
- **Cieza.** The quotation is **exact**, in Markham's translation of 1864, ch. XCIX [primary, PD; Gutenberg #48770, read locally]:

  > "Their principal food is potatoes, which are like earth nuts, as I have before declared in this history. They dry these potatoes in the sun, and keep them from one harvest to another. After they are dried they call these potatoes *chuñus*, and they are highly esteemed and valued among them. They have no water in channels for irrigating the fields, as in many other parts of this kingdom, so that, if the natural supply of water required for the crops fails, they would suffer from famine and want if they had not this store of dried potatoes. Many Spaniards have enriched themselves and returned prosperous to Spain by merely taking these *chuñus* to sell at the mines of Potosi."

  "In the high Collao" is fair: Cieza's chapter is on the Collao, the cold high plain round Lake Titicaca. "Dried theirs in the sun to keep from one harvest to the next" matches "dry these potatoes in the sun, and keep them from one harvest to another". **No correction needed.**
- **A second witness to the Potosí trade.** Acosta, 1590, in Grimston's English of 1604, book IV, ch. XVII [primary, PD; Hakluyt 1880, vol. I, pp. 233–234]:

  > "They gather this Papas, and dry it well in the Sunne, then beating it they make that which they call Chunu, which keeps many daies, and serves for bread. In this realme there is great trafficke of Chunu, the which they carry to the mines of Potosi; they likewise eat of these Papas boyled or roasted."

  In book III (p. 166), on the Collao: "This roote is the Indians foode; for drying it, and making it cleane, they make that which they call chunu, which is the bread and nourishment of those Provinces."
- **Cieza on the potato itself**, ch. XL (Quito) [primary, PD]: "One is called potatoe, and is a kind of earth nut, which, after it has been boiled, is as tender as a cooked chestnut, but it has no more skin than a truffle, and it grows under the earth in the same way. This root produces a plant exactly like a poppy."
- **Clusius read this very passage of Cieza in Europe.** On p. lxxx of his 1601 *Historia* he writes "Ceterum non dubium est, quin sit ea Planta, quam Petrus Cieça cap. XL. Primae partis Chronici sui describit Hispanico sermone: ego Latino sic reddebam" ("there is no doubt that this is the plant which Pedro Cieza describes in Spanish in chapter XL of the first part of his Chronicle; I have put it into Latin thus") [our translation]. He then gives Cieza's passage in Latin, including the word "Chuno" [primary, PD; read on the Wellcome page image, cropped and enlarged].

### 1.2 How chuño, tunta and moraya are made, and how long they keep

**Cobo, 1653 (first printed 1890): the fullest early account** [primary, PD; vol. I, pp. 361–362, OCR]. The OCR misreads "Chuñu" as "CAuñu" and "CAuftu"; I give it as Chuñu below.

> Original: "…se secan para guardar de dos maneras: la una es secándolas al sol, las cuales ni son de mucha dura ni quedan tan duras y curadas como las segundas, que secan desta manera. El tiempo de la cosecha de las Papas es por los meses de Mayo y Junio, cuando en las tierras que se dan comienza el rigor de los fríos y hielos; pues, en cogiéndolas, las tienden en el suelo, donde les dé de día el sol y de noche los hielos, y al cabo de doce ó quince días se ponen algo arrugadas, pero todavía muy aguanosas; entonces, para exprimirles toda el agua que en sí tienen, las pisan muy bien y las dejan al sol y al hielo por otros quince ó veinte días, con que quedan tan secas y livianas como un corcho, muy densas, empedernidas y tan encogidas, que de cuatro ó cinco hanegas de Papas verdes no sale más de una de Chuñu (así llaman á estas Papas después de secas deste modo). Es de tanta dura el Chuñu, que aunque se guarde muchos años, no se pudre ni corrompe y los indios lo comen cocido en lugar de pan; y es tan general este mantenimiento del Chuñu, que en las provincias del Collao no comen los indios otro género de pan más que éste."

> [our translation] "…they are dried for keeping in two ways. One is drying them in the sun; these do not keep long, nor do they end up as hard and cured as the second kind, which are dried in this way. The potato harvest falls in May and June, when the hard cold and frosts begin in the lands where they grow. As they gather them, they spread them on the ground, where the sun reaches them by day and the frost by night. After twelve or fifteen days they are somewhat wrinkled, but still very watery. Then, to squeeze out all the water in them, they tread them well and leave them to the sun and frost for another fifteen or twenty days, after which they are as dry and light as a cork, very dense [OCR: "densas"; check the page], hardened like stone, and so shrunken that four or five fanegas of fresh potatoes give no more than one of chuñu (that is what they call these potatoes when dried in this way). Chuñu keeps so well that, though it be stored for many years, it neither rots nor spoils, and the Indians eat it boiled instead of bread. This food is so general that in the provinces of the Collao the Indians eat no other kind of bread."

**Moraya (white chuño) in Cobo** [primary, PD]:

> Original: "Para los caciques y gente regalada se hace una suerte de Chuñu más delicado y de estima, el cual se hace de las Papas blancas desta manera: que después de secas al sol y al hielo, las tienen por dos meses metidas en agua, y luego las vuelven á secar al sol, con que quedan por dentro muy blancas. Llámase este Chuñu regalado Moray, y del, después de tostado y molido, sacan las mujeres españolas una harina más blanca y sutil que la de trigo, de la cual hacen almidón, bizcochuelos y todas las cosas de regalo que con almendras y azúcar se suelen hacer; y de las Papas verdes cocidas se hacen regaladísimos buñuelos."

> [our translation] "For the chiefs and people of refined taste a more delicate and prized chuño is made from white potatoes. After drying in the sun and frost, they are kept steeped in water for two months, then dried again in the sun, which leaves them very white inside. This choice chuño is called moray. From it, toasted and ground, the Spanish women make a flour whiter and finer than wheat flour, and from that they make starch, sponge cakes and all the dainties usually made with almonds and sugar. And from fresh boiled potatoes they make the most delicious fritters."

**The laugh in Cobo** (same chapter) [primary, PD]:
- "comida después de cenar una Papa verde y cruda, evita el ahito" [our translation: "a fresh raw potato eaten after supper prevents indigestion"].
- Boiled potatoes, "aplicadas muy calientes, majadas en forma de emplasto, valen contra el acerbo dolor de la gota" [our translation: "applied very hot, mashed into a poultice, are good against the bitter pain of gout"].
- Burnt chuño powder heals wounds.

**The modern method, from CIP** (tunta, Puno; blog of 14 Dec 2017) [institutional, read: https://cipotato.org/blog/new-markets-pre-columbian-potato/]:
- **The season.** Farmers harvest in May, at the end of the rainy season, and use the dry winter from June to August.
- **Frost.** They leave "covered piles of potatoes in the mountains to freeze every night for a week".
- **Water.** They soak them in water for 20 to 30 days, which washes out the bitter glycoalkaloids.
- **Sun.** They dry them in the sun for a week.
- **Trampling.** On taking the potatoes from rivers or lakes, farmers "traditionally step on them in bare feet to squeeze the water out and knock off the peels".
- **What CIP changed.** CIP taught farmers to twist the potatoes in netting instead, to dry them on tarps, and to wash them in chlorinated water.
- **Keeping.** Tunta "has a shelf life of at least five years".
- **Weight.** "six kilos of potato produces one kilo of tunta".
- **History.** CIP writes that the Incas moved tunta to areas threatened by famine and that it was a field ration for Inca soldiers [institutional; no primary source given].
- **Names.** *Tunta* in Aymara, *chuño blanco* in Spanish. A CIP document seen only in search adds *moraya* "in the Quechuan zones" [institutional via search].
- **Price, dated.** At Lima's Mistura festival (2017), Puno farmers sold tunta at 15 soles a kilo, against 7–8 soles at the Ilave market.

**FAO, 2013** (*Traditional High Andean Cuisine*, glossary) [institutional, read]: "Chuño, from the Quechua ch'uñu, means frozen, or to be more precise, freeze dried potato. Chuños are made using a pre-Incan process in which the potatoes are left in the freezing night, sunned throughout the day and then foot pressed to extract all water content. The entire process generally lasts about five days. The resulting chuños can then be stored almost indefinitely… There are two basic types of chuños, black and white, with the latter having been 'bleached' by exposing them to running water, traditionally in Andean streams." It also lists "Moraya" and "Tunta" as other names for white chuño.

**FAO, 2024** (newsroom) [institutional, read]: "Dehydrated potatoes, called chuño, are conserved for years and used as primary source of food during dry periods."

**FAO, 2008** [institutional, read]: in the Inca storehouses, "potato – especially a freeze-dried potato product called chuño – was one of the main food items, used to feed officials, soldiers and corvée labourers, and as an emergency stock after crop failures."

**How long chuño keeps: the sources disagree, so give the source.**

| Source | How long |
|---|---|
| Cobo, 1653 | "muchos años" (many years) |
| Acosta, 1590 | "many daies" |
| CIP, 2017 | tunta: at least five years |
| FAO, 2013 | "almost indefinitely" |
| FAO Unasylva no. 208 (2002), quoting a historical account | "up to six years" [institutional via search, not opened] |

Safe wording: "keeps for years".

**How long it takes to make: also disputed.**

| Source | Time |
|---|---|
| FAO, 2013 | "about five days" |
| CIP, 2017 (tunta) | about 6–7 weeks: a week of frost, 20–30 days in water, a week of sun |
| Cobo (black chuño) | about a month: 12–15 days, then 15–20 more |

The difference is real: white chuño (tunta) is soaked, black chuño is not. Markham's note of 1864 describes freezing in shallow pools [scholarly, PD; already in round one's notes].

### 1.3 Myth check
- **"NASA got freeze-drying from chuño."** Not found in anything read; leave it out. Chuño *is* freeze-dried food, and the paper can say so in its own words.
- **"Chuño keeps for ten (or twenty) years."** Not in any source read. Use "for years" or "at least five years (CIP)".
- **"The Incas measured time by how long a potato took to cook."** Round one found nothing for it. It **does** appear in FAO's 2008 brochure [institutional, read]: "time, for example, was measured by how long it took to cook a pot of potatoes". No primary source has been seen. Print only as "FAO says…", or leave out.
- **The Spaniards' fortunes.** Cieza's "many Spaniards" is his word alone, and no figures exist. Acosta confirms only that there was "great trafficke of Chunu" to Potosí.

### 1.4 Five tests
(1) Yes. (2) Wonder at frost used as a machine; a laugh at the conquistadors who got rich on dried potatoes rather than silver, and at Cobo's raw potato after supper. (3) Yes: Cobo's method, CIP's women of Puno at a Lima food fair, moraya sponge cakes. (4) Yes: Cieza 1553, Acosta 1590/1604 and Cobo 1653, all public domain. (5) Evergreen; the soles prices need their year (2017).

Retelling: For thousands of years Andean farmers have left their potatoes out on freezing nights, trodden the water out with bare feet and dried them in the sun, until they are "as dry and light as a cork" and keep for years. A Spaniard wrote in 1553 that some of his countrymen went home rich just by carrying these dried potatoes, chuño, to sell to the silver miners of Potosí.

---

## 2. HOW MANY KINDS OF POTATO: THE FRONT-PAGE STAT (checked)

The designer's stat says: "3,000+ kinds of potato, grown in the Andes, where the potato was first domesticated".

| Figure | What it counts | Source | Date | Tag |
|---|---|---|---|---|
| "más de 3 mil variedades de papa en el país" | varieties in Peru | MIDAGRI press note, https://www.gob.pe/institucion/midagri/noticias/769389-el-peru-es-el-primer-productor-de-papa-en-america-latina-y-el-sustento-de-mas-de-700-mil-familias | **29 May 2023** (round one guessed 2021: corrected) | [institutional, read] |
| "more than 4,000 varieties of native potatoes, mostly found in the Andes… over 180 wild potato species" | native varieties, mainly Andes | CIP "Potato Facts and Figures", https://cipotato.org/potato/potato-facts-and-figures/ | published 21 Sep 2017, modified 2 Nov 2017 | [institutional, read] |
| "the four recognized potato species and 5 000 potato varieties still grown in the Andes" | varieties, Andes | FAO, IYP 2008 brochure, https://www.fao.org/4/i0500e/i0500e02.pdf | 2008 (PDF Feb 2009) | [institutional, read] |
| "more than 4 000 species of potatoes, including wild potatoes, grow in the Andean region" | says "species", which is wrong for varieties | FAO newsroom, https://www.fao.org/newsroom/story/the-potatos-travel-through-ages-and-continents/en | 30 May 2024 | [institutional, read]; do not use this wording |
| 4,954 accessions of cultivated potato (landraces and improved) | CIP genebank | CIP fact sheet, https://cipotato.org/wp-content/uploads/2019/05/FAC-SHEET-CIP-INGLES.pdf | "as of 2018" | [institutional, read] |
| 5,205 active cultivated accessions, "including 4,797 traditional landrace cultivars from 18 countries (mainly from the Andean region)"; a historical peak of 17,347 | CIP genebank | https://cipotato.org/genebankcip/potato-cultivated/ | undated (it says "the 45 years of existence") | [institutional, read] |
| 5,107 active accessions; 4,670 landraces "spanning 18 countries, mainly from the Andean region"; over 2,500 wild accessions of 140 species | CIP genebank | https://cipotato.org/genebankcip/potato/ | undated (the current page) | [institutional, read] |
| "more than 7,000 accessions of native, wild, and improved varieties" | CIP genebank | CIP Facts and Figures | 2017 | [institutional, read] |
| 4,355 traditional Andean varieties in the genebank, 2,694 (62%) from Peru | CIP genebank | cipotato.org | ? | [institutional via search, round one; page not found] |
| over 1,350 potato varieties | the Potato Park alone | FAO Plant Treaty news | 2 June 2025 | [institutional, read] |

**Where it was domesticated.**
- CIP: "originated and was first domesticated in the Andes mountains of South America" [read].
- FAO 2008 and 2024: "about 8 000 years ago" near or around Lake Titicaca [read].
- Spooner et al. 2005: Peru [scholarly].
- "Andes" is safe, and so is "Peru". "Lake Titicaca" is FAO's and CIP's wording, not the 2005 study's.

**Safest wording.** "More than 3,000 varieties of potato are grown in Peru, by the count of Peru's agriculture ministry (2023), and more than 4,000 across the Andes, where the potato was first domesticated (International Potato Center, 2017)."
- For the stat box: "3,000+ varieties of potato grown in Peru (2023)".
- Do not write "kinds" without saying varieties. Do not count species.

**Other dated figures, if wanted**
- Peruvians eat "approximately 85 kilos of potato each year" (CIP fact sheet, May 2019) [institutional].
- Peru is "Latin America's number one potato producer". CIP 2019 has it 14th in the world; MIDAGRI 2023 calls it "primer productor de papa en América Latina" [institutional].
- 5.1 million tonnes in 2018 (CIP 2019) [institutional].
- Peru's National Potato Day is 30 May (from 2005) [press via search, round one]. The UN's International Day of Potato is 30 May, designated in 2023 (FAO 2025: "Since its official designation as the International Day of Potato by the United Nations in 2023") [institutional, read].

---

## 3. THE POTATO'S JOURNEY (wonder; a laugh). Feature page second story, or a timeline chart

### 3.1 From the Andes to Spain
- **The first records.** Hawkes and Francisco-Ortega, "The early history of the potato in Europe", *Euphytica* 70 (1993), 1–7 [scholarly via search; the abstract seen in a snippet]:
  - potatoes are "not recorded in the literature until 1537 in what is now Colombia" and did not appear in published works until 1552;
  - "no actual account has yet been discovered (and very probably does not exist) of potatoes being brought to Europe";
  - the evidence points to an introduction "into the Canary Isles, and not… directly into continental Spain".
- **The Canary Islands.**
  - A 2004 paper (snippet) says the cultivated potato "was first recorded in Europe in 1562" [scholarly via search].
  - FAO 2008: "The first evidence of potato growing in Europe dates from 1565, on Spain's Canary Islands. By 1573, the potato was known to be cultivated on the Spanish mainland" [institutional, read].
  - FAO's caption for one variety in the same brochure: "Brought to the Canary Islands by passing Spanish ships in 1567" [institutional, read].
  - The often-quoted 1567 shipment of potatoes from Gran Canaria to Antwerp, and the 1574 one from Tenerife to Rouen, are Hawkes and Francisco-Ortega's finds [from memory; the paper was not opened].
  - **The dates disagree (1562, 1565, 1567):** say "by the 1560s, in the Canary Islands".
- **Seville, 1573.** Salaman (1949, ch. IX), citing letters from the economic historian Earl J. Hamilton [scholarly, read; paraphrase only]:
  - the account books of the Hospital de la Sangre in Seville show potatoes bought for ordinary housekeeping in 1576, and Hamilton later found a purchase in the fourth quarter of 1573;
  - until 1584 the hospital bought them by the pound, and afterwards by the *arroba* (25 lb);
  - all the purchases fell in the autumn quarter, so the potatoes were grown in Spain and eaten freshly dug.
  - Salaman concluded that the potato reached Seville by 1570 at the latest.
  - The patients of a Seville hospital were among the first Europeans known to eat potatoes: a warm detail.
- **Peru, 1586: "a great remedy for years of hunger".** Diego Dávila Briceño, corregidor of Huarochirí, in his *Descripción de la provincia de los Yauyos* (January 1586). Quoted by Jiménez de la Espada in his note to Cobo (1890, p. 362), from *Relaciones geográficas de Indias*, vol. I, p. 63 [primary, PD, via the 1890 note]:

  > Original: "…se siembran y cogen las semillas de las papas, que quieren tierra fría, ques uno de los mayores bastimentos que los indios tienen en esta dicha provincia, que son turmas de tierra; y si en nuestra España las cultivasen á la manera de acá, serian gran remedio para los años de hambre, porque la semilla la misma es."

  > [our translation] "…they sow and gather the seed of potatoes, which want cold ground. It is one of the greatest provisions the Indians have in this province; they are earth-truffles. And if in our Spain they cultivated them in the manner of this country, they would be a great remedy in years of hunger, for the seed is the same."

  Jiménez de la Espada remarks that this states "con la antelación de dos siglos" (two centuries ahead) the idea that made Parmentier famous.

### 3.2 Clusius: the tubers that came by way of the Pope's legate (1588)
- **The gift.** Clusius, *Rariorum plantarum historia* (1601), book IV, ch. LII, p. lxxx [primary, PD; read on the Wellcome page image]:
  - "Primam hujus stirpis cognitionem acceptam fero N. V. Philippo de Sivry Dn. de Walhain & Praefecto urbi Montium in Hannonia Belgicae, qui ejus bina tubera cum fructu Viennam Austriae ad me mittebat sub initium anni M.D.LXXXVIII, sequente autem anno ramum ejus cum flore pictum"
  - [our translation] "My first knowledge of this plant I owe to the noble Philippe de Sivry, lord of Walhain and prefect of the city of Mons in Hainault, who sent me two of its tubers with fruit at Vienna in Austria at the beginning of 1588, and the next year a painting of a branch in flower."
  - De Sivry had it from a friend of the Papal Legate in Belgium, under the name *Taratouffli*.
- **The watercolour.** The 1589 painting survives in the Plantin-Moretus Museum, Antwerp, inscribed "Taratoufli a Philippo de Sivry acceptum Viennae 26 Januarii 1588 / Papas Peruanum Petri Ciecae" (Salaman, plate XIX, fig. 63, gives "aquarelle which Clusius caused to be made in 1599", an apparent misprint) [scholarly, read; the museum page was not seen].
- **More facts from the page** [primary, PD; my reading of the page image]:
  - Clusius "remembered collecting more than fifty" tubers from a single plant ("plura quinquaginta ex unica stirpe colligere memini").
  - In parts of Italy people ate the tubers "cooked with mutton, just like turnips and parsnips, and even gave them to pigs".
  - The plant was unknown at the medical school of Padua until he sent tubers from Frankfurt to friends studying there.
  - He thought it might be the *arachidna* of Theophrastus.
- **The laugh.** The top of p. lxxxi (the end of the potato chapter) says the Legate ate the tubers "to strengthen his powers", and "propterea, ad protritandam Venerem, nonnulli…" ("some [eat them] for that reason, to rouse Venus") [primary; my reading of the page image, wording to be re-checked at full size]. Salaman quotes a Spanish writer (Mellado) who has Philip II sending potatoes to the Pope for their "tonic [aphrodisiac] properties" [scholarly, read]. That is a later tale; Clusius himself names only the Legate.

### 3.3 Gerard, 1597: the first picture, and the wrong country
- **The book.** Gerard, *Herball* (London, 1597), book II, ch. 335, "Of Potatoes of Virginia", p. 781, with a full-column woodcut [primary, PD; seen in both Wellcome copies; text from the Getty OCR, checked against the Wellcome page].
- **What the woodcut shows** (Wellcome copy 2, zoomed): a leafy stem; at the left, buds and open flowers, the lowest seen face-on with its central cone of anthers; at the right, a round berry; at the bottom right, a separate cluster of a dozen or more tubers of different sizes hanging among stringy roots below a cut stem base.
- **Gerard's own words** [primary, PD; spelling modernised only for the long s]:
  - "The roote is thicke, fat, and tuberous; not much differing either in shape, colour or taste from the common Potatoes, saving that the rootes hereof are not so great nor long; some of them round as a ball, some ovall or egge fashion, some longer, and others shorter: which knobbie rootes are fastened unto the stalkes with an infinite number of threddie strings."
  - "It groweth naturally in America where it was first discovered, as reporteth C. Clusius, since which time I have received rootes hereof from Virginia, otherwise called Norembega, which growe and prosper in my garden, as in their owne native countrie."
  - "The Indians do call this plant Papus (meaning the rootes)… we may call it in English Potatoes of America, or Virginia."
  - On eating: "a foode, as also a meate for pleasure… being either rosted in the embers, or boiled and eaten with oile, vineger and pepper, or dressed any other way by the hand of some cunning in cookerie."
- **The wrong country.** Salaman (1949): "through Gerard's lack of precision and Bauhin's blunder it came about that for the next 250 years the honour of being the birthplace of the potato was ascribed to Virginia" [scholarly, read]. Gerard's "common Potatoes" are **sweet potatoes** (ch. 334, p. 780); FAO 2008 explains the Spanish confusion of *papa* with *batata* [institutional, read].
- **The laugh, on the facing column (ch. 334, the sweet potato), p. 781 top** [primary, PD]: "notwithstanding howsoever they be dressed, they comfort, nourish, and strengthen the bodie, procure bodily lust, and that with greedinesse." It sits directly above the "Potatoes of Virginia" heading on the same page.
- **Errors to avoid.**
  - FAO's 2008 brochure prints "In 1797, the English herbalist Gerard" [institutional, read]. That is a misprint for 1597: don't copy it.
  - Salaman says the first mention of the potato in print in England is Gerard's 1596 garden *Catalogue* ("Papus orbiculatus"), and that Bauhin's *Phytopinax* (Basel, 1596) also describes it [scholarly, read].
  - "**First printed picture of the potato**" for Gerard 1597 is often said [from memory]. Salaman reproduces the woodcut but, in what I read, does not say "first". Write "one of the first printed pictures" unless a source is found.
- **The author portrait.** Gerard's portrait, holding a sprig of potato flowers, is "facing p. 1, dated 1598" in Wellcome copy 1 [institutional: Wellcome catalogue note, read]. I did not find the canvas: two front-matter canvases checked (0022, 0023) were the preface.

### 3.4 Parmentier and the guarded field: myth check
- **Documented** [scholarly, read; Salaman 1949, paraphrase]:
  - Antoine-Augustin Parmentier, an army pharmacist, was taken prisoner by the Prussians (Salaman says five times) in the Seven Years' War (1756–63) and lived on potatoes;
  - he campaigned for them afterwards;
  - the Paris Faculty of Medicine issued a report on the use of potatoes, signed by Bercher, Macquer and others [institutional: Wellcome catalogue record zfqk5bfe, title read; the catalogue dates it 1771, and others give 1772: check];
  - FAO 2008: Parmentier "succeeded in having the potato declared 'edible'" [institutional, read].
- **Told as tradition.** Louis XVI accepted a bouquet of potato flowers from Parmentier and Marie Antoinette wore one in her hair. Salaman: "It will be remembered that…"; no source is given [scholarly, read]. Say "the story goes".
- **Unproven.** Parmentier set armed guards round a potato field at Les Sablons by day and withdrew them at night so that Parisians would steal the "precious" crop.
  - The sources disagree on the year (1781, 1786 or 1787).
  - No contemporary account was found.
  - One summary says the anecdote was attached to Parmentier after his death (naming Julien-Joseph Virey) [Wikipedia-only via search].
  - Print it, if at all, as "a story told about him".
- **Also false:** "Parmentier introduced the potato to France". FAO and Salaman show potatoes in Europe two centuries earlier.

### 3.5 Ireland and the blight (Issue 003 was Ireland)
- **The famine.** FAO 2008 [institutional, read]: in Ireland the potato "supplied 80 percent of calorie intake. Between 1845 and 1848, late blight destroyed three potato crops, leading to famines that caused the deaths of one million people."
  - FAO's 2024 newsroom story says "the Great Famine of 1840" [institutional, read]. **That is wrong** (1845–52 is usual): don't copy it.
- **Where the blight came from: still debated** [scholarly via search; paraphrase only]:
  - Gómez-Alpizar et al., *PNAS* 2007: an Andean origin.
  - Goss et al., *PNAS* 2014: from four nuclear genes, an origin in central Mexico (Cornell's press release: "Irish potato famine pathogen originated in Mexico").
  - Yoshida et al., *eLife* 2013: DNA from 19th-century herbarium specimens shows the famine was caused by one lineage, named HERB-1, distinct from the later US-1 lineage, which persisted for about 50 years and arose outside the pathogen's centre of diversity.
  - Martin and others later found HERB-1's mitochondrial lineage still present in modern Mexican and South American samples.
  - Safe wording: "Scientists still argue whether the blight came from Mexico or from the Andes; DNA from 1840s museum leaves shows which strain did it."
- **A Victorian joke that fits.** John Leech, watercolour, *Dr Jenner and the Potato*. A lumpy yellow potato with arms and legs, in a blue jacket, shakes hands with a thin bespectacled man in a black suit and broad black hat. A notice behind him reads "SMALL POX VACCI[NATION]". The caption, in ink (zoomed): "Dr Jenner and the Potato. / Paddy Fluke. / Give us your hand old boy we're both waxy-naters." [primary; seen]
  - The pun is "vaccinators" and *waxy*, the word for a badly boiled potato. A "fluke" was a kidney potato, and "Paddy" an Irishman (Wellcome's notes).
  - Wellcome suggests it is "perhaps connected with the Irish potato blight of 1846" [institutional, read].

### 3.6 The potato in space
- **NASA, 1995.** Photograph KSC-95pc1197, original caption dated 14 August 1995 [institutional, NASA, read]:
  - KSC plant physiologist Gary Stutte harvests a potato grown in the Biomass Production Chamber, Hangar L, Cape Canaveral;
  - "During a 418-day 'human rated' experiment, potato crops grown in the chamber provided the equivalent of a continuous supply of the oxygen for one astronaut, along with 55 percent of that long-duration space flight crew member's caloric food requirements and enough purified water for four astronauts while absorbing their expelled carbon dioxide."
- **NASA Marshall, Astroculture** (captions dated 2004): "The two most recent missions supported growth of potato, dwarf wheat, and mustard plants" [institutional, read].
  - "The potato was the first food grown in space (1995)" is often said [from memory]. NASA's captions read here do not say it: don't print it without a NASA source.
- **CIP's "Potatoes on Mars".** Press release of 8 March 2017 [institutional, read: https://cipotato.org/blog/indicators-show-potatoes-can-grow-mars/]:
  - The project was "conceived by CIP", with advice from NASA's Ames Research Center. The CubeSat was built by students at UTEC (Lima).
  - Phase one, 2016: soil from the Pampas de La Joya desert in southern Peru ("the most Mars-like soils found on Earth", Chris McKay of NASA Ames) was brought to CIP's station at La Molina. Potatoes grew in it "with some help from fertilized Earth soil".
  - Phase two "began on February 14, 2016 when a tuber was planted in a specially constructed CubeSat". It simulated Mars day and night temperatures, air pressure, oxygen and carbon dioxide. **The year conflicts**: the release is dated March 2017 and calls this phase two; press reports say 14 February 2017 [press via search]. Check before print.
  - "Preliminary results are positive." Breeder Walter Amoros called it "a pleasant surprise". One of the best performers was a very salt-tolerant clone released as a variety in Bangladesh.
  - **Myth:** "NASA grew potatoes on Mars." No: it was a sealed box in Lima, and the results were preliminary.
- **Strange but true: a crater on Ceres named for the potato goddess.** NASA PIA21908 (released 6 Oct 2017) [institutional, NASA, read]: "Axomama is named after the Incan goddess of potato, or 'Potato-mother'". The crater is 3 miles (5 km) across, inside the rim of Dantu Crater, and was photographed by Dawn on 24 July 2016.
  - Markham's note of 1864 gives the ancient Quechua for potato as "ascu or acsu" [scholarly, PD], which fits "Axo-mama".
  - The photograph was taken on 24 July, the same day of the year Bingham reached Machu Picchu (1911). A coincidence the editor may enjoy.

### 3.7 Five tests
(1) Yes. (2) A laugh (Gerard's lust, Clusius's Venus, "waxy-naters", Parisians stealing from a guarded field: as legend), wonder (potatoes keeping an astronaut breathing), grief (Ireland). (3) Plenty. (4) Yes: Gerard 1597 and Clusius 1601 pages, Dávila Briceño 1586, the NASA photograph. (5) Evergreen.

Retelling: The potato reached Europe through the Canary Islands in the 1560s, and in 1573 a Seville hospital was buying it for its patients, but an English herbalist printed it in 1597 as "Potatoes of Virginia", and the wrong country stuck for 250 years. Four centuries later NASA grew enough potatoes in a sealed chamber to give one astronaut all his oxygen, and a crater on a dwarf planet is named after the Inca potato-mother.

---

## 4. THE POTATO PARK (PARQUE DE LA PAPA), PISAC (warmth; admiration). Feature sidebar

**FAO Plant Treaty news, 2 June 2025** [institutional, read: https://www.fao.org/plant-treaty/news/news-detail/International-Treaty-celebrates-International-Potato-Day-in-Potato-Park/en]
- Dateline "Parque de la Papa, Pisac, Peru".
- "The Potato Park, or Parque de la Papa, consists of 9,280 hectares of wild and farmed landscapes and is home to over 1,350 potato varieties… the park is governed by four Quechua communities".
- A Benefit-sharing Fund project implemented by Asociación ANDES (2009–2011) built a community seed bank in the Park.
- That seed bank "enabled the historic deposit of 750 native potato seeds to the Svalbard Global Seed Vault – the first such deposit made on behalf of Indigenous groups. In a symbolic journey, farmers traveled over 11,000 kilometers to deliver the seeds to the Arctic vault themselves." **The date of the journey is not given** [from memory: February 2015; check].
- The communities "have long celebrated May 30th as the time of potato harvest in the Andes".
- Briseida Sicos Palomino of the Sacaca community, on the women's role: "When we harvest, women have the role of selecting potatoes for chuño… for planting, for consumption, for sale." And: "For others, it may just be a journey, but for us, it's a source of pride!" (FAO text, © FAO: short credited quotes only.)
- President of the Association of the Communities of the Potato Park: Jesus Chipa Pacco.

**CIP** [institutional, read]
- "Over the last 16 years, 410 native potato varieties have been repatriated to the indigenous communities of the Potato Park in Cusco" (fact sheet, May 2019).
- CIP's genebank has reintroduced "more than 6000 disease-free samples of native potatoes… to the fields of 89 communities" (same).
- "over 200 cultivated potato landraces containing alleles not present in CIP's collection have been shared by the farmers in Parque de la Papa and have been introduced into the CIP collection".
- With Asociación ANDES and the Asociación del Parque de la Papa, farmers produced true (botanical) potato seed of their own varieties, "now safely backed up in the Svalbard Global Seed Vault" (genebank pages, undated).

**Conflicts and gaps**
- FAO 2025 says **four** communities. The Park is often described as founded about 1998–2000 by **six** communities (Amaru, Chawaytire, Cuyo Grande, Pampallaqta, Paru Paru, Sacaca) [from memory]. Check against ANDES or IIED; give the year with any count.
- Variety counts: "over 1,350" (FAO 2025); "about 1,300" is often quoted [from memory].

**Five tests**
(1) Yes. (2) Warmth: farmers carrying their seeds to the Arctic. (3) A sidebar, not a page. (4) No old document; FAO and CIP texts. (5) Counts age: give years.

**Pictures**
- No safe photograph: modern Peruvian photographs fall under the 70-year rule; FAO's are "all rights reserved"/non-commercial; CIP's licence for photos is unclear (§ 7).
- **Drawn by the paper:** a map of the Sacred Valley with Pisac and the Park; or the seeds' 11,000 km journey from Cusco to Svalbard as a great-circle line.

---

## 5. THE TABLE, PAGE 14: CAUSA (recommended), with CEVICHE as the second recipe

### 5.1 Recommendation
**Causa.**
- It is a potato dish, which ties page 14 to the feature.
- I found an 1890 printed recipe with a joke on its own name.
- It can be made anywhere with waxy yellow potatoes.

**Ceviche** has the stronger paper trail (1820 song, 1866 description, 1890 recipe) and the best laugh (Fuentes, 1866). It needs very fresh fish and is not a potato dish. Use it as the sidebar, or as the main recipe if the editor prefers.

### 5.2 Causa: the oldest printed recipe found
**Gorriti, *Cocina ecléctica* (Buenos Aires, 1890), section "Ramillete de confecciones a la alta gastronomía", recipe "CAUSA"** [primary text, PD; read only in an unverified modern transcription: check wording and the contributor's name against an 1890 scan]

> Original: "Quiero dar yo también mi contingente a este libro, que, como de composición ecléctica, contiene tantas riquísimas cosas. No menos es la que ofrezco: ¡Causa! Sí, causa es de gozo, para sus numerosos aficionados cuando la leen prometida en el menú de las comidas: doble causa de gozo por el placer de saborearla, y por la obligada copa de exquisita chicha que ha de seguirle… Volvamos a la causa. Se cuecen las papas necesarias a la cantidad; se las pela, despojándolas de su película, y se muelen como para hacer puré. A esa masa se le mezcla mucho aceite, vinagre, sal y ají molido, al gusto de las personas. Después de bien unidas en masa, condimento y papas, colóquese en la fuente que ha de servirse, una capa de hojas de lechuga bien frescas, tiernas y bien lavadas. Sobre estas hojas se extiende esa masa en forma de torta. Al hacer todo esto, se ha tenido ya preparada una salsa de cebollas, cortadas en redondelas muy delgadas y puestas a encurtir durante tres horas en vinagre, aceite, pimienta, orégano en polvo, y si se quiere, ají. Estas cebollas se ponen sobre la causa, con el relieve de que se la adorna por encima: huevos duros partidos en rodajas, trozos cuadrados de pescado frito, o camarones cocidos, queso fresco en lonjitas, camotes o batatas, aceitunas y rabanitos; todo esto cortado en pequeños trozos. También se le pone, sembrados, como arbustos en una pradera, cogollitos de lechuga."

> [our translation] "I too want to give my contribution to this book, which, being eclectic in its making, holds so many delicious things. And what I offer is no less: Causa! Yes, a cause of joy to its many devotees when they see it promised on the menu: a double cause of joy, for the pleasure of tasting it and for the obligatory glass of exquisite chicha that must follow it… Back to the causa. Boil as many potatoes as the quantity requires; peel them, stripping off their skin, and mash them as for a purée. Into this mash mix plenty of oil, vinegar, salt and ground ají, to the diners' taste. When seasoning and potatoes are well worked together, lay a bed of very fresh, tender, well-washed lettuce leaves on the serving dish, and spread the mash over the leaves in the shape of a cake. Meanwhile you will have prepared a sauce of onions cut in very thin rings and left to pickle for three hours in vinegar, oil, pepper, powdered oregano and, if you like, ají. Put these onions on the causa, and decorate the top with hard-boiled eggs in slices, squares of fried fish or boiled prawns, thin slices of fresh cheese, sweet potatoes, olives and little radishes, all cut small. Lettuce hearts are planted in it too, like shrubs in a meadow."

**Recipe facts from this source**
- **Ingredients:** potatoes (quantity "as needed"), plenty of oil, vinegar, salt, ground ají; lettuce leaves; onions in thin rings pickled for 3 hours in vinegar, oil, pepper, oregano and optional ají.
- **Garnish:** sliced hard-boiled eggs, fried fish squares or boiled prawns, fresh cheese, sweet potato, olives, radishes, lettuce hearts.
- **Method:** boil, peel, mash, season, spread as a "cake" on lettuce, top with the pickled onions, then garnish.
- **What 1890 lacks:** quantities. Note what 1890 has that today's causa does not (vinegar rather than lime, onions, cheese, sweet potato), and what it lacks (layers, avocado, mayonnaise).
- **Today's causa limeña** [from memory; one CIP leaflet seen only in search mentions mashed potato with oil, salt, ground ají amarillo and lime juice, "layered with a filling"]: yellow potatoes (*papa amarilla*; outside Peru a yellow waxy potato such as Yukon Gold, which FAO 2013 also recommends as the substitute for Andean potatoes [institutional, read]), lime juice, ají amarillo paste, oil and salt, pressed in layers with tuna or chicken in mayonnaise and avocado.
- **Quantities for the printed recipe have not come from any institutional source read.** The paper's cook should test a recipe and say it is the paper's own.

**The name** [all from memory unless marked]
- **Myth 1:** causa was named for "la causa", the cause of independence (1820s) or of the War of the Pacific (1879–83), when women sold it to raise funds or fed it to soldiers. No document seen.
- **Myth 2 (more often given by scholars):** it comes from Quechua *kawsay*, "life, sustenance". Not checked: needs a published Quechua dictionary gloss before print.
- **What we can print with a source:** by 1890 the cook was already punning on it, "causa es de gozo" ("a cause of joy") [primary, PD].
- Fuentes's 1866 book on Lima does not name causa (searched; no hit) [primary, PD].

### 5.3 Ceviche: the trail and the laugh
**1820, the song "La chicha"**
- The song is by José de la Torre Ugarte (words) and José Bernardo Alzedo (music), the authors of Peru's national anthem.
- It is said to contain the earliest written mention, spelt "sebiche" [press and secondary via search: *El Peruano* supplement; Andina; a university article citing Terrés 2016].
- Not checked against a printed text: say "is said to be the first".

**1866, Fuentes, *Lima*** [primary, PD; English edition, OCR]:

> "The picantes are poison rather than food, on account of the immense proportion of pimento they contain. For some enthusiasts, the most delicious ragout is that which makes them suffer most while eating it… The picantes are made of fresh meat, fish, salt meat, potatoes, etc.; but the most biting picante, that which oftenest compels tears, is the seviche. It is composed of small pieces of fish or crabs, soaked in the juice of bitter oranges with plenty of pimento and salt. After lying for some hours till the fish is thoroughly impregnated with pimento, and cooked, as it were, by its burning effect and the acidity of the orange-juice, it is ready for the table. Whoever indulges in the pleasure of eating seviche is sure afterwards to have the satisfaction of passing a few moments with open mouth, and suffering, at the very least, great irritation of the bowels."

- He adds that, "To mitigate the burning heat caused by pimento, the people drink chicha (beer made of maize)".
- Picantes were sold "by negresses who walk about the streets carrying their pans in a large basket on their heads, and in the low eating-houses called picanterias… nearly all kept by Indian women from the mountains or the coast".
- Fuentes's chupe: "potatoes boiled in water or milk, to which are added fresh-water crabs, fried fish, eggs, cheese, lard, and salt. The secret of making a chupe in perfection is said to be known to the cooks of Lima only."

**1890, Gorriti, "SEVICHE"** [primary text, PD; unverified transcription]:

> Original: "Se elige una hermosa corbina… se la desescama, se la abre, quítense las espinas y lávese repetidas veces con agua fría. Se la corta en regulares trozos cuadraditos formando dado grande. Previamente se tiene preparada una salsa hecha con el jugo de 30 naranjas agrias, cabezas de cebolla cortadas en redondelas muy delgaditas, bastante ají molido, pimienta, sal y orégano, y comino también molido. Colóquense los trozos de corbina sobre una fuente, viértasele encima la salsa, revuélquese en ella cada trozo de corbina, y déjeseles escabechar en el fuerte jugo de la naranja agria -que hace las veces de cocción-, durante ocho horas, y sírvase en seguida."

> [our translation] "Choose a handsome corvina… scale it, open it, take out the bones and wash it several times in cold water. Cut it into even squares like big dice. Have ready a sauce of the juice of 30 sour oranges, onions cut in very thin rings, plenty of ground ají, pepper, salt and oregano, and ground cumin too. Lay the corvina on a dish, pour the sauce over, roll each piece in it, and leave it to pickle in the strong juice of the sour orange, which does the work of cooking, for eight hours; then serve at once."

The contributor serves it "at lunch and not at dinner", because its appetising taste suits "that hour of the greatest desire to eat". The recipe opens: "Recetaré un plato más, y me eclipso" ("I shall prescribe one more dish and vanish").

**The change worth a line.** In 1866 and 1890 the fish was steeped for "some hours" and "eight hours" in **sour (Seville) orange** juice. Modern Peruvian ceviche uses lime and a few minutes [from memory]. The writer can say so, with the dates of the two old sources.

**Spelling.** Fuentes (English, 1866) has "seviche"; Gorriti (1890) "Seviche"; the 1820 song reportedly "sebiche". Cebiche, ceviche, sebiche and seviche are all accepted [scholarly via search: a Le Cordon Bleu Peru university article].

**Heritage dates** [from memory: check before print]
- UNESCO inscribed "Practices and meanings associated with the preparation and consumption of ceviche, an expression of Peruvian traditional cuisine" on its Representative List in December 2023.
- Peru declared cebiche part of its national cultural heritage in 2004.
- Peru keeps a national ceviche day (28 June).

### 5.4 Papa a la huancaína and ají de gallina (not chosen)
- FAO 2013 [institutional, read]: "Huancaína is a very popular cheese sauce dish that is served cold over slices of chilled potatoes, eggs and lettuce. Traditionally the sauce achieves a bright yellow colour thanks to the presence of yellow ají". FAO prints a High-Andes version coloured with field-mustard blossoms.
- No old printed recipe was found. The tale of a woman from Huancayo feeding the builders of the Central Railway [from memory] is unproven.
- Ají de gallina: not in the Gorriti transcription under that name (searched); not researched further.

### 5.5 STRANGE BUT TRUE candidate: the guinea pig at the Last Supper (never first choice)
- **The painting.** A *Last Supper* in Cusco Cathedral, attributed to Marcos Zapata (c. 1710–1773; also recorded as Marcos Sapaca Inca) and usually dated 1753, shows a roast **cuy** (guinea pig) on the central dish in place of the paschal lamb [Wikipedia-only and enthusiast via search; scholarly sources named in the search but not opened].
  - Christina Zendt, *Gastronomica* (2010), on the painting (a copy at span322.olemiss.edu);
  - Allison Lee Palmer, *Aurora* (2008).
- **Conflicts.**
  - The Spanish-language summary says the animal is a **vizcacha**, not a cuy.
  - The attribution is "attributed to", and Zapata's workshop produced much under his name.
  - The date 1753 is "usually" given.
- **The institutional source failed.** The Real Academia de la Historia's biography (https://dbe.rah.es/biografias/54768/marcos-zapata) failed through WebFetch (ENOTFOUND).
- **Picture: PERU HERITAGE: check.** The painting is in Cusco Cathedral (Archdiocese of Cusco), a protected heritage property, and any photograph is modern. No Commons file name was established (Commons not requested). Do not use without agent G's ruling. Better: the paper describes it, or a drawing of the table setting.
- **Verdict:** a good laugh, but the sourcing is weak. Read Zendt 2010 before print.

### 5.6 Five tests (THE TABLE)
(1) Yes. (2) A laugh: Fuentes's "great irritation of the bowels", Gorriti's "causa de gozo"; warmth: a dish anyone can make. (3) Yes: three dated witnesses for ceviche and one for causa. (4) Yes: Fuentes 1866 and Gorriti 1890, both public domain. (5) Evergreen, except UNESCO's year, which must be checked.

Retelling: Peru's causa is mashed yellow potato seasoned with chilli and shaped like a cake, and the first printed recipe we have, from 1890, is already making jokes about its name. Its cousin ceviche was described by a Lima writer in 1866 as a dish that leaves you "with open mouth" and "great irritation of the bowels", and he still could not stop people eating it.

---

## 6. STRANGE BUT TRUE: shortlist from this research
1. **Axomama**, the crater on Ceres named for the Inca "Potato-mother" (NASA, 2017). Picture: NASA, public domain.
2. **"We're both waxy-naters"**: Leech's potato shaking hands with Dr Jenner (Wellcome, PDM).
3. **Gerard, 1597**: sweet potatoes "procure bodily lust, and that with greedinesse".
4. **Cobo, 1653**: a raw potato after supper prevents indigestion; a hot mashed-potato poultice for gout.
5. **NASA, 1995**: a potato chamber that could keep one astronaut supplied with oxygen.
6. **The guinea pig at the Last Supper**: weakest sourced (§ 5.5).

---

## 7. PICTURES, ranked (all looked at unless marked)

**Rules applied**
- **CIP photographs.** cipotato.org's footer says "This publication is copyrighted by the International Potato Center (CIP). It is licensed for use under the Creative Commons Attribution 4.0 International License" [institutional, read]. The Open Access page (modified 29 Apr 2024) speaks only of publications and data and says nothing of photographs. CIP's photographs are credited to named photographers, and modern Peruvian photographs carry the 70-year right. **Verdict: unclear, so not allowed**, unless a single photograph is explicitly marked CC BY with its photographer, and even then check with agent G.
- **FAO photographs and publications.**
  - The 2013 cookbook says "© FAO… All rights reserved… Non-commercial uses will be authorized free of charge, upon request. Reproduction for resale or other commercial purposes…" (requires permission) [institutional, read].
  - The 2024 story's photographs are credited "©FAO/Liana John" and "©CET/Carlos Venegas".
  - **Not allowed** (the paper is sold).

**Ranked list**
1. **Gerard, *Herball* 1597, p. 781: the "Potatoes of Virginia" woodcut.** Best picture for the feature or the journey.
   - Item: https://wellcomecollection.org/works/z729uak9 (manifests b30330944_0001 and b30330944_0002).
   - Woodcut crop, copy 2 (crisp; fetched): https://iiif.wellcomecollection.org/image/b30330944_0002_0811.jp2/180,1340,1470,1960/full/0/default.jpg, **1470 × 1960 px**. A sliver of text shows at the top edge and right edge, and faint show-through from the back of the leaf at the bottom left: crop tighter.
   - Whole page, copy 1 (intact; text, woodcut and the "procure bodily lust" line together): https://iiif.wellcomecollection.org/image/b30330944_0001_0805.jp2/full/max/0/default.jpg, **3328 × 4579 px**. Copy 2's page is 3509 × 4992 but torn at the foot.
   - Creator: woodcut in John Gerard's *Herball*, printed by Edm. Bollifant for B. and J. Norton, London, 1597.
   - Licence: Wellcome Public Domain Mark (published 1597).
   - Seen and zoomed: wc_gerard1597_p781_woodcut_full.jpg and wc_gerard_crop_tubers.jpg.
2. **Clusius, *Rariorum plantarum historia* 1601, p. lxxix: "Papas Peruanorum", two woodcuts** (a flowering stem; roots with tubers, plus three loose tubers).
   - Item: https://wellcomecollection.org/works/mt2dbgyy (manifest https://iiif.wellcomecollection.org/presentation/v2/b11143277).
   - Page: https://iiif.wellcomecollection.org/image/b11143277_hin-wel-all-00000235_0459.jp2/full/max/0/default.jpg, **3980 × 5920 px**.
   - Woodcuts only (region estimated from my 1000 px preview; not fetched): https://iiif.wellcomecollection.org/image/b11143277_hin-wel-all-00000235_0459.jp2/180,2150,2470,2110/full/0/default.jpg, about **2470 × 2110 px**.
   - Licence: Wellcome Public Domain Mark (published 1601).
   - **Seen and zoomed: a former owner has written on the page in ink.** "Solanum tuberosum" is written above each woodcut, "780" inside the tuber woodcut, and "Fig. 765" and "Fig. 766" underlined in red. Retouch or caption them.
   - The text page p. lxxx (de Sivry 1588; the Cieza quotation) is https://iiif.wellcomecollection.org/image/b11143277_hin-wel-all-00000235_0460.jp2/full/max/0/default.jpg.
3. **Drawn by the paper.**
   - (a) **Chuño in five steps**: harvest in May–June; spread out for frost by night and sun by day; tread with bare feet; (for tunta/moraya) soak 3–4 weeks or, in Cobo, 2 months; dry in the sun. Figures: Cobo 1653 (4–5 fanegas to 1), CIP 2017 (6 kg to 1 kg; at least 5 years).
   - (b) **A timeline map of the potato's journey**: Andes; 1537 Colombia; 1560s Canaries; 1573 Seville hospital; 1588 Mons to Vienna; 1597 London ("Virginia"); 1771–72 Paris faculty; 1845–48 Ireland; 1995 NASA chamber; 2017 CubeSat in Lima.
   - (c) **A "how many varieties" bar** (Peru 3,000+ in 2023; Andes 4,000+ in 2017; CIP genebank 4,954 cultivated accessions in 2018).
4. **NASA KSC-95pc1197: Gary Stutte harvesting a potato in the Biomass Production Chamber, 1995.**
   - Item: https://images.nasa.gov/details/KSC-95pc1197. File: https://images-assets.nasa.gov/image/KSC-95pc1197/KSC-95pc1197~orig.jpg, **2258 × 2825 px**.
   - Licence: NASA image, not copyrighted (US federal work; the caption dated 14 Aug 1995). Note: NASA asks that its images not imply endorsement, and identifiable people may have personality rights: an editorial caption is fine.
   - Seen: a scanned print with a white border. A bearded man in glasses and a short-sleeved shirt holds a red-skinned potato under lamps, among dense potato plants; white pipes are printed "3" … PSI".
5. **John Leech, *Dr Jenner and the Potato*, watercolour** (Wellcome 29573i; 19th century; Leech died 1864).
   - Item: https://wellcomecollection.org/works/nwqtpa46. File: https://iiif.wellcomecollection.org/image/L0026161/full/max/0/default.jpg, **1508 × 1268 px**: one column, or about 125 mm at 300 dpi.
   - Licence: Wellcome PDM.
   - Seen and zoomed (§ 3.5). Best for the journey or Ireland panel, or as a STRANGE BUT TRUE.
6. **NASA PIA21908, Axomama Crater on Ceres (Dawn, 24 July 2016; released 6 Oct 2017).**
   - Item: https://photojournal.jpl.nasa.gov/catalog/PIA21908. File: https://images-assets.nasa.gov/image/PIA21908/PIA21908~orig.jpg, **1024 × 1024 px**, greyscale: one column only.
   - Licence: NASA/JPL-Caltech/UCLA/MPS/DLR/IDA. NASA/JPL images are generally not copyrighted, but the partner credit (DLR, IDA, MPS) should be checked under JPL's image-use policy before print.
   - Seen: a cratered grey surface; a bright scarp crosses diagonally from the left; a small, sharp, bowl-shaped crater sits right of centre.
7. **Met 308533, Moche "Bottle in Potato Form"** (3rd–6th century), CC0, 2304 × 3456 px, from round one's notes (not re-checked). Met objects are recorded by URL only this round: https://www.metmuseum.org/art/collection/search/308533. This is the only ancient Peruvian potato object with a clean licence.
8. **Guaman Poma, *Nueva corónica* (1615), agricultural calendar** [institutional via search; not seen]:
   - June, "papa allai mitan pacha" (time of digging up potatoes), Hawkay Kuski: https://poma.kb.dk/permalink/2006/poma/1157/en/image;
   - December, "papa uqa tarpuy pacha" (planting potatoes and oca), Capac Ynti Raymi: pages 1174–1176 on the same site (the drawing's page not confirmed).
   - **Not reached:** www5.kb.dk was unreachable, poma.kb.dk is not on the allowlist, and archive.org's scan is on servers not on the list. KB's terms of use were not read.
   - The manuscript (1615) is public domain; the question is only KB's terms for its photographs.
9. **Fuentes, *Lima* (1866), "Indian picantera"**, an illustration printed on p. 126–127 beside the seviche passage (the OCR prints the caption).
   - Files not fetched: the item is on servers not on the allowlist (`limaorsketchesof00fuen` on ia801507/ia601507; `limaorsketcheso00fuenrich` on ia902806/ia802806).
   - Public domain (published 1866). The best picture for THE TABLE if the publisher fetches it by hand: https://archive.org/details/limaorsketchesof00fuen.
10. **Zapata, *Last Supper* with cuy.** PERU HERITAGE: check (Cusco Cathedral). Modern photographs only; never first choice.

Not searched (budget): Curtis's *Botanical Magazine* (I know of no early plate of *Solanum tuberosum*; not checked).

---

## Blocked

| Host / URL | What it would have given | Importance (1–3) |
|---|---|---|
| www.pnas.org (proxy 403, connect_rejected): https://www.pnas.org/doi/10.1073/pnas.0507400102 | Spooner et al. 2005 abstract at source (round one read it via PubMed) | 1 |
| www5.kb.dk (proxy 502, host unreachable): https://www5.kb.dk/permalink/2006/poma/1157/en/image/ | Guaman Poma's potato-harvest and planting drawings, page numbers, KB's terms | 2 |
| poma.kb.dk (not on the allowlist; not requested), e.g. https://poma.kb.dk/permalink/2006/poma/1157/en/image | the same, on the live site | 2 |
| archive.org servers not on the list (not requested): ia601005/ia801005 (`primer-nueva-coronica-y-buen-gobierno-manuscrito`) | Guaman Poma page images | 2 |
| ia801507/ia601507 (`limaorsketchesof00fuen`, on the banned list) and ia902806/ia802806 (`limaorsketcheso00fuenrich`) (not requested) | the 1866 "Indian picantera" illustration and other plates | 2 |
| ia801906/ia601906 (`caroliclusiatre00clus`), ia902805/ia802805 (`mobot31753000810538`) (not requested) | other Clusius 1601 copies (not needed: the Wellcome copy served) | 1 |
| dbe.rah.es (WebFetch: ENOTFOUND): https://dbe.rah.es/biografias/54768/marcos-zapata | institutional biography of Marcos Zapata and the Last Supper | 1 |
| Not requested (off the list): link.springer.com (Hawkes and Francisco-Ortega 1993) | the 1562/1567 Canary and Antwerp records first-hand | 2 |
| Not requested: openknowledge.fao.org, "Platos típicos de América Latina" (FAO) | a modern institutional recipe with quantities (causa, ceviche, huancaína) | 2 |
| Not requested: elifesciences.org (Yoshida 2013), pnas.org (Goss 2014, Gómez-Alpizar 2007), news.cornell.edu | the blight-origin papers first-hand | 1 |
| Not requested: ich.unesco.org | the date and wording of the 2023 ceviche inscription | 1 |
| Not requested: www.fao.org/4/y3549e/y3549e12.htm (allowed, but not fetched for lack of budget) | Unasylva's "up to six years" for chuño | 1 |
| Not requested: cipotato.org leaflet 003870.pdf (allowed, but not fetched) | a CIP causa recipe with quantities (uses a commercial "Puré Andino") | 1 |
| commons.wikimedia.org (forbidden) | photographs of Zapata's Last Supper and of the Potato Park; no File: names established | 1 |

## Open questions

1. **Potatoes on Mars:** did phase two start on 14 February 2016 (CIP's text) or 2017 (press)?
2. **The Potato Park:** four communities (FAO 2025) or six (as founded)? The founding year; the date of the Svalbard journey.
3. **Gorriti 1890:** check the SEVICHE and CAUSA wording against a scan of the first edition, and record who signed each recipe (the transcription dropped the signatures).
4. **Causa's name:** find a published source for the *kawsay* etymology and for the independence or war legends, or print only Gorriti's pun.
5. **"La chicha" (1820):** read a printed text of the lyrics to confirm "sebiche".
6. **Guaman Poma:** confirm the drawing page numbers (June 1157; December 1174–1176?) and KB's terms of use.
7. **Gerard's 1597 portrait with the potato flower:** find the canvas in Wellcome copy 1 ("facing p. 1").
8. **"The first printed picture of the potato" (Gerard 1597):** find a source, or say "one of the first".
9. **Is FAO's "time was measured by how long it took to cook a pot of potatoes" in any chronicle?** If not, leave it out.
10. **Zapata's Last Supper:** cuy or vizcacha; the date 1753; the attribution. Read Zendt 2010.
11. **The Paris Faculty of Medicine report on potatoes:** 1771 (Wellcome's date) or 1772.
12. **Axomama:** check the JPL image-use terms for the partner credit (DLR, IDA, MPS).
