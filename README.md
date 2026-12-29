# MyRoots: משפחת מילר, רוקח, וייס ושפיגל

**האתר:** https://yoavmil.github.io/MyRoots/

זה עץ המשפחה של יואב מילר, שישה עד שבעה דורות אחורה. המשפחה מגיעה מירושלים של המאה ה־19, מליטא, מזמפלין ומקרפטורוסיה, ועד צפריה. כל אדם וכל עובדה בעץ מקושרים למקור.

**מה רואים באתר:**
- **מניפת אבות.** לחיצה על אדם פותחת את הסיפור שלו ואת המקורות.
- **גלריית מסמכים.** מצבות, דפי עד, מפקדים ורישומי לידה, כל אחד עם תמלול וקישור למקור.
- **ציר זמן, ציר חיים** (כמו גאנט) **ומפה.**
- **[העץ המלא](https://yoavmil.github.io/MyRoots/tree.html).** כל המקורות, כל החיפושים (גם אלה שלא העלו כלום) והשאלות הפתוחות.

## מה יש במאגר

| תיקייה | מה יש בה |
|---|---|
| [`docs/`](docs/) | האתר |
| [`research/`](research/) | הנתונים (`tree.json`), יומן המחקר, קובצי GEDCOM, טיעון ההוכחה, השאלון להורים, דוחות החיפוש וצילומי הרשומות |
| [`ourfamily/`](ourfamily/) | אותו מחקר בפורמט [OurFamily.md](https://github.com/idogoldd/ourfamily.md) |
| [`tools/`](tools/) | הסקריפטים: בדיקת עקביות, ייצוא GEDCOM, בניית האתר, והמרה ל־OurFamily |
| [`METHOD.md`](METHOD.md) | **שיטת המחקר**: כל הכללים שצברנו, למי שרוצה לבנות עץ משלו |

## הממצאים העיקריים

- **"דור שביעי בארץ"?** לפי המסמכים, יואב הוא הדור השישי בשלושה קווים של אביו: רוקח (מ־1865/66), ווגרוב (מ־1871) ומילר (מ־1874 עד 1881). בדור השישי יש ארבעה אבות קדמונים (או זוגות הורים) שעוד לא ידוע איפה נולדו. אם אחד מהם נולד בארץ, יואב הוא הדור השביעי. הפרטים ב־[טיעון ההוכחה](research/proof-seventh-generation.md).
- **סבתא טובה ("בלונקו")** היא כנראה Blanka Spiegel, שנולדה ב־30.8.1920 ליד מונקאץ', בתם של ברוך (Bernát) ודבורה (Teréz).

## עדכון

```
python3 tools/audit.py research/tree.json
python3 tools/explorer_build.py
python3 tools/export_gedcom.py research/tree.json research/miller-full.ged
python3 tools/export_gedcom.py research/tree.json research/miller-share.ged --no-living
```

## הערות

- המאגר ציבורי, ויש בו גם פרטים על אנשים חיים, בהסכמת יואב.
- צילומי המסמכים שייכים לארכיונים ולאתרים שמהם נלקחו (יד ושם, BillionGraves, JewishGen, FamilySearch, ארכיון המדינה, Hungaricana ועוד). ליד כל מסמך יש קישור למקור.
- המחקר נעשה עם Claude, לפי ה־skill [family-tree-research](https://github.com/tomerbod/family-tree-research).
