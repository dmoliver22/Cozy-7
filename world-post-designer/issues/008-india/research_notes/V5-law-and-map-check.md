# Issue 008 India · checker V5: the law texts (flag, emblem, maps, monuments) and the map data

**Tags:** [read at source] the official text itself, opened · [page image seen] the printed page looked at · [not settled: why] · [from memory] my own background knowledge, unchecked · "via Gazette description" = the archive.org catalogue entry of a Gazette item, item not opened

Checker V5 · 30 December 2026 · checks ledger G (G-india-law-pictures-map.md), §§2–4
- Downloads: /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V5/ (request log: _requests.log)
- Map output: /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V5/map/
- Scripts: /tmp/claude-0/s/504754327388/scratchpad/issue008/scripts/V5_* (V5_get.sh, V5_unzip.py, V5_shp.py, V5_inspect.py, V5_points.py, V5_classify.py, V5_build.py, V5_check_default.py, V5_areas.py, V5_render.py)

## Method and limits

- **India Code could not be read.** Every indiacode.nic.in path answers 301 to the site root `https://indiacode.gov.in/`, and indiacode.gov.in is refused by the proxy. WIPO Lex's India list (www.wipo.int, allowed) has none of the four Acts.
- **So I read the Acts as first printed in the Gazette of India,** in the Public.Resource.Org / JaiGyan mirror on archive.org (collection `gazetteofindia`). These are the official texts as enacted. Amending Acts were read too and the current wording put together by hand. I read OCR text through archive.org/stream; for the 1961 Act I also looked at the page image.
- **Not in the mirror:** the State Emblem Act 2005 itself (Act 50 of 2005) and the Emblems and Names Act 1950. For the emblem I read the 2003 Bill and the 2007 Rules made under the Act.
- **dst.gov.in** answers 302 to www.dst.gov.in, which the proxy refuses, so the 2021 guidelines were not read. I read the Gazette text of the National Geospatial Policy 2022 instead.
- **asi.nic.in** worked: I read the AMASR Act (consolidated to 2010) and Rules (consolidated to 2001).
- **naciscdn.org** worked: four Natural Earth zips.
- **Requests:** 52 logged, numbered #1–#52. There was also one accidental malformed curl (to the hostname "x") in an early shell command; it reached no real host.
  - No 429s and no bot pages.
  - Two proxy refusals: indiacode.gov.in and www.dst.gov.in.
  - Three requests were wasted:
    - in.gazette.central.e.2004-12-10.114 is mislabelled: it holds a July 2004 law-officer appointment, not the Emblem Bill;
    - in.gazette.central.w.1950-03-04.108528 is a patents gazette;
    - in.gazette.central.e.2005-12-21.044 does not exist.

---

## Q1. The Acts, in the official text

### 1a. Criminal Law Amendment Act 1961, s.2 (as amended)

**Answer [read at source; page image seen].** Gazette of India Extraordinary, Part II–Section 1, No. 28, New Delhi, 18 May 1961.
- archive.org item in.gazette.e.1961.721, text: https://archive.org/stream/in.gazette.e.1961.721/E-1932-1961-0028-86555_djvu.txt
- Page 199 looked at: https://ia600104.us.archive.org/BookReader/BookReaderImages.php?zip=/9/items/in.gazette.e.1961.721/E-1932-1961-0028-86555_jp2.zip&file=E-1932-1961-0028-86555_jp2/E-1932-1961-0028-86555_0000.jp2&id=in.gazette.e.1961.721&scale=2 (saved as gaz_1961_721_p0.jpg)

- Title, number and date: "THE CRIMINAL LAW AMENDMENT ACT, 1961 / No. 23 of 1961 / [17th May, 1961] / An Act to supplement the criminal law."
- s.1(2): "It extends to the whole of India except the State of Jammu and Kashmir." That is the text as enacted. Whether it now applies in Jammu and Kashmir and Ladakh (after the 2019 Reorganisation Act) was not read [from memory: very probably yes].
- **s.2**, verbatim from the page image. Marginal heading: "Questioning the territorial integrity or frontiers of India in a manner prejudicial to the interests of safety and security of India."
  > "2. Whoever by words either spoken or written, or by signs, or by visible representation or otherwise, questions the territorial integrity or frontiers of India in a manner which is, or is likely to be, prejudicial to the interests of the safety or security of India, shall be punishable with imprisonment for a term which may extend to three years, or with fine, or with both."
- **s.3:** notified frontier areas. Statements or rumours published there; entry by permit only.
- **s.4(1): forfeiture of whole print runs (in the 1961 text):**
  > "Where any newspaper or book as defined in the Press and Registration of Books Act, 1867, or any other document, wherever printed, appears to the State Government to contain any matter the publication of which is punishable under section 2 or sub-section (2) of section 3, the State Government may, by notification in the Official Gazette, stating the grounds of its opinion, declare every copy of the issue of the newspaper containing such matter and every copy of such book or other document to be forfeited to the Government, and thereupon any police officer may seize the same wherever found and any magistrate may by warrant authorise any police officer not below the rank of sub-inspector to enter upon and search for the same in any premises …" [OCR]
  - s.4(2): "The powers conferred by sub-section (1) on the State Government may also be exercised by the Central Government."
  - s.4(3): "In sub-section (1) "document" includes also any painting, drawing or photograph, or other visible representation."
