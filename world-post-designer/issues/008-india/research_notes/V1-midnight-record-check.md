# Issue 008 India, checking round: V1. The midnight record (CAD, 14–15 August 1947), the 1997 Lok Sabha reprint, and Tagore and the 1992 copyright term

**Tags used here**
- [page image seen]: I read the words on a page image (the PDF page rendered with pdftoppm, cropped and zoomed with PIL where noted).
- [read at source: OCR]: I read archive.org's OCR text of the document itself. I did not see the page image.
- [not settled: why].
- [inference] and [from memory] mark my own reasoning or unchecked background.

Checker V1. Downloads (untrusted data): /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V1/ (request log: _requests.log). Scripts: /tmp/claude-0/s/504754327388/scratchpad/issue008/scripts/V1_get.sh, V1_meta.py, V1_crop.py, V1_pre.py.

## Method and limits

**eparlib.sansad.in could not be reached.** Six attempts over 16 minutes all failed the same way. The proxy accepted the CONNECT ("HTTP/1.1 200 Connection Established"), then the tunnel closed: curl error 35, "Recv failure: Connection reset by peer"; [agent-proxy] said: "eparlib.sansad.in:443 — ws_closed_mid_exchange (the tunnel to the egress proxy closed before the exchange completed)". This was not a policy refusal. The far end could not be reached from the egress, perhaps because of a geo-block. I stopped after the sixth attempt and did not try WebFetch or mirrors to get round it. So **the two CAD PDFs (14 and 15 August) were not read**, and neither were the repository's item pages.

**What I read instead (all on allowed hosts):**
- **W3: the 1997 Lok Sabha commemorative reprint**, *50th Anniversary of Independence: Proceedings of The Constituent Assembly of India, 14-15 August 1947* (© 1997 Lok Sabha Secretariat; printed by Jainco Art India). It is the same document as the eparlib bitstream 58695. I read the archive.org mirror `eparlib.nic.in.58695`, whose storage server ia801502 is on the allowed list: https://ia801502.us.archive.org/6/items/eparlib.nic.in.58695/50th_Anniversary_Independence_Proccedings_Constituent_Assembly.pdf (50 pages, 4.6 MB, a 600 dpi scan). I rendered every page at 150 dpi (/tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V1/r1997img/p-NN.png) and **read the page images**. Printed page = PDF page − 3.
  - **Limit:** this is a **new typesetting made in 1997**, not a facsimile of the 1947 or 2014 pages. Its editors corrected several misprints (listed below) and in one place dropped a phrase.
  - **Limit:** **printed page 1 is missing from the scan.** PDF p. 4 is the Preface; PDF p. 5 is printed p. 2. So the 11 p.m. opening and the Vande Mataram item cannot be seen in W3.
  - PDF pp. 17–18 (printed pp. 14–15) are oversized scans cropped by the page box. I took the full images out with pdfimages (/tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V1/r1997raw/x-000.png, x-001.png) and read them whole.
- **W1: the 2014 Lok Sabha "Sixth Reprint"**, the edition that the eparlib PDFs carry. I did not download it again: I used A's OCR of archive.org `eparlib.nic.in.762942` (/tmp/claude-0/s/504754327388/scratchpad/issue008/dl-A/t_762942.txt) and the Issue 007 OCR of book 1 (/tmp/claude-0/s/504754327388/scratchpad/issue007/dl/P16/cad1.txt). Its page images are on ia903206/ia803206 and ia903108/ia803108, which are not allowed. [read at source: OCR]
- **W2: Parliament's electronic text**, "CONSTITUENT ASSEMBLY OF INDIA DEBATES (PROCEEDINGS) VOLUME V", in a full-set scan uploaded to archive.org in 2012 (`ConstituentAssemblyDebates9thDecember1946-24thJanuary1950`, ABBYY OCR). I read its OCR through archive.org/stream (https://archive.org/stream/ConstituentAssemblyDebates9thDecember1946-24thJanuary1950/ConstituentAssemblyDebates9thDecember1946-24thJanuary1950_djvu.txt). The download stopped at 26 MB but includes vol. V. Its page images are on ia903107/ia803107, which are not allowed. [read at source: OCR]
- The Hindi edition of 15 August 1947 (`eparlib.nic.in.763291`), and four 1991–92 parliamentary items on the copyright bill: OCR via archive.org/stream. Their page-image servers (ia801408, which is banned; ia800909, ia800905, ia800908 and ia801008, which are not on the list) were not requested.

**Requests: 27** (6 to eparlib.sansad.in, all failed; 21 to archive.org and ia801502, all HTTP 200, one cut off by my own 180 s timeout after 26 MB). No 429s and no bot pages.

**How to read the comparisons below.** Where W1, W2 and W3 agree, the wording is secure: two independent OCRs plus a page image of Parliament's own 1997 edition. Where they differ, I give each reading. The 1947 original was not seen in any form.

---

## Q1. The record of 14 and 15 August 1947, checked against the page

**Question as asked:** fetch the CAD PDFs for 14 and 15 August 1947 from eparlib.sansad.in, render and read the pages, and check every quotation in ledger A word for word with page numbers. That covers Nehru's Hindustani words as translated (and if Hindustani is printed, in what script), the "tryst" paragraph, "half a minute to 12", the three pledge wordings, who sang what, the order of the sitting, the 11 p.m. start, the motion on the Governor-General, Hansa Mehta's flag, and any time stamps.

