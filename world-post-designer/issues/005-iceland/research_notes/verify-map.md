# Issue 005 Iceland: checks for the wall map (pages 8–9)

Read 23 December 2026. Every position and number below was read in a primary or institutional source this round,
unless marked otherwise.

## Sources

- **G49**: Central Intelligence Agency, *National Intelligence Survey: Preliminary Gazetteer for Iceland*, November
  1949. It lists the official standard names approved by the US Board on Geographic Names, with latitude and longitude
  to the minute. A US federal work, so public domain. Archive.org item
  `cia-readingroom-document-cia-rdp01-00707r000100010011-5`. The OCR text loses the number columns, so the scanned
  pages were rendered from the PDF and read by eye.
  - A minute of latitude is about 1.9 km and a minute of longitude about 0.8 km. On the map that is about 2 mm and
    1 mm.
  - Names coined after 1949 (Eldfell, Surtsey) are not in it, nor are a few small places: Laki, Krafla, Laugarvatn,
    Laugarbrekka, Hjörleifshöfði, Þorlákshöfn and Barðaströnd's Vatnsfjörður.
- **IMO-st**: Icelandic Met Office station pages, `https://en.vedur.is/weather/stations/?s=<code>`, read 22 and 23
  Dec 2026.
- **IMO-v**: Icelandic Met Office, `https://en.vedur.is/media/textaskrar/volcanoes.txt`, read 23 Dec 2026. A GeoJSON
  of **33 volcanoes**, each with a position and a description that names its volcanic zone.
- **IiF**: Statistics Iceland, *Iceland in Figures 2018*, p. 30, "Geography and environment", source line "National
  Land Survey of Iceland". Fetched from `https://www.hagstofa.is/media/51192/iceland_in_figures_2018.pdf`.
- **NHESS**: Jónasson et al., "A harmonised instrumental earthquake catalogue for Iceland and the northern
  Mid-Atlantic Ridge", *Natural Hazards and Earth System Sciences* 21 (2021), 2197–2214, CC BY 4.0, read live:
  "The spreading rate is 19 mm/yr".
- **P4**: page 4's own registration of Thordarson et al. (1996), Fig. 1 (see drawings/laki_map.py). Its lava outline
  was laid over the NASA MODIS image of 22 Aug 2014 (scripts/laki_check.py). The crater row sits between the south end
  of Langisjór and the ice edge, and the outline follows the moss-green Eldhraun, so we use the same row here.

## Positions (decimal degrees, west negative)

