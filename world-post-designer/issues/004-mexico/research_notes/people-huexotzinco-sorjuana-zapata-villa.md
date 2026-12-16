# Issue 004 Mexico: people and the documents they left. The Huexotzinco Codex (1531), Sor Juana's Respuesta (1691), Zapata's death (1919), Villa's film contract (1914)

Researcher R4. Tags: [primary] the document itself · [institutional] museum/library/university/government/INAH/INEHRM · [scholarly] peer-reviewed or academic book · [press] · [Wikipedia-only] · [enthusiast/unverified] · suffix "via search" = seen only in a search-engine snippet or summary, page not opened · "from memory" = the researcher's own knowledge, not checked this session; verify before printing. Where sources disagree, both are given. Downloads (untrusted data) are in /tmp/claude-0/s/504754327388/scratchpad/issue004/r4/. Request log: /tmp/claude-0/s/504754327388/scratchpad/issue004/scripts/r4_requests.log.

## Method and limits

Read directly:
- **Library of Congress item JSON:** Huexotzinco Codex (mss47662-2657) and its resource JSON. I downloaded the codex's 8-page PDF (9.7 MB) and sheet 1 as a full-resolution JP2, and looked at all eight sheets, zooming on sheets 1, 4, 5 and 8.
- **LoC *Fama, y obras posthumas* (Madrid 1700), Rare Book Division:** catalogue notes. I looked at the title page, the frontispiece and Respuesta pp. 12, 35, 36 and 37.
- **LoC Prints & Photographs JSON** for nine items. I looked at seven of them, including the 1914 Vanegas Arroyo broadside *El entierro de Zapata* in full resolution, which I transcribed in part.
- **Chronicling America:** one search and one page of OCR. It was not useful.
- **Project Gutenberg #74087:** Juan León Mera, *Obras selectas de la célebre monja de Méjico* (Quito, 1873). This is the full Spanish text of Sor Filotea's letter and Sor Juana's Respuesta, plus Mera's biography. Public domain.
- **en.wikipedia raw wikitext:** Huexotzinco Codex, Juana Inés de la Cruz, Plan of Ayala, Emiliano Zapata, The Life of General Villa, Battle of Ojinaga, Soldaderas.
- **Met API v1.1:** search for Sor Juana, which returned no objects.

Ten web searches; their findings are marked "via search".

**Blocked or failed:**
- www.loc.gov answered 503 "We're swamped" six times in the first half of the session. This hit the general search, the item JSON (once, later fine), the gallery view, and the IIIF image service (twice).
- A Cloudflare challenge stopped the codex IIIF manifest and the LoC exhibition page.
- smithsonianmag.com returned a Cloudflare 403.
- inehrm.gob.mx is not on the network allowlist (ENOTFOUND).

**Requests:** 61 curl requests, including one byte-range request, plus 1 WebFetch: 62 in all. No host returned 429. Commons and upload.wikimedia were not requested, as the brief requires.

**Consequences:**
- The LoC essays on the codex (exhibition page, Kluge blog 2024, 1974 Harkness guide) were not read. The codex outcome rests on Wikipedia plus search summaries of the LoC "Treasures" text.
- Reyes Avilés's report on Zapata's death is known only from search summaries.
- The Smithsonian/Katz article on Villa's contract is known only from search summaries.
- All Sor Juana painted portraits are Commons file names whose licence pages were not read.

---

## STORY A: The Huexotzinco Codex (1531)

### A1. The object
- **Title:** "Huexotzinco Codex, 1531". Library of Congress, Manuscript Division, Harkness Collection 1525–1651. Shelf ID mss47662-2657, "8 panels".
  - Rights advisory: "No known restrictions on use or reproduction." The item also carries the World Digital Library rights statement: "The Library of Congress is unaware of any copyright or other restrictions…".
  - Item page: https://www.loc.gov/item/mss47662-2657/ [primary/institutional: LoC item JSON].
  - The JSON's machine date field reads "1521-01-01" / "1521 to 1531". That is a cataloguing quirk; the title and place are "Huexotzinco, Mexico, 1531".
- **What it is:** eight sheets of amatl (native bark paper). They are part of the testimony in a lawsuit against members of the First Audiencia (the colonial high court), chiefly its president Nuño de Guzmán, about ten years after the conquest of 1521 [Wikipedia-only, citing LoC/WDL].
  - One summary says the eight paintings sit among 79 Spanish-language documents of Cortés's case against Guzmán, Juan Ortiz de Matienzo and Diego Delgadillo [press/educational via search].
- **Huexotzinco:** today Huejotzingo, Puebla, southeast of Mexico City. Its Nahua people were Cortés's allies in 1521 and afterwards part of his encomienda [Wikipedia-only].