**Answer: partly settled.** The eparlib PDFs were unreachable (see Method). Every item except the 11 p.m. opening is now confirmed on page images of the 1997 Lok Sabha reprint (W3) and compared word by word with the two OCRs (W1, W2). Page references: W1 = 2014 reprint, CAD vol. V (14 August = pp. 1–11; 15 August = pp. 13–23); W3 = 1997 reprint (14 August = pp. 1–20; 15 August = pp. 21–38).

### 1.1 The 11 p.m. start and Vande Mataram
- W1 p. 1: "The Fifth Session of the Constituent Assembly of India commenced in the Constitution Hall, New Delhi, at Eleven p.m., Mr. President (The Honourable Dr. Rajendra Prasad) in the Chair." W2 has "at Eleven P. M.". [read at source: OCR, two editions agree]
- W1 p. 1: "Mr. President: The first item on the Agenda is the singing of the first verse of VANDE MATARAM. We will listen to it all standing. Shrimati Sucheta Kripalani (U.P.: General) sang the first verse of the VANDE MATARAM song." W2 agrees (its OCR misreads the last word as "sang"). [read at source: OCR]
- **[not settled on a page image]**: W3 printed p. 1 is missing from the scan. Two OCRs of two different editions agree, so print it.

### 1.2 The President's address, and the record's language note
- W1 p. 1: "(Mr. President then delivered his address in Hindustani the full text of which is published in the Hindustani edition of the Debates.)" An English text follows and is **not** marked as a translation. [OCR]
- W3 pp. 2–3 [page image seen]: "The country, which was made by God and Nature to be one, stands divided today. Separation from near and dear ones, even from strangers after some association, is always painful. I would be untrue to myself if I did not at this moment confess to a sense of sorrow at this separation." And: "They should not give way to panic but should stick to their hearths and homes". Both are as in ledger A.
  - One W3 variant: "slough of despondency and despair"; W1 has "slough of despond and despair".
- W3 p. 4 [page image seen]: "After this I propose that we all stand in silence to honour the memory of those who have died in the struggle for freedom in India and elsewhere." / "(The Assembly stood in silence for two minutes.)"

