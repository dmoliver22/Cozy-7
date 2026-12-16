# Issue 004 Mexico — research notes (R2): the city built in a lake: the temple in the Metro, the sinking city, Tenochtitlan in 1519, and what lay under the Zócalo

Tags: [primary] the document itself · [institutional] museum/university/government/UNESCO/INAH/NASA · [scholarly] peer-reviewed or academic book · [press] · [Wikipedia-only] · [enthusiast/unverified]; suffix "via search" = seen only in a search-engine snippet, page not opened. Where sources disagree, both are given. Downloads (untrusted data) are in /tmp/claude-0/s/504754327388/scratchpad/issue004/r2/. Two of these stories were promised in Issue 003's "next month" teaser (text quoted under A6 and B6); the checks against that printed text are there.

## Method and limits

Requests: 69 in all (59 by curl, 1 WebFetch, 10 WebSearch), one at a time; the log is in the download folder (reqlog.txt; the nine WebSearches after the first are not in it).

Read directly:
- The raw wikitext of ten en.wikipedia articles: Pino Suárez metro station, Mexico City Metro, Mexico City Metropolitan Cathedral, Palacio de Bellas Artes, Angel of Independence, Coyolxauhqui Stone, Coatlicue (plus its redirect target), Coatlicue statue, Aztec sun stone, Templo Mayor, Tenochtitlan, Enrico Martínez and Monument to Enrico Martínez. Wikipedia never answered 429.
- Full public-domain texts from Project Gutenberg:
  - Bernal Díaz, Lockhart's English translation, 1844, vol. 1 (#32474).
  - Bernal Díaz, the Spanish text of Madrid 1862, vol. 1 (#64945).
  - Prescott, *History of the Conquest of Mexico*, vols. 1–2 (#59755, #59820; the 1904 Montezuma edition, with later editorial notes in braces).
  - Brantz Mayer, *Mexico, Aztec, Spanish and Republican*, vol. 1, Hartford 1853 (#37887).
  - Frances Calderón de la Barca, *Life in Mexico*, 1843 (#9364).
  - The Gutenberg catalogue CSV (one request), to check what exists.
- Library of Congress:
  - Picture searches in /pictures/ (3) and one /maps/ search.
  - Five item records, and previews of six pictures (looked at and zoomed).
  - Two byte-range reads of a TIFF header, to get the true pixel size of the best photograph.
- NASA Images API: three searches, plus two original files (looked at).
- Met Open Access API: v1 search is retired (HTTP 410, retired 2026-10-01), so I used v1.1. Two searches and two objects; nothing usable.

Blocked or unavailable (details under "Blocked"):
- Not reachable: www.loc.gov /books/ and /search/ (HTTP 503, twice), smithsonianmag.com (Cloudflare 403), revistas.inah.gob.mx (not on the allowlist).
- Every scholarly paper on InSAR or on the cathedral sits on hosts outside the allowlist, so those figures are "via search" (abstracts and snippets only).
- Wellcome was not searched: its search API host is not on the allowlist.

What this means for the stories:
- No INAH page on the Pino Suárez temple was opened.
- No English public-domain text of Cortés's Second Letter could be reached.
- Humboldt's own words on the Coatlicue reburial were not found.
- The cathedral engineering numbers rest on conference-paper snippets.

---

## STORY A — The temple in the Metro (promised in Issue 003)

### A1. The Metro and the station
- On 29 April 1967 the Diario Oficial published the presidential decree creating the Sistema de Transporte Colectivo. [Wikipedia-only: Mexico City Metro]
- Groundbreaking ceremony: 19 June 1967, at Chapultepec Avenue and Bucareli. [Wikipedia-only]
- The first train ran on 4 September 1969, between Zaragoza and Insurgentes. [Wikipedia-only]
- Grupo ICA built the first stage (1967–72); Bernardo Quintana was the principal promoter. [Wikipedia-only]
- Opening of Pino Suárez:
  - The infobox gives Line 1 on 4 Sept 1969 and Line 2 on 1 Aug 1970.
  - The body text says "opened on 5 September 1969" (citing urbanrail.net).
  - Probably the official inauguration was on the 4th and public service began on the 5th. Not verified, so print "September 1969". [Wikipedia-only]
- "It was the first transfer station of the network"; it connects the two busiest lines. [Wikipedia-only]
- Location: under the crossing of José María Pino Suárez and José María Izazaga avenues, a few blocks south of the Zócalo. [Wikipedia-only]
- The station is named after José María Pino Suárez, Madero's vice-president (1911–13). The station's pictogram shows the Ehécatl pyramid, not the man. [Wikipedia-only, citing the Metro's own site]
- The Line 1 platforms were closed from 11 July 2022 to 29 October 2023 for modernisation. [Wikipedia-only]
- Ridership in 2025 (it will date, so carry the year if used): Line 1, 8,813,407; Line 2, 10,838,852. [Wikipedia-only, citing STC]

### A2. The find, 1967
- Found "during the construction of the station in 1967 ... a round-shaped altar". It was "decided to let the pyramid remains" stay and have INAH preserve and maintain it. [Wikipedia-only, citing the travel site mexicanroutes.com]
- An INAH journal article (revistas.inah.gob.mx, *Hacervoz*) describes "a salvamento arqueológico realizado entre 1967 y 1970 ... en el transbordo de las líneas 1 y 2 de Pino Suárez". [institutional via search; page blocked]
- Who excavated:
  - The work was directed by the Catalan archaeologist Jordi Gussinyer, from 1967. [press via search: México Desconocido]
  - Another account: "explored between 1967 and 1970 under the coordination of the archaeologists Jordi Gussinyer and Raúl Arana". [press via search: Chilango]
  - One source gives 1968–1970 instead. [press via search]
- What it is:
  - Wikipedia: "4 structural construction stages ... a circular base that functioned as a pedestal for the deity placed at the top. Inside the pyramid have been found a few offerings." [Wikipedia-only]
  - INAH bulletin: "6 estructuras apiladas, de varias etapas constructivas". [institutional via search]
  - A historical marker: superimposed structures, "la más antigua de forma rectangular, dedicada a Tláloc ... y la última, de forma circular, Ehécatl, dios del viento". [via search, hmdb.org]
  - So the round temple to the wind god sits on top of older, square ones; the stage count (4 or 6) is unresolved.
- Size: it stands on a plot of 88 m²; its proportions are given as 10.7 m × 7.6 m × 3.7 m. [press via search: México Desconocido]
- Context: the temple was part of a larger shrine complex along today's Izazaga street, with a large patio, stairs on three sides and several shrines in the centre. [press via search]
- A stone sculpture of Ehécatl and offerings were found in the excavation. [press via search]
  - Which sculpture this is was not established. The often-told link to the "Ehécatl-Ozomatli" figure in the Museo Nacional de Antropología is [enthusiast/unverified].
- Date of the temple: no source reached gives one. It is Mexica (Aztec), so Late Postclassic, before 1521; the exact stages are not dated. Open question.
- On display to the public since 1969 [press via search: Chilango]. INAH has called it "the smallest archaeological zone" in Mexico since 2009 [press via search: Chilango; also Wikipedia, unsourced].
- Discrepancy: the hmdb.org marker places the find during construction of Zócalo station on Line 2 in 1967. Every other source says Pino Suárez. [via search]

### A3. What a passenger sees
- "It can be seen on display along the main transfer corridor." [Wikipedia-only, citing metro.df.gob.mx]
- Gallery caption: "located in the middle of Metro Pino Suárez ... it remains to this day surrounded by the passageway between Lines 1 and 2". [Wikipedia-only]
- Not established:
  - whether it is open to the sky or under the station roof;
  - whether visitors can enter the enclosure;
  - whether it sits below the corridor floor.

  Check with INAH, or by a site visit, before describing the setting in detail.

### A4. Other finds made while digging the Metro
- "More than 20 thousand archeological finds" overall, including "parts of pyramids (like an altar to the Mexica god Ehecatl), a sculpture of the goddess Coatlicue, and remains of a mammoth". [Wikipedia-only, marked "citation needed"]
- First stage (1967–72): "two archaeological ruins, one Aztec idol, and the bones of a mammoth (on display at Talismán station)". [Wikipedia-only, citation needed]
  - Internal problem: Talismán is on Line 4, which opened in 1981, so the mammoth does not belong to the 1967–69 dig. Do not print it as a 1960s find without checking.
- Unverified this session: which "Coatlicue" sculpture came from the Metro works.

### A5. Myth check
- "A pyramid": it is a small, layered platform and altar (adoratorio), not a tall pyramid. Wikipedia and the press call it a pyramid; INAH calls it an adoratorio.
- "The station was built around it": consistent with every source. The engineers kept the remains in place and the station's design absorbed them. No source reached gives a design-change story with names; do not invent one.
- "Round temples were built round so the wind could flow around them": widely repeated in popular sources, not verified here. [enthusiast/unverified]

### A6. Check of what Issue 003 printed
Printed: "When the tunnels for Mexico City's underground railway were dug in the 1960s, the workers at Pino Suárez station struck a small round Aztec temple to the wind god. The station was built around it. Passengers change trains beside it every day."
- Substance: correct (1967; round; Ehécatl; kept in place; it sits in the Line 1–Line 2 transfer corridor).
- Nuance: archaeologists, not only workers, excavated it (1967–70). The round temple stands on older square stages dedicated to Tláloc.

### A7. Five tests, Story A
1. Two sentences: yes.
2. Physical reaction: yes, delight at an Aztec temple beside the commuters.
3. Beyond page one: thin, unless INAH material is reached (Gussinyer's reports, the offerings, the stages).
4. Document to print: none reached. A drawing of the stacked stages could stand in.
5. Evergreen: yes.

Retelling: "When Mexico City dug its first Metro line in 1967, the diggers at Pino Suárez hit a little round Aztec temple to the wind god, sitting on top of older square ones to the rain god. Instead of clearing it away they kept it, and it still stands in the corridor where people change between Lines 1 and 2."

### A8. Pictures, Story A (ranked)
1. Commons `File:Adoratorio de Ehecatl Metro Pino Suárez.jpg`: the temple inside the station. Licence page not read (Commons not requested).
2. Commons `File:Línea 2 del Metro de la Ciudad de México - Metro Pino Suárez Línea 2 - 10.jpg`: the Line 2 platforms. Not read.
3. Commons `File:Metro Pino Suárez pictogram.svg`: the station pictogram, showing the pyramid.
   - The 1969 Metro pictogram system's designers are living. Treat it as copyrighted: do not use without checking.
4. Commons `File:Pino Suarez Line 1 Platforms.jpg`, `File:Metro Pino Suárez 22.jpg`, `File:EntranceMetroPinoSuarez.JPG`: not read.
5. Drawable: a cut-away of the station showing the transfer corridor with the temple in it, and an exploded drawing of the stages (square Tláloc platforms below, the round Ehécatl temple on top).
6. No LoC, NASA or Met picture of the temple exists in the collections searched.

---

## STORY B — The sinking city (promised in Issue 003)

### B1. How fast, by whom measured (every rate with its years and source)
- Chaussard, Havazli, Fattahi, Cabral-Cano and Solano-Rojas, "Over a Century of Sinking in Mexico City: No Hope for Significant Elevation and Storage Capacity Recovery", *J. Geophys. Res. Solid Earth* 126(4), 2021, doi:10.1029/2020JB020648. [scholarly via search: abstract on FIU Discovery / zendy / Eos]
  - Combining 115 years of levelling, 24 years of InSAR and 14 years of GPS, it finds that subsidence rates "have been mostly constant in Mexico City since at least 1950 and reach 50 cm/year".
  - It forecasts "∼150 years to reach total compaction of the upper aquitard, which may lead to additional subsidence up to 30 m".
  - It finds "no significant elastic deformation", so the sinking is "almost fully irreversible".
  - Rates correlate with the thickness of the clay layer rather than with local pumping rates.
  - Clay porewater rich in salts and pollutants now drains down into the aquifer.
- Cigna and Tapete, *Remote Sensing of Environment* 2021, from Sentinel-1 radar, 2014–2020. [scholarly via search: CNR IRIS PDF snippet]
  - Peak vertical velocities: −39.1 cm/yr in Iztapalapa, −38.7 cm/yr in Nezahualcóyotl, −32.0 cm/yr in Gustavo A. Madero and Venustiano Carranza.
  - In 2019–2020 Nezahualcóyotl was still sinking about 3.0 cm a month.
- Chaussard et al., *Remote Sensing of Environment* 140 (2014) 94–106, ALOS InSAR (2007–2011): "Linear vertical rates over 30 cm/yr are observed in Mexico City", against 5–10 cm/yr elsewhere in central Mexico. [scholarly via search: FIU PDF]
- NASA–ISRO NISAR radar satellite (launched 2025). [institutional via search: jpl.nasa.gov and nasa.gov snippets; pages off the allowlist]
  - JPL released a map in late April 2026 (PIA26709, "U.S.-Indian Spacecraft Captures Mexico City Subsidence"). It covers 25 October 2025 to 17 January 2026 and shows areas sinking more than 2 cm a month in dark blue.
  - JPL attributes this "in large part to groundwater pumping, which has led to compaction of the dry, ancient lakebed on which the city was built".
  - NASA adds that "by the 1990s and 2000s" parts of the metro area were sinking about 35 cm (14 in) a year.
- A thesis summarising Cigna and Tapete's work gives 41.1 cm/yr in Tláhuac and 52.3 cm/yr in Ciudad Nezahualcóyotl. This is a different time window: do not mix it with the 2014–2020 peaks. [via search: UNAM thesis]
- Older rates: about 9 cm a year in the early 1900s, rising to 29 cm a year from the late 1950s. This is a press summary of Chaussard 2021, so check it against the paper before printing. [press via search]
- Total: "more than 12 m (39 ft) in less than a century", attributed to Cabral-Cano. [press via search: grist.org]
- Recommended print form: "parts of the city sink up to about 40 cm a year (satellite radar, 2014–2020)", or "up to 50 cm a year (Chaussard et al., 2021)". Either supports Issue 003's "tens of centimetres a year".

### B2. Why: the lake-bed clay
- The city stands on the soft, water-filled clays of the former Lake Texcoco. Pumping water from the aquifer beneath drains water out of the clay, and the clay compacts like a squeezed sponge, irreversibly. [scholarly via search: Chaussard 2021 abstract; JPL 2026]
- Who found the cause:
  - Roberto Gayol raised the alarm about the sinking (commonly dated 1925; the year was not in any snippet).
  - Nabor Carrillo explained it in 1948 using the new science of soil mechanics.
  - A Mexican case history says "23 years elapsed" between the two.

  [scholarly via search: PIAHS 2015 paper; USGS/UNESCO case-history chapter]
- The historic centre's subsidence has gone through four stages since 1900, tied to changes in the rate of water extraction. [scholarly via search, PIAHS 2015]
- Pumping for the city rose from 0 m³/s in 1860 to about 0.5 m³/s in 1910 and 1.5 m³/s in 1930. [via search, a table in a PIAHS paper; not opened]

### B3. The Metropolitan Cathedral
- "Forty-two years were required simply to lay its foundation". It was built partly over pre-Hispanic structures, which made the foundation uneven from the start. [Wikipedia-only]
- In October 1989 the base of the western tower stood 2.4 m lower than the apse: "the differential settlement between the base of the western tower and the apse reached 2.4 m". [scholarly via search: ISSMGE conference paper, 1997 (issmge.org PDF 1997_03_0012)]
- Underexcavation of the Cathedral and the Sagrario ran from August 1993 to June 1998. [scholarly via search: an ICSMGE paper on regional subsidence monitoring; Wikipedia gives "between 1993 and 1998"]
- What it did: it "nullified most of the differential settlement that accumulated during the previous 65 years". After the work ended, "the effects of regional subsidence reappeared and some of the corrections gained were lost". [scholarly via search]
- How it worked (principle only):
  - Shafts were dug down beside and under the building.
  - From them, small amounts of soft clay were drawn out from beneath the parts that had sunk least.
  - Those parts then settled down to meet the parts that had sunk most, so the building sinks more evenly.
  - A figure caption confirms a "shaft for the underexcavation process" (Ovando Shelley and Santoyo Villa, 2019).
  - Not verified: the number, diameter and depth of the shafts, and the volume of soil removed. [scholarly via search for the principle]
  - Wikipedia's wording ("placed shafts of concrete into the soft ground to give the edifice a more solid base") misdescribes it; do not follow it. [Wikipedia-only]
- Engineers: Enrique Santoyo Villa and Efraín Ovando Shelley are the published authors (books and papers 1997–2019, including "Six Years After", 2008). [scholarly via search]
  - Enrique Tamez González's role and any part played by John Burland (later of the Pisa rescue) did NOT appear in any snippet. [enthusiast/unverified; do not print]
- It was on the 1998 World Monuments Watch, and was "removed from the endangered list in 2000". [Wikipedia-only]
- Other events: fire of 17 January 1967 [Wikipedia-only]; damage in the 2017 earthquake; 23 lead relic boxes found during the repairs, January 2023 [Wikipedia-only, citing NBC News].
- The plumb line said to hang in the nave to show the lean: not verified. [enthusiast/unverified]

### B4. Palacio de Bellas Artes ("the opera house")
- Adamo Boari designed it; Porfirio Díaz laid the first stone in 1904.
  - By 1913 "the heavy building sank into the soft spongy subsoil" and the Revolution stopped work.
  - Federico Mariscal resumed in 1932; it was inaugurated on 29 November 1934.
  - Maria Callas sang *Norma* there in 1950.

  [Wikipedia-only]
- How much it has sunk:
  - "Since construction began in 1904 ... has sunk some four meters into the soft soil". [Wikipedia-only, citing Frommer's guide]
  - About 3 m below its original level. [press via search: TV Azteca, citing Excélsior; Sopitas]
  - Sinking was detected in 1907 and had reached 1.80 m by 1921. [press via search: Chilango; Cultura Colectiva]
  - The architect-historian Víctor Jiménez: it probably reached its greatest descent, "more or less 2 metres", in the 1910s and has stayed "more or less there". The phenomenon is not documented well enough for an exact figure, and since the 1990s the building has sunk at the rate of the city around it. [press via search: Sopitas]
- A good detail: "los escalones de acceso descienden, no suben" — you step down to enter, not up. [press via search: Cultura Colectiva; not verified by a visit]
- Check of "has gone down by the height of a room" (printed in Issue 003): NOT SAFE as printed.
  - The 3–4 m totals come from a travel guide and newspapers, and mix the building's own sinking with the whole city's.
  - The better-attested figure for sinking relative to its surroundings is about 1.8–2 m, by about 1921: less than a room.
  - No scholarly source was found.
  - Suggested wording: "the opera house sank about two metres into the mud within twenty years of its first stone, so visitors now step down into it". Or attribute: "popular accounts say three to four metres since 1904".

### B5. The Angel of Independence
- Built for the 1910 centenary of Independence by the architect Antonio Rivas Mercado.
  - Foundation stone: 2 January 1902. Inaugurated 16 September 1910. Column 36 m.
  - The Winged Victory fell in the earthquake of 28 July 1957; the monument reopened on 16 September 1958.

  [Wikipedia-only; NASA JPL 2026 also gives 36 m / 114 ft]
- Steps:
  - "Originally, nine steps led to the base, but due to land subsidence ... fourteen more steps have been added." [Wikipedia-only, citing the Mexico City government's tourism site, mexicocity.cdmx.gob.mx]
  - NASA/JPL, April 2026: the Angel "has had 14 steps added to its base as the land around it gradually sinks". [institutional via search]
  - Mi Modern Met, Billiken and one Chilango article instead say 17 extra steps, built in 1986 "to compensate for the three metres that separated the monument from the street". [press via search]
  - Another Chilango article: the piles of the base were being exposed as the ground fell, and the steps were added to cover them. [press via search]
- Why it "rises": the column stands on deep piles, so it sinks less than the street around it. The ground drops away and the monument seems to rise out of it. [press via search for the piles; the mechanism is standard but no scholarly source was reached]
- When the steps were added is not established. Count: 14 (city government and NASA) against 17 (press). Print "fourteen steps (city government and NASA figure)", without a date.

### B6. Check of what Issue 003 printed
Printed: "The capital stands on the bed of a lake the Aztecs built their city in, and as the water is pumped out from beneath it, parts of it sink by tens of centimetres a year. The cathedral leans; the opera house has gone down by the height of a room."
- Lake bed, pumping, "tens of centimetres a year": supported by the 2014–2021 radar studies and NASA 2026.
- "The cathedral leans": supported (2.4 m differential settlement in 1989), but it was largely straightened in 1993–98. Write "leaned" or "had to be straightened".
- "Height of a room": see B4. Recommend rewording.

### B7. A monument that measures the lake (bonus, for a side panel)
- The Monumento Hipsográfico (Monument to Enrico Martínez) stands beside the cathedral. [Wikipedia-only]
  - Made 1877–81 and inaugurated 5 May 1881; architect Francisco Jiménez, sculptor Miguel Noreña.
  - A bronze matron, crowned with laurel, represents Mexico City, on a marble pedestal from Tepeaca.
  - The pedestal shows the "acceptable" water levels of the lakes (Zumpango, Xochimilco, "Tlalocan", San Cristóbal), the city's coordinates, and the metre, yard and vara.
  - It was moved in 1924 from the corner of Moneda and Seminario to the south-west of the cathedral; since then its lake orientations are wrong.
- Enrico Martínez began draining the valley in 1607. The city flooded on 21 September 1629 and stayed under water for five years. He died in 1632. [Wikipedia-only]
- Wikipedia says the cantina "El Nivel" (1857–2008) took its name from the monument. That cannot be so if the cantina predates it. [Wikipedia-only; inconsistent]

### B8. Myth check
- "Mexico City sinks 1 m a year": false; the measured peak is about 0.4–0.5 m a year.
- "The pumping can be reversed and the city will rise": false; Chaussard 2021 found the compaction almost fully irreversible.
- "The cathedral is still leaning dangerously": it was largely corrected in 1993–98, though uneven sinking has partly returned.
- "Bellas Artes has sunk 4 m": poorly sourced; see B4.
- "The Angel was built on a hill": no source. It is the street that went down.

### B9. Five tests, Story B
1. Two sentences: yes.
2. Physical reaction: yes (steps that have to be added to a monument; a cathedral straightened by pulling mud from under it).
3. Beyond page one: rich (the cathedral engineering, the radar maps, the level monument).
4. Document to print: the NISAR map (if its credit allows) or the 1881 lake-level monument. The figures are a chart, not a document.
5. Evergreen: yes, if every rate carries its years.

Retelling: "Mexico City is built on the soft clay bed of a drained lake, and because water is pumped out from under it, parts of it sink by up to forty or fifty centimetres a year, a speed satellites can see from space. The cathedral sank so unevenly that engineers spent five years drawing mud out from under its higher end to straighten it, and the Angel of Independence, standing on piles, has had fourteen steps added as the street fell away around it."

### B10. Pictures, Story B (ranked)
1. LoC, "The Cathedral, City of Mexico, Mex.", William Henry Jackson (W.H. Jackson & Co., Denver; Detroit Publishing Co. no. 03160), dated [between 1880 and 1897].
   - Item page: https://www.loc.gov/pictures/item/2016799159/
   - Largest file: https://cdn.loc.gov/master/pnp/det/4a00000/4a03000/4a03400/4a03444a.tif. 10,229 × 8,148 px, 16-bit greyscale, verified from the TIFF header.
   - Preview: https://tile.loc.gov/storage-services/service/pnp/det/4a00000/4a03000/4a03400/4a03444v.jpg (1024 × 816).
   - "No known restrictions on publication".
   - Looked at and zoomed:
     - The full west front, both towers and the Sagrario to the right, with the garden of the plaza in front.
     - At the foot of the left (west) tower, on the street side, a round carved disc stands on a stepped base: the Sun Stone before its 1885 move. So the photograph is before August 1885.
   - Fine for a whole page.
2. LoC, "Plaza mayor, column on monument shows water level of lakes, City of Mexico, Mexico", H.C. White Co. stereograph no. 17604, 1908.
   - Item page: https://www.loc.gov/pictures/item/2020638628/
   - Largest: https://tile.loc.gov/storage-services/master/pnp/stereo/1s30000/1s32000/1s32800/1s32819u.tif (58.6 MB RGB, estimated about 6,100 × 3,200 px for the whole card, so about 2,900 px per half). Preview: 1s32819v.jpg (1024 × 534).
   - "No known restrictions on publication".
   - Looked at and zoomed:
     - A robed female statue on a tall pedestal inside a railing, with a vertical scale on the side of the pedestal.
     - Trees, and an ornate church front behind.
     - A sweeper with a broom in the foreground; a man carrying a box on his back.
   - Identification as the Monumento Hipsográfico (B7) is ours, from the caption and the statue (a female figure, as Wikipedia describes). It shows the monument in its pre-1924 position.
   - Use one half.
3. NASA ISS photograph iss073e0075943, 16 May 2025, about 3 a.m. local time, Mexico City at night.
   - Item: https://images.nasa.gov/details/iss073e0075943
   - File: https://images-assets.nasa.gov/image/iss073e0075943/iss073e0075943~orig.jpg. 8,256 × 5,504 px (verified).
   - NASA image, not copyrighted (credit "NASA").
   - Seen: a lit street grid spreading to the edges, with large unlit blocks. NASA's caption names them as the Lago de Texcoco nature preserve, the Lago Tláhuac-Xico preserve and Cumbres del Ajusco national park: the dark patches are what is left of the lake.
   - Very dark: needs careful printing on newsprint.
4. NASA/JPL NISAR subsidence map PIA26709 (April 2026).
   - Page: jpl.nasa.gov/images/pia26709-us-indian-spacecraft-captures-mexico-city-subsidence/ (not on the allowlist, not opened). Not in the NASA Images API (zero hits).
   - Credit line and licence unread. JPL images are usually public domain, but this one may carry ISRO or basemap credits: open the page before use. Pixel size unknown.
5. ESA "Mexico City subsidence" image, 2014 (esa.int/spaceinimages/Images/2014/12/Mexico_City_subsidence): seen only in search. ESA licences vary (some are CC BY-SA 3.0 IGO); not read.
6. Commons, from wikitext, licence pages not read:
   - Cathedral:
     - `File:Catedral y Sagrario Metropolitano 33.jpg`
     - `File:Mexico_City,_Metropolitan_Cathedral,_Kodachrome_by_Chalmers_Butterfield.jpg` (1940s)
     - `File:ArtifactsCathdralDF.JPG` (finds from the foundation work)
     - `File:Catedral Mexico 1880-1900.tif`
     - `File:Mexico City Cathedral bell tower.jpg`
   - Bellas Artes:
     - `File:Bellas Artes 01.jpg`
     - `File:Palacio de Bellas Artes, Mexico City, 1915.jpg` (under construction, 1915)
     - `File:044669 26 070 TEATRO NACIONAL NOVIEMBRE 28 1928 (33762325090).jpg` (1928; a Flickr upload, probably from an INAH photo archive; licence doubtful)
   - Angel:
     - `File:Angel de la independencia170409.jpg`
     - `File:Centenario9_columna_inauguracion.jpg` (inauguration, 1910)
     - `File:009520-003 DAÑOS DEL SISMO DEL DÍA 28 JULIO 29 1957 (30953952424).jpg` (1957; licence doubtful)
   - Monument:
     - `File:Monumento Hipsográfico.jpg`
     - `File:Palacio_Nacional_1880-1900.tif` (monument in its original place)
7. Drawable:
   - A section through the city: lake clay over the aquifer, a well, the clay squeezing.
   - The Angel's base with nine original steps and the added ones.
   - A cathedral section showing the 1993–98 shafts.

---

## STORY C — The lake city as the Spaniards first saw it (November 1519)

### C1. Dates and numbers
- Cortés entered Tenochtitlan on 8 November 1519. [Wikipedia-only: Tenochtitlan]
- In Díaz, the famous "Amadis" view comes the morning they reached the broad causeway on the way to Iztapalapa. They slept at Iztapalapa and entered Mexico "the following morning" (chapters LXXXVII–LXXXVIII). So the view is from the day BEFORE 8 November; Díaz gives no dates in these chapters. [primary]
- Population: estimates run from 200,000 to 400,000; "one of the few comprehensive academic surveys" gives 212,500 on 13.5 km². [Wikipedia-only]
- Cortés wrote that the city was as large as Seville or Córdoba, and that the Tlatelolco market was "twice the size of the city of Salamanca, with about 60,000 people trading daily". Sahagún gives 20,000 on ordinary days and 40,000 on feast days. [Wikipedia-only paraphrase of Cortés; the text of the letter was not reached]
- Prescott (1843) instead says the market was "thrice as large as the celebrated square of Salamanca". He cites a source other than Cortés (fol. 309). [public domain; secondary]
  - Lockhart's footnote 61 (1844) gives the "Anonymous Conqueror" via Ramusio: the market was "about three times larger than the one at Salamanca ... Every five days was a great market day, and from forty to fifty thousand people come to buy and sell there".
  - So: Cortés says twice, the Anonymous Conqueror three times.

### C2. Bernal Díaz: the exact passages (public domain)
Source: *The Memoirs of the Conquistador Bernal Diaz del Castillo, Written by Himself*, translated by John Ingram Lockhart, London: J. Hatchard and Son, 1844, vol. I. Project Gutenberg #32474, https://www.gutenberg.org/cache/epub/32474/pg32474.txt. Translation published 1844, so public domain; it may be printed at length. [primary]

Chapter LXXXVII (the causeway view, the day before the entry):
> "The next morning we reached the broad high road of Iztapalapan, whence we for the first time beheld the numbers of towns and villages built in the lake, and the still greater number of large townships on the mainland, with the level causeway which ran in a straight line into Mexico. Our astonishment was indeed raised to the highest pitch, and we could not help remarking to each other, that all these buildings resembled the fairy castles we read of in Amadis de Gaul; so high, majestic, and splendid did the temples, towers, and houses of the town, all built of massive stone and lime, rise up out of the midst of the lake. Indeed, many of our men believed what they saw was a mere dream. And the reader must not feel surprised at the manner in which I have expressed myself, for it is impossible to speak coolly of things which we had never seen nor heard of, nor even could have dreamt of, beforehand."

Same chapter, the gardens at Iztapalapa:
> "Indeed I do not believe a country was ever discovered which was equal in splendour to this; for Peru was not known at that time. But, at the present moment, there is not a vestige of all this remaining, and not a stone of this beautiful town is now standing."

Chapter LXXXVIII (8 November, entering the city):
> "The road along which we marched was eight paces in breadth, and if I still remember ran in a perfectly straight line to Mexico. ... the tops of all the temples and towers were crowded, while the lake beneath was completely covered with canoes filled with Indians, for all were curious to catch a glimpse of us. ... When we gazed upon all this splendour at once, we scarcely knew what to think, and we doubted whether all that we beheld was real. ... Innumerable crowds of canoes were plying everywhere around us; at regular distances we continually passed over new bridges, and before us lay the great city of Mexico in all its splendour. And we who were gazing upon all this, passing through innumerable crowds of human beings, were a mere handful of men, in all 450 ..."

Chapter XCII (four days later: Tlatelolco market, then the view from the top of the great temple):
> "The moment we arrived in this immense market, we were perfectly astonished at the vast numbers of people, the profusion of merchandise which was there exposed for sale, and at the good police and order that reigned throughout. ... everything put me in mind of my native town Medina del Campo during fair time, where every merchandise has a separate street assigned for its sale."

> "From this place we could likewise see the three causeways which led into Mexico ... We also observed the aqueduct which ran from Chapultepec, and provided the whole town with sweet water. ... The lake itself was crowded with canoes ... The bustle and noise occasioned by this multitude of human beings was so great that it could be heard at a distance of more than four miles. Some of our men, who had been at Constantinople and Rome, and travelled through the whole of Italy, said that they never had seen a market-place of such large dimensions, or which was so well regulated, or so crowded with people as this one at Mexico."

Also in chapter XCII, the list of goods. It includes human excrement sold from canoes for tanning, with Díaz's aside: "I can easily imagine that many of my readers will laugh at this; however, what I have stated is a fact". A good light touch, but check taste.

The Spanish original, with our translation. Source: *Verdadera historia de los sucesos de la conquista de la Nueva-España*, tomo I, Madrid: Imprenta de Tejado, 1862, cap. LXXXVII. Project Gutenberg #64945. Public domain. [primary]
> "y otro dia por la mañana llegamos á la calzada ancha, íbamos camino de Iztapalapa; y desde que vimos tantas ciudades y villas pobladas en el agua, y en tierra firme otras grandes poblaciones, y aquella calzada tan derecha por nivel cómo iba á Méjico, nos quedamos admirados, y deciamos que parecia á las casas de encantamiento que cuentan en el libro de Amadís, por las grandes torres y cues y edificios que tenian dentro en el agua, y todas de cal y canto; y aun algunos de nuestros soldados decian que si aquello que veian si era entre sueños. Y no es de maravillar que yo aquí lo escriba desta manera, porque hay que ponderar mucho en ello, que no sé cómo lo cuente, ver cosas nunca oidas ni vistas y aun soñadas, como vimos."

[our translation] "And the next morning we came to the broad causeway, on our way to Iztapalapa; and when we saw so many cities and towns built in the water, and other great towns on dry land, and that causeway running so straight and level to Mexico, we were struck with wonder, and said that it was like the enchanted places they tell of in the book of Amadís, because of the great towers and temples and buildings standing in the water, all of stone and mortar; and some of our soldiers even asked whether what they were seeing was a dream. And it is no wonder that I write it down like this, for there is so much in it to ponder that I do not know how to tell it: to see things never heard of, never seen, never even dreamed, as we saw them."

Same chapter, the lament: "Agora toda esta villa está por el suelo perdida, que no hay cosa en pié." [our translation] "Now this whole town lies fallen and lost, and nothing is left standing."

Chapter XCII: "que solamente el rumor y el zumbido de las voces y palabras que allí habia, sonaba más que de una legua; y entre nosotros hubo soldados que habian estado en muchas partes del mundo, y en Constantinopla y en toda Italia y Roma, y dijeron que plaza tan bien compasada y con tanto concierto, y tamaña y llena de tanta gente, no la habian visto." [our translation] "the mere murmur and hum of the voices and words there could be heard more than a league away; and there were soldiers among us who had been in many parts of the world, in Constantinople and all over Italy and Rome, and they said that a square so well laid out, so orderly, so large and so full of people, they had never seen."

Notes on the text:
- The 1862 edition reads "casas de encantamiento" ("houses of enchantment"). The reading behind Maudslay's familiar "like the enchantments they tell of in the legend of Amadis" is "cosas de encantamiento" ("enchanted things"). This is a manuscript or edition variant: quote one text consistently.
- Maudslay's translation (Hakluyt Society, 1908–16) is public domain (published before 1931; Maudslay died 1931). It could not be reached on allowed hosts, so its exact wording is not verified here. Lockhart's wording above IS verified.
- Lockhart's "more than four miles" renders "más de una legua" (a league is about 4.2 km); "more than a league" is closer.

### C3. Cortés, Second Letter (dated 30 October 1520)
- No English public-domain text was reachable. MacNutt (1908) and Folsom (1843) are not on Project Gutenberg (checked against the full catalogue). The LoC book search returned 503 twice; archive.org and HathiTrust are not on the allowlist.
- Nothing from the letter is quoted here. The 30 October 1520 date and the place of writing (Segura de la Frontera) were not verified this session.
- Prescott (Gutenberg #59820) cites it as "Rel. Seg. de Cortés, ap. Lorenzana" (the 1770 Mexico edition), but gives no long passage on the market.
- For a printed "document", Díaz (C2) is ready now. Cortés needs the MacNutt text opened (archive.org) before anything is printed.

### C4. Myth check
- "The Spaniards first saw the city on 8 November": the causeway view Díaz describes came the day before; the 8th is the entry and the meeting with Moctezuma.
- "Like the enchantments in Amadis": the wording is Maudslay's 1908 translation. Lockhart has "fairy castles we read of in Amadis de Gaul".
- "Venice of the New World": a later label, not Díaz's.

### C5. Five tests, Story C
1. Two sentences: yes.
2. Physical reaction: yes (soldiers asking if they were dreaming; the din heard a league away).
3. Beyond page one: yes (the market list, the view from the temple).
4. Document to print: YES (Díaz, Lockhart 1844, public domain, verified text; our translation from the 1862 Spanish).
5. Evergreen: entirely.

Retelling: "When Cortés's soldiers reached the causeway in November 1519 and saw towns and white towers standing in a lake, with a dead-straight road running across the water to Mexico, they asked each other whether they were dreaming, and one of them, Bernal Díaz, wrote that it was like the enchantments in the book of Amadís they had all read. Decades later the old soldier added that the lakeside town where they had slept that night now lay fallen, with nothing left standing."

### C6. Pictures, Story C (ranked)
1. LoC / World Digital Library, "Tenochtitlán, 1521": the map of Mexico City and its lake, c. 1550, painted on two joined pieces of parchment, 75 × 144 cm, original in Uppsala University Library (the "Uppsala map").
   - Item: https://www.loc.gov/item/2021668313/
   - IIIF full image: https://tile.loc.gov/image-services/iiif/service:gdc:gdcwdl:wd:l_:00:50:3:wdl_00503:4289/full/pct:100/0/default.jpg. 18,188 × 12,432 px per LoC metadata; I downloaded the 12.5% version, 2,274 × 1,554.
   - The rights field was empty in the search record. It is a c. 1550 two-dimensional work, so a faithful reproduction is public domain in the US. Read the LoC item's rights advisory before press.
   - Looked at:
     - The grid city on its island, surrounded by a green lake.
     - Zoomed: canoes with paddlers, a two-masted boat with square sails, and causeways (brown lines) crossing the water.
     - Hills, roads and small figures all round; a double-headed eagle at the bottom centre.
   - Superb for a large picture.
2. NASA ISS photograph iss073e0075943 (B10 no. 3): the same basin by night in 2025, with the lake bed dark. A "then and now" pair with no. 1.
3. NASA STS-62 photograph STS062-84-028, March 1994.
   - Item: https://images.nasa.gov/details/sts062-84-028
   - File: https://images-assets.nasa.gov/image/sts062-84-028/sts062-84-028~orig.jpg. 4,212 × 4,212 px (verified). NASA image, not copyrighted.
   - NASA calls it "the clearest photo of Mexico City taken from United States manned spacecraft".
   - Seen: the grey city grid filling the basin; brown volcanic hills; scattered cumulus cloud.
   - Zoomed: on the dry lake bed beside the grid there is a large dark rectangular pond and a big pale circular structure. NASA's caption says only "Large, man-made ponds east of the city". That they are Lago Nabor Carrillo and the Texcoco "Caracol" evaporator is my guess; not verified.
   - Orientation: NASA's caption says "North is to the upper right", which does not fit those ponds appearing at the left. Check the orientation before printing a compass arrow.
4. Commons `File:First European map of Tenochtitlan.jpg` (the 1524 Nuremberg woodcut; public domain by age). Licence page not read. The Met does not hold it: Met v1.1 search for "Temixtitan" gave 0 results, and "Tenochtitlan" gave 159 objects, mostly Aztec sculpture; no prints of the city.
5. Commons `File:Tenochtitlan.jpg` (a map of the western Lake Texcoco), and `File:Barrios Tenochtitlan OSM2.png` (districts over modern streets; probably CC BY-SA, check). Not read.
6. NASA/JPL ASTER PIA25555, "Xochimilco, Mexico": the chinampas, 27 April 2019; credit "NASA/METI/AIST/Japan Space Systems, and U.S./Japan ASTER Science Team". Found by the API, NOT looked at, licence not checked (it has Japanese co-credits).

---

## STORY D — Found under the city: the Sun Stone, Coatlicue and Coyolxauhqui

### D1. The 1790 finds
- The 2nd Count of Revillagigedo's works on the Plaza Mayor: sewers, levelling and paving. [Wikipedia-only: Aztec sun stone]
- Coatlicue: found 13 August 1790, in the main plaza "in front of the National Palace ... during the excavation of a water canal". Andesite, 2.52 m high. [Wikipedia-only: Coatlicue statue]
- Sun Stone:
  - Reported by the architect of public works, José Damián Ortiz de Castro, on 17 December 1790. It lay "half a yard (about 40 centimeters) under the ground surface", "about 100 feet" from the Coatlicue. [Wikipedia-only]
  - León y Gama's own position (as quoted via Chavero, Wikipedia's translation): "on December 17 of the same year, 1790, it was discovered only half a yard deep, and at a distance of 80 to the West from the same second door of the Royal Palace, and 37 north of the Portal of Flowers". [primary, at second hand]
  - 3.6 m across, 98 cm thick, 24,590 kg [Wikipedia-only]. Mayer, 1853: "eleven feet eight inches in diameter" [primary, public domain].
  - Modern dating: carved some time between 1502 and 1521 [Wikipedia-only].
- León y Gama asked the cathedral canon not to rebury it, arguing that Italy displayed its ancient monuments. [Wikipedia-only]
- On 2 July 1791 it was set on one side of the cathedral's west tower. [Wikipedia-only]
  - Calderón de la Barca, letters of early 1840 (published 1843), public domain: "We saw, as we passed out, the Aztec Calendar,—a round stone covered with hieroglyphics, which is still preserved and fastened on the outside of the cathedral." [primary; Gutenberg #9364, Letter the Seventh]
  - Mayer, 1853: "It is now walled into the west side of the cathedral". [primary; Gutenberg #37887]
  - The LoC photograph in B10 no. 1 shows it there.
- August 1885: moved to the Monolith Gallery of the museum on Moneda Street, on the initiative of the director Jesús Sánchez; people resented the "confinement" of a public icon. 1964: moved to the Museo Nacional de Antropología. [Wikipedia-only]
- León y Gama's book: *Descripción histórica y cronológica de las dos piedras que con ocasión del empedrado que se está formando en la plaza Principal de México, se hallaron en ella el año de 1790*, México: Impr. de F. de Zúñiga y Ontiveros, 1792. An enlarged edition by Carlos María Bustamante followed in 1832. [Wikipedia-only for the details]
  - Prescott (1843) calls it "a masterly treatise on this, and another Aztec monument". [public domain]
  - LoC digital copy: http://memory.loc.gov/service/rbc/rbc0001/2006/2006kislak2/2006kislak2.pdf (72 MB). Not requested: memory.loc.gov is off the allowlist, and the LoC book search returned 503. No sentence of León y Gama's own Spanish was reached, so there is nothing of his to translate yet.

### D2. The Coatlicue reburial story: what the sources actually say
- Wikipedia (citing Leask 2004 and Cordova 2023): moved in 1790 to the university; "soon buried on the orders of the clergy, because its presence resulted in worship ... buried in the patio"; "disinterred in 1803, so that Alexander von Humboldt could make drawings and a cast of it, after which it was reburied"; "dug up for the final time in 1823" so that William Bullock could make a cast, shown in 1824 at the Egyptian Hall, Piccadilly. [Wikipedia-only]
  - Note: Wikipedia calls the university the "National Autonomous University of Mexico", an anachronism. In 1790 it was the Real y Pontificia Universidad de México.
- Brantz Mayer, *Mexico, Aztec, Spanish and Republican*, Hartford, 1853, vol. 1. Public domain; Mayer had been secretary of the US legation in Mexico. [primary, mid-19th-century witness]
  > "In 1790, this idol was found buried in the great square of Mexico, whence it was removed to the court of the university; but as the priests feared that it might again tempt the Indians to their ancient worship, it was interred until the year 1821, since which time it has been exhibited to the public."

  This gives 1821, not 1823.
- Calderón de la Barca, early 1840, at the museum in the university: "We also saw the goddess of war lying in a corner of the court, beside the stone of sacrifices". The statue was then called Teoyaomiqui, the war goddess. [primary, 1843]
- Humboldt's own words: NOT FOUND this session.
  - The passage is expected in *Vues des Cordillères et monumens des peuples indigènes de l'Amérique* (Paris, 1810), the plate of "Teoyaomiqui".
  - English: Helen Maria Williams's translation, *Researches concerning the institutions & monuments of the ancient inhabitants of America*, London, 1814.
  - Neither is on Project Gutenberg; the LoC book search returned 503; archive.org is off the allowlist.
  - Prescott cites Humboldt, *Essai politique*, tom. ii, p. 40, on the calendar stone.
  - Until Humboldt's text is read, print the reburial story attributed ("according to accounts of the time" / "Mayer wrote in 1853"). Do NOT print "Humboldt wrote".
- Legend check:
  - "Reburied because she frightened or disturbed people": the sources say the clergy or "priests feared that it might again tempt the Indians to their ancient worship". Fear of worship, not of the statue itself.
  - "Buried again after Humboldt saw it": Wikipedia-only. Mayer instead says it stayed buried until 1821.
  - The 1803 dig for Humboldt is plausible (he was in Mexico City in 1803) but not verified here.
- Prescott, 1843, public domain: "the foundations of the cathedral ... are said to be entirely composed of" Aztec sculptures. A legend, reported as such.

### D3. Coyolxauhqui, 1978
- 21 February 1978: workers for the city's electricity company, digging at a spot popularly called the "island of the dogs", struck a carved stone disc "just over two meters down". [Wikipedia-only: Templo Mayor; Coyolxauhqui Stone gives the same date, citing Matos Moctezuma, *JAAR* 1985]
- Which company:
  - Wikipedia names the Comisión Federal de Electricidad (CFE).
  - Mexican accounts usually say the Compañía de Luz y Fuerza del Centro. [enthusiast/unverified: from general knowledge, not seen this session]
  - Print "electricity-company workers" until checked.
- Size:
  - "over 3.25 m in diameter, 30 cm thick, and weighing 8.5 t" (Templo Mayor article). [Wikipedia-only]
  - The Coyolxauhqui Stone article's infobox says 3.4 m; its text says 3.25 m.
  - Dating in that article contradicts itself: "c. 1473" and "created in 1438 under the rule of Axayacatl (1469–1481)"; 1438 is impossible. [Wikipedia-only]
  - Templo Mayor article: "end of the 15th century".
- It lay in place at the foot of the Huitzilopochtli side of the temple stairs: "one of the few great Aztec monuments that have been found fully in situ". [Wikipedia-only, citing Boone 1999]
- Aftermath: excavation 1978–82 under Eduardo Matos Moctezuma (the Templo Mayor Project, by presidential decree). 13 buildings were demolished; more than 7,000 objects found; the site museum opened in 1987 (architect Pedro Ramírez Vázquez). [Wikipedia-only]
- Earlier attempts: Leopoldo Batres dug under the cathedral at the end of the 19th century; Manuel Gamio found the south-west corner of the temple "in the first decades of the 20th century"; finds in 1933, 1948 and 1966. [Wikipedia-only]
- Unverified, commonly told: the exact corner (Guatemala and Argentina streets); that the find was made in the early hours; that the workers were laying a cable or transformer. [enthusiast/unverified]

### D4. Myth check
- "US soldiers used the Sun Stone for target practice in 1847": Wikipedia says Mexican sources allege it, but there is no evidence of such damage. Treat as legend.
- "General Scott planned to take it to Washington": Wikipedia-only.
- "The Sun Stone is a calendar": a modern debate; Wikipedia says the earliest readers (León y Gama, Humboldt) also wrongly thought it stood upright, and that Chavero (1875) showed it lay flat.
- LoC det.4a03446 (Commons `4a03446v.jpg`) is captioned on Wikipedia "in the Metropolitan Cathedral". LoC's own record says "In courtyard of the National Museum". Wikipedia is wrong.

### D5. Five tests, Story D
1. Two sentences: yes.
2. Physical reaction: yes (a goddess buried, dug up, buried again; a disc struck by a digger's spade under a street).
3. Beyond page one: yes.
4. Document to print: Mayer 1853 and Calderón 1843 (public domain, verified); the LoC photograph of the stone on the cathedral tower. León y Gama and Humboldt are not yet in hand.
5. Evergreen: yes.

Retelling: "In 1790 men levelling Mexico City's main square dug up a huge Aztec goddess and the great Sun Stone; the stone was propped against the cathedral tower for nearly a century, but the goddess was buried again by churchmen who feared she would be worshipped, and dug up only for visiting scholars. In 1978 electricity workers digging under a street hit another carved stone, the dismembered moon goddess, and the city tore down thirteen buildings to uncover the great temple of the Aztecs beneath it."

### D6. Pictures, Story D (ranked)
1. LoC det.4a03444, W.H. Jackson: the cathedral with the Sun Stone at the base of the west tower. See B10 no. 1 for URLs; 10,229 × 8,148 px verified; no known restrictions. Use a crop of the tower base, and the whole view.
2. LoC, "[The Aztec calendar stone, located at the base of the bell tower of the Cathedral, Mexico City, Mexico]", [before 1885], attributed to W.H. Jackson (Detroit Publishing Co. no. X 8575).
   - Item: https://www.loc.gov/pictures/item/2016817730/
   - Largest: https://cdn.loc.gov/master/pnp/det/4a20000/4a27000/4a27100/4a27184a.tif (160.1 MB, 16-bit; estimated about 10,300 × 7,750 px). Preview: https://tile.loc.gov/storage-services/service/pnp/det/4a20000/4a27000/4a27100/4a27184v.jpg (1024 × 769).
   - "No known restrictions on publication".
   - Looked at: a sharp close-up of the whole carved face, set on a masonry base. The background has been painted out on the negative.
   - Location: the scratched negative caption reads "08575 THE CALENDAR STONE NAT'L MUSEUM CITY OF MEXICO". So LoC's devised title (tower base) cannot be confirmed from the picture: caption it as the stone, not its setting.
   - Best close-up.
3. LoC, "Aztec calendar stone", [between 1880 and 1897], W.H. Jackson & Co., Detroit no. 03162.
   - Item: https://www.loc.gov/pictures/item/2016797237/
   - Largest: https://cdn.loc.gov/master/pnp/det/4a00000/4a03000/4a03400/4a03446a.tif (165.9 MB, 16-bit; estimated about 10,200 × 8,130 px). Preview: 4a03446v.jpg (1024 × 816).
   - No known restrictions.
   - LoC note: "In courtyard of the National Museum". Looked at: the stone against a coursed stone wall; printed notices appear pasted on the base blocks (unreadable).
   - So it is the stone after 1885, not on the cathedral.
4. LoC, "Aztec calendar stone", [before 1885], Detroit no. 01131.
   - https://www.loc.gov/pictures/item/2016818798/
   - Faded copy; only a 1024 × 821 preview, and a 0.2 MB TIFF. Second-rank.
5. LoC 2014647494, W.H. Jackson, "Mexico. Aztec calendar stone Mexico. Court of the museum." [1883 or 1884]. Not looked at. The museum-court caption with an 1883–84 date conflicts with the 1885 move: open question.
6. Commons (licence pages not read):
   - `File:PlazamayordepedroGualdi.JPG`: Pedro Gualdi's c. 1850 painting, showing the disc on the cathedral tower. Public domain by age; a faithful photograph of a 2D work.
   - `File:Johann-Salomon Hegi - Paseo de las Cadenas 1851.jpg`
   - `File:Native Americans. Aztec Calendar Stone, also called Stone of the Sun.tif`: New York State Archives; "Photographed in Cathedral tower before (1886)".
   - `File:Annotated Image of Coatlicue Statue.jpg`: León y Gama's 1792 drawing of the Coatlicue from all sides; public domain by age.
   - `File:Ancient mexico teoyamiqui.jpg`: Bullock's cast, London 1824; public domain by age.
   - `File:Statue of Coatlicue.jpg`
   - `File:Monolito_de_la_Piedra_del_Sol.jpg`
   - Coyolxauhqui:
     - `File:Mexico-3980 - Coyolxauhqui Stone (2508259597).jpg`
     - `File:CoyolxauhquiDisk cropped.JPG`
     - `File:Coyolxauhqui 4095977415 b89d64f008-2.jpg`
     - `File:MAF 0019174-038 (33327115952).jpg`: INAH archaeologists at the find, 1978. A Flickr upload, probably from an INAH photo archive; licence doubtful.
     - `File:Coyolxauhqui colores originales.jpg`: a colour reconstruction; author's rights likely.
   - Photographs of the 3D statues need their own CC licence.
7. Drawable: the Plaza Mayor in 1790 with the two find spots (León y Gama's measurements from the palace door); the Coyolxauhqui disc as a line drawing.

---

## Copyright of quotations
- Public domain, may be printed at length:
  - Díaz (Lockhart, 1844); Díaz in Spanish (Madrid, 1862).
  - Prescott (1843; the 1904 editorial notes in braces are also pre-1931).
  - Mayer (1853); Calderón de la Barca (1843).
  - Our own translations.
- Paraphrase or short credited quotes only:
  - The NASA/JPL text (US government, free, but credit it).
  - Chaussard 2021 and Cigna and Tapete 2021: quote the abstracts briefly.
  - The Mexican press (Chilango, México Desconocido, Sopitas, Excélsior).
- Maudslay's 1908 translation is public domain but was not reached.

## Blocked
- revistas.inah.gob.mx (WebFetch "ENOTFOUND", outside the allowlist): https://revistas.inah.gob.mx/index.php/hacervoz/article/download/21347/22745/44575. This is the INAH article on the 1967–70 Pino Suárez rescue: who, when, the stages, and possibly the temple's date and the conservation.
- www.loc.gov book and general search, HTTP 503 "Service Unavailable" twice, not retried further:
  - https://www.loc.gov/books/?q=cortes+letters+relation+macnutt&fo=json&c=25
  - https://www.loc.gov/search/?q=humboldt+researches+institutions+monuments+ancient+inhabitants+america&fo=json&c=20

  These would have given the Cortés letters (MacNutt/Folsom) and Humboldt's *Researches* (1814).
- tile.loc.gov IIIF info.json, HTTP 503: https://tile.loc.gov/image-services/iiif/service:pnp:det:4a20000:4a27000:4a27100:4a27184a/info.json (pixel size of the calendar-stone negative). The static JPEG on the same host worked.
- www.smithsonianmag.com, HTTP 403 Cloudflare "Just a moment": https://www.smithsonianmag.com/search/?q=Coyolxauhqui (press articles on the Templo Mayor and the sinking city).
- collectionapi.metmuseum.org /public/collection/v1/search: HTTP 410 (retired 2026-10-01; replaced by v1.1, which worked). Not a block, but other researchers should know.
- Not requested because they are off the allowlist (seen in search results only):
  - jpl.nasa.gov, nasa.gov, science.nasa.gov: the NISAR PIA26709 page and its credit line.
  - issmge.org: the 1997 cathedral underexcavation paper, with the shafts and the correction figures.
  - discovery.fiu.edu, zendy.io: Chaussard 2021.
  - iris.cnr.it: Cigna and Tapete 2021.
  - faculty.fiu.edu: Chaussard 2014.
  - piahs.copernicus.org: Gayol and Carrillo.
  - mexicocity.cdmx.gob.mx: the Angel steps; Pino Suárez.
  - memory.loc.gov: León y Gama 1792 PDF.
  - esa.int: the 2014 subsidence image.
  - eos.org.
  - archive.org (Maudslay, MacNutt, Williams/Humboldt); hmdb.org; chilango.com; mexicodesconocido.com.mx.
  - commons.wikimedia.org and upload.wikimedia.org, per the brief.
- Note: during one of my LoC requests, an [agent-proxy] line reported a refused connection to www.ngdc.noaa.gov. I made no request to that host; it presumably came from another agent sharing the proxy.

## Open questions
1. Pino Suárez:
   - The temple's date: which stages, and Aztec phases or earlier?
   - 4 or 6 stages; the diameter of the round structure.
   - Exactly how it is housed: open to the sky or roofed, and at what level against the corridor.
   - Gussinyer's own reports (INAH Boletín, c. 1969–70).
   - Which Ehécatl sculpture was found there.
   - Whether the Metro's "Coatlicue" sculpture is a separate find.
2. Cathedral:
   - The number, diameter and depth of the shafts; the volume of clay removed; the correction achieved in centimetres.
   - Whether Tamez led the work; whether Burland had any role.
   - Source: Santoyo and Ovando-Shelley; the ISSMGE 1997 paper.
3. Bellas Artes: an authoritative sinking figure (INBAL, or a scholarly source), relative versus absolute. The Issue 003 "height of a room" wording should be reconsidered.
4. Angel: 14 or 17 steps; when they were added (1986?).
5. Humboldt's own words on the Coatlicue (*Vues des Cordillères*, 1810; Williams, 1814), and León y Gama's own text (LoC PDF). Final exhumation: 1821 (Mayer) or 1823 (Wikipedia, Bullock)?
6. Cortés's Second Letter: an English public-domain text (MacNutt 1908) and the letter's date and place.
7. Coyolxauhqui: CFE or Luz y Fuerza; date 21 February (both Wikipedia articles) against other accounts; the exact street corner.
8. Jackson's "Court of the museum" photograph dated [1883 or 1884], against the stone's August 1885 move.
9. NISAR PIA26709: its credit line, licence and pixel size; also whether the NASA statement "14 steps" is NASA's own check or taken from the city website.
10. The orientation of NASA photograph STS062-84-028, and whether the ponds are Lago Nabor Carrillo and El Caracol.
