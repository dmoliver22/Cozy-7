# Issue 008 review fixes: new sources (30 December 2026)

Downloads are in /tmp/claude-0/s/504754327388/scratchpad/issue008/dl/R1/ (fca/, rhys/, gitanjali/). Every request is in dl/_requests.log.

## 1. Retail prices: Department of Consumer Affairs, Price Monitoring Division (fcainfoweb.nic.in)

**Delhi prices: not obtained.** The report form (https://fcainfoweb.nic.in/reports/report_menu_web.aspx, "Retail" / "Price report") needs a CAPTCHA (`CaptchaImage.aspx`, field `ctl00$MainContent$Captcha`). That is a bot challenge, so I did not try it.

**What is published openly:** the site's home page, https://fcainfoweb.nic.in/ (fetched 30 Dec 2026, HTTP 200), shows a dashboard headed **"All India Average Retail Price(₹/Kg) As on 29/12/2026"**. It covers all India, not Delhi. The figures below are exactly as the page gives them. The page says prices are collected "from 555 market centres spread across the country representing North, West, East, South and North-eastern regions of the country". Saved: dl/R1/fca/home.html.

| Commodity (as printed) | ₹ (heading: ₹/Kg) |
|---|---|
| Rice | 48.31 |
| Wheat | 32.91 |
| Atta (Wheat) | 38.23 |
| Gram Dal | 96.88 |
| Tur/Arhar Dal | 137.33 |
| Urad Dal | 127.63 |
| Moong Dal | 115.52 |
| Masoor Dal | 90.56 |
| Broken Rice | 35.08 |
| Groundnut Oil (Packed) | 213.05 |
| Mustard Oil (Packed) | 224.63 |
| Vanaspati (Packed) | 169.48 |
| Soya Oil (Packed) | 169.36 |
| Sunflower Oil (Packed) | 190.86 |
| Palm Oil (Packed) | 149.57 |
| Potato | 22.39 |
| Onion | 41.72 |
| Tomato | 32.02 |
| Sugar | 60.64 |
| Gur | 66.8 |
| Milk @ | 62.63 |
| Tea Loose | 275.06 |
| Salt Pack (Iodised) | 22.54 |
| *Additional Commodities:* Desi Ghee | 721.04 |

Cautions:
- **Milk is marked "@"**, and the page does not explain the mark. The only unit given is the heading's ₹/Kg. I believe the department reports milk per litre, but that is from memory and not confirmed on this page. Print it as "milk, about ₹63" without a unit only if the unit can be confirmed.
- **The "Additional Commodities" block sits under the same ₹/Kg heading, but some of its figures cannot be per kilo.** Examples: Turmeric (powder) 17.1, Black Pepper (whole) 89.91, Butter (Pasteurised) 62.19, Eggs 87.23. Their units are not stated on the page. Desi Ghee at 721.04 is plausible per kilo, but its unit is also unconfirmed. Use ghee only with that caution, or leave it out.
- Not on the list: a cup of tea, a samosa, a Metro ride, a stamp, a train ticket or a cinema ticket.

## 2. Tagore portrait: Ernest Rhys, *Rabindranath Tagore, a biographical study* (Macmillan, 1915)

- **Item:** archive.org `rabindranathtago00rhysuoft`. Its metadata: creator "Rhys, Ernest, 1859-1946"; publisher "London, MacMillan"; date 1915; 216 images; possible-copyright-status NOT_IN_COPYRIGHT; Robarts Library, University of Toronto copy. Server ia800709 (also ia600709).
- **Title page (OCR, leaf 0011):** "RABINDRANATH TAGORE / A BIOGRAPHICAL STUDY / BY / ERNEST RHYS / MACMILLAN AND CO., LIMITED / ST. MARTIN'S STREET, LONDON / 1915".
- **Frontispiece: leaf 0008.** I downloaded it at full size: dl/R1/rhys/leaf0008.jpg, 2262 × 3736 px. A 900-px view is leaf0008_view.jpg. Leaf 0007 is the blank verso.
  - **What it shows.** Tagore seated cross-legged on a rug in a drawing room, in a long dark robe, looking left out of the frame, with grey hair and a full beard. A sofa with a bolster is behind him, with a framed picture and a mantelpiece. It is a halftone, sharp and well toned.
  - **Photograph area:** about x 296–2032, y 384–2900, so about 1,736 × 2,516 px. That is about 437 DPI at 101 mm wide, and about 290 DPI at 152 mm wide.
  - **Caption on the plate, exactly:** "RABINDRANATH TAGORE. / From a photograph by John Trevor." and, bottom right, "*Frontispiece.*"
  - **List of Illustrations (OCR):** "Rabindranath Tagore. From a photograph by John Trevor . . . Frontispiece". A second Trevor photograph faces p. 60. A third, "Rabindranath Tagore (May 6, 1914). From a photograph by Johnston & Hoffmann", faces p. 158.
- **Licence check against the issue's rule** (a signed work published by 1931, and its maker dead by 1966):
  - **Published 1915:** yes, so it is public domain in the US.
  - **Maker:** "John Trevor". I could not establish who he was or when he died.
    - One search ([ourmigrationstory.org.uk](https://www.ourmigrationstory.org.uk/oms/tagore-in-london)) says photographs taken by John Trevor at William Rothenstein's Hampstead home in July 1912 came from Tagore's visit. This is a secondary source, read only as a search summary.
    - [NYPL's Photographers' Identities Catalog](https://pic.nypl.org/constituents/308843) and [Luminous-Lint](https://luminous-lint.com/app/photographer/John_B__Trevor/B/) list a "John B. Trevor, American, 1878–1956". Nothing ties him to these photographs.
  - **Verdict: CHECK, not cleared.** If the photographer is either candidate, he died by 1966 and the picture clears. But his identity rests on nothing read at source.

## 3. Tagore, *Gitanjali*: Project Gutenberg

- **Ebook #7164**, https://www.gutenberg.org/ebooks/7164 ; plain text https://www.gutenberg.org/ebooks/7164.txt.utf-8 (saved as dl/R1/gitanjali/g7164.txt). Release date December 1, 2004; most recently updated December 10, 2023. Credits: John B. Hare, Chetan Jain, Viswas G and Anand Rao.
- **Title page as the text gives it:** "Gitanjali / Song Offerings / by Rabindranath Tagore / A collection of prose translations made by the author from the original Bengali / With an introduction by W. B. YEATS", dedicated "TO WILLIAM ROTHENSTEIN". The Gutenberg text **does not state the publisher or year.**
- **Publisher and year, from archive.org's catalogue records only** (I did not view the title pages):
  - `gitanjalisongoff00tagouoft`: "Gitanjali (song offerings): a collection of prose translations made by the author from the original Bengali", London: Macmillan, 1913.
  - `gitanjalisongoff00tago_0` and `dli.ministry.25804`: London, Chiswick Press for the India Society, 1912.
- **Poem 35, exactly as in #7164.** In the source each line is its own paragraph; the soft line breaks inside lines are Gutenberg's wrapping.

> Where the mind is without fear and the head is held high;
>
> Where knowledge is free;
>
> Where the world has not been broken up into fragments by narrow domestic walls;
>
> Where words come out from the depth of truth;
>
> Where tireless striving stretches its arms towards perfection;
>
> Where the clear stream of reason has not lost its way into the dreary desert sand of dead habit;
>
> Where the mind is led forward by thee into ever-widening thought and action—
>
> Into that heaven of freedom, my Father, let my country awake.


## Pages 1 and 2, second build (read by the editor, 30 December 2026)

- **Gitanjali no. 35**, "Where the mind is without fear": Project Gutenberg #7164, https://www.gutenberg.org/cache/epub/7164/pg7164.txt, whole poem read and set as printed there. Title page: "A collection of prose translations made by the author from the original Bengali". The page gives no year for the English book, because the Gutenberg text gives none.
- **The migration.** Campbell-Johnson, *Mission with Mountbatten* (1951), pp. 200-201, diary for Sunday 21 September 1947 (OCR, read in full): "a party of sixteen left Palam airfield by the Governor-General's Dakota"; the Mountbattens, Ismay, Nehru, Patel, Amrit Kaur and others; "We flew, in fact, for over fifty miles against this stream, of refugees without reaching its source"; the Muslim convoy on the Lyallpur-Lahore road, "just over a quarter of an hour to fly from one end to the other ... at least forty-five miles long"; "Sikh and Moslem refugees were moving almost side by side in opposite directions. There was no sign of clash"; "this time there will be no return". In copyright: short quotations only.
- **Khulna.** N. K. Bose, *My Days with Gandhi*, pp. 267-268 (OCR): "a district with Hindu majority"; the workers "had hoisted the tricolour flag to celebrate the 15th of August"; Gandhi's slip: "There can be no two opinions. The Union Flag must go, Pakistan must be hoisted without demur, with joy if possible. Award is award, good or bad." We print "The flag" for "The Union Flag", outside the quotation marks, because a British reader takes "Union Flag" for the Union Jack.
- **The awards.** Menon 1957: East Punjab "thirteen districts ... About thirty-eight percent of the area and forty-five percent of the population"; West Punjab "about sixty-two percent of the area and fifty-five percent of the population"; West Bengal "thirty-six percent of the area and thirty-five percent of the population". The map draws today's states (Natural Earth admin-1), and says so. The red line stops at the Sulemanki headworks and is grey along Cooch Behar: from general knowledge of the award's annexures, not read at source; the caption claims nothing about either end.
- **The flag** is not drawn (G section 2): the pole in the crowd picture runs out of the top of the frame.

## Rework after the second review (30 December 2026)

- **Page 9, sunrise on 15 August.** Our own calculation, Indian Standard Time: eastern tip 4.30, New Delhi 5.50, western tip 6.33 (corrected after the third review: 6.32.9 had been cut to 6.32). The difference between the tips, two hours and three minutes, is the answer to quiz question 13.
- **Page 9, garden time.** The one-hour-ahead clock of the Assam tea gardens was found by search, not read at a primary source. The page prints it hedged ("many have long kept").
- **Page 14, the eclipse of 2 August 2027.** Our own calculation: not visible at Itanagar, Dibrugarh or the eastern tip. The page says "most of India, though not in the far north-east".
- **Page 7, Adalaj.** The section is drawn with 35 feet from stair to stair at the landing, and the well measured at 53 feet to the frieze.
- **Page 10, the opening.** Burrard 1907, p. 20: "the chief computer ... informed the Superintendent, Sir Andrew Waugh, that a peak designated XV had been found from the computations to be higher than any other hitherto measured in the world". Nobody is named as finding it, and no scene is described. The nearest of the six towers was 108 miles away (Janjpati, 108.4).

## Rework after the third review (30 December 2026)

- **Page 14, what a day's pay buys.** Ain-i-Akbari vol. I (Blochmann, 1873), read from page images:
  - p. 225, Ain 87, on the building works: "A labourer employed for the day, 2 d."
  - pp. 62-64, average prices in dáms per man: onions 6, wheat 12, coarse wheat flour 15, mung dal 18, the cheapest rice named 20, oil 80, white sugar 128. No potato, tomato or chilli is among the vegetables and spices.
  - The man is taken as about 25 kg: 40 sérs at about 609 g is 24.4 kg, and Hobson-Jobson (MAUND) quotes Hawkins, 1610, "every maune is five and fiftie pound weight".
  - Then = 2 dáms divided by the price of a man, times 25 kg. Now = ₹710 (Delhi, unskilled, from 1 April 2025) divided by the government's average shop price of 29 December 2026 (V4).
  - The emperor's Sukhdás rice, at 100 dáms, is not used: it was set against ordinary shop rice in the earlier table, which was wrong.
- **Page 9, garden time.** Two search results only (timeanddate.com; ibtimes.com), neither a primary source. The page says "By a custom said to go back to the British planters".
- **Pages 8 and 9, the northern line.** Beyond Chalunka the line is drawn in short dashes with its own row in the key, because the agreed words of 1949 stop there ("thence north to the glaciers").
- **Page 2, the flagpole.** Campbell-Johnson has Mountbatten unable to reach it for the crowd; the label now says so, since the flag itself is not drawn.
