# Issue 005 Iceland: front-page fact ledger. Heimaey's eruption (Eldfell, 1973), the 1627 raid on the same island, and the pufflings

Tags: [primary] the document itself · [institutional] museum, university, government, USGS, NOAA, NASA, national library · [scholarly] peer-reviewed or academic book · [press] · [Wikipedia-only] · [enthusiast/unverified] · suffix "via search" = seen only in a search-engine snippet or summary, page not opened. Where sources disagree, both are given. Researcher R1. Downloads (untrusted data) are in /tmp/claude-0/s/504754327388/scratchpad/issue005/r1/ (request log: _requests.log in that folder).

## Method and limits

Read directly (full text):
- USGS, "Man Against Volcano: The Eruption on Heimaey, Vestmann Islands, Iceland", by Richard S. Williams, Jr. and James G. Moore. Both editions: 1st edition 1976 (USGS series INF-75-22; 20 pp., 300-dpi page scans) https://pubs.usgs.gov/gip/70039211/report.pdf ; 2nd revised edition 1983 (33 pp.; PDF recreated by USGS in 2000) https://pubs.usgs.gov/gip/heimaey/heimaey.pdf , index page https://pubs.usgs.gov/gip/heimaey/ (the same 1983 text is also at https://pubs.usgs.gov/unnumbered/7000025/report.pdf, found via the Publications Warehouse API, not opened). US federal works, public domain.
- USGS Open-File Report 97-724 (1997), "Lava-cooling operations during the 1973 eruption of Eldfell volcano, Heimaey, Vestmannaeyjar, Iceland", edited by Richard S. Williams, Jr. https://pubs.usgs.gov/of/1997/of97-724/ ; PDF https://pubs.usgs.gov/of/1997/0724/report.pdf . Contains Williams's own introduction (public domain) and two US State Department translations of Icelandic texts: Þorbjörn Sigurgeirsson's lecture (Nordic House, Reykjavík, 4 Nov 1973; printed in Tíminn, 19 Jan 1974) and Valdimar K. Jónsson & Matthías Matthíasson's engineering paper (1974; translated by Sigrún Rockmaker). The Icelandic originals are in copyright (Sigurgeirsson died 1988): short quotes only.
- NASA Technical Reports (archive.org copy): R. S. Williams Jr., "Geological and geophysical remote sensing of Iceland", Type I Progress Report, 1 May 1973 (NASA_NTRS_Archive_19730013572). Public domain.
- Gísli Pálsson, "Down to Earth: A Memoir" (punctum books, 2020), archive.org id oapen-20.500.12657-42661. Pálsson grew up on Heimaey; the book has long, interview-based chapters on the eruption night, the cooling and the one death. Licence CC BY-NC-SA 4.0 (stated on its copyright page): NC is not on our list, so paraphrase and short credited quotes only.
- Ólafur Egilsson's account of 1627 in the Reykjavík print of 1852, "Lítil saga umm herhlaup Tyrkjans á Íslandi árið 1627" (Landsbókasafn scan on archive.org, id Litilsagaummherh000301335v0OlafReyk; OCR text read via /stream/). It contains (a) the annal of Klaus Eyjólfsson, lögréttumaður, and (b) Ólafur's own narrative "eptir hans eigin handriti" (from his own manuscript). Public domain. Metadata only for the 1741 Danish edition (archive.org id EnkortBeretningO000602151v0OlafReyk).
- Raw wikitext (en.wikipedia, 5 requests, no 429): Eldfell, Turkish_Abductions, Guðríður_Símonardóttir, Heimaey, Vestmannaeyjar.
- iNaturalist API (puffins within 10 km of Heimaey; any open-licence photo within 1.2 km of Eldfell), and the photo files. Met Museum API v1.1 (Iceland, Westmann, puffin, Algiers, Barbary pirates: nothing usable). NASA Image Library (Heimaey, Westman Islands Iceland, Vestmannaeyjar: 0 hits).
- 12 web searches (budget used up).

Not read / out of reach: all Icelandic-language sources about 1973 (timarit.is newspapers and heimaslod.is, the Westman Islands local encyclopedia, failed with WebFetch; see Blocked). www.usgs.gov (USGS media pages) was refused by the network proxy. So the house counts, the "who stayed" figures and the pufflings' organiser rest on English sources only.

Requests: 50 curl requests in all (including one proxy refusal, two 404s and one 410), plus 12 web searches and 2 failed WebFetch attempts.

**Picture situation in one line:** the best public-domain 1973 photographs I could see are halftone reproductions in the USGS booklet. The largest usable scans are about 1,500 px wide (1976 edition at 300 dpi). The higher-resolution copies probably live in the USGS Photographic Library and on Commons, which I could not open.

---

## STORY A: Heimaey, 23 January to early July 1973 (Eldfell)

### A1. The island and the town before
- Heimaey is the only inhabited island of the Vestmannaeyjar (Westman Islands) off Iceland's south coast. The town is also called Vestmannaeyjar (Vestmannaeyjabær). Before the eruption it was the country's premier fishing port; the harbour on Heimaey "is the best along the entire south coast of Iceland". [institutional: USGS booklet 1983]
- Population at the time: 5,300 [institutional: USGS 1983 and 1976]. Pálsson: "around five thousand people" were given places on about seventy boats. [scholarly memoir, CC BY-NC-SA]
- Helgafell, the old volcano just south-east of town, last erupted about 5,000 years ago (1983 edition) or 6,000 years ago (1976 edition; also its p. 12 caption: "the 6,000-yr-old Helgafell"). [institutional: the two editions disagree]. Pálsson: people "had been living beside the mountain for over a thousand years and it had never erupted". [memoir]
- Before 1973 the last eruption in the archipelago was Surtsey (1963–67), which made a new island. [Wikipedia-only: Vestmannaeyjar]. USGS: Eldfell was "the fifth [eruption] in Iceland in a little over a decade". [institutional 1976]

### A2. Warning: was there any?
- Seismometers 60 km away on the mainland recorded small tremors from about 20:00 on 21 January; more than 100 between 01:00 and 03:00 on 22 January; then seven tremors from 23:00 on 22 January to 01:34 on 23 January, growing shallower and moving towards the town; largest 2.7. [Wikipedia-only, citing Thorarinsson et al., Nature 241 (9 Feb 1973) 372–375]
- People on the island felt vibrations that evening. When women playing cards phoned the Westman Islands Radio station to ask whether these were earthquakes, they were told "No, no" and that nothing was happening. [scholarly memoir: Pálsson, from interviews; wording to be re-checked]
- Conclusion: there was instrument data but no warning to the public. "The onset of the eruption was therefore almost entirely unexpected." [Wikipedia-only]

### A3. The opening of the fissure (night of 22–23 January)
- Weather: Monday 22 January was stormy, "a howling gale from the southeast". By the time of the eruption "the storm had died down, and the wind had dropped". [memoir]. The storm is why the fleet was in harbour: "Because of severe storms in the days before the eruption, almost the entire fishing fleet was in the harbor" [Wikipedia-only, citation needed]; storm on the 22nd and about 60 boats in port [press via search: watchers.news]. USGS says only: "The fishing fleet in port expedited the evacuation." [institutional 1983]
- Time: "just before 2 a.m., January 23" [institutional: USGS 1983]; "about 2 a.m." [USGS 1976]; "about 01:55" [Wikipedia-only, citation needed]. The card players in Pálsson's memoir threw down their cards "around 1:30" when the vibration persisted; the fissure itself came later. [memoir]
- Place: on the eastern side of Heimaey, about 1,100 yards (1 km) from the centre of town [USGS 1983]; about 200 m east of the farm Kirkjubær ("Church farm") [Wikipedia-only, citation needed]. Pálsson: it began by Axlarsteinn ("Shoulder Stone"), a man-high rock on the north-east shoulder of Helgafell above the ring road. [memoir]
- Length: a north-north-east fissure "rapidly opened to about 1.25 miles, traversing the island from one shore to the other" [USGS 1983]; "about 1 3/4 miles" [USGS 1976]; a 1983 photo caption says "a 0.9-mi ... fissure"; Wikipedia: from 300 m to 2 km quickly, maximum about 3 km in the first hours, with submarine activity offshore at both ends. Safe wording: "about two kilometres, from shore to shore".
- Spectacle: "Spectacular continuous lava fountains (curtain of fire) played in the initial phase" [USGS 1983]; fountains 50–150 m high [Wikipedia, citing Nature 1973]. Activity soon concentrated on one vent about 0.8 km north of Helgafell. [Wikipedia-only]