| Place | Lat | Lon | Source | Note |
|---|---|---|---|---|
| Heimaey (the island) | 63.433 | −20.283 | G49 ISL 63 26 N 20 17 W | IMO-st vestb 63.4359, −20.2758 agrees |
| Vestmannaeyjar volcanic system | 63.417 | −20.350 | IMO-v | |
| Surtsey | 63.299 | −20.600 | IMO-st surte | |
| Grindavík | 63.844 | −22.417 | IMO-st grvik; G49 POPL 63 50 N | |
| Keflavík | 64.017 | −22.567 | G49 POPL 64 01 N 22 34 W | |
| Reykjanes (the cape) | 63.800 | −22.700 | G49 CAPE 63 48 N 22 42 W | Nýey of 1783 rose "off Reykjanes": the position is not known, so the mark is drawn in the sea off the cape, not at a point |
| Eldey | 63.733 | −22.933 | G49 ROCK 63 44 N 22 56 W | IMO-v 63.733, −23.000 |
| Reykjavík | 64.150 | −21.950 | G49 POPL 64 09 N 21 57 W | IMO-st hljom 64.1411, −21.9436 |
| Bessastaðir | 64.100 | −22.000 | G49 POPL 64 06 N 22 00 W | |
| Þingvellir | 64.250 | −21.117 | G49 POPL 64 15 N 21 07 W | IMO-st tingv 64.2807, −21.0875 |
| Skálholt | 64.117 | −20.533 | G49 POPL 64 07 N 20 32 W | IMO-st skalh 64.1323, −20.5308 |
| Geysir | 64.317 | −20.300 | G49 POPL 64 19 N 20 18 W | Haukadalur POPL 64 20 N 20 17 W |
| Hekla | 63.992 | −19.667 | IMO-v | G49 VOLC 64 00 N 19 40 W |
| Kirkjubæjarklaustur | 63.783 | −18.067 | G49 POPL 63 47 N 18 04 W | page 4 used 63.789, −18.052 (1 km away) |
| Laki crater row | 63.929, −18.447 to 64.114, −18.088 | | P4 | not in G49 |
| Ingólfshöfði | 63.800 | −16.650 | G49 CAPE 63 48 N 16 39 W | |
| Hvannadalshnúkur | 64.017 | −16.683 | G49 MT 64 01 N 16 41 W | |
| Papey | 64.600 | −14.183 | G49 ISL 64 36 N 14 11 W | IMO-st papey 64.5911, −14.1747 |
| Reyðarfjörður (the fjord) | 65.017 | −14.000 | G49 FJRD 65 01 N 14 00 W | |
| Askja | 65.050 | −16.783 | IMO-v | G49 CRTR 65 03 N 16 48 W |
| Krafla | 65.717 | −16.783 | IMO-v | not in G49; IMO-st krafl 65.6945, −16.7748 |
| Mývatn | 65.600 | −17.000 | G49 LAKE 65 36 N 17 00 W | |
| Grímsey | 66.550 | −18.000 | G49 ISL 66 33 N 18 00 W | IMO-st grimy 66.5438, −18.0167 |
| Akureyri | 65.667 | −18.100 | G49 POPL 65 40 N 18 06 W | |
| Húsavík | 66.042 | −17.328 | IMO-st husvk | |
| Ísafjörður | 66.083 | −23.150 | G49 POPL 66 05 N 23 09 W | |
| Höfn | 64.269 | −15.214 | IMO-st hofnh | |
| Egilsstaðir (airfield) | 65.283 | −14.403 | IMO-st egflu | |
| Flatey (Breiðafjörður) | 65.372 | −22.929 | IMO-st flatb; G49 ISL 65 22 N | |
| Reykholt | 64.667 | −21.300 | G49 POPL 64 40 N 21 18 W | |
| Snæfellsjökull | 64.817 | −23.767 | G49 GLCR 64 49 N 23 46 W | IMO-v 64.800, −23.783 |
| Hellnar (for Laugarbrekka) | 64.750 | −23.650 | G49 POPL 64 45 N 23 39 W | Laugarbrekka is not in G49; it is the farm beside Hellnar |
| Glaumbær | 65.617 | −19.517 | G49 POPL 65 37 N 19 31 W | |
| Mýrdalsjökull | 63.667 | −19.100 | G49 ICEF 63 40 N 19 06 W | |
| Drangajökull | 66.150 | −22.250 | G49 ICEF 66 09 N 22 15 W | under cloud on the 2014 image and snow-covered on the June 2010 one, so no outline: marked by name only |
| Brjánslækur (beside Vatnsfjörður, Barðaströnd) | 65.517 | −23.200 | G49 POPL 65 31 N 23 12 W | for Flóki on page 10 |
| Djúpivogur | 64.650 | −14.283 | G49 POPL 64 39 N 14 17 W | the 1627 raid in the East Fjords |
| Þorlákshöfn | 63.86 | −21.38 | **approx.**, not in G49 or IMO-st | placed on the 250 m coast at that longitude |
| Hjörleifshöfði | 63.42 | −18.76 | **approx.**, not in G49 | only if page 10 names it |

## Numbers for the "Iceland in numbers" box

- **Area** "103,000 km2" (IiF).
- **Glaciers** 11,922 km² (IiF, an older survey). The IMO newsletter of 2023 gives 10,220 km² (via search, not printed).
  Either way about a tenth of the land, so print **"about a tenth of the land lies under ice"**. The IiF figure for
  Vatnajökull, 8,300 km², is an old survey and the glacier has shrunk since, so it is not printed.
