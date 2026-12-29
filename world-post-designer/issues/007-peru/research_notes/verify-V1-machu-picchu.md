# Verify V1: Machu Picchu (front page and page 2). Yale records, the park authority, Burger 2021, Lizárraga, death dates, pictures, the earthquake sidebar, the Yale return

Checking agent V1, Issue 007 · Peru. This file checks round one's ledger **front-machu-picchu.md** (researcher A), and §0 and §2 of **peru-law-pictures.md** (researcher F), at source. No newspaper copy is drafted here.

**Tags**
- [read at source]: I opened the page or file myself with curl and read the text.
- [page image seen]: I looked at the scanned page with the Read tool, and cropped and zoomed where it matters.
- [not settled: why]
- "Via search" or "snippet" means a search-engine or archive.org full-text snippet only, not the document.

**Files**
- Downloads (untrusted data): /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V1/
- Request log: /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V1/_requests.log
- Scripts, in /tmp/claude-0/s/504754327388/scratchpad/issue007/scripts/:
  - V1_get.sh (logged curl, 3 s pause, the brief's User-Agent)
  - V1_html2txt.py (HTML to text)
  - V1_crop.py and V1_bbox.py (crop and rotate; find the photograph's box)
  - V1_fts.py (prints archive.org full-text hits)
  - round one's A_view.py, reused for zoom views
  - All run with python3 -I.
- Reused without new requests:
  - F's *Inca Land* text: /tmp/claude-0/s/504754327388/scratchpad/issue006/dl-F/inca_land_pg10772.txt
  - F's NG 1913 OCR: /tmp/claude-0/s/504754327388/scratchpad/issue006/dl-F/wonderland.txt
  - A's Harper's OCR: /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/A/harpers126.txt
  - F's RM 431-2026 text: /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/F/elperuano_2581609-1.txt

**Requests**
- 54 curl requests, numbered 1–54 in the log. Number 2 was a header-only check of a Yale record.
- 5 web searches. No WebFetch.
- Total 59, against a budget of about 60.
- **One bot page:** collections.library.yale.edu answered with an AWS WAF challenge (HTTP 202, empty body, `x-amzn-waf-action: challenge`). I stopped using that host after two requests.
- archive.org's full-text search failed three times (HTTP 400, "FTS API request failed … 502"), at requests 32, 34 and 36. I stopped using it.
- No 429 responses. No proxy refusals. No fetched page asked me to do anything.

## The main source found in this round: the park authority's own research volumes

The park authority's site, www.machupicchu.gob.pe, serves both volumes of *Machupicchu. Investigaciones interdisciplinarias* as 38 article PDFs:
- Fernando Astete and José M. Bastante (eds), Tomos I and II, Ministerio de Cultura / DDC Cusco, 1st ed. September 2020.
- The list is in the site's WordPress media API: https://www.machupicchu.gob.pe/wp-json/wp/v2/media?search=Art.&per_page=100&_fields=id,date,title,source_url,mime_type . I saved it as mp_media_art.json.

The volumes carry "Queda prohibida la reproducción total o parcial…". **Paraphrase them, quote short phrases only, and credit them.**

Articles used below, all [read at source]:
- **Art. 01.** José M. Bastante (archaeologist, director of the park's research programme, PIAISHM), "Los trabajos de las Expediciones Peruanas de Yale en la llaqta de Machupicchu", Tomo I, pp. 25–57.
  - Originally in *Estudios Latinoamericanos* 36–37 (2016–17), pp. 27–67.
  - It draws on Erdis's and Lanius's unpublished journals at Yale (MS 664) and on Cosio 1912.
  - https://www.machupicchu.gob.pe/wp-content/uploads/2022/02/01-Art.-Los-trabajos-de-las-Expediciones-Peruanas-de-Yale-en-la-llaqta-de-Machupicchu.pdf
- **Art. 03.** Richard L. Burger, "Nuevos alcances científicos sobre la vida diaria en Machupicchu", Tomo I, from p. 77.
  - A translation of "Scientific Insights into Daily Life at Machu Picchu", ch. VI of Burger and Salazar (eds), *Machu Picchu: Unveiling the Mystery of the Incas* (Yale UP, 2004).
  - https://www.machupicchu.gob.pe/wp-content/uploads/2022/02/03-Art.-Nuevos-alcances-científicos-sobre-la-vida-diaria-en-Machupicchu.pdf
- **Art. 11.** Kenneth R. Wright and Alfredo Valencia Zegarra, "Machu Picchu: maravilla de la ingeniería civil", Tomo I, from p. 335. An extract of the Spanish edition of the 2000 ASCE book.
  - https://www.machupicchu.gob.pe/wp-content/uploads/2022/02/11-Art.-Machu-Picchu-maravilla-de-la-ingeniería-civil.pdf
- **Art. 15.** Jesús Puelles Escalante (civil engineer), "Ingeniería inka de Machupijchu", Tomo I, from p. 409. Condensed from his book *Machupijchu. Arquitectura e ingeniería inka* (Lima, 2010).
  - https://www.machupicchu.gob.pe/wp-content/uploads/2022/02/15-Art.-Ingeniería-inka-de-Machupijchu.pdf
- **Art. 33.** Donato Amado Gonzales, "La ciudad de San Francisco de Victoria de Vilcabamba y el pueblo antiguo del Ynga nombrado Huaynapicchu", Tomo II, pp. 361–375.
  - Originally in Decoster and Ziółkowski (eds), *Vilcabamba entre arqueología, historia y mito* (2016).
  - https://www.machupicchu.gob.pe/wp-content/uploads/2022/02/33-Art.-La-ciudad-de-San-Francisco-de-Victoria-de-Vilcabamba-y-el-pueblo-antiguo-del-Ynga-nombrado-Huaynapicchu.pdf
- **Art. 38.** Sara Manco, Renée Braden and Matthew Piscitelli (National Geographic Society), "Una vista desde la bóveda: fotos de las expediciones a Perú de la National Geographic Society-Yale University", Tomo II.
  - https://www.machupicchu.gob.pe/wp-content/uploads/2022/02/38-Art.-Una-vista-desde-la-bóveda-fotos-de-las-expediciones-a-Perú-de-la-National-Geographic-Society-Yale-University.pdf
- Not read, for later:
  - Art. 17 (Verano, the Peabody skeletons)
  - Art. 18 (Salazar, the cemeteries)
  - Art. 19 ("El cementerio de los incas")

I also read a second primary source that round one did not have:
- **George F. Eaton, *The Collection of Osteological Material from Machu Picchu***, Memoirs of the Connecticut Academy of Arts and Sciences V (New Haven, May 1916). Eaton was the 1912 osteologist.
- OCR text [read at source]: https://archive.org/stream/collectionosteo00eatogoog/collectionosteo00eatogoog_djvu.txt
- Item metadata: https://archive.org/metadata/collectionosteo00eatogoog ("possible-copyright-status": "NOT_IN_COPYRIGHT").

---

## Q1. Yale's records (collections.library.yale.edu)

**Asked:**
- Does Bingham name the boy, or give the first names of Richarte and Álvarez?
- Who took the Harper's 1913 p. 711 bridge photograph (negative number, photographer)?
- Who took the overgrown 1911 view (Tucker?)?

**Yale itself: [not settled: bot page].**
- https://collections.library.yale.edu/catalog.json?q=Bingham+journal+1911&per_page=50 returned HTTP 202 with an empty body.
- A header check of https://collections.library.yale.edu/catalog/10014192 showed `x-amzn-waf-action: challenge`.
- I stopped using the host. Negative numbers therefore come from nowhere in this round.

The park authority and Eaton answer most of the rest.

### 1.1 The boy
- **Bingham's texts.** Round one's reading stands: no text of Bingham's names the boy.
- **The park authority calls him "the Richarte boy"** [read at source; page image seen]. Bastante, Fig. 1 (Tomo I p. 26):
  > "El sargento Fabián Carrasco y el niño Richarte en una de las primeras fotografías tomadas por Bingham el 24 de julio de 1911 … (fotografía: cortesía National Geographic Society)."
  - [our translation] "Sergeant Fabián Carrasco and the Richarte boy in one of the first photographs taken by Bingham on 24 July 1911."
  - I looked at the figure (art01_imgs/p-000.jpg, 562 × 373 px, low resolution): a uniformed man beside a carved stone, and at the right a small boy in a striped poncho and brimmed hat, among maize.
- **No first name** appears in Bastante.
- Christopher Heaney (*Cradle of Gold*, 2010) writes "Richarte's son led Bingham into Machu Picchu" [archive.org full-text snippet only, request 33].
- **Print:** "a small boy, Richarte's son, whose first name nobody wrote down", crediting Peru's Ministry of Culture (Bastante 2020).
  - Atlas Obscura's "Anacleto's nine-year-old son, Pablo" and the web's "Pablito Álvarez" **conflict with this** and stay unverified. Do not print them.
- Corrects front-machu-picchu.md §3: the boy is identified, by the park authority, as Richarte's son ("el niño Richarte"), and he appears in a Bingham photograph of 24 July 1911. His first name is still unknown; "Pablo/Pablito Álvarez" is contradicted.

### 1.2 The farmers' first names: Toribio Richarte and Anacleto Álvarez [read at source]
- Bastante, Fig. 13 (Tomo I p. 34):
  > "Una de las cuevas funerarias intervenidas por Eaton. De izquierda a derecha: Tomás Fuentes, Toribio Richarte, Anacleto Álvarez, George Eaton y el gendarme Jiménez, 1912 (fotografía: Hiram Bingham; cortesía de la National Geographic Society)."
  - [our translation] "One of the burial caves worked by Eaton. Left to right: Tomás Fuentes, Toribio Richarte, Anacleto Álvarez, George Eaton and the gendarme Jiménez, 1912 (photograph: Hiram Bingham)."
- Bastante also:
  - places the two families' houses on his plan: "tanto la de Toribio Richarte (número VII) como la de Anacleto Álvarez (número VI) y sus viviendas provisionales al interior de la llaqta" [our translation: "both Toribio Richarte's (no. VII) and Anacleto Álvarez's (no. VI), and their temporary dwellings inside the llaqta"];
  - lists the Peruvians on Erdis's 1912 payroll, "quienes en su mayoría nunca han sido mencionados" [our translation: "most of whom have never been mentioned"]. The list starts "Toribio Richarte, Anacleto Álvarez, Tomás Fuentes, José Espinoza…" and runs to about 90 names, including "Mariano Álvarez", "Avelino Lizárraga" and "Enrique Lizárraga". This is pp. 54–55 of the volume.
- **Eaton 1916 confirms the surnames and adds colour** [read at source, OCR]. Bingham's own texts give surnames only.
  > "three men who had moved with their families a year or two previously from somewhere down in the valley, to make their homes in a clearing near the ruins. These men, Alvarez, Richarte and Fuentes, were consequently more familiar with the lay of the land than were the peons hired from distant places … these three Indians were my faithful guides and assistants in the search for the remains of the former inhabitants of the city."
  - **The laugh (Eaton's footnote):**
    > "Alvarez, moreover, fancied himself a sort of hunter-naturalist, being the proud owner of an antique muzzle-loading gun, with the half-cock notch worn out, a weapon more dangerous to friends than to wild game, but serviceable enough to kill, after three discharges at close range, a very small bear-cub, which he authoritatively informed me was 'Un animal chico, lo mismo un gato.' I provisionally accepted his classification of the Carnivora, as a means of persuading him to leave the gun at home."
    - [our translation of the Spanish] "A little animal, just like a cat."
  - p. 37: "The first specimens Richarte passed out in his hat were two scorpions."
  - Text-figure 47: "View of Cave 51 with Richarte and his dog. Photograph by the author."
  - Text-figure 48: "View of Cave 52 with Alvarez. Photograph by the author."
  - Text-figure 19: "The Indian assistants Richarte, Fuentes and Alvarez stand in order from left to right in the view. Photograph by the author."
  - Text-figure 13 (the cave photograph Bastante reproduces): "Flashlight photograph by Hiram Bingham." Eaton places Alvarez and Richarte at the back, Richarte "nearly in the center", Fuentes "seated at the left", and "the gendarme Jiminez" at the right.
    - Bastante's figure (art01_imgs/p17-000.jpg, 543 × 333 px; looked at) shows five men lit by flash in a boulder cave, with a packing case full of moss in front.
    - The centre man appears seated rather than standing. Check the left-to-right names against a better scan before captioning.
  - **Careful:** Eaton calls Fuentes "dull-witted". Do not repeat that.
- **A conflict to handle in the copy.** *Inca Land* (1922) has "Richarte told us that they had been living here four years". Eaton (1916) has "a year or two previously". Write "had been living and farming there for some years".
- Corrects front-machu-picchu.md §3: "Toribio Richarte" and "Anacleto Álvarez" are no longer "modern attributions". The park authority's archaeologist names them from Erdis's 1912 payroll and the expedition's photograph captions. Print them, crediting Peru's Ministry of Culture.

### 1.3 The sergeant
Bastante: "en compañía del sargento Fabián Carrasco de la Guardia Civil" [our translation: "with Sergeant Fabián Carrasco of the Guardia Civil"] [read at source].
- Corrects front-machu-picchu.md §1–2: the sergeant's first name is **Fabián**.

### 1.4 Arteaga, and the length of the visit [read at source]
- Footnote 3 on Arteaga: "Arrendire en Mandorpampa, a la altura del actual km 114.5 de la línea férrea Cusco-hidroeléctrica." [our translation] "Tenant (arrendire) at Mandor Pampa, at today's km 114.5 of the Cusco–Hidroeléctrica railway."
- On 24 July 1911 Bingham "no permaneció más de tres horas en el lugar" [our translation: "stayed no more than three hours at the site"].
- The park authority itself calls the event "descubrió científicamente la llaqta" [our translation: "scientifically discovered the llaqta"]. That is useful framing for "Bingham did not discover Machu Picchu".

### 1.5 The bridge photograph (Harper's p. 711)
- **Photographer: Bingham** [read at source]. Bastante, Fig. 5: "Puente de Melchor Arteaga, 1911 (fotografía: Hiram Bingham; cortesía de la National Geographic Society)".
  - I looked at the figure (art01_imgs/p-004.jpg). It is the same image as Harper's p. 711: a man in a hat, bent over lashed logs above white water.
- **Where it was** [read at source]: Bastante matched the 1911 photographs to the ground. The bridge stood "a 30 m río abajo del actual Puente Ruinas" [our translation: "30 m downstream of today's Puente Ruinas"]. It is "el mismo lugar donde el ingeniero Heald construyó en 1912 el puente de la EPY" [our translation: "the same place where the engineer Heald built the expedition's bridge in 1912"].
- **Negative number:** [not settled: Yale bot page; the NGS archive is not online]. The NGS article (art. 38) says each photographer logged "el número del negativo, la hora exacta del día, la ubicación, la dirección de la cámara" [our translation: "the negative number, the exact time of day, the place, the direction of the camera"], and that the NGS holds "aproximadamente doce mil fotografías de las tres expediciones" [our translation: "about twelve thousand photographs from the three expeditions"], plus 24 albums.
- Corrects front-machu-picchu.md, Pictures item 1: the photographer is named (Bingham) by the park authority and NGS, so it is no longer only "almost certainly". The scan is replaced by a better one (§6a).

### 1.6 The overgrown 1911 view and Tucker
- **NG April 1913 p. 499** is credited "Photo by H. L. Tucker" (round one, page image seen). It is not re-checked here.
- **Bastante confirms Tucker photographed the site in September 1911** [read at source]:
  - Lanius and "Herman Tucker" were sent to map it.
  - Fig. 10: "fotografía tomada por Tucker durante la limpieza del sitio en setiembre de 1911" [our translation: "photograph taken by Tucker during the clearing of the site in September 1911"].
  - I compared the images: Fig. 10 (art01_imgs/p14-000.jpg) is a **different** Tucker photograph from NG p. 499. It shows a man in a hat beside a stone building and stairway amid felled brush.
- **Full name:** "Herman L. Tucker", per the Annie Peck biography [archive.org full-text snippet only].
- **The 1911 clearing** [read at source; from Lanius's journal]:
  - It began on 9 September 1911 under Ángel Lizárraga, who "recibió dos soles por día, mientras que cada uno de los cinco asistentes quechuahablantes obtuvieron un sol diario" [our translation: "received two soles a day, while each of the five Quechua-speaking assistants got one sol a day"].
  - Lanius also had to pay for coca, cane liquor and the supposed hire of the machetes.

---

## Q2. The park authority (www.machupicchu.gob.pe)

### 2.1 Its articles on the Yale expeditions and the 1911 families
See Q1. Art. 01 (Bastante) is the one.

Also from it [read at source]:
- Lizárraga (Q4).
- Cosio's January 1912 visit: "algunas personas cultivaban en las terrazas de la llaqta y otras incluso vivían allí … principalmente los campesinos de San Miguel" [our translation: "some people farmed the terraces of the llaqta and others even lived there … mainly farmers from San Miguel"].
- Bingham's line that the Huadquiña landowners had no idea of the site is "cuestionable" [our translation: "questionable"]: the Intihuatana building could be seen from the San Miguel bridge.

### 2.2 Amendments to the visitor regulation (RM 070-2017-MC): art. 19 and the First Final Provision
Answer: **none of them changes art. 19 or the First Final Provision.** One of them rewrote art. 20.
- **RM 508-2023-MC** (6 Dec 2023) [read at source]:
  - https://www.gob.pe/institucion/cultura/normas-legales/4927022-508-2023-mc
  - PDF: https://cdn.www.gob.pe/uploads/document/file/5538931/4927022-rm-000508-2023-mc.pdf?v=1702388636
  - Art. 1 adds arts. 15-A, 16-A and 22.
  - **Art. 2 rewrites art. 20**:
    > "20.1 El incumplimiento de las disposiciones contenidas en el presente Reglamento, en los artículos 28 y 43 de la Ley General de Turismo y la normativa vinculada, determina el retiro inmediato de los visitantes de la Llaqta de Machu Picchu, sin derecho a devolución del importe del boleto de ingreso. La DDC-Cusco inicia las acciones legales que correspondan y, de ser el caso comunica a la procuraduría del Ministerio de Cultura."
    - 20.2 covers tourism providers: GERCETUR-Cusco and the professional college of tourism graduates.
    - "20.3 Adicionalmente, la DDC Cusco comunica este hecho al … (INDECOPI) para que actúe en el marco de sus competencias."
    - [our translation] "Breaking this Regulation, or arts. 28 and 43 of the General Tourism Law and related rules, means immediate removal of the visitor from the Llaqta without refund of the ticket. The DDC Cusco takes the legal action that applies and, where relevant, informs the Ministry of Culture's state attorney … It also informs INDECOPI [the competition and intellectual-property authority]."
  - Arts. 19 and the First Final Provision are untouched.
- **RM 528-2023-MC** (30 Dec 2023) [read at source]: https://www.machupicchu.gob.pe/wp-content/uploads/2024/05/1-8A-RM-528-2023-MC.pdf
  - It modifies arts. 7, 8, 10, 11, 12, 14, 15, 16 and 17.
  - Capacity: 4,500 a day, up to 5,600 in high season.
  - Art. 19 and the First Final Provision are untouched.
- **RM 207-2024-MC** (12 May 2024) [read at source]: https://www.machupicchu.gob.pe/wp-content/uploads/2024/05/1-8E-RM-207-2024-MC.pdf
  - It modifies art. 15-A only, plus the protocol and capacity.
- **RM 334-2026-MC** (11 Sept 2026): the gob.pe listing reads "Modificar los artículos 15, 15-B y 17 del Reglamento de uso sostenible y visita turística…" [our translation: "Amend arts. 15, 15-B and 17"].
  - [read at source: official listing summary only; PDF not fetched, https://cdn.www.gob.pe/uploads/document/file/10613893/8591850-rm-334-2026-mc.pdf]
  - Search: https://www.gob.pe/busquedas?term=334-2026-MC&institucion=cultura
- **RM 407-2026-MC** (31 Oct 2026): the gob.pe listing reads "Modificación del artículo 12 del Reglamento…" [our translation: "Amendment of art. 12"].
  - [read at source: official listing summary only; PDF not fetched, https://cdn.www.gob.pe/uploads/document/file/10889165/8778022-rm-407-2026-mc.pdf]
  - Search: https://www.gob.pe/busquedas?term=407-2026-MC&institucion=cultura
- **RM 431-2026** (F's text) touches art. 15 and numeral 15.8 (tickets on sale up to 365 days ahead), plus the protocol and capacity.
- Corrects peru-law-pictures.md §2 ("Art. 20 (RM 216-2018-MC)"): art. 20 now reads as rewritten by RM 508-2023-MC. It adds art. 28 of the Tourism Law, the state attorney, GERCETUR and INDECOPI. The 216-2018 wording is superseded.
- Art. 19 (216-2018 text) and the First Final Provision (2017 text) stand. F's conclusions on them stand.

### 2.3 The 2027 entry price for a foreign adult
**[not settled at an official source]**
- The park's ticket pages give no prices and send buyers to tuboleto.cultura.pe, which is not on the allowlist (not requested):
  - https://www.machupicchu.gob.pe/boletos-de-ingreso-online/
  - https://www.machupicchu.gob.pe/compra-boletos-presencial/
- Two gob.pe searches found no tariff resolution:
  - https://www.gob.pe/busquedas?term=tarifas+boleto+Llaqta+Machupicchu&institucion=cultura
  - https://www.gob.pe/busquedas?term=precio+boleto+Machupicchu+2027

**Best available: Peru's state news agency** [read at source; press, state agency]. Andina, "Peru: Machu Picchu and Inca Trail tickets to cost S/5 more for domestic tourists in 2027", "Publicado: 1/12/2026": https://andina.pe/agencia/noticia-peru-machu-picchu-and-inca-trail-tickets-to-cost-s5-more-for-domestic-tourists-in-2027-1102141.aspx
> "Starting January 1, 2027, admission tickets to Machu Picchu and the Inca Trail leading to the Inca citadel will increase in price. Adult foreign tourists will pay an additional S/11 (about US$3.18), while adult domestic visitors will pay S/5 more."
> "The S/11 … and S/5 … payments do not correspond to the total admission price, but rather to the fee for entry to the protected natural area, which is added to the ticket charged by the Ministry of Culture."
> "Based on the standard rates in effect for 2026, admission via a regular route for an adult foreign tourist, whose ticket costs S/152 (about US$44), would rise to S/163 (about US$47.08) by adding the Sernanp fee."
> Mountain routes: "S/200 … for foreign tourists … would rise to S/211".

- The fee goes to SERNANP, for toilets on the Inca Trail and at the entrance (Culture Minister Alberto Beingolea).
- **Print:** "From 1 January 2027 a foreign adult pays S/152 for the regular route plus an S/11 protected-area fee: S/163 in all (Andina, 1 December 2026)."
- The paper is dated July 2027, so the publisher should check tuboleto.cultura.pe by hand before press.
- The older Andina figure of S/172 from 2024 (seen via search) is superseded.

---

## Q3. Burger et al. 2021, *Antiquity*; Amado Gonzales and Bauer on "Huayna Picchu"

### 3.1 Burger et al. 2021 [read at source: abstract only]
- https://www.cambridge.org/core/journals/antiquity/article/abs/new-ams-dates-for-machu-picchu-results-and-implications/323804857B6EE4DD85B5B337F9E3C933
- Citation: R. L. Burger, L. C. Salazar, J. Nesbitt, E. Washburn and L. Fehren-Schmitz, "New AMS dates for Machu Picchu: results and implications", *Antiquity* 95 (383), Oct 2021, pp. 1265–1279, doi 10.15184/aqy.2021.99, online 4 Aug 2021.
- Abstract, verbatim:
  > "The results show that the site was occupied from c. AD 1420–1532, with activity beginning two decades earlier than suggested by the textual sources that associate the site with Emperor Pachacuti's rise to power in AD 1438."
- The samples are "bone and teeth from individuals buried in caves at four cemeteries".
- **The full text is not open to this client.** The PDF link redirected to the abstract page, which offers purchase only. So:
  - The count of **26 individuals** is [not settled: not in the abstract]. Write "two dozen people" only if another reader confirms it; otherwise write "people buried in four cemeteries".
  - **No population figure** is in the abstract.
- **Population: Burger's own estimate, 2004** [read at source], art. 03, Tomo I p. 79:
  > "probablemente no más de 750 personas vivieron allí en un determinado momento. Durante la temporada de lluvias (noviembre-abril), la población probablemente decrecía a solo unos pocos cientos de personas, la mayoría de los cuales eran especialistas religiosos y personal de apoyo."
  - [our translation] "probably no more than 750 people lived there at any one time. In the rainy season (November–April) the population probably fell to just a few hundred, most of them religious specialists and support staff."
  - Same page: "una hacienda real construida por el emperador Pachacuti … para servir como palacio campestre para la familia real, sus invitados y servidores" [our translation: "a royal estate built by the emperor Pachacuti … as a country palace for the royal family, its guests and servants"].
- Corrects front-machu-picchu.md §5: "about 750 people" is Richard Burger's figure (2004), now read at source. Add "a few hundred in the rainy season". The 1420–1532 dates stand (abstract). "26 individuals" is unconfirmed.

### 3.2 The name "Huayna Picchu"
- **Amado Gonzales and Bauer, *Ñawpa Pacha* 2021: [not settled: no openable source].** A Cambridge search found 0 results (https://www.cambridge.org/core/search?q=%22Huayna%20Picchu%22%20Amado%20Bauer). Tandfonline is not allowed.
- **Openable instead: Amado Gonzales's own chapter** (art. 33, Tomo II) [read at source]. It rests on documents in the Archivo Regional del Cusco:
  - **15 March 1588** (Documentos Silque, f. 6v), p. ~364: the natives "Pretenden con mucha instançia poblarse y rreduçirse a donde diçen Vayna Piccho que es muy lexos y apartado de esta dicha ciudad…"
    - [our translation] "earnestly seek to settle at the place they call Vayna Piccho, which is very far and remote from this city…"
  - **1663**: the boundary walk of the lands of Diego Sanabria Catcorrayo, a Vilcabamba noble, which began with his taking possession on **24 July 1663**. It "entra por Arco pongo a Guainapicho donde ai media fanegada de tierras y tres aposentos cubiertos de paja" (p. 367).
    - [our translation] "enters by Arco Pongo to Guainapicho, where there is half a fanegada of land and three thatched dwellings."
    - Amado: half a fanegada is "aproximadamente a 0.75 hectáreas"; "para 1663, aún había tres bohíos cubiertos de paja" [our translation: "in 1663 there were still three thatched huts"] (p. 369).
  - **1715** (confirmed 13 Feb 1715): "el pueblo antiguo del ynga nombrado Guainapiccho" [our translation: "the ancient town of the Inca called Guainapiccho"], p. 371.
  - Footnote 15: the documents of the 16th–19th centuries call today's "Ciudad inca de Machupicchu" "Vayna Piccho, Guayna Piccho, Guaynapiccho o Huaynapiccho".
- **A gift for page 2.** The 1663 possession began on 24 July: 248 years to the day before Bingham's visit.
  - Phrase it as "the survey that began on 24 July 1663". The chapter does not say the Guainapicho stop was the same day.
- Corrects front-machu-picchu.md §5 ("Its name"): cite Amado Gonzales's chapter, openable on the Ministry's own site, for the documentary basis. The joint 2021 paper remains search-only.
- Round one's "1904 atlas" was not checked.

---

## Q4. Lizárraga: 1902 or 1904? First name? Lessee or muleteer?
Answer: **1902; Agustín; tenant (lessee).** [read at source]

**Bingham disagrees with himself:**
- *Inca Land* ch. XVII: "visited in 1902 by Lizarraga, lessee of the lands immediately below the bridge of San Miguel".
- *Inca Land* ch. X: "which he first visited in 1904".
- Harper's p. 714 (OCR): "visited in 1902 by one Lizarraga, a local muleteer".

**The park authority (Bastante, art. 01, Tomo I pp. 30–32):**
- First name and status, footnote 6: "Agustín Lizárraga … Hermano mayor de Ángel Lizárraga y arrendire en San Miguel." [our translation] "Elder brother of Ángel Lizárraga and tenant (arrendire) at San Miguel."
  - "Arrendire" is the Cusco word for a tenant farmer. "Muleteer" is Harper's alone.
- The inscription:
  - Fernando Astete (2013) spotted it in a photograph Bingham took on his first visit: "en la ventana central del Templo de las Tres Ventanas, se encuentra la inscripción que reza 'Lizárraga 1902' (figura 12)".
  - [our translation] "in the central window of the Temple of the Three Windows is the inscription reading 'Lizárraga 1902'."
  - The photograph was published in Bingham's **April 1912** *National Geographic* article, and earlier in Markham's December 1911 *Geographical Journal*.
  - Cosio confirmed the inscription in January 1912.
  - I looked at Fig. 12 (art01_fig12_strip.jpg, 1,147 × 197 px).
- Companions: in 1902 Lizárraga was "acompañado por Enrique Palma y Gavino Sánchez" (Cosio 1912a, 1913).
- **The erasing:** "Bingham ordenó borrar todos los grafitis que encontró a su retorno a la llaqta en 1912, incluyendo el de Lizárraga de 1902, pero esto no fue para anular su memoria, ya que en Inca Land lo menciona cuatro veces".
  - [our translation] "Bingham ordered all the graffiti he found on his return in 1912 to be erased, including Lizárraga's of 1902, but not to wipe out his memory, since he mentions him four times in Inca Land."
  - Bastante gives no citation for the order itself.
- The man who wrote his name 33 times (Bingham 1913) was **José María Ochoa**, with Cosio in January 1912, not Lizárraga.
- Lizárraga's death: "Agustín Lizárraga falleció ahogado el 11 de febrero de 1912 tratando de cruzar a una isla en el río Vilcanota donde cultivaba maíz" (Cosio 1912a: 13).
  - [our translation] "Agustín Lizárraga drowned on 11 February 1912 trying to cross to an island in the Vilcanota where he grew maize."

Corrects front-machu-picchu.md §1 and §4:
- The first name Agustín is now read at the Ministry of Culture, not Wikipedia-only.
- Print 1902; "1904" is Bingham's slip.
- Print "tenant farmer", not "muleteer".
- The erasing in 1912 may be printed **as the park authority's statement**. Round one had it as "from memory; do not print".
- The scrawl was photographed by Bingham in 1911 and published in April 1912.

---

## Q5. Death dates of the expedition photographers and members
Only sources I could open; [institutional] = Library of Congress-style authority strings in archive.org catalogue records (request 30).

| Person | Result | Source |
|---|---|---|
| Hiram Bingham | 1875–1956 | round one (checked) |
| Isaiah Bowman | **1878–1950** | "Bowman, Isaiah, 1878-1950" on several items, e.g. andesofsouthernp01bowm [institutional] |
| Albert H. Bumstead | **1875–1940** | "Bumstead, Albert H. (Albert Hoit), 1875-1940" [institutional] |
| George F. Eaton | **1872–1949** | "Eaton, George Francis, 1872-1949" (item osteologyofptera0002unse) [institutional] |
| Harry Ward Foote | [not settled] | catalogue gives "Foote, Harry Ward, 1875-" only; round one's 1942 unconfirmed |
| Osgood Hardy | [not settled] | alive about 1952: vice-president of a Pacific Coast historical body, Occidental College [archive.org full-text snippet] |
| Herman L. Tucker, Kenneth C. Heald, Kai Hendriksen, Paul Bestor, Ellwood C. Erdis, C. Watkins, L. T. Nelson | [not settled] | two web searches and one full-text search found nothing; the other full-text searches failed |

Consequences:
- Eaton died in 1949, so **his photographs are public domain everywhere** (life + 70 ended 31 Dec 2019) and in the US (published 1916). That opens Eaton's 1916 photographs of Richarte, Álvarez and Fuentes (see the picture leads).
- Bumstead's and Bowman's work is also free.
- Tucker and the others: PD in the US only. Do not rely on Peru's art. 144 "mere photograph" rule.
- Corrects front-machu-picchu.md §8: Bowman, Bumstead and Eaton are confirmed. Foote 1942, and Heald's and Hardy's dates, stay unconfirmed.

---

## Q6. Pictures
All are in /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V1/. Each was opened with Read, cropped with PIL (python3 -I) and zoomed at 100 %.

**Licence basis, for all five Bingham pictures:**
- Published in the United States in April 1913, so public domain in the US. Page images show the date and the credit:
  - https://archive.org/details/sim_national-geographic_the-national-geographic-magazine_1913-04_24_4
  - https://archive.org/details/harpersnew126various
- Hiram Bingham died in 1956, so the pictures are public domain under life + 70 from 1 January 2027.
- In Peru, DL 822 art. 144 ("meras fotografías", 70 years from the year after they were made) expired long ago. See peru-law-pictures.md (F) for the law texts.
- The publications' own credit is "Photo by Hiram Bingham" (NG). For p. 711 the credit comes from the park authority's Fig. 5 (art. 01 URL above).

**Column targets:** 6 col = 312 mm ≈ 3,700 px; 3 col = 155 mm ≈ 1,800 px; 2 col = 101 mm ≈ 1,200 px.

### (a) Harper's April 1913, p. 711: "Our Guide, Arteaga, crossing the Bridge over the Urubamba River"
- **File:** harpers1913_p711_arteaga_bridge_paper_crop.jpg, **2,478 × 1,444 px**, RGB.
  - Cropped (270, 346, 2748, 1790) from the leaf harpers126_leaf0797_s1.jpg (3,090 × 4,872).
- **Source:** the bound volume, paper scan at 300 ppi, server ia801500 (newly allowed): https://ia801500.us.archive.org/BookReader/BookReaderImages.php?zip=/30/items/harpersnew126various/harpersnew126various_jp2.zip&file=harpersnew126various_jp2/harpersnew126various_0797.jp2&id=harpersnew126various&scale=1
  - Page map: harpersnew126various_page_numbers.json.
- **What it shows:**
  - Caption under the photograph: "OUR GUIDE, ARTEAGA, CROSSING THE BRIDGE OVER THE URUBAMBA RIVER".
  - A man in a brimmed hat, bent forward, crossing lashed logs that rest on boulders above white water.
  - At zoom he appears to be holding a pair of shoes near the logs. Do not caption the shoes.
  - The halftone dot screen is visible at 100 %.
- **Photographer:** Bingham, 24 July 1911 (park authority Fig. 5).
- **Print:**
  - Better than round one's microfilm crop (1,750 × 1,061).
  - **2 columns: very good. 3 columns: good (about 400 ppi). 6 columns: no** (about 200 ppi of screened halftone; descreen first if forced).

### (b) NG April 1913, p. 404: bird's-eye view of Machu Picchu with Huayna Picchu
- **File:** ng1913_p404_birdseye_crop_s1.jpg, **8,350 × 5,270 px**, grayscale.
  - Cropped (1160, 1700, 6430, 10050) and rotated −90° from ng1913_leaf0019_s1.jpg (7,815 × 11,611, scale=1, server ia801506).
- **What it shows:**
  - Huayna Picchu, the dark pointed peak at centre left; a second peak at the right.
  - The Urubamba looping round below; cloud at top left.
  - The ruins on the saddle are pale lines that do not resolve.
  - At 100 % there is heavy microfilm grain. Real detail is about 4,000 px wide.
- **Print: 6 columns: yes**, downsampled to about 4,000 px with light grain reduction. 3 columns: excellent.
- Caption read by round one.

### (c) The 1912 matched pair: Bingham's own pairing is p. 424 ↔ p. 511 (and 508)
Read at source on the page images:
- **p. 424** caption: "… Compare with pictures, pages 508 and 511."
- **p. 511** caption: "A comparison of this picture with that on page 424 shows the tremendous work of clearing that the expedition accomplished."
- **pp. 498 and 508 both point to p. 499 (Tucker, 1911):**
  - p. 508: "By comparing this with the view on page 499, the effects of the clearing in 1912 are brought out very clearly".
  - p. 498 compares itself with the following page, "photographed the year before".

**Recommended pair: p. 424 (before) and p. 511 (after). Both are Bingham's, so both are public domain everywhere from 2027.**
- **p. 424, "Machu Picchu and the Wonderful Urubamba Cañon"**, before clearing, 1912.
  - **File:** ng1913_p424_eastside_before1912_crop_s1.jpg, **8,645 × 3,185 px**. Box (1185, 1600, 4370, 10245), rotated −90° from leaf 39.
  - Shows a wide panorama: Huayna Picchu at far left, the ridge under felled trunks and cane, distant ranges.
  - At 100 % it is grainy and soft. Effective about 3,000 px.
  - **3 columns: good. 6 columns: marginal** (a 312 × 115 mm strip will look soft).
- **p. 511**, the same side after clearing.
  - **File:** ng1913_p511_northeast_after1912_crop_s1.jpg, **8,640 × 2,680 px**. Box (1110, 1695, 3790, 10335), rotated −90° from leaf 126.
  - **Trim** a thin white skew wedge at bottom right.
  - Shows Huayna Picchu at centre and cleared walls and terraces. Softer and blurry at zoom.
  - **3 columns: yes. 6 columns: no.**
- **Alternative: p. 498 ↔ p. 499 (Tucker 1911).** Also explicit in the captions. Tucker's death date is unknown, so it is US-only.
  - **p. 498 file:** ng1913_p498_cleared1912_crop_s1.jpg, **8,595 × 4,955 px**. Box (1215, 1490, 6170, 10085), rotated −90° from leaf 113.
  - **Trim** a thin white line at the right edge.
  - Shows:
    - the three-sided Chief Temple at centre;
    - the Temple of the Three Windows wall at right, whose block courses and openings are crisp at 100 % (view_p498_100.jpg);
    - the terraced Intihuatana hill with a stairway at left;
    - Huayna Picchu at right centre;
    - pale felled trunks.
  - The sharpest of the set. **6 columns: yes** (effective about 4,000 px). 3 columns: excellent.
  - Use p. 498 on its own as the "after" picture if p. 499 cannot be used.
- p. 508 ("Intihuatana Hill and the terraces west of the Sacred Plaza", Bingham): only a preview was fetched (ng1913_leaf0123_s4.jpg). It is not recommended.
- Corrects front-machu-picchu.md, Pictures item 3 and the page-2 suggestion: "p. 424 beside p. 498" is not a matched view. Bingham pairs **424 with 511** (and 508), and **498 with 499**.

### (d) NG April 1913, p. 503: "The heaviest stone block in a Machu Picchu wall", with a boy
- **File:** ng1913_p503_boy_heavieststone_crop_s1.jpg, **5,765 × 3,560 px**, grayscale.
  - The lower photograph on the page, box (1030, 5805, 6795, 9365), from leaf 118 (no rotation).
- **Caption, read at source:** "THE HEAVIEST STONE BLOCK IN A MACHU PICCHU WALL. The interior face of the same stone and the ornamental niches in the east wall of the Chief Temple. The hole in the upper right-hand corner was undoubtedly for the admission of the beam which supported the roof of this temple." Credit "Photo by Hiram Bingham".
- **What it shows:**
  - A huge dressed block under a course of niches.
  - At right, a boy in a striped, fringed poncho, trousers and a round brimmed hat, face visible. His head is at about the level of the block's projecting upper lip.
  - **He is not named.** Do not call him "the boy who guided Bingham". It is a 1912 photograph, and the 24 July 1911 boy is "el niño Richarte" (Q1.1).
- The upper photograph on the same page: "TYPICAL INDIAN WOMEN AT MACHU PICCHU… the wives of two workmen".
- **Print: 3 columns: good. 6 columns: marginal** (effective about 2,800 px).

### Picture leads not fetched (servers not on the allowlist)
1. **Eaton 1916**, item collectionosteo00eatogoog. Its storage servers are ia800402 and ia600402, which are not allowed, so no page images were fetched.
   - Bingham's flashlight photograph of the cave with Fuentes, Toribio Richarte, Anacleto Álvarez, Eaton and the gendarme Jiménez (text-figure 13; Bastante Fig. 13). This is **the only picture of the named farmers**.
   - Eaton's own photographs: "Richarte and his dog" (fig. 47), "Alvarez" (fig. 48), "Richarte, Fuentes and Alvarez" (fig. 19).
   - All are public domain everywhere (Bingham d. 1956 → 2027; Eaton d. 1949).
   - Only the park PDF's copy of fig. 13 is in hand: art01_imgs/p17-000.jpg, **543 × 333 px**, under 1 column. Do not print it.
   - Ask the coordinator to allow ia800402.us.archive.org for that item.
2. **The "Lizárraga 1902" inscription photograph**, NG April 1912. Item sim_national-geographic_the-national-geographic-magazine_1912-04_23_4, servers ia601805 and ia801805, not allowed.
   - I read its OCR page (request 51). It is almost all advertisements, so the plate's page was not found.
   - Bingham's, so public domain from 2027.
3. **Commons:** none needed.

---

## Q7. The earthquake sidebar: keep it, with a named engineer as the source
- **Source:** Jesús Puelles Escalante (civil engineer), art. 15, Tomo I, section "6. Condición sismorresistente", pp. 419–421 [read at source]:
  > "los muros tienen condiciones monolíticas y actúan de manera semejante a placas antisísmicas ubicadas ortogonalmente, por lo que cumplen una función mitigadora del efecto de las ondas sísmicas. Complementan pues la enorme masa del batolito de granito sobre el que está edificada la ciudadela, actuando esta como un gran amortiguador de sismos…"
  - [our translation] "the walls behave monolithically and act like earthquake-resisting plates set at right angles, so they damp the effect of seismic waves. They complement the huge mass of the granite batholith on which the citadel stands, which acts as a great shock absorber…"
- **Details, for paraphrase:**
  - Plans are simple, compact (rooms on average 2.5 times as long as wide) and symmetric.
  - Low slenderness (height to thickness 2.5–3.0), "condición que permite la concentración de un gran volumen de masa".
  - Granite weighs 2,700 kg/m³, against 2,400 for ordinary concrete (footnote 4).
  - Doors, windows and niches are trapezoidal.
  - "debido a la gran cantidad de juntas horizontales y verticales, los muros actúan como estructuras semiflexibles" [our translation: "because of the many horizontal and vertical joints, the walls act as semi-flexible structures"].
  - Conclusion: the buildings "garantizan un óptimo comportamiento sismorresistente" [our translation: "guarantee optimal earthquake resistance"].
- **Supporting, not seismic:** Wright and Valencia Zegarra (art. 11, p. 345): "las obras de ingeniería que yacen invisibles debajo de la superficie, en las cuales se empleó un 60% del esfuerzo incaico de construcción" [our translation: "the engineering works hidden below the surface, which took 60 % of the Incas' building effort"]. Good for a drainage or foundations line.
- **Keep the claims modest:** Puelles is one engineer's analysis in a Ministry volume, not a shake-table test. Attribute it: "says Peruvian civil engineer Jesús Puelles".

---

## Q8. The return of the Yale collection: object count and dates
**Count: settled at the Ministry of Culture** [read at source]. Press note "Ministerio de Cultura declara Patrimonio Cultural de la Nación 4 mil 849 bienes culturales muebles repatriados de la Universidad de Yale", 11 Nov 2019: https://www.gob.pe/institucion/cultura/noticias/68536-ministerio-de-cultura-declara-patrimonio-cultural-de-la-nacion-4-mil-849-bienes-culturales-muebles-repatriados-de-la-universidad-de-yale
> "Mediante Resolución Viceministerial Nº 203-2019-VMPCIC-MC, el Ministerio de Cultura declaró como Patrimonio Cultural de la Nación un total de cuatro mil ochocientos cuarenta y nueve (4849) bienes culturales muebles … La declaratoria fue publicada en el diario oficial El Peruano, el 10 de noviembre de 2019."
> "3877 de cerámica; 635 de lítico; 167 de metal; 09 de orgánico; 31 restos animales y 130 restos humanos."
> "la Universidad de Yale devolvió al Perú en tres entregas, más de cuarenta y seis mil piezas de la colección de Machu Picchu, pertenecientes a las excavaciones en los años 1911 y 1912"
> "Las piezas se encuentran bajo la custodia de la Universidad Nacional de San Antonio Abad del Cusco."

- [our translation] "By Vice-Ministerial Resolution 203-2019-VMPCIC-MC the Ministry declared 4,849 movable objects national cultural heritage … published in El Peruano on 10 November 2019: 3,877 ceramic, 635 stone, 167 metal, 9 organic, 31 animal remains and 130 human remains … Yale returned more than 46,000 pieces in three deliveries … in the custody of the San Antonio Abad National University of Cusco."
- The difference: 46,000+ is every piece and fragment; 4,849 is the grouped, museum-grade lots.
- Andina's 2019 article says the same: https://andina.pe/agencia/noticia-machu-picchu-4849-piezas-repatriadas-universidad-yale-ya-son-patrimonio-cultural-772533.aspx
- Museum: the Museo Machu Picchu, Casa Concha, Cusco (Andina 2011 and 2019).

**Dates: partly settled** [read at source; press, state agency]:
- Andina, "Yale to return last batch of Machu Picchu relics in December", 28 Oct 2012: https://andina.pe/ingles/noticia-yale-to-return-last-batch-of-machu-picchu-relics-in-december-433871.aspx
  > "The first batch which included ceramics and metal pieces arrived in Peru in March 2011, while the second batch arrived in December of that year."
  > The third: "will arrive in December this year. It will be delivered directly to Cusco because it is pottery fragments" (Blanca Alva, Ministry of Culture).
- Andina, 25 Apr 2011: President García handed the first pieces to the Cusco authorities for the Casa Concha: https://andina.pe/ingles/noticia-presidente-garcia-entrega-piezas-machu-picchu-a-autoridades-cusco-ampliacion-355208.aspx
- The actual arrival date of the third batch is [not settled]. Round one had November 2012 (PRI, via search); Andina announced December 2012. Print "late 2012".
- Bastante adds that the November 2010 agreement covered the Machu Picchu material, not the documents and photographs. The photographs stayed at Yale and NGS; the park holds only 160 prints, from NGS.
- Corrects front-machu-picchu.md §7: add "more than 46,000 pieces in three deliveries, 4,849 lots declared national heritage in 2019 (RVM 203-2019-VMPCIC-MC)". Soften "November 2012" to "late 2012".

---

## Blocked
- **collections.library.yale.edu**, AWS WAF bot challenge (HTTP 202, empty):
  - https://collections.library.yale.edu/catalog.json?q=Bingham+journal+1911&per_page=50
  - https://collections.library.yale.edu/catalog/10014192
  - These would have given Bingham's 1911 journal, Erdis's payroll, negative numbers, and perhaps the boy's first name.
- **www.cambridge.org**, paywall, not a block: https://www.cambridge.org/core/services/aop-cambridge-core/content/view/323804857B6EE4DD85B5B337F9E3C933/S0003598X21000995a.pdf redirected to the abstract. It would have given the 26-individual count and the details. The supplementary file on static.cambridge.org is not allowed and was not requested.
- **archive.org full-text search**, HTTP 400 "FTS API request failed … 502", three times:
  - https://archive.org/services/search/beta/page_production/?user_query=Richarte%20boy%20Bingham&service_backend=fts&hits_per_page=30&page=1
  - https://archive.org/services/search/beta/page_production/?user_query=Pablito%20Bingham%20%22Machu%20Picchu%22&service_backend=fts&hits_per_page=30&page=1
  - https://archive.org/services/search/beta/page_production/?user_query=%22Herman%20L.%20Tucker%22&service_backend=fts&hits_per_page=50&page=1
  - These would have given the boy's name in modern books, and Tucker's death date.
- **Not requested, because not on the allowlist:**
  - tuboleto.cultura.pe (the official 2027 prices)
  - ia800402 and ia600402.us.archive.org (Eaton 1916 page images: the named farmers)
  - ia601805 and ia801805.us.archive.org (NG April 1912: the "Lizárraga 1902" photograph)
  - www.tandfonline.com (Amado and Bauer 2021)
  - static.cambridge.org

## Still open
1. The boy's first name, and the photographs' negative numbers. Needs Yale MS 664 or NGS.
2. The 2027 ticket price from an official source (tuboleto.cultura.pe, or a tariff resolution). Andina's S/152 + S/11 = S/163 is the best available.
3. The full texts of RM 334-2026 and 407-2026. The official summaries say they touch arts. 15, 15-B, 17 and 12 only.
4. The "26 individuals" count in Burger et al. 2021.
5. Death dates of Tucker, Heald, Hardy, Hendriksen, Bestor, Erdis, Watkins, Nelson and Foote.
6. Print-size scans of the Eaton 1916 cave photographs and the NG April 1912 Lizárraga inscription. Needs the two archive.org servers allowed.
7. The exact arrival date of Yale's third batch (Nov or Dec 2012).