### A4. The evacuation, hour by hour (times from different sources; treat as approximate)
- About 02:00: police and fire sirens; police went house to house. [memoir; Wikipedia says fire engines sounded sirens]
- Westman Islands Radio sent a Mayday on the distress frequency 2182 kHz. Pálsson prints it as: "MAYDAY, MAYDAY, MAYDAY. THIS IS WESTMAN ISLANDS RADIO. ERUPTION IN THE WESTMAN ISLANDS. WE NEED HELP FOR 5000 PEOPLE." [memoir; the wording of the original message is not verified against a log]
- About 02:30: first boats leave for Þorlákshöfn [Wikipedia-only, citation needed]. Civil defence activated about 02:40; most boats left 03:00–07:00 [press via search: watchers.news].
- Just before 03:00: civil-defence leaders meet in Reykjavík. Just before 04:00: the national radio RÚV goes on air with the news. [memoir]
- The crossing took about four hours in a heavy swell. Gjafar carried close to 400 people, the most of any Heimaey boat; Ísleifur carried 109. [memoir]
- 07:15: first boat (Arnar ÁR 55) lands at Þorlákshöfn [press via search: watchers.news]. "Most of the boats reached land at Þorlákshöfn ... between seven and eight in the morning, still in inky darkness". Sunrise that day was about 10:30. [memoir]
- By air: Icelandair, with helicopters and planes from the US base at Keflavík, flew out people who could not go by boat (the elderly, hospital patients, pregnant women). [memoir; Wikipedia; press via search: Iceland Review 2013 says US military helicopters took hospital patients]
- About 14:00: the last stragglers (the wooden boat Andvari, which had tried to tow the disabled steel boat Hrönn) reach port. [memoir]
- USGS summary, the basis of the Issue 004 teaser: "Within 6 hours after the eruption began, nearly all of Heimaey's 5,300 residents had been evacuated safely to the mainland. This rapid evacuation was accomplished through the foresight of the Icelandic State Civil Defense Organization, which had a contingency evacuation plan ready for just such a disaster. The fishing fleet in port expedited the evacuation." [institutional 1983; PD]
- Different count: a 2026 Journal of Applied Volcanology paper says "around 5,000 people" were evacuated "within the first 15 h". [scholarly via search: DOI 10.1186/s13617-026-00165-8; not opened]
- Livestock: about 50 cattle from Kirkjubær were taken to a fish plant and slaughtered; horses were released and one ran into the lava. Wikipedia says cattle, horses and sheep were slaughtered. The Kirkjubær farmer, Þorbjörn Guðjónsson, said he had nothing to complain about: his forebears had fled to the island from the Laki eruption "with everything they owned in a single chest". [memoir; short quote]

### A5. Who stayed, and outside help
- "The few people left behind on Heimaey, perhaps one hundred, were in the thick of it." [memoir]. Wikipedia: "A few people remained to carry out essential functions and to salvage belongings". Numbers rose later with pumping crews and volunteers (see A9, A10). Exact figures by date are an open question.
- US forces from the NATO base at Keflavík: helicopters on the first night (A4). The Keflavík airport fire station sent the first pumps and hoses by air [Sigurgeirsson lecture, OFR 97-724]. US soldiers helped dig out ash later [memoir]. In March the US provided the big pumps (A9).
- Foreign aid in money (USGS 1983): Denmark $1,488,000; United States $339,000; Faroe Islands $97,600; all nations about $2.1 million, plus $380,000 from international organisations and private groups. Inside Iceland a special tax paid for the clean-up. [institutional]

### A6. The one death
- USGS: "One fatality resulted from breathing gas within a building, and several other people were partially overcome by the gas." The gas was 98 percent carbon dioxide with some carbon monoxide and methane, and collected in low areas and cellars. [institutional 1983; 1976: "One reported fatality"]
- Who: Sigurgeir Örn Sigurgeirsson, known as Össi, 30, a fisherman from Reykjavík on the boat Sæunn VE. His boat came ashore on 22 March; he did not return to it and was reported missing. On 4 April firefighters with breathing apparatus found his body in the town pharmacy. He had climbed in through an upper window over the piled ash and opened a trapdoor to the gas-filled ground floor. Pálsson, citing a friend's later evidence, says Össi had been badly burned in an accident at sea and had become dependent on painkillers, and went to the abandoned pharmacy to look for them. Pálsson calls him the "sole victim" and notes that the official line was "No lives were lost". [memoir, from press reports of April 1973 and interviews]
- Confirmation: "man found in the pharmacy basement ... in March" [press via search: Iceland Review 2013]; "attempted to steal prescription drugs" [press via search: Reykjavík Grapevine 2013]. The Wikipedia line ("a man who died from CO2 poisoning after entering a cellar") cites Blong, Volcanic Hazards (1984), p. 120.
- Myth check: "no one died" is wrong; "one man died" is right. The drug detail and the man's name are an editorial decision (he has living relatives).

### A7. Ash, the cone and its name
- Tephra (ash and cinders): strong easterly winds in the first days dropped a major fall on the town, completely burying homes close to the vent. By 29 January deposits ranged from less than 1 yard in the north-west of town to more than 5 yards in the south-east [USGS 1983]; 1.1 ft to more than 15 ft, and more than 328 ft on the flanks of the cone [USGS 1976]. The eruption column occasionally rose to 9,000 m [Wikipedia, quoting Nature 1973]. Tephra fall slackened by early February. [USGS]
- Cone: within two days a cinder cone more than 110 yards (about 100 m) high [USGS 1983; 1976 says 109 yd]. By the end of February "more than 200 yards high" [USGS 1976]. Eldfell eventually grew "to be similar in height to Helgafell" (Helgafell is 741 ft, 226 m) [USGS 1983]. Wikipedia says it ended at about 220 m and later settled by 18–20 m [Wikipedia-only]. Safe wording: "about 200 metres".
- Name: "later named Eldfell or 'fire mountain' by the official Icelandic place name committee" [USGS 1983]. It was first called Kirkjufell ("Church Mountain") after Kirkjubær; the committee chose Eldfell "despite local opposition" [Wikipedia-only]. In his NASA progress report of 1 May 1973 Williams still calls it "the 23 January 1973 effusive volcanic eruption of Kirkjufell". [primary: NASA NTRS 19730013572, PD]
- "Flakkarinn" (The Wanderer): a large block of welded scoria broke off the cone and rode on the lava flow towards the harbour; the 1976 edition prints the name as "Flakkarann". [USGS]. It stopped well short of the water and broke up. [Wikipedia-only]

### A8. Houses lost: how many, of how many
- USGS 1983: by early May about 300 buildings had been engulfed by lava or gutted by fire, and another 60–70 homes buried by tephra. "Before the eruption was over, approximately one-third of the town of Vestmannaeyjar had been obliterated". [institutional]
- Other figures: "around 400 homes" [Wikipedia-only: Eldfell lead]; "417" homes/buildings (source unclear, via search); Sigurgeirsson: lava covered one-fifth of the town [OFR 97-724]; Vestmannaeyjar article: "one-fifth of the town was destroyed" [Wikipedia, citing BBC 2014].
- The total number of houses in the town in 1973 is NOT established (the Icelandic sources were out of reach). Do not print "X of Y" until heimaslod.is or an Icelandic statistic is checked.
- Late March surge: a second flow on the west side of the main flow covered many houses, destroyed a large fish-freezing plant, damaged two others and hit the town power plant [USGS 1983; 1976 adds "about 60 additional homes"].
- Roofs: "dozens were saved by crews of volunteers who cleared the roofs of accumulated tephra and tacked corrugated iron 'shutters' over the windows". [USGS 1983, PD]
- Houses moved: I found no source for houses being physically moved during the eruption. Open question.

