# Task #50: Jerusalem and Israel archives: findings

Date: 2026-12-28. Fork for task #50. Sites: Open Jerusalem, Central Zionist Archives (CZA), HebrewBooks, Israel State Archives (ISA).
Method: WebFetch/WebSearch first. One Chrome tab of my own (closed at the end). No logins, no downloads.

---

## 1. Open Jerusalem (archives.openjerusalem.org, AtoM catalogue)

### 1a. Keyword search: blocked
| Query | How | Result |
|---|---|---|
| `Miller` | WebFetch `informationobject/browse?topLod=0&query=Miller` | client_error |
| `Rokach` | WebFetch, same URL form | client_error |
| `Miller` | Chrome, the URL above | **403 Forbidden (nginx)** |
| `Miller` | Chrome, typed into the site's own search box | **403 Forbidden** (`…browse?topLod=0&sort=relevance&repos=&query=Miller`) |
| `Rokach` | Chrome, authority-record browse `actor/browse?subquery=Rokach` | **429 Too Many Requests**. I stopped using the site for good here, per the rule. |

- Plain browsing (no query) works: the homepage, the repository list and `informationobject/browse`.
- The search queries for Müller/מילר, Zussman/Süssmann and Gershon were **not run**: the search returned 403 and then 429.
- **Meaning:** no zero here means "not there". The search was never run. Any name search must be done by a person in an ordinary browser, or by writing to Open Jerusalem.
- **Control:** not possible, because the search itself is blocked.

### 1b. What was found by browsing: repositories (75) and top-level descriptions (123)
- The whole catalogue holds **31,987** descriptions (`browse?topLod=0`, count only); 123 of them are top-level.
- **Consulates:** none of the 75 repositories is an Austrian, Austro-Hungarian or Romanian consulate archive, and none is the Russian consulate in Jerusalem. The consular material is:
  - **JM-ISA/RG67**: "Archives from the Consulate general of Germany in Jerusalem", Fonds, 1842–1945. Held at the Israel State Archives.
  - **GB-BNA/FO195**: "Foreign Office, Records of Embassies, Legations, Consulates, etc, Turkey", Series, 1842–1911. This is the British embassy in Constantinople, including correspondence from the Jerusalem consulate.
  - **FR-CADN/294PO**: "Repatriated documents from the French Consulate in Jerusalem", Fonds, 1781–1998.
  - **US-NARA/RG84**: "United States Consular Records for Jerusalem, Palestine", Series, 1857–1909. Open Jerusalem describes 310 dispatches from it, digitized (image carousel). They are consular correspondence, not a register of protégés.
  - **US-NARA/RG59**: records from the US Department of State, 1856–1906.
  - **Russian:** AVPRI has 6 top-level descriptions: RU-AVPRI/133 (Chancellery of the Foreign Ministry, 1797–1917), /180 (Embassy in Constantinople, 1800–1914), /142 (Greek Bureau, 1825–1917), /161 and /161-1/V-A2 (St Petersburg Main Archive; political reports, 1802–1887). There are also the records of the Imperial Orthodox Palestine Society.
  - None of these is described as a register of Russian, Austrian or Romanian Jewish protégés. Any such lists would sit unindexed inside these fonds, in the archives themselves.
- **Jewish material relevant to us:**
  - **JM-CZA/Institutions/10/J4, "Census of the Jewish Population of Jerusalem"**, Fonds, **1939**, 2.2 linear metres, scope note "scanned". URL: https://archives.openjerusalem.org/index.php/census-of-the-jewish-population-of-jerusalem
    - **This is the strongest lead.** In 1939 Naftali Hertz Miller, Dova Nechama Miller, Liba Rokach, Gershon Rokach (b. 1901) and perhaps Mordechai Reuven Rokach (d. 1939) were all living in Jerusalem. See the CZA section.
  - JM-AIY/6203-6335, Sephardic Community Records, 1759–1988.
  - JM-AIY/OttomanRegisters: registers of the Jerusalem Municipality Council, Ottoman period.
  - JM-AIY/B832-854: Jerusalem municipal archives, British period.
  - The repository list includes Kollel Chibat Yerushalaim (KKY), Kollel Shomrei Hachomoth (KSH), the Isaac Kaplan Old Yishuv Court Museum (MKYHYK), Torat Chaim Yeshiva (TCY) and Dor LeDor (RDI). None is the Volhynia kollel or the Habad kollel, the two kollelim of the Gershon hypotheses.

