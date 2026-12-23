# Issue 005 Iceland: second-round check of the regular pages. Strange but True (p. 3), the Map and numbers (pp. 8–9), the Table, the month ahead and prices (p. 14), Games (p. 15)

Tags: [primary] the document itself · [institutional] museum, university, government, national archive or library · [scholarly] peer-reviewed or academic book · [press] · [Wikipedia-only] · [enthusiast/unverified]; suffix "via search" = seen only in a search-engine snippet or summary, page not opened; [calculated] = worked out by me, method given; [unverified: memory] = not checked against any source this session. Verdicts: CONFIRMED / CORRECTED (with the right wording) / NOT FOUND (what I tried). Checker V5, 22 December 2026. Downloads (untrusted data): /tmp/claude-0/s/504754327388/scratchpad/issue005/v5/. Request log: /tmp/claude-0/s/504754327388/scratchpad/issue005/v5/_requests.log. Scripts: /tmp/claude-0/s/504754327388/scratchpad/issue005/scripts/v5_get.sh, v5_almanac.py.

## Method and limits

- 61 curl requests (log above), 24 web searches, and one package install from PyPI (the PyEphem astronomy library, used offline for the almanac; not a research request).
- Read directly: Statistics Iceland (www.hagstofa.is: population RSS feed and releases, December CPI), Strætó (www.straeto.is), Reykjavík City (reykjavik.is: pool fees, dog page), the Government Offices (www.stjornarradid.is: 2005 report on the names law; Ring Road news 24 June 2026; milk-price page), the Icelandic Met Office (en.vedur.is: 15 station pages, the volcano and Hekla pages, the 2025 glacier newsletter), NASA Image Library, Wellcome IIIF, archive.org (Murray 1913; Weekley 1921), and, from first-round downloads, Skeat 1911 and Linnaeus/Smith 1811 (Gutenberg).
- **Blocked this round (see end):** timarit.is answers every request with a captcha page ("Öryggisathugun", HTTP 403); www.althingi.is answers with a Cloudflare challenge ("Just a moment…", 403); www.sedlabanki.is redirects to sedlabanki.is, which the proxy refuses; almanak.hi.is reset the connection twice. So **none of the newspaper or parliamentary dates for Strange but True could be read in the original**: they rest on government pages I could read where possible, otherwise on search snippets, tagged as such.
- Icelandic quotations are given with our translation, marked [our translation]. The 2005 names-law report and 2026 official pages are modern; only short phrases are quoted.

---

## 1. STRANGE BUT TRUE: the dates