- **s.5:** anyone with an interest may apply to the High Court within two months to set the forfeiture aside. The procedure is that of the Code of Criminal Procedure 1898, ss.99C–99F. "No order passed or action taken under section 4 shall be called in question in any court otherwise than in accordance with the provisions of this section."
- **Later amendments: not settled.** A search of the Gazette mirror for 1990 "Criminal Law" Acts found nothing, and India Code was blocked. The 1898 Code references would now be read as the 1973 Code / BNSS 2023 equivalents [from memory].
- **Copyright of the quotations:** an Act of Parliament, printable with our commentary (Copyright Act s.52(1)(q)(ii)). Free in India in any case: a 1961 Government work, so 60 years expired at the end of 2021. US: an edict of government [from memory].

**Corrects G-india-law-pictures-map.md:**
- §3.1 no. 45: s.2's wording is now read at source and matches G's, except that there is no comma after "visible representation".
- §3.1 no. 45: the short title in the 1961 Gazette is "Criminal Law Amendment Act, 1961", without "(Amendment)".
- §3.1 no. 46: forfeiture of newspapers "wherever printed" was not added in 1990. It is in the 1961 Act itself (s.4). Either the State Government or the Centre can do it, and the challenge in the High Court (s.5) is also original. G's "Act 9 of 1990" amendment is unconfirmed. In the 1961 text the forfeiture power is s.4, not "s.2(2)" as in G no. 47.

**What it means for the map.** The offence needs both a map that "questions the territorial integrity or frontiers of India" and prejudice to safety or security. The forfeiture power is administrative and falls on "every copy of the issue". A map whose outer frontier is India's claimed frontier does not on its face question it. Untested.

### 1b. Prevention of Insults to National Honour Act 1971: the flag

**Sources [read at source; OCR text, no page image]:**
- **The Act as enacted:** Gazette Extraordinary Part II–Sec. 1, No. 83, 23 December 1971, "THE PREVENTION OF INSULTS TO NATIONAL HONOUR ACT, 1971, No. 69 of 1971 [23rd December, 1971]". https://archive.org/stream/in.gazette.e.1971.368/E-1384-1971-0083-61714_djvu.txt
- **Amendment Act 2003** (No. 31 of 2003, 8 May 2003), Gazette No. 34, 9 May 2003. https://archive.org/stream/in.gazette.central.e.2003-05-09.107/107_djvu.txt
- **Amendment Act 2005** (No. 51 of 2005, 20 December 2005), Gazette No. 62, 21 December 2005. https://archive.org/stream/in.gazette.central.e.2005-12-21.043/043_djvu.txt
- **Amendment Act 2026** (No. 11 of 2026, 6 August 2026), Gazette CG-DL-E-06082026-275246. https://archive.org/stream/in.gazette.central.e.2026-08-06.275246/275246_djvu.txt

**s.2 as it stands after the 2003 Act.** The 2003 Act s.2(a) substituted "otherwise shows disrespect to or brings" for "otherwise brings"; in the original the OCR reads "bums" for "burns":
> "2. Whoever in any public place or in any other place within public view burns, mutilates, defaces, defiles, disfigures, destroys, tramples upon or otherwise shows disrespect to or brings into contempt (whether by words, either spoken or written, or by acts) the Indian National Flag or the Constitution of India or any part thereof, shall be punished with imprisonment for a term which may extend to three years, or with fine, or with both."

The Explanations:
- **Explanation 1 (1971):** "Comments expressing disapprobation or criticism of the Constitution or of the Indian National Flag or of any measures of the Government with a view to obtain an amendment of the Constitution of India or an alteration of the Indian National Flag by lawful means do not constitute an offence under this section."
- **Explanation 2 (1971), the key one for a newspaper:**
  > "The expression "Indian National Flag" includes any picture, painting, drawing or photograph, or other visible representation of the Indian National Flag, or of any part or parts thereof, made of any substance or represented on any substance."
- **Explanation 3 (1971):** "public place" means "any place intended for use by, or accessible to, the public and includes any public conveyance".
- **Explanation 4**, inserted by the 2003 Act, s.2(b), with clause (e) substituted by the 2005 Act. OCR letters corrected: "(6)" is (b), "(1)" is (i) and (l), and the unlabelled clause is (f):
  > "Explanation 4.—The disrespect to the Indian National Flag means and includes—
  > (a) a gross affront or indignity offered to the Indian National Flag; or
  > (b) dipping the Indian National Flag in salute to any person or thing; or
  > (c) flying the Indian National Flag at half-mast except on occasions on which the Indian National Flag is flown at half-mast on public buildings in accordance with the instructions issued by the Government; or
  > (d) using the Indian National Flag as a drapery in any form whatsoever except in State funerals or armed forces or other para-military forces funerals; or
  > (e) using the Indian National Flags (i) as a portion of costume, uniform or accessory of any description which is worn below the waist of any person; or (ii) by embroidering or printing it on cushions, handkerchiefs, napkins, undergarments or any dress material; or [2005 text]
  > (f) putting any kind of inscription upon the Indian National Flag; or
  > (g) using the Indian National Flag as a receptacle for receiving, delivering or carrying anything except flower petals before the Indian National Flag is unfurled as part of celebrations on special occasions including the Republic Day or the Independence day; or
  > (h) using the Indian National Flag as covering for a statute [sic] or a monument or a speaker's desk or a speaker's platform; or
  > (i) allowing the Indian National Flag to touch the ground or the floor or trail in water intentionally; or
  > (j) draping the Indian National Flag over the hood, top and sides or back or on a vehicle, train, boat or an aircraft or any other similar object; or
  > (k) using the Indian National Flag as a covering for a building; or
  > (l) intentionally displaying the Indian National Flag with the "saffron" down."
