# Issue 006 · pages 8–9 · the wall map: where every position comes from

Checked 29 December 2026 by the editor; every GeoNames record below was looked up again by its coordinates in the IT and SM extracts. Drawing: `drawings/wall_map.py` (624 × 420 mm, cut at the fold, 13.1° E).
Licences: GeoNames CC BY 4.0 (the readmes in the IT, SM and VA extracts, read); Natural Earth public domain;
land polygons © OpenStreetMap contributors (ODbL). Credit lines on the pages: "PLACES: GEONAMES (CC BY 4.0)",
"LAND © OPENSTREETMAP CONTRIBUTORS (ODBL)", "BORDERS, RIVERS, LAKES: NATURAL EARTH".

## Numbered places (GeoNames IT/SM/VA extracts, download.geonames.org, read with python3 -I)
| No. | Place | Position used | Source record |
|---|---|---|---|
| 1 | Pompeii | 40.75, 14.48333 | GeoNames "Pompeii", feature code ANS (ancient site) |
| 2 | Naples | 40.841971, 14.243066 | Natural Earth populated places |
| 3 | Misenum | 40.78333, 14.08333 | GeoNames 3173355 "Capo Miseno" (CAPE) |
| 4 | Stabiae | 40.70356, 14.49923 | GeoNames "Scavi di Stabia" (MUS) |
| 5 | San Marino | 43.93667, 12.44639 | GeoNames, the city of San Marino (SM extract) |
| 6 | Rome | 41.897902, 12.481313 | Natural Earth |
| 7 | Venice | 45.438659, 12.334999 | Natural Earth |
| 8 | Reggio Emilia | 44.69825, 10.63125 | GeoNames |
| 9 | Campione d'Italia | 45.96808, 8.97103 | GeoNames |
| 10 | Florence | 43.780001, 11.25 | Natural Earth |
| 11 | Dubrovnik | 42.660948, 18.091392 | Natural Earth (first typed from memory, then replaced by this record) |
| 12 | Catania | 37.499971, 15.079999 | Natural Earth |
| 13 | Nicolosi | 37.62148, 15.02785 | GeoNames |
| 14 | Padua | 45.40797, 11.88586 | GeoNames |
| 15 | Siena | 43.317032, 11.349994 | Natural Earth |
| 16 | Pisa | 43.72047, 10.400026 | Natural Earth |
| 17 | Herculaneum | 40.80569, 14.34799 | GeoNames "Herculaneum" (ANS) |
| 18 | Pozzuoli | 40.82615, 14.12054 | GeoNames "Serapide" (ANS): the market of the page-9 story |
| 19 | Tisenjoch | 46.7763, 10.84295 | Not in GeoNames: drawn midway between Punta di Finale (46.7799, 10.8315) and the Niederjoch (46.77273, 10.85441; GeoNames 3176094, PASS), both GeoNames; the museum's notes put the find "below the Finail peak". At 1:3,250,000 the error is under 1 mm. |
| 20 | Bolzano | 46.500429, 11.360019 | Natural Earth |
| 21 | Solferino; Castiglione delle Stiviere | 45.37236, 10.56648; 45.3902, 10.48619 | GeoNames |

Inset (the Bay of Naples, three times larger): the same records; Capri 40.55073, 14.24263 (GeoNames). Capri and Panarea
were missing from the Italy land layer (the border split had dropped them) and were added back from the same 250 m
land polygons (drawings/geoprep/italy_islands.py: polygons within 0.2° of Natural Earth's Italy and not near a
neighbour).

Every Natural Earth town above, and the unnumbered towns (Milan, Turin, Genoa, Bologna, Trieste, Ancona, Pescara, Bari,
Taranto, Palermo, Cagliari, Messina, Reggio Calabria; Marseille, Nice, Ajaccio, Tunis, Valletta, Ljubljana, Zagreb,
Sarajevo, Podgorica, Tirana, Innsbruck), was compared by script with `ne_10m_populated_places`: all agree to within
0.001°, Bolzano to 0.01° before it was corrected to the record. Lampedusa 35.50142, 12.60964 is GeoNames.

## Volcanoes
Classification: Dipartimento della Protezione Civile, "Volcanoes of Italy" (rischi.protezionecivile.gov.it, read in
round V2): active, Etna and Stromboli; dormant, the Colli Albani, the Phlegraean Fields, Ischia, Vesuvius, Salina, Lipari,
Vulcano, Ferdinandea and Pantelleria; extinct (not drawn), those last active more than 10,000 years ago.
Positions (GeoNames): Etna 37.75029, 14.99466; Stromboli 38.79119, 15.214; Colli Albani 41.72957, 12.70273; Phlegraean
Fields (La Solfatara) 40.82758, 14.1394; Ischia (Monte Epomeo) 40.73039, 13.89561; Vesuvius 40.82261, 14.4292; Salina
38.56667, 14.83333; Lipari (GeoNames 2524378 "Isola Lipari") 38.48333, 14.93333 (first typed from memory, then replaced by this record);
Vulcano 38.39332, 14.97453; Ferdinandea (the "Graham Island" shoal) 37.14266, 12.88126; Pantelleria 36.78333, 12.0.

## Lines and areas
- Land: the 250 m OSM-derived land polygons, clipped to −2–28.5° E, 32.5–49.5° N, pieces under 0.5 km² dropped.
- Italy's outline and land borders: the same land, split along Natural Earth's admin-0 borders.
- Regions: Natural Earth admin-1, drawn inside Italy only. Lakes: Natural Earth 1:10m lakes. Rivers: Natural Earth
  rivers and lake centrelines, the Po, the Tevere (Tiber) and the Adige only (Natural Earth has no Arno).
- Seas, mountains and region names are placed by eye; no heights are printed.

## Not printed
- Mountain heights; the length of the Po; any figure not read at source.
