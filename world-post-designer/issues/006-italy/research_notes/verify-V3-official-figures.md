# Issue 006 Italy: checking round, agent V3. Official figures: the 1946 referendum, Florence 1966, Venice's high water, the Pisa stabilisation paper, ISTAT numbers

Checker V3. Tags: [read at source] = the document itself was opened and read in full (text layer or page images); [page image seen] = read off a rendered page image; [not settled: why]. Older tags kept where useful: [primary], [institutional], [scholarly]; "OCR" = machine-read text of a scan, not checked against the page image. Translations marked "[our translation]". Downloads (untrusted data) are in /tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V3/ (request log: _requests.log there). Scripts: /tmp/claude-0/s/504754327388/scratchpad/issue006/scripts/V3_*.py and V3_get.sh. No newspaper copy is drafted here.

**Requests: 24 curl requests** (18 × HTTP 200; 4 × HTTP 403 from the sites' own bot walls, 2 on elezionistorico.interno.gov.it [Akamai] and 2 on www.comune.venezia.it [Incapsula]; 1 proxy refusal on a redirect to dait.interno.gov.it; 0 × 429), **1 web search**, 0 WebFetch.

---

## Q1. THE 2 JUNE 1946 REFERENDUM

**Question as asked:** from the Interior Ministry's historical election archive (elezionistorico.interno.gov.it): the national table (electors, voters, turnout, votes for the republic and the monarchy, blank and spoilt ballots); then the results by constituency or region (Republic % in each) for a north–south map, every row in a table; and the date the figures carry.

**The Ministry's archive: [not settled: blocked].** Every results page of the archive (index.php?…) answered "Access Denied" (Akamai edge, HTTP 403) to our honest user-agent: https://elezionistorico.interno.gov.it/index.php?tpel=F&dtel=02/06/1946&tpa=I&tpe=A&lev0=0&levsut0=0&es0=S&ms=S and https://elezionistorico.interno.gov.it/index.php?tpel=F . The archive's open-data page (https://elezionistorico.interno.gov.it/eligendo/opendata.php) did load and lists the file "referendum/referendum-19460602.zip" (path /daithome/documenti/opendata/referendum/referendum-19460602.zip), but that link redirects to https://dait.interno.gov.it/documenti/opendata/referendum/referendum-19460602.zip, which the network proxy refused (host not allowed). Not retried. So electors, voters, turnout and blank ballots **as the Ministry gives them** remain unchecked.

**What I read instead (a better primary source): the Court of Cassation's own verbali, printed in the *Gazzetta Ufficiale della Repubblica Italiana*, n. 134, Rome, Thursday 20 June 1946 (edizione straordinaria), pp. 1450–1452** [primary; read at source as OCR text only]. archive.org item https://archive.org/details/19460620_134_90 ; text read at https://archive.org/stream/19460620_134_90/19460620_134_90_djvu.txt . The page images and PDF sit on storage server ia600608/ia800608, which is not on the allowlist, so **no page image was seen**: all figures below come from the OCR and were checked by arithmetic (see "How the digits were checked"). Copyright: official acts of the State are excluded from protection (Italian copyright law, art. 5); the 1946 Gazzetta may be quoted and reproduced.

### 1a. The national result (dates and figures as the Court gave them)
| Stage | Republic | Monarchy | Source and date |
|---|---|---|---|
| Interim proclamation, **10 June 1946, 6 p.m.**, Palazzo del Parlamento, Sala della Lupa (sections still missing) | **12,672,767** | **10,688,905** | GU n. 134, verbale of 10 June. Digits OCR'd as "19.672.767" and "10.688.805", but the sums are also printed in words, "dodicimilioniseicentosettantaduemilasettecentosessantasetto" and "diecimilioni seicentottantottomilanovecentocinque", which give 12,672,767 and 10,688,905; FRUS doc. 603 (ledger §1.1) gives the same pair. |
| Corrections from the Court's rulings on protests | −4 and +18 | −30 and +25 | verbale of the final sitting, §I |
| Votes of the sections missing on 10 June (Allegato n. 13) | +45,142 | +30,384 | §II (the allegato's own rows add up exactly to these totals) |
| **Final, "giudizio definitivo"** | **12,717,923** | **10,719,284** | §III. Check: 12,672,767 − 4 + 18 + 45,142 = 12,717,923; 10,688,905 − 30 + 25 + 30,384 = 10,719,284. Both exact. |
| **Voti nulli** (null votes) | **1,498,136** | | §IV. OCR digits "1.198.136", but the words read "unmilione quattrocentonovan[to]ttemila centotrentasei" = 1,498,136. |

- Shares of valid votes (our arithmetic): republic **54.26%**, monarchy **45.74%**; valid votes 23,437,207; valid + null = 24,935,343.
- **The final sitting's date:** the OCR reads "L'anno millenovecentoquarantasei il giorno **19** giugno alle ore 18 nel Palazzo del Parlamento". Every secondary account (ledger §1.1, Quirinale snippet) says **18 June 1946, 6 p.m.** An 8 misread as 9 is a common OCR error, and the decrees printed in the same issue that cite the proclamation are dated 19 June. **[not settled: page image needed]**. Until it is seen, print "18 June" only with the Quirinale as the source.
- **Electors, voters, turnout, blank ballots: not in the Gazzetta.** The 10 June verbale says the Court would afterwards "indicherà il numero complessivo degli elettori votanti e quello dei voti nulli" (will give the total number of voters and of null votes), but the final verbale gives only the null votes. No blank-ballot figure appears; in 1946 blank papers were probably counted among the null votes (not confirmed). The ledger's electors 28,005,449, voters 24,946,878 and turnout 89.08% remain **via search only**. Note that 24,946,878 is 11,535 more than the Court's valid + null (24,935,343), so the two series are not the same count.
- **The Court's key ruling, verbatim** (§III): "Premesso che la CORTE ha ritenuto che per « maggioranza degli elettori votanti » di cui parla l'art. 2 del Decreto Legislativo Luogotenenziale 16 marzo 1946, n. 98, deve intendersi maggioranza degli elettori che hanno espresso voti validi" [OCR, lightly corrected: "18 marzo" in the OCR, "16 marzo" elsewhere in the same issue]. [our translation]: "Whereas the Court has held that the 'majority of the voters' of which art. 2 of the decree of 16 March 1946, no. 98, speaks is to be understood as the majority of the voters who cast valid votes". This was the monarchists' complaint: counting null votes would have changed the test. Then: "Dà atto che i voti validi complessivi a favore della REPUBBLICA sono 12.717.923 … e quelli a favore della MONARCHIA sono 10.719.284 … e che pertanto la maggioranza degli elettori votanti si è pronunziata in favore della REPUBBLICA" ("records that the total valid votes for the Republic are 12,717,923 … and those for the Monarchy 10,719,284 … and that therefore the majority of the voters has declared itself for the Republic").
- The judges: First President Giuseppe Pagano; Procurator General Massimo Pilotti; Chief Clerk Emilio Cesareo (signatures "E. CESAREO / G. PAGANO").

**Corrects republic-montessori-solferino-florence.md (§1.1):** the Court of Cassation's final proclamation, as printed in the Gazzetta Ufficiale of 20 June 1946, is **12,717,923 republic v. 10,719,284 monarchy**: the pair the ledger set aside. Its preferred pair (12,718,641 v. 10,718,502) does not appear in the Gazzetta; it is probably the Interior Ministry's later archive count, which I could not open. Print the Court's figures as "the official result proclaimed in June 1946". The null votes, 1,498,136, are confirmed (the ledger had them "from memory").

### 1b. The same Gazzetta also prints (bonus, primary, public domain)
- **Decreto legislativo presidenziale 19 giugno 1946, n. 2**: "L'11 giugno 1946 è dichiarato festivo a tutti gli effetti civili" ("11 June 1946 is declared a holiday for all civil purposes"), signed De Gasperi. This confirms in law the government's 2:35 a.m. communiqué quoted from FRUS in the ledger.
- **D.L.P. 19 giugno 1946, n. 1** (the Republic's first decree, signed De Gasperi and Togliatti): court rulings are henceforth headed "REPUBBLICA ITALIANA / IN NOME DEL POPOLO ITALIANO"; the flag (art. 8) is "un drappo rettangolare, distinto verticalmente in tre sezioni eguali, rispettivamente dei colori verde, bianco e rosso … in guisa che il verde sia aderente all'inferitura" ("a rectangular cloth divided vertically into three equal parts, green, white and red … with the green next to the hoist"); and the Gazzetta itself is renamed "Gazzetta Ufficiale della Repubblica italiana". (This is the first issue to carry the new name; its masthead reads "GAZZETTA UFFICIALE DELLA REPUBBLICA ITALIANA … Roma – Giovedì, 20 giugno 1946".)

### 1c. Results by constituency (collegio), for the map
The only per-area table in the Gazzetta is the Court's interim one of **10 June 1946**, by the 32 constituencies (collegi; no. XII, Trieste/Venezia Giulia/Zara, did not vote), plus the missing sections added in Allegato 13. The table below is the OCR text with the Allegato added; "Rep. %" is our arithmetic. **No final per-constituency figures are printed**: the Court's last ±60 votes of corrections were not allocated by constituency.

| Collegio | Provinces | Republic, 10 June (OCR) | Monarchy, 10 June (OCR) | + missing sections, Rep/Mon (Allegato 13) | Rep. % | Note |
|---|---|---|---|---|---|---|
| I | Torino, Novara, Vercelli | 800,772 | 536,597 | 2,257 / 1,869 | 59.9 | |
| II | Cuneo, Alessandria, Asti | 412,313 | 380,770 | 199 / 237 | 52.0 | |
| III | Genova, Imperia, La Spezia, Savona | 611,849 | 275,764 | 21,752 / 8,055 | 69.1 | |
| IV | Milano, Pavia | 1,153,027 | 541,872 | – | 68.0 | |
| V | Como, Sondrio, Varese | 422,723 | 241,923 | – | 63.6 | |
| VI | Brescia, Bergamo | 299,986 | 314,637 | 1,242 / 800 | 48.8 | doubtful (see below) |
| VII | Mantova, Cremona | 304,275 | 148,853 | – | 67.1 | |
| VIII | Trento, Bolzano | 192,204 | 33,946 | – | 85.0 | |
| IX | Verona, Padova, Vicenza, Rovigo | 647,464 | 504,273 | – | 56.2 | |
| X | Venezia, Treviso | 403,329 | 252,478 | – | 61.5 | |
| XI | Udine, Belluno | **339,183** | 198,388 | – | 63.1 | OCR reads 839,183: an 8 for a 3 (see below) |
| XII | Trieste e Venezia Giulia, Zara | — | — | – | – | did not vote |
| XIII | Bologna, Ferrara, Ravenna, Forlì | 879,201 | 212,373 | 1,225 / 350 | 80.5 | |
| XIV | Parma, Modena, Piacenza, Reggio Emilia | 638,288 | 238,681 | 8,690 / 3,064 | 72.8 | |
| XV | Firenze, Pistoia | 487,193 | 193,566 | – | 71.6 | |
| XVI | Pisa, Livorno, Lucca, Massa Carrara | 406,164 | 194,821 | – | 67.6 | doubtful (see below) |
| XVII | Siena, Arezzo, Grosseto | **338,165** | 119,984 | – | 73.8 | OCR reads 838,165: an 8 for a 3 |
| XVIII | Ancona, Pesaro, Macerata, Ascoli Piceno | 499,087 | 213,396 | – | 70.0 | |
| XIX | Perugia, Terni, Rieti | 335,893 | 108,610 | – | 75.6 | |
| XX | Roma, Viterbo, Latina, Frosinone | 713,875 | 745,845 | – | 48.9 | |
| XXI | L'Aquila, Pescara, Chieti, Teramo | 287,322 | 326,267 | – | 46.8 | |
| XXII | Benevento, Campobasso | 103,969 | 241,361 | – | 30.1 | |
| XXIII | Napoli, Caserta | 241,778 | 902,700 | 66 / 491 | 21.1 | |
| XXIV | Salerno, Avellino | 152,570 | 415,641 | – | 26.9 | |
| XXV | Bari, Foggia | 320,867 | 509,476 | – | 38.6 | |
| XXVI | Lecce, Brindisi, Taranto | 148,872 | 419,299 | – | 26.2 | |
| XXVII | Potenza, Matera | 104,471 | 153,960 | 3,850 / 4,155 | 40.7 | |
| XXVIII | Catanzaro, Cosenza, Reggio Calabria | 333,491 | 502,605 | 5,670 / 10,022 | 39.8 | |
| XXIX | Catania, Messina, Siracusa, Ragusa, Enna | 329,035 | 707,520 | 191 / 1,341 | 31.7 | |
| XXX | Palermo, Trapani, Agrigento, Caltanissetta | 379,951 | 595,488 | – | 39.0 | |
| XXXI | Cagliari, Sassari, Nuoro | 206,929 | 321,305 | – | 39.2 | |
| XXXII | Valle d'Aosta | 28,680 | 16,506 | – | 63.5 | |

**How the digits were checked** (script /tmp/claude-0/s/504754327388/scratchpad/issue006/scripts/V3_ref1946.py):
- Allegato 13's rows add up exactly to its printed totals (45,142 and 30,384), so those digits are sound.
- The OCR'd 10 June republic column adds up to 13,522,926 against the printed 12,672,767. Reading XI and XVII as 339,183 and 338,165 (an 8 read for a 3 in the hundred-thousands place) is near-certain: as printed by the OCR they would give 81% and 87%, far above any neighbour. Even after that fix the column is **149,841 short**, and the monarchy column is **120,000 short** (10,568,905 against 10,688,905). So **two or more further rows carry OCR errors that I cannot locate without the page image** (Brescia–Bergamo and Pisa–Livorno are my guesses, nothing more).
- Cross-check with the ledger's snippets: Trentino 85% matches VIII (85.0); "Campania 76.9% monarchy" fits Napoli–Caserta (78.9%) and Salerno–Avellino (73.1%) together.
- **Verdict: usable for a sketch map of the north–south split, not yet for print with exact percentages.** Before drawing, someone must read GU n. 134, pp. 1450–1451, from the page image (https://ia600608.us.archive.org/13/items/19460620_134_90/19460620_134_90.pdf, not requested: server not on the allowlist) or from the Ministry's Eligendo table.
- The constituencies are not regions: Rieti (Lazio) sits with Umbria; Bolzano with Trento; Latina, Frosinone and Viterbo with Rome. A map can be drawn by constituency (32 areas) as printed.

**Pictures (Q1):** none fetched. The best document to print is the Gazzetta page itself (public domain, art. 5), but its page images sit on a storage server outside the allowlist. Archive.org item: https://archive.org/details/19460620_134_90 (8 page images; the PDF is 459 KB, so it is probably a low-resolution scan; size not read).

---

## Q2. FLORENCE, 4 NOVEMBER 1966 (Civil Protection, national site)

**Question as asked:** from servizio-nazionale.protezionecivile.gov.it (/it/pagina-base/lalluvione-di-firenze/ and a PDF): the official deaths (in Florence; in Tuscany; in Italy, if given), the water height in the city, the books and works of art damaged, verbatim.

**Read:**
- (a) Web page "L'alluvione di Firenze", https://servizio-nazionale.protezionecivile.gov.it/it/pagina-base/lalluvione-di-firenze/ [read at source; no date on the page].
- (b) Its attachment, "Alluvione di Firenze – Estratto magazine Protezione Civile n. 1", https://servizio-nazionale.protezionecivile.gov.it/static/4019da085c64ebd948af0693ce73176e/alluvione-firenze.pdf [read at source; 8 pp., magazine pp. 14–21; the PDF was created on 4 April 2011, so the magazine is probably of 2011; section "2 Storie", feature "Firenze 1966, l'alluvione e gli angeli del fango"].

**Deaths: the department gives two different figures.**
- Web page: "Saranno 35 complessivamente le vittime nella regione." [our translation]: "In all there would be 35 victims in the region."
- Magazine PDF: "Nonostante la grande mobilitazione il bilancio dell'alluvione resta pesante: le vittime ufficiali sono 34, distribuite tra Firenze e i comuni della provincia." [our translation]: "Despite the great mobilisation the toll of the flood remains heavy: the official victims number 34, spread between Florence and the towns of the province."
- No split between the city and the province, and no figure for Italy, in either text.

**Corrects republic-montessori-solferino-florence.md (§5.1):** the Civil Protection department does not give "35 (17 in the city)". Its web page says 35 "in the region", and its own magazine says 34 "official" victims in Florence and its province. The 17 + 18 split is the Ministry of Culture's (via search, unchecked). Safe wording: "about 35 people died (official counts give 34 or 35)".

**Water height and the flood:**
- Web page and PDF alike: "Nel quartiere di Santa Croce, in via dei Neri, una targa ricorda il punto più alto raggiunto dalla piena: 4 metri e 92 centimetri." ("In the Santa Croce district, in Via dei Neri, a plaque records the highest point reached by the flood: 4 metres 92 centimetres.") This confirms the ledger's 4.92 m, now from an institutional source.
- "un'onda alta tre metri percorre le vie della città alla velocità di 60 chilometri orari" ("a wave three metres high runs through the city's streets at 60 kilometres an hour").
- "Il 6 novembre 1966, quando l'Arno si ritira, lascia la città sotto 600mila tonnellate di fango" ("On 6 November 1966, when the Arno withdraws, it leaves the city under 600,000 tonnes of mud").
- The rains: "dopo dieci giorni di pioggia incessante" ("after ten days of unceasing rain"). The Arno first overflowed in the Casentino and the upper Valdarno during the night of 3–4 November.
- PDF: the National Library stands "in Santa Croce, nel punto morfologicamente più basso di Firenze che nel novembre del 1966 fu sommerso da oltre quattro metri di fango" ("in Santa Croce, the lowest point of Florence, which in November 1966 was submerged by more than four metres of mud").
- Firemen: "I soli Vigili del Fuoco, nella notte tra il 4 e il 5 novembre, mettono in salvo migliaia di persone, portando a termine oltre 9mila interventi" ("The fire brigade alone, in the night of 4–5 November, rescued thousands of people, carrying out more than 9,000 call-outs").
- No warning: "Causa l'assenza di una rete di monitoraggio l'esondazione dell'Arno non viene preannunciata con anticipo e i cittadini vengono colti di sorpresa" ("For want of a monitoring network the flood was not announced in advance, and the citizens were taken by surprise").
- "Solo sei giorni dopo l'alluvione il governo è in grado di mettere in campo una rete di soccorso organizzata" ("Only six days after the flood was the government able to field an organised relief network").
- PDF: "Dal 1177 ai giorni nostri, otto grandi alluvioni pari a quella del 1966 colpirono Firenze" ("From 1177 to our own day, eight great floods equal to that of 1966 struck Florence").

**Books and works of art, verbatim (PDF):**
- "Gravi anche le conseguenze per il patrimonio artistico-culturale: distrutti migliaia di volumi della Biblioteca nazionale centrale, irrimediabilmente compromessi i depositi degli Uffizi, danneggiati monumenti, chiese e opere d'arte." ("Grave too were the consequences for the artistic and cultural heritage: thousands of volumes of the National Central Library destroyed, the Uffizi's storerooms irreparably damaged, monuments, churches and works of art damaged.")
- "L'acqua entra a Palazzo Vecchio, nel Duomo, nel Battistero. Il crocifisso di Cimabue, travolto dal fango nella Basilica di Santa Croce, diventa un simbolo della catastrofe" ("The water enters the Palazzo Vecchio, the Cathedral, the Baptistery. Cimabue's crucifix, overwhelmed by mud in the Basilica of Santa Croce, becomes a symbol of the catastrophe").
- Box "I libri e l'alluvione": "Il 4 novembre 1966 l'alluvione travolge la Biblioteca nazionale centrale di Firenze sommergendo quasi un milione di unità bibliografiche sistemate nel seminterrato, al piano terreno e al piano rialzato dell'edificio. Gravemente danneggiati – oltre all'emeroteca – i circa 100mila volumi appartenenti alle raccolte storiche della Biblioteca e, in particolare, i grandi formati Palatini, il fondo Magliabechiano e il fondo delle Miscellanee." ("On 4 November 1966 the flood overwhelms the National Central Library of Florence, submerging almost a million bibliographic items kept in the basement, on the ground floor and on the raised ground floor. Badly damaged, besides the newspaper and periodical collection, were the roughly 100,000 volumes of the library's historic collections, in particular the large-format Palatine volumes, the Magliabechi collection and the Miscellanies.") This confirms the ledger's "about a million items; 100,000 historic books".
- The library's photographic laboratory: "oltre 1.500 scatti" (over 1,500 photographs) of the flood days and the salvage.

**Mud Angels:** "definiti così per la prima volta dal giornalista Giovanni Grazzini", with footnote 2: "Giovanni Grazzini, Si calano nel buio della melma, 'Corriere della Sera', 10 novembre 1966". The quotation ends "Onore ai beats, onore agli angeli del fango" ("Honour to the beats, honour to the angels of the mud"). This confirms the ledger's attribution and date, now from an institutional source. Grazzini's text is in copyright: short quote only.
- Also in the PDF (in copyright, short quotes only): Saragat's message of 9 November 1966; a long extract from Indro Montanelli, *Corriere della Sera*, 12 November 1966, ending "Ad annaffiarli, ha già provveduto l'Arno" (roughly "As for watering them, the Arno has already seen to that", against weeping over Florence); and the testimony of Elvezio Galanti, then 16 (the DPC's head of institutional relations): a shop in Via Folco Portinari, cleaned of mud a month later, with a hand-written sign "Caffè". A lovely detail; paraphrase it.
- Law: "la Legge n. 996 dell'8 dicembre 1970 – 'Norme sul soccorso e l'assistenza alle popolazioni colpite da calamità'" was the first answer; the Civil Protection department dates from 1982; the national service from Law 225 of 1992.

**Pictures (Q2):** none usable. The PDF's photographs are credited "Dipartimento Vigili del Fuoco © Fratelli Alinari" and "Raccolte museali Fratelli Alinari – Collezione Aranguren, Firenze": all rights reserved, not allowed. The web page's photograph ("Il centro storico di Firenze dopo l'alluvione del 4 novembre 1966 / Corpo Nazionale dei Vigili del Fuoco") has no licence stated: not allowed. Recommendation unchanged: draw the Via dei Neri plaque line (4.92 m) with a standing figure for scale.

---

## Q3. VENICE'S HIGH WATER (Comune di Venezia, tide office CPSM)

**Question as asked:** from www.comune.venezia.it: the list of the highest tides since 1872, the counts of tides of 110 cm or more by year or by decade (save any downloadable table and extract the counts with python3 -I), and MOSE's first raising (3 October 2020) if the city says so.

**Access:** the site sits behind an Incapsula bot wall. https://www.comune.venezia.it/maree answered with a challenge page (HTTP 403). One PDF found by web search downloaded normally, and a second PDF was then refused by the same wall (HTTP 403), after which I stopped using the host.

**Read: Comune di Venezia (Centro Previsioni e Segnalazioni Maree) with ISPRA and CNR-ISMAR, *Previsioni delle altezze di marea per il bacino San Marco e delle velocità di corrente per il Canal Porto di Lido – Laguna di Venezia. Valori astronomici 2023*** (the annual "calendario maree", 74 pp.), https://www.comune.venezia.it/sites/comune.venezia.it/files/documenti/centro_maree/bibliografia/calendario_maree_anno_2023.pdf [read at source; text layer]. Saved: /tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V3/ve_calendario_2023.pdf .
- Tabella 4a (pp. 10–16): **every tide ≥ 110 cm at Punta della Salute, 1872–2019, 324 events**, with date, time and height.
- Tabella 4b (p. 17): 2020–2021, Punta della Salute and the offshore platform "Acqua alta".
- Tabella 5 (p. 18): exceptional tides ≥ 140 cm, 1872–2021.
- Figure 3: annual distribution; Figure 6: decennial distribution.

**Method notes from the source (p. 5, "Indicazioni preliminari"):**
- Values for 1872–1922 come from the Genio Civile and the Hydrographic Office, from gauges at several places (Arsenale, Santo Stefano, Punta della Salute). From 1923 all values are from the **Punta della Salute gauge, Giudecca Canal side**.
- All heights are on the ZMPS 1897 datum. "Attualmente il livello medio mare è più alto di circa 33 cm rispetto a tale riferimento" (p. 23: "At present mean sea level is about 33 cm higher than that datum").
- Since MOSE began operating, the statistics also give the offshore platform "Acqua alta", 8 nautical miles out.

### 3a. Counts of tides ≥ 110 cm, extracted
Extracted with python3 -I (script /tmp/claude-0/s/504754327388/scratchpad/issue006/scripts/V3_tides.py). All 324 numbered rows were parsed, with no gaps and no duplicates. **The decade totals match the source's own Figure 6 bar for bar** (I looked at the figure).

Year-by-year CSV for the chart: /tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V3/ve_tides_ge110_per_year_1872-2019.csv (columns year, tides_ge_110cm_punta_salute; 148 rows).

| Decade | Tides ≥ 110 cm |
|---|---|
| 1870s (1872–79) | 4 |
| 1880s | 2 |
| 1890s | 3 |
| 1900s | 2 |
| 1910s | 3 |
| 1920s | 3 |
| 1930s | 8 |
| 1940s | 5 |
| 1950s | 13 |
| 1960s | 30 |
| 1970s | 31 |
| 1980s | 27 |
| 1990s | 44 |
| 2000s | 54 |
| 2010s | **95** |
| 2020–21 | 26 **at the offshore platform only** (16 in 2020, 10 in 2021): not comparable, because MOSE kept the city below 110 cm |

- **1872–1949: 30 tides in 78 years; 1950–2019: 294.** 66 of the 148 years from 1872 to 2019 had none. The most in any year before 1950 was 3 (1896 and 1948).
- Years before 1950 with any: 1875: 2, 1879: 2, 1882: 2, 1896: 3, 1903: 1, 1906: 1, 1910: 1, 1914: 1, 1916: 1, 1920: 1, 1927: 1, 1928: 1, 1933: 2, 1934: 2, 1935: 1, 1936: 1, 1937: 1, 1938: 1, 1946: 1, 1947: 1, 1948: 3.
- Top years: 2019: 28; 2010: 18; 2009: 16; 2014: 15; 2002: 12; 1979: 10.
- 2019: 28 tides of ≥ 110 cm (15 of them in November), 13 of ≥ 120, 8 of ≥ 130, 5 of ≥ 140, 3 of ≥ 150. This confirms the ledger's §4.3.
- By month, 1872–2019: November 108, December 79, October 45, February 36, January 28, March 11, April 8, May 5, September 2, June 2; none in July or August.
- **4 November 1966 appears twice**: 127 cm in the morning and the record 194 cm at 18.00. 1966 had 3 such tides in all.

### 3b. The highest tides since 1872 (Tabella 5, ≥ 140 cm, 1872–2021, cm on ZMPS, Punta della Salute)
1. 4 Nov 1966: **194**
2. 12 Nov 2019: **189**
3. 22 Dec 1979: 166
4. 1 Feb 1986: 158
5. 1 Dec 2008, 29 Oct 2018 and 15 Nov 2019: 156 each
6. 12 Nov 1951 and 17 Nov 2019: 151 each
7. 11 Nov 2012 and 29 Oct 2018 (second peak): 148 each
8. 16 Apr 1936 and 16 Nov 2002: 147 each

Then 145 (15 Oct 1960, 25 Dec 2009, 13 Nov 2019) and 144 (3 Nov 1968, 6 Nov 2000, 23 Dec 2009, 24 Dec 2010, 12 Feb 2013, 23 Dec 2019); 143 (1 Nov 2012), 142 (8 Dec 1992), 140 (17 Feb 1979). That is 25 events in all, 5 of them in 2019. The minimum recorded is −124 cm on 18 Jan 1882 (Tabella 6).

**Corrects pisa-iceman-wolves-venice-facts.md (§4.2):** 17 November 2019 was **151 cm** in the city's table, not 152. Also: the city's series uses the Giudecca-side gauge, so its figure for 12 November 2019 is **189 cm**. Print "189 cm" with "CPSM, Punta della Salute", or "187–189 cm" with both gauges named.

### 3c. MOSE
- Tabella 4b's heading: "Da ottobre 2020 il mancato raggiungimento di quota 110 cm a Venezia è dovuto all'azionamento del sistema Mose" ("From October 2020 the failure to reach 110 cm in Venice is due to the operation of the MOSE system").
- **Row 2, 3 October 2020: Punta della Salute blank (no 110 cm in the city); offshore platform 119 cm at 11.10.** This is the city's own record of the first tide that MOSE kept out. **[not settled: the city does not say in words "first raising on 3 October 2020"]**, but the row and the heading together show it. No gate count or time of raising is given.
- **8 December 2020: Punta della Salute 139 cm** (platform 140): the city flooded that day although MOSE was in service. The table gives no reason. Worth a line in a myth box ("MOSE ended the high water"), with the reason sourced elsewhere first.
- The 2023 edition's presentation calls MOSE "le dighe mobili" still being built ("si stanno costruendo"), so the text is older than the data.

**Pictures (Q3):** Figures 3 and 6 of the calendar (looked at; crops at /tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V3/ve_pages/fig3.png and fig6.png, 1,075 and 910 px wide). They are simple bar charts, licence not stated. **Do not reproduce them: redraw from the CSV above** (6 columns: the yearly bars, 1872–2019, are the strongest chart in the issue). Credit: "Source: Comune di Venezia, Centro Previsioni e Segnalazioni Maree (with ISPRA and CNR-ISMAR), tide calendar 2023, Tabella 4a."

---

## Q4. PISA: Burland, Jamiolkowski & Viggiani, "The stabilisation of the Leaning Tower of Pisa", *Soils and Foundations* 43(5), Oct. 2003, pp. 63–80 (Japanese Geotechnical Society)

**Read in full** [read at source; page image seen]: https://www.jstage.jst.go.jp/article/sandf1995/43/5/43_5_63/_pdf . Saved: /tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V3/pisa_burland2003.pdf (18 pp.). pdftotext returned only a footer: the PDF is a 400-dpi bilevel scan with no text layer and no OCR tool is installed, so **I read all 18 pages from page images rendered at 200 dpi, with 400-dpi zooms where it mattered**. Copyright © Japanese Geotechnical Society: short credited quotations only; the figures may not be reproduced, only redrawn from the numbers.

### Building dates and pauses (p. 64 and Fig. 3)
- "Work on the Tower began in 1173 (Fig. 3). Construction had progressed to about one third of the way up the 4th order by 1178, when the work was interrupted. The reason for stoppage is not known, but had it continued much further, the foundations would have experienced an undrained bearing capacity failure."
- "The work recommenced in 1272, after a pause of nearly 100 years, by which time the strength of the ground had increased due to consolidation under the weight of the structure. By about 1278, construction had reached the 7th cornice when work again stopped. Once again, there can be no doubt that, had work continued, the Tower would have fallen over."
- "In about 1360, work on the bell chamber was commenced and was completed in about 1370, two centuries after the start of the work."
- Fig. 3 timeline: 1173–1178 building; first interruption; 1272–1278 building; second interruption; 1360–1370 bell chamber. Loads shown: 93 MN at the first pause, 135 MN at the second, 142 MN finished.
- The masons' correction can be seen in the bell chamber: "on the north side there are four steps from the seventh cornice up to the floor of the bell chamber, while on the south side there are six steps (Fig. 4)."

### When the lean began (p. 65)
"During the first phase of construction to just above the third cornice (1173 to 1178), the Tower inclined slightly to the north. The northward inclination increased slightly during the rest period of nearly 100 years to about 0.2°. When construction recommenced in about 1272 the Tower began to move towards the south and accelerated shortly before construction reached the seventh cornice in about 1278, when work again ceased, at which stage the inclination was about 0.6° towards the south. During the next 90 years, the inclination increased to about 1.6°. After the completion of the bell chamber in about 1370, the inclination of the Tower increased significantly. In 1817, when Cresy and Taylor made the first recorded measurement with a plumb line, the inclination of the Tower was about 4.9°."
- **A surprise for the myth box: it leaned north first.**
- Cause (p. 64): the soil south of the tower is "more silty and clayey than to the north, and the sand layer is locally thinner. This is believed to be the origin of the southward inclination". The mechanism is "leaning instability … controlled by the stiffness of the soil rather than by its strength" (p. 65).

### The 1838 catino
- "in 1838, a walkway was excavated around the foundation. This is known as the catino, and its purpose was to expose the column plinths and foundation steps for all to see as was originally intended. The operation resulted in an inflow of water on the south side, since here the excavation is below the water table" (p. 64).
- **The paper contradicts itself on the year:** p. 65 says "The excavation of the catino in 1834 appears to have caused an increase of inclination of approximately 0.5°" (zoomed: "1834" is clearly printed). Pp. 64, 69 and 76 say 1838. The finite-element model attributes "a predicted rotation of about 0.75°" to the 1838 catino. Use 1838; it agrees with Torri's pamphlet of 1838 in the ledger.

### The tilt before the works (pp. 63–65, Figs. 1 and 6)
- "In the early 1990's, the foundation was inclined southwards at about 5½° to the horizontal. The average inclination of the axis of the Tower to the vertical is somewhat less, due to a slight curvature resulting from corrections that were made by masons during the construction … The seventh cornice was overhanging the first one by about 4.1 m." (p. 63)
- Fig. 6: "In year 1990: Rigid tilt = 5° 30′; Rate of rigid tilt = 4″ to 6″/year". Text, p. 68: "The rate of inclination of the Tower in 1990 was about six arc seconds per year."
- The FE model: "The final imposed inclination of the model tower is 5.44°, slightly less than the 1993 value of 5.5°. It was found that any further increase in the final inclination of the tower model resulted in instability: a clear indication that the Tower is very close to falling over." (p. 70)
- Fig. 1: "Situation in year 1990: V ≅ 142 MN, M ≅ 327 MNm, e ≅ 2.3 m" (weight, overturning moment, eccentricity).

### The closure in 1990: [not settled: not in the paper]
The paper says only "In 1990 the Italian Government appointed an International Committee for the safeguard and stabilisation of the Tower". It does not give the closing day. The 6 or 7 January 1990 question stays open (ledger §1.4).

### The lead weights (pp. 70–71 and 76, Figs. 19–20 and 39)
- "a design was developed consisting of a prestressed concrete ring cast around the base of the Tower for supporting a number of lead ingots. A total of 6.9 MN of ingots were installed at an average distance from the axis of the foundation of around 6.3 m. This intervention was successfully implemented between May 1993 and February 1994."
  - 6.9 MN is about **700 tonnes** (our conversion; Fig. 20's load axis runs to about 700 t).
  - Placed in four lifts after the ring was built (Fig. 19).
- Effect: "On 29th February 1994 [sic: 1994 had no 29 February], one month after completion of loading, the northward change of inclination was 33″; by the end of July it had increased to 48″." Average settlement about 2.5 mm by 21 February 1994.
- By September 1999 there were **"97 lead ingots (weighing about 10 t each)"** on the north side (p. 76), that is about 970 t. **The paper does not say when the extra ingots were added**; it mentions only "some accidents in September 1995".
- All the ingots and their concrete beam were removed during the final underexcavation; Fig. 39 gives the dates: **14/09/2000 to 16/01/2001**.
- **Corrects pisa-iceman-wolves-venice-facts.md (§1.4):** the lead went on between May 1993 and February 1994 and weighed about 690–700 t (6.9 MN), not 600 t. By 1999 it had grown to 97 ingots of about 10 t (about 970 t), which matches the "about 900 tonnes" from memory.

### The safety cables (p. 75, Fig. 31)
Two steel stays attached at the third order, anchored about 105–106 m away behind the Opera Primaziale building. "It was installed and connected to the Tower in December 1998." Each stay could take 1,500 kN but normally carried about 72 kN. "In June 2001 the steel cable stays were also dismantled, without once having been operated as a safeguard." (p. 76)

### The soil extraction (pp. 75–76, Figs. 29–39)
- **Preliminary: 12 holes, 8 February to 6 June 1999** (Fig. 32: "Start of underexcavation 8/02/99 … End of underexcavation 6/06/99"; text: "between February and June, 1999").
  - Rotation north: 90″ by early June, 130″ by mid-September (when 3 ingots were removed), 135″ by March 2000.
  - **"The total volume of soil removed during the preliminary underexcavation was 7 m³, 86% of which was north of the Tower and 14% was from below the foundation."**
  - The result: "to bring the Tower 'back to future' by over 30 years to 1968".
- **Final: 41 holes, "between February 2000 and February 2001"** (Fig. 39: "B: FULL UNDEREXCAVATION, 21/02/00 TO 19/01/01").
  - **"During this final stage, 38 m³ of soil were removed, 31% of which was extracted north of the Tower and 69% from below the foundation. The maximum penetration below the foundation was 2 m."**
  - **Total: 45 m³** (our sum).
  - The tools (Figs. 26 and 36): a hollow-stem auger inside a casing; casing outer diameter 219 mm; extraction casing 168 mm; guide tubes 273 mm. The planned rate was 24.4″ a week (Fig. 38).
  - **Corrects the ledger's (via search) "drill 200 mm in diameter"**: the casings were 219 mm and 168 mm outside diameter.
- Drainage: three wells north of the tower with radial drains, "implemented in April and May, 2002". This "induced a further northward rotation".

### How much, and back to which year (pp. 76, 79–80, Figs. 37–40)
- "The target of decreasing the tilt of the Tower by half a degree was successfully achieved (Fig. 38)."
- Concluding remarks: "The final underexcavation has attained the target of reducing the tilt of the Tower by half a degree."
- In arc-seconds [page image seen, read from chart]:
  - Fig. 38 levels off at about **−1,810″ to −1,830″** from mid-2001 to April 2002.
  - Fig. 39 ends at about 1,810″ north since June 1993, the lead's effect included.
  - Half a degree is 1,800″.
- **Which year:** "the overall effect of the underexcavation has been to bring the Tower 'back to future' to the time just before the excavation of the catino in 1838. Thus, a well-conceived and executed excavation programme has compensated for the effects of the old excavation of the catino!" (p. 76).
  - Fig. 38 also draws a line at −2,000″ labelled "Cresy & Taylor, 1817 (−2000″)": the 1817 lean was about 2,000″ less, and the works stopped some 170–190″ short of it.
  - So: "back to its lean of just before 1838" (the committee's words). Not 1810, and not quite 1817.
- **At the top in cm: [not settled: the paper gives no centimetre figure].**
  - Our arithmetic only: a rigid rotation of 0.5° moves a point 56 m up by about 49 cm (tan 0.5° × 56 m).
  - So the press figures of 38–44 cm are either measured at a lower point or a different quantity.
  - Print "half a degree", credited to the committee's engineers, and leave out a cm figure unless a source that states it is read.
- After 2001 (p. 79): the drainage of 2002 added a little more northward rotation. "It is believed that geotechnical stabilisation has been finally attained; monitoring the behaviour of the Monument for the forthcoming few years will confirm it."
- Nice short quotes, credited: "it may be said that movements are in the DNA of the Tower!" (p. 70); the tower was "about to reach leaning instability" (abstract).

### Figures for a drawn cross-section (pp. 63–65, 69–71, Figs. 1, 2, 14, 15)
- **Height:** "nearly 60 m high" (text). Fig. 1 marks "≅ 60 m" from the foundation base to the top. The ledger's 55.86/56.67 m (from memory) is not in this paper.
- **Foundation:** "19.6 m in diameter", a ring. Fig. 1 gives 7.54 m + 4.50 m (central opening) + 7.54 m.
- **Weight:** 141.8 MN (Fig. 15: 14,494 t).
- **Centre of gravity:** 22.6 m above the foundation. Eccentricity in 1990: about 2.3 m.
- **Structure:** "a hollow cylinder. The inner and outer surfaces are faced with marble and the annulus between these facings is filled with rubble and mortar, within which extensive voids have been found. A spiral staircase winds up within the annulus." The staircase makes "a large opening on the south side just above the level of the first cornice", the most stressed point.
- **Eight "orders"** (Fig. 1): the 1st order (the base), then the 2nd to 6th, the 7th, and the 8th, which is the bell chamber; cornices 1 to 8.
- **Settlement:** "the average settlement of the monument is approximately 3 m" (from the dished surface of the Pancone clay).
- **Soil layers (Fig. 2; text p. 64):**
  - Horizon A, "about 10 m thick … estuarine deposits, laid down under tidal conditions": "rather variable sandy and clayey silts", with "a 2 m thick medium dense fine sand layer" at its base (the "upper sand").
  - Horizon B, "marine clay which extends to a depth of about 40 m", in four layers:
    - the upper clay, "a soft sensitive clay, locally known as the Pancone";
    - a stiffer intermediate clay;
    - the intermediate sand;
    - the lower clay, normally consolidated.
  - Horizon C, "a dense sand (the lower sand) which extends to considerable depth".
  - Water table in Horizon A "between 1 m and 2 m below the ground surface".
  - Fig. 2's axis runs from +10 to −50 m above sea level. Ground about +3 m; Horizon A down to about −7 m; Horizon B to about −40 m.
  - Fig. 14 layer depths (m above sea level): ground +3.0; A to −7.0; B1–B3 −7.0 to −16.0; B4–B5 to −22.5; B6 to −24.5 [page image seen].
  - Fig. 36: the final extraction holes went in at about 20° to the horizontal and reached −4.50 m below the plinth datum.

**Corrects pisa-iceman-wolves-venice-facts.md (§§1.1, 1.3, 1.5):** the dates c. 1178 / 1272 / c. 1278 / 1360–1370 (from memory there) are confirmed by the committee's paper. It leaned **north** first (about 0.2°), and only went south after 1272. The soil came out in two campaigns: 7 m³ in 1999, then 38 m³ from February 2000 to January 2001. "Back to 1838" is the committee's own phrase. Weight: 141.8 MN = 14,494 t (the ledger had about 14,500 t, from memory).

**Pictures (Q4):** none. The paper's drawings (Fig. 1 section, Fig. 3 construction history, Fig. 35 the 41 holes) are © JGS: redraw them. They are excellent models for the paper's own cross-section and timeline.

---

## Q5. ISTAT

**Question as asked:** Italy's resident population (latest official figure and its date), the land area, and the latest monthly consumer-price inflation (release, month, figure; NIC or HICP).

### Population [read at source]
- Release "Popolazione residente e dinamica demografica – Anno 2025", **published 17 December 2026**: https://www.istat.it/comunicato-stampa/popolazione-residente-e-dinamica-demografica-anno-2025/ . Full text: https://www.istat.it/wp-content/uploads/2026/12/Censimento-e-dinamica-popolazione-al-31.12.2025_21.pdf (saved as istat_pop2025.pdf; replaced on 21 December 2026 to correct Prospetto 12, per the page).
- "Al 31 dicembre 2025 la popolazione abitualmente dimorante in Italia conta **58.907.354** individui. Rispetto alla stessa data del 2024 si osserva un ulteriore lieve decremento di 36.110 unità, pari a -0,6 per mille" ("At 31 December 2025 the population usually resident in Italy numbers 58,907,354. Compared with the same date in 2024 there is a further slight fall of 36,110, or −0.6 per thousand").
- The count is census-based (the permanent census); 31 December 2024: 58,943,464 (Prospetto 1).
- Also in the release:
  - foreign residents 5,491,167 (9.3%);
  - mean age 47.1;
  - 7,896 comuni;
  - Rome 2,749,047 residents;
  - Morterone (Lecco), 31 residents, the least populous comune.
- **Corrects pisa-iceman-wolves-venice-facts.md (§5, numbers box):** print "58,907,354 (31 December 2025, ISTAT census count)", or "about 58.9 million (2025)". The ledger's figure was from memory.

### Land area [read at source]
- Page "Principali statistiche geografiche sui comuni" (published 24 May 2024, updated 2 July 2026): https://www.istat.it/classificazione/principali-statistiche-geografiche-sui-comuni/
- "L'estensione totale del territorio nazionale (ovvero la somma delle superfici degli 7.904 comuni italiani al 31 dicembre 2021) ammonta a **302.109,6 km2**. È questo il valore che emerge ai fini statistici dagli archivi cartografici a disposizione dell'Istat (le Basi Territoriali) aggiornati … in occasione dei censimenti generali del 2021 e calcolato mediante strumenti GIS" ("The total extent of the national territory, the sum of the areas of the 7,904 Italian comuni at 31 December 2021, is 302,109.6 km². This is the value that emerges for statistical purposes from ISTAT's cartographic archives … updated for the 2021 general censuses and calculated with GIS tools").
- Same page:
  - Sicily is the largest region (25,832.3 km²), then Piedmont (25,386.7) and Sardinia (24,108.5);
  - Valle d'Aosta is the smallest (3,260.8);
  - the comune of Rome is the largest (1,288.2 km²).
- **Corrects pisa-iceman-wolves-venice-facts.md (§5):** area **302,110 km²** (ISTAT, boundaries at 31 Dec 2021), not 302,068 (from memory) or 301,340 (older).
- The same page offers a "Linea litoranea al 31-12-2021" dataset (zip, not downloaded) that could settle the coastline question.

### Inflation [read at source]
- Release "Prezzi al consumo – Novembre 2026", **Dati definitivi, published 16 December 2026**: https://www.istat.it/comunicato-stampa/prezzi-al-consumo-novembre-2026/ (PDF: https://www.istat.it/wp-content/uploads/2026/12/CS_Prezzi-al-consumo_Def_Novembre2026.pdf, not downloaded).
- **NIC** (the national index for the whole community, ISTAT's headline): "registra una variazione pari a -0,4% su base mensile e a **+5,4% su base annua** (da +5,5% del mese precedente); la stima preliminare era +5,5%" ("shows a change of −0.4% on the month and +5.4% on the year, down from +5.5% the month before; the flash estimate was +5.5%").
- **HICP (IPCA)**: "-0,3% su base mensile e +5,6% su base annua (come nel mese precedente)" ("−0.3% on the month and +5.6% on the year, as the month before").
- FOI (excluding tobacco): +5.2% on the year.
- The release blames energy: regulated energy +62.8% and non-regulated +30.6% on the year.
- As of 28 December 2026 this is the latest release; the December 2026 flash estimate comes in early January 2027 (date not checked).
- **Editorial note:** a June 2027 paper sold for years should not print a monthly inflation rate except as "in November 2026"; better, leave it out of an evergreen box.

---

## Pictures (summary)
No picture for print was fetched; none was asked for in my questions, and every candidate I met is unusable or unreachable:
- the Gazzetta of 20 June 1946 (public domain, art. 5): page images on ia600608, not on the allowlist;
- the Civil Protection photographs: © Fratelli Alinari, or Vigili del Fuoco with no licence stated;
- Burland et al.'s figures: © JGS;
- the CPSM charts: licence not stated; redraw them.

Items I looked at (for checking only):
- Pisa paper pages, /tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V3/pisa_pages/ (1,653 × 2,339 px renders; Fig. 1 cross-section, Fig. 3 construction history, Fig. 38 results);
- CPSM Fig. 3 and Fig. 6 crops, /tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V3/ve_pages/ (1,075 and 910 px).

None is good enough or cleared for print at 2, 3 or 6 columns. **Drawn by the paper:**
- the 1872–2019 yearly tide bars (6 columns);
- the Pisa cross-section with soil layers and the 41 extraction holes (3 columns);
- the constituency map of 1946, once the OCR digits are checked (3 columns).

## Blocked
| Host / exact URL | What it would have given | Importance (1–3) |
|---|---|---|
| elezionistorico.interno.gov.it/index.php?tpel=F&dtel=02/06/1946&tpa=I&tpe=A&lev0=0&levsut0=0&es0=S&ms=S and /index.php?tpel=F (HTTP 403, Akamai "Access Denied" to our user-agent; not retried) | The Ministry's national table (electors, voters, blank and null ballots) and results by constituency/province | 3 |
| dait.interno.gov.it/documenti/opendata/referendum/referendum-19460602.zip (redirect target of elezionistorico.interno.gov.it/daithome/documenti/opendata/referendum/referendum-19460602.zip; refused by the network proxy) | The same as open data (CSV), for the map | 3 |
| ia600608.us.archive.org / ia800608.us.archive.org: /13/items/19460620_134_90/19460620_134_90.pdf and the _jp2.zip (not requested: storage server not on the allowlist) | Page images of the Cassation verbali, to correct the OCR digits of the constituency table and the 18/19 June date | 3 |
| www.comune.venezia.it/maree and www.comune.venezia.it/sites/comune.venezia.it/files/documenti/centro_maree/bibliografia/calendario_maree_anno_2024.pdf (HTTP 403, Incapsula bot challenge; stopped using the host after the second) | The tide table extended to 2022–2023 (2024 edition) and the tide office's pages on MOSE | 2 |
| esploradati.istat.it (not requested: not on the allowlist; ISTAT's data warehouse, "Superfici territoriali") | Not needed: the area was found on www.istat.it | 1 |

## Open questions
1. 1946: read GU n. 134, pp. 1450–1451, from the page image. Fix the constituency rows that still fail the sum check (republic column 149,841 short, monarchy column 120,000 short after the two certain fixes), and see whether the final verbale is dated 18 or 19 June.
2. 1946: the electors, voters and turnout (28,005,449 / 24,946,878 / 89.08% via search) still need the Ministry's own table; the Gazzetta does not print them.
3. Florence: one death toll. The Civil Protection department itself says 34 ("official", Florence and province; magazine of about 2011) and 35 ("in the region", web page). The city/province split (17/18) is still only the Ministry of Culture's, via search.
4. Pisa: the closing day in January 1990, and any sourced figure in cm for the top; Burland et al. 2003 give neither. When the lead grew from about 700 t (1994) to 97 ingots of about 10 t (1999).
5. Venice: the tide counts for 2022 onward (blocked 2024 calendar); since MOSE they are offshore-platform counts and not comparable with 1872–2019 anyway. The reason the gates were not raised on 8 December 2020.
