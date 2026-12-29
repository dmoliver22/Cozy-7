# Verify V3: Yungay 1970 (USGS photographs, Andina, the death toll, Peck), Carrillo 1892, the condor, Cousteau

Checking agent V3, Issue 007 · Peru. This file checks round one's ledger **yungay-ninio-nazca-titicaca.md** (researcher D) at source. No newspaper copy is drafted here.

**Tags**
- [read at source]: I opened the page or file myself with curl.
- [page image seen]: I looked at the scanned page with the Read tool, and zoomed in where it matters.
- [not settled: why]
- Round-one tags are used for sources I did not open: "via search" means a search-engine snippet only.

**Files**
- Downloads (untrusted data): /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V3/
- Request log: /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V3/_requests.log
- Scripts:
  - /tmp/claude-0/s/504754327388/scratchpad/issue007/scripts/V3_get.sh (logged curl, 3 s pause)
  - V3_text.py (HTML to text)
  - V3_view.py (resize and crop, run with python3 -I)

**Requests:** 34 curl requests (the log numbers them 1–35; number 10 is missing because the refused request at 9 took two log lines), 7 web searches, no WebFetch.
- One request was refused by the proxy: AAJ, after a redirect.
- One returned a Cloudflare bot page: pnas.org.
- No 429 responses. No page asked me to do anything.

---

## Q1. The USGS photographs of Yungay and Huascarán (www.sciencebase.gov; library.usgs.gov)

**Answer [read at source].**
- **How I got the records.** ScienceBase answers. I read every record in the USGS Photographic Library that matches "Peru 1970": 36 records, through the catalogue API (parent item 519ba0a3e4b0e4e151ef5dd9).
  - Query: https://www.sciencebase.gov/catalog/items?parentId=519ba0a3e4b0e4e151ef5dd9&q=Peru+1970&format=json&max=150&fields=title,body,rights,identifiers,contacts,dates,files,tags,citation
  - A catalogue-wide search for "Yungay" returned 9 records, all among them.
- **Library page form:** https://library.usgs.gov/photo/#/item/<ScienceBase id>. This is a JavaScript app, so I did not request it.

