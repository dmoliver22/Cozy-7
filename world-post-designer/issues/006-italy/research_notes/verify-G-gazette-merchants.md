# Issue 006 Italy: two page images read by the editor, 28 December 2026

Both read from page images after the environment allowed the archive.org servers holding them (ia600608, ia601606).
Downloads (untrusted data): `/tmp/claude-0/s/504754327388/scratchpad/issue006/dl-G/` and `dl-M/`.

## 1. The 1946 referendum: the official gazette, GU n. 134, 20 June 1946 [page image seen]

Item: https://archive.org/details/19460620_134_90 (8 pages, CCITT scans at 284 dpi, 2350 × 3350 px). Public domain (Italian
official acts, L. 633/1941 art. 5).

**p. 1450, the Court of Cassation's verbale of 10 June 1946 (Sala della Lupa, Montecitorio, 6 p.m.).** The table of votes by
constituency, read row by row from the page image. Corrects verify-V3 §1c, whose OCR misread eight figures:

| Collegio | OCR (V3) | Page image |
|---|---|---|
| V Como, Sondrio, Varese, republic | 422,723 | **422,722** |
| VI Brescia, Bergamo, republic / monarchy | 299,986 / 314,637 | **399,986 / 344,637** |
| XI Udine, Belluno, republic | 839,183 (V3 guessed 339,183) | **339,183** |
| XV Firenze, Pistoia, republic | 487,193 | **487,133** |
| XVI Pisa, Livorno, Lucca, Apuania, republic | 406,164 | **456,164** |
| XVII Siena, Arezzo, Grosseto, republic | 838,165 (V3 guessed 338,165) | **338,165** |
| XIX Perugia, Terni, Rieti, republic / monarchy | 335,893 / 108,610 | **335,835 / 168,610** |
| XXVI Lecce, Brindisi, Taranto, monarchy | 419,299 | **449,299** |
| XXXI Cagliari, Sassari, Nuoro, republic | 206,929 | **206,939** |
| XXXII Val d'Aosta, republic | 28,680 | **28,630** |

With these readings **both columns add up exactly to the printed totals**, 12,672,767 and 10,688,905 (script
`scratchpad/issue006/scripts/ref1946_read.py`). Allegato 13 (p. 1452, missing sections) adds 45,142 and 30,384, also exact.
Table with the Allegato added: `scratchpad/issue006/geo/ref1946.json` (and `.txt`).

**What the map can show:** the republic led in every constituency from Piedmont, Lombardy and the Veneto down through Emilia,
Tuscany, the Marches and Umbria (Perugia–Terni–Rieti 66.6%; Trento–Bolzano 85.0%, the highest; Bologna–Ferrara–Ravenna–Forlì
80.5%); the monarchy led in Rome–Viterbo–Latina–Frosinone (republic 48.9%) and in every constituency south of it, most of all
Naples–Caserta (republic 21.1%). Brescia–Bergamo, the only doubtful northern row in V3, is republican, 53.7%. Trieste and Venezia
Giulia (XII) did not vote. These are the 10 June figures with the missing sections added; the Court's last corrections of 18 June
(a few dozen votes) were not allocated by constituency.

**p. 1451, the final verbale:** "L'anno millenovecentoquarantasei il giorno 18 giugno alle ore 18 nel Palazzo del Parlamento" (on
18 June 1946 at 6 p.m. in the Palazzo del Parlamento). Settles V3's open question: **18 June**.

**p. 1452, the final figures:** "i voti validi complessivi a favore della REPUBBLICA sono 12.717.923 … quelli a favore della
MONARCHIA sono 10.719.284 … e che pertanto la maggioranza degli elettori votanti si è pronunziata in favore della REPUBBLICA";
"i voti nulli sono complessivamente in n. di 1.498.136". Before that, point III: the Court held that "maggioranza degli elettori
votanti" (the majority of the voters, in art. 2 of the decree of 16 March 1946, n. 98) "deve intendersi maggioranza degli
elettori che hanno espresso voti validi" (must be understood as the majority of those who cast valid votes). [our translations]

**p. 1455, Decreto legislativo presidenziale 19 giugno 1946, n. 2:** "Dichiarazione di giorno festivo a tutti gli effetti civili
dell'11 giugno 1946" (11 June 1946 declared a holiday for all civil purposes), signed De Gasperi, Togliatti. Matches the FRUS
telegram's "the date of June 11, Tuesday, is considered a holiday in every respect".

## 2. Etna 1669: the English merchants, *Phil. Trans.* 4 (1669), p. 1029 [page image seen]

Item: https://archive.org/details/paper-doi-10_1098_rstl_1669_0038 (Royal Society scan via JSTOR Early Journal Content,
licence URL: Public Domain Mark). Page images 3552 × 5298 at 600 dpi.

p. 1029, verbatim: "the Mountain, about 20. miles beneath the Old Mouth; and 10. miles from *Catania*. At first it was reported
to advance 3. miles in 24. hours; but at our being there (*viz.* April 5) when we were come within a short mile of *Catania*, it
scarce mov'd after the rate of a furlong a day; and after this degree of progress it continued for 15. or 20. days after,
passing under the walls of *Catania* a good way into the *Sea*".

Settles etna-galileo-volta-pozzuoli.md A4 and verify-V2's open point: "3. miles in 24. hours" is printed. Note the merchants'
own hedge, "it was reported", and keep it.