### 1.3 Nehru's Hindustani words, as the record gives them
- **The English record prints no Hindustani**, only an English translation. In W1 (p. 3) it is bracketed "*[ … ]*" with the footnote "*[ ]*English translation of Hindustani speech." [OCR]. W3 (p. 4) has the asterisk and the footnote "*English translation of Hindustani speech." [page image seen].
- **The Hindustani text was printed in a separate "Hindustani edition"** (the record's own words, above). The 14 August number of that edition is not on archive.org (searched: only `eparlib.nic.in.763291`, 15 August, exists).
- **Its script is Devanagari.** The 15 August number calls itself "भारतीय विधान-परिषद् के वाद-विवाद की सरकारी रिपोर्ट (हिन्दी संस्करण)", "Official Report of the Debates of the Indian Constituent Assembly (Hindi edition)" [our translation], "संख्या 2" (No. 2). Its footnote reads "* चिह्न का अर्थ है कि यह अंग्रेजी वक्तृता का हिन्दी रूपान्तर है" ("the * mark means this is a Hindi rendering of an English speech" [our translation]). It glosses Urdu words in brackets, for example "(खलक की बहबूदी)". [read at source: OCR, https://archive.org/stream/eparlib.nic.in.763291/cad_15-08-1947_hindi_djvu.txt; page images on banned ia801408 not seen]. **So Nehru's Hindustani words of 14 August were not seen in any script.**
- **The translation as printed**, W3 p. 4 [page image seen], W1 p. 3 [OCR], same words:
  > "*Mr. President, many years ago we had made a tryst with destiny itself. We had taken a pledge, a vow. Now the time has come to redeem it. But perhaps the pledge has not yet been redeemed fully though stages have been reached in that direction. … We have finished one phase, and for that rejoicings are going on today. Our hearts are full of joy and some pride and satisfaction. But we know that there is no rejoicing in the whole of the country. There is enough of grief in our hearts. Not far from Delhi, big cities are ablaze and its heat is reaching us here. Our happiness cannot be complete."
  - Variants: W3 has "though stages"; W1 and W2 have "through stages", probably a misprint. W3 "people who have suffered terribly" vs W1/W2 "suffered a terribly". W3 "After all, India is now free" vs W1/W2 "India, is now free".
- **New point:** the Hindustani speech, as translated, opens with "a tryst with destiny" too. So Nehru used the phrase twice that night, first in Hindustani and then in English.
- The translated part ends with "I shall read out in English this resolution which I am now putting before you" (W1 p. 4, closing "]*"; W3 p. 6, without a bracket). That sentence was spoken in Hindustani.

### 1.4 The "tryst with destiny" paragraph
W3 p. 6 [page image seen]. W1 p. 4 and W2 have the same words [OCR]:
> "Long years ago we made a tryst with destiny, and now the time comes when we shall redeem our pledge, not wholly or in full measure, but very substantially. At the stroke of the midnight hour, when the world sleeps, India will awake to life and freedom. A moment comes, which comes but rarely in history, when we step out from the old to the new, when an age ends, and when the soul of a nation, long suppressed, finds utterance. It is fitting that at this solemn moment we take the pledge of dedication to the service of India and her people and to the still larger cause of humanity."
- Later in the speech, W3 p. 6 reads "to the greater triumphs and achievements"; W1 and W2 read "trumphs", a misprint in that text. W3 p. 7 reads "Peace has been said to be indivisible; so is freedom"; W1 has a comma.
- W3's Foreword (Speaker P. A. Sangma) also quotes "'not wholly or in full measure, but very substantially'".
- Ledger A is right.

### 1.5 Nehru's resolution (pledge wording 1)
W3 pp. 7–8 [page image seen]:
> "That it be resolved that : (1) After the last stroke of midnight, all members of the Constituent Assembly present on this occasion, do take the following pledge : 'At this solemn moment when the people of India, through suffering and sacrifice, have secured freedom, I ……………………, a member of the Constituent Assembly of India, do dedicate myself in all humility to the service of India and her people to the end that this ancient land attain her rightful place in the world and make her full and willing contribution to the promotion of world peace and the welfare of mankind;' (2) Members who are not present on this occasion do take the pledge (with such verbal changes as the President may prescribe) at the time they next attend a session of the Assembly." (Loud applause)
- Same as W1 p. 5 except punctuation, and W1's capital "Member".

### 1.6 Khaliquzzaman and Radhakrishnan
- W3 p. 8: "Chaudhari Khaliquzzaman (United Provinces: Muslim) : *[Mr. President, after midnight today a great revolution is to take place in the history of India; …", also marked "*English translation of Hindustani speech." [page image seen]
- Radhakrishnan, W3 pp. 9–14 [page image seen]:
  - "History and legend will grow round this day." (p. 9)
  - "Now that India is divided, it is our duty not to indulge in words of anger. They lead us nowhere. We must avoid passion. Passion and wisdom never go together. The body politic may be divided but the body historic lives on. (Hear, hear)" (p. 12)
  - "From tomorrow morning—from midnight today—we cannot throw the blame on the Britisher." (p. 12). **W1 p. 8 and W2 both read "form midnight".**
  - Last line (W3 p. 14, zoomed; /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V1/r1997raw/p17_zoom.png): "So in a mood of humility, in a spirit of dedication, let us take this pledge as soon as the clock strikes 12." **W1 p. 9 reads "noon" and W2 reads "Noon".** So the old text carried the misprint "noon", and Parliament's 1997 edition prints "soon".

### 1.7 The President puts the resolution (pledge wording 2): the three editions disagree
- **W3 p. 15** [page image seen; full scan /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V1/r1997raw/p18_full.png]:
  > "'At this solemn moment when the people of India through suffering and sacrifice, have secured freedom I,.................., a member of the Constituent Assembly of India, do dedicate myself in all humility to the service of India and her people to the end that this ancient land attain her rightful and honoured place in the world …'"

  Two typesetting slips on the same page: "After the last stoke of midnight" (p. 14) and "as the President many prescribe".
- **W1 p. 9 [OCR] and W2 [OCR]**: "… have secured freedom and become masters of their own destiny, I …, a member …, … her rightful and honoured place …".
- **Verdict [not settled on a 1947 page]:** two of three editions have "and become masters of their own destiny". W3 lacks both the phrase and the comma before "I". That looks like a typesetter's eye-skip in 1997 [inference]. **Keep ledger A's reading, marked "as printed in the 2014 reprint".**
- All three agree on "rightful and honoured place", which is not in Nehru's motion.

### 1.8 Kamath, the vote, and "half a minute to 12"
W3 p. 15 [page image seen]; W1 p. 9 [OCR] has the same words, with "Mr. H. V. Kamath" for "Shri H.V. Kamath":
> "Shri H.V. Kamath (C.P. & Berar : General) : Mr. President, there are two amendments standing in my name, but since you have invoked the holy name of God in your address and incorporated the spirit of it in the pledge by modifying it slightly in the form in which it has come before us, and above all, since the zero hour is fast approaching, I do not propose to move my amendments.
> Mr. President : Thank you. I will put the Resolution to vote. Members will please express their assent by saying 'Aye'.
> The motion was adopted.
> Mr. President : We have just resolved that as the clock strikes 12, we shall take the pledge. In taking the pledge, I shall read it out sentence by sentence in our own language first and I shall expect those members who know that language to repeat it sentence by sentence. Then I will read it out also sentence by sentence in English and I shall expect the members to repeat it sentence by sentence. Members will please stand when the pledge is taken, but other visitors will remain seated. It is just half a minute to 12. I am expecting the clock to strike 12."
- **The printed promise ("It is just half a minute to 12.") is confirmed on a page image.**

### 1.9 The pledge as taken at midnight (pledge wording 3)
W3 p. 16, set in italics [page image seen]; W1 pp. 9–10 and W2 have the same words [OCR]:
> "As the clock struck twelve (mid-night), Mr. President and all the Members stood up and took the pledge as below. Mr. President reading it out sentence by sentence and the Members repeating it after him in Hindustani and in English.
> "At this solemn moment when the people of India, through suffering and sacrifice, have secured freedom, I, ……, a member of the Constituent Assembly of India, do dedicate myself in all humility to the service of India and her people to the end that this ancient land attain her rightful and honoured place in the world and make her full and willing contribution to the promotion of world peace and the welfare of mankind.""
- **No edition has "masters of their own destiny" in the pledge actually taken.** The midnight wording is secure. Ledger A's §4 text is right.

### 1.10 The motion on the Governor-General
W3 p. 16 [page image seen]; W1 p. 10 [OCR] agrees:
> "INTIMATION TO THE VICEROY ABOUT THE ASSUMPTION OF POWER BY THE CONSTITUENT ASSEMBLY AND THE ASSEMBLY'S ENDORSEMENT OF LORD MOUNTBATTEN'S APPOINTMENT AS GOVERNOR-GENERAL OF INDIA. Mr. President : I propose that it should be intimated to the Viceroy that— (1) the Constituent Assembly of India has assumed power for the governance of India, and (2) the Constituent Assembly of India has endorsed the recommendation that Lord Mountbatten be Governor-General of India from the 15th August 1947 and that this message be conveyed forthwith to Lord Mountbatten by the President and Pandit Jawaharlal Nehru. (Cheers) I take it the House approves it. The motion was adopted."
- It was the President's own proposal, adopted without a vote being recorded.

### 1.11 Hansa Mehta's flag
- **It belongs to the 14 August sitting**, after the midnight pledge and the message to the Viceroy, so in the first minutes of 15 August by the clock. **It is not in the 10 a.m. sitting of 15 August.** W3 pp. 16–17 [page image seen]; W1 p. 10 [OCR]:
  > "Mr. President : Shrimati Hansa Mehta will now present the National Flag on behalf of the women of India. (Cheers)
  > Mrs. Hansa Mehta (Bombay : General) : Mr. President, Sir, in the absence of Shrimati Sarojini Naidu, it is my proud privilege, on behalf of the women of India, to present this flag to the Nation through you. I have a list* here of nearly a hundred prominent women of all communities … It is in the fitness of things that this first flag that will fly over this august House should be a gift from the women of India. (Cheers) … May this flag be the symbol of that great India and may it ever fly high and serve as a light in the gloom that threatens the world today."
- W1 and W2 read "absense" and "bloom"; W3 has "absence" and "gloom".
- **The list** has 74 names (W3 pp. 17–19 [page image seen]), as in ledger A. Among them: "6. Sucheta Kripalani", "61. Margaret Cousins", "62. Kamaladevi", "68. Indira Gandhi", "71. Padmaja Naidu", "74. Lajjavati Devi".

### 1.12 Who sang what
- **Vande Mataram:** first verse only, by "Shrimati Sucheta Kripalani (U.P.: General)" (W1 p. 1 [OCR]; see 1.1).
- **The later songs**, W3 p. 20 [page image seen]:
  > "Mr. President : I have, in anticipation of the consent of the House, accepted with thanks a poem composed by His Excellency Dr. Chia Luen Lo, the Chinese Ambassador in India, on this occasion.
  > SINGING OF NATIONAL SONGS
  > Mr. President : The next item is the singing of the first few lines of Sare Jahan se Achchha Hindustan Hamara* and the first verse of Jana gana mana Adhinayaka Jaya He.**
  > (Shrimati Sucheta Kripalani sang the first few lines of Sare Jahan Se Achchha Hindustan Hamara and the first verse of Jana gana mana Adhinayaka Jaya He.)
  > Mr. President : The House will now adjourn for a few hours, till Ten of the Clock.
  > The Assembly then adjourned till Ten of the Clock on Friday, the 15th August 1947."
  - The footnotes "*For text, see Annexure II" and "**For text, see Annexure III" are the 1997 editors' additions.
  - W1 p. 11 spells "Achcha" and "Janaganamana" and has the same words.
- **The record names only Sucheta Kripalani.** But W3's photograph on p. 43, captioned "Singing of the National Anthem (Jana, Gana Mana....) at the Midnight Session of the Constituent Assembly", shows **two women in white saris singing side by side at the microphones** [page image seen, zoomed: /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V1/r1997raw/ph46_singers.png].
  - This fits The Tribune's second singer (ledger A §1). I cannot identify either woman from the picture.
  - Note that the 1997 caption calls the song "the National Anthem"; the 1947 record says "National Songs".

### 1.13 The order of the sitting, and time stamps
- **Order:** confirmed on page images for items 2–14 of ledger A §2 (W3 pp. 2–20), and from OCR for item 1. The order is exactly as A gives it:
  Vande Mataram → President's address → two minutes' silence → Nehru (Hindustani, then English, then the resolution) → Khaliquzzaman → Radhakrishnan → President reads the resolution → Kamath withdraws → "Aye", adopted → President's instructions and "half a minute to 12" → midnight pledge → message to the Viceroy → Hansa Mehta's flag and the list → Chia Luen Lo's poem → Sare Jahan and Jana Gana Mana → adjourned.
- **Time stamps in the record:**
  - "at Eleven p.m." (start);
  - "It is just half a minute to 12";
  - "As the clock struck twelve (mid-night)";
  - "adjourn for a few hours, till Ten of the Clock".
  - **No other times**: nothing on when Nehru or anyone else spoke.
  - On 15 August: "at Ten of the Clock" (W3 p. 21) and "adjourned till 10 of the Clock on Wednesday, the 20th August 1947" (W3 p. 38).
- **No conch, broadcast or radio appears** in the record of either day (W1, W2 and the Hindi edition searched; W3 read).

### 1.14 The sitting of 15 August (CAD V pp. 13–23; W3 pp. 21–38)
- **Opening**, W3 p. 21 [page image seen]: "The Constituent Assembly of India met in the Constitution Hall, New Delhi, at Ten of the Clock. Mr. President (The Honourable Dr. Rajendra Prasad) entered the Hall along with their Excellencies Lord Mountbatten, Governor-General of India, and Lady Mountbatten."
- **Messages read** (W3 pp. 21–24, headings), in order:
  1. Prime Minister of the United Kingdom;
  2. Archbishop of Canterbury;
  3. Generalisimo Chiang Kai-shek;
  4. Prime Minister of Canada;
  5. Prime Minister of Australia;
  6. **"President of the Executive Yuan, Nanking"**;
  7. "Dr. Soedarsono on behalf of the Republic of Indonesia";
  8. **"His Majesty's Minister in Nepal"**;
  9. "Prime Minister and Acting Minister of Foreign Affairs, Oslo".
  - Then the King's message, read by Mountbatten.
- **Mountbatten** [page image seen]:
  - "the partition of a sub-continent of 400 million inhabitants and the transfer of power to two independent governments in less than two and a half months" (p. 26);
  - "the pain of division has shorn today's events of some of its joy" (p. 26);
  - "I propose to ask to be released in April." (p. 28);
  - "In fact, it was on this very day two years ago that I was with that great friend of India, Mr. Attlee in his Cabinet Room when the news came through that Japan had surrendered." (p. 29);
  - "We miss his presence here today, and would have him know how much he is in our thoughts." (p. 30).
- **"ADDITIONAL MESSAGES"** (pp. 31–32):
  - French Foreign Minister "Mons. Georges Bidault";
  - "11. Message from the President of the United States of America", transmitted "August 15, 1947" and signed **"HENRY T. GRADY."**. All three editions print "T." (W1 [OCR], W2 [OCR], W3 [page image]). The ambassador was Henry F. Grady [from memory], so this is a misprint in the record.
- **Hoisting**, W3 p. 38 [page image seen]; W1 p. 23 [OCR] and the Hindi edition ("(तोप की आवाज सुनाई …)") agree:
  > "HOISTING OF THE NATIONAL FLAG. Mr. President: His Excellency will now give the signal for hoisting the Flag. (The sound of a gun being fired was heard.) H.E. The Governor-General: That is the signal for hoisting the flag over this roof. Mr. President: The House now stands adjourned till 10 of the clock on the 20th. Honourable Members: Mahatma Gandhi ki jai. Mahatma Gandhi ki jai. Pandit Jawaharlal Nehru ki jai. Lord Mountbatten ki jai."

### Corrections to round one (Q1)
- **Corrects A-midnight-1947.md** §4: "masters of their own destiny" is in the President's reading in the 2014 reprint and the electronic text, but **not in Parliament's 1997 edition** (page image, p. 15). Mark it "2014 reprint". The midnight wording is identical in all three editions.
- **Corrects A-midnight-1947.md** §2 item 6 and §6: Radhakrishnan's "noon" is printed "soon" in the 1997 edition, and "form midnight" is printed "from midnight". Quote the 1997 readings, or W1 with [sic].
- **Corrects A-midnight-1947.md** §3 and §6: Nehru's Hindustani part, as translated, also begins "many years ago we had made a tryst with destiny itself"; the phrase occurs twice. The record prints no Hindustani: the Hindustani edition, which is in Devanagari, is separate and the 14 August number was not found.
- **Corrects A-midnight-1947.md** Story 2 §1:
  - the messages also included one from the "President of the Executive Yuan, Nanking";
  - the Nepal message was from "His Majesty's Minister in Nepal", that is the British envoy [inference], not Nepal's government;
  - the record prints "HENRY T. GRADY".
- **Adds to A-midnight-1947.md** §1 and §9: two women sing in the 1997 edition's photograph of Jana Gana Mana at midnight. The record names only Sucheta Kripalani.
- **Confirms A-midnight-1947.md:**
  - the 11 p.m. start (OCR only);
  - "half a minute to 12" and the President's full words;
  - the midnight pledge;
  - who sang what;
  - the order of the sitting;
  - the Governor-General motion;
  - Hansa Mehta in the 14 August sitting;
  - no times other than 11 p.m., the half minute, midnight and the adjournments.
- **For the editor:** Hansa Mehta's flag was presented in the night sitting of 14 August, not "on 15 August". On 15 August the flag item is the gun signal for hoisting the flag over the roof.

---

## Q2. Does Parliament's 1997 commemorative reprint say anything about a broadcast, a recording or a conch?

**Question as asked:** read the front matter and any notes of https://eparlib.sansad.in/bitstream/123456789/58695/1/50th_Anniversary_Independence_Proccedings_Constituent_Assembly.pdf for a broadcast, a recording or a conch.

**Answer: no, in words; there is one clue in a photograph.** [page image seen] Read on the archive.org mirror (ia801502), since eparlib.sansad.in failed.

- **Front matter:**
  - PDF p. 1: the cover: "50th Anniversary of Independence / Proceedings of The Constituent Assembly of India / 14-15 August 1947".
  - PDF p. 2: "©1997, LOK SABHA SECRETARIAT. Published under Rule 382 of the Rules of Procedure and Conduct of Business in the Lok Sabha (Eighth Edition) and Printed at Jainco Art India, New Delhi-110 005."
  - PDF p. 3: the Foreword (P. A. Sangma, Speaker, "14-15 August 1997").
  - PDF p. 4: the Preface (S. Gopalan, Secretary-General). It says: "This publication incorporates the proceedings of the midnight session of 14-15 August 1947 and also the sitting of 15th August 1947. The texts of the Jana gana mana, Vande Mataram and Sare jahan se achcha have been included as Appendices. A few select photographs capturing some historic moments of 14-15 August 1947 also find place here."
  - **Neither the Foreword nor the Preface mentions a broadcast, a recording, radio or a conch.**
- **Notes:** the only notes in the book are:
  - "*English translation of Hindustani speech" (pp. 4, 8, 30, 31);
  - the asterisk on the Flag Committee list;
  - "For text, see Annexure II / III" (p. 20).
  - A search of the whole text layer for broadcast, record, conch, shankh, radio and relay found only "inscribed in the records of the Assembly" (p. 31, about the French message).
- **Annexures** (pp. 39–41): the full transliterated texts of Vande Mataram, "Sare Jahan Se Achchha, Tarana-I-Hindi" and Jana Gana Mana. These are 1997 additions. The record says only the first verse / first lines were sung.
- **Photographs** (pp. 42–46, nine captioned 1947 photographs). Looked at in full; zoomed where stated.
  - **p. 42, "Pt. Jawaharlal Nehru addressing the Midnight Session":** the nearer microphone at the lectern carries a badge reading **"AIR"** (zoomed ×3: /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V1/r1997raw/ph45_mic3.png). This is All India Radio's mark, so **an All India Radio microphone was at the lectern.** It shows that All India Radio was in the hall. It does not show whether the sound went out live or was recorded.
  - p. 42 top, "Address by the President … at the Midnight Session": four or more microphones on stands at the President's desk.
  - p. 43, Radhakrishnan at a lectern with microphones; and the two women singing (Q1 §1.12).
  - p. 44: "Smt. Ammu Swaminathan and Shri G.V. Mavalankar seated in front row" and "A view of the distinguished gathering".
  - p. 45: "Another view of the dignitaries" and "Address by the Governor-General … Lord Mountbatten at the Independence Day Session … 15 August, 1947".
  - p. 46, printed upside down in the scan: "Lord Mountbatten, Pt. Jawaharlal Nehru and Dr. Rajendra Prasad in a pleasant interlude at the Independence Day Session …, 15 August, 1947".
- **Adds to A-midnight-1947.md** §8: print "All India Radio's microphones were at the lectern", citing Lok Sabha Secretariat 1997, p. 42. Still do not print "broadcast live". §9, the conch: no support in the record or in the 1997 edition.

---

## Q3. Tagore and the 1992 copyright term

**Question as asked:** find the Rajya Sabha debate of 17 March 1992 (G: …/10_III_17031992_p488_p508_t276.pdf) and/or the Lok Sabha debate on the Copyright (Amendment) Bill 1992. Did members say the extension from 50 to 60 years was made for Tagore's works? Quote exactly with page numbers, and give the ordinance's date (28 December 1991?) if stated.

**Answer: settled. Yes.** Members of both Houses and the Minister himself said the extension was made because Tagore's copyright was about to expire. [read at source: OCR] All four items are archive.org mirrors of the Parliament Digital Library. Their page images are on servers not on the list, and eparlib.sansad.in failed, so **no page image was seen**. Column and page numbers come from the OCR's running heads. OCR slips are shown in [square brackets].

### 3.1 The 17 March 1992 debate was in the LOK SABHA, not the Rajya Sabha
- **Source:** file "10_III_17031992_p488_p508_t276.pdf" is a Lok Sabha file: 10th Lok Sabha, 3rd session. eparlib handle 123456789/10176, titled "Statutory Resolution Re. Disapproval of the Copyright (Amendment) Ordinance, 1991 and Copyright (Amendment) Bill (17-Mar-1992)". Read at https://archive.org/stream/eparlib.nic.in.10176/10_III_17031992_p488_p508_t276_djvu.txt (Lok Sabha Debates, 17 March 1992 = Phalguna 27, 1913 (Saka), cols. 960–1000).
- **The ordinance's date** (cols. 960–961; the motion of Shri Girdhari Lal Bhargava, Jaipur):
  > "That this House disapproves of the Copyright (Amendment) Ordinance, 1991 (Ordinance No. 9 of 1991) promulgated by the president on the 28th December, 1991".

  The Speaker repeats it at col. 962 ("promulgated by the President on the 28th December, 1991"). **28 December 1991 is confirmed.**
- **Bhargava** (col. 961; "[Translation]" from Hindi in the record):
  > "Actually the point was to extend the time of reprint of the books written by Shri Rabindra Nath Tagore and that is why an amendment was brought forward. … When he saw that there was a repeated demand by the committee of Shanti Niketan, an institution set up by Shri Rabindra Nath Tagore himself, to bring an amendment to enable them to continue to publish Shri Tagore's works, he brought this amendment. Others also made a similar demand. It is not an ordinary matter. Since the time was due to expire in December, 1991, this ordinance was promulgated."
- **The Minister of Human Resource Development, Shri Arjun Singh** (col. 962–963, in English):
  > "this had to be done by an Ordinance because the Copyright Act expired on 31.12.1991. The extension that we have given for ten years is actually a means; … This is not only for Guru Tagore's works; [OCR "0:"] of course, Guru's works are a class by themselves. It was considered an appropriate therefore to extend this for another ten years."
- **Shri Bijoy Krishna Handique** (Jorhat; col. 963, English):
  > "Though, originally, the intention was to accord extended protection to Gurudev Rabindranath's works in view of their national importance, legally, it is essential to extend the term of Copyright, generally, even to protect Gurudev Rabindranath's works."
- **Shrimati Malini Bhattacharya** (Jadavpur; cols. 968–969; footnote: "Translation of the speech originally delivered in Bengali"):
  > "the period of copyright has been extended from 50 to 60 years. … In the three objective stated by the Government, the case of Rabindra Nath has been referred to. After Rabindra Nath's death, the copyright of his works was given to Vishwa Bharati. As per rule, the copyright would have expired in December, 1991."

  And: "Originally the govt. sought to amend the copyright act because the copyright of Rabindra Nath was going to expire."
- **Prof. K. V. Thomas** (Ernakulam; col. 972, English):
  > "As it is specially noted in the Statement of Objects and Reasons of this Bill, one of the primary aims of this amendment is to protect the copyright of Gurudev Tagoreji's works for 10 more years."
- **Bhargava again** (col. 986, translation):
  > "the copyright of Tagore's works should be extended, it was opposed by Satayajit [sic] Ray and Mrinal Sen." … "Ravindra Nath Tagore passed away in 1941 and the copyright of his works was coming to an end under the copyright laws of 1957."

  This is one member's claim about Ray and Sen; nothing else supports it.
- **Shri Radhika Ranjan Pramanik** (Mathurapur; cols. 987–988, English):
  > "Much has been said about the Bill and about Rabindra Nath Tagore, for whose works this Bill has come before this House."

  He then quotes the Statement of Objects and Reasons: "There had been numerous demands for according protection to his works in view of their national importance." He adds: "He means Rabindranath Tagore."
- **The Minister's reply** (cols. 996–997, "[Translation]" from Hindi):
  > "So far as this Bill is concerned it is clear that it has been brought forward for only one purpose and that is raising the period of validiting [sic] of copyright from fifty to sixty years. … A strong proposal has been made by many honourable Members from Bengal, by the hon. Chief Minister and also by several intellectuals that it should be raised and It should be raised by twenty years. There was another view as well, … that It should not be raised at all. … it was considered proper to strike a balance and that is why the idea of raising the limit by ten years came."
- **Passed:** "That the Bill be passed." "The motion was adopted" (col. 1000). Bhargava withdrew his disapproval motion.

### 3.2 The Rajya Sabha, 30 March 1992
- **Source:** "THE COPYRIGHT (AMENDMENT) BILL, 1992 (30-Mar-1992)". Read at https://archive.org/stream/rsdebate.nic.in.232158/ID_162_30031992_24_p241_p258_11_djvu.txt (Rajya Sabha Debates vol. 162, pp. 241–258). The bill came "as passed by Lok Sabha".
- **Arjun Singh** (pp. 241–242, English). This is **the government's own statement of the motive**:
  > "Sir, [OCR "3"] I would like to draw the attention of hon. Members to this small Amending Bill which, in fact, arose out of a public demand that the copyright in regard to the works of the national poet Shri Rabindranathji Tagore was expiring on the 31st December 1991 [OCR "3ist December 399]"]. It was considered that in view of many factors, this should be extended for some time. … until we did something about this before 31st [OCR "3ist"] December, the purpose would not have been served. Therefore, this Ordinance was passed only for that specific purpose to extend the copyright from 50 years to 60 years. Since [OCR "Sifice"] it has to [be] done [OCR "to do done"] for everyone, we could not have done it for only one person whatever be the situation."
- **Shri Sukomal Sen** (pp. 249–250):
  > "this Bill has come because of the fact that the copyright of Tagore's works was to expire on 31st December, 1991 [OCR "3lst December, 499]"] and that was the basis of this amendment."

  He adds that Visva-Bharati "have said that after ten years they do not want to preserve the copyright of Tagore" and proposed a national board.