- **Tested once, not pursued:** the AtoM full listing (`browse?topLod=0`) runs to 31,987 items (about 3,200 pages). Paging through it by hand is not human-paced, so I did not do it.

---

## 2. Central Zionist Archives (zionistarchives.org.il)

How: WebFetch on the new site's search, `https://www.zionistarchives.org.il/he/search?q=<query>`. The page is rendered on the server.

| Exact query | Result | Notes |
|---|---|---|
| `זוסמן` | 10 hits | Unrelated: Yosef Zussman (division), AK743 Henry Y. Zussman, KH4\2880–2881 Leo Zussman (1927–30), KH4\10878 Jacob Zussman (Technion student, Austria, 1938–41; closed), KH4\12331 and KH4\20597 (estate of Harry Zussman of Boston). **None is from Vishneva or Jerusalem, and none is Binyamin Yitzhak or Nechama.** |
| `היימן` | 16 hits | Unrelated: Michael Heymann (A597, CM276, CM369), AK908, AK823, AK574, KH files 1936–1977. **No Vishneva, Kfar Saba, Chana or Yosef Aryeh Leib.** |
| `וישנבה` | 0 | |
| `רוקח` | 2 hits | AK196 Rokach, Shimon; A323 Rokach, Yitzhak (b. 1894). Neither is our family. |
| `רוקח גרשון` | 0 | |
| `מילר` | 27 hits | Hans Miller-Einigen, AK390 Yitzhak Moshe Miller, A576 Tuvia Zisking Miller, A682 Henry Miller. **No Naftali, Dova/Nechama or Rafael Haim.** |
| `מילר נפתלי` | 0 | |
| `מפקד ירושלים` | 13 hits | **J4, "מפקד האוכלוסייה היהודית של ירושלים", 1939**. Item page https://www.zionistarchives.org.il/he/item/2348 is marked "לא מקוון" (offline); no description and no list of child files. The other 12 hits are KH files about other censuses. |
| `ויצמן` (**positive control**) | 96 items (13 divisions, 78 files, 4 documents, 1 object) | The search works, but it covers **only a small part** of the archive. Chaim Weizmann alone has thousands of files at the CZA. So a zero here is weak: the site itself says the database is still partial and updated daily. |

- **The old site** (`old.zionistarchives.org.il`, which the site says is still needed for the full catalogue) could not be reached: WebFetch reported ROBOTS_UNREACHABLE, and Chrome showed net::ERR_BLOCKED_BY_CLIENT.
- **Family research:** the CZA lists these databases:
  - Aliyah (immigration)
  - Youth Aliyah
  - Search Bureau for Missing Relatives
  - British Army enlistment
  - Education
  - Yishuv-period voters lists
  - Passports

  They are searched by staff for **200 ₪**, using an individual or family form. Contact: familyresearch@wzo.org.il. Some databases are closed for privacy.
- **Meaning:**
  - The Zussman and Heyman families came **before WWI**: Binyamin Yitzhak died in Jerusalem in 1916 and Chana Heyman died in Kfar Saba in 1918. So CZA immigration files for 1919–1948 are unlikely to name them, unless a relative arrived later.
  - **The best CZA lead is J4, the 1939 census of the Jews of Jerusalem.** It is offline on the new site. Open Jerusalem says it is "scanned", 2.2 linear metres. It would list the Miller, Rokach and Zussman-Miller households of 1939 by address. Access is by visiting the CZA reading room, or through the paid family-research service, asking for J4 for the named people.

---

## 3. HebrewBooks (hebrewbooks.org): OCR full-text search ("חיפוש טקסט בתוכן הספרים")

- **How:** in Chrome, on the home page's OCR search box (home.aspx postback). WebFetch on hebrewbooks.org returned client_error.
- **Search behaviour:** the search matches all the words, anywhere in a book. It is **not** a phrase search.