**Photographer.** Every "pla" record names "Plafker, George" as Photographer and "U.S. Geological Survey" as Data Owner.
- He is confirmed as a USGS employee by ScienceBase item 66f6c895d34edb21c72946b6 (https://www.sciencebase.gov/catalog/item/66f6c895d34edb21c72946b6): "This is a collection of 23 photos taken by George Plafker, USGS, after a landslide from Mount Huascaran, Peru" … "(Photos by George Plafker, U.S. Geological Survey)".

**Rights statement**, the same on every record:
> "This USGS product is considered to be in the U.S. public domain. For further information on the USGS Information Policies and Instructions, refer to the Copyrights and Credits section on this web page: http://www.usgs.gov/laws/info_policies.html"

- The USGS policy itself (read by researcher F, peru-law-pictures.md §4.5) warns that non-USGS photographs on its sites may not be public domain. Two records below are exactly that case.

### 1.1 The Yungay and Huascarán records (captions verbatim from the "body" field)

| ID | Caption (verbatim, abridged only where marked …) | Photographer on record | Date on record | Largest file (px) | ScienceBase item |
|---|---|---|---|---|---|
| **pla00012** | "Lower part of the Huascaran debris avalanche: Yungay, Ranrahirea, Matacoto, Cemetery Hill in Yungay, overtopped ridge between the Rio Shacsha and Yungay. The combined Yungay and Ranrahirea debris lobes cover an area of about 8 kilometers and probably contain close to 50 million meters of material. June 1970." | Plafker, George | Taken 1970-06 | **5852 × 3800** (12.7 MB) | 51dda162e4b0f72b4471de8d |
| **pla00013** | "Site of the Yungay plaza showing the remains of the cathedral walls and four palm trees buried to a depth of 5 meters. The ridge that was overtopped by the Yungay debris lobe is visible in the distance. The wreckage in the right middle ground consists of a smashed bus and truck. June-July 1970." | Plafker, George | 1970 | **5876 × 3824** (11.5 MB) | 51dda165e4b0f72b4471de8f |
| **pla00009** | "Nevados Hascaran, showing the area overrun by the upper part of the debris avalanche (outlined by dashed line): Moraines, M, below Glacier 511 and between Rio Shacsha and Quebrada Armapampa, and areas splattered by airborn mud and boulders. June-July 1970." | Plafker, George | 1970 | **5948 × 3800** (12.7 MB) | 51dda15ae4b0f72b4471de87 |
| pla00015 | "Up the Rio Santa from 4 miles above Caras, showing the area inundated by the flood wave that originated at the Huascaran debris avalanche. The destructive wave overflowed the banks of the Rio Santa almost continuously to the coast, a distance of about 150 kilometers. June- July 1970." | Plafker, George | 1970 | 5944 × 3800 | 51dda16ae4b0f72b4471de93 |
| pla00014 | "Block of granodiorite estimated to weigh about 7,000 metric tons that was transported by the Huascaran debris avalanche and deposited near the Rio Santa west of Ranrahirca … The pole at the base of the block is 4 meters high. June-July 1970." | Plafker, George | 1970 | 5828 × 3448 | 51dda168e4b0f72b4471de91 |
| pla00010 | "Field west of the Rio Shacsha that was pockmarked by boulders hurled cross the Rio Shacsha valley." | Plafker, George | 1970 | 5924 × 3776 | 51dda15de4b0f72b4471de89 |
| pla00011 | "Impact crater 15 meters long, 11 meters wide, and 2.5 meters deep made by the large light-colored block." | Plafker, George | 1970 | 5732 × 3544 | 51dda160e4b0f72b4471de8b |
| pla00019 | "Large rockslide from the north side of Mevados [sic] Huascaran that dammed the outlet of upper Llanganuco Lake and buried a party of Czechoslovakian mountaineers." | Plafker, George | 1970 | 5948 × 3896 | 51dda177e4b0f72b4471de9b |
| pla00020 | "Slumping and fissuring in an irrigated field in the Rio Santa valley near Yungay." | Plafker, George | 1970 | 5972 × 3824 | 51dda179e4b0f72b4471de9d |
| **pla00008** | "Nevados Huascaran and the Huascaran debris avalanche that destroyed Yungay and Ranrahira. **Portion of figure 2, U.S. Geological Survey Circular 639.**" | Plafker, George | 1970 | 4407 × 6846 | 51dda157e4b0f72b4471de85 |
| **peru0007** | "Aerial view showing mountain range including Nevada Huascaran … killing more than 20,000 people - about 40 per cent of total death toll … **(Photo by Servicio Aerofotografico National) Published as figure 2 in U. S. Geological Survey. Circular 639.**" | none | 1970 | 4396 × 4150 | 51dd9d70e4b0f72b4471dab3 |
| **peru0004** | "Statue of Christ at Cemetery Hill overlooking Yungay, which together with 4 palm trees, is all that remains of the city. Peru. 1970." | none named | 1970 | **4206 × 3334** (7.5 MB) | 51dd9d6be4b0f72b4471daad |
| peru0006 | "Overturned bus on top of debris avalanche at site of former Plaza de Armas, Yungay. Depth of avalanche here is about 15 feet, Peru, 1970." | none named | 1970 | 4212 × 3467 | 51dd9d6ee4b0f72b4471dab1 |
| peru0008 | "A lobe of the Huascaran debris avalanche that now covers the former city of Yungay; the avalanche flowed over a 100-200 meter high ridge (arrow) between Yungay and Llanganuco Valley … Published as figure 4 in U. S. Geological Survey. Circular 639. 1970." | none named | 1970 | 5264 × 4011 | 51dd9d71e4b0f72b4471dab5 |
| peru0001 | "North Peak of Nevados Huascaran, the source of debris avalanche that buried the town of Yungay and Ronrajirca. An estimated 25-50 million cubic waters [sic] of and ice broke from the part of the peak in shadow." | none named | 1970 | 4088 × 3334 | 51dd9d67e4b0f72b4471daa7 |
| eib00361 | "Bus and truck were completely intermeshed by the Huascaran debris avalanche. Photo by G.E. Ericksen, 1970." | "Erickson, G.E." | 1970 | 3168 × 3187 | 51dc4189e4b0f81004b7af93 |
| MtHuascaran 1–23 | 23 colour slides by Plafker in one zip (see 1.3) | Plafker, George | 1970 | about 730 × 490 each | 66f6c895d34edb21c72946b6 |

- Other Plafker Peru records, not of Yungay: pla00016–18, pla00021–23, pla00027–28 (Caras, Recuay, Huallanca, Casma, Chimbote).
- None numbered pla00001–07 or pla00024–26 came up for Peru.
- File URLs take the form https://www.sciencebase.gov/catalog/file/get/<item id>?f=__disk__… The exact URLs of the three I fetched are in the request log, lines 5–8.

**Corrects yungay-ninio-nazca-titicaca.md:**
- ScienceBase is reachable.
- The records name the photographer, George Plafker, so the "pla" prefix inference is confirmed.
- The pixel sizes are now known.
- The matches round one could not make are: 51dda15ae4b0f72b4471de87 = pla00009; 51dda16ae4b0f72b4471de93 = pla00015; 51dda179e4b0f72b4471de9d = pla00020.

**Corrects yungay-ninio-nazca-titicaca.md (warning): pla00008 and peru0007 are probably not USGS photographs.**
- peru0007 is credited to the "Servicio Aerofotografico National", Peru's air-photo service, and is figure 2 of Circular 639.
- pla00008 is described as a "Portion of figure 2, U.S. Geological Survey Circular 639", even though its record names Plafker.
- Treat both as Peruvian State air photographs: **do not use**, whatever the rights line says.

**The "peru" series (peru0001–0014) names no photographer.**
- Two of them are figures in Circular 639, whose authors were USGS staff (Ericksen, Plafker) and one Peruvian (Fernández Concha). The figure credits in Circular 639 would settle each one, but pubs.usgs.gov is forbidden.
- Use them only with that flag (see peru0004 below).

### 1.2 The pictures I fetched and looked at

**A. pla00013, the buried plaza of Yungay, with the palms. BEST PICTURE.**
- **Saved:** /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V3/pla00013.jpg, **5876 × 3824 px**, RGB (a scan of a black-and-white print).
- **Licence:** US federal government work (USGS, photograph by George Plafker, 1970). Stated on https://www.sciencebase.gov/catalog/item/51dda165e4b0f72b4471de8f ("rights" field); employment per item 66f6c895d34edb21c72946b6.
  - Credit: "U.S. Geological Survey / photo by George Plafker".
- **What I see** (whole frame, plus crops c13_palms.jpg and c13_right.jpg):
  - A flat, lumpy plain of grey mud and debris fills the foreground, with scraps of paper or cloth and a few slabs.
  - Left of centre: **four tall palms** standing close together, one behind the others.
  - To their right: a fifth, shorter palm whose crown sits just above the mud (its trunk buried).
  - In the middle ground: a fallen palm lies across the debris with its fronds spread.
  - A pale slab like a fragment of wall stands among the palm trunks, and a pale block lies at left; the caption calls these "the remains of the cathedral walls". I cannot tell from the picture which piece is the cathedral.
  - Right: a crushed vehicle body, mud-caked, sits on a heap of debris. A ladder runs up its back, as on a bus roof rack, and timber beams stick out beneath it. Letters on its side are not legible even at full zoom (c13_bus.jpg). A twisted dark wreck lies to its left. The caption: "a smashed bus and truck".
  - People:
    - a woman in a hat, long skirt and shawl walks with a bundle in the left foreground;
    - another woman in white walks at far left;
    - two women walk at far right;
    - about six small figures stand or sit beyond the palms.
  - Background: a long pale scar of the ridge the flow overtopped, dark trees at right, and hills under cloud.
- **Sharpness:** at 100 % the print is soft (grain, no fine detail).
  - Excellent at 3 columns (155 mm ≈ 960 dpi equivalent).
  - Good at 6 columns (312 mm ≈ 480 dpi nominal; real detail nearer 250 dpi).
  - **Verdict: prints across 6 columns.**

**B. pla00012, the lower avalanche from the air, with Yungay, Ranrahirca and Cemetery Hill.**
- **Saved:** /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V3/pla00012.jpg, **5852 × 3800 px**.
- **Licence:** as A (item 51dda162e4b0f72b4471de8d).
- **What I see:**
  - An oblique air photograph. A pale tongue of debris pours from left to right across a valley of dark, hedged fields and splits around islands of farmland.
  - A river (the Santa) winds through the pale flood plain at right and top.
  - Brown, eroded mountains fill the top.
  - **The aircraft's wing edge cuts the lower-left corner**, and there is a white blemish near it: crop both.
- **Cemetery Hill:** the caption names it but the print marks nothing.
  - A small curved, terraced knoll stands inside the debris left of centre, about 58–62 % across and 64–68 % down (crops c12_centre.jpg, c12_100pct.jpg).
  - Its shape matches Plafker's colour slide 19 (1.3), in which a white statue stands on such a terraced mound. I think that knoll is Cemetery Hill, but **do not caption an arrow to it** without a map check.
- **Sharpness:** very soft at 100 %. **Verdict: 3 columns; 6 columns only if the paper accepts softness.**

**C. pla00009, Huascarán and the upper avalanche, with drawn labels.**
- **Saved:** /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V3/pla00009.jpg, **5948 × 3800 px**.
- **Licence:** as A (item 51dda15ae4b0f72b4471de87).
- **What I see** (whole frame, plus c09_peak.jpg):
  - The two snow summits of Huascarán under a pale sky. The left (north) summit has a great dark rock cliff on its face.
  - From below that cliff, a dashed black line outlines a fan of pale, scoured ground running down the whole slope to the bottom edge.
  - Pasted-on labels: "Glacier 511", "M" (three times), "Q. Armapampa", "R", "S" (three times) and an arrow.
  - Clouds and other ranges on the horizon.
  - The labels are part of the print, so the picture is a ready-made diagram.
- **Verdict:**
  - 6 columns possible; sharp enough at 3.
  - The caption must explain the labels or the paper must retouch them out. Retouching a US public-domain photograph is lawful; say "labels removed" if done.

**D. peru0004, the statue of Christ on Cemetery Hill, 1970. Strong, but flagged.**
- **Saved:** /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V3/peru0004.jpg, **4206 × 3334 px**.
- **Licence:**
  - The record carries the USGS public-domain line (https://www.sciencebase.gov/catalog/item/51dd9d6be4b0f72b4471daad), and its caption gives no non-USGS credit.
  - But it **names no photographer**. Its sister record peru0007 is a Peruvian air-force photograph.
  - **Flag:** probably taken by the USGS team (Plafker and Ericksen were there in June–July 1970), but unproven. Second choice only, credited "U.S. Geological Survey, 1970".
- **What I see** (whole frame, plus c04_statue.jpg and c04_niches.jpg):
  - A white-robed statue of Christ, arms raised and spread wide, stands on a globe on a dark square plinth at the top of a rubble-strewn hill.
  - Top right: a long curved wall of burial niches in three rows, many open and dark, with a small cross on top.
  - A flight of stone steps climbs the centre of the slope through broken stone, bricks and slabs.
  - Bottom right: smashed niche fronts. Bottom left: a tangle of broken boards and slabs, with a thin wooden pole.
  - Thin curved scratches cross the print.
- **Sharpness:** a grainy copy print. **Verdict: 3 columns; 6 columns would look soft.**

### 1.3 The 23 colour slides (Plafker), small

- **Saved:** /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V3/mthuascaran_zip/ (from the zip on item 66f6c895d34edb21c72946b6). Contact sheet: mthuascaran_sheet.jpg.
- **Size:** about 730 × 490 px each, so **one column at most**.
- **Licence:** USGS, photos by George Plafker (stated on the item).
- **Worth knowing:**
  - **Slide 19:** a colour air view of a mound with curved terraces and a **white statue with spread arms on top**, ringed by dark trees, with grey debris all round. This is Cemetery Hill seen from the air, by Plafker (crop c_mt19_statue.jpg).
  - **Slide 7:** a colour version of the palm scene (A).
  - **Slides 4, 22 and 23:** photographs of a coloured map and profile of the "1962" and "1970 DEBRIS AVALANCHE".
    - The map shows Yungay, Ranrahirca, Mancos, the Río Shacsha and the Nevados Huascarán.
    - The legend reads "LANDSLIDE-DAMMED LAKE", "SPATTER AREA", "SOURCE" and "MOVEMENT DIRECTION". The profile runs A–A′ from the Río Santa (about 2.5 km altitude) to 6+ km, marked "ICE" and "BEND IN PROFILE".
    - It is **the model for the paper's drawn map**. Do not print the slide; its published source is unidentified.

### 1.4 What the captions settle
- **The palms:** in 1970 there were **four** standing palms at the buried plaza (pla00013 caption, which I counted in the photograph, and peru0004 caption: "together with 4 palm trees").
- **The Christ statue:** it stood on Cemetery Hill in 1970 (peru0004; Plafker slide 19). See Q3 for whether it predates 31 May.
- **Depth of burial at the plaza:**
  - "5 meters" (pla00013);
  - "about 15 feet" (peru0006);
  - Andina 2020 says the cover is "hasta siete metros" and Andina 2014 says "20 metros". Use the USGS figure.
- **Caution on a 2024 USGS text.** Item 66f6c895d34edb21c72946b6 (written 2024 for the Highland collection) gives figures that clash with Plafker's own: "10 million cubic meters … about 80 million cubic meters … Yungay and its 25,000 inhabitants – many of whom had rushed into the church to pray". It cites no source. **Do not use these numbers or the church detail.**
  - The 1970 caption of peru0007 has "80 million cubic feet", a probable unit slip.

---

## Q2. The American Alpine Journal, 1971, "The Earthquake in Peru"

**Answer: [not settled: blocked].**
- https://publications.americanalpineclub.org/articles/12197124100/The-Earthquake-in-Peru redirects to https://americanalpineclub.org/publications/aaj/the-earthquake-in-peru/. The proxy refused that host (403, "this session's network settings don't allow this host"). Not retried.
- The other AAJ pages found (1962–63 Cordillera Blanca notes) would redirect the same way. Not requested.

What search snippets alone say (**via search, not quotable**):
- the article is by H. Adams Carter and others, *AAJ* 1971, pp. 241–260;
- magnitude 7.8, epicentre offshore near Chimbote, "some 70,000" killed;
- some 18,000 people of Yungay buried "under 35 to 50 feet of debris";
- "only 241 people who managed to get to the high ground of the cemetery were saved";
- the Czech base-camp avalanche at Llanganuco "was not the same avalanche which swept Yungay away";
- relief by the North American Andean Relief Mission;
- another AAJ snippet: the 1962 avalanche fell on "January 10, 1962", "initiated by the violent fall of a large section of the western edge of the icecap on Huascarán Norte".

**The 1962 warning.**
- A search snippet lists "David Bernays, Charles Sawyer" with Leif Patterson in a 1962 AAJ climbing note (Tullparaju).
- I found **no** source tying them to a warning about Yungay. The IGP's "dos geólogos norteamericanos" (round one) stands alone.
- **Print nothing about Bernays and Sawyer.** If the warning is printed, use the IGP's words with its credit.
- The stadium and circus: nothing found in the AAJ snippets.

---

## Q3. andina.pe: Yungay, the frog die-off, Maria Reiche, and Andina's terms

All read at source [read at source]. Dates are from each page's "datePublished". Andina's text is copyright Editora Perú (see the terms below): paraphrase, and quote only short passages with credit.

### 3.1 The articles
1. **"Recuerdan aluvión que sepultó la ciudad de Yungay en terremoto de 1970"**, Andina, **27 May 2014**. It presents itself as a special published in *El Peruano*.
   - URL: https://andina.pe/agencia/noticia-recuerdan-aluvion-sepulto-ciudad-yungay-terremoto-1970-507618.aspx
   - "Solo se salvaron 300 personas de un pueblo de 20,000 habitantes. Se salvaron ellos, junto a un ómnibus, un Cristo y cuatro palmeras." [our translation: "Only 300 people were saved from a town of 20,000. They were saved, along with a bus, a Christ and four palm trees."]
   - "El circo itinerante Verolina, instalado en lo alto del cerro Atma cobijó a centenares de niños" [our translation: "The travelling circus Verolina, set up on top of Cerro Atma, sheltered hundreds of children"].
   - "Otro grupo de 90 personas logró salvar su vida … en el cementerio, a solo 700 metros de la plaza de armas" [our translation: "Another group of 90 people saved their lives … in the cemetery, only 700 metres from the main square"].
   - Many orphans were adopted by foreign families.
   - The photographer Norman Córdova arrived the next day: "Lo que más recuerdo son las manos, pies y zapatos que sobresalían entre los escombros" [our translation: "What I remember most are the hands, feet and shoes sticking out of the rubble"].
   - The World Cup context: Peru's debut against Bulgaria was two days away.
2. **"Cementerio de Yungay, la memoria del devastador terremoto de 1970"**, Andina, **31 May 2019**.
   - URL: https://andina.pe/agencia/noticia-cementerio-yungay-memoria-del-devastador-terremoto-1970-753978.aspx
   - "quedaron en pie el cementerio y cuatro palmeras; en memoria de sus miles de víctimas se levantó la imagen del Cristo Redentor con las manos extendidas" [our translation: "the cemetery and four palm trees were left standing; in memory of its thousands of victims the image of Christ the Redeemer with outstretched hands was raised"].
   - The new town lies 1.5 km from the cemetery.
   - The camposanto is a place of pilgrimage, with gardens of roses and *retama* and crosses where houses stood.
   - A tourism project, "Mejoramiento y creación de los servicios turísticos públicos del camposanto de Yungay", cost S/ 13,218,466 and was expected to be ready in January 2019. It includes an interpretation centre, a viewpoint and "una escultura en el ingreso principal que conmemora a las víctimas". Not verified as opened; if printed, give the year.
3. **"Los tres terribles minutos que sepultaron Yungay [crónica]"**, by José Vadillo Vila, Andina, **31 May 2020**.
   - URL: https://andina.pe/agencia/noticia-los-tres-terribles-minutos-sepultaron-yungay-cronica-799559.aspx
   - "el Cristo Blanco, de once metros, coloso de los brazos abiertos, que desde la cima del cementerio domina lo que fue" [our translation: "the White Christ, eleven metres high, a colossus with open arms, which from the top of the cemetery looks over what was"].
   - "El Cristo Blanco cobijó a 92 yungayinos que … escalaron a la cima de aquella necrópolis … Fueron rescatados tres días después por helicópteros." [our translation: "The White Christ sheltered 92 people of Yungay who … climbed to the top of that necropolis … They were rescued by helicopter three days later."]
   - "los huérfanos de Yungay, que se quedaron aquella tarde en el estadio del pueblo, donde había asistido para ver la función del circo 'Verolina'" [our translation: "the orphans of Yungay, who stayed that afternoon at the town's stadium, where they had gone to see the show of the circus 'Verolina'"].
   - Also:
     - "En 90 segundos fenecieron sepultados más de 20 mil personas";
     - Ranrahirca's first avalanche in 1962;
     - helicopters could not land until Tuesday 2 June, because of the dust;
     - five days later *El Peruano* printed the air-force photograph marked "Aquí estuvo Ranrahirca" and "Aquí estuvo Yungay";
     - the Sistema de Defensa Civil was created in 1972.
4. **"¿Qué ocurrió el 31 de mayo de 1970 y por qué es la peor tragedia en la historia peruana?"**, Andina, **31 May 2026** (it quotes the IGP's Hernando Tavera).
   - URL: https://andina.pe/agencia/noticia-que-ocurrio-31-mayo-1970-y-por-es-peor-tragedia-la-historia-peruana-1077179.aspx
   - 3:23 p.m.; M 7.9; "más de 70,000 fallecidos"; "la desaparición de otros 20,000 habitantes de Yungay"; about 40 million m³; "en escasos 3 minutos".
   - It repeats the 2019 wording that the Christ "se levantó" in memory of the victims.
   - **Mateo Casaverde**, the Peruvian seismologist, was visiting "junto a una delegación de expertos de la ex-Yugoslavia". He led them up to the cemetery "apenas segundos después que el aluvión pasara a unos metros de sus pies" [our translation: "barely seconds after the flow passed a few metres from their feet"].
   - **The commemoration:** every 31 May is the "Día de la solidaridad y de la reflexión sobre los desastres naturales", with a national multi-hazard drill (Simulacro Nacional Multipeligro).
   - Error to avoid: Andina (2019, 2026) says the avalanche came from the "nevado Ranrahirca". There is no such peak: the USGS and the IGP say the north peak of Huascarán.
5. **"Puno: Serfor investiga muerte de más de 10,000 ranas en río Coata"**, Andina, **17 October 2016**.
   - URL: https://andina.pe/agencia/noticia-puno-serfor-investiga-muerte-mas-10000-ranas-rio-coata-635777.aspx
   - SERFOR investigated the death of "más de 10,000 ranas", reported by Maruja Inquilla Sucasaca for the Comité de Lucha contra la contaminación del río Coata.
   - The Río Coata flows into Lake Titicaca at the Bay of Chucuito, north of Puno.
   - At the first sampling point, about 500 dead frogs lay along 200 m, with gulls feeding on them. They were identified as "Telmatobius spp., conocidas como rana gigante del Titicaca".
   - Some 10,000 are presumed affected over about 50 km, from the Ccacachi bridge to the lake. Solid waste and sludge were seen.
   - Samples went to specialists Roberto Elías and Enrique Ramos "del Zoológico Denver".
   - **Confirms round one's October 2016 date.** The cause is not given in this note: print "pollution was suspected", not a cause.
6. **"¿Quién fue María Reiche y cuál es su aporte para conocer y conservar las Líneas de Nasca?"**, by Luis Zuta Dávila, Andina, **15 May 2025**.
   - URL: https://andina.pe/agencia/noticia-quien-fue-maria-reiche-y-cual-es-su-aporte-para-conocer-y-conservar-las-lineas-nasca-985710.aspx
   - **Life:**
     - born 15 May 1903 in Dresden;
     - graduated 1928;
     - came to Peru in 1932 to teach the children of the German consul in Cusco;
     - went home in 1936 and came back at the end of 1937;
     - met Paul Kosok, who took her to the lines in 1941.
   - **Honours and death:**
     - given Peruvian citizenship in 1993;
     - died **8 June 1998** at El Ingenio, near the lines;
     - posthumously given the Orden El Sol del Perú.
   - **Her own words, as quoted:** "Me casé con Nasca y así soy feliz" ("I married Nasca and so I am happy").
   - **The lines' protection:**
     - she hired private guards with her own money;
     - the lines were declared a national monument by Ley 6634 of June 1929;
     - inscribed on the World Heritage List on 17 December 1994, at the Committee's 18th session;
     - renamed "Líneas y Geoglifos de Nasca y Palpa" in 2016;
     - "más de 800" figures over 75,358 ha. If printed, give the year: Andina, 2025.
   - **Corrects yungay-ninio-nazca-titicaca.md 4.1:** Reiche's death date, 8 June 1998, is now [read at source: Andina 2025], no longer Wikipedia-only.

### 3.2 The answers
- **Survivors:**
  - "cerca de 300" (IGP 2020, gob.pe; Andina 2014);
  - on the cemetery hill, **92** (Andina 2020) or **90** (Andina 2014);
  - "241" (AAJ 1971) is via search only.
  - **Print "about 300 survived; some ninety of them on the cemetery hill".**
- **The palms:** **four**, in 1970 (USGS captions; the photograph) and in every Andina article.
  - Today's count (one, per Mincetur via search) is not settled.
  - Print "four palm trees of the old plaza survived".
- **The Christ statue: it stood before the avalanche.**
  - USGS peru0004 shows the statue intact on its plinth in 1970, among smashed tombs. Plafker's 1970 air slide shows it from above.
  - Andina 2014 lists "un Cristo" among what survived.
  - Andina 2020 says it "sheltered" the 92.
  - Andina 2019 and 2026 say it was "raised in memory of the victims". **The 1970 photographs contradict that**, unless a later statue replaced it.
  - Andina 2020's "eleven metres" may describe a later or rebuilt statue. Not settled: compare peru0004 with a modern photograph before printing a height.
  - **Corrects yungay-ninio-nazca-titicaca.md 1.4: the statue was there on 31 May 1970.** Print "survivors climbed the cemetery hill beneath its statue of Christ".
- **The circus:** named "Verolina" in both Andina 2014 and 2020.
  - Location: "en lo alto del cerro Atma" (2014) against "el estadio del pueblo" (2020). Mincetur, via search, also says the stadium, "a 700 metros de la plaza mayor".
  - **Print "a travelling circus, the Verolina, near the stadium on the edge of town" or simply "at a circus on higher ground".** Never "Cucharita".
- **The memorial:** the old town is the "Campo Santo de Yungay", a cemetery and place of pilgrimage. Tourist works were finished about 2019 (Andina 2019).
- **The commemoration:** 31 May, "Día de la solidaridad y de la reflexión sobre los desastres naturales", with a national drill each year (Andina 2026; INDECI note 098-2025, Q4).

### 3.3 Andina's terms of use [read at source]
- **Terms page:** https://andina.pe/agencia/legal/andinatyc.html
  - Oddly, it is headed "TÉRMINOS Y CONDICIONES DE USO DEL APLICATIVO SIS ASEGÚRATE E INFÓRMATE", a copy-paste of app terms.
  - "PRIMERO: DERECHOS DE AUTOR: EDITORA PERU SE RESERVA TODOS LOS DERECHOS … se encuentra expresamente prohibido, el empleo, modificación, reproducción, distribución o cualquier otro acto de disposición de los derechos de autor involucrados sin el consentimiento expreso de EDITORA PERU, salvo en los casos permitidos por ley." [our translation: "Editora Perú reserves all rights … the use, modification, reproduction, distribution or any other disposal of the copyright involved is expressly forbidden without Editora Perú's express consent, except where the law allows."]
  - Every page footer: "© 2025 Agencia Peruana de Noticias. Todos los derechos reservados."
- **A script in the article pages** shows a pop-up headed "Derechos de imagen": "© ANDINA / Editora Perú. Reproducción permitida colocando el crédito de manera obligatoria."
  - This contradicts the terms page. It is not a CC licence, and many Andina photographs are credited to third parties ("Foto: Cortesía Erick Flores Navarro").
- **Rule for the paper:**
  - **no Andina photographs** ("unclear" = not allowed);
  - facts from Andina, with credit, in our own words;
  - quotations short.

---

## Q4. The death toll of 31 May 1970

**The institutional figure to print [read at source]:**
- INDECI, Peru's civil-defence institute: **"más de 70 mil víctimas mortales"** [our translation: "more than 70,000 dead"].
  - Nota de Prensa N.º 098-2025-INDECI, 28 May 2025.
  - URL: https://www.gob.pe/institucion/indeci/noticias/1177413-indeci-verifica-preparacion-en-ancash-y-coordina-simulacro-nacional-multipeligro-en-conmemoracion-del-sismo-de-1970
  - Print: "more than 70,000 people died (INDECI)".

**Other figures, for the record:**
- **IGP (Tavera), 4 June 2020:** "No se sabe cuántos perdieron la vida, pero se salvaron cerca de 300 personas".
  - URL: https://www.gob.pe/institucion/igp/noticias/177255-yungay-50-anos-despues-de-un-desastre [read at source]
- **USGS in 1970** (Circular 639 caption, as given on ScienceBase peru0007): the Yungay–Ranrahirca avalanche was "killing more than 20,000 people - about 40 per cent of total death toll", which implies a total of about 50,000 as reckoned in 1970 [read at source].
- **INDECI's statistical compendium:** 67,000, and "about 50,000 dead and 20,000 missing" in another INDECI document [both via search; portal.indeci.gob.pe is not on the allowlist].

**Yungay:**
- USGS (abstract of Plafker, Ericksen and Fernández Concha, 1971; read by round one): "a loss of more than about 18,000 lives" in Yungay and Ranrahirca together.
- USGS Circular 639 (1970): "more than 20,000", again Yungay and Ranrahirca.
- Andina (2014, 2020, 2026): "20,000" or "más de 20 mil" for Yungay.
- **Print "more than 18,000 people in Yungay and Ranrahirca (US Geological Survey)".** Do not print a figure for Yungay alone as exact.

**Corrects yungay-ninio-nazca-titicaca.md 1.1:**
- the institutional total is INDECI's "more than 70,000", read at source;
- drop "about 67,000 [from memory, USGS]";
- the IGP time is 3:23 p.m. (Andina 2014 has 15:25).

---

## Q5. Carrillo 1892: the page of "El Niño"

**[page image seen]** Item boletndelasocied2189soci (BHL scan, AMNH Library, 350 ppi). Server ia800800.
- **Licence:** "Public domain. The BHL considers that this work is no longer under copyright protection." (https://archive.org/metadata/boletndelasocied2189soci)
- Published Lima 1892; Carrillo is long dead. Public domain.

**The naming passage: p. 84, leaf 92. Confirmed.**
- Page image: https://ia800800.us.archive.org/BookReader/BookReaderImages.php?zip=/13/items/boletndelasocied2189soci/boletndelasocied2189soci_jp2.zip&file=boletndelasocied2189soci_jp2/boletndelasocied2189soci_0092.jp2&id=boletndelasocied2189soci&scale=1
- Saved full size: /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V3/carrillo_0092_full.jpg, **1955 × 3071 px**. Header "— 84 —". Zoom: c_carr_nino.jpg.
- Exact Spanish as printed. "*Niño*" is in italics both times; accents as printed ("mas", "platanos" without accents; "Tumbes" without accent, checked at 3× zoom):

> "Los marinos paiteños que navegan frecuentemente cerca de la costa y en embarcaciones pequeñas, ya al norte ó al sur de Paita, conocen esta corriente y la denominan corriente del *Niño*, sin duda porque ella se hace mas visible y palpable después de la Pascua de Navidad. Esta contra–corriente me parece que tiene su origen cerca ó en el mismo golfo de Guayaquil; de manera que en ciertas épocas, particularmente en verano, se encuentran en las inmediaciones de la costa norte del Perú, hojas de palmeras, de platanos, naranjas y muchos otros objetos que las aguas del río Guayaquil y de Tumbes conducen al mar, y que la corriente del *Niño*, suelen arrastrar hasta la latitud de Sechura y Pacasmayo."

- [our translation]: "The seamen of Paita, who often sail close to the coast in small boats, north or south of Paita, know this current and call it the current of the *Niño* [the Christ Child], no doubt because it becomes more visible and palpable after Christmas. This counter-current seems to me to start near, or in, the Gulf of Guayaquil itself; so that at certain times, particularly in summer, palm leaves, bananas, oranges and many other things that the Guayaquil and Tumbes rivers carry to the sea are found off the north coast of Peru, and the *Niño* current carries them as far as the latitude of Sechura and Pacasmayo."
- **The next paragraph, same page:**

> "Esta contra–corriente es muy poco sensible por su velocidad y no puede ser resultado de los vientos del N. como lo suponen algunos marinos, porque estos vientos no son frecuentes en esas latitudes, y porque de suponerlo así, era necesario aceptar que su acción fuese suficientemente activa para vencer la resistencia que opondría la corriente Humboldt hasta dominarla y formar la contra–corriente del *Niño*."

- [our translation]: "This counter-current is very slight in its speed, and cannot be the result of the north winds as some seamen suppose, because those winds are not frequent in those latitudes, and because, if we supposed so, we would have to accept that their action was strong enough to overcome the resistance the Humboldt current would put up, until it mastered it and formed the counter-current of the *Niño*."

**The "21 °C": p. 79, leaf 87. Present and confirmed.**
- Page image saved at half size: /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V3/carrillo_0087_s2.jpg (978 × 1536). Header "— 79 —". Zoom: c_carr_21.jpg.

> "Humboldt encontró la temperatura del Callao casi uniforme, y solo la notó 0'7 más fría durante la noche que durante el día. En el curso de estos estudios, sobrevino un singular fenómeno: una ola enorme que bañó súbitamente la costa, haciendo enfriar las aguas del mar en algunos décimos de grado. Desde principios de Noviembre hasta fines de Diciembre, observó que la temperatura de la superficie del mar del Callao, de una manera gradual, subía hasta 21° C., cuyo hecho ha sido confirmado plenamente por Duperry."

- [our translation]: "Humboldt found the temperature at Callao almost uniform, and noted it only 0.7 degrees colder at night than in the day. In the course of these studies a strange thing happened: an enormous wave suddenly washed over the coast, cooling the sea by a few tenths of a degree. From early November to the end of December he observed that the temperature of the sea surface at Callao rose gradually to 21 °C, a fact fully confirmed by Duperry."
- The same page has the naming of the current: "Esta inmensa y fría corriente es á la que los géografos denominan *corriente peruana*, con más propiedad geográfica, y de *Humboldt*, otros, con más justicia histórica: débele este último nombre, á la circunstancia de haber sido este sabio, quien primero la observó en el otoño de 1802." (as round one, now seen on the page).
- The man Carrillo has accompanying Humboldt is printed "**Berhaus**".

**Corrects yungay-ninio-nazca-titicaca.md 2.2–2.3:**
- p. 84 confirmed; the leaf is 92.
- The 21 °C passage is on **p. 79** (leaf 87).
- The OCR's "Dupertry" is "**Duperry**" on the page (probably the French navigator Duperrey [from memory]).
- The OCR's "corriente del Vizo" is "corriente del *Niño*", italic.
- The 21 °C is Carrillo's report of Humboldt, not Humboldt's own figure. *Cosmos* gives 60 °F against 81.5–83.7 °F.
- **For print:** the p. 84 page works as a facsimile across 3 columns (1955 px over 155 mm ≈ 320 dpi). Crop to the paragraph for 2 columns.

---

## Q6. Annie Peck's photographs of Yungay (*A Search for the Apex of America*, 1911)

**Answer [page image seen]: the plate exists, but in this scan the photographs are blank.**
- Item asearchforapexa00peckgoog (Google scan of a University of Michigan copy). Server ia800600.
- **Leaf 245** is the only Yungay plate. It **faces p. 181**: I saw leaf 247 = p. 181, and leaf 171 = p. 129.
  - Upper caption: "Procession in Plaza, Yungay, before bull fight".
  - Lower caption: "Bull fight, Yungay".
  - Credit line: "Copyright, 1908, Annie S. Peck".
  - Page image URL: https://ia800600.us.archive.org/BookReader/BookReaderImages.php?zip=/29/items/asearchforapexa00peckgoog/asearchforapexa00peckgoog_jp2.zip&file=asearchforapexa00peckgoog_jp2/asearchforapexa00peckgoog_0245.jp2&id=asearchforapexa00peckgoog&scale=1
  - Saved: /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V3/peck_0245_full.jpg, **3367 × 5204 px**, greyscale.
- **What I see:** a white page with the two captions, the credit line, a "UofM" perforation stamp and "Digitized by Google". **Both photographs are missing.**
  - Pixel check: the lower picture area is pure white (every pixel 255); the upper area has 109 non-white pixels out of 3.36 million.
  - Google's processing dropped the halftones.
  - **This scan cannot give the "before" picture.**
- **No other Yungay plate.** The other captions in the book (from the OCR) are not of the town:
  - Hornillos;
  - "Mt. Huascarán from 10,000 feet" (Harper & Brothers copyright 1906/1909);
  - Llanganuco Gorge;
  - South peak of Huascarán from the east;
  - Indian porters;
  - Highest camp;
  - Señor Pezet at Chimbote.
- **Another scan exists:** https://archive.org/details/searchfortheapexofamerica2303 ("Scan originally from Harvard Library", Public Domain Mark, 535 images; metadata read at source).
  - Its servers, **ia600906 and ia800906, are not on the allowlist**, so it was not fetched and its plates are unseen.
  - Page image form: https://ia800906.us.archive.org/BookReader/BookReaderImages.php?zip=/26/items/searchfortheapexofamerica2303/searchfortheapexofamerica2303_jp2.zip&file=searchfortheapexofamerica2303_jp2/searchfortheapexofamerica2303_NNNN.jp2&id=searchfortheapexofamerica2303&scale=1
  - The leaf is unknown, probably near 245–260. Find it by the caption "Procession in Plaza, Yungay".
  - If it is also a Google scan, its plates may be blank too.
- **Peck's dates:** 1850–1935. The archive.org metadata's creator field, from the University of Michigan catalogue, reads "Peck, Annie S. (Annie Smith), 1850-1935" [read at source].
- **Licence basis:**
  - Published in New York in 1911, before 1931: public domain in the US.
  - Peck died in 1935: life + 70 ended on 31 December 2005, so it is public domain in Peru (DL 822 art. 52) and in life + 70 countries.
  - The plate's own line, "Copyright, 1908, Annie S. Peck", names her as the owner.
  - Even if a companion pressed the shutter, a Peruvian "mere photograph" right (art. 144) ran out decades ago.
- **Corrects yungay-ninio-nazca-titicaca.md 1.11.3:**
  - the plate faces **p. 181** (leaf 245), not "about p. 180";
  - in the Google scan **its photographs are blank**;
  - the "before" picture remains unseen. Open question 1.

---

## Q7. Sakai 2024 (Nazca) and Williams 2020 (condor)

**Sakai et al. 2024:** left to V2, as instructed. **www.pnas.org answered me with a Cloudflare "Just a moment..." bot page**, so V2 cannot read it there either.

**Williams et al. 2020: [not settled: pnas.org bot page].**
- I requested https://www.pnas.org/doi/10.1073/pnas.2007222117 (a wrong DOI of my own). The 403 "Just a moment…" Cloudflare challenge came back before any article. Per the rules I stopped using pnas.org.
- **The correct reference** (via search, NASA ADS): Williams, Shepard, Holton, Alarcón, Wilson and Lambertucci, "Physical limits of flight performance in the heaviest soaring bird", *PNAS* 117 (30): 17884–17890, July 2020, **doi 10.1073/pnas.1907360117**.
- **The figures, via search only** (abstract snippets from ADS, the Swansea repository and the author PDF):
  - more than 216 hours of flight recorded with every wingbeat;
  - condors flapped for about **1 %** of flight time;
  - most flapping at take-off: ">75 %" in the PDF, ">70 %" in the repository record, which disagree;
  - "One bird flew for >5 h without flapping, covering ∼172 km."
- **Print, if at all:** "one tagged condor soared for more than five hours and about 172 km without a wingbeat (Williams et al., PNAS, 2020)".
  - The birds were tagged in Patagonia, Argentina [from memory/teaser; unchecked]. A Peru page must not imply a Peruvian bird.

---

## Q8. Cousteau and Titicaca: the year

**[not settled: no openable source gives the date of the expedition].**
- **Read at source** (https://archive.org/metadata/threeadventuresg00cous/metadata): Jacques Cousteau and Philippe Diolé, *Three Adventures: Galápagos, Titicaca, the Blue Holes* (Garden City, N.Y.: Doubleday, **1973**), "Translation of Trois aventures de la Calypso".
  - Lending only ("access-restricted-item": true); text not readable.
  - Four other copies on archive.org are also 1973 (French and English).
- **The claims:**
  - "1973" (National Wildlife Federation, via search, round one) is very likely the **book's** year, not the dive's;
  - SERNANP says "en 1970 una expedición dirigida por Jacques Yves Cousteau" reported frogs up to 50 cm and 1 kg [institutional via search; biodiversidadanp.sernanp.gob.pe is not on the allowlist];
  - "late 1960s" [Wikipedia-only via search].
- **Print:** "Jacques Cousteau's divers, who explored the lake and described it in a book of 1973". Give no year for the dives.

---

## Pictures: summary for the editor

| Rank | Picture | Saved path | Pixels | Licence basis (URL) | Columns |
|---|---|---|---|---|---|
| 1 | pla00013: buried plaza of Yungay, four palms, wrecked bus, women walking (Plafker, June–July 1970) | /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V3/pla00013.jpg | 5876 × 3824 | US federal work, USGS, photo by George Plafker (https://www.sciencebase.gov/catalog/item/51dda165e4b0f72b4471de8f; 66f6c895d34edb21c72946b6) | **6** |
| 2 | pla00009: Huascarán's north peak and the avalanche path, with labels (Plafker, 1970) | …/dl/V3/pla00009.jpg | 5948 × 3800 | as above (item 51dda15ae4b0f72b4471de87) | 6 (labels to explain or retouch) |
| 3 | pla00012: the debris fan over Yungay and Ranrahirca from the air (Plafker, June 1970) | …/dl/V3/pla00012.jpg | 5852 × 3800 | as above (item 51dda162e4b0f72b4471de8d) | 3 (soft); crop the wing |
| 4 | peru0004: statue of Christ over the smashed cemetery (USGS, 1970, photographer not named) | …/dl/V3/peru0004.jpg | 4206 × 3334 | USGS public-domain line on item 51dd9d6be4b0f72b4471daad; **photographer unnamed: flag** | 3 |
| 5 | Carrillo 1892, p. 84: the first printed "corriente del Niño" | …/dl/V3/carrillo_0092_full.jpg | 1955 × 3071 | published 1892; BHL "Public domain" (archive.org metadata) | 3 |
| 6 | Plafker slides 7, 19: palms in colour; Cemetery Hill from the air | …/dl/V3/mthuascaran_zip/ | about 730 × 490 | USGS, Plafker (item 66f6c895d34edb21c72946b6) | 1 |
| model only | coloured map and profile of the 1962 and 1970 avalanches (slides 4, 22, 23) | …/dl/V3/mthuascaran_zip/MtHuascaran23.jpg | about 735 × 498 | source unidentified | do not print; draw from it |

**Do not use:**
- pla00008 and peru0007: the Servicio Aerofotográfico Nacional photograph, figure 2 of Circular 639.
- Any Andina photograph.
- Peck leaf 245 in the Google scan: blank.

---

## Blocked

| Host / URL | What it would have given | Importance (1–3) |
|---|---|---|
| americanalpineclub.org: proxy 403 after a redirect from https://publications.americanalpineclub.org/articles/12197124100/The-Earthquake-in-Peru to https://americanalpineclub.org/publications/aaj/the-earthquake-in-peru/ | *AAJ* 1971 at source: the 241 on the cemetery, the circus, any 1962 warning | 2 |
| www.pnas.org: Cloudflare bot page (403 "Just a moment…") for https://www.pnas.org/doi/10.1073/pnas.2007222117 | Williams et al. 2020 at source (correct DOI 10.1073/pnas.1907360117); also Sakai et al. 2024 for V2 | 2 |
| ia600906 / ia800906.us.archive.org (not on the allowlist; not requested): searchfortheapexofamerica2303, Harvard copy of Peck 1911 | Peck's photographs of Yungay's plaza in 1904, the "before" picture, if its plates are not blank | 3 |
| pubs.usgs.gov (forbidden; not requested): https://pubs.usgs.gov/circ/1970/0639/report.pdf | figure credits for the "peru" series (peru0004), and Circular 639's own figures | 2 |
| portal.indeci.gob.pe, biodiversidadanp.sernanp.gob.pe, consultasenlinea.mincetur.gob.pe, www.elperuano.pe (not on the allowlist; seen via search only) | INDECI's compendium (67,000); SERNANP on Cousteau (1970); Mincetur and El Peruano on the circus at the stadium | 1 |

## Open questions

1. **The "before" picture of Yungay.** Peck's plate is blank in the Google scan. Someone must open the Harvard scan (searchfortheapexofamerica2303, server ia800906) or another copy. If it too is blank, there is no "before" photograph. Use a drawn plan instead.
2. **Who took peru0004** (the Christ statue)? The figure credits in USGS Circular 639 would say. Until then it is second choice, credited "U.S. Geological Survey, 1970".
3. **Is today's eleven-metre "Cristo Blanco" (Andina 2020) the statue in the 1970 photograph,** or a later one? Andina 2019/2026's "se levantó en memoria" suggests a rebuilding. Do not print a height.
4. **The circus:** stadium (Andina 2020; Mincetur via search) or Cerro Atma (Andina 2014)? Print "on higher ground at the edge of town".
5. **The 1962 warning:** who gave it remains unproven. Bernays and Sawyer appear in AAJ only as 1962 climbers (via search).
6. **Cousteau's year:** unknown. The 1973 is the book's year.
7. **Williams 2020:** the exact abstract wording and the take-off share (>70 % or >75 %) need the paper itself.
