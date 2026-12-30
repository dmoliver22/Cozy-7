# Issue 008 India: checker V4. What things cost, the month ahead (August 2027), the monsoon

**Tags.** [read at source] = the official page or document itself was opened and read (HTML text, or a PDF's text layer checked against the page image where it matters). [page image seen] = the figure was read on the scanned page image. [not settled: why] = could not be read at source in this round. [via search] = seen only in a WebSearch summary or snippet, page not opened. [our calculation] = computed by my own script (method given). [from memory] = my background knowledge, unchecked.

Checker V4, 30 December 2026. Rounds read: F-regulars.md Parts C and D, E-rains-and-water.md stories 3 and 4.

**Files**
- Downloads (untrusted data): /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V4/ ; request log _requests.log there.
- Scripts (mine): /tmp/claude-0/s/504754327388/scratchpad/issue008/scripts/
  - V4_get.sh (one logged curl request after a 3 s pause; no redirects followed)
  - V4_html2txt.py, V4_links.py (read saved pages, run with python3 -I)
  - V4_eclipse_nasa.py (a line-by-line Python port of NASA's own local-circumstances calculator, SEcirc.js, with NASA's Besselian elements typed in) and V4_eclipse_check.py (validation); output in V4_eclipse_output.txt
  - V4_almanac.py (adapted from the Peru issue's G_almanac.py: Meeus ch. 49 Moon phases; NOAA/Meeus sunrise and sunset) and V4_almanac_check.py (independent PyEphem 4.2.1 check); output in V4_almanac_output.txt

## Method and limits
- **Requests: 44.** 35 curl requests (one of them a form POST, see 1.4; 9 of them failed with connection resets), 8 WebSearches, 1 WebFetch (failed, host outside the network). No 429s, no bot pages.
- Read at source: RBI home page; MoSPI CPI press release for November 2026; the Delhi labour department's minimum-wage page and its order of 15 April 2025 (page image seen); ASI's what's-new list, its order of 2 December 2026 (page image seen) and its copy of the 1959 Rules; DoPT's 2027 holiday OM (page images seen); NASA's eclipse pages for 2 August 2027 (interactive-map page with the Besselian elements, SEcirc.js, the 2021–2030 decade table, the path table); a MoSPI Statistical Year Book chapter on rainfall.
- **Not reachable:** mausam.imd.gov.in (four attempts, all reset; the proxy reported "ws_closed_mid_exchange (the tunnel to the egress proxy closed before the exchange completed)"). So **nothing from IMD was read**. eparlib.sansad.in reset twice. www.delhimetrorail.com redirects every request to the bare host delhimetrorail.com, which is not on the allowlist. Details under Blocked.
- Two [agent-proxy] notices that appeared during my commands (indiacode.gov.in and www.dst.gov.in refused) were not my requests: other agents' traffic.

---

# QUESTION 1. What things cost

## 1.1 RBI reference rate, US dollar and euro

**Question:** the RBI reference rate for the US dollar and the euro, the latest date available, with the exact source URL.

**Answer [read at source]:** https://www.rbi.org.in/ (home page, "Current Rates" box), read 30 December 2026 at 09:39 IST:

> Exchange Rates
> INR / 1 USD : 93.6424
> INR / 1 GBP : 119.6325
> INR / 1 EUR : 99.8837
> INR / 100 JPY : 57.5300
> INR / 1 AED : 25.4958
> INR / 10000 IDR : 50.6499
> INR / 1 RUB* : 1.1407
> (As at 1.00pm of December 29, 2026)
> *(As at 3.00pm of December 29, 2026)
> (Source : FBIL)

- So: **₹93.6424 to the US dollar and ₹99.8837 to the euro, 29 December 2026.** The 30 December rate was not yet published when I read the page (morning, IST).
- **The rate is computed by FBIL (Financial Benchmarks India Ltd), not by the RBI**; the RBI site displays it with "(Source : FBIL)". Print as "the reference rate published on the RBI website (FBIL), 29 December 2026", or simply "₹93.64 to the dollar (29 December 2026)". That FBIL took over the computation from the RBI in 2018 is [from memory].
- The archive page https://www.rbi.org.in/scripts/ReferenceRateArchive.aspx was opened; it is an ASP.NET form (date range, currency boxes) that needs a postback to show figures. I did not submit it; the home page answers the question.

Corrects F-regulars.md: the latest rate is ₹93.6424 (USD) and ₹99.8837 (EUR) on 29 December 2026, not ₹92.3659 / ₹99.2022 on 18 December (round one's figures came from an MSEI archive via search; not re-checked). The rate is FBIL's, shown on the RBI site.

For print: a price from December 2026 will be eight months old in August 2027. Always print the date.

## 1.2 CPI inflation, all India

**Question:** the latest all-India CPI year-on-year inflation; which month.

**Answer [read at source]:** MoSPI (National Statistics Office), "PRESS RELEASE OF CONSUMER PRICE INDEX ON BASE 2024=100 FOR NOVEMBER, 2026", dated 14th December, 2026 (23 Agrahayana, Saka 1948), embargoed till 4:00 PM of 14 December 2026.
URL: https://www.mospi.gov.in/uploads/latestReleases/latest_release_1797244360891_8394876e-f412-48b4-b0b5-0ebbf643aa45_Press_Release_of_CPI_for_November_2026.pdf

> Year-on-year inflation rate based on All India Consumer Price Index (CPI) with base year 2024 for the month of November, 2026 over November, 2025 is 6.17%(Provisional). Corresponding inflation rates for rural and urban are 6.74% and 5.46%, respectively.

> Year-on-year inflation rate based on All India Consumer Food Price Index (CFPI) for the month of November, 2026 over November, 2025 is 9.04% (Provisional). Corresponding inflation rates for rural and urban are 9.20% and 8.75%, respectively.

| | October 2026 (Final) | November 2026 (Provisional) |
|---|---|---|
| CPI inflation, combined | 6.09% | 6.17% |
| CPI inflation, rural / urban | 6.63% / 5.42% | 6.74% / 5.46% |
| Food (CFPI) inflation, combined | 8.94% | 9.04% |
| CPI index, combined (2024=100) | 110.06 | 110.43 |

- Highest division: "Restaurants and accommodation…" 10.73%; food and beverages 8.64% (chart on p. 2).
- Next release: "CPI for December 2026 will be released on 12th January, 2027 (Tuesday) or the next working day in case of 12th being a holiday."
- So **November 2026 is the latest month as of 30 December 2026.** Print "6.17% in the year to November 2026 (provisional; new series, base 2024=100)".

Round one confirmed (F-regulars.md Part C, CPI row): no correction.

## 1.3 Delhi minimum wages; the national floor wage

**Question:** Delhi's minimum wages for unskilled, semi-skilled and skilled workers (latest order, effective date); the national floor-level wage if found on an allowed host.

**Answer, Delhi [read at source; page image seen]:**
- The department's page "Current Minimum Wage Rate", https://labour.delhi.gov.in/labour/current-minimum-wage-rate (site "Last Updated: 29/12/2026"), lists as its newest order:
  > Order No.F.No.(142)/02/MW/VII/Part file/211-241 dated 15/04/2025 for enhancement of Minimum Wages w.e.f. 01/04/2025.
  No later order (October 2025, April 2026 or October 2026) is posted there.
- The order: https://labour.delhi.gov.in/sites/default/files/Labour/generic_multiple_files/da15april2025.pdf (Office of the Commissioner (Labour), Govt of NCT of Delhi; signed K. M. Singh, Joint Labour Commissioner (HQ); date handwritten "15/04/2025"). Read on the page image:
  > And whereas, the Government of National Capital Territory of Delhi after adjustment of the average All India Consumer Price Index Number of the period from July to December, 2024, which is 413.42, an increase of 11.32 points, hereby declares the following Dearness Allowances, which shall be payable for all categories w.e.f 01.04.2025.

| Category | Rate on 01.10.2024 (₹/month) | D.A. from 01.04.2025 (₹/month) | **Per month from 01.04.2025** | **Per day** |
|---|---|---|---|---|
| Unskilled | 18,066 | 390 | **₹18,456** | **₹710** |
| Semi-skilled | 19,929 | 442 | **₹20,371** | **₹784** |
| Skilled | 21,917 | 494 | **₹22,411** | **₹862** |

  Clerical and supervisory staff: non-matriculates ₹20,371 (₹784 a day); matriculates but not graduates ₹22,411 (₹862); graduates and above ₹24,356 (₹937).
- The order says the rates were last fixed by notification 12(142)/02/MW/VII/3636 dated 22/10/2019, with dearness allowance revised each 1 April and 1 October.
- **What to print:** "₹18,456 a month (₹710 a day) for an unskilled worker in Delhi, from 1 April 2025 (Delhi government order of 15 April 2025, the latest on the labour department's website in December 2026)." Under the six-monthly rule newer revisions were due (1 Oct 2025, 1 Apr 2026, 1 Oct 2026), but none is posted on the department's page. A search found secondary sites giving other 2025–26 figures (e.g. "19,234 from October 2025") with no official order behind them [via search]. **Re-check the department's page before press.**

Corrects F-regulars.md: unskilled ₹18,456/₹710 from 1 April 2025 is confirmed at source; semi-skilled ₹20,371 (₹784) and skilled ₹22,411 (₹862) are added. Round one's "conflicting ₹19,846 for Apr 2026" has no support on the department's own page: drop it.

**Answer, national floor wage [not settled: the labour ministry's sites are not on the allowlist]:**
- Searches found no notified national floor wage. The Code on Wages (Central) Rules, 2026 were notified on 8 May 2026 (G.S.R. 343(E)); Rule 10 deals with the floor-wage method; a legal blog last checked 15 July 2026 says no floor wage had yet been notified [via search: prsindia.org, taxmann.com, lawsikho.com]. The old non-statutory "national floor level minimum wage" of ₹176 a day (2017) is [from memory].
- **What to print:** no national figure. Use the Delhi rate, labelled as Delhi's.

## 1.4 Delhi Metro fares

**Question:** the smallest and largest fare, and the date of the last revision.

**Answer [not settled: www.delhimetrorail.com redirects to a host not on the allowlist].** https://www.delhimetrorail.com/fare answered "301" with location https://delhimetrorail.com/fare (bare domain, behind Cloudflare). The bare domain is not on the allowlist, so I did not request it.
- Round one's ₹11 to ₹64, revised 25 August 2025 [press via search] is unchecked.
- **What to print:** either leave the Metro out, or print "₹11–₹64 (fares revised August 2025)" only after the publisher opens https://delhimetrorail.com/fare by hand.

## 1.5 ASI entry fees: the Taj Mahal, Qutb Minar, Red Fort

**Question:** the Taj Mahal fee (Indians, foreigners, the extra for the main mausoleum, whether the Agra authority's toll is included) and one or two other monuments.

**Answer for the fee amounts [not settled].**
- asi.nic.in does not print fees on its monument pages. I read the "Visit Monuments" page (https://asi.nic.in/pages/Monuments), the ticketed-monuments list (https://asi.nic.in/pages/m_category/isTicketed/monument/HQ) and the Taj page (https://asi.nic.in/pages/Agra/HQ/monument, reached by the same form POST, moduleId=74117, that the site's "View" link sends). None gives a fee; tickets are sold on asi.paygov.org.in (not on the allowlist).
- The current fees are set by a 2018 gazette notification. The fee table in that notification was not read: India Code redirects to indiacode.gov.in, which is not allowed.
- www.tajmahal.gov.in/ticketing.aspx (the Agra ASI/ADA site) failed through WebFetch: ENOTFOUND (outside the network).
- A search summary says tajmahal.gov.in gives foreigners ₹1,100 + ₹200 "inclusive of ASI & ADA fees", ₹200 extra for the main mausoleum, under-15s free, closed Fridays; Indians ₹50 [via search]. An India TV report (date unclear) says the ADA would charge a further ₹200 for the main dome on top of the ASI's ₹200 [via search]. Unresolved.

**What I did settle at source:**
- **The legal basis [read at source; page image seen].** ASI order No. F.T-19027/17/2026-M-55574, Monuments Section-I, Dharohar Bhawan, dated 02.12.2026, signed Dr. N. K. Pathak, Director (Monument-II). URL: https://asi.nic.in/admin/whatsnew/download/1172 (listed on https://asi.nic.in/HQ/whatsnew/ as "Closing order of ASI ticketing for Delhi Monuments from 4th December 2026 to 21st March 2027", published 03-12-2026):
  > And whereas the existing entrance fees for ASI-protected monuments are prescribed under Rule 6 of the Ancient Monuments and Archaeological Sites and Remains Rules, 1959, as amended vide Gazette Notification No. G.S.R. 1171(E) dated 4th December 2018;
- **Delhi's ticketed monuments are on a different ticket until 21 March 2027 [read at source; page image seen].** Same order:
  > 1. Standalone ASI ticketing at all 11 ASI-protected ticketed monuments in Delhi, listed in the Table below, shall remain closed for the period from 4th December 2026 to 21st March 2027 (both days inclusive).
  > 2. During the said period, entry to the said monuments shall be permitted exclusively through the authorised India Biennale Pass issued under the unified IAADB 2026-27 ticketing system …
  > (a) One Day Pass: ₹100 (Valid for 1 Day) – for all monuments
  > (b) Three Day Pass: ₹200 (Valid for 3 Days) – for all monuments
  > (c) Week Pass: ₹400 (Valid for 7 Days) – for all monuments
  > (d) Season Pass: ₹3,000 (Valid for Full Season) – for all monuments
  > (e) Premium Pass: ₹10,000 (Valid for Full Season; includes benefits such as parking, guided walkthroughs, and volunteer support) – for all monuments
  > 5. Standalone ASI ticketing shall resume at these monuments on 22nd March 2027 unless extended or modified by further order.

  The 11 monuments: Red Fort, Qutub Minar, Humayun's Tomb, Hauz Khas, Jantar Mantar, Purana Qila, Kotla Firoz Shah, Safdarjung's Tomb, Tughlaqabad Fort, Sultan Garhi Tomb, Khan-i-Khana. The occasion is the India Art, Architecture and Design Biennale at Purana Qila.
- **History [read at source].** ASI's own copy of the 1959 Rules (https://asi.nic.in/pdf/actRules1959.pdf, a 2007 PDF, now out of date) shows Rule 6 as amended in 2001: category A monuments (the Taj group among them), "Citizens of India – Rs. 10/- per head" and "Others - US $ 5 or Indian Rs. 250/- per head". A footnote records that the proviso "Provided that on every Friday, no such fee shall be charged" was omitted by GSR 848(E) of 3.11.2000: **until November 2000, entry to ASI monuments was free on Fridays.** (A seed for Strange but True, if wanted.)

**What to print:** no Taj figure without a check. If the page needs one, the publisher should open https://www.tajmahal.gov.in/ticketing.aspx or the ASI booking site in August 2027, or print "Taj Mahal: about ₹50 for Indians and ₹1,100 for foreigners, plus ₹200 to enter the mausoleum (2026)" marked as unchecked. For Delhi, say that ASI ticketing resumed on 22 March 2027 (if it did).

Corrects F-regulars.md: Part C, Taj row, is still unconfirmed. New: Delhi's 11 ticketed ASI monuments are on the Biennale pass (₹100 a day) from 4 December 2026 to 21 March 2027; the fee schedule in force is G.S.R. 1171(E) of 4 December 2018.

---

# QUESTION 2. The month ahead, August 2027

## 2.1 The central government's holidays (DoPT)

**Answer [read at source; page images seen].** Office Memorandum F.No.12/2/2023-JCA, Government of India, Ministry of Personnel, Public Grievances and Pensions (Department of Personnel and Training), Pers. Policy (JCA) Section, "Dated the 16th July, 2026" (the "16th" is handwritten; zoomed), "Subject: Holidays to be observed in Central Government Offices during the year 2027- reg."
- PDF: https://dopt.gov.in/static/uploads/2026/08/2ffd159748162a48c025f7e6ca5807d5.pdf (6 pages, a scan with a text layer).
- How found: the DoPT site is a JavaScript app. Its own content API (https://dopt.gov.in/cms/wp-json/wp/v2/central_documents/22308) lists the record "Holidays to be observed in Central Government Offices during the year 2027-Regarding", posted 10 August 2026. Its media record names the file on master-dopt.digifootprint.gov.in (not on the allowlist); the same path on dopt.gov.in serves it.

**August and early September 2027, offices in Delhi/New Delhi** (weekdays checked by my script, V4_almanac.py):

| Date | Holiday (as printed) | Kind | Saka date |
|---|---|---|---|
| Sunday 15 August | Independence Day | gazetted (Annexure I, no. 10) | Sravana 24 |
| Sunday 15 August | Milad-un-Nabi or Id-e-Milad (Prophet Mohammad's Birthday) | gazetted (Annexure I, no. 11) | Sravana 24 |
| Sunday 15 August | Parsi New Year's day/Navroz | restricted (Annexure II, no. 17) | Sravana 24 |
| Tuesday 17 August | Raksha Bandhan | restricted (no. 18) | Sravana 26 |
| Wednesday 25 August | Janmashtami (Vaishnav) | gazetted (no. 12) | Bhadra 03 |
| Saturday 4 September | Ganesh Chaturthi/Vinayak Chaturthi | restricted (no. 19) | Bhadra 13 |
| Sunday 12 September | Onam or Thiru Onam Day | restricted (no. 20) | Bhadra 21 |

There is no other August entry in either annexure.

Two paragraphs of the OM that matter here:
> 3.2 No substitute holiday should be allowed if any of the festival holidays, initially declared, subsequently happens to fall on a weekly off or any other non-working day or in the event of more than one festival falling on the same day.

So the three holidays on Sunday 15 August bring **no** day off in lieu.

> 5.1 For offices in Delhi / New Delhi, any change in the date of holidays in respect of Idu'l Fitr, Idu'l Zuha, Muharram and Id-e-Milad, if necessary, depending upon sighting of the Moon, would be declared by the Ministry of Personnel, Public Grievances and Pensions …

So Milad-un-Nabi may move with the Moon.

Outside Delhi, central offices observe 14 compulsory holidays plus three chosen from 12 optional ones; Janmashtami (Vaishnav) and Onam are among the optional holidays (para 3.1).

Round one confirmed (F-regulars.md Part D): the OM number, the date of 16 July 2026, and all August entries. **F's own calculation of Thiruvonam as 12 September 2027 (F_onam.py) matches DoPT's Onam date.** Added: Ganesh Chaturthi on 4 September, and para 3.2 (no substitute day).

## 2.2 The solar eclipse of 2 August 2027 (NASA)

**Type and path [read at source].**
- NASA, "Solar Eclipses: 2021 - 2030" (Fred Espenak), https://eclipse.gsfc.nasa.gov/SEdecade/SEdecade2021.html, row for 2027 Aug 02:
  > 2027 Aug 02 | 10:07:49 | Total | 136 | 1.079 | 06m23s | Africa, Europe, Mid East, w & s Asia [Total:Morocco, Spain, Algeria, Libya, Egypt, Saudi Arabia, Yemen, Somalia]

  The columns are: date, TD of greatest eclipse, type, Saros series, eclipse magnitude, central duration, region of visibility.
- Interactive map page: https://eclipse.gsfc.nasa.gov/SEgoogle/SEgoogle2001/SE2027Aug02Tgoogle.html
  > In this case, the Greatest Duration is 06m23.2s.
  - Greatest Eclipse marker at 25.50495°N, 33.18262°E; Greatest Duration marker at 26.81642°N, 31.13257°E (both in Egypt's Nile valley region).
  - ΔT used: 71.7 s.
- Path table: https://eclipse.gsfc.nasa.gov/SEpath/SEpath2001/SE2027Aug02Tpath.html (2-minute steps). It shows:
  - the path beginning at sunrise in the Atlantic (first tabulated point 08:26 UT);
  - crossing the Strait of Gibraltar about 08:48 UT (central line 35°43′N, 5°01′W);
  - maximum duration about 10:00–10:02 UT (central line 26°53′N 31°01′E to 26°29′N 31°41′E; 06m23.2s; path width 257 km; Sun 81° up);
  - ending at sunset in the southern Indian Ocean, about 12½°S 90½°E, just after 11:48 UT. It passes well south of India: at its nearest, about 11:40 UT, the central line (3°54′S 70°52′E) is roughly 1,500 km south-west of Kanyakumari [our arithmetic from the table].
  - **The total path does not reach India.**
- Greatest eclipse 10:07:49 TD; minus ΔT of 71.7 s that is 10:06:37 UT = **15:36:37 IST**.
- NASA's terms, on the same page:
  > Permission is freely granted to reproduce this data when accompanied by an acknowledgment: "Eclipse Predictions by Fred Espenak, NASA's GSFC"

**Local circumstances for Indian cities [our calculation from NASA's elements].**
- NASA publishes no city table for this eclipse. Its page computes local circumstances in the browser with SEcirc.js. I ported that code line by line to Python (V4_eclipse_nasa.py), with NASA's Besselian elements from the page.
- **Validation:** at NASA's Greatest Duration point the port gives totality 6m23.1s (NASA: 06m23.2s) and a Moon/Sun diameter ratio of 1.0790 (NASA: 1.079). Luxor (25.687°N 32.640°E) gets 6m20s of totality.
- Times are rounded to the minute; IST = UT + 5:30; Sun altitudes geometric, at sea level. "Magnitude" = fraction of the Sun's diameter covered; "obscuration" = fraction of its area.

| City (point used) | Partial eclipse begins | Maximum | Ends | Magnitude | Obscuration | Sun's altitude at end |
|---|---|---|---|---|---|---|
| Delhi (India Gate, 28.613°N 77.230°E) | 15:54 | 16:29 | 17:03 | 0.169 | 8% | 27° |
| Mumbai (CSMT, 18.940°N 72.836°E) | 15:47 | 16:42 | 17:32 | 0.432 | 32% | 22° |
| Kolkata (Esplanade, 22.565°N 88.351°E) | 16:14 | 16:44 | 17:12 | 0.138 | 6% | 14° |
| Chennai (Fort St George, 13.080°N 80.288°E) | 16:03 | 16:54 | 17:42 | 0.452 | 35% | 12° |

- **The Sun does not set during the eclipse in any of the four cities.** It is still at least 12° up when the eclipse ends.
  - Sunsets on 2 August [our calculation, V4_almanac.py]: Delhi 19:11, Mumbai 19:13, Kolkata 18:17, Chennai 18:35.
  - So the eclipse ends between 53 minutes (Chennai) and over two hours (Delhi) before sunset.
- The other cities (same method): Kanyakumari 16:02–17:00–17:52, magnitude 0.613; Bengaluru 15:59–16:53–17:43, 0.493; Ahmedabad 15:45–16:35–17:22, 0.350; Srinagar 15:49–16:18–16:46, 0.106; Guwahati 16:26–16:40–16:53, 0.028.
- [Corrected in V6: the far north-east misses it, because the Sun sets there first.] The eclipse is partial in most of India: the deepest is in the far south (Kanyakumari, 61% of the diameter), the shallowest in the north-east.

Round one confirmed (F-regulars.md Part D, eclipse table): F's PyEphem times and magnitudes agree with NASA's elements to within one minute and 0.01; the small differences are rounding. F's "over six minutes of totality near Luxor" is confirmed: 6m20s at Luxor, 6m23s at greatest duration. Added: the path countries, Saros 136, obscurations, and that the Sun stays up.

**Pictures:** none fetched. NASA's global map (SEplot GIF) is a world map and would need G's map check. A drawing by the paper is better: four Sun discs with the "bite" sized by each city's magnitude, plus a safety line.

## 2.3 Moon phases, August 2027, and Delhi's sunrise and sunset [our calculation]

**Moon phases.**
- Method: Meeus, *Astronomical Algorithms* (2nd ed.), ch. 49, in V4_almanac.py (copied from the Peru issue's G_almanac.py and adapted to IST; ΔT = 70 s).
- Cross-check: PyEphem 4.2.1 (V4_almanac_check.py, independent VSOP87/ELP code) agrees to the minute.

| Phase | IST |
|---|---|
| New moon | Monday 2 August, 15:35 (the eclipse: greatest eclipse 15:36 IST) |
| First quarter | Monday 9 August, 10:24 |
| Full moon | Tuesday 17 August, 12:58 (the day of Raksha Bandhan, the Shravan full moon) |
| Last quarter | Wednesday 25 August, 07:57 (Janmashtami) |
| New moon | Tuesday 31 August, 23:11 |
| (First quarter) | Wednesday 8 September, 00:01 |

**Delhi sunrise and sunset.**
- Method: NOAA/Meeus, Sun's centre at −0.833° (34′ refraction plus semi-diameter), India Gate 28.6129°N 77.2295°E.
- PyEphem gives the same times to within 3 seconds.

| Date | Sunrise | Sunset | Daylight |
|---|---|---|---|
| Sunday 1 August 2027 | 05:42 | 19:12 | 13 h 30 min |
| Sunday 15 August 2027 | 05:50 | 19:01 | 13 h 11 min |
| Tuesday 31 August 2027 | 05:58 | 18:44 | 12 h 46 min |

(15 August: sunset 19:00:51, which rounds to 19:01; F printed 19:00. Use 19:01.) At Safdarjung (28.58°N 77.20°E) every time is within 11 seconds of these.

**Check against a published table [not settled: no published table on an allowed host].** IMD's city pages (mausam.imd.gov.in) were unreachable, and one archive.org search for printed Indian sunrise tables found nothing. The check is therefore between two independent programs (agreement within 3 seconds), not against a published table. For the record, my scripts give Delhi (India Gate) sunrise 07:13 and sunset 17:34 IST for 30 December 2026: anyone can compare that against IMD's Delhi page on that date.

Round one confirmed (F-regulars.md Part D): every Moon phase and the 1 and 31 August sun times. The 15 August sunset is 19:01, not 19:00 (rounding).

---

# QUESTION 3. The monsoon (IMD)

**Answer [not settled: mausam.imd.gov.in unreachable].** Four requests to mausam.imd.gov.in (the 2020 press release ×3, the home page ×1) all ended in a connection reset during the TLS handshake. The proxy's diagnosis: "ws_closed_mid_exchange (the tunnel to the egress proxy closed before the exchange completed)". This is not a policy refusal, and not a 429 or bot page; the site did not answer the egress proxy. I stopped after four attempts.

**Normal dates of onset and withdrawal (2020 revision).** Nothing new read at source. Search summaries of IMD's own documents [via search] say:
- the 2020 release states "monsoon onset over Kerala remains the same, i.e., 1 June";
- normal onset dates were revised with 1961–2019 data, and withdrawal dates with 1971–2019 data.

  The figures of 8 July (whole country covered), about 17 September (withdrawal begins in the north-west) and 15 October (withdrawal complete) remain round one's [press via search]. The PDF to read is https://mausam.imd.gov.in/backend/assets/press_release_pdf/IMD_Press_release_new_onset_and_withdrawal_dates%28Final%29.pdf.

**Long-period average and share of the year.**
- Not read at IMD. Search summaries of IMD's press release of 14 April 2022 (https://internal.imd.gov.in/press_release/20220414_pr_1572.pdf, a host not on the allowlist) say [via search]:
  - the June–September all-India normal for **1971–2020 is 868.6 mm (87 cm)**, replacing 880.6 mm (1961–2010);
  - the **annual normal is 1,160.1 mm**, replacing 1,176.9 mm;
  - the season gives **74.9%** of the annual rainfall (IMD's Table 1(b));
  - the new normals apply from the 2022 season.
- At source, on an allowed host, I read only an older government statement. MoSPI, *Statistical Year Book India*, ch. 34 "Rainfall" (PDF created 2011), https://www.mospi.gov.in/sites/default/files/Statistical_year_book_india_chapters/Rainfall-writeup.pdf [read at source]:
  > In India, more than 75 % of annual rainfall is received during the south-west monsoon season.

  The same chapter defines the categories: "When the rainfall for the monsoon season of June to September for the country as a whole is within 10% of its long period average, it is categorized as a "Normal" monsoon. It is categorized as "Excess" monsoon, if it is above 110 % of long period average and "Deficient", if it is below 90% of long period average."

  It does not state its base period. Its "more than 75 %" and the 74.9% for 1971–2020 differ only at the margin.
- **What to print:** "about three-quarters of India's rain falls in June–September" (MoSPI; IMD's 1971–2020 normals put it at 75%). Print "87 cm" or "868.6 mm" only with "IMD normal for 1971–2020", and only after the IMD release is read. For the dates: print "around 1 June in Kerala" with confidence; print the whole-country and withdrawal dates only after a check, or write "by early July" and "from mid-September".

**Cherrapunji/Mawsynram records: no IMD statement read [not settled: IMD unreachable].** E-rains-and-water.md story 3 stands as it is, resting on WMO figures seen via search.

Corrects E-rains-and-water.md §4.3: the earlier season normal replaced in 2022 was 880.6 mm (1961–2010) and the earlier annual normal 1,176.9 mm [via search]; the 2022 IMD press release is at internal.imd.gov.in (not allowed). No IMD figure is yet read at source.

---

# Blocked

| Host | Exact URL | What happened | What it would give | Importance (1 = high) |
|---|---|---|---|---|
| mausam.imd.gov.in | https://mausam.imd.gov.in/backend/assets/press_release_pdf/IMD_Press_release_new_onset_and_withdrawal_dates%28Final%29.pdf ; https://mausam.imd.gov.in/ | 4 attempts, connection reset ("ws_closed_mid_exchange"); stopped | the 2020 normal dates; IMD's normals; city sunrise for the check; any official Cherrapunji/Mawsynram statement | 1 |
| internal.imd.gov.in | https://internal.imd.gov.in/press_release/20220414_pr_1572.pdf (and _pr_1573, Hindi) | not on the allowlist; not requested | the 1971–2020 normals (868.6 mm; 1,160.1 mm; 74.9%) at source | 1 |
| eparlib.sansad.in | https://eparlib.sansad.in/bitstream/123456789/954647/1/AU4377.pdf | 2 attempts, connection reset | a Lok Sabha answer that a search tied to the monsoon dates (content unseen) | 3 |
| delhimetrorail.com | https://delhimetrorail.com/fare (www.delhimetrorail.com/fare redirects here) | the bare host is not on the allowlist; not requested | the fare slabs and the date of the last revision | 2 |
| www.tajmahal.gov.in | https://www.tajmahal.gov.in/ticketing.aspx | WebFetch ENOTFOUND (outside the network); one attempt | Taj fees, the ASI/ADA split, the mausoleum fee | 1 |
| asi.paygov.org.in | https://asi.paygov.org.in/asi-webapp/#/ticketbooking | not requested (not on the list) | current fees for every ticketed monument | 2 |
| indiacode.nic.in → indiacode.gov.in | https://indiacode.nic.in/handle/123456789/13053 (301 to https://indiacode.gov.in/) | the redirect target is not allowed; not followed | the AMASR Rules with G.S.R. 1171(E) (2018 fee table) | 2 |
| egazette.gov.in | G.S.R. 1171(E), 4 December 2018 | not requested | the fee table itself | 2 |
| labour.gov.in / clc.gov.in | — | not requested (not on the list) | whether a national floor wage has been notified | 3 |
| master-dopt.digifootprint.gov.in | https://master-dopt.digifootprint.gov.in/static/uploads/2026/08/2ffd159748162a48c025f7e6ca5807d5.pdf | not requested; the same file was read on dopt.gov.in | — | — |

# Open questions
1. **Delhi minimum wage:** has Delhi issued any DA order after 15 April 2025 (due each 1 April and 1 October)? Re-check the department's page in mid-2027.
2. **Taj Mahal, Qutb Minar and Red Fort fees** (G.S.R. 1171(E), 2018, and any later change; the ADA toll): read on tajmahal.gov.in or the ASI booking site. Also confirm that ASI ticketing in Delhi resumed on 22 March 2027.
3. **Delhi Metro fares:** the publisher opens https://delhimetrorail.com/fare.
4. **IMD:** the 2020 dates release and the 2022 normals release, by hand, or in a later round if the site answers.
5. **Milad-un-Nabi 2027:** the date depends on the Moon (OM para 5.1); 15 August is DoPT's planning date.
6. **A published sunrise table** (IMD or the Positional Astronomy Centre) for one August 2027 date, if the paper wants one more check.

# Requests (count)
- curl: 35 (#1–#35 in _requests.log): 26 answered (two of them 301 redirects not followed), 9 connection resets (labour.delhi.gov.in ×1 then fine; eclipse.gsfc.nasa.gov ×1 then fine; mausam.imd.gov.in ×4; eparlib.sansad.in ×2).
- WebSearch: 8. Topics:
  - Taj fee;
  - G.S.R. 1171(E);
  - the Delhi minimum wage;
  - the floor wage;
  - IMD normals (×2);
  - the monsoon dates;
  - the India Code handle.
- WebFetch: 1 (tajmahal.gov.in; failed).
- **Total: 44.**