- **s.3A** (inserted 2003): on a second or later conviction under s.2 or s.3, "imprisonment for a term which shall not be less than one year".
- **s.3 as substituted by the 2026 Act:**
  > "3. Whoever, intentionally— (a) prevents the singing of the National Anthem or the National Song; or (b) causes disturbance to any assembly engaged in such singing, shall be punishable with imprisonment for a term which may extend to three years, or with fine, or with both."
  - The 1971 s.3 covered only the "Indian National Anthem".

**Answers.**
- **What counts as an insult:** the acts listed in s.2, done "in any public place or in any other place within public view", plus the twelve forms of "disrespect" in Explanation 4.
- **Is a correct picture or drawing in a newspaper allowed?**
  - Yes, on the text. Nothing in the Act forbids printing a picture of the flag. A newspaper is not among Explanation 4's examples: cushions, handkerchiefs, napkins, undergarments, dress material and costume are.
  - But by Explanation 2 the printed picture is itself "the Indian National Flag" for s.2. So the picture must not be defaced, disfigured or brought into contempt. In practice:
    - no headline, caption or any text on it (Expl. 4(f), "any kind of inscription");
    - never saffron down (Expl. 4(l));
    - not used as a backdrop or drape (Expl. 4(d));
    - not cropped or distorted so that it disfigures the flag (s.2).
- **Colours:** the Act says nothing on colours. Colours and proportions are in IS 1:1968 and the Flag Code (G §2.1). A wrongly coloured flag is not named as an offence. Whether it could be argued to "disfigure" is untested; print it correctly or not at all.
- **The brief's rule (no flag pictures) can stand as house policy;** the law does not require it.

**Corrects G-india-law-pictures-map.md:**
- §2.1 no. 33: s.2 also protects "the Constitution of India or any part thereof".
- §2.1 no. 33: the words "shows disrespect to" date from 2003, not 1971.
- §2.1 no. 33: Explanation 2 (pictures count as the flag) was missing from G.
- §2.1 no. 33: Explanation 4 dates from 2003, its clause (e) from 2005, and the "inscription" clause (f) is confirmed (G had it from memory).
- §2.1 no. 33 and open question 11: "A 2026 amendment … is unconfirmed" is now settled. Act 11 of 2026 (6 August 2026) replaced s.3 to protect the National Song as well as the Anthem. It does not touch the flag.
- §2.4 no. 43: s.3 now reads as above, and printing words is still not covered.

### 1c. Emblems and Names (Prevention of Improper Use) Act 1950 and its Schedule

**[not settled: the Act is not in the Gazette mirror, and India Code is blocked.]**
- My search found no 1950 Gazette item for Act 12 of 1950. The one weekly I opened was a patents gazette.
- **The Schedule has been amended many times by notification.** Gazette entries seen (via Gazette description, items not opened):
  - 22 July 1999 (in.gazette.central.e.1999-07-22.4440);
  - a 28 March 2000 order under s.8 (in.gazette.central.e.2000-03-28.041);
  - 15 January 2004 (in.gazette.central.e.2004-01-15.19375);
  - 14 May 2004 (in.gazette.central.e.2004-05-14.011);
  - 3 December 2004 (in.gazette.e.2004.2449);
  - 10 March 2008 (in.gazette.central.e.2008-03-10.8064).
- So any list of the Schedule "from memory" (G §2.2 no. 39) is unreliable.
- **What the paper should do instead:** keep G's practical rule. No flag, no State Emblem, no Gandhi portrait or Government seal in the paper's advertising, masthead or merchandise. Editorial pictures of these are governed by the 1971 Act and the 2005 Act, not by the 1950 Act's trade ban.

**Corrects G:** nothing can be corrected; G's s.3 wording and Schedule list stay [via search / from memory].

### 1d. State Emblem of India (Prohibition of Improper Use) Act 2005: may a newspaper print the emblem?

**The Act itself (No. 50 of 2005): [not settled].** It is absent from the Gazette mirror: the 21 December 2005 issue has Acts 49, 51 and 52 only.