- **Prof. Saurin Bhattacharya** (West Bengal; pp. 254–255):
  > "It was done to protect the work of Rabindranath from any unscrupulous utilisation by commercial houses. … it has been made clear that it relates exclusively to Rabindra literature, though the name is not there in the amendment"

  And: "because of the pressure of public opinion, on a request or demand, as you may call it, from the Government of West Bengal, this Ordinance was promulgated."

  He also says "I think it was December 28, 1991 when the copyright period was to expire". He confuses the ordinance date with the expiry date.
- **Passed:** "The question was put and the motion was adopted."

### 3.3 Earlier and related items
- **Lok Sabha, 3 December 1991**, Written Answers, starred question 175 (cols. 54–55). Read at https://archive.org/stream/eparlib.nic.in.42587/10_II_03121991_p32_p33_t14_djvu.txt [OCR]:
  - Shrimati Geeta Mukherjee asked "whether the Government propose to extend the applicability of Copyright Act to the works of Rabindranath Tagore for another twenty years".
  - Arjun Singh answered: "The question of extending the term of copyright under the Copyright Act, 1957 is under the consideration of Government."
- **Lok Sabha, 28 February 1992** (cols. 507–508). Read at https://archive.org/stream/eparlib.nic.in.9802/10_III_28021992_p263_p263_t253_djvu.txt [OCR]:
  - The Bill was introduced by Shri Rangarajan Kumaramangalam "On behalf of Shri Arjun Singh".
  - "an explanatory statement (Hindi and English versions) giving reasons for immediate legislation by the Copyright (Amendment) Ordinance, 1991" was laid on the Table, "[Placed in Library See No. LT-1393/92]".
  - **The statement's text is not printed** in the debates. The ordinance's own text was not read either.