### A9. The lava, the harbour and the seawater (the core of the story)
- The threat: by early February the lava was narrowing the harbour entrance, "a situation which threatened the future use of Vestmannaeyjar as Iceland's prime fishing port". [USGS 1983]. A fall-back plan was to cut a new channel through a low sand spit on the north side of the island. [Wikipedia-only]
- The idea: physicist Þorbjörn Sigurgeirsson (1917–1988) had done a small water-spraying test on lava on Surtsey in January 1967, near the Pálsbær hut, and became a strong proponent. [institutional: Williams, OFR 97-724]. The 1976 booklet notes that Rev. Jón Steingrímsson, watching the Laki eruption (1783), was "probably the first to note the effect of water on the flow of lava". [institutional]
- Start: cooling began on 7 February 1973 by the Vestmannaeyjar fire brigade, with pumps and hoses flown from the fire station at Keflavík International Airport [Williams intro; Jónsson & Matthíasson text, OFR 97-724]. Other dates: 6 February [Wikipedia; a figure legend in Jónsson & Matthíasson]. Write "early February".
- Sandey: the pumping dredger Sandey (owned by Björgun hf.) arrived on 1 March, with the harbour boat Lóðsinn. It pumped about 400 litres a second through a 200 m steel pipeline from the harbour. After 15 days and about 0.5 million m³, a solid barrier stopped the lava tongue at the harbour mouth. [OFR 97-724 translations, short paraphrase]
- Closest approach, in Sigurgeirsson's words (translation in OFR 97-724; Icelandic original in copyright, short quote): the lava tongue "failed by only about 100 m to block the entrance to the harbor".
- The 11 March report asking for big pumps was signed by Sigurgeirsson, Sveinn Eiríksson, Þórhallur Jónsson, Pálmi R. Pálmason, Páll Zóphóníasson and Guðmundur Karlsson. They asked for 800 litres a second at 60 m head within a week. [OFR 97-724]. Sveinn Eiríksson was Fire Chief at Keflavík International Airport [OFR 97-724]; Pálsson calls him "the Westman Islands Fire Chief" (conflict; OFR is the earlier, more formal source). Pálsson also describes how the US ambassador, Frederick Irving, was asked for help. [memoir]
- US pumps: 32 pumps reached Keflavík on 26–30 March in three USAF C-141s and one C-5 [Jónsson & Matthíasson]. Totals: 43 pumps; about half were borrowed diesel units, returned in December 1973; 23 were old petrol "invasion pumps" built before 1953 for US Navy fuel landings; the US later said the rest need not be returned. [OFR 97-724]. USGS 1983: pumps "leased from the United States"; Sigurgeirsson: "About 50 large pumps ... airlifted ... from the United States". Pipes were plastic, from the Reykjalundur works. [OFR]
- Scale: up to about 1 m³ (1.3 cubic yards) of seawater a second [USGS 1983; J&M about 1,000 l/s]. Pipe: more than 19 miles, 75 percent plastic [USGS 1983]; more than 12 km [J&M]: conflict, give neither or "many kilometres". Crews: 75 men round the clock in early April, then 45, 30, 15. Shifts of 13 days (8 a.m. to 10 p.m.) then 2 days off. The crews on the hot lava were called "the Suicide Squad" (Pálsson adds "Death Squad"). No serious accidents. A bulldozer was driven onto moving lava to make tracks for the pipes, probably for the first time anywhere. [OFR; memoir]
- End and totals: pumping ended 10 July 1973 [USGS 1983; OFR]; Pálsson says the last pumps were turned off on 7 July. Water pumped: about 8 million cubic yards (6.1 million m³) [USGS 1983]; 7.3 million yd³ [USGS 1976]; 6.2 million tonnes [J&M]; about 6 million m³ [Sigurgeirsson]; 6.8 billion litres [BBC 2014, via Wikipedia]. Lava solidified: about 5 million yd³ (3.8 million m³) [USGS 1983]; about 4 million m³ [Sigurgeirsson]. Wikipedia's "7.3 million cubic metres" looks like the 1976 cubic-yard figure with the wrong unit (myth check). Safe wording: "about six million tonnes of seawater".
- Cost: about $1.5 million [USGS 1983]; 134,640,000 krónur, about $1,447,742 at 93 kr to the dollar [J&M]. Salt left on the lava: about 220,000 tonnes [J&M].
- Did it work? Both views:
  - For: "the potential damage probably was reduced by the spraying of seawater onto the advancing lava flows, causing them to be slowed, stopped, or diverted from the undamaged portion of the town"; "the work on Heimaey represented the greatest effort ever attempted to control lava flows". Cooled lava moved 50–100 times more slowly. [USGS 1983, PD]. Sigurgeirsson: without cooling the tongue would have kept advancing "for a whole month longer". [OFR translation; short quote]. The harbour was saved and became better (A12).
  - Caution: Sigurgeirsson himself: "The true value of the lava-cooling operations on Heimaey will probably never be known." [OFR translation; short quote]. Lava still broke through in late March and on Easter Day (22 April) and destroyed the eastern districts. Wikipedia calls the method suited to a "special case": close to town, slow lava, seawater next to it, good transport. [Wikipedia, citing Williams & Moore]
- Eruption end: last signs of activity 26 June; Sigurgeirsson climbed down into the crater on 2 July [OFR]; Civil Defence declared the eruption over on 3 July 1973 [memoir; the crater watch ran 26 April to 3 July per J&M]. Duration "155 days" [Wikipedia-only: Vestmannaeyjar]. USGS: "early July".
- Output: about 300 million yd³ (230 million m³) of lava and 26 million yd³ (20 million m³) of tephra [USGS 1983]; about 250 million m³ [Sigurgeirsson]. Lava temperature 1,030–1,055 °C in the first week [USGS]; a borehole on 13 July measured 1,050 °C [OFR].

### A10. Volunteers and the clean-up
- Roofs (A8): volunteers shovelled tephra off roofs and nailed corrugated iron over windows. [USGS]
- A tephra wall was built to divert gas from the town and a trench dug; these were only partly effective. [USGS; Wikipedia]
- After the eruption, between one and two hundred people worked at a time on clearing the ash, from the west of town (thinnest ash) eastwards. Students from Reykjavík, people with family ties to the islands and others from all over Iceland came to help. [memoir]
- About 2 million yd³ of tephra were cleared [USGS 1983; 1976: more than 1.3 million]. It was used to lengthen the airport runway and as landfill for 200 new homes. [USGS]

### A11. The return and population since (give years)
- Summer 1974: about 2,600 back, about half [USGS 1983]. March 1975: 4,300, 80 percent [USGS 1983]. End of 1975: about 85 percent [Wikipedia, citing Nakamura, Sigurdsson & Steinsson, NBER working paper 22392, 2016]. The same study: 42 percent of people whose houses were destroyed had not returned by the end of 1975, against 27 percent of the others; the move raised the later earnings and education of those under 25 in 1973. [scholarly via Wikipedia]
- 1 December 1982: 4,657 [USGS 1983].
- Recent: municipality 4,639 (2024) [Wikipedia-only: infobox]; Heimaey urban area 4,414 (2022, Statistics Iceland) [Wikipedia-only]. Safe wording: "about 4,600 people (2024), fewer than before the eruption".
- Land: the eruption added nearly a square mile, about 20 percent [USGS 1983]; 2.1 km² [Wikipedia: Vestmannaeyjar] or 2.5 km² [Wikipedia: Eldfell]. Heimaey now 13.4 km². [Wikipedia-only]

### A12. The harbour and the "breakwater"
- USGS 1983: "The tongue of lava that almost blocked the harbor entrance has also been turned into an asset and is now acting as a breakwater, helping to protect the harbor from storms." [institutional; PD; matches the Issue 004 teaser]
- USGS 1976 was more cautious. The lava tongue was "temporarily at least helping to protect the harbor from storms. Unfortunately, as this lava breakwater is eroded, the resulting debris may produce shoaling and may ultimately form a baymouth bar". [institutional; PD]
- NBER 2016 via Wikipedia: "the new lava field actually improved the harbor". [scholarly via Wikipedia]. Whether shoaling happened after 1976 is an open question.

### A13. Heat from the lava (late 1970s)
- First house connected early 1974; more houses and the hospital over the next five years. [USGS 1983]
- Late 1979: a district-heating system began using four square areas of the lava field, each 110 × 110 yards; each quarter-square could give 5 MW of hot water at peak load (2.5 MW normal). By early 1982 nearly every home was connected. It was projected to last about ten years. [USGS 1983, from information by Sveinbjörn Björnsson]
- Pálsson: lava heat harnessed "In 1978" and the system ran about ten years. Wikipedia: construction began in 1979, "up to 40 MW". [conflict in start year; say "from the late 1970s", and say it has ended]

### A14. USGS, NASA and the 1973 press
- Williams spent 3–15 February 1973 in Iceland, partly "to carry out geological research, with Icelandic scientists, on the 23 January 1973 effusive volcanic eruption of Kirkjufell". NOAA-2 imaged the eruption in visible and thermal infrared. In March and April 1973 he lectured in Washington and Nebraska on "Kirkjufell volcanic eruption: Destruction of the town of Vestmannaeyjar", once at the Icelandic ambassador's residence. [primary: NASA NTRS 19730013572, PD]
- The booklet's satellite pictures: NOAA-2 thermal-infrared image 33 hours after the start, the plume extending 37 miles downwind (NOAA National Environmental Satellite Service); Landsat-1 also imaged the island; NASA aerial thermograph of 20 August 1973. [institutional]
- Why USGS cared: the possibility that "procedures used to control flowing lava" on Heimaey could be used in Hawaii and elsewhere. [USGS 1983]
- 1973 newspapers (Morgunblaðið, Tíminn, Vísir) were NOT read: timarit.is out of reach. Pálsson quotes Vísir, 26 March 1973, and Tíminn, 24 January 1973. Haroun Tazieff visited and slept at the town aquarium (AP report quoted by Pálsson). [memoir]
- Photographers of the first hours (all Icelandic; in copyright; exclude): Kristján H. Kristjánsson (a student, son of the pharmacists), Sigurgeir Jónasson, Gunnar M. Andrésson, Sveinn Þormóðsson (evacuees landing at Þorlákshöfn). [memoir]