**The Bill [read at source].** Lok Sabha Bill No. 87 of 2003, as introduced on 16 December 2003 (Gazette Extraordinary Part II–Sec. 2, No. 43): https://archive.org/stream/in.gazette.central.e.2003-12-16.100/100_djvu.txt
- That Bill lapsed and was re-introduced in 2004 [eparlib.nic.in.732431, title only]; the enacted wording may differ.
- Clause 4 is word for word G's s.4 snippet. Clause 3 differs from G's s.3: the Bill reads "relates to the Government or that it is an official document of the Central Government, or as the case may be, the State Government", and it adds a previous-permission exception that G lacks.
  - **cl. 3:** "Notwithstanding anything contained in any other law for the time being in force, no person shall use the emblem or any colourable imitation thereof in any manner which tends to create an impression that it relates to the Government or that it is an official document of the Central Government, or as the case may be, the State Government, without the previous permission of the Central Government or of such officer of that Government as may be authorised by it in this behalf." Explanation: "person" includes former functionaries.
  - **cl. 4:** "No person shall use the emblem for the purpose of any trade, business, calling or profession or in the title of any patent, or in any trade mark or design, except in such cases and under such conditions as may be prescribed."
  - **cl. 7 (penalties):**
    - breach of cl. 3: up to two years, or a fine up to ₹5,000, or both; on a repeat conviction, at least six months;
    - breach of cl. 4 "for any wrongful gain": six months to two years, and a fine up to ₹5,000.
  - **cl. 8:** prosecution only with the Central Government's sanction.
- **The Schedule (Bill):**
  > "The State Emblem of India is an adaptation from the Sarnath Lion Capital of Asoka which is preserved in the Sarnath Museum. … The profile of the Lion Capital showing three lions mounted on the abacus with a Dharma Chakra in the centre, a bull on the right and a galloping horse on the left, and outlines of Dharma Chakras on the extreme right and left has been adopted as the State Emblem of India. The Bell-shaped lotus has been omitted. The motto "Satyameva Jayate".—Truth alone triumphs—written in Devanagari script below the profile of the Lion Capital is part of the State Emblem of India."
- **Commencement:** the Act came into force on 12 September 2007 (via Gazette description, in.gazette.central.e.2007-09-12.12095, not opened).

**The State Emblem of India (Regulation of Use) Rules 2007 [read at source].** G.S.R. 643(E), Ministry of Home Affairs, 4 October 2007, made under s.11 of "the State Emblem of India (Prohibition of Improper Use) Act, 2005 (50 of 2005)". https://archive.org/stream/in.gazette.central.e.2007-10-04.11692/11692_djvu.txt
- **Rule 10(1):** "No person (including former functionaries of the Government, like, former Ministers, former Members of Parliament, former Members of Legislative Assemblies, former judges and retired Government officials), other than those authorised under these rules, shall use the emblem in any manner."
- **Rule 9:** "Subject to the provisions of these rules, the emblem may be used for other purposes as are specified in Schedule III."
- **Schedule III, "Other Purposes for which Emblem may be used", last entry:**
  > "school textbooks, books on history, art or culture or in any periodical as part of the text of a Chapter, Section, etc., for the purpose of explaining or illustrating the origin, significance or adoption of the emblem: Provided that the emblem shall not be used on the front Page, title or cover of such publication so as to give an impression that it is a Government publication."
- **Rule 11:** the trade, business, profession, patent and trade-mark ban. Its proviso allows use for an event or a publication brought out jointly with a Ministry, with prior approval.
- A 2010 amendment of these Rules (G, via search) was not checked.

**Answer:** yes, within limits.
- A periodical may print the State Emblem inside the paper, as part of a story that explains or illustrates its origin, significance or adoption.
- It may not go on the front page, the title or the cover, and may not be used in any other way (Rule 10(1)).
- A photograph of the Sarnath Lion Capital itself (a museum sculpture, with the bell-shaped lotus) is not "the emblem" as the Schedule defines it. The Rules do not cover it.
- Masthead logos and decoration are out.

**Corrects G-india-law-pictures-map.md:**
- §2.2 no. 38 and the §0 table: the 2007 Rules expressly allow the emblem in a periodical to explain its origin and adoption (Schedule III, rule 9). G's "the Emblem Act 2005 … make[s] the emblem … risky" (§0 table) is too strong for an inside-page explainer.
- §2.2 no. 38: the Schedule wording is confirmed from the Bill.
- §2.2 no. 38: in the 2003 Bill, s.3 reads "relates to the Government or that it is an official document of the Central Government, or as the case may be, the State Government, without the previous permission of the Central Government …"; G's paraphrase dropped the permission exception. The Act's own wording is still unread.
- §0 "NOT ALLOWED", State Emblem row: the brief's rule may stand as policy, but the law allows an explanatory use inside the paper.
- **Facsimiles of Gazette pages:** the Gazette of India masthead carries the State Emblem (seen on the 1961 page). If the paper prints a facsimile, crop the masthead.

---

## Q2. The geospatial guidelines, and the monuments law

### 2a. DST "Guidelines for acquiring and producing Geospatial Data and Geospatial Data Services including Maps" (15 February 2021): the external-boundary clause