### Corrections to round one (Q3)
- **Corrects G-india-law-pictures-map.md** §1.2 item 10:
  - The 17 March 1992 debate (…/10_III_17031992_p488_p508_t276.pdf, handle 123456789/10176) is the **Lok Sabha**.
  - The Rajya Sabha passed the bill on **30 March 1992** (handle rsdebate 232158).
  - The "demand from Santiniketan" is one Lok Sabha member's description ("the committee of Shanti Niketan"). Others cite Bengal MPs, the West Bengal Chief Minister and government, and intellectuals.
  - The ordinance's date, **28 December 1991**, is now read at source (OCR), with its number: **Ordinance No. 9 of 1991**.
- **Confirms G** §1.9 retelling ("the debate in Parliament afterwards said plainly that it was done for Tagore's books"). The Minister said in the Rajya Sabha that the ordinance "was passed only for that specific purpose" and that it applied to everyone because "we could not have done it for only one person".
- **Weakest point that remains:** OCR only, no page image. The OCR slips above ("3ist December 399]", "Sifice … do done") must be checked against the page before a long quotation is printed. Short quotes as given are safe in substance.
- **Copyright:** these are Indian Parliament debates of 1991–92 (s.2(k)(ii) "any Legislature"), in copyright in India for 60 years from publication. Quote briefly, credited, for reporting (s.52(1)(a)(iii)).

