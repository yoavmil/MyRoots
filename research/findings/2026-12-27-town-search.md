# "ובויניק" – which town? (task #39, 27.12.2026)

## Method
1. **Soundex (offline).** I wrote my own Daitch-Mokotoff Soundex (`dm.py`, checked against standard test words: Lipshitz 874400, Peters 734000/739400, Moskowitz 645740, Auerbach 097400/097500, Lewinsky 876450). I did not run any script from the downloaded repo.
2. **JewishGen Communities Database (online).** This is the public Town Finder (more than 6,500 Jewish communities). I used Yoav's Chrome in a tab of my own, without signing in. Searches used D-M Soundex and Beider-Morse; I computed distances from Vilnius (54.68 N, 25.32 E) from the coordinates the site gives.
   - After about eight searches, JewishGen moved the tab to its login page. I did not sign in, and I stopped.
   - Not done: the fuzzy and "contains" searches, and the full JewishGen Gazetteer, which also lists villages without a recorded Jewish community.
3. **Public pages.** I checked the JewishGen Belarus town list for Vilna Gubernia and Wikipedia (Vilna Governorate, Vilna Governorate-General).

## Soundex codes
| Spelling | Code |
|---|---|
| Vovinik, Vavinik, Vobinik, Wowinik, Vovnik, Vaboinik, Voboinik, Vovoynik | **776500** |
| Ovinik, Uvinik, Obinik, Uboinik, Uvoynik (first ו read as a vowel) | **076500** |
| Vobolnik, Vabolnik, Wobolniki (Vabalninkas) | 778650 (Vabalninkas itself: 778665) |
| Dubinik, Dubinki, Dubingiai | 376500 |
| Kobylnik, Kobilnik | 578650 |
| Ivenets / Iwieniec | 076400 / 076500 |
| Ivie / Iwje | 070000 / 074000 |
| Vileyka / Wilejka | 785000 |
| Voronovo | 796700 |
| Vornyany | 796600 |
| Uzhventis | 047634 |

None of the candidate towns has exactly the same code as "ובויניק".
- **Dubinik** is closest by code: 376500 against 776500, so only the first sound differs (D or V).
- **Vobolnik** is 778650: the same sounds plus an L.

## JewishGen Communities Database: what came back
| Search | Results | Within ~200 km of Vilnius |
|---|---|---|
| Vovinik, D-M Soundex (776500) | 2: Babanka (Ukraine, 753 km), Pabianice (Poland, 519 km) | **none** |
| Ovinik, D-M Soundex (076500) | 5: Ivenets, Ivaniki, Ivan'ky, Ivancea, Ivnytsia | Ivenets (Ivyanets), 129 km, Yiddish Ivanitz. In 1900 it was in Minsk uyezd, **Minsk** governorate |
| Vobolnik, D-M Soundex (778650) | 2 | **Vabalninkas**, 147 km: Yiddish Vabolnik, Russian Vobol'niki, Polish Wobolniki. In 1900: Ponevezh uyezd, **Kovno** governorate |
| Dubinik, D-M Soundex (376500) | 6 | **Dubingiai**, 44 km: Yiddish Dubinik, Russian and Polish Dubinki. In 1900: **Vilna uyezd, Vilna governorate** |
| Kobylnik, D-M Soundex (578650) | 3 | **Kobylnik** (today Narach, Belarus), 92 km: Yiddish Kobilnik. In 1900: **Sventsyany uyezd, Vilna governorate** |
| Vovinik and Vobinik, Beider-Morse | 0 | – |

The JewishGen list of Vilna Gubernia towns (Belarus part) has nothing like Vovinik, Vobinik, Ovinik, Voinik or Boinik. Kobylnik and Dubinovo (Novo-Aleksandrovsk) are on it.

## Fit to "ובויניק" and to "מחוז וילנה"
1. **Vabalninkas (וואַבאָלניק, Vobolnik): the best fit by the letters.**
   - The Hebrew spelling is the same except one letter: ובולניק against ובויניק (ל instead of י).
   - "Vobolnik" spoken as "Voboynik" is a small drift over 150 years.
   - Place: in the 1860s–70s it was in Kovno governorate. Kovno governorate was carved out of Vilna governorate in 1843, and Vabalninkas was in Vilna governorate before that.
   - Nachum was probably born around 1835–1845 (his children were born 1866–1882), so when he was born the town may well still have been in Vilna governorate.
   - Kovno governorate also belonged to the Vilna Governorate-General, so "Vilna region" fits loosely.
2. **Dubingiai (Dubinik): the best fit by place.**
   - It was in Vilna uyezd of Vilna governorate itself, 44 km from Vilnius.
   - By Soundex it differs from the family's name only in the first sound (D/V).
   - By the letters it fits less well: דוביניק against ובויניק means a different first letter and a ו in another place.
3. **Kobylnik (קאָבילניק): a weaker match.** It was in Vilna governorate (Sventsyany uyezd), but it differs in two sounds (K and L).
4. **Weak:** Ivenets (Ivanitz) was in Minsk governorate and ends in -itz. Olkeniki/Valkininkai (Yiddish Olkenik, Troki uyezd, Vilna governorate) has the -nik ending but sounds different. Ivie, Vileyka, Voronovo, Vornyany and Uzhventis do not match by code or by sound.

## What stays open
- **Yoav needs to sign in to JewishGen** to finish the fuzzy and "contains" searches (vinik, oinik, wnik, binik) and the full Gazetteer, which also has villages without a recorded Jewish community.
- **A question for the family:**
  - Does the name start with a V sound (Vo-/Va-) or with a D?
  - Is there an L in it (Vobolnik) or not (Voboynik)?
  - Was it written down anywhere, for example in a letter or in the album?
- No document so far names Nachum's town. The Lithuanian revision lists (LitvakSIG), for Vabalninkas and for Dubingiai, could show a Nachum Miller or Miler with a wife Naomi before 1874.

## Sources
- JewishGen Communities Database, Town Finder: https://www.jewishgen.org/Communities/LocTown.asp (searches as listed above)
- JewishGen Belarus SIG, Vilna Gubernia town list: https://www.jewishgen.org/belarus/regions/vilna/index.html
- Wikipedia, Vilna Governorate (1843 reform; districts after 1843): https://en.wikipedia.org/wiki/Vilna_Governorate
- Wikipedia, Vilna Governorate-General (included Vilna, Grodno, Kovno): https://en.wikipedia.org/wiki/Vilna_Governorate-General
- Olkeniki yizkor book (name form): https://www.jewishgen.org/yizkor/valkininkai/valkininkai.html
- Script: /home/claude/r31/town/dm.py