**[not settled: blocked.]** https://dst.gov.in/sites/default/files/Final%20Approved%20Guidelines%20on%20Geospatial%20Data.pdf answers 302 to https://www.dst.gov.in/sites/default/files/Final%20Approved%20Guidelines%20on%20Geospatial%20Data.pdf, which the proxy refuses. The guidelines are not in the Gazette mirror: I searched 1 February–30 April 2021 and "geospatial" in Gazette descriptions.

**What I could read instead [read at source].** National Geospatial Policy 2022: S.O. 6095(E), DST, 28 December 2022, Gazette CG-DL-E-28122022-241463. https://archive.org/stream/in.gazette.central.e.2022-12-28.241463/241463_djvu.txt
- **Para 1.2:**
  > "The Policy builds on conducive environment generated by the "Guidelines for acquiring and producing Geospatial Data and Geospatial Data Services including Maps" dated 15.02.2021 (the Guidelines), issued by Department of Science and Technology (DST) … The Geospatial data acquisition / production / access will continue to be governed by the Guidelines in its present form or as stipulated by DST from time to time …"
- **Para 5.2.1:**
  > "Map making has recently been deregulated in our country … Towards this objective, this Policy shall replace the National Map Policy, 2005."
- The Policy itself has no clause on depicting India's external boundaries. I searched it for boundary, border, frontier, external, international and territory. The only "boundaries" are "Functional Areas (Administrative Boundaries)", a data theme kept by the Survey of India (para 5.2.2.3).

**Corrects G-india-law-pictures-map.md:** §3.3 no. 51, "The National Map Policy 2005 requires published maps to show India's external boundary …" [from memory]. That Policy was replaced by the National Geospatial Policy 2022, para 5.2.1.

**What the paper should rely on instead:** the 1961 Act's text (Q1a) and option E, which shows India's claimed frontier as the frontier. The 2021 clause stays open (G's open question 6).

### 2b. AMASR Act 1958 and Rules 1959: photography, filming, publishing

**Sources [read at source]:**
- ASI's "Act and Rules" links on https://asi.nic.in/pages/Monuments.
- Rules: https://asi.nic.in/pdf/actRules1959.pdf. ASI's consolidated Word-to-PDF of 24 October 2007; its footnoted amendments run to G.S.R. 688(E) of 24 September 2001.
- Act: https://asi.nic.in/pdf/act1958.pdf. Consolidated, with the Act 10 of 2010 amendments; PDF made 6 February 2017.

**Rules 1959** (S.O. 2306, 15 October 1959):
- **r.2(b):** "copying" means "the preparation of copies by drawing or by photography or by mould or by squeezing and includes the preparation of a cinematographic film [and video film] with the aid of a hand-camera which is capable of taking films of not more than eight millimeters and which does not require the use of a stand or involve any special previous arrangement". The video words come from G.S.R. 90, 30 January 1991.
- **r.2(c):** "filming" means film "with the aid of a camera which is capable of taking films of more than eight millimeters and which requires the use of a stand or involves other special previous arrangements".
- **r.8(d)** (as substituted by S.O. 935, 16 February 1971): no person shall, within a protected monument, "hawk or sell any goods or wares or canvas any custom for such goods or wares or display any advertisement in any form or show a visitor round or take his photograph for monetary consideration, except under the authority of, or under, and in accordance with the conditions of, a licence granted by an archaeological officer". Penalty: r.9, a fine up to ₹500.
- **r.40:** the Director General "may, by order, direct that no person other than an archaeological officer … shall copy any specified monument or part thereof except under and in accordance with … a permission in writing". This is how particular places can be closed to photography.
- **r.41(1):** "Any person may copy a protected monument in respect of which no order under rule 40 has been made."
- **r.41(2):** without written permission one may not:
  - "(a) bring into or use within the precincts of such monument a camera-stand, stool, chair, table, large drawing-board, easel or any such appliance";
  - "(b) erect any scaffolding";
  - "(c) use within such precincts any artificial light other than a flash-light synchronised with the exposure of a camera";
  - (d) apply water, oil or moulding matter;
  - "(e) prepare a direct tracing or mould or squeeze".
- **r.42(1):** filming needs a licence under r.44.
- **r.42(2):** exterior video filming is exempt, "except those specified in the Second Schedule in respect of which video-filming shall be permitted on payment of Rs. 25/-; Provided it is for non-commercial purpose and does not involve any cast and use of a stand …"
- **r.43:** apply in Form IX "at least three months before".
- **r.44:** licence "on payment of a fee of Rs. 5,000 (rupees five thousand) in case of professionals and other agencies". No licence may be granted to film "the interior of any protected monument … except when the film is for the purpose of education or of publicising the monument".
- **r.48:** "Whoever copies or films any protected monument … in contravention of any provision of this chapter … shall be punishable with fine which may extend to five hundred rupees."

**Act 1958 (as amended to 2010).**
- No provision on photography, filming or publication. s.18: "Subject to any rules made under this Act, the public shall have a right of access to any protected monument."
- s.38(2) lists the rule-making subjects (mining, excavation, access and fees, heritage bye-laws …). It does not mention photography; the copying and filming rules rest on the general power, s.38(1).

**Answer:**
- Nothing in the Act or the Rules requires permission to publish a photograph or drawing of a monument. They regulate what is done at the site:
  - ordinary still photography ("copying") is allowed unless an r.40 order covers that monument;
  - tripods, scaffolding, artificial light other than flash, and commercial filming need permission or a licence.
- G's "ASI: check" is therefore right in substance: it concerns how and where a modern photograph was taken, not publishing it.
- Not checked:
  - later amendments to the Rules (ASI's copy stops at 2001; G's 2011 "or take his photographs" deletion is not in it);
  - the r.40 orders for particular places (the Taj mausoleum interior, the Ajanta paintings);
  - the filming application site, sahmat.asi.gov.in, linked from asi.nic.in and not requested.

**Corrects G-india-law-pictures-map.md:**
- §4 no. 60: the filming licence is r.42, the application r.43 (three months ahead, Form IX) and the grant r.44 (₹5,000 for professionals; no interior filming except for education or publicising the monument). G's snippet said "rules 43–44".
- §4 no. 60: the photography rule in ASI's current copy is r.8(d) (1971 text): only photographing visitors for money needs a licence.
- §4 no. 60: the Rules' URL is asi.nic.in/pdf/actRules1959.pdf, not asichennai.gov.in.

---

## Q3. The map data (Natural Earth) and option E

### 3a. What was downloaded (zips kept in dl-V5/zips/, each unzipped into its own new directory)

| Layer | URL | Version | Unzipped to |
|---|---|---|---|
| India point-of-view countries | https://naciscdn.org/naturalearth/10m/cultural/ne_10m_admin_0_countries_ind.zip | 5.1.1 (files dated 8 May 2022) | dl-V5/ne_countries_ind/ |
| Default land boundary lines | https://naciscdn.org/naturalearth/10m/cultural/ne_10m_admin_0_boundary_lines_land.zip | 5.1.0 | dl-V5/ne_boundary_lines_land/ |
| Disputed areas (the old "breakaway_disputed_areas") | https://naciscdn.org/naturalearth/10m/cultural/ne_10m_admin_0_disputed_areas.zip | 5.1.1 | dl-V5/ne_disputed_areas/ |
| Disputed-area boundary lines | https://naciscdn.org/naturalearth/10m/cultural/ne_10m_admin_0_boundary_lines_disputed_areas.zip | 5.1.0 | dl-V5/ne_boundary_lines_disputed/ |

- **There is no separate India point-of-view boundary-line file.** The README shipped in each zip (a copy of the Natural Earth web page) says: "Natural Earth shows de facto boundaries by default according to who controls the territory, versus de jure. Adjusted to taste which boundaries are shown, hidden, and how they are rendered using the fclass_* properties paired with the POV worldview polygons above." So India's view of the lines is the field `FCLASS_IN` on the two line layers.
- **Reading.** ogr2ogr and pyshp are absent. I wrote a minimal .shp/.dbf reader (V5_shp.py) and used shapely 2.2 (installed) for geometry, all run with python3 -I.
- **Licence.** The zips contain no licence file. The README's page footer reads "© 2009 - 2022. Natural Earth. All rights reserved." (the website's footer). Natural Earth's terms-of-use page (public domain [from memory]) is on naturalearthdata.com, not on the list, and was not read. G §0's "Natural Earth: public domain" stands as in Issues 001–003, unverified this round.