### 1a. Beer: prohibition, Spanish wine, spirits, beer day
| Claim (plan/ledger) | What the sources say | Verdict |
|---|---|---|
| Prohibition in force from 1 January 1915, after a 1908 referendum | Grapevine (29 Sep 2025): Icelanders "voted for a hardcore, full-alcohol ban. It eventually went into effect in 1915" [press via search: https://grapevine.is/food-main/2025/09/29/beer-ban-years-why-was-beer-banned-for-74-years/]. The day (1 January) not seen in any source this round. | CONFIRMED for the year (via search); print "1915", not the day |
| Plan: "wine came back in **1921** because Spain would not buy Icelandic fish otherwise" | Search summaries of Althingi debates of 1922–23 (35th session, e.g. https://www.althingi.is/altext/raeda/35/276.html) speak of Spain's demand and of the salt-fish trade, and of a bill to codify an exemption for wine of no more than 21% alcohol; an English summary says "the ban on wine was lifted in 1922" [institutional via search; press via search]. Nothing found for 1921. | CORRECTED: **1922**, with the hedge "in 1922, after Spain threatened to stop buying Icelandic salt fish" (via search; the Althingi text itself was not readable) |
| Spirits legal again from 1935, after a 1933 referendum | Guide to Iceland: "From 1935 until 1989 the prohibition only applied to 'strong' beer (more than 2,25%)" [press via search]; ÁTVR's own history page (vinbudin.is, not on the allowlist) seen only as a search result. | CONFIRMED (via search) |
| Beer legal from 1 March 1989 under an act of 1988 | Search snippet of an Althingi paper of the 111th session (https://www.althingi.is/altext/111/s/0194.html): "38/1988 var áfengislögunum breytt þannig að frá 1. mars 1989 verður sala og veitingar áfengs öls ekki lengur óheimil" [by Act 38/1988 the alcohol act was changed so that from 1 March 1989 the sale and serving of strong beer will no longer be forbidden: our translation] [institutional via search]. The bill was 293. mál of the 110th session. The page itself answered with a Cloudflare challenge. | CONFIRMED (via search): **Act no. 38/1988; beer on sale from 1 March 1989**. The passing date in May 1988 not seen |

### 1b. Television on Thursdays and in July
| Claim | Sources | Verdict |
|---|---|---|
| Sjónvarpið began 30 September 1966 | RÚV's own archive programme "Opnun sjónvarpsins 1966" (https://www.ruv.is/sjonvarp/spila/flakkad-um-fyrsta-starfsar-sjonvarpsins/39971/bt65pr): "Vilhjálmur Þ. Gíslason útvarpsstjóri … lýsir því yfir að sjónvarp Ríkisútvarpsins sé hafið þann 30. september 1966" [the director-general declares that the State Broadcasting Service's television has begun, 30 September 1966: our translation] [institutional via search] | CONFIRMED (via search) |
| No TV on Thursdays until 1987 | English Wikipedia (RÚV TV channel): Sjónvarpið "ended the era of television-free Thursdays on 1 October 1987", a year after Stöð 2 broke its monopoly [Wikipedia-only via search; agrees with the first round's LSE thesis and Iceland Review 2007, also via search] | CONFIRMED (via search): **until 1 October 1987**. "From when": NOT FOUND. No source says when the Thursday break began. The service opened in 1966 with fewer evenings a week, so print "for most of its first twenty years", not "from 1966" |
| No TV in July until 1983 | First round: LSE thesis "Until 1983, the month of July was television-free"; RÚV English radio, July broadcasts began in 1983 [scholarly/institutional via search]. This round: a search fragment only. | CONFIRMED (via search, two independent sources): **July without television until 1983** (1983 was the first July with broadcasts) |
| The timarit.is TV schedules of September–October 1987 | timarit.is blocked by captcha | NOT FOUND |

### 1c. The Reykjavík dog ban
| Claim | Sources | Verdict |
|---|---|---|
| Plan: "Reykjavík banned dogs from 1924" | A Reykjavík Health Authority (Heilbrigðiseftirlit Reykjavíkur) opinion on a dog-keeping bill, on fundur.reykjavik.is (not on the allowlist), seen as a search summary: a ban in Reykjavík from 1924; in 1984 the rules were changed so that owners could apply for an exemption permit under strict conditions; dog-keeping allowed in 2006 [institutional via search]. The enabling national law is given as Act no. 8/1924, later replaced (the 1953 act on dog-keeping and hydatid disease, althingi.is/lagas/…/1953007.html) [institutional via search]. reykjavik.is's own dog page (https://reykjavik.is/thjonusta/hundahald-og-hundaeftirlit, read) has no history. | CONFIRMED for 1924 (via search). CORRECTED for the end: **eased in 1984 (permits), lifted in 2006**. Print "From 1924 dogs were banned in Reykjavík; from 1984 you could keep one with a special permit; the ban went in 2006." The 1924 by-law text: NOT FOUND (timarit, althingi blocked) |

### 1d. The names committee and the Personal Names Act
- Source read: Eftirlitsnefnd með mannanafnalögum, *Lokaskýrsla til dómsmálaráðherra* (final report to the Minister of Justice), March 2005, https://www.stjornarradid.is/media/innanrikisraduneyti-media/media/Skyrslur/Eftirlitsnefnd___med_mannanafnalogum_skyrsla.pdf [institutional, read].
  - The 1925 names act (nr. 54/1925) held for nearly seventy years, "til 1. nóvember 1991 er lög um mannanöfn, nr. 37/1991, leystu þau af hólmi" [until 1 November 1991, when the Personal Names Act no. 37/1991 replaced it: our translation].
  - Among its new provisions: "skipun mannanafnanefndar sem fékk það hlutverk að semja mannanafnaskrá og skera úr ágreiningi um mannanöfn" [the appointment of a names committee, given the task of compiling a register of names and settling disputes over names: our translation]; also "mannanafnanefnd sett á laggirnar með mannanafnalögunum frá 1991" [the committee was set up by the names act of 1991].
  - Public criticism (the 1991 act barred all first names of foreign origin unless established in Icelandic) led to a new act, "nr. 45/1996, samþykkt vorið 1996 og gengu í gildi 1. janúar 1997" [no. 45/1996, passed in spring 1996, in force 1 January 1997].
  - Committee: three members, appointed for four years, on the nomination of the University of Iceland's faculties of humanities and of law and the Icelandic Language Committee (as of 2005).
- Verdict: **CONFIRMED: the committee dates from the 1991 act (no. 37/1991, in force 1 November 1991); the present act is no. 45/1996, in force 1 January 1997.** "Since 1991" is safe. The phone book listed by first name: not checked.

### 1e. Geysir's first written name (1647)
- Wikipedia's "Geysir" cites Jones & Renaut (2021) for "first mentioned in written sources in 1647" [Wikipedia-only via search]. Other web pages (not identified with certainty; possibly the Environment Agency's Geysir page, ust.is, not on the allowlist) say the place-name first appears in the 18th century [via search]. Jones & Renaut's text could not be reached; no 17th-century document was seen.
- What I could check myself: von Troil's 1780 map (Wellcome, below) prints **"Geiser"** above "Haukadal" and "Laugervatn" (seen at full resolution) [primary].
- Verdict: **NOT FOUND** (1647 unverified, and contradicted by other sources). Print "by the 1700s travellers knew it as Geysir; a 1780 English map marks it 'Geiser'", or cut the date.

---

## 2. NUMBERS FOR THE MAP PAGE

| Number | Source and words | Verdict |
|---|---|---|
| Population | Statistics Iceland, release 13 Nov 2026, "Landsmönnum fjölgaði um 1.210 á þriðja ársfjórðungi": "Í lok þriðja ársfjórðungs 2026 bjuggu 397.710 manns á Íslandi" [at the end of the third quarter of 2026, 397,710 people lived in Iceland: our translation]. https://hagstofa.is/utgafur/frettasafn/mannfjoldi/mannfjoldinn-a-3-arsfjordungi-2026/ (RSS text read). The official annual count: "Mannfjöldi á Íslandi var 394.324 þann 1. janúar 2026" (release 12 Mar 2026, read: https://www.hagstofa.is/utgafur/frettasafn/mannfjoldi/mannfjoldi-1-januar-2026/) [institutional] | CONFIRMED 394,324 (1 Jan 2026); latest **397,710 (30 Sep 2026)**. The 1 January 2027 figure is normally published in March: take it at press time if out |
| Reykjavík | Same release of 12 Mar 2026: "Reykjavík var fjölmennasta sveitarfélagið með 139.804 íbúa" [institutional, read] = 35.5% of 394,324 [calculated] | CONFIRMED: **139,804 on 1 January 2026** |
| Capital area (höfuðborgarsvæðið) | Release of 13 Nov 2026: "Á höfuðborgarsvæðinu bjuggu 253.680 manns en 144.030 á landsbyggðinni" [253,680 in the capital area and 144,030 in the rest of the country: our translation] = 63.8% [calculated]. End of 2025: 252,080 of 394,530 (63.9%) | CORRECTED from "about two-thirds" to "**nearly two in three (253,680 people, September 2026)**" |
| Area of Iceland | Nordic Council (norden.org, "Staðreyndir um Ísland"): 103,492 km², of which 2,656 km² lakes and rivers [institutional via search]. Hagstofa's land-description page (read) has no figure in its static text. | "About **103,000 km²**" CONFIRMED (via search). The National Land Survey's own figure NOT FOUND (lmi.is not on the allowlist) |
| Hvannadalshnúkur | National Land Survey (LMÍ) paper on summit heights (www-gamli.lmi.is PDF, via search): GPS survey of 2005 gives **2,110 m**, "not 2,119 m" as long taught; also cited as *Jökull* 62 (2012) [institutional via search]. The Met Office once listed a summit station at 2,109.6 m (station "hvann"; its page now says "Information about the station … was not found", read). An informal 2026 survey by a private firm (Loftmyndir) gave 2,108 m (Morgunblaðið, 23 Sep 2026, via search). | CORRECTED to "**2,110 m (measured 2005)**"; 2,109.6 m is the same survey, more decimals. Note in small type: an unofficial 2026 measurement found it nearly 2 m lower |
| Vatnajökull | Not read in an official source. Via search: IMO glacier newsletter 2023: all Iceland's glaciers 10,220 km² in 2023, down 90 km² since 2021 (https://www.vedur.is/gogn/joklar/utgafa/frettabref/frettabref-joklar-newsletter-glaciers-iceland-2023-screen.pdf); *Jökull* (2020): Vatnajökull lost 1,069 km² in about 1890–2019, 12% of its Little Ice Age maximum [institutional/scholarly via search]. That implies about 7,840 km² in 2019 [calculated]. The 2025 newsletter (read, 20 MB PDF) gives no area figure in its text. | NOT FOUND officially. Recommend "**about 7,800 km² (2019), and shrinking**". The ledger's 7,700 km² (2021, a tourism board) is not contradicted but not confirmed |
| Volcanic systems | en.vedur.is "Main Icelandic volcanoes" (read) defines a volcanic system but gives no count. Via search: 32 (Catalogue of Icelandic Volcanoes, as cited by Guide to Iceland), 33 (Perlan), "around 30" (UK Met Office), about 41 including submarine systems (Natural Science Institute) | NOT FOUND in the Catalogue itself (icelandicvolcanoes.is not on the allowlist). Print "**about 30 active volcanic systems**" |
| Hekla (bonus) | IMO: "central volcano rising to 1490 m.a.s.l. … has erupted 23 times in historical time, with its last eruption occurring in 2000" https://en.vedur.is/volcanoes/about-volcanoes/hekla/ [institutional, read] | Use as printed |
| Route 1 | Wikipedia: 1,322 km [Wikipedia-only via search]; Ministry of Infrastructure, 24 Jun 2026: "Hringvegurinn styttist um 12 kílómetra í dag þegar nýr vegarkafli um Hornafjörð … var tekinn í notkun" [the Ring Road became 12 km shorter today when the new section at Hornafjörður opened: our translation] https://www.stjornarradid.is/efst-a-baugi/frettir/stok-frett/2026/06/24/Nyr-hringvegur-um-Hornafjord-Tolf-kilometra-stytting-og-einbreidum-brum-faekkar-um-thrjar/ [institutional, read]. Single-lane bridges on the Ring Road down from 29 to 26. | CORRECTED: "**about 1,310 km (2026)**" [calculated from 1,322 − 12]. Vegagerðin's own total NOT FOUND |
| Arctic Circle on Grímsey | Latitude = 90° − obliquity of the ecliptic. IAU 2006 mean obliquity for mid-2027: 23.4357°, so the circle is at **66°33′51″ N (66.5643°)**; it moves north about **14.5 m a year** (obliquity falls 46.84″ a century) [calculated]. Nutation makes the true line wobble a few hundred metres either way over 18.6 years, which is why the Orbis et Globus sphere (placed 2017) was once moved south (Arctic Coast Way, via search). The circle is expected to leave Grímsey around 2047 (Iceland Monitor, 27 Jun 2019, via search). The IMO Grímsey station is at 66°32.627′ N, about 2.3 km south of the line [calculated]. | CONFIRMED: "**moving north about 15 m a year**"; "crosses the north of the island" |

---

## 3. COORDINATES (decimal degrees, WGS84, west negative)

Source key: **IMO** = Icelandic Met Office station page, https://en.vedur.is/weather/stations/?s=<code>, read 22 Dec 2026 (the page gives degrees and decimal minutes plus decimals; longitudes are printed unsigned, all west); **NE** = Natural Earth 1:10m populated places (local file, public domain; low precision); **approx.** = from memory, not checked, ±0.01–0.02°: verify on a map before drawing.

| Place | Lat | Lon | Source |
|---|---|---|---|
| Heimaey town (Vestmannaeyjabær) | 63.44 | −20.28 | IMO vestb, 63.4359, −20.2758 (in town) |
| Eldfell (summit) | 63.43 | −20.25 | approx. |
| Surtsey | 63.30 | −20.60 | IMO surte, 63.2993, −20.5995 (on the island, 36 m) |
| Laki (middle of the crater row, at the mountain) | 64.07 | −18.23 | approx. |
| Kirkjubæjarklaustur | 63.79 | −18.05 | approx. for the village; IMO klaus station "Stjórnarsandur" is at 63.7930, −18.0119, about 2 km east |
| Hekla (summit) | 63.98 | −19.67 | approx. (IMO's Hekla page gives no coordinates) |
| Þingvellir (Lögberg) | 64.26 | −21.13 | approx.; the IMO Þingvellir station (tingv) is at 64.2807, −21.0875, about 3 km NE |
| Reykholt (Borgarfjörður) | 64.66 | −21.29 | approx. |
| Reykjavík (centre) | 64.14 | −21.94 | IMO hljom (Hljómskálagarður park by the Tjörn), 64.1411, −21.9436; NE gives 64.15, −21.95 |
| Höfði | 64.15 | −21.92 | approx. |
| Bessastaðir | 64.11 | −22.00 | approx. |
| Grindavík | 63.84 | −22.42 | IMO grvik, 63.8438, −22.4170 |
| Eldey | 63.74 | −22.96 | approx. |
| Geysir | 64.31 | −20.30 | approx. (first round: 64.3137, −20.2995, Wikipedia-only) |
| Askja (Öskjuvatn) | 65.03 | −16.75 | approx. |
| Húsavík | 66.04 | −17.33 | IMO husvk, 66.0418, −17.3281 |
| Krafla | 65.69 | −16.77 | IMO krafl, 65.6945, −16.7748 (station at 455 m; Víti crater is about 3 km NNE, approx. 65.72, −16.75) |
| Grímsey | 66.54 | −18.02 | IMO grimy, 66.5438, −18.0167 |
| Bjarnarhöfn | 65.00 | −22.96 | approx. |
| Glaumbær (Skagafjörður) | 65.61 | −19.51 | approx. |
| Skálholt | 64.13 | −20.53 | IMO skalh, 64.1323, −20.5308 |
| Papey | 64.59 | −14.17 | IMO papey, 64.5911, −14.1747 |
| Hvannadalshnúkur | 64.01 | −16.68 | approx. |
| Keflavík (town) | 64.02 | −22.57 | NE 64.0166, −22.5666 (low precision) |
| Akureyri | 65.69 | −18.10 | IMO akurk (Krossanesbraut, north edge of town) 65.6961, −18.1113; town centre approx. 65.68, −18.09 |
| Ísafjörður | 66.06 | −23.17 | IMO isafj, 66.0596, −23.1699 |
| Laugarvatn | 64.22 | −20.73 | approx. |
| Hveragerði | 64.00 | −21.19 | approx. |
| Þorlákshöfn | 63.86 | −21.38 | approx. |
| Flatey (Breiðafjörður) | 65.37 | −22.93 | IMO flatb, 65.3719, −22.9286 |
| Snæfellsjökull (summit) | 64.81 | −23.78 | approx. |
| Mývatn | 65.60 | −17.00 | approx. lake centre; IMO myvtn station 65.6193, −16.9768 on the lake shore |
| Laugarbrekka (Snæfellsnes, by Hellnar) | 64.75 | −23.66 | approx. |

Where the IMO points agree with the first round's memory list: Grindavík, Húsavík, Papey, Skálholt, Ísafjörður within 0.02°. Nothing found to move the memory points by more than that, but 15 of the 33 remain unchecked.

---

## 4. THE MONTH AHEAD · MAY 2027

almanak.hi.is reset the connection twice: **the University almanac could not be read**. All times are **calculated** with PyEphem 4.2.1 (VSOP87/ELP planetary theory; US Naval Observatory convention: sun's upper limb, 34′ refraction). Iceland keeps UTC all year, so the times are UTC and local. Place: IMO Reykjavík Hljómskálagarður, 64.1411 N, 21.9436 W. They agree with the first round's separate calculation to within 1 minute (sun) and 2 minutes (moon).

| Reykjavík | Sunrise | Sunset | Day | Civil twilight |
|---|---|---|---|---|
| Sat 1 May 2027 | 05:01 | 21:51 | 16 h 50 min | 03:52 to 23:01 |
| Sat 15 May 2027 | 04:14 | 22:37 | 18 h 23 min | 02:33 to 00:22 (16 May) |
| Mon 31 May 2027 | 03:26 | 23:27 | 20 h 00 min | none: light all night |

- Solar noon about 13:25 all month. No civil darkness (sun never more than 6° down) from the night of 19–20 May to the night of 23–24 July 2027 [calculated].
- **Moon (UTC):** new moon Thu 6 May 10:59; first quarter Thu 13 May 04:44; full moon Thu 20 May 10:59; last quarter Fri 28 May 13:58 (next new moon Fri 4 June 19:40) [calculated]. Correct the first round's 04:42 to 04:44.
- **Days:** Easter 2027 is 28 March [calculated, Gregorian computus]. Sat 1 May, Labour Day; Thu 6 May, Ascension (Easter + 39); Sun 9 May, Mothers' Day (second Sunday in May); Sun 16 and Mon 17 May, Whit Sunday and Whit Monday (Easter + 49, + 50). Dates CONFIRMED [calculated]; which days are statutory public holidays and the Mothers' Day custom are [unverified: memory] (the law is on althingi.is, blocked).
- **Seamen's Day:** the first Sunday of June 2027 is **6 June** [calculated]; Whit Sunday is in May, so the usual exception (moved a week when it falls on Whit Sunday) does not arise. The rule itself is [unverified: memory]: the act is on althingi.is, blocked.
- **Grímsey midnight sun:** at the IMO station (66.5438 N) the sun last sets at 01:01 on 6 June (rising again at 01:20) and **does not set from 6 June to 5 July 2027**; on the island's northern tip (approx. 66.566 N) from 5 to 6 July [calculated]. On 31 May it still sets at 00:14 (1 June) and rises at 02:06. So in May the midnight sun is "coming": **"the sun stops setting on Grímsey on about 5–6 June"** CONFIRMED [calculated] (the first round's "5–6 June" stands).

---

## 5. WHAT THINGS COST (prepared 22 December 2026)

| Item | Figure | Source | Verdict |
|---|---|---|---|
| US dollar, euro (Central Bank official rate) | **not found** | www.sedlabanki.is redirects to sedlabanki.is, refused by the proxy; two searches found no December 2026 fixing | NOT FOUND: take the Central Bank's mid-rate on the day of going to press and print its date |
| Bus fare, Strætó, adult single (capital area) | **690 kr** from 6 January 2026 (was 670 kr); young people and over-67s 345 kr; children 11 and under free; adult 30-day pass 11,600 kr | Strætó news, 30 Dec 2025: "The single fare will rise from 670 kr. to 690 kr." https://www.straeto.is/en/user-information/news/changes-in-price-list-at-straeto-5 [institutional, read]. The news list to 17 Dec 2026 (read) announces no later capital-area fare change. Fares are reviewed twice a year: a January 2027 rise is possible | CONFIRMED: **690 kr (2026)** |
| Swimming pool, Reykjavík, adult single | **2,100 kr**; children 10–17: 400 kr; under 10 free with an adult; adult 10 visits 7,000 kr; adult year card 34,000 kr | "Gjaldskrá var samþykkt í borgarstjórn 1. desember 2026 og tók gildi þann 8. desember 2026 … Fullorðnir 2.100" [the fee schedule was approved by the city council on 1 December 2026 and took effect on 8 December 2026 … adults 2,100: our translation] https://reykjavik.is/sundlaugar/gjaldskra [institutional, read] | CORRECTED: **2,100 kr (from 8 December 2026)**, not 1,500 kr |
| Consumer prices | CPI December 2026: **700.3** (May 1988 = 100), up 0.53% on the month and **5.2% in twelve months**; 2026 average 688.5, 5.4% above 2025 | "Vísitala neysluverðs, miðuð við verðlag í desember 2026, er 700,3 stig (maí 1988=100)", Statistics Iceland, 22 Dec 2026, https://www.hagstofa.is/utgafur/frettasafn/verdlag/visitala-neysluverds-i-desember-2026/ [institutional, read] | CONFIRMED (new) |
| Milk, bread (average prices) | Statistics Iceland's average-price tables are on px.hagstofa.is (not on the allowlist). Milk: 237–238 kr a litre (Guide to Iceland price study, Oct 2026) [press via search]. Official: wholesale prices for milk and dairy products frozen from July 2026 to February 2027 (ministry, 30 Nov 2026, https://www.stjornarradid.is/frettir/grein/2026-11-30-heildsoluverd-mjolkur-obreytt/) [institutional via search]. The ministry's wholesale-price page (read) lists notices only to 2023. | NOT FOUND officially; milk as press figure only; bread NOT FOUND |
| Hot dog, Bæjarins beztu | **880 kr** from March 2026; 1,330 kr with a Coke | Guide to Iceland, "Food prices in Iceland … (October 2026)" [press via search]; a Wikipedia mirror: 600 kr in May 2022, 880 kr in 2026 [Wikipedia-only via search] | CONFIRMED as a press figure, dated March 2026; no primary |

---

## 6. GAMES

### 6a. Hnefatafl: which reconstruction, how uncertain
- **The rules we can print:** Linnaeus's account of the Saami game *Tablut*, seen in Lapland in July 1732, in J. E. Smith's English translation, *Lachesis Lapponica* (London, 1811), vol. ii, pp. 55–58 [primary, PD; text read from Gutenberg #36059, first round]: "played with a checkered board, and twenty-five pieces"; the king in the central square ("royal castle, called _konokis_"), "eight Swedes his subjects" around him, "sixteen Muscovites, their adversaries … four together in the middle of each side of the field"; rook moves; capture between two enemies; the king escapes to the edge, calling "raichi" (or "tuichu" with two ways open); the king is taken when enemies hold the four squares round his castle.
- **The reconstruction:** H. J. R. Murray, *A History of Chess* (Oxford, 1913), pp. 444–446 (archive.org `AHistoryOfChessHJRMurray`, djvu text read; Murray died 1955, so the book is now public domain in the UK too) [scholarly, PD]:
  - The game: "There has been much speculation in the past as to the nature of this game, and Fiske, after devoting several years to the recovery of the game, gave the problem up as insoluble. The game became obsolete in Iceland soon after the introduction of chess, probably before the end of the thirteenth century."
  - From the Hervarar saga riddles, "the game … was played between the sides composed, the one of sixteen 'fair' (white) men, the other of a King (called _hnefa_ or _hunn_) and eight 'dark' (black) men."
  - Tablut "was seen and described by the botanist Linnaeus in 1732. I think that it is extremely probable that this game is identical with the old hnefatafl."
  - "Tablut is played on a board of eighty-one squares" (that is, **9 × 9**); king on the centre square, eight Swedes, sixteen Russians; "All the pieces have the same move—that of the Rook in chess."
  - A footnote: the chess answers to the Hervarar riddles in an older version "are a forgery of the eighteenth century, and the original riddles refer to hnefatafl." (Kershaw's 1921 translation, quoted in the first round, renders the answer as "a game of chess" but her own note says the text has *hneftafl*: if the riddle is printed, the answer should read "hnefatafl", not chess.)
- **Verdict:** the 25-piece, 9 × 9 tablut is the only first-hand rule set, and it matches the Icelandic riddle's 16 against king-and-8. **The plan's "full 11 × 11 board" is a modern scaling-up (12 defenders, 24 attackers); I found no document for it this round.** Recommend drawing the **9 × 9 board of Linnaeus's tablut**, captioned "Hnefatafl as it may have been played: the rules of the Saami game tablut, written down by Linnaeus in 1732, which the chess historian H. J. R. Murray thought 'extremely probable' to be the old Norse game." Uncertainties to state: who moves first (Linnaeus's rule 8 says only that they alternate); whether the king can be taken by two (Linnaeus and Murray say no); Smith's translation of the king's capture beside the castle is muddled (Murray's reading: three attackers suffice when the king stands next to the empty castle).
- Linnaeus's own diagram (1811 vol. ii, about p. 55: Wellcome `b21299547_0002`, archive.org `lachesislapponic02linn`) and Murray's diagram "The board for tablut" (1913, p. 445) were **not viewed** (the Wellcome search-within returned no hits). Both are public domain if wanted as the model for our drawing.

### 6b. English words from Old Norse (the word search)
Read in: W. W. Skeat, *A Concise Etymological Dictionary of the English Language*, 1911 impression (archive.org `cu31924008779690`; first-round download, read again this round) [scholarly, PD]; Ernest Weekley, *An Etymological Dictionary of Modern English* (London, 1921; archive.org `etymologicaldict00weekuoft`, read; Weekley died 1954) [scholarly, PD].

| Word | Skeat 1911 | Weekley 1921 | Verdict |
|---|---|---|---|
| egg | "(Scand.) M. E. eg, pl. egges.—Icel. egg … + A.S. æg (= M. E. ey)" | "ON. egg, replacing in ME. cogn. native ey" | CONFIRMED |
| window | "(Scand.) Orig. sense 'wind-eye' … Icel. vindauga … lit. 'wind-eye'" | (headword not found in the OCR) | CONFIRMED |
| sky | "(Scand.) M. E. skye, a cloud.—Icel. ský, a cloud" | "Orig. cloud" | CONFIRMED |
| skin | "(Scand.) Icel. skinn" | "ON. skinn" | CONFIRMED |
| saga | "(Scand.) Icel. saga, a tale; cf. Icel. segja, to say" | "ON., medieval prose narrative … Introduced by 18 cent. antiquaries" | CONFIRMED |
| geyser | "Geysir. (Icel.) … lit. 'gusher.'—Icel. geysa, to gush" | "Icel. Geysir, proper name of a special hot spring, from ON. geysa, to gush" | CONFIRMED |
| eider | "(Swed. and E.) The E. duck is here added to the Swed. spelling of Icel. æðr, an eider-duck" | "ON. æðar-dún … gen. of æðr, eider-duck" | CONFIRMED (via Swedish) |
| husband | "(Scand.) Icel. húsbóndi, the master of a house … hús, house; búandi, dwelling in" | "AS. húsbonda, master of the house, from ON. bóndi" | CONFIRMED |
| ransack | "(Scand.) Icel. rannsaka, to search a house … rann, a house, abode; sak-, related to sœkja, to seek" | "ON. rannsaka, from rann, house … to search a house for stolen goods" | CONFIRMED |
| take, they, ugly, skirt, steak | all "(Scand.)" with Icel. taka, þeir, uggligr, skyrta, steik | — | CONFIRMED (Skeat) |
| berserk | not in Skeat's Concise | "berserker. Icel. berserkr, bear sark, bearskin … Corruptly baresark, as though 'bare shirt.' Introduced, and wrongly explained, by Scott (Pirate, Note B)" | CONFIRMED (Weekley): Old Norse, "bear-shirt"; came into English in the 19th century via Walter Scott |
| knife | "(E.) … A. S. cnif" — native, Icel. knífr only a cognate | "Late AS. cníf, perh. from ON. knífr" | UNSETTLED: the two dictionaries disagree. Keep only with "probably" in the answers, or drop |

---

## 7. PICTURES

### 7a. NASA, Apollo geology training in Iceland, 1967: S67-37714
- File: /tmp/claude-0/s/504754327388/scratchpad/issue005/v5/nasa_S67-37714_apollo_iceland_1967_full.jpg, **3,000 × 1,993 px**, RGB (byte-identical to the first round's download). Item: https://images.nasa.gov/details/S67-37714 ; file: https://images-assets.nasa.gov/image/S67-37714/S67-37714~orig.jpg ; metadata: https://images-assets.nasa.gov/image/S67-37714/metadata.json (read).
- Creator: NASA Johnson Space Center; photographer not named. Date: 1967 (NASA: "geology field training in Iceland in 1967"; the 2008 date is the digital record). Licence: NASA image, not copyrighted (US federal work).
- **Who is in it: NASA names nobody.** The metadata has empty Location, Photographer and SecondaryCreator fields; Keywords: Apollo, geology, Iceland, Moon, training, astronauts; it is filed in the album "Artemis_II_Crew_Geology_Training_in_Iceland". **No place is given: do not caption "Askja".**
- Other 1965/1967 photographs: none in the NASA library. Searches for "Askja" (one hit: PIA18799, a 2014 satellite image), "astronauts Iceland geology field trip" 1960–2010 (none) and "Iceland" 2000–2015 (26 hits, all satellite images except S67-37714), plus the first round's three searches. S67-37714 is the only one.
- Seen (1,500 px preview and two full-resolution crops): eleven or twelve men in front of a dark basalt cliff whose columns fan out round a hollow like the spokes of a wheel. On a ledge in the hollow stands a man in an olive flight jacket, pale trousers and gloves, looking down at the camera. Below him, a man in a dark leather jacket holds up a small fragment between his fingers. Beside him a man in a blue quilted jacket has his back half to us, a cigarette between his fingers, a camera case on a strap at his hip and the wooden handle of a rock hammer in his back pocket. A man in a blue quilted jacket climbs at right; a man in a grey flight suit with pens in the sleeve pocket and a red cap stands beside a man in dark glasses and a blue hooded parka. At left: a grey-haired man in a yellow jacket, a man in a red cap gesturing, a man in a red hood, and in the foreground the back of a man in a striped knitted bobble hat. Overcast sky. Superb at 200 mm (300 dpi at 254 mm).

### 7b. Von Troil's map, 1780: "An accurate & correct Map of Iceland compiled from Surveys and authentic Memoirs by Messrs. Ericksen & Schoonning"
- File: /tmp/claude-0/s/504754327388/scratchpad/issue005/v5/wellcome_vontroil_1780_map_iceland_full.jpg, **4,269 × 3,267 px**, RGB, 2.07 MB. Source: Wellcome Collection, manifest https://iiif.wellcomecollection.org/presentation/v2/b28755133 , canvas 32; file https://iiif.wellcomecollection.org/image/b28755133_0032.jp2/full/full/0/default.jpg . In Uno von Troil, *Letters on Iceland* (London: W. Richardson, 1780; translated by Susanna Dorothy Dixon). Licence: **Public Domain Mark 1.0** (manifest: "http://creativecommons.org/publicdomain/mark/1.0/"); a 1780 print. Credit: Wellcome Collection.
- Seen (1,600 px preview; four full-resolution crops): the title, top right, reads as above in roman and italic capitals. The whole island is engraved with hachured ice caps, rivers and the old district names (Sunnlendinga-, Austfirdinga-, Nordlendinga-, Vestfirdinga-Fiordung); compass rays from a point north of the coast; Grimsey and "Midgarde" off the north coast; "Vestmanna Eyar" in the south; latitude 63–67 marked; longitudes 349–361 counted from Ferro ("Meridiano per I. Ferri"); four scales at bottom left (Icelandic land miles, 12 to a degree; Icelandic sea miles, 9; Swedish miles, 10½; English sea miles, 60). In the south-west, at full size: "Geiser" above "Haukadal" and "Laugervatn", "Thingvalla", "Thingvalla Vatn", "Skallholt", "Reykholtshver", "Apa Vatn", "Hraungerde", "Reikholt"; further east "Hekla" above "Rangaavalle", "Eyafialls Iokull", "Katlegiaa Iokull", "Myrdals Iokull", "Solheima Iokull". Fold lines run across the sheet. **The lower right corner is torn and folded back**: the white backing and a dark ground show through, and the border bends there. Crop or retouch before printing. Prints 360 mm wide at 300 dpi.
- Von Troil's "GEYSER" plate: **not located.** Canvases 4 and 31 are blank pages; R7 checked canvases 1 and 30; the record lists "plate, folded map". Not found.

---

## Blocked (this round)
1. **timarit.is**: HTTP 403 captcha page "Öryggisathugun – Timarit.is" on https://timarit.is/ and https://timarit.is/page/7878892. Would have given the 1987 TV schedules, the 1924 dog by-law reports, the 1 March 1989 beer-day papers. Importance 3.
2. **www.althingi.is**: HTTP 403 Cloudflare "Just a moment… Enable JavaScript and cookies" on https://www.althingi.is/thingstorf/thingmalalistar-eftir-thingum/ferill/110/293/ and https://www.althingi.is/altext/111/s/0194.html. Would have given Act 38/1988 and its dates, the 1922 wine exemption, the holidays act, the Seamen's Day act, the 1991 and 1996 names acts. Importance 3.
3. **www.sedlabanki.is**: redirects to sedlabanki.is, refused by the proxy ("connect_rejected … this session's network settings don't allow this host"). Official exchange rates. Importance 3.
4. **almanak.hi.is**: "Connection reset by peer" twice (proxy: "ws_closed_mid_exchange"). The University almanac for 2027. Importance 2 (calculations stand in).
5. Not on the allowlist, seen only in search: statice.is and px.hagstofa.is (average prices), lmi.is (area, heights), vegagerdin.is (Ring Road), icelandicvolcanoes.is (volcanic systems), www.vedur.is (glacier newsletters 2021–23), fundur.reykjavik.is (the dog-ban history), vinbudin.is (ÁTVR history), ust.is (Geysir).

## Open questions for the editor
1. **Exchange rate:** must be taken from the Central Bank at press time.
2. **Hnefatafl board:** 9 × 9 (the only documented rule set) or the plan's 11 × 11 (modern, undocumented here)? I recommend 9 × 9.
3. **Geysir "1647":** unverified and contradicted; print the 1780 map's "Geiser" instead.
4. **Population:** print 394,324 (1 Jan 2026) or 397,710 (Sep 2026), or wait for the 1 January 2027 figure (due about March 2027).
5. **Knife** in the word list: the dictionaries disagree.
6. 15 map coordinates remain from memory (marked approx.).