---

## Pictures

**No picture was fetched for print.** None of the pictures I looked at passes the two-country test of G §0.
- **The 1997 reprint's nine photographs of 14–15 August 1947** (PDF pp. 45–49; full-size extracts in /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V1/r1997raw/ph-000.png to ph-004.png, about 1,400 × 2,600 px per page at 300 dpi, halftone from a printed book):
  - Their photographers are unnamed and their first publication is unknown. The book is "©1997, LOK SABHA SECRETARIAT".
  - If first published in 1947, they are US-restored (URAA) to the end of 2042. If first published in 1997, they are in copyright in India to the end of 2057 (s.28).
  - **Not usable.** Reference only, for what a drawing or caption may say.
- **A page facsimile of the record:** the 1997 pages are a 1997 Lok Sabha typesetting (© 1997). The 2014 pages could not be reached.
  - **Recommendation: the paper sets the midnight pledge (Q1 §1.9) in its own type.** The words are secure in all three editions.
  - G to settle whether the 1947 text itself is free in the US (URAA versus the government-edicts doctrine).

---

## Blocked

| Host / exact URL | What it would have given | Importance (1–3) |
|---|---|---|
| eparlib.sansad.in (allowed, but the tunnel closed: "ws_closed_mid_exchange", curl 35; 6 attempts): https://eparlib.sansad.in/bitstream/123456789/762942/1/cad_14-08-1947.pdf | Page images of CAD V pp. 1–11 (2014 reprint): the 11 p.m. opening and Vande Mataram on the page; "masters of their own destiny"; "noon" | 3 |
| eparlib.sansad.in: https://eparlib.sansad.in/bitstream/123456789/762973/1/cad_15-08-1947.pdf (the handle could not be checked; archive.org has no `eparlib.nic.in.762973`) | CAD V pp. 13–23 page images | 2 (W3 covers it) |
| eparlib.sansad.in: https://eparlib.sansad.in/handle/123456789/762942 | Item page, to find the right handles | 1 |
| eparlib.sansad.in: https://eparlib.sansad.in/bitstream/123456789/58695/1/50th_Anniversary_Independence_Proccedings_Constituent_Assembly.pdf | Read instead on archive.org (ia801502) | 0 |
| ia903206 / ia803206 (not on the list; not requested): page images of `eparlib.nic.in.762942` | Same as the first row | 3 |
| ia801408 (banned; not requested): page images of `eparlib.nic.in.763291` (Hindi edition, 15 August) | Devanagari pages on the page | 1 |
| ia800909 / ia600909 (not on the list; not requested): https://ia800909.us.archive.org/15/items/eparlib.nic.in.10176/10_III_17031992_p488_p508_t276.pdf | Lok Sabha, 17 March 1992, on the page | 2 |
| ia801008 / ia601008 (not on the list; not requested): https://ia801008.us.archive.org/8/items/rsdebate.nic.in.232158/ID_162_30031992_24_p241_p258_11.pdf | Rajya Sabha, 30 March 1992: Arjun Singh's exact words ("31st December 1991", "Since it has to be done") | 2 |
| ia800905, ia800908 (not on the list; not requested): `eparlib.nic.in.9802`, `eparlib.nic.in.42587` | Page images of the 28 February 1992 and 3 December 1991 entries | 1 |
| Not found anywhere: the Hindustani (Hindi) edition No. 1, 14 August 1947 | Nehru's Hindustani words in Devanagari | 2 |

**Requests: 27** (limit about 60): 6 to eparlib.sansad.in (failed), 20 to archive.org, 1 to ia801502.

## Open questions
1. **"and become masters of their own destiny"** in the President's reading: the 2014 reprint and the electronic text have it; the 1997 edition lacks it. A 1947 page, or the 2014 page image, would settle it. The midnight pledge itself is not in doubt.
2. **The 11 p.m. opening** is on no page image yet: W3 printed p. 1 is missing from the scan. Two OCRs agree.
3. **Nehru's Hindustani in Devanagari:** the 14 August Hindi edition (No. 1) was not found on archive.org. The eparlib Hindi handle is unknown.
4. **The second singer** in the 1997 photograph of Jana Gana Mana: unnamed. The Tribune's "Nandita Kripalani" stays unverified.
5. **Broadcast:** an All India Radio microphone was at the lectern (photograph), but whether the sitting went out live or was recorded is still not settled.
6. **The 1992 quotations** need a page-image check before any long quotation (OCR slips noted).