### 3b. Checks on the India point-of-view file

- India (record 8, ADM0_A3 IND) spans 68.14–97.36° E, 6.75–37.05° N. The default file reaches only 35.50° N.
- **Point tests.** Inside India: Srinagar, Leh, Muzaffarabad, Gilgit, Skardu, Siachen, Shaksgam (36.0° N 76.5° E), Aksai Chin (35.2° N 79.2° E and 79.8° E), Demchok, Tawang, Itanagar, Kalapani, Barahoti, Sir Creek (23.7° N 68.3° E). Chitral is in Pakistan; the Wakhan in Afghanistan; Doklam (27.3° N 89.0° E) in Bhutan.
- **India's outline is exactly the default outline plus the claimed areas.** The point-of-view India, minus Azad Kashmir, Gilgit-Baltistan, Aksai Chin, Shaksgam and the Siachen polygon, is identical to the default (de facto) India in G's local file: the symmetric difference is 0.0 deg² (V5_check_default.py).
- **India's frontier coincides with Natural Earth's own "Indian claim" lines** in the disputed-lines layer: records 12, 16, 21, 22 and 41 all lie on the outline (V5_classify.py).
- In this file the Pakistan and China polygons exclude those areas. Arunachal Pradesh is India's.

**Corrects G-india-law-pictures-map.md:**
- §3.5 no. 58 and open question 8: the India worldview file exists as `ne_10m_admin_0_countries_ind` (v5.1.1) and does draw India's claimed frontier.
- §3.6, "E cannot be drawn from the local Natural Earth file alone": it now has been drawn, from these four layers.

### 3c. The GeoJSON files written (dl-V5/map/, WGS84 lon/lat, clipped to 60–100° E, 4–40° N; every feature carries `ne_source` and `ne_record_index`)