| Exact query | Result |
|---|---|
| `נפתלי הרץ מילר` | 4 books, all modern: three by Amir Kaufman (Ramat Gan, 5782–5786) and "עיון הפרשה – גליון צט" (Jerusalem, 5773, HebrewBooks ID 54114, p. 96). I opened p. 96: it is a 2013 list of kollel stipend recipients, and the three words occur separately. **False positive. Not our family.** |
| `רפאל חיים מילר` | 0 |
| `רפאל חיים מילער` | 0 |
| `נפתלי הירץ מילער` | 0 |
| `מרדכי ראובן רוקח` | 0 |
| `גרשון רוקח` | 5 books: עבודת הגרשוני (Warsaw 1866, by Gershon the Gra's brother), תורת יוסף (1725), תהלים (Safed 1833), and two modern books. The words match separately ("רוקח" as a common word or title). **Not our family.** |
| `גרשון סופר ביחוב` | 0 |
| `גרשון סופר יאשי` | 0 |
| `בנימין יצחק זוסמן` | 0 |
| **Positive control:** `שמואל סלאנט` | **69 books.** Almost all are modern (5745–5773); one is הפלס (Berlin, 1901). |

- **Meaning:**
  - The OCR search works, but its index is weighted heavily towards **modern** books. The control (the famous Jerusalem chief rabbi) gives almost no 19th-century Jerusalem prints.
  - So these zeros say little about subscriber lists (פרענומעראנטן) in Jerusalem books of 1865–1940. Those lists are in old, poorly OCR'd prints and would have to be read page by page.
- **Not done:**
  - "גרשון סופר" + ירושלים (the words are too common to be useful without a phrase search).
  - Reading subscriber lists page by page: no specific candidate book was identified.

---

## 4. Israel State Archives (archives.gov.il)

- **How:** in Chrome, using the site's collections search ("חיפוש באוספים", "עם כל המילים"). WebFetch returned client_error.
- **URL form:** `https://www.archives.gov.il/חיפוש/חיפוש/?query=<q>&searchType=ArchiveSimple&searchMethod=allTerms&pageSize=50`

### 4a. `רוקח גרשון`: 16 results. **Strong hit.**

**ג-1341/104**
- Title: "מאה שערים בית גינצברג".
- Source: ועדת ירושלים והמושל הצבאי (the 1948 building-by-building census of Jewish Jerusalem).
- Dates: 03/05/1948–08/05/1948. Citation ID 001rict. Status: open (גלוי), scanned file available ("לצפייה בתיק הסרוק").
- Description, transcribed:
  > אזור - 10| יחידה - 42|מס' סידורי של בניין - 4|גוש - 63|חלקה - 58| … |**רוקח גרשון|רוקח דבורה|רוקח בת שבע|רוקח מרדכי|רוקח איטה**|הרטמן שושנה|יפרח חנה|אמבורגר יהושע|שוורץ יצחק|שוורץ חיה רייזל|שוורץ רבקה
- Screenshot: `img/isa_G-1341-104_rokach_mea_shearim_1948.jpg`
- **Meaning:** this is the household of **Gershon Rokach and his wife Dvora, in Mea Shearim, in May 1948.** It matches the National Insurance memorial page (wife Dvora, Mea Shearim, killed 9.7.1948). With them are **Bat Sheva** (Yoav's grandmother, later Bat Sheva Miller), **Mordechai** (named, it seems, after Mordechai Reuven, who died in 1939) and **Ita**.
  - **This is independent archival confirmation** that Bat Sheva Rokach was Gershon and Dvora's daughter and was still unmarried and living at home in May 1948.
  - Address: Mea Shearim, "Beit Ginzburg", block 63, parcel 58.

**ג-1367/405**
- The same building, re-surveyed 30/08/1948–02/09/1948. Citation ID 001rdxa. Scanned.
- The same five names are listed (רוקח גרשון|רוקח דבורה|רוקח בת שבע|רוקח מרדכי|רוקח איטה), **after** Gershon's death on 9.7.1948. The list was probably carried over.

**גל-20862/3**
- Title: "המחלקה לשיקום סוציאלי - פניית נפגע ממלחמת השחרור לקבלת סיוע ממשרד הסעד - **גרשון רוקח**".
- Source: משרד העבודה והרווחה. Dates: **09/07/1948**–16/06/1961. Citation ID 000db31.
- Status: partly open ("נחשף חלקית"); pages are blacked out on grounds of medical confidentiality.
- **Meaning:** the file opens on the very day Gershon was killed (9.7.1948). It is probably the family's (Dvora's) application to the welfare ministry as War of Independence casualties, and it runs to 1961. It may contain details of the widow and children. It can be ordered or viewed on the ISA site.

**ג-1332/106** (19/04/1948) and **ג-1364/561** (22/08/1948)
- Titles: "גרשון רוקח" and "גרשון רוקח כרם". Area 8, unit 15, building 12, block 69, parcel 139.
- The residents are other families: Schneidowitz and Neudomsky (נוידומסקי).
- **Meaning:** the title probably names the building's owner. It may be our Gershon owning a building in "Kerem" (Kerem Avraham?), or a namesake. **Unresolved.**

**ג-1364/3** (09/06/1948) and **ג-1329/147** (18/05/1948)
- "בית דוד שרים, בית וגן": a Rokach household of **שאול, טובה/אשה, אפרים, דוד, צבי**.
- **Possibly** relatives (another branch of Mordechai Reuven's family?). Not proven.

**ג-1330/113**: Beit Yosef Nachman, Givat Shaul, 22/09/1948, includes רוקח שרה. Unplaced.

The rest are unrelated: ג-1371/30 (1946 marriage, Rokach Yafa Sheindel), Aharon Rokach the Rebbe, and others.

### 4b. `מילר נפתלי`: 14 results. **No direct hit on Naftali Hertz Miller.**
- ג-1366/254 and ג-1338/98: Hoshea St 28, Geula, 1948, Miller Noach and Rachel. Not in our tree.
- ג-1365/455: Haggai St 9, 1948, Miller Nachman and Tzila. Not in our tree.
- מ-6937/6: Naftali Kuemmel, naturalization 1942; wife Rachela née Reich (the Hebrew field reads "מילר"). Not ours.
- מ-6881/46: Izaak Riegelhaupt, 1942; guarantors were Dr Rudolf (Rafael) Möller and Naftali Abrahamoff. Not ours.
- ג-6921/2: rabbinical-court divorce, Pinert Yosef and Meller Figa, 23/01/1939. Not ours.

### 4c. Not completed
- `מילר נחמה`: the results page was still loading (skeleton) when **the Chrome extension disconnected**. "Browser extension is not connected" was reported twice, 45 seconds apart.
- **Not run:**
  - `מילר דובה`
  - `זוסמן` restricted to the Mandate-era Immigration Department (the simple search gives 557 hits, almost all modern: Yoel Zussman and others)
  - `היימן`
  - `רוקח ליבא`
  - `מילר רפאל`
- **Positive control for the ISA:**
  - The Gershon Rokach household itself shows that the 1948 building files (ועדת ירושלים והמושל הצבאי, group ג-13xx) are indexed by every resident's name.
  - So a later search for the Miller household of 1948 should work: Naftali Hertz Miller with Dova Nechama, and Binyamin Yitzhak Miller.
  - **That is the most promising next query.**
- My Chrome tab (441705751) could not be closed because the extension disconnected. The HebrewBooks result tab (441705765) was closed.

---

## Summary of what is new and solid
1. **ISA ג-1341/104** (May 1948) and **ג-1367/405** (Aug–Sep 1948): **Gershon, Dvora, Bat Sheva, Mordechai and Ita Rokach**, Mea Shearim, Beit Ginzburg (block 63, parcel 58).
   - Archival confirmation that Bat Sheva was Gershon and Dvora's daughter.
2. **ISA גל-20862/3**: the welfare-ministry file for "גרשון רוקח" as a War of Independence casualty, 09/07/1948–1961. Partly open.
3. **CZA J4**: the census of the Jewish population of Jerusalem, 1939. Scanned (per Open Jerusalem), but offline on the CZA site. It would cover every branch in Jerusalem in 1939. Access is in the reading room or through the paid family-research service.
4. **Open Jerusalem:**
   - The name search is blocked (403, then 429).
   - No consular protégé register (Russian, Austrian or Romanian) is described as such.
   - The consular fonds that exist are German (ISA RG67), British (FO195), French (CADN 294PO) and American (NARA RG84/RG59). The Russian material is in AVPRI fonds 133, 180, 142 and 161.
5. **HebrewBooks:** all zeros or false positives. The OCR index is mostly modern books, so these zeros are weak.