### A15. Myth check, Story A
- "No one died": false; one man died of gas (A6).
- "The whole population was evacuated" / "everyone left": about 100 stayed on the first night, and hundreds worked on the island during the eruption.
- "Month-long evacuation" (Wikipedia, Vestmannaeyjar): wrong. The eruption lasted about five months, and return began only after July 1973.
- "Within six hours": the USGS figure. Boats were still landing at 07:00–08:00 and one pair at about 14:00; a 2026 paper says 15 h. Prefer "by morning" or "within hours", or attribute it to USGS.
- "The seawater stopped the eruption": no. It slowed and steered lava fronts; the eruption ended by itself in early July.
- "The lava would have closed the harbour without the pumping": plausible and believed by the scientists in charge, but not provable (Sigurgeirsson: "will probably never be known").
- "7.3 million cubic metres of water" (Wikipedia): probably cubic yards (A9).
- "Over a third of Iceland's fish catch" (Wikipedia, citation needed): unverified; do not print.
- Fissure length: 1.25 mi (USGS 1983), 1.75 mi (USGS 1976), up to 3 km (Wikipedia). Print "about 2 km".
- Name: Kirkjufell first, Eldfell by committee decision (A7).

### A16. Quotations and copyright, Story A
- USGS booklet texts (1976, 1983) and OFR 97-724 introduction by Williams: US federal works, public domain. Free to quote at length. Key lines (exact, from the 1983 PDF):
  > "Within 6 hours after the eruption began, nearly all of Heimaey's 5,300 residents had been evacuated safely to the mainland. This rapid evacuation was accomplished through the foresight of the Icelandic State Civil Defense Organization, which had a contingency evacuation plan ready for just such a disaster. The fishing fleet in port expedited the evacuation."
  > "dozens were saved by crews of volunteers who cleared the roofs of accumulated tephra and tacked corrugated iron 'shutters' over the windows."
  > "It has been established clearly that the work on Heimaey represented the greatest effort ever attempted to control lava flows" (wording around the page break to be re-checked)
  > "The tongue of lava that almost blocked the harbor entrance has also been turned into an asset and is now acting as a breakwater, helping to protect the harbor from storms."
  > "The initial social impact was in the total upheaval of a 1,000-year-old island community."
- Sigurgeirsson's lecture and Jónsson & Matthíasson's paper: Icelandic works in copyright. The English versions are US government translations, but translating does not free the original. Short credited quotes only: "failed by only about 100 m to block the entrance to the harbor"; "The true value of the lava-cooling operations on Heimaey will probably never be known".
- Pálsson memoir: CC BY-NC-SA 4.0. Paraphrase; short credited quotes only (e.g. the Mayday text, "with everything they owned in a single chest").
- Eyewitness accounts that are PD US federal works: none found beyond the USGS texts. No 1973 US government eyewitness narrative was found (Chronicling America and loc.gov are off-limits).

### A17. Five tests, Story A
1. Two sentences: yes (below).
2. Physical reaction: yes. The ground opens 1 km from sleeping houses at 2 a.m.; men in hoods aim fire hoses at a moving wall of lava; a town half under black ash.
3. Enough beyond page one: yes. The fleet in port because of a storm, Sigurgeirsson's Surtsey experiment, the US pumps flown in, the one death, the lava heating, the return.
4. Real document to print: yes. The USGS booklet's pages and photographs (PD). The Mayday text is good but comes via the memoir.
5. Evergreen: yes, if the population and harbour lines carry years (4,657 in 1982; about 4,600 in 2024).

Two-sentence retelling: Just before 2 a.m. on 23 January 1973 a fissure split Heimaey a kilometre from its only town. By morning the storm-bound fishing fleet had carried nearly all 5,300 people to the mainland, and for five months crews pumped about six million tonnes of seawater onto the lava, which stopped about 100 metres short of closing the harbour mouth.

### A18. Pictures, Story A (ranked; all seen by me unless stated)

1. **Seawater jets on the lava front, seen from the outer harbour, 4 May 1973.**
   - Item: USGS "Man Against Volcano", 1st ed. 1976, p. 12 (lower photo), https://pubs.usgs.gov/gip/70039211/report.pdf ; also 1983 ed. p. 14, https://pubs.usgs.gov/gip/heimaey/heimaey.pdf .
   - Largest file: my crop of the 1976 300-dpi page scan, 1520 × 1110 px (halftone dots visible; needs descreening): /tmp/claude-0/s/504754327388/scratchpad/issue005/r1/usgs1976_p12_seawater_spray.jpg . 1983 PDF image: 746 × 547 px.
   - Creator: not credited (authors Williams and Moore, USGS, are the likely photographers; not stated).
   - Date: printed "May 4, 1975" in both editions. It must be 1973 (pumping ended 10 July 1973).
   - What I saw: black blocky lava front across the whole frame, wrapped in white steam with a dark plume above; at least six white water jets arcing onto the lava from the left; at the waterline a cluster of vessels with a lattice tower (possibly the dredger Sandey; not confirmed); calm water in the foreground.
   - Licence: public domain presumed. Basis: US federal publication (17 U.S.C. 105). Non-federal photos in the same booklet are credited by name (Sólarfilma, Iceland Geodetic Survey), and this one carries no credit. Weak point: the photographer is unconfirmed.
2. **Fish-factory street filled by lava, 23 July 1973. Credited to Williams.**
   - Item: 1976 ed. p. 10; 1983 ed. (image 12). Credit given in OFR 97-724, fig. 22: "taken by Richard S. Williams, Jr., U.S. Geological Survey", from under the elevated passageway between Fiskiðjan hf. and Ísfélag Vestmannaeyja hf.
   - Largest file: crop from the 1976 scan, 1500 × 975 px: /tmp/claude-0/s/504754327388/scratchpad/issue005/r1/usgs_williams_19730723_fishfactories_from1976scan.jpg ; 1983 PDF 752 × 468 px.
   - What I saw: a wall of black blocky lava filling a street between two pale fish-factory buildings, twisted metal debris at its foot on the right, a bent drainpipe on the left building. The caption's "two boys sweeping" are not visible in either reproduction (I zoomed both).
   - Licence: public domain. Basis: work of a USGS employee in his official duties (17 U.S.C. 105).
   - Companion: the same street cleared, 7 July 1974, also by Williams (1983 PDF image 13, 752 × 491 px). Together they make a strong before-and-after pair.
3. **Workmen laying pipes with a bulldozer on the tephra bulwark, 4 May 1973.**
   - Item: 1976 ed. p. 14; 1983 ed. (image 18, only 348 × 303 px).
   - Largest file: 1976 crop 1497 × 1101 px: /tmp/claude-0/s/504754327388/scratchpad/issue005/r1/usgs1976_p14_workmen_pipes.jpg .
   - Creator: not credited.
   - What I saw: a bulldozer high on a steep slope of black cinders; five or six men in hooded parkas and caps, one in the foreground with his back to the camera; pipe sections and valve heads on the ground; a long pipe across the slope. Faces mostly hidden.
   - Licence: as no. 1 (PD presumed).
4. **House crushed by lava, 23 July 1973** (looking north at a house engulfed by the March flow).
   - Item: 1976 ed. p. 6 (sepia duotone). Largest file: 1976 crop 705 × 1160 px including a blank brown band; usable picture about 705 × 900 px: /tmp/claude-0/s/504754327388/scratchpad/issue005/r1/usgs1976_p6_house_engulfed.jpg .
   - Creator: not credited.
   - What I saw: a white wooden house, roof pushed in and tilted, a window frame facing the camera, jammed among lava blocks, with a smooth hill behind.
   - Licence: as no. 1. Too small for more than one column.
   - The 1983 edition (image 3, 1001 × 819 px) has a different, posterized picture of a house half swallowed by lava beside a wrecked house and a shed.
5. **Panorama east-south-east over the town and harbour, 5 May 1973.**
   - Item: 1976 ed. p. 12 (top); 1983 ed. image 16 (570 × 378 px). Largest file: 1976 crop 1610 × 925 px: /tmp/claude-0/s/504754327388/scratchpad/issue005/r1/usgs1976_p12_panorama.jpg .
   - What I saw: town roofs and streets, the harbour with the Heimaklettur cliffs at left, steaming lava flows behind, a dark tephra-covered foreground. Labels "Lava flows" and "Tephra", with pointer lines, are printed into the picture and would need retouching.
   - Creator not credited; licence as no. 1.
6. **NOAA-2 satellite thermal-infrared image, 33 hours after the start.**
   - 1983 PDF image 8, 374 × 440 px. Credited "National Environmental Satellite Service, NOAA". Public domain (US federal).
   - What I saw: a dark island speck with a bright plume streaming east.
   - Small; better redrawn as a map.
7. **NASA aerial thermograph, 20 August 1973.** 1983 PDF image 22, 742 × 1148 px, "courtesy of NASA". Public domain. What I saw: the lava field as bright joints and cracks on dark ground. Good for an inside page.
8. **US Air Force vertical aerial photograph, 4 August 1960** (the island before). 1983 PDF image 20, 756 × 1084 px. Credited U.S. Air Force: public domain. Pair it with the 8 September 1973 vertical (image 21, Iceland Geodetic Survey: NOT allowed).
9. **Portrait of Þorbjörn Sigurgeirsson, July 1983, by Richard S. Williams, Jr., USGS** (OFR 97-724, fig. 1).
   - My crop from a 400-dpi page render: 1185 × 2097 px (includes white margin): /tmp/claude-0/s/504754327388/scratchpad/issue005/r1/usgs_williams_1983_sigurgeirsson_portrait.jpg .
   - What I saw: an older man with glasses and wavy grey hair, in a jacket, under the sign "RAUNVÍSINDASTOFNUN HÁSKÓLANS". The reproduction is poor (blotchy compressed background). One column at most.
   - Public domain (USGS employee).