| File | Natural Earth features used | Option E element |
|---|---|---|
| india_claimed.geojson | countries_ind record 8 (ADM0_A3 IND) | "India's claimed outer frontier as the international boundary": stroke this outline |
| line_of_control.geojson | boundary_lines_land records **509, 510, 511** (FEATURECLA "Line of control (please verify)", NAME "Line of control", ADM0_LEFT India / ADM0_RIGHT Pakistan; FCLASS_IN "Admin-1 boundary" / "Unrecognized" / "Unrecognized"). Plus record **431** (FEATURECLA "Indeterminant frontier", Pakistan / Siachen Glacier), role "Actual Ground Position Line, Siachen" | "LoC … thin dashed line, labelled". 509–511 run from 74.31° E 32.81° N to Natural Earth's NJ9842 at 77.05° E 35.11° N. 431 continues to 76.78° E 35.65° N (about Indira Col) |
| line_of_actual_control.geojson | boundary_lines_land record **24** (FEATURECLA "Disputed (please verify)", ADM0_LEFT China / ADM0_RIGHT India, FCLASS_IN "Unrecognized"). **Natural Earth gives the LAC no name** (NAME empty) | "LAC … thin dashed line, labelled": the western sector, from the Karakoram Pass (77.8° E 35.5° N) to 78.99° E 33.39° N |
| administered_by_pakistan_claimed_by_india.geojson | disputed_areas records **24** "Gilgit-Baltistan" and **57** "Azad Kashmir" (NOTE_BRK "Admin. by Pakistan; Claimed by India") | tint, "administered by Pakistan, claimed by India" |
| administered_by_china_claimed_by_india.geojson | disputed_areas records **1** "Aksai Chin" ("Admin. by China; Claimed by India") and **23** "Shaksam Valley" [sic] ("Admin. by China; Ceded to China by Pakistan; Claimed by India") | tint, "administered by China, claimed by India" |
| neighbours.geojson | all other countries_ind polygons meeting the box: Pakistan, China, Afghanistan, Nepal, Bhutan, Bangladesh, Myanmar, Sri Lanka, Maldives, Iran, Tajikistan, Turkmenistan, Uzbekistan, Kyrgyzstan, Thailand, and slivers of Indonesia and Malaysia | neighbours, as India's view draws them |
| label_areas_siachen_arunachal.geojson | disputed_areas record **6** "Arunachal Pradesh" ("Admin. by India; Claimed by China") and record **41** "Siachen Glacier" (featurecla "Admin-0 indeterminant", "Claimed by Pakistan and India") | "Arunachal Pradesh (claimed by China)"; a Siachen label |
| other_lines_inside_claim.geojson | boundary_lines_land **139** (Pakistan / China, "Indefinite (please verify)": the Gilgit-Baltistan / Shaksgam line) and **441** (Siachen Glacier / China, "Indefinite (please verify)") | not in G's option E; see the decisions below |
| reference_india_china_de_facto_line_all_sectors.geojson | every China–India land line, with `on_india_claimed_frontier` true or false | reference only |