### A2. The case: who, with whose help, what was decided
- **Who brought it:** while Cortés was in Spain (1529–30), the First Audiencia took over the town's tribute "in the name of the crown" and demanded excessive goods and labour. On his return Cortés sued the Audiencia, and the people of Huexotzinco joined his suit as plaintiffs and witnesses [Wikipedia-only; LoC "Treasures" text via search: "Upon his return, Cortés lobbied against Nuño de Guzmán… and the people of Huexotzinco joined in"].
- **The witnesses:** testimony was given in Nahuatl and translated into Spanish. Witnesses named in the record (Warren's translation, 1974) include:
  - "Esteban, previously named Tochel".
  - "Lucas, formerly known as Tamavaltetle, an indigenous lord of Huexotzinco".
  - "Don Tomé", the Huexotzincan lord who carried the banner.

  [Wikipedia-only, citing J. Benedict Warren, trans., in *The Harkness Collection in the Library of Congress*, 1974]
- **The war tribute:** the town also had to equip warriors for Guzmán's campaign to conquer what became New Galicia (western Mexico). Esteban testified that:
  - a horse for the lord cost "twenty-one small gold ingots";
  - outfitting 600 men for war cost 27,000 pieces of cloth.

  [Wikipedia-only, Warren 1974 pp. 115, 119]
- **The banner of the Virgin:** Guzmán demanded a gold, feathered banner of the Virgin and Child as a campaign standard. To pay for its gold, the Huexotzincans sold twenty of their people as slaves to native merchants. They received three gold ingots and nine long feathers (probably quetzal).
  - Lucas said the image was "broad and as long as more than half an arm" [Wikipedia-only, Warren 1974 pp. 105, 109].
  - The 1974 guide gives the banner as "about 16 x 16 [inches], gold leaf, one of the earliest native productions related to Catholicism" [Wikipedia-only, quoting LoC 1974 pp. 62–63].
- **Outcome:** the plaintiffs first won in Mexico; the case was appealed to the Council of the Indies; the final outcome was long unknown [Wikipedia-only, citing Cline 1974 pp. 49–51].
  - A document later found at LoC shows that in 1538 Charles V (Charles I of Spain) upheld the judgement and ruled that two-thirds of the tribute taken from Huexotzinco be returned [Wikipedia-only; Mapas Project, wired-humanities.org, via search: "In 1538 Charles V supported an earlier ruling that 2/3 of the tributes paid by Huexotzinco be returned to the community"; LoC Treasures text via search, same].
  - Search summaries differ: some call 1538 "a royal decision", others "support for an earlier ruling". Print as "in 1538 the Crown upheld the verdict: two-thirds of the tribute was to be returned". Neither the 1538 document nor the essay was seen.
  - Whether the money was actually repaid: no source found.
- **Provenance:** in the private archive of Cortés's descendants, the Italian dukes of Monteleone, until 1925. Then bought by the dealer A. S. W. Rosenbach and sold to Edward S. Harkness, who presented it to the Library of Congress in 1928–29 [Wikipedia-only, citing Albro & Albro, JAIC 29:2, 1990, pp. 97–115].
  - A neat link to Story B: Sor Juana's *Fama y obras posthumas* (1700) was dedicated to the Queen "por mano de… Doña Juana de Aragon y Cortès, Duquesa de Monteleon… Marquesa del Valle de Goaxaca" [primary: title page, seen]. The same Cortés family whose archive kept the codex sponsored Sor Juana's posthumous volume.
- **Other resources:** a 2024 Kluge Center blog post by scholars on the codex exists (listed in the item JSON; blogs.loc.gov not requested). LoC exhibition essay: https://www.loc.gov/exhibitions/voices-of-the-early-americas/colonial-voices/huexotzinco-codex/ (Cloudflare challenge, not read).

### A3. What the eight sheets show (LoC order; described from the scans, zoomed)
Counting convention: a small flag = 20 and a feather-like "hair" bundle = 400 [scholarly convention of Aztec numeration, from memory].

1. **The Virgin sheet.** The largest, 5,840 × 4,608 px.
   - Centre: a framed square (green, red and yellow borders, blue ground) with a haloed, long-haired Virgin in a gold-yellow mantle holding the Christ Child in a red robe.
   - Top centre: nine dark-green feather plumes on flag-poles. Above left of the Virgin: three large yellow (gold) discs. Right: a block of 21 smaller gold discs.
   - Top left:
     - a tied orange pot on a 400-bundle (the 1974 guide: 400 pots of liquid amber);
     - a mantle on a 400-bundle;
     - four footprints on four 400-bundles (1,600 pairs of sandals);
     - a large banner shape over ten small squares.
   - Second row: ten 400-bundles with spear-points, i.e. darts.
   - Third row: ten flags with stylised bird or feather tops, then eight men in loincloths walking in file.
   - Bottom row: three flags with red-striped rectangles (60 leather-covered chests, per the 1974 guide), then twelve women in two groups of six.
     - The first six wear huipils with a checked yoke; the second six wear diamond-patterned huipils.
     - Every man and woman has a striped pole running from the neck over the shoulder. Interpretation (from memory, verify): the wooden slave collar of Nahua painting.
   - 8 men + 12 women = 20 people, matching the testimony that twenty were sold to pay for the banner's gold [the counts are seen; the link to the testimony is from the 1974 guide via Wikipedia].
2. **Tribute sheet,** 4,736 × 3,104 px. Turkey heads on flags (scores of turkeys), maize cobs on 400-bundles, woven rings, dark brick-like blocks, orange cones, crate-baskets with red chillies, and baskets with a diamond motif.
3. **Similar tribute sheet,** 5,184 × 4,944 px. Turkeys, chilli baskets, bundles with cobs, rings, and orange rectangular items with sticks.
4. **Tall narrow sheet,** 2,336 × 5,808 px. Two columns of red squares, each painted with a blue, yellow or green rosette, a blue lotus-like flower, or a yellow rampant beast with blue claws (heraldic in style). Between them are pairs of grid-topped flags. These are probably decorated cloths counted in twenties (unverified).
5. **Granary sheet,** 2,912 × 5,056 px. A thatched granary on legs, tied by a red line to a flag with a maize cob; red 400-bundles with cobs (maize); flags; a two-pillar building glyph with unit dots. Maize and labour (interpretation, unverified).
6. **Tribute sheet,** 4,512 × 3,072 px. Same goods as 2.
7. **Fret sheet,** 4,944 × 2,640 px. Five red squares with the stepped-fret (xicalcoliuhqui) design, each with four flags: patterned cloth.
8. **Warriors sheet,** 4,896 × 4,816 px. Two warriors in checked (quilted cotton) armour with spears and round shields; eleven unit circles next to a two-pillar building glyph; a Spanish note in a 16th-century hand at right (not legible to me); rows of flags; carrying-frames on 400-bundles.

Other notes on the sheets:
- Smarthistory (via search) numbers the Virgin sheet as "sheet 7". Use the LoC order and say "the Virgin sheet".
- Pixel sizes: sheet 1 is confirmed from its JP2 (5,840 × 4,608; 8.8 MB). Sheets 2–8 are inferred from the 300-ppi page masks in the LoC PDF. The PDF itself embeds them at half that size.

### A4. Myth check
- The codex is often described as "Aztec". It is Nahua but not Mexica: the Huexotzinca were enemies of Tenochtitlan and allies of Cortés.
- "The natives sued the Spanish": true, but alongside Cortés and within his lawsuit; they were not acting alone [Wikipedia-only].
- "They won": the first instance was won. The 1538 royal confirmation is attested only through secondary summaries this session.
- "Earliest indigenous image of the Virgin": the wording is "one of the earliest" [Wikipedia-only]; do not say "the earliest".

### A5. Five tests
1. Two sentences: yes.
2. Physical reaction: yes. The twenty human figures, sold to pay for a holy banner, painted as an invoice.
3. Beyond page one: yes. Turkeys, chillies and sandals counted out; the Cortés family link; the trip from a Neapolitan ducal archive to Washington.
4. Document to print: yes, the Virgin sheet, and a ruled box of glyph keys.
5. Evergreen: yes.

**Retelling:** "In 1531 the people of Huexotzinco painted, on bark paper, everything the Spanish judges had squeezed out of them: turkeys, chillies, sandals, cloth, and a gold banner of the Virgin they paid for by selling twenty of their own people, whom they painted too. They took it to court alongside Cortés, and in 1538 the King ordered two-thirds of it given back."

### A6. Pictures (Story A), best first
1. **Virgin sheet (sheet 1), LoC Huexotzinco Codex.**
   - Item: https://www.loc.gov/item/mss47662-2657/
   - Largest file: TIFF https://tile.loc.gov/storage-services/master/mss/mss47662/mss47662-2657/inv1.tif (80.7 MB). JP2: https://tile.loc.gov/storage-services/service/mss/mss47662/mss47662-2657/inv1.jp2, 5,840 × 4,608 px (downloaded and seen).
   - Huexotzinco painters, 1531. LoC: "No known restrictions on use or reproduction"; faithful scan of a 2D 1531 document, public domain.
   - Big-picture quality: about 490 mm wide at 300 dpi.
2. **Sheets 2–8.** All in https://tile.loc.gov/storage-services/service/mss/mss47662/mss47662-2657/mss47662-2657.pdf (9.7 MB, at half resolution). Individual JP2/TIFF names are probably inv2…inv8 (not verified; the IIIF service was down). Sizes are in A3. Best second images:
   - sheet 4 (painted cloths with rampant beasts);
   - sheet 8 (warriors);
   - sheet 2 (turkeys and chillies). Good for a "how to read the glyphs" key.
3. **Commons: File:Huex_codex_1a_loc.jpg** (name from the Wikipedia wikitext; licence page not read). Use the LoC file instead.
4. **Drawable:** a glyph key: flag = 20, hair-bundle = 400, footprint = sandals, pot = liquid amber, slave collar.

---

## STORY B: Sor Juana Inés de la Cruz (1648/1651 – 17 April 1695)

### B1. Life, documented and legendary
- **Birth:** two dates.
  - 12 November 1651 at "la alquería de San Miguel de Nepanthla" [Mera 1873, following the 1700 biography by the Jesuit Diego Calleja; primary-adjacent]. Mera calls her "hija legítima".
  - The 1700 frontispiece's banner reads "1651 Nascio. Murio 1695" [primary, seen].
  - Wikipedia gives 12 November 1648 and notes two baptismal entries attributed to her: "Juana" 1648 and "Inés" 1651 [Wikipedia-only].
  - Modern scholarship holds that she was born outside marriage, to Pedro Manuel de Asuaje (or Asbaje) and Isabel Ramírez de Santillana [Wikipedia-only]. The 1648 entry, for "Inés, hija de la Iglesia" (i.e. illegitimate), was found in Chimalhuacán [from memory, verify].
  - **Print:** "born in 1648 or 1651 at Nepantla, below the volcanoes".
- **Reading at three, the cheese, the university, the hair:** all from her own account, the Respuesta [primary]. Quotations are in B4.
- **Latin:** "no llegaron a veinte las lecciones que tomé" ("I don't think the lessons I took reached twenty") [primary].
- **Court:**
  - Wikipedia: lady-in-waiting to the vicereine Leonor Carreto, Marquise of Mancera, wife of the viceroy Antonio Sebastián de Toledo, Marquis of Mancera [Wikipedia-only].
  - Mera: the Manceras took her to live in the palace, and the vicereine "no podía pasarse sin verla" ("could not bear to be without her") [Mera 1873].
  - Mera's index lists Sor Juana's poems "A la vireina, marquesa de Mancera" and "En la muerte de la marquesa de Mancera" [primary: poem titles].
- **The examination by forty scholars:**
  - Mera, 1873: "el marques de Mancera… reunió en palacio mas de cuarenta personas de lo mas ilustrado de Méjico para que la examinasen", when she was seventeen.
  - Mera then quotes Calleja reporting the Marquis's own words: "A la manera… que un galeon real se defendiera de unas pocas chalupas que la envistiesen, así se desembarazaba Juana Ines de las preguntas, argumentos y réplicas que tantos, y cada uno en su clase la propusieron" ("as a royal galleon might fend off a few small boats attacking it, so Juana Inés disposed of the questions, arguments and replies that so many, each in his own field, put to her") [our translation].
  - Status: documented by a single source. Calleja wrote in 1700, from what the aged Marquis told him in Madrid. Mera reproduces it; I did not read Calleja's original text in the LoC 1700 copy, though it is there.
  - **Print:** "according to her first biographer, who had it from the viceroy himself".
- **Convent:**
  - Briefly with the Discalced Carmelites (San José) in 1667, then the Hieronymite convent of San Jerónimo, Mexico City, in 1669, where she stayed until her death [Wikipedia-only].
  - Her own reasons: "la total negacion que tenia al matrimonio" ("the total aversion I had to marriage"), and "querer vivir sola, de no querer tener ocupacion obligatoria que embarazase la libertad de mi estudio, ni rumor de comunidad que impidiese el sosegado silencio de mis libros" [primary, Respuesta].
- **Her library:**
  - "Cuatro mil amigos… reunir en su biblioteca" (four thousand "friends", i.e. books) [Mera 1873]; Wikipedia: "more than 4,000 volumes" [Wikipedia-only].
  - The figure is traditional and unverified; Octavio Paz thought it high [from memory]. **Print:** "a library said to number thousands of books".
- **The quarrel:**
  - November 1690: the Bishop of Puebla, Manuel Fernández de Santa Cruz, printed without her permission her critique of a sermon by the Jesuit António Vieira. He titled it *Carta atenagórica* and prefaced it with his own letter signed "Sor Filotea de la Cruz", dated "Puebla de los Angeles, y noviembre 25 de 1690" [primary: letter text in Mera 1873; Wikipedia].
  - Her reply, the Respuesta, is dated "De este convento de N. Padre San Gerónimo de Méjico, á primero dia del mes de Marzo de mil seiscientos y noventa y un años" (1 March 1691) [primary].
  - It was first printed posthumously in *Fama, y obras posthumas* (Madrid, 1700), pages 8–60 [institutional: LoC catalogue; primary: pages 12, 35, 36 and 37 seen].
- **1693–94, renunciation:**
  - Documented:
    - She stopped writing and studying around February 1693 [scholarly via search: Gisela von Wobeser, *Sor Juana ante la muerte*].
    - In 1694 she signed penitential documents, including a protest of faith signed in her own blood. One document is signed "Yo, la peor de todas" ("I, the worst of all") [Wikipedia-only].
    - A page of the convent's *Libro de profesiones* bears her blood signature (Commons; held, I believe, by the Benson Latin American Collection, UT Austin, from memory). Calleja/Castorena printed the texts in 1700 [from memory].
  - Contested:
    - Mera (1873) says she "vendió su librería, cuyo precio distribuyó entre los pobres" (sold her library and gave the money to the poor). Calleja (1700) says that near her death her cell held only "tres libritos de devoción, y muchos cilicios, y disciplinas" (three little devotional books, and many hair shirts and scourges) [press via search, Milenio quoting Calleja].
    - Other accounts have the archbishop Francisco de Aguiar y Seijas taking and selling the books. Antonio Rubial reports that after her death Aguiar had her jewels removed [Milenio via search].
    - Some modern historians argue the conversion was sincere and voluntary; Paz argued it was forced [from memory].
    - Wikipedia: "there is no undisputed evidence of her renouncing her writing".
  - **Print:** both. Her books were given up or sold, the money went to the poor, and whether by her own will or under pressure is still argued.
- **Death:**
  - Mera: in 1695 "se introdujo en el monasterio de San Gerónimo una fiebre que diezmó terriblemente la comunidad". She nursed the sick, caught it, and died on "el 17 de abril" 1695, while churches held public prayers for her [Mera 1873].
  - Wikipedia: died at 46 (on the 1648 birth date) "after ministering to other nuns stricken during a plague". Carlos de Sigüenza y Góngora gave the funeral eulogy [Wikipedia-only].
  - The disease is not identified in what I read; do not name it.
- **Anniversary:** April 2027 is the 332nd anniversary of her death. That is not a round number, so frame the piece as "she died in April", not as an anniversary.

### B2. Myth check
- "She cut her hair to punish herself for slow learning": TRUE, in her own words.
- "She tried to go to university dressed as a boy": half true. She begged her mother to dress her as a boy and send her to Mexico City for the university; her mother refused ("é hizo muy bien", "and she did very well") [primary].
- "Self-portrait": LoC caption card "Self portrait of Sor Juana" (LC-USZ62-79781) is a legend. No self-portrait is known [researcher's judgement; the LoC record is "unverified data from caption card"].
- "4,000 books": tradition, not inventory.
- "Forced to sell her books by the bishop": contested; see B1.
- "Sor Filotea was a nun": no. Filotea was the Bishop of Puebla's pen-name [primary context; LoC note].
- "First feminist of the Americas": a modern label [Wikipedia-only]. Use with care.
- **Spelling warning:** Mera's 1873 text prints "Supercio Leonardo"; the 1700 edition reads "Lupercio Leonardo" [primary, seen p. 37]. This is Lupercio Leonardo de Argensola, the Aragonese poet.

### B3. Copyright
- The Respuesta (written 1691, published 1700) and Mera's 1873 edition are public domain. Quote at length.
- No pre-1931 English translation was found. The modern English versions (e.g. Margaret Sayers Peden, 1982; Arenal and Powell, 1994) are in copyright [from memory]. All English below is ours.

### B4. The best passages (Spanish from Gutenberg #74087, Mera 1873, accents as printed; checked against the 1700 edition where noted). All English is [our translation].
1. **Reading at three.**
   - "no habia cumplido los tres años de mi edad, cuando enviando mi madre á una hermana mia, mayor que yo, á que se le enseñase á leer en una de las que llaman _Amigas_, me llevó á mí tras ella el cariño y la travesura; y viendo que la daban leccion, me encendí yo de manera en el deseo de saber leer, que engañando, á mi parecer, á la maestra le dije: _Que mi madre ordenaba me diese leccion_."
   - "I was not yet three when my mother sent an older sister of mine to learn to read at one of the little schools they call *Amigas*. Affection and mischief made me tag along, and when I saw her being given lessons I caught such a fire to know how to read that, tricking the teacher (or so I thought), I told her my mother had ordered her to teach me too."
2. **The cheese.**
   - "me abstenia de comer queso, porque oi decir que hacia rudos, y podia conmigo mas el deseo de saber que el de comer"
   - "I went without cheese, because I had heard it made people dull, and the wish to know was stronger in me than the wish to eat."
3. **The hair.**
   - "yo me cortaba de él cuatro y seis dedos, midiendo hasta dónde llegaba ántes, é imponiéndome ley de que si cuando volviese á crecer hasta allí no sabia tal ó tal cosa… me lo habia de volver á cortar, en pena de rudeza… que no me parecia razon que estuviese vestida de cabellos cabeza que estaba tan desnuda de noticias, que era mas apetecible adorno."
   - "I would cut off four or six fingers' breadth of it, marking where it had reached, and made a law for myself that if it grew back to that point before I had learned whatever I had set myself, I would cut it again as a penalty for being slow… for it did not seem right to me that a head so bare of knowledge, which is the finer ornament, should be dressed in hair."
4. **The forbidden books.** 1700 edition p. 35, seen.
   - "Una vez lo consiguieron con una prelada muy santa y muy cándida, que creyó que el estudio era cosa de inquisicion, y me mandó que no estudiase. Yo la obedecí [unos tres meses que duró el poder ella mandar] en cuanto á no tomar libro, que en cuanto á no estudiar absolutamente, como no cae debajo de mi potestad, no lo pude hacer, porque aunque no estudiaba en los libros, estudiaba en todas las cosas que Dios crió, sirviéndome ellas de letras, y de libro toda la máquina universal."
   - "Once they managed it, through a very saintly and very simple Mother Superior who believed that study was a matter for the Inquisition, and she ordered me not to study. I obeyed her for the three months or so that her authority lasted, as far as never picking up a book. But not studying at all is not in my power, so I could not do that: though I did not study in books, I studied in everything God made, which served me as letters, with the whole machine of the universe for a book."
5. **The spinning top.** 1700 edition p. 36, seen.
   - "Estaban en mi presencia dos niñas jugando con un trompo, y apénas yo ví el movimiento y la figura, cuando empecé con esta mi locura á considerar el fácil motu de la forma esférica; y como duraba el impulso, ya impreso é independiente de su causa, pues distante la mano de la niña, que era la causa motiva, bailaba el trompillo; y no contenta con esto hice traer harina y cernerla, para que en bailando el trompo encima se conociese si eran círculos perfectos ó no los que describia con su movimiento; y hallé que no eran sino unas líneas espirales que iban perdiendo lo circular cuando se iba remitiendo el impulso."
   - "Two little girls were playing with a top in front of me, and no sooner had I seen its motion and shape than I began, in this madness of mine, to consider the easy movement of a round body, and how the push, once given, lasted on by itself, for the top went on dancing far from the hand that had set it going. And not content with that, I had flour brought and sifted, so that when the top danced over it we could see whether the figures it traced were perfect circles or not. I found they were nothing but spirals, losing their roundness as the push died away."
6. **The kitchen.** 1700 edition p. 37, seen; the 1700 spelling of the last line is "Si Aristoteles huviera guisado, mucho mas huviera escrito".
   - "¿qué os pudiera contar, señora, de los secretos naturales que he descubierto estando guisando? Ver que un huevo se une y frie en la manteca ó aceite; y por contrario se despedaza en el almíbar… Pero, señora, ¿qué podemos saber las mujeres, sino filosofías de cocina? Bien dijo [Lupercio] Leonardo: _Que bien se puede filosofar y aderezar la cena_. Y yo suelo decir, viendo estas cosillas: _Si Aristóteles hubiera guisado, mucho mas hubiera escrito_."
   - "What could I tell you, my lady, of the secrets of nature I have found out while cooking? I see that an egg holds together and fries in butter or oil, yet falls to pieces in syrup… But, my lady, what can we women know, except kitchen philosophy? Lupercio Leonardo put it well: a person can philosophise and still get the supper ready. And I often say, watching these little things: if Aristotle had cooked, he would have written a great deal more."
7. **The Inquisition joke.**
   - "una heregía contra el arte no la castiga el Santo Oficio, sino los discretos con risa y los críticos con censura"
   - "a heresy against art is punished not by the Holy Office, but by the wise with laughter and by critics with censure."
8. **Why she studies.**
   - "Yo no estudio para escribir ni ménos para enseñar, que fuera en mí desmedida soberbia, sino solo por ver si con estudiar ignoro ménos."
   - "I do not study in order to write, still less to teach, which in me would be boundless pride, but only to see whether by studying I may be less ignorant."
9. **Learned old women as teachers.**
   - "¡Oh cuántos daños se escusaran en nuestra república, si las ancianas fueran doctas como Leta, y que supieran enseñar como manda San Pablo y mi padre San Gerónimo!"
   - "Oh, how much harm our country would be spared if its old women were learned, like Laeta, and knew how to teach, as Saint Paul and my father Saint Jerome command!"
10. **The one thing she wrote for pleasure.**
    - "no me acuerdo haber escrito por mi gusto sino un papelillo que llaman _Sueño_"
    - "I do not remember writing anything for my own pleasure except a little paper they call the *Dream*." (This is *Primero sueño*.)

### B5. Five tests
1. Two sentences: yes.
2. Physical reaction: yes. Delight (Aristotle cooking, the flour under the top), admiration, then grief (books gone, dead nursing her sisters).
3. Beyond page one: yes. The forty examiners, the Bishop's pen-name, the blood signature.
4. Document to print: yes, superbly. The 1700 printed pages of the top and the kitchen (LoC), plus the 1700 frontispiece.
5. Evergreen: yes.

**Retelling:** "A Mexican nun who was forbidden to read in 1690 wrote back that she would simply study the world instead: she sifted flour under a child's spinning top to see whether it drew circles (spirals) and said that if Aristotle had cooked he would have written a lot more. Three years later she gave up her books, and in April 1695 she died nursing her sisters through an epidemic."

### B6. Pictures (Story B), best first
1. **Frontispiece portrait,** LoC copy of *Fama, y obras posthumas*, Madrid 1700.
   - Item: https://www.loc.gov/item/2023552290/
   - File: https://tile.loc.gov/storage-services/public/rbc/2025gen2023552290/0010.jp2, 2,361 × 3,442 px (seen).
   - What it shows: Sor Juana in a wreath, writing with a quill in a book. A banner reads "1651 Nascio. Murio 1695". At left, an armoured woman with spear and shield labelled EUROPA; at right, a feather-crowned figure with bow and quiver labelled AMERICA; "VLTRA" and "PLUS" on the pedestals. Putti blow trumpets, royal arms sit above, and a heap of books and instruments lies below.
   - Signed "Joseph Caldevilla invenit" and "Matriti Clemens Puche delineabat".
   - Caveat: LoC notes that its copy has "facsimile, printed on old paper, of the portrait… not the original etching".
   - Rights: LoC Rare Book page: "not aware of any U.S. copyright or any other restrictions". 1700 design, public domain. One-column or half-page.
2. **Title page,** same book, file 0008.jp2, 2,391 × 3,432 px (seen). Red and black: "FAMA, Y OBRAS POSTHUMAS DEL FENIX DE MEXICO, DECIMA MUSA, POETISA AMERICANA, SOR JUANA INES DE LA CRUZ… EN MADRID… MANUEL RUIZ DE MURGA… Año de 1700." Public domain.
3. **The Respuesta pages,** same book (seen):
   - p. 36 (the spinning top), 0187.jp2, 2,673 × 3,509;
   - p. 37 (eggs, sugar and "Si Aristoteles huviera guisado"), 0188.jp2, 2,540 × 3,427;
   - p. 35 (the Mother Superior), 0186.jp2, 2,512 × 3,435;
   - p. 12, 0163.jp2.

   Caveat: a clear glass or acrylic rod holding the page open shows in the margin of pp. 12, 35, 36 and 37. Crop it out; it does not cross the text block except at the margin edge. The Respuesta should begin on p. 8, about file 0159 (not checked). Excellent for a ruled box.
4. **Painted portraits.** Commons file names from the Wikipedia wikitext; licence pages not read. All are 18th-century paintings (faithful reproductions should be public domain), but I could not see them or check their sizes.
   - File:Sor_Juana_by_Miguel_Cabrera_(cropped).jpg (infobox; Cabrera, c. 1750; the original painting is in the Museo Nacional de Historia, Chapultepec, from memory).
   - File:Sor_Juana_Inés_de_la_Cruz_(Juan_de_Miranda).jpg. Wikipedia: "First known extant portrait… (c. 1713), by Juan de Miranda (c. 1667–1714)", believed a second version of a lost c. 1700 original, citing Deans-Smith & Smith, notevenpast.org 2021. Held by UNAM, from memory.
   - File:Retrato_de_Sor_Juana_Inés_de_la_Cruz_(Fray_Miguel_Herrera).jpg.
   - File:Retrato_de_sor_Juana_Inés_de_la_Cruz,_Convento_de_Santa_Paula_(Sevilla).jpg.

   Neither LoC (one caption-card photo, restricted, "rights not evaluated") nor the Met (zero results) holds a usable portrait.
5. **Documents on Commons** (licence pages not read):
   - File:A_piece_of_Juana’s_work..jpg: *Libro de profesiones* page "which Sor Juana signed in ink and her own blood".
   - File:Firma_de_Juana_Inés_de_la_Cruz.jpg: signature.
   - File:Fama_y_obras_póstumas_del_Fénix_de_México.jpg. The Wikipedia caption wrongly says "Madrid, 1689"; the book is 1700.
   - File:Libro_de_obras_poéticas_de_Sor_Juana_Inés_de_la_Cruz_(1693)_en_el_MIB_(1).jpg: a photo of a book in a museum, so a 3D-object photo that needs its own licence.
6. **First edition of *Inundación castálida* (Madrid, 1689):** not found at LoC; a date-limited LoC book search returned only the 1700 *Fama* and a 1714 edition (WDL item https://www.loc.gov/item/2021666792/, not opened). The Biblioteca Nacional de España holds copies (from memory; not reachable).

---

## STORY C: Emiliano Zapata, killed at Chinameca, 10 April 1919

### C1. Facts
- **Life dates:** born 8 August 1879, Anenecuilco, Morelos; killed 10 April 1919 at the Hacienda de San Juan, Chinameca (Ayala municipality), Morelos; buried in Cuautla [Wikipedia-only].
- **The trap,** from Womack 1968, pp. 322–324, via Wikipedia [Wikipedia-only, citing scholarly]:
  - Mid-March 1919: General Pablo González (the Carranza government's commander in Morelos) caught his subordinate Colonel Jesús Guajardo drinking in a cantina and had him arrested.
  - 21 March: a note from Zapata inviting Guajardo to defect reached González instead. González shamed Guajardo ("reducing Guajardo to tears") and told him to redeem himself by feigning defection.
  - Guajardo wrote to Zapata. Zapata agreed to his terms on 1 April.
  - To prove himself, Guajardo staged a mock battle at Jonacatepec on 9 April, after which ex-Zapatistas in that garrison were arrested and shot.
  - Zapata then agreed to a final meeting.
- **The horse:** after the Jonacatepec affair, Zapata congratulated Guajardo and "recibió, en correspondencia, un caballo, el As de Oros" ("received in return a horse, the As de Oros") [institutional: INEHRM article via search]. Legend has him riding it to Chinameca [press via search].
- **The ambush:**
  - Account of Major Salvador Reyes Avilés, Zapata's private secretary, in his report (parte) to General Gildardo Magaña, written the same day after reaching (Los) Sauces [primary text via search: INEHRM, "Parte oficial de la muerte del general Emiliano Zapata"; Revista Bicentenario article "El clarín tocó tres veces. Llamada de honor…"; Quadratín and UANL quotations]:
    - Zapata went in with about ten men;
    - the guard was drawn up as if to present arms;
    - the bugle sounded the honour call three times;
    - at the last note, as Zapata reached the doorway, the soldiers presenting arms fired two volleys at point-blank range;
    - "nuestro General Zapata cayó para no levantarse más" ("our General Zapata fell, never to rise again").
  - Standard wording, from memory, to be checked against the INEHRM booklet *Cómo murió el general Zapata* (inehrm.gob.mx not reachable): "El clarín tocó tres veces llamada de honor, y al apagarse la última nota, al llegar el General en Jefe al dintel de la puerta, de la manera más alevosa, más cobarde, más villana, a quemarropa, sin dar tiempo para empuñar ni las pistolas, los soldados que presentaban armas descargaron dos veces sus fusiles, y nuestro General Zapata cayó para no levantarse más."
  - [our translation] "The bugle sounded the honour call three times, and as the last note died away, as the Commander-in-Chief reached the threshold of the door, in the most treacherous, cowardly, villainous way, at point-blank range, without giving him time even to draw his pistol, the soldiers who were presenting arms fired their rifles twice, and our General Zapata fell, never to rise again."
  - The time of day (about 2 p.m.) is from memory; verify.
- **Afterwards:** the body was taken to Cuautla, photographed and displayed for 24 hours, then buried. González wanted the photographs so there would be no doubt "that the famous *jefe* of the southern region had died". Zapata's clothes were displayed outside a newspaper office facing the Alameda in Mexico City [Wikipedia-only, citing Brunk 2008 pp. 42–43].
  - Guajardo's reward: promotion and a cash prize, often given as 50,000 pesos. His own execution in 1920 after rebelling: from memory, unverified; Wikipedia has no article on him (404).
- **Why many refused to believe he was dead:**
  - Legends began "casi al día siguiente" ("almost the very next day") [press via search: El Financiero quoting historian Felipe Ávila].
  - The body was said not to be his: a double died in his place, sent because he looked alike, and he had gone away with "su compadre el árabe" ("his Arab friend") [scholarly via search: UNAM, Historia publication on Zapata].
  - The people, "incrédulo", said the body was not the general's; his chestnut As de Oros was seen in the hills [press via search: Vanguardia].
  - A 1919 newspaper (*El Demócrata*, quoted by Womack p. 328) said that "in the consciousness of the natives" Zapata "had taken on the proportions of a myth" [Wikipedia-only, citing Womack].
  - **Supporting primary find:** Zapata had already been "buried" in print five years earlier (C3).

### C2. The Plan de Ayala (28 November 1911)
- **Dating and authorship:** proclaimed 28 November 1911, three weeks after Madero took office; drafted with the schoolteacher Otilio Montaño; amended 19 June 1914 to make Zapata chief once Orozco joined Huerta [Wikipedia-only]. That it was signed at Ayoxustla, Puebla, and first printed in *Diario del Hogar* in December 1911 is from memory; verify.
- **Motto:** Wikipedia says "Reforma, Libertad, Justicia y Ley"; "Tierra y Libertad" came later.
- **Key articles, Spanish.**
  - Status: the opening of Article 6 through "a la sombra de la tiranía y de la justicia venal" is confirmed by search summaries of the SCJN (Supreme Court library) PDF "ecos-del-zapatismo… plan-de-ayala.pdf" and UNAM transcriptions. The rest is the standard text as I know it; verify word for word against the SCJN PDF or the INEHRM/FCE 2019 edition before printing.
  - Public domain: Zapata d. 1919, Montaño d. 1917.
  - **Art. 6:** "Como parte adicional del plan que invocamos, hacemos constar: que los terrenos, montes y aguas que hayan usurpado los hacendados, científicos o caciques a la sombra de la tiranía y de la justicia venal, entrarán en posesión de estos bienes inmuebles desde luego los pueblos o ciudadanos que tengan sus títulos correspondientes a esas propiedades, de las cuales han sido despojados por la mala fe de nuestros opresores, manteniendo a todo trance, con las armas en la mano, la mencionada posesión; y los usurpadores que se consideren con derecho a ellos, lo deducirán ante los tribunales especiales que se establezcan al triunfo de la Revolución."
  - **Art. 7:** "En virtud de que la inmensa mayoría de los pueblos y ciudadanos mexicanos no son más dueños que del terreno que pisan, sufriendo los horrores de la miseria sin poder mejorar en nada su condición social ni poder dedicarse a la industria o a la agricultura, por estar monopolizadas en unas cuantas manos las tierras, montes y aguas; por esta causa se expropiarán, previa indemnización, de la tercera parte de esos monopolios a los poderosos propietarios de ellas, a fin de que los pueblos y ciudadanos de México obtengan ejidos, colonias, fundos legales para pueblos o campos de sembradura o de labor…"
    - Key phrase, [our translation]: "the immense majority of Mexican villages and citizens own nothing but the ground they stand on". The Wikipedia English rendering of art. 7, "That to the pueblos there be given what in justice they deserve as to lands, timber, and water", is another translation and not a verbatim article.
  - **Art. 8:** the property of hacendados, científicos or caciques who oppose the Plan "directa o indirectamente" ("directly or indirectly") to be nationalised, with two-thirds going to war indemnities and pensions for widows and orphans [search summary confirms the phrase "que se opongan directa o indirectamente al presente Plan"].
- **"La tierra es de quien la trabaja"** ("the land belongs to whoever works it"):
  - It is not in the Plan de Ayala.
  - Attributed to Zapata in popular memory with no document found.
  - One Peruvian press piece attributes it to Teodoro Flores, father of the Flores Magón brothers, on the testimony of Ricardo/Enrique Flores Magón in Samuel Kaplan's *Peleamos contra la injusticia* (1958) [press via search; unverified].
  - Wikiquote treats it as a revolutionary slogan with a late source.
  - **Print:** "a slogan of the Revolution, later put in Zapata's mouth".
  - "Tierra y Libertad" ("Land and Liberty") was used earlier by Ricardo Flores Magón [Wikipedia-only].

### C3. The premature funeral broadside (1914): a document to print
"El entierro de Zapata" ("Zapata's Funeral"), Mexico City: Imprenta de Antonio Vanegas Arroyo, 2a. Sta. Teresa núm. 40, 1914; "PRECIO TRES CENTAVOS".
- **Picture and catalogue:** the image is a full-length Zapata with sombrero, crossed cartridge belts, rifle and sword, signed "Posada" (José Guadalupe Posada, d. 1913). LoC: "Because of these skirmishes Zapata's death was advertised prematurely in this broadside." On the verso are four songs, among them "The year of 1915" [institutional: LoC record].
- **Opening verses,** transcribed from the LoC scan; spelling as printed, damaged letters restored:
  - Spanish: "De Izúcar participaron / al Gobernador poblano / que ya Zapata el inhumano / los suyos lo sepultaron. / Las órdenes se libraron, / tal nueva por confirmar, / el cadáver de exhumar, / como de hecho lo intentaron, / mas… ni la fosa encontraron / los que fuéronlo a buscar!"
  - [our translation] "From Izúcar they sent word / to the Governor of Puebla / that the inhuman Zapata / had been buried by his own. / The orders went out / to confirm the news / and dig up the corpse, / and they really tried, / but… those who went to find it / couldn't even find the grave!"
- **Next verses:**
  - Spanish: "Tal noticia resultó / no quedar bien confirmada; / la muerte no fué aclarada / y en duda el hecho quedó. / Zapata siempre le huyó / a la tremenda pelona…"
  - [our translation] "The news turned out / not to be confirmed; / the death was never cleared up / and the matter stayed in doubt. / Zapata always ran / from that terrible bald lady [Death]…"
- **Right column:**
  - Spanish: "Haces bien en esconderte, / pues te pueden traicionar; … Un labriego impertinente / tu Judas pudiera ser."
  - [our translation] "You do well to hide, / for they could betray you; … some impertinent farmhand / might be your Judas."
  - Written five years before Chinameca.
- **Ending:**
  - Spanish: "Adiós, mi buen general, / mi soberano Zapata, / perdona la musa ingrata… recétame un buen tequila…"
  - [our translation] "Goodbye, my good general, / my sovereign Zapata, / forgive the ungrateful muse… prescribe me a good tequila…"
  - Signed "FL".
- **Copyright:** published 1914 (public domain in the US). Posada died 1913, so public domain in Mexico; the verse author "FL" is anonymous [researcher's assessment].

### C4. Myth check
- "Zapata said 'la tierra es de quien la trabaja'": unproven (C2).
- "It is better to die on your feet than live on your knees": often given as Zapata's, but no source was found this session; do not print as his [from memory: it is also attributed to Dolores Ibárruri and others].
- "He was shot by a firing squad": no. He was shot in an ambush disguised as a guard of honour.
- "Zapata survived and went to Arabia": legend; report it as what people said.
- "Plan de Ayala, 1911, returned all land to the peasants": it restored usurped lands to holders of titles, and expropriated one-third of monopolies "previa indemnización" ("with prior compensation").

### C5. Five tests
1. Two sentences: yes.
2. Physical reaction: yes. The bugle's three notes, then the volley; the 1914 rhyme's "Judas" line.
3. Beyond page one: yes. The plan, the horse, the double, the songsheet that buried him early.
4. Document to print: yes. The Plan's Article 7 and the 1914 broadside.
5. Evergreen: yes.

**Retelling:** "In April 1919 a colonel pretended to change sides, gave Zapata a horse, and invited him to a hacienda, where a guard of honour sounded the bugle three times and then shot him at point-blank range. The government photographed the body so everyone would believe it, and his people still didn't: they said a double had died and Zapata had ridden off into the hills."

### C6. Pictures (Story C), best first
1. **"Gen. Zapata & staff"**, Bain News Service glass negative, LoC.
   - Item: https://www.loc.gov/pictures/item/2014681719/
   - Largest: https://tile.loc.gov/storage-services/master/pnp/ggbain/01700/01724u.tif (37.7 MB; pixel size not read, at least 4,800 px wide by file-size arithmetic). Preview 01724v.jpg, 1,024 × 804, seen.
   - LoC: "No known restrictions on publication."
   - Date: LoC "[1911 June 4]"; LoC summary (via Flickr Commons): Hotel Coliseo, Mexico City, 24 June 1911. Dates disagree; print "June 1911".
   - What it shows (seen): Zapata seated at a small turned-leg table under a huge sombrero, hands on newspapers, marked "x" on the negative ("GEN. ZAPATA x & STAFF"). Eufemio Zapata is seated left with a wide hat, and a third seated man at right. Six men stand behind, in bowlers, caps and sombreros, beside a stair balustrade.
   - Names per LoC summary, left to right: Tirso Espinosa, Gildardo Magaña, M. Mejía, Abram Martínez, Jesús Jáuregui, Rodolfo Magaña; seated: Eufemio Zapata, Emiliano Zapata, Próculo Capistrán.
   - Big picture.
2. **"El entierro de Zapata"** broadside, 1914.
   - Item: https://www.loc.gov/pictures/item/99615921/
   - Largest: https://tile.loc.gov/storage-services/master/pnp/ppmsc/04500/04583u.tif, 3,522 × 5,240 px (downloaded, seen). Pink paper, Posada cut, verses.
   - LoC: "No known restrictions on reproduction in the U.S.; use elsewhere may be restricted by other countries' laws". Basis: 1914 publication; Posada d. 1913.
   - Verso (songs): 04584u.tif.
3. **Zapata seated, the classic portrait.** A tighter copy of the same 1911 sitting.
   - Item: https://www.loc.gov/pictures/item/89713927/
   - TIFF: https://tile.loc.gov/storage-services/master/pnp/cph/3b40000/3b43000/3b43800/3b43879u.tif, 868 × 1,536 px (downloaded, seen). One column only.
   - What it shows: the man standing at left holds a folded newspaper whose visible letters read "…OCRATA".
   - "From George Grantham Bain"; the print carries a handwritten "© Geo Amy N.Y." LoC: "No known restrictions on publication."
4. **Also checked:**
   - "Emiliano Zapata, 1879-1919" (https://www.loc.gov/pictures/item/2003670022/): the same group, film copy, TIFF 1.7 MB.
   - Bain "Emelio Zapata" [1911] (2014694879), "Zapata & his men" (2014695816), "Train wrecked by Zapata" (2014695817): all Bain, "no known restrictions" expected; not opened.
   - Rejected: 2007678774 "Zapata with horse" is a photo of Diego Rivera's Cuernavaca fresco (Rivera d. 1957).
5. **Commons** (names from wikitext, licence pages not read):
   - File:Plan_de_Ayala_(1911),_manuscrito_de_Emiliano_Zapata.tif: the manuscript. 2D 1911 document, public domain expected. Excellent if the scan is good.
   - File:El_cadáver_de_Emiliano_Zapata,_exhibido_en_Cuautla,_Morelos.jpg: the corpse, 10 April 1919. Photographer uncertain; under Mexico's life + 100 term, check. Also a matter of taste.
   - File:Emiliano_Zapata4.jpg: infobox, "Zapata in 1914".
   - File:Entrada_xochimilco.jpg: Zapata and Villa enter Xochimilco, December 1914.
   - File:Jefes_Zapatistas_en_el_restaurante_Sanborns.jpg.

---

## STORY D: Pancho Villa and the Mutual Film Corporation contract (January 1914)

### D1. What is documented
- **Contract and signing:** signed 5 January 1914 in El Paso, in Villa's absence. Eugenio Aguirre Benavides signed for Villa; the lawyer Gunther Lessing signed for Frank N. Thayer of Mutual (Harry Aitken's company). Terms: an advance of $25,000 and one-fifth of subsequent revenues. The Huertista paper *El País* accused Villa of "speculating on the blood of Mexicans" [Wikipedia-only, citing Paco Ignacio Taibo II, *Pancho Villa*, 2007, pp. 265–266].
- **Katz's account:** Friedrich Katz, Villa's biographer, found the only known copy in a Mexican archive. He told Smithsonian that the contract gave Mutual exclusive rights to film Villa's troops in battle and Villa 20 per cent of revenues, and that "there was absolutely no mention of reenactment of battle scenes or of Villa providing good lighting" [scholarly, quoted in press via search; Smithsonian article blocked].
  - Wikipedia locates the contract in the "Archivo Federico González Garza, folio 3057", Mexico City [Wikipedia-only]. That archive is held by the CEHM-Carso research centre, from memory.
- **News and film:**
  - The New York Times broke the story on 7 January 1914 [press via search]. Headline not seen.
  - The film was *The Life of General Villa* (Mutual; directed by Christy Cabanne; produced with D. W. Griffith; Raoul Walsh played young Villa and shot footage). Released 9 May 1914; mixed staged scenes with real battle footage; now lost apart from fragments and stills [Wikipedia-only, citing AFI catalogue 13638].
- **Contested terms:**
  - Advance: Wikipedia's film article says a $25,000 advance and 50% (later 20%) of profits. True West says the $25,000 is part of the legend. Taibo (via Wikipedia) says $25,000 and one-fifth.
  - Signing date: 3, 5 or 7 January in different sources.
  - **Print:** "early January 1914" and "a share of the takings (20 per cent, per Katz)".

### D2. The daylight legend: myth check
- **Claimed:**
  - Villa agreed to fight only in daylight, between set hours, to delay attacks until cameras were ready, and to re-stage battles if needed. Repeated by Wikipedia's film article ("for agreeing to let the company shoot his battles in daylight, and for re-enacting them if more footage was needed") and many popular sites.
- **Against:**
  1. Katz, who read the contract, found no such clause [scholarly via search].
  2. At Ojinaga, the first battle after the contract, the decisive assault on 10–11 January 1914 was a night attack: positions were taken in the evening, "they prepared for a night attack", and "the fight started around 6 in the evening" [Wikipedia-only, Battle of Ojinaga, citing Taibo 2007 p. 267]. A Morelia Film Festival page says Villa had promised to avoid night battles but ignored it for military reasons [press via search; unverified].
- **For, weakly:**
  - Anecdotes in Raoul Walsh's memoir *Each Man in His Time* (1974): Villa holding executions later for the light, and riding repeatedly past the camera. From memory; the memoir is in copyright; unverified.
- **Verdict:** a legend. The real contract was a business deal for exclusive film rights and a cut of the box office.

### D3. Five tests
1. Two sentences: yes.
2. Physical reaction: laughter, then a shiver (Walsh's story of corpses' gold teeth, Wikipedia-only).
3. Beyond page one: thin without the contract text. Katz's book and the Archivo González Garza copy are needed.
4. Document to print: not yet. The contract text was not seen. The Bain negative marked "© MUTUAL FILM CO." is a strong stand-in.
5. Evergreen: yes.

**Retelling:** "In January 1914 Pancho Villa sold a Hollywood company the exclusive right to film his war for a share of the box office, and the story grew that he'd promised to fight only in good light. The contract says nothing of the kind, and his next big attack came at night."

### D4. Pictures (Story D), best first
1. **"Villa"**, Bain News Service glass negative, [March 1914].
   - Item: https://www.loc.gov/pictures/item/2014695191/
   - Largest: https://tile.loc.gov/storage-services/master/pnp/ggbain/15200/15217u.tif (24.6 MB; pixel size not read, at least 4,000 px wide by file-size arithmetic). Preview 15217v.jpg, 1,024 × 752, seen.
   - What it shows (seen): Villa smiling, in a pale suit and waistcoat with watch chain and a wide-brimmed hat, in front of an adobe wall. A younger man in a belted field jacket stands at right; five or six men in hats stand at left.
   - The negative is inscribed "VILLA" and "© MUTUAL FILM CO." LoC note: "Photo copyrighted by the Mutual Film Co. who contracted with Pancho Villa to produce a silent film 'The life of General Villa'…".
   - Rights: "No known restrictions on publication"; published 1914, public domain in the US.
   - The best picture for this story.
2. **"Gen. Francisco Villa"**, Bain photographic postcard no. 604 (print from Bain negative LC-B2-3785-1).
   - Item: https://www.loc.gov/pictures/item/2013645908/
   - Largest: https://tile.loc.gov/storage-services/master/pnp/ppmsca/35100/35142u.tif (38.6 MB, about 2,870 × 4,490 if 8-bit RGB; not read). Preview seen.
   - What it shows: Villa in profile-three-quarter, in a pith helmet, dark scarf and light jacket, moustache. Caption "Gen. Francisco Villa. 604".
   - Rights: "No known restrictions on publication." Fine portrait.
3. **Soldaderas: "Insurrectos & their women, Mexico"**, Bain, [c. 1910–15].
   - Item: https://www.loc.gov/pictures/item/2014689386/
   - Largest: https://tile.loc.gov/storage-services/master/pnp/ggbain/09400/09400u.tif (24.9 MB). Preview 09400v.jpg, 1,024 × 746, seen.
   - Bain copied an earlier print; its handwritten caption reads "…xico Group of Insurrectos in Chihuahua".
   - What it shows: about twelve men in sombreros with rifles standing under bare trees; seven women in rebozos seated in front, none armed.
   - Rights: "No known restrictions on publication."
   - The women are camp companions (the original "soldaderas"), not combatants. Wikipedia uses it with the caption "Revolutionaries and their unarmed Adelitas" [Wikipedia-only].
4. **Other Bain negatives from 1914, not opened:**
   - "Villa & troops" (2014695696)
   - "Villa reviews troops" (2014695697)
   - "Villa's troops skirmishing" (2014695675)
   - "Villa, Raoul Madero" 16 Feb 1914 (2014695367)
   - "(Man accused of killing Benton) Maj. Rodolfo Fierro & Villa" (2014695604)
   - "Villa's cavalry guarding supply train" (2014696012)

   Search: https://www.loc.gov/pictures/search/?q=Villa%2C%20Pancho&co=ggbain (46 hits). Some may also carry the Mutual copyright line; check before choosing.
5. **Commons** (licence pages not read): File:Las_adelitas.jpg (soldaderas with rifles, undated); File:Elena_Arizmendi_Neutral_White_Cross.PNG (1911); File:Amelio_Robles_Ávila.jpg; File:Pancho_Villa_bandolier_crop.jpg.
   - Do not use File:Museo_Nacional_de_la_Revolución_-_Adelita.jpg: it is a photo of a 3D statue and needs its own licence.
   - The famous Casasola-archive "Adelita on the train" photo was not checked. Casasola d. 1938, so not public domain in Mexico; avoid.

---

## Blocked
- **www.loc.gov 503 "We're swamped and our servers are down"** (server overload, not the proxy). Later item JSON calls worked.
  - https://www.loc.gov/search/?q=huexotzinco+codex&fo=json (twice)
  - https://www.loc.gov/item/mss47662-2657/?fo=json (once; worked later)
  - https://www.loc.gov/resource/mss47662.mss47662-2657/?fo=json&st=gallery (would have given the names of the eight sheet files)
  - https://tile.loc.gov/image-services/iiif/service:mss:mss47662:mss47662-2657:inv1/full/pct:50/0/default.jpg (twice; replaced by the storage-services JP2 and PDF)
- **www.loc.gov Cloudflare "Just a moment" (403):**
  - https://www.loc.gov/item/mss47662-2657/manifest.json (per-sheet sizes)
  - https://www.loc.gov/exhibitions/voices-of-the-early-americas/colonial-voices/huexotzinco-codex/ (LoC essay on the codex: who, outcome, banner)
- **www.smithsonianmag.com, Cloudflare 403:** https://www.smithsonianmag.com/history/uncovering-the-truth-behind-the-myth-of-pancho-villa-movie-star-110349996/ (Katz on the contract, verbatim).
- **inehrm.gob.mx, not on the allowlist (ENOTFOUND, via WebFetch):** https://inehrm.gob.mx/work/recursos/zapata/libros/Como%20murio%20el%20general.pdf (the full Reyes Avilés report). No other Mexican hosts tried after this.
- **Other failures:**
  - collectionapi.metmuseum.org /public/collection/v1/search: 410, retired 2026-10-01; use /v1.1/search.
  - en.wikipedia "Jesús_Guajardo": 404, no article.
- **Not requested, by rule or allowlist** (each would help):
  - commons.wikimedia.org / upload.wikimedia.org: Sor Juana portraits, Plan de Ayala manuscript, Zapata corpse photo.
  - archive.org: LoC *Harkness Collection* guide 1974 (a US government work, so the Warren translations of the Huexotzinco testimony would be public domain and printable at length); Womack.
  - es.wikisource: Plan de Ayala full text.
  - bibliotecadigital.scjn.gob.mx: Plan de Ayala PDF.
  - blogs.loc.gov: Kluge 2024 essay on the codex.
  - bdh.bne.es: *Inundación castálida* 1689.

## Open questions
1. **Huexotzinco outcome:** the exact wording and date of the 1538 royal decision, and whether anything was repaid. The 1974 LoC Harkness guide (public domain) holds this and Warren's full English translation of the testimony, which would make a superb ruled box. Find it on archive.org or HathiTrust ("The Huexotzinco codex", catalog.hathitrust.org/Record/101727801).
2. **Plan de Ayala:** check Articles 6–8 word for word against the SCJN PDF before printing. Confirm the place of signing (Ayoxustla?) and the first printing.
3. **Reyes Avilés report:** exact wording, date and copyright. The author's death date is unknown, so Mexican term uncertain; a short quotation is safe.
4. **Sor Juana:**
   - The 1648 baptism and illegitimacy (Ramírez España 1947?).
   - What Calleja's 1700 Aprobación actually says about the forty examiners and the books. It is in the LoC copy of *Fama*: find the page and quote the original.
   - The disease of 1695.
   - Licence pages and sizes for the Cabrera and Miranda portraits.
5. **Villa:** the text of the Mutual contract (Katz, *The Life and Times of Pancho Villa*, 1998; CEHM-Carso). The exact signing date (3, 5 or 7 January). The NYT 7 January 1914 headline. Whether Mutual footage of Ojinaga survives.
6. **Pixel sizes still to read:** the Bain TIFFs (01724u, 15217u, 35142u, 09400u). Their IFDs are at the end of the file, so either download one whole or trust the LoC "larger" files.
7. **Editor's call:** Sor Juana's April 1695 death and Zapata's 10 April 1919 death both fall in the issue's month. Zapata's is the 108th anniversary and Sor Juana's the 332nd, so neither is round. Present them as "died in April", not as anniversaries.