- **Highest mountain** "Hvannadalshnjúkur, 2,110 metres" (IiF; the 2005 GPS survey).
- **Longest river** "Þjórsá, 230 km" (IiF).
- **Nearest country** "Greenland, 287 km" (IiF).
- **Coastline** "6,087 km" (IiF). Coastline length depends on the measuring scale, so if printed, say "by the Land
  Survey's measure".
- **People** 394,324 on 1 January 2026; Reykjavík 139,804 on 1 January 2026; the capital area 253,680 of 397,710 in
  September 2026 (Statistics Iceland releases, read 22 Dec: see verify-regulars.md §2).
- **Volcanoes**: 33 on the Met Office's list (IMO-v).
- **Hekla**: "has erupted 23 times in historical time, with its last eruption occurring in 2000" (IMO, read 22 Dec).
- **Plates**: "The spreading rate is 19 mm/yr" (NHESS 2021). Print **"a little under 2 cm a year"**.
- **The Arctic Circle**: 66°33′51″ N in mid-2027, moving north about 14.5 m a year (calculated, verify-regulars.md §2).

## Volcanic zones, as the Met Office's descriptions give them (IMO-v)

- **Reykjanes Volcanic Zone**: Reykjanes–Svartsengi, Krýsuvík, Fagradalsfjall, Brennisteinsfjöll. Eldey is on the
  Reykjanes Ridge offshore.
- **Western Volcanic Zone**: Hengill (where it meets the Reykjanes zone), Hrómundartindur, Grímsnes (east margin),
  Prestahnúkur, Langjökull.
- **Eastern Volcanic Zone**: Vestmannaeyjar, Eyjafjallajökull, Katla, Tindfjallajökull, Hekla, Torfajökull,
  Grímsvötn, Þórðarhyrna, Bárðarbunga (the rift-zone part).
- **Northern Volcanic Zone**: Kverkfjöll, Askja, Fremrinámar, Heiðarsporðar, Krafla, Þeistareykir.
- **Off the rift**: the Snæfellsnes zone (Snæfellsjökull, Ljósufjöll, Helgrindur); central Iceland (Hofsjökull,
  Tungnafellsjökull); the eastern flank (Öræfajökull, Esjufjöll, Snæfell).

The map's red band follows these zones through the volcanoes listed and is labelled "roughly". It is not a survey of
the fissure swarms.

## Requests this round

All requests are logged in the scratchpad (r11/requests.log). Two hosts refused or challenged:
pmc.ncbi.nlm.nih.gov gave a reCAPTCHA, and www.nature.com redirected to a login host. Neither was retried.

## Calculated for the map (our sums, printed as "about")

- **Locator crossings**, shortest distance coast to coast, from the 250 m coast (OSM) to Natural Earth 1:10m, haversine on the vertices:
  - Greenland 284 km by our sum; printed as the National Land Survey's **287 km** (Iceland in Figures 2018, p. 30). The 3 km difference is Natural Earth's coarser Greenland coast, a check on the method.
  - Faroe Islands 426 km (from Papey's coast to Fugloy) → "about 430 km".
  - Shetland 784 km (Gerpir area to Unst) → "about 780 km". Rockall excluded.
  - Norway 968 km (mainland only; Jan Mayen excluded) → "about 970 km".
- **"About 22 metres apart since the first settlers came, in the 870s"**: 19 mm a year (NHESS 2021) × about 1,152 years (875 to 2027) = 21.9 m. "At that rate" is printed, since the rate is today's.
- **Scale**: the map is drawn at 1 mm to 1 km and printed at full size (the image block's contain scale is 1.000), so the 1:1,000,000 statement holds on the page.
- **Drangajökull**: under cloud on the MODIS image of 22 August 2014, and merged with snow and cloud on the clear Westfjords image of June 2010 (also NASA's archive image e002019, the same scene). Marked by name at the gazetteer's point, "ice cap, not drawn".
- **Places 18–26** on the map and in the page-8 list follow plan.md for pages 10–16. RECHECK them, and the later page numbers of places 1, 4 and 8, once those pages are written.