**How this matches option E, and what option E did not foresee:**
1. **Do not select the LoC by NAME alone.** Record **453** is also NAME "Line of control", but it is the Jammu–Sialkot boundary (74.31–75.30° E, 32.33–32.84° N). It lies on India's claimed frontier (FCLASS_IN "International boundary (verify)"), so it is drawn as frontier. It is excluded from line_of_control.geojson.
2. **Siachen.** Natural Earth makes Siachen a separate "indeterminate" polygon between line 431 (Saltoro ridge, NJ9842 to Indira Col) and line 432 (NJ9842 straight to the Karakoram Pass, Pakistan's reading). India has held it since 1984 [from memory]. Recommendation:
   - draw 431 as the continuation of the LoC (labelled "Actual Ground Position Line" or simply part of the LoC);
   - do **not** draw 432;
   - leave Siachen untinted (India-held), labelled "Siachen Glacier (held by India, claimed by Pakistan)".
3. **The LAC appears as a separate line only in Ladakh.** In the middle sector (Himachal, Uttarakhand) and the east (the McMahon line in Arunachal), Natural Earth's de facto line is India's claimed line, so option E shows it as the frontier.
4. **Lines 139 and 441** separate areas held by different powers inside India's claim (Pakistan / China, and India / China). Option E can either draw them as thin lines or let the green and pink tints meet without a line. Editor decides.
5. **Smaller claims inside India's outline that option E does not show:**
   - Junagadh and Manavadar (claimed by Pakistan; record 60);
   - Demchok, the Samdu, Tirpani and Bara Hoti valleys (claimed by China; records 35–38);
   - a sliver "Near Om Parvat" (claimed by Nepal; record 27, much smaller than Nepal's 2020 Kalapani–Limpiyadhura claim [from memory]);
   - Sir Creek (disputed line 67, "Pakistan claim").
6. **Precision.** Every line is "(please verify)" in Natural Earth, at 1:10m.
   - Natural Earth puts NJ9842 at 35.11° N 77.05° E.
   - Approximate areas from the data (sinusoidal equal-area, V5_areas.py):
     - India as claimed: 3,273,928 km²;
     - Gilgit-Baltistan: 65,238 km²;
     - Azad Kashmir: 11,966 km²;
     - Aksai Chin: 31,005 km²;
     - Shaksgam: 5,316 km²;
     - Siachen polygon: 2,087 km²;
     - Arunachal Pradesh: 68,070 km².
   - **Do not print these.** Official figures differ [from memory: India's own total 3,287,263 km²].
7. **Caption.** The data are Natural Earth 5.1 (2022). Instead of G's "lines of control as held in 2027", consider "lines of control as drawn by Natural Earth (2022)". Or have the lines checked against a 2027 source.

**Previews (drawn by me from the files above; for checking only, not for print), looked at with the Read tool:**
- dl-V5/map/preview_full.png (1600×1553): 60–100° E, 4–40° N. India as claimed (cream); Gilgit-Baltistan and Azad Kashmir (green); Aksai Chin and Shaksgam (pink); Siachen (yellow); the LoC in red dashes; the AGPL in orange; the LAC in blue; lines 139/441 in purple; neighbours grey.
- dl-V5/map/preview_kashmir.png (1600×1190): 72–81° E, 32–37.5° N. The LoC runs from the Jammu end north and east to NJ9842. The LAC runs south from the Karakoram Pass along Aksai Chin's western edge to about 33.4° N, where it meets the claimed frontier.
- dl-V5/map/preview_siachen.png (1200×983): 75.5–78.5° E, 34.6–36.6° N, a zoom on the Siachen triangle. The orange AGPL runs north-west from NJ9842 to Indira Col. The triangle's south-east side (line 432, not drawn) runs to the Karakoram Pass. The purple lines bound Shaksgam.

---

## Pictures fetched

| Saved path | Pixels | What it is (looked at) | Licence basis, and the two-country test | Print |
|---|---|---|---|---|
| /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V5/gaz_1961_721_p0.jpg | 1055×1388 (scale 2) | Gazette of India Extraordinary, 18 May 1961, p. 199. Masthead with the State Emblem between "The Gazette" and "of India"; "THE CRIMINAL LAW AMENDMENT ACT, 1961"; ss.1–3(2) with marginal notes | **India:** a Government work of 1961 (s.28: 60 years from publication), free since 1 January 2022. **US:** the text of a statute is a government edict, not copyrightable [from memory: Compendium III §313.6(C)(2)]; otherwise URAA-restored to the end of 2056. Mark **"URAA: check"** for the page design. **Crop off the masthead emblem** (2007 Rules, r.10) | One column now. For two columns (about 1,200 px wide), the same URL with scale=1 should give a larger image (my estimate; not fetched) |
| dl-V5/map/preview_*.png | as above | our own previews | drawn by the paper from Natural Earth data | not for print; build the print map from the GeoJSON |

---

## Blocked

| Host | Exact URL | What it would have given | Importance (1–3) |
|---|---|---|---|
| indiacode.gov.in (proxy 403). indiacode.nic.in redirects every path there | https://indiacode.nic.in/bitstream/123456789/1578/1/aA1971-69.pdf and https://indiacode.nic.in/handle/123456789/1578 → https://indiacode.gov.in/ | Consolidated current texts of all four Acts. Above all: the State Emblem Act 2005 as enacted; the Emblems and Names Act 1950 and its current Schedule; any amendment of the 1961 Act | 3 |
| www.dst.gov.in (proxy 403). dst.gov.in redirects there | https://www.dst.gov.in/sites/default/files/Final%20Approved%20Guidelines%20on%20Geospatial%20Data.pdf | The 2021 guidelines' clause on India's external boundaries | 3 |
| sahmat.asi.gov.in (not requested; linked from asi.nic.in as "Apply for Filming & Photography") | https://sahmat.asi.gov.in/ | ASI's current filming and photography permission terms | 1 |
| naturalearthdata.com (not on the list; not requested) | its about/terms-of-use page | Natural Earth's public-domain statement, at source | 1 |

**Not found on allowed hosts:**
- Act 50 of 2005 (the State Emblem Act);
- Act 12 of 1950 (Emblems and Names);
- the DST 2021 guidelines in the Gazette;
- Customs Notification 19-Cus of 1976: Gazette mirror searched for 1–20 March 1976, 0 hits.

## Open questions

1. The State Emblem Act 2005 as enacted (ss.3–4 rest on the 2003 Bill), and the 2010 amendment of the 2007 Rules: does Schedule III still allow "any periodical"?
2. The Emblems and Names Act 1950: s.3 and the current Schedule.
3. Any amendment of the Criminal Law Amendment Act 1961 after 1961, including G's "Act 9 of 1990", and its application in Jammu and Kashmir and Ladakh after 2019.
4. The DST 2021 guidelines' clause on external boundaries.
5. Customs Notification 19-Cus (1976), exact wording (G §3.2, still via search).
6. The AMASR Rules after 2001: the 2011 "or take his photographs" deletion, and the r.40 orders for particular places.
7. Editor: draw lines 139 and 441 or not; whether and how to label Siachen; whether to show the smaller claims (Junagadh, Demchok, Barahoti, Kalapani, Sir Creek); the caption's year.