- Excluded, though printed in the booklet: the 1983 cover (tephra-covered street, Eldfell erupting; uncredited, and I cannot rule out an Icelandic photographer); "before" view (Sólarfilma / Guðmundur Sigfússon); early-March oblique aerial (Sólarfilma); 8 Sep 1973 vertical (Iceland Geodetic Survey); district-heating diagram (Björnsson 1980, "by permission"). All photos in OFR 97-724 by Sigurgeir Jónasson, Matthías Matthíasson or Valdimar K. Jónsson are also excluded.
- Commons candidates, NOT seen (licence page not read): "Steam rising from water-cooled lava flows, Heimaey.jpg" (a search snippet says Commons credits it to Richard S. Williams, Jr., USGS, as public domain); "Lava flow advances down a Heimaey street.jpg"; "Heimaey street cleared of lava.jpg" (probably the two Williams photos at higher resolution); "Houses buried by ash from Edlfell.jpg" (a mirror says USGS work); "Heimaey before 1973.jpg"; a Robin Holcomb (USGS) view of town and harbour dated 30 June 1973 (file name unknown; via search); "Vestmannaeyjar Vulkanasche 1.jpg" (a search snippet mentions a 1974 buried-houses photo by Christian Bickel, CC BY-SA 2.0 DE, possibly this file); "Eldfell, Helgafell and the fissure.jpg" (2006); "Cross at base of the Eldfell.JPG"; "Eldfell, Heimaey, Islas Vestman, Suðurland, Islandia, 2014-08-17, DD 067.jpg"; "Vestmannaeyjar044.JPG" (Heimaklettur from the top of Eldfell); "Aerial view of Heimaey, 2009-02-01.jpg"; "Puerto de Vestmannaeyjar, Heimaey, Islas Vestman, Suðurland, Islandia, 2014-08-17, DD 017-019 PAN.JPG"; "Heimeya en.svg" (coastline change map); "Eldfell eruption en.svg"; "Basalt Volcanic Bomb from Eldfell volcano on Heimaey in Iceland - Smithsonian Rock Sample NMNH-EO 045268.jpg" (photo of a 3D object: needs its own licence). Categories: "Eldfell", "Heimaey eruption 1973".
- iNaturalist (seen; weak for this story): photo 662087420, andreas_n, CC0, 18 May 2026, lichen Stereocaulon vesuvianum on a dark lava block near Eldfell, 1152 × 2048 px, https://www.inaturalist.org/observations/362741003 , largest file https://inaturalist-open-data.s3.amazonaws.com/photos/662087420/original.jpg (I fetched only medium). I cannot confirm the rock is 1973 lava.
- archive.org leads, not seen: "VolcanoEruption1973inHeimaeyIceland" (super-8 film, no licence stated: do not use); Riksantikvarieämbetet "Vestmannaeyjar, Iceland" 2 July 1930 (arkivkopia.se-raa-16001000121512, licence unknown).

### A19. Drawable alternatives, Story A
- Map of Heimaey 1973 with the fissure, Eldfell, Helgafell, Kirkjubær, the lava edge at 28 Jan / 30 Apr / late March, the old and new coastline, the harbour mouth, the Sandey pipeline at Skansinn and the pump lines. Source maps: USGS 1983 (modified from Jónsson & Matthíasson 1974) and OFR 97-724 figs 2–3 (redraw; do not copy the Icelandic base maps).
- Diagram: seawater pumped from the harbour piers, sprayed on the lava edge, steam rising, chilled crust forming a wall.
- Timeline strip: 23 Jan 02:00 to 3 July 1973.
- Satellite-style plume map from the NOAA-2 description (37 miles downwind to the east).

### A20. Teaser check (Issue 004 promise)
- "In the early hours of 23 January 1973 the ground split open on Heimaey ... at the edge of its only town": correct (USGS; about 1 km from the centre, on the east edge).
- "Within six hours nearly all of its 5,300 people had been taken to the mainland": this is the USGS wording, so it is defensible if attributed. The detail is looser: most boats landed 07:00–08:00, some at about 14:00, about 100 people stayed, and a 2026 paper says 15 hours. Recommend "by morning" or "within hours".
- "helped by the fishing fleet, which was in port": correct (USGS). The reason was a storm the day before.
- "For five months men sprayed seawater onto the advancing lava": correct (6/7 Feb to 10 July 1973).
- "the tongue of it that had nearly closed the harbour mouth ended up, the US Geological Survey reported, as a breakwater sheltering the harbour from storms": correct for the 1983 edition. The 1976 edition said "temporarily at least" and warned of erosion and shoaling.

---

## STORY B: Tyrkjaránið, the raid of 1627 (Grindavík, the East Fjords, Heimaey)

