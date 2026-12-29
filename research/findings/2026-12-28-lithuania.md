# Task #49 — Lithuania (Nachum Miller): LitvakSIG ALD, EAIS, JewishGen Lithuania

Run: 2026-12-28, ~10:00–10:12 (US-East server time on JewishGen results), Yoav's Chrome, own tab (closed at end).

## Headline
- **Record-level lists are behind a JewishGen login.** The LitvakSIG ALD search form posts to JewishGen (`jewishgen.org/databases/jgform.php`). The summary counts page works without signing in. Clicking any "List N records" button redirects to `login.jewishgen.org` (Auth0). The JewishGen session in Chrome was **not signed in**, and the browser had autofilled the email and password. I did **not** sign in, per instructions. Yoav needs to sign in to JewishGen again; after that, the record lists below can be read.
- **EAIS (eais.archyvai.lt) was stuck on a Cloudflare "Performing security verification" screen** for more than 20 seconds and never loaded. I did not try to get around it. The digitization question is therefore not answered.
- So this pass produced **counts only, no transcriptions or record IDs.**

## Method note (important for anyone repeating this)
On the LitvakSIG ALD form, the "Search Type" dropdowns for parameters 2–4 stay *disabled* until "Data Type" is chosen by a real change event. A disabled field is not submitted. My first combined searches (surname + town, surname + given name) therefore went out without a match type and returned false zeros:
- DM MILLER + Town Vabalninkas = 0
- KAGAN + Vabalninkas = 0, which is impossible
- DM MILLER + given NOKHUM = 2

After enabling the field, the **KAGAN + Vabalninkas control returned 86**. All the results below come from the corrected method. The earlier zeros are void.

## Searches (LitvakSIG ALD → JewishGen jgform, region "All Regions")

| # | Query | Total | By database | Control | Meaning |
|---|---|---|---|---|---|
| 1 | Surname **exact MILLER** | 1,977 | Vilna 1915 Vsia 12; Passports 455; Directories 13; Evacuation 66; Births 231; Deaths 109; Gymnasium 16; Marriages 121; Overseas 65; **Revision Lists 393**; Taxpayers 208; Vilnius Ghetto 3; Vilnius Household Registers 135 + 150 | — | The 393 revision-list records could not be listed (login). The earlier pass scanned 400 revision records for exact MILER with no relevant 1850–1885 hit; exact MILLER is new and **not yet read**. |
| 2 | Surname **DM-soundex MILLER** + Town **exact Vabalninkas** | **130** | Passports 12; Births 30; Deaths 15; Marriages 16; **Revision Lists 34**; Taxpayers 23 | DM KAGAN + Vabalninkas = 86 (Passports, Evacuation, Births, Deaths, Marriages, Revision Lists, Taxpayers); Town Vabalninkas alone = 9,622 (Revision Lists 1,960) | **The strongest lead.** There are 34 revision-list records in Vabalninkas for a MILLER-sounding surname (MILER / MULER / MELER, etc.). The earlier pass saw MULER families in the 1912–1915 draft lists. These 34 should be read first after login, looking for Nokhum / Refoel Khaim / Feivel in 1858 or 1874/75. |
| 3 | DM MILLER + Town **exact Dubingiai** | 8 | Passports 7; Marriages 1; **Revision Lists 0** | Town Dubingiai alone = 608 (Revision Lists 315; Passports 123; Births 16; Deaths 57; Marriages 34; Gymnasium 1; Vilnius Household Registers 31 + 31) | A valid negative for the indexed Dubingiai revision lists (315 records). The 8 hits are 20th-century types. |
| 4 | DM MILLER + Town **exact Balninkai** | 3 | Evacuation 1; Marriages 2; **Revision Lists 0** | Town Balninkai alone = 733 (Revision Lists 157; Taxpayers 270; Passports 172; Deaths 49; Marriages 49; …) | A valid negative for the indexed Balninkai revision lists (157 records). |
| 5 | DM MILLER + Town **starts with "Kobyl"** (Kobylnik) | 0 | — | Town starts-with "Kobyl" alone = 2,038 (Passports, Births, Deaths, Gymnasium, Marriages, Overseas, Revision Lists, Taxpayers, Vilnius Household Registers) | Probably a negative. The surname + town *starts-with* combination has no surname positive control of its own (only the exact-town control in #2). Treat it as weaker. |
| 6 | DM MILLER + Given name **DM NOKHUM** | 958 | Passports, Evacuation, Births, Deaths, Gymnasium, Marriages, Revision Lists, Taxpayers, Vilnius Ghetto, Vilnius Household Registers (per-database counts not captured) | — | Too broad: the DM code for NOKHUM matches many names. It is not useful until it can be read and filtered by town and year. |

Not run because of the login wall: the given-name combinations Refoel Khaim, Feivel and Khana Khaya. They would give counts only and could not be checked against the record lists.

## JewishGen Lithuania (task step 3)
- Exact MILLER was run (search #1 above). Reading the full lists, including the Ponevezh-uyezd list of 459 revision records from findings2, is **blocked by the login**. Nothing new could be read.

## EAIS (task step 2)
- `https://eais.archyvai.lt/` stayed on the Cloudflare verification screen ("Performing security verification … verifies you are not a bot") and never loaded. I stopped, per the rules.
- Fallback by web search: the JewishGen FHLC locality index (lit004) lists only **vital-record** films for Panevėžys, not revision lists. Examples:
  - LVIA f.1226 op.1 d.605-606, births 1858, FHL film 2205128/5.
  - 1874 and 1875 births, marriages, deaths and divorces at f.1226 op.1 d.620-629, FHL film 2205129/3.
  - There is no entry for Vabalninkas, Balninkai, Dubingiai or Kobylnik.
- The LitvakSIG "Revision Lists and Other Census Lists" page gives no fond or opis numbers and no digitization status.
- **Open question:** whether the Vabalninkas 1858 revision list and the 1874/75 family lists are digitized in EAIS. Yoav would need to open EAIS himself, since it may pass the check in a normal browser session.

## Next steps for Yoav (no action taken)
1. Sign in to JewishGen, then rerun search #2 (DM MILLER + Town exact Vabalninkas) and open **Revision Lists (34)** and **Taxpayers (23)**. Look for Nokhum, Refoel Khaim or Rafael Khaim, Feivel, and Khana Khaya around 1858–1875, and note the archive references (LVIA/KRA fond / opis / delo).
2. Also open exact MILLER **Revision Lists (393)** and filter for the Panevėžys, Vilnius and Švenčionys uyezds.

## Files
- No crops saved: there were no record images to crop, and the counts are transcribed above. `img/` is empty.
- I did not edit tree.json or any other project file.

Sources: LitvakSIG ALD search form (litvaksig.org/all-lithuania-database/search-ald/); JewishGen jgform results; jewishgen.org/databases/fhlc/lit004.html; litvaksig.org revision-lists info page.