### B1. What happened, in the annal of Klaus Eyjólfsson (printed 1852)
[primary: annal printed with Ólafur's account, 1852; OCR read, figures checked twice]
- 20 June 1627: a "Turkish" warship came to Grindavík. Its officers are named "Amóral Reiss" and two captains, "Areiff Reiss" and "Bírham Reiss". They seized a Danish merchant ship with its crew and another with 3 Danes, took 15 Icelanders, and robbed the trading booths. They failed to take three merchant ships at Seyluhöfn (Bessastaðir) and left on 30 June.
- 5 July: two ships from Algiers (leader "Mórað Flemming") came into Berufjörður. They took the merchant ship, 18 Danes and 90 Icelanders and killed 8. 13 July: in Fáskrúðsfjörður they took 2 and killed 1.
- 14 July: a third ship joined, and the three sailed for Vestmannaeyjar. On the way they seized an English fishing boat and 9 men.
- 16 July: 300 men landed on Heimaey. "Tyrkjar hertóku hjer alls 242 menn, drápu 34, sem menn vissu, þar á meðal prestinn sjera Jón Þorsteinsson" ("Here the Turks took 242 people in all and killed 34 that were known of, among them the priest séra Jón Þorsteinsson") [our translation]. On the voyage 3 Icelanders died and 3 were born.
- 1628: Ólafur Egilsson reached Denmark on 28 March and Iceland on 6 July, having been released on 20 September 1627. Also in 1628, Haldór Jónsson and his sister Guðrún came home, bought by a Dutchman.
- 1632: money was collected from the common people of Iceland; with a large sum from King Christian IV, 34 were bought free. They left Algiers on 13 June 1636 and reached Denmark on 19 August. Six died on the way and one stayed in Glückstadt.
- 1637: 27 reached Iceland, among them Ásta Þorsteinsdóttir (Ólafur's wife) and Einar Loftsson. Of the 117 still there, most were said to have left the faith, especially the young, for example séra Jón's daughter and Ólafur's son, who had gone to Tunis. Most of the rest were dead or scattered.

### B2. Who the raiders were
- Two groups: ships from Algiers (an Ottoman regency) and ships from Salé (a corsair town on the Atlantic coast of Morocco). The Salé group that hit Grindavík was led by the Dutch renegade Jan Janszoon, known as Murat Reis. [Wikipedia: Turkish Abductions, citing Þorsteinn Helgason]. The annal's "Amóral Reiss" is presumably Murat Reis (our inference).
- Ólafur on the crews (B6 quotation): "not all Turks", but also Christian renegades from Norway, England, Germany and Denmark; the renegades treated captives worst and did most of the killing on Heimaey.
- The guide: on the captured English boat was a man called Þorsteinn who advised landing the whole force on the south of the island [Ólafur]. A footnote in the 1852 edition records the story ("sögn", hearsay) that the man who killed séra Jón was this Þorsteinn, a former servant of the priest. Treat as legend.
- "Turks": in 17th-century Iceland "Tyrkir" meant Muslims or subjects of the Ottoman world in general [Wikipedia]. The 1852 print's motto and its closing couplet pair "the Pope and the Turk" as enemies of the true word. They echo Luther's hymn "Erhalt uns, Herr, bei deinem Wort" (our identification), which shows the label is religious polemic of its time.

### B3. Heimaey, 16–19 July 1627 (Ólafur's account, 1852 print)
- Before: when news came of the raid at Grindavík, the islanders, especially the authorities, built a fort by the Danish trading houses. When word came that the raiders had left, "the old heedlessness began again". [primary]
- Monday 16 July, morning: three ships seen sailing from the south-east, "one of them enormous". All people were called to the Danish houses to defend them. In the evening the foreigners thought the ships were the Danish patrol ships, so everyone went home. [primary]
- Landing: three boats with perhaps 200–300 men put in at Brimurð because they could not get up at Kópavík; "the place has been called Ræningjatangi [Robbers' Point] ever since". The merchant Lars Bagge fired one gun at them, then fled (the annal says the Danes escaped to the mainland). [primary]. Whether Ræningjatangi is still the name on maps: likely, not checked.
- Ólafur, the island's other priest, was seized at Ofanleiti with his pregnant wife, two children and two maids, and struck in the thigh. [primary]
- Landakirkja (the church) and the Danish houses burned. Old people "in whom they saw no profit" were probably burned with the houses; bones were found in the ashes. [primary; handle with care]
- The ships sailed on Thursday 19 July. On board, no harm was done to the captives, and the corsairs "were even fond of the little children" ("ljetu enda dátt að úngbörnum"). On 30 July Ólafur's wife gave birth at sea; two corsairs gave old shirts; the boy was named after séra Jón. [primary]

### B4. Séra Jón Þorsteinsson, "the martyr"
- He fled with his household into the boulder fields east of his farm, Kirkjubær, to a cave at the water's edge, preached and read the litany, and was cut down there. Full passage and translation in B13.
- Link to 1973 (strong): Kirkjubær is the same farm beside which the Eldfell fissure opened in 1973, and whose cattle were slaughtered on the first night (A3, A4). The farm was buried. [USGS/memoir for 1973; Ólafur for 1627]
- The epithet "píslarvottur" (martyr) is commonly attached to his name in Iceland. Not verified this session: none of the Wikipedia texts I read use it.

### B5. Algiers: the market and the ransom
- Arrival: through the Strait of Gibraltar on 11 August and into Algiers on 17 (or 19) August. [primary]
- Market: a countless crowd came to look at the captives; families were separated, "the children from their parents", and led from house to house up to the square and offered for sale "like any other livestock". The East Fjords captives were sold first, until 28 August; then the islanders. The ruler took every eighth person. [primary]
- His son: the ruler took Ólafur's nine-year-old son first. See B13 for the boy's answer.
- Ransom: Ólafur was told to write to the King of Denmark for money; the price for each of his family was 1,200 rixdollars. [primary]
- Sickness: a Frenchman told him the Icelanders were lying sick all over the town and 30 were already in the graveyard, because they could not stand the heat. One of Ólafur's maids was sold for 700 dalir and later bought for 1,000 by a rich man from Jerusalem. [primary; hearsay inside the text]
- Ólafur was released on 20 September 1627 and sent off without his wife and children. He went via Sardinia and Malta to Livorno, and on from there to Denmark. [primary; the Livorno-to-Denmark chapters not read closely]

### B6. Numbers, with sources (they differ; give ranges)

| Item | Annal of Klaus Eyjólfsson (1852 print) | Ólafur's own text | Þorsteinn Helgason via Wikipedia | Other |
|---|---|---|---|---|
| Grindavík taken | 15 Icelanders + Danes | n/a | 12–15 Icelanders + Danish/Dutch sailors; 2 died | n/a |
| East Fjords taken | 90 + 18 Danes (Berufjörður); 2 (Fáskrúðsfjörður) | "reckoned" 110 taken in the east, 9 found dead | 110 Icelanders | n/a |
| Heimaey taken | 242 | "reckoned" 242 | 234 | "almost half the people" of Heimaey (Wikipedia, citing a tour company: weak) |
| Killed on Heimaey | 34 "that were known" | 34 known to be buried | 34 | n/a |
| Total taken | (sum about 350) | n/a | "close to 400" | 1741 Danish title: "over 300" |
| Total killed | n/a | n/a | about 51 | n/a |
| Came home | 1628: 3; 1637: 27 | n/a | about 50 in all, 9–18 years later; 8 more in 1645 | n/a |

- Converts: close to 100 converted to Islam; eight years later about 70 Icelanders were still Christian. [Wikipedia, citing Helgason]
- Recommendation: "nearly 400 people" taken and "about 50" ever came back, sourced to modern historians; "242 from Heimaey" sourced to the 17th-century annal.

### B7. Guðríður Símonardóttir ("Tyrkja-Gudda")
- 1598 – 18 December 1682. One of the 242 taken from the Westman Islands. She was the wife of the fisherman Eyjólfur Sölmundarson at Stakkagerði on Heimaey; he escaped the raiders and stayed on the island. In 1631 she sent him a letter from captivity. [Wikipedia-only]
- Freed in 1636 with the group bought free by Christian IV. In Denmark the returning captives were re-taught Christianity by a young theology student, Hallgrímur Pétursson. She became pregnant by him. Back in Iceland she learned that her husband had died; their son Eyjólfur was born in 1637 and they married (1638, per my earlier reading of the article; re-check). Hallgrímur later wrote the Passion Hymns (Passíusálmar); Hallgrímskirkja in Reykjavík is named after him. [Wikipedia-only]
- The nickname "Tyrkja-Gudda" and stories that she kept heathen idols and was hard and unpleasant come from later folklore. Sigurður Nordal defended her. Dagný Kristjánsdóttir (Ritið 13:3, 2013) reads the legend as a fantasy projected onto her. Jakob Jónsson's play "Tyrkja-Gudda" (1952), Steinunn Jóhannesdóttir's novel "Reisubók Guðríðar Símonardóttur" (2001) and Sally Magnusson's novel "The Sealwoman's Gift" (2018) retold her life. [Wikipedia-only]
- Wikipedia says she was sold "as a slave and concubine". I found no primary source for "concubine". Do not print it without one.

### B8. The text: Ólafur Egilsson's "Reisubók" (travel book)
- Ólafur Egilsson, 1564–1639, priest at Ofanleiti on Heimaey. [archive.org metadata; Wikipedia]
- Editions found:
  - Danish translation "En kort Beretning Om De Tyrkiske Søe-Røveres onde Medfart og Omgang, da de kom til Island i Aaret 1627, og der borttoge over 300 Mennesker, ihielsloge mange, og paa tyrannisk Maade ilde medhandlede dem" (1741). archive.org id EnkortBeretningO000602151v0OlafReyk, from Landsbókasafn (baekur.is/bok/000602151). Public domain. Only the metadata was read.
  - Icelandic: "Lítil saga umm herhlaup Tyrkjans á Íslandi árið 1627", Reykjavík, Prentsmiðja Íslands, 1852. The editors sign with what look like pseudonyms, "Hallvarður Hængsson" and "Hrærekur Hrólfsson" (who they were: open question). archive.org id Litilsagaummherh000301335v0OlafReyk (from baekur.is/bok/000301335). Public domain. Read in full (OCR).
  - Modern English: "The Travels of Reverend Ólafur Egilsson", translated by Karl Smári Hreinsson and Adam Nichols (2008; revised 2016). In copyright: do not quote; paraphrase our own translation instead.
  - No English translation before 1931 was found.
- The original manuscript is lost. Copies survive in later manuscripts (handrit.is not read; open question).
- Related PD source: Emanuel d'Aranda, "Relation de la captivité et liberté du Sieur Emanuel d'Aranda, jadis esclave à Alger" (Paris, 1665), chapter "La piété impie d'un esclave Islandois", about an Icelandic captive in Algiers. The French is public domain. The English translation on archive.org (Brian A. Smith, 2020) is CC BY-ND 4.0, NOT allowed. Translate from the French ourselves if wanted (text not fetched).

### B9. How modern Icelandic historians tell it; fairness
- Þorsteinn Helgason (historian, University of Iceland) is the main modern authority. He wrote the Vísindavefurinn answers (ids 5738, 5743, 5770) that Wikipedia cites, and an English article, "The 1627 Turkish Raid on Iceland" (alandalusylahistoria.com, 16 Feb 2024, cited by Wikipedia; not read). He treats the raid as part of Mediterranean corsairing and captive-ransoming and studies how its memory was shaped. [Wikipedia, via its citations; my summary of his approach is inferred from the cited titles and should be checked]
- Fairness points for the page:
  - Say "corsairs from Algiers and Salé" or "Barbary corsairs", not "Arab pirates" (Wikipedia: Heimaey and Vestmannaeyjar both use loose words such as "Arab pirate ships" and "Ottoman Empire-controlled Barbary Coast").
  - The crews included European converts. The best-known commander was Dutch. Ólafur himself says the renegades were the worst.
  - Ólafur also records kindness: shirts given at his wife's childbirth, the corsairs' fondness for small children, food in Algiers ("warm bread from the oven and good rice porridge with fat").
  - His own anti-caricature passage (B13) answers the "monster" image: "they have hands and feet like human beings".
  - Captive-taking and slavery ran both ways in the 17th-century Mediterranean (Christian states also enslaved Muslims). This is general historical context, not sourced in this session; check before printing.

### B10. Myth check, Story B
- "Turks from Turkey": no. The raiders came from Algiers and Salé; some were Europeans.
- "Almost half the people of Heimaey were taken": 242 of perhaps about 500 islanders. The population figure is not verified this session; do not print "half" without a source.
- "Guðríður kept heathen idols": later folklore. "Guðríður was a concubine": in Wikipedia, no primary source found.
- "Hundreds came home": no. About 50 came back over 18 years.
- "The pirates were led by Murat Reis": only the Grindavík (Salé) raid. The Heimaey ships came from Algiers.

### B11. Quotations, Story B (the 1852 Icelandic text is public domain; translations are ours)
Original spelling of the 1852 print, OCR-corrected by me (check against the page scan before printing).

1. The landing place.
   > "Bátar ræníngjanna lögðu að Brimurð, þá þeir ekki komust upp í Kópavík; heitir þar síðan Ræningjatángi, er þeir á land geingu"
   [our translation] "The robbers' boats put in at Brimurð, since they could not get ashore at Kópavík; the place where they landed has been called Ræningjatangi [Robbers' Point] ever since."

2. Séra Jón Þorsteinsson.
   > "Hinn presturinn, Jón Þorsteinsson, er heima átti á eyjunni, flúði með heimilisfólki sínu í urðir austur frá bæ hans Kirkjubæ, í einn helli við flæðarmál; hjer byrjaði hann að lesa og prjedika fyrir fólkinu, og hugga það með gvuðs orði; seinast las hann litaníuna; þá komu þessir blóðhundar þángað, og er þeir sáu sjera Jón, mælti einn þeirra til hans: skyldir þú ekki vera heima í kirkju þinni? Hann sagði: jeg var þar í morgun. Þá er mælt, að morðínginn hafi sagt: þú skalt ekki vera þar á morgun. Síðan reiddi hann til höggs, og hjó prestinn þvert yfir höfuðið; breiddi prestur þá út báðar hendur, og fól sig gvuði á vald við annað höggið með þessum orðum: jeg fel mig á vald herra míns Jesú Krists. Þá skreið kona hans að fótum morðíngjans, í því skyni að milda hann, enn þess var einginn kostur, að fá vægð. Eptir þriðja höggið sagði presturinn: það er nóg; herra Jesú, meðtak þú minn anda."
   [our translation] "The other priest, Jón Þorsteinsson, who lived on the island, fled with his household into the boulder fields east of his farm, Kirkjubær, to a cave at the water's edge. There he began to read and preach to the people and comfort them with God's word; last of all he read the litany. Then these bloodhounds came, and when they saw séra Jón one of them said to him: 'Shouldn't you be at home in your church?' He said: 'I was there this morning.' Then the murderer is said to have answered: 'You shall not be there tomorrow.' He raised his weapon and struck the priest across the head. The priest spread out both his hands and at the second blow gave himself into God's keeping with these words: 'I commit myself into the hands of my Lord Jesus Christ.' His wife crept to the murderer's feet to soften him, but there was no mercy to be had. After the third blow the priest said: 'It is enough. Lord Jesus, receive my spirit.'"
   (The dialogue is reported speech: "Þá er mælt" = "it is said".)

3. The nine-year-old son at the Algiers market.
   > "tók konúngur þá úr hópnum 8da hvurn mann, og úr dreingjaflokknum tók hann fyrst son minn, níu vetra gamlan, og man jeg það, á meðan jeg lifi, svo og, hvurju hann svaraði mjer, þá er hann var tekinn frá mjer, og jeg áminti hann, að halda trú sinni; þá svaraði hann með þúngum ekka: faðir minn, þeir hljóta nú að fara með kroppinn, eins og þeir vilja, enn sálina skal jeg geyma mínum góða gvuði."
   [our translation] "Then the king took every eighth person from the group, and from the boys he took first my son, nine winters old. I shall remember it as long as I live, and what he answered me when he was taken from me and I urged him to keep his faith. He answered with heavy sobs: 'Father, they must do with my body as they will, but my soul I will keep for my good God.'"
   (Per the annal, this son later "went to Tunis" and did not come home.)

4. What the raiders looked like (the fairness passage).
   > "Ef þú nú, lesari góður, vilt vita, hvurnig fólk þetta leit út að ásýnd og búnaði, þá er það satt að seigja misjafnt, sem annað fólk, sumir stórir, sumir litlir, sumir ljósleitir, sumir svartir; þeir eru ekki allir Tyrkjar, heldur sumir kristnir trúníðíngar úr ýmsum löndum, norskir, enskir, þjóðverskir og danskir, hvur á sinnar þjóðar klæðnaði. … og eru ekki svo illileigir, sem sumir ætla; hafa hendur og fætur, sem menskir menn, eingar klær í stað nagla; eingir hnífar standa út úr olbogum þeirra, hnjám eða bríngu, einginn eldur brennur úr augum þeirra, og ekki spúa þeir heldur eitri og brennisteini, eins og einhvur lýsti þeim fyrir tíu árum. Hitt fólkið, renigatarnir, sem trú hafa kastað, eru eins búnir, og þeir piltar eru það, sem verst fara með kristna menn, og voru þeir það, sem helst drápu hjer fólkið og misþyrmdu því."
   [our translation] "If you, good reader, want to know what these people looked like in face and dress, to tell the truth they are as varied as other people: some big, some small, some fair, some dark. They are not all Turks; some are Christian apostates from various lands, Norwegian, English, German and Danish, each in the dress of his own nation. … And they are not as hideous as some think. They have hands and feet like human beings, no claws instead of nails; no knives stick out of their elbows, knees or chests; no fire burns from their eyes, nor do they spew poison and brimstone, as someone described them ten years ago. The others, the renegades who have thrown away their faith, dress the same, and those lads are the ones who treat Christians worst; it was they above all who killed and abused the people here."

5. The market.
   > "var hjer hvur frá öðrum skilinn, börnin frá foreldrunum … og þar til sölu boðnir, eins og annar fjenaður"
   [our translation] "here each was parted from the other, the children from their parents … and offered there for sale like any other livestock."

6. Kindness on board.
   > "var því ekkert mein gert, eptir að það kom á skipið, og þeir ljetu enda dátt að úngbörnum"
   [our translation] "no harm was done to them once they were on the ship, and they were even fond of the little children."

- Atrocity passages (a woman and her two-year-old thrown into a fire; old people burned in the houses; the hacking of Bjarni Valdason) are in the same text. Printing them is an editor's decision. If used, keep them short and attributed.

### B12. Five tests, Story B
1. Two sentences: yes.
2. Physical reaction: yes. The priest's last words in the cave below Kirkjubær; the boy's answer at the slave market.
3. Enough beyond page one: yes. Algiers, the ransom, Guðríður and Hallgrímur Pétursson, how memory and labels changed.
4. Real document to print: yes, Ólafur's book: 1852 Reykjavík print and 1741 Danish edition, both PD. Their title pages are printable as faithful 2D reproductions, but I have not seen them (archive.org /download/ and Commons are off-limits to me).
5. Evergreen: yes.
- Weak point: no picture seen. The fairness framing needs care.

Two-sentence retelling: In July 1627 corsair ships from Algiers landed about 300 men on Heimaey, killed 34 people, among them the priest Jón Þorsteinsson in a cave below his farm Kirkjubær, and carried 242 islanders off to be sold in Algiers. One captive, the priest Ólafur Egilsson, was sent home to beg a ransom and wrote down what he saw, including the warning that the raiders "have hands and feet like human beings"; only about 50 of the nearly 400 Icelanders taken that summer ever came home.

### B13. Pictures, Story B (none seen by me)
1. Commons "Oluf Eigilsson Murat Reis 1627-1628.jpg": title page of Ólafur's book (edition unknown). Not seen; licence page not read. Basis if it is a faithful scan of a 17th- or 18th-century printed page: PD (faithful reproduction of 2D PD work).
2. Commons "En kort Beretning om De Tyrkiske Søe-Røveres.png": title page of the 1741 Danish edition. Not seen; licence page not read; same basis.
3. archive.org scan of the 1852 Reykjavík print: item https://archive.org/details/Litilsagaummherh000301335v0OlafReyk ; PDF (recorded, not fetched per rules) https://archive.org/download/Litilsagaummherh000301335v0OlafReyk/Litilsagaummherh000301335v0OlafReyk_orig.pdf . From the OCR, the title page reads "Lítil saga umm herhlaup Tyrkjans á Íslandi árið 1627 … Reykjavík. Prentað í prentsmiðju Íslands, 1852", with a two-line motto against "the Pope's evil wiles and the Turk's fury". PD. Not seen.
4. archive.org scan of the 1741 Danish edition: https://archive.org/details/EnkortBeretningO000602151v0OlafReyk ; PDF https://archive.org/download/EnkortBeretningO000602151v0OlafReyk/EnkortBeretningO000602151v0OlafReyk_orig.pdf (not fetched). PD. Not seen.
5. Commons "Marche_aux_esclaves_d_alger_gravure.jpg": an engraving of the slave market in Algiers, dated 1684 by Wikipedia's caption. Not seen; licence page not read. 57 years after the raid: caption it as "Algiers' slave market as a French engraver showed it in 1684", not as the Icelanders.
6. Commons "Mola Pirata.jpg": content unknown (used in the Turkish Abductions article). Not seen.
- Drawable alternatives (recommended, since nothing has been seen): (a) a route map: Salé to Grindavík (20 June); Algiers to Berufjörður (5 July), Fáskrúðsfjörður (13 July), Heimaey (16–19 July); back to Algiers (17 Aug); Ólafur's road home via Livorno and Denmark. (b) A Heimaey 1627 map: Ræningjatangi, Kirkjubær, Landakirkja, Ofanleiti, the Danish houses (Skansinn). (c) A two-page facsimile layout of the 1852 text set by us in old type (our own typesetting, PD text).

---

## STORY C (side box): the pufflings of Heimaey, and the colony

### C1. The puffling rescue
- In late August and September, young puffins ("pysja", plural "pysjur") leaving their burrows at night are drawn by the town lights and land in streets and gardens. Children and families pick them up, keep them overnight in cardboard boxes and release them at the shore or from cliffs the next day. [press via search: NPR 2022, CBS, National Geographic, Science News]
- Weighing and counting: pufflings were weighed at Sæheimar (the Westman Islands aquarium and natural-history museum). 2012 record: 1,830 weighed; 2015: 1,747 by the afternoon of 30 September; 2016: over 2,000. [press via search: Iceland Monitor 2015 and 2017]. Heaviest about 462 g (2021). [press via search]
- Later counts: 7,627 rescued in 2019 [press via search: HuffPost]; more than 3,000 in 2024 [press via search: National Geographic]; "more than 4,200" in 2024 [press via search, outlet unclear]. The 2024 figures conflict; use "thousands each year" or a single dated, sourced figure.
- Who organises: the Sea Life Trust Beluga Whale Sanctuary on Heimaey runs a puffling hotline and "SOS squad" (its poster: belugasanctuary.sealifetrust.org, via search), and the "Puffling Patrol" website logs weights for science [via search]. Since when the custom exists, and who ran it before the sanctuary (Sæheimar?), is NOT established: open question (heimaslod.is not read; "pysjueftirlit" search found nothing).
- Wikipedia (Vestmannaeyjar): "The townspeople have a tradition of guiding stray puffins to safe locations" (citing Smithsonian magazine, March 2023; off-limits host).

### C2. The colony
- Vestmannaeyjar holds one of the world's largest Atlantic puffin colonies; the puffin is the islands' emblem. [Wikipedia-only]
- Estimates (dated; they differ): BirdLife Important Bird Area (2010): 649,300–1,020,900 pairs [institutional via search]; about 830,000 pairs (Erpur Snær Hansen, South Iceland Nature Research Centre, via a NINA report) [scholarly via search]; about 1.1 million burrows (2021) [scholarly via search: biologia.is abstract]. "Largest puffin colony in the world" is a common claim (Guinness listing via search), and a Newfoundland study disputes it. Safe wording: "one of the largest, with several hundred thousand pairs (2010s estimates)".
- Population trend: not researched this session. Give no trend without a dated source.

### C3. Five tests, Story C
1. Two sentences: yes. 2. Physical reaction: yes, a child holding a puffling in a cardboard box. 3. Enough beyond page one: no; side box only. 4. Real document: no. 5. Evergreen: only with "each August–September" and a dated count.

Two-sentence retelling: Every late summer, young puffins leaving their burrows on Heimaey are dazzled by the town lights and crash-land in the streets. Children gather them in cardboard boxes, have them weighed and counted, and throw them back out to sea the next morning: several thousand birds in recent years.

### C4. Pictures, Story C (all seen by me)
1. **Puffling in gloved hands at the harbour sign.** iNaturalist photo 571126962, Charlotte Kirchner, CC BY 4.0 (licence code cc-by on the photo), 23 Sep 2025, Vestmannaeyjabær. Observation https://www.inaturalist.org/observations/316124441 . Largest file https://inaturalist-open-data.s3.amazonaws.com/photos/571126962/original.jpg , 2048 × 1152 px (I fetched large.jpg, 1024 × 576). What I saw: a dark young puffin held in purple nitrile-gloved hands in front of a dark panel lettered "welcome to VESTMANN[AE]YJAR" with a blue "i" logo; a white sports watch and a cardboard box edge. No faces. Best picture for the box. Credit "Charlotte Kirchner / iNaturalist, CC BY".
2. **Three adult puffins on grass.** Photo 723024759, Alex Brown, CC BY, 25 Aug 2026, Vestmannaeyjabær; obs https://www.inaturalist.org/observations/394391202 ; https://inaturalist-open-data.s3.amazonaws.com/photos/723024759/original.jpg , 2048 × 1365 px. Seen at medium size: three puffins on a grassy cliff top, dark sea behind.
3. **Single adult puffin in long grass.** Photo 545577445, john-science, CC0, 31 Jul 2025, Vestmannaeyjabær; obs https://www.inaturalist.org/observations/302725731 ; https://inaturalist-open-data.s3.amazonaws.com/photos/545577445/original.jpg , 1843 × 1844 px.
4. Photo 723020841, Alex Brown, CC BY, 25 Aug 2026 (obs https://www.inaturalist.org/observations/394389053), 2048 × 1365 px: a puffin from behind, in grass. Weaker.
5. Photo 654229340, ben142, CC0, 1 Jul 2024 (obs https://www.inaturalist.org/observations/358617853), 2048 × 1536 px: a small puffin on a grassy slope, distant. Weaker.
- Commons, not seen: "Puffin with capelin.jpg" (Vestmannaeyjar article); licence page not read.

---

## Blocked

| Host / URL | How | What it would give | Importance (1 = high) |
|---|---|---|---|
| www.usgs.gov, e.g. https://www.usgs.gov/media/images/heimaey-lava-flow-1973-eruption | refused by the network proxy (HTTP 403, connect_rejected) | USGS media page with a Heimaey 1973 photo, credit and full-resolution download | 1 |
| commons.wikimedia.org, upload.wikimedia.org | not requested (rule) | full-resolution USGS 1973 photos (A18 list), title pages of Ólafur's book, the 1684 Algiers engraving | 1 |
| USGS Photographic Library (libraryphoto.cr.usgs.gov) | not requested (no exact item URL found) | Williams/Moore Heimaey originals at high resolution with credits | 1 |
| https://timarit.is/page/7879973?lang=en | WebFetch failed (getaddrinfo ENOTFOUND); curl not tried, per the rules | 1973 Icelandic newspapers: Morgunblaðið, Tíminn, Vísir (facts; photos in copyright) | 2 |
| https://heimaslod.is/index.php/Heimaeyjargosi%C3%B0 | WebFetch failed (getaddrinfo ENOTFOUND) | Westman Islands encyclopedia: house counts, who stayed, the puffling custom's history, Ræningjatangi | 2 |
| archive.org /download/ links for the 1852 and 1741 scans (URLs in B13) | not requested (rule) | page images of the title pages, to see before choosing | 2 |
| cronfa.swansea.ac.uk/Record/cronfa71352 ; link.springer.com (DOI 10.1186/s13617-026-00165-8) | not requested (search only) | 2026 Journal of Applied Volcanology papers on the evacuation night ("Gosnótt"); probably CC BY | 2 |
| jvolcanica.org (Volcanica 2024, "Magmatic Memories: Eldfell, 1973") | not requested | oral-history paper, probably CC BY | 3 |
| baekur.is, handrit.is | not requested | manuscripts and other editions of Ólafur's account | 3 |
| visindavefur.is (answers 5738, 5743, 5770) | not requested | Þorsteinn Helgason's figures in his own words | 2 |
| www.smithsonianmag.com, www.loc.gov | not requested (rule) | 2023 puffling article; US newspapers of 1973 | 3 |
| eldheimar.is (eruption museum), puffling patrol site | not requested | museum facts, puffling counts by year | 3 |

## Open questions
1. The total number of houses in Vestmannaeyjar in January 1973, and an exact count of houses destroyed (USGS: about 300 + 60–70; Wikipedia: about 400; "417" unsourced).
2. Who took the uncredited photographs in "Man Against Volcano" (spraying, workmen, house in lava, panorama, cover)? Williams was in Iceland 3–15 Feb 1973; when were he and Moore on Heimaey in May and July 1973? An answer would settle the licence basis.
3. How many people were on Heimaey at different stages (about 100 the first night; pumping crews of 75 in April; clean-up crews of 100–200)?
4. Whether the harbour shoaling USGS feared in 1976 happened, and how the lava "breakwater" is described today.
5. When the lava-heating system closed (projected life of about ten years from 1979; Pálsson says it ran ten years from 1978).
6. Who organises the puffling rescue today, since when, and dated counts for 2020–2026.
7. Identity of the pseudonymous 1852 editors ("Hallvarður Hængsson", "Hrærekur Hrólfsson"); which edition the Commons title page shows.
8. The Heimaey population in 1627 (to test "almost half").
9. Whether Ræningjatangi, Kirkjubær's cave and Ofanleiti are marked on present-day maps (useful for the drawn map).
10. The fact that Eldfell's fissure opened beside Kirkjubær, the farm of the priest killed in 1627, is strong and sourced at both ends. Is there an Icelandic source that makes the link explicitly (e.g. Eldheimar)?
