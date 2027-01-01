"""בונה את docs/data.json לאתר מתוך research/tree.json.
הרצה מתוך תיקיית המאגר: python3 tools/explorer_build.py
גרסה בלי אנשים חיים: SHARE=1 OUT=share/data.json python3 tools/explorer_build.py
רשימת המסמכים והאירועים כתובה כאן ידנית, והיא ספציפית למשפחה הזו."""
import json, re, html
import os, os as _os
ROOT=_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
t=json.load(open(_os.path.join(ROOT,'research/tree.json')))
P=t['people']; S=t['sources']
# Geni-only extra ancestors
extra={
 'nochem':{"name":"נחום מילר","alt":"Nochem Nachum Miller","status":"lead","text":"[ב־Geni: אביו של רפאל חיים מילר; אשתו נעמי; ילדיו רפאל חיים, פיליפ (נולד בקובנה ב־1874), קלרה (נולדה בירושלים ב־1882) ואדית](GENI_RAPHAEL). לפי המשפחה, נחום הגיע מ\"ובויניק\" שבמחוז וילנה {family}. [כנראה זו וואבאלניק (Vabalninkas) שבצפון ליטא, ליד פוניבז'](JG_VABALNINKAS). עד 1843 היא הייתה בפלך וילנה, ואחר כך בפלך קובנה, וזה מתאים גם ל\"קובנה\" שב־Geni. [במפקדי מונטיפיורי יש רק שני יוצאי וואבאלניק, ונחום לא ביניהם](MC_VABALNINKAS), ובמפקד 1875 אין בירושלים נחום מליטא. [על המצבה של בתו קלרה בוויניפג: \"חנה חייקע פרידמאן בת ר' נחום, נולדה בעיר ירושלים\", ב־13.8.1881](FAG_CLARA). [שם הנעורים שלה, מילר, רשום בלידת בנה בוויניפג ב־1907](MB_BIRTH_HYMAE). כלומר המשפחה הגיעה בין 1874 ל־1881."},
 'naomi':{"name":"נעמי","alt":"Naomi Miller","status":"lead","text":"[ב־Geni: אשתו של נחום מילר ואמו של רפאל חיים](GENI_RAPHAEL). אין עליה תאריכים או מקומות. [במפקד קנדה 1931 בתה קלרה מוסרת שאמה נולדה ברוסיה](CA1931_FREEDMAN). [רמז: בבית העלמין סגולה בפתח תקווה קבורה \"לאה א\"ר נחום מילר\", שנפטרה ב־6.8.1917, בשנת הגירוש מיפו](JOWBR_LEAH_MILLER). אם זו אשתו של נחום שלנו, שמה לאה ולא נעמי, או שהייתה לו אישה שנייה."},
 'moshe_zussman':{"name":"ר' משה זוסמן","alt":"Moshe Zussman","status":"lead","text":"[ב־Geni: אביו של בנימין יצחק זוסמן](GENI_ZUSSMAN). [על כרטיס הקבר של בנו בהר הזיתים: \"הרב בנימין יצחק בהר משה\"](MOO_ZUSSMAN)."},
 'batya':{"name":"בתיה","alt":"Batya Zussman","status":"lead","text":"[ב־Geni: אמו של בנימין יצחק זוסמן](GENI_ZUSSMAN)."},
 'yosef_heyman':{"name":"יוסף אריה לייב הכהן היימן","alt":"Yosef Aryeh Leyb HaCohen Heyman","status":"lead","text":"[ב־Geni: אביה של חנה זוסמן, לבית היימן](GENI_CHANA)."},
 'miryam_heyman':{"name":"מרים מריאשה","alt":"Miryam Maryasha Heyman","status":"lead","text":"[ב־Geni: אמה של חנה זוסמן, לבית היימן](GENI_CHANA)."},
}
for k,v in extra.items(): P.setdefault(k,v)
P['raphael']['father']='nochem'; P['raphael']['mother']='naomi'
P['zussman']['father']='moshe_zussman'; P['zussman']['mother']='batya'
P['chana']['father']='yosef_heyman'; P['chana']['mother']='miryam_heyman'

def conv(txt):
    if not txt: return ''
    txt=html.escape(txt, quote=False)
    txt=re.sub(r'\[([^\]]+)\]\(([A-Z0-9_]+)\)', lambda m: m.group(1)+f'<a class="cite" data-src="{m.group(2)}">↗</a>', txt)
    txt=re.sub(r'&lt;&lt;([A-Z0-9_,]+)&gt;&gt;', lambda m: ''.join(f'<a class="cite" data-src="{k}">↗</a>' for k in m.group(1).split(',')), txt)
    txt=txt.replace('{family}','<span class="fam">מסורת משפחתית</span>')
    return '<p>'+txt.replace('\n','</p><p>')+'</p>'

living={'yoav','gershon','rachel'}|{k for k,p in P.items() if p.get('living')}
people={}
for k,p in P.items():
    people[k]={"name":p.get('name'),"full":p.get('full'),"alt":p.get('alt'),"years":p.get('years'),"place":p.get('place'),
      "when":p.get('when'),"status":p.get('status') or ('living' if k in living else 'ok'),"father":p.get('father'),"mother":p.get('mother'),
      "uncertain":p.get('link')=='uncertain',"siblings":p.get('siblings'),"story":conv(p.get('text')),"living":k in living}
people['yoav']['story']='<p>נקודת ההתחלה של העץ. נשוי לדורית, ולהם שישה ילדים: איתן, בנימין אהרן, ספיר, שהם, זיו ונעם. <span class="fam">מסורת משפחתית</span></p>'
for k,p in P.items():
    if p.get('sex'): people[k]['sex']=p['sex']
    if p.get('ord') is not None: people[k]['ord']=p['ord']
    for f in ('wiki','am','icon','era','tag','ce','am_est'):
        if p.get(f) is not None: people[k][f]=p[f]
    if p.get('tradition'): people[k]['trad']=(2 if p['tradition']=='tanakh' else 1)
    if p.get('spouse'): people[k]['spouse']=p['spouse']
for k,p in list(people.items()):
    for rel,sx in (('father','M'),('mother','F')):
        q=p.get(rel)
        if q in people and not people[q].get('sex'): people[q]['sex']=sx
people['gershon']['story']='<p>נולד ב־30.5.1952. אחיו: מנחם מילר, רפאל מילר, דבורה הורן. <span class="fam">מסורת משפחתית</span></p>'
people['rachel']['story']='<p>נולדה ב־19.5.1952 בספריה. אחיה ברוך אברהם וייס (1946–2025) חי רוב חייו בצפריה ונפטר ב־20.2.2025. <span class="fam">מסורת משפחתית</span></p>'

slots={1:'yoav',2:'gershon',3:'rachel',4:'binyamin',5:'batsheva',6:'alexander',7:'tova',8:'naftali',9:'nechama',10:'gershon_r',11:'dvora',12:'avraham_weiss',13:'hena_handler',14:'bspiegel',15:'dspiegel',16:'raphael',17:'haya',18:'zussman',19:'chana',20:'mordechai',21:'liba',22:'alter_mm',23:'bracha',26:'moshe_handler',27:'lea_handler',28:'eliezer_spiegel',29:'ita_spiegel',30:'israel_mordechai_spiegel',31:'rachel_weisz',32:'nochem',33:'naomi',34:'israel_zalman',35:'esther_hanna',36:'moshe_zussman',37:'batya',38:'yosef_heyman',39:'miryam_heyman',40:'gershon_sofer',41:'batsheva_sofer',42:'moshe_yitzhak',62:'yehuda_weisz'}
for n,k in slots.items(): people[k]['slot']=n
def _line(n):
    if n==2: return 'miller'
    if n==3: return 'weiss'
    if n<4: return None
    g=n.bit_length()-1
    return {4:'miller',5:'rokach',6:'weiss',7:'spiegel'}[n>>(g-2)]
for n,k in slots.items(): people[k]['line']=_line(n)
for k,p in P.items():
    if p.get('line') and k in people and not people[k].get('line'): people[k]['line']=p['line']

sources={k:{"title":v.get('title'),"url":v.get('url'),"kind":v.get('kind'),"basis":v.get('basis')} for k,v in S.items()}

docs=[
 dict(id='yv_hena',img='img/yv_hena.jpg',kind='דף עד',date='שנות ה־50',title='סבא כותב על אמו',src='YV_HENA',people=['hena_handler','alexander','avraham_weiss','moshe_handler','lea_handler'],
  text='דף עד ביד ושם, בכתב ידו של "ויס אלכסנדר" מצפריה, על אמו.',
  fields=[('שם','חנה (הנה) וייס, לבית הנדלר'),('גיל','60'),('מקום לידה','Homonna, צ׳כיה'),('הורים','משה ולאה'),('בעלה','אברהם'),('מקצוע','עקרת בית'),('מקום מגורים','Kishojilok (Kisújlak)'),('נרצחה','אושוויץ'),('המוסר','אלכסנדר וייס, בנה'),('הגר בכתובת','צפריה')]),
 dict(id='jg_zsigmond',img='img/jg_zsigmond.png',kind='רישום לידה',date='1896',title='זכריה נולד: האב Márton, האם Róza Weisz',src='JG_SUBCARP_ZSIGMOND',people=['israel_mordechai_spiegel','rachel_weisz','dspiegel'],
  text='מפתח JewishGen לרישום הלידות האזרחי של אזור מונקאץ\' (ארכיון זקרפטיה). Márton הוא השם האזרחי של מרדכי, ו־Róza של רחל. זה מקור אזרחי מ־1896, שאינו תלוי בדפי העד.',
  fields=[('ילד','Zsigmond (זכריה), 30.4.1896, מונקאץ\''),('אב','SPIEGL Marton, מ־Nagy Lucska'),('אם','WEISZ Roza, ממונקאץ\''),('מקור','Fund 1606, Opus 15, Delo 59, שורה 337')]),
 dict(id='jg_blanka',img='img/jg_blanka.png',kind='רישומי לידה',date='1920–1924',title='ילדי Bernát ו־Teréz Spiegel: ביניהם Blanka',src='JG_SUBCARP_BERNAT_TEREZ',people=['tova','bspiegel','dspiegel'],
  text='מפתח JewishGen לרישומי הלידה של קרפטורוסיה. Bernát ו־Teréz הם ברוך ודבורה. Blanka היא כנראה סבתא טובה, "בלונקו". השורה של Terez מ־1901 (בת Elias) שייכת למשפחה אחרת.',
  fields=[('Blanka','30.8.1920, Borhalom (Bobovyshche)'),('Izrael Márton','11.11.1921, Beregújfalu; "מורצי"'),('Piroska','23.2.1923, Beregújfalu'),('Malvin / Elvira','29.9.1924; Malvin נפטרה ב־1925')]),
 dict(id='cz1930_imbreg',img='img/cz1930_imbreg.png',kind='מפקד',date='1930',title='Blanka Spiegel אורחת באימרג',src='JG_CZ1930_IMBREG',people=['tova'],
  text='מפקד צ\'כוסלובקיה, 1.12.1930, אימרג שבמחוז טרביצ\'וב, ליד קישאוילוק. Blanka גרה בבית משפחת פרהלינגר; מרגיטה, האישה, נולדה ב־Velké Lučky, הכפר של משפחת דבורה.',
  fields=[('בית','63/1, גיליון 0183'),('Blanka','21.2.1921, Bobovišče; "גיסה", אורחת'),('ראש הבית','Armin Fröhlinger, 1895'),('אשתו','Margita, 11.5.1904, Velké Lučky')]),
 dict(id='yv_tova',img='img/yv_tova.jpg',kind='דף עד',date='שנות ה־50',title='סבא כותב על אחותו טובה',src='YV_TOVA_W',people=['alexander','avraham_weiss','hena_handler'],
  text='דף עד על טובה וייס, אחותו של סבא. נמסר מ"מושב צפריה".',
  fields=[('שם','טובה וייס'),('גיל','42'),('הורים','אברהם וחנה'),('מצב משפחתי','רווקה'),('מקום מגורים','Kisújlak'),('נרצחה','אושוויץ'),('המוסר','אלכסנדר וייס, אחיה'),('הגר בכתובת','מושב צפריה')]),
 dict(id='yv_avigdor',img='img/yv_avigdor.jpg',kind='דף עד',date='שנות ה־50',title='סבא כותב על אחיו אביגדור',src='YV_AVIGDOR',people=['alexander','avraham_weiss','hena_handler'],
  text='דף עד על אביגדור וייס, אחיו הצעיר של סבא, שנספה במחנות העבודה באוקראינה.',
  fields=[('שם','אביגדור וייס'),('נולד','1916'),('הורים','אברהם וחנה'),('מקום מגורים','Kisújlak'),('נספה','אוקראינה, 1944'),('המוסר','אלכסנדר וייס, אחיו'),('הגר בכתובת','צפריה')]),
 dict(id='yv_baruch',img='img/yv_baruch.jpg',kind='דף עד',date='13.11.1955',title='מרדכי שפיגל כותב על אביו',src='YV_BARUCH',people=['bspiegel','dspiegel','tova','eliezer_spiegel','ita_spiegel'],
  text='דף עד על ברוך שפיגל, אביה של סבתא טובה, שמילא אחיה מרדכי ("מורצי") ביפו. השדות כאן הם מה שקראתי בכתב היד.',
  fields=[('שם','ברוך שפיגל'),('נולד','1888'),('הורים','אליעזר ואיטה'),('מקום מגורים','Velky Dobroň'),('מקצוע','סוחר'),('אשתו','דבורה, 44'),('ילדים עד גיל 18','אליעזר 18, שרה 16, מינדל 14, יהודה 13'),('נרצח','אושוויץ'),('המוסר','מרדכי שפיגל, בנו, יפו')]),
 dict(id='yv_eliezer_b',img='img/yv_eliezer_b.jpg',kind='דף עד',date='6.5.1993',title='מרדכי כותב על אחיו אליעזר',src='YV_ELIEZER_B',people=['bspiegel','dspiegel','tova'],
  text='אחד משישה דפים שמילא מרדכי שפיגל בתל אביב ב־1993 על אחיו ואחיותיו. ממנו אנחנו לומדים שהילדים נולדו ב־Biel.',
  fields=[('שם','אליעזר שפיגל'),('נולד','1925, Biel, צ׳כוסלובקיה'),('הורים','ברוך ודבורה'),('מקום מגורים','Velka Dobroň'),('מקצוע','תלמיד'),('נרצח','אושוויץ, 1944'),('המוסר','מרדכי שפיגל, אחיו'),('הגר בכתובת','מצדה 6, תל אביב')]),
 dict(id='yv_rachel',img='img/yv_rachel.jpg',kind='דף עד',date='1993',title='מרדכי כותב על סבתו רחל',src='YV_RACHEL_SP',people=['rachel_weisz','israel_mordechai_spiegel','yehuda_weisz','dspiegel'],
  text='הדף שגילה את ההורים של סבתא־רבתא דבורה.',
  fields=[('שם','רחל שפיגל, לבית וייס'),('אביה','יהודה'),('בעלה','ישראל מרדכי שפיגל'),('מקום מגורים','Velike Lučky'),('בזמן המלחמה','סומוטור'),('מקצוע','עקרת בית'),('נרצחה','אושוויץ, 1944'),('המוסר','מרדכי שפיגל, נכדה')]),
 dict(id='yv_zecharja',img='img/yv_zecharja.jpg',kind='דף עד',date='1993',title='מרדכי כותב על דודו זכריה',src='YV_ZECHARJA',people=['israel_mordechai_spiegel','rachel_weisz','dspiegel'],
  text='זכריה, אחיה של דבורה, היה סוחר בסומוטור.',
  fields=[('שם','זכריה שפיגל'),('נולד','1896, Nagy Lucska'),('הורים','ישראל מרדכי ורחל (וייס)'),('אשתו','חיה'),('מקום מגורים','סומוטור'),('מקצוע','סוחר'),('נרצח','אושוויץ, 1944'),('המוסר','מרדכי שפיגל, אחיינו')]),
 dict(id='heshel',img='img/heshel.jpg',kind='מצבה',date='1996',title='המצבה של סבא יהושע השל',src='BG_HESHEL',people=['alexander','avraham_weiss'],
  text='בית העלמין האזורי עמק לוד, אחיעזר.',
  fields=[('נוסח','פ"נ בעלי אבינו וסבנו היקר / ר\' יהושע השל וייס / ב"ר אברהם ז"ל / איש צנוע ישר וירא שמים / טוב לב ואוהב את הבריות / נפ\' כ"ה בתמוז תשנ"ו / ת.נ.צ.ב.ה / לזכר בני משפחתו שנספו בשואה הי"ד')]),
 dict(id='warshavsky',img='img/warshavsky_rokach.jpg',kind='פנקס מוכתר',date='עד 1909',title='משפחת רוקח בפנקס המוכתר',src='FS_WARSHAVSKY_143',people=['mordechai','liba','gershon_r','batsheva_sofer'],
  text='פנקס "נתינים עות\'מאניים" של טודרוס ורשבסקי, המוכתר של העדה האשכנזית בירושלים. שכונת מאה שערים, משק בית 143. השנים לפי הלוח העות\'מאני (הרומי). כדי לקבל את השנה הלועזית מוסיפים 584.',
  fields=[('143','מרדכי בן גרשון רוקח · 1281 (1865/6)'),('בנו','אהרן נחום · 1311 (1895)'),('בנו','גרשון · 13?? (1901)'),('אמו','בת שבע בת הרש · 1255 (1839/40)'),('אשתו','ליבא בת משה · 1283 (1867)')]),
 dict(id='album_rafael',img='img/album_rafael.jpg',kind='אלבום משפחתי',date='לפני 1914',title='רפאל חיים מילר',src=None,people=['raphael','nochem','naftali'],
  text='דיוקן מאלבום המשפחה, מתוך המצגת "משפחת מילר לדורותיה" (2022). הכיתוב הוא זיכרון משפחתי, ולא רשומה.',
  fields=[('כיתוב','רפאל חיים בן נחום מילר, נולד בעיר העתיקה בירושלים, מלמד ב"עץ חיים" בבית הכנסת "החורבה" בעיר העתיקה. נלקח לשרת בצבא הטורקי במלחמת העולם הראשונה ועקבותיו אבדו.')]),
 dict(id='album_haya',img='img/album_haya.jpg',kind='אלבום משפחתי',date='',title='חיה רחל מילר',src=None,people=['haya','israel_zalman','naftali'],
  text='דיוקן מאלבום המשפחה.',
  fields=[('כיתוב','חיה רחל רעייתו, אמא של נפתלי, נולדה אף היא בעיר העתיקה בירושלים')]),
 dict(id='album_1920',img='img/album_1920.jpg',kind='אלבום משפחתי',date='1920',title='חיה רחל וילדיה',src=None,people=['haya','naftali','raphael'],
  text='מאלבום המשפחה. רפאל חיים כבר לא בתמונה: הוא גויס לצבא הטורקי ונעלם.',
  fields=[('כיתוב','חיה רחל וילדיה. בכור הבנים נפתלי, ישראל, …, חנה, משה ושמואל. שרה הקטנה ליד סבתא רחל.')]),
 dict(id='album_naftali_dova',img='img/album_naftali_dova.jpg',kind='אלבום משפחתי',date='בערך 1921',title='נפתלי ודובה נחמה',src=None,people=['naftali','nechama','zussman'],
  text='מאלבום המשפחה. הם נישאו בירושלים ב־1921.',
  fields=[('כיתוב','סבא נפתלי וסבתא דובה נחמה. לסבתא, שהיתה יתומה מהוריה, חיפשו שידוך ומצאו את ר\' נפתלי. כששמעה סבתא שנפתלי צבעי סרבה להינשא לו ונסעה לתל-אביב לאחותה ליבע-לאה. שם הגיע אליה מכתב נרגש מנפתלי החתן ונתרצתה לו. שבה לירושלים ושם נישאו.')]),
 dict(id='album_naftali',img='img/album_naftali.jpg',kind='אלבום משפחתי',date='',title='נפתלי הרץ מילר',src=None,people=['naftali','raphael','haya'],
  text='מאלבום המשפחה. התאריך העברי בכיתוב, ב\' בטבת תרנ"ו, הוא 19.12.1895. התאריכים הלועזיים בכיתוב לא מתאימים לתאריכים העבריים.',
  fields=[('כיתוב','סבא נפתלי הרץ, בנם של רפאל חיים ואשתו חיה רחל. נולד בירושלים, ב\' טבת תרנ"ו, 27.12.85. נפטר י"ב טבת תשכ"ח, 26.1.68. שמיים בכו ביום מותו ושלג ירד. במקצועו היה בעל מלאכות רבות: מסגר, חלבן, צבע וגם חייל (שרת בצבא הטורקי, בים המלח ובדמשק).')]),
 dict(id='ca1931',img='img/ca1931_freedman.png',kind='מפקד',date='1931',title='קלרה במפקד קנדה 1931: ילידת Palestine, הוריה ילידי רוסיה',src='CA1931_FREEDMAN',people=['raphael','nochem'],
  text='וויניפג, 362 Redwood Ave. בעמודות מימין: מקום הלידה של האדם, של אביו ושל אמו. אצל קלרה: Palestine, Russia, Russia. אצל הילדים: האב מרוסיה והאם מ־Palestine.',
  fields=[('קלרה','אשתו של Maurice Freedman, בת 48'),('מקום הלידה','Palestine; האב והאם: רוסיה')]),
 dict(id='la1939',img='img/la1939_anne.png',kind='נישואין',date='1939',title='תעודת הנישואין של אן, בתה של קלרה, לוס אנג\'לס 1939',src='LA1939_ANNE',people=['raphael','nochem'],
  text='שם הנעורים של האם: Clara Miller; מקום הלידה של האם: Palestine.',
  fields=[('האב','Morris Freedman, רוסיה'),('האם','Clara Miller, Palestine')]),
 dict(id='mb_hymae',img='img/mb_hymae.jpg',kind='רישום לידה',date='1907',title='הלידה של חיים (Hymae), בנה של קלרה, בוויניפג',src='MB_BIRTH_HYMAE',people=['raphael','nochem'],
  text='אינדקס הלידות של מניטובה, תצוגה מפורטת (רישום 1907-007543). שם האם: Clara, שם נעורים Miller. השדות של האב ריקים באינדקס באינטרנט.',
  fields=[('הילד','Hymae Freedman, נולד ב־5.8.1907 בוויניפג'),('האם','Clara Miller')]),
 dict(id='clara_grave',img='img/clara_grave.jpg',kind='מצבה',date='1936',title='המצבה של קלרה (חנה חייקע), אחות רפאל חיים',src='FAG_CLARA',people=['raphael','nochem'],
  text='בית העלמין B\'nay Abraham, וויניפג, קנדה. צילום: Find a Grave (Stephaniej). המסמך הראשון שמזכיר את נחום.',
  fields=[('נוסח','אשה חשובה וצנועה מרת / חנה חייקע פרידמאן בת ר\' / נחום נפטרה כ"ה ימים בחדש / ניסן בשנת תרצ"ו נולדה בעיר / ירושלים בת ארבעה וחמשים / ת\'נ\'צ\'ב\'ה'),('תאריך','כ"ה בניסן תרצ"ו = 17.4.1936')]),
 dict(id='naftali_old',img='img/naftali_old.jpg',kind='תמונה משפחתית',date='',title='נפתלי הרץ מילר בזקנתו',src=None,people=['naftali'],
  text='תמונה ממוסגרת מהמשפחה, שיואב שלח בדצמבר 2026. הזיהוי לפי המשפחה. נפתלי נפטר ב־1968, בגיל 72, כך שהתמונה כנראה משנות ה־50 או ה־60.',
  fields=[]),
 dict(id='dova_naftali',img='img/dova_naftali.jpg',kind='תמונה משפחתית',date='שנות ה־60',title='דובה נחמה ונפתלי הרץ עם נכד',src=None,people=['nechama','naftali'],
  text='תמונה מהמחשב של יואב. מי הנער באמצע? עוד לא ידוע.',
  fields=[]),
 dict(id='tova',img='img/tova.jpg',kind='מצבה',date='1997',title='המצבה של סבתא טובה',src='BG_TOVA',people=['tova','bspiegel','dspiegel'],
  text='בית העלמין האזורי עמק לוד, אחיעזר. על המצבה מונצחים הוריה, אחיה ובתה התינוקת.',
  fields=[('נוסח','פ"נ אשה יראת אלהים / מאירת פנים וגומלת חסד / טובה שרה וייס / בת ר\' ברוך שפיגל ז"ל / נפ\' י"ב באייר תשנ"ז / לזכר הקדושים / הוריה ר\' ברוך ומרת דבורה / אחיה אליעזר, יהודה לייב ויצחק אייזיק / אחיותיה מינדל וייטו / שנספו בשואה הי"ד / לזכר בתה התינוקת חנה דבורה ז"ל')]),
 dict(id='batsheva',img='img/batsheva.jpg',kind='מצבה',date='1993',title='המצבה של סבתא בת שבע',src='BG_BATSHEVA',people=['batsheva','gershon_r'],
  text='הר המנוחות, ירושלים.',fields=[('נוסח','בת שבע מילר / בת הקדוש / ר\' גרשון רוקח / נפטרה ביום הושענא רבא תשנ"ד')]),
 dict(id='binyamin',img='img/binyamin.jpg',kind='מצבה',date='2009',title='המצבה של סבא בנימין יצחק',src='BG_BINYAMIN',people=['binyamin','naftali','nechama'],
  text='הר המנוחות, ירושלים.',fields=[('נוסח','פ"נ אבינו ומורנו ר\' בנימין יצחק מילר / בן ר\' נפתלי הרץ ודובה נחמה ז"ל / בן ירושלים / שליח ציבור וקורא בתורה / נפטר ז\' כסלו תש"ע')]),
 dict(id='naftali',img='img/naftali.jpg',kind='מצבה',date='1968',title='המצבה של נפתלי הרץ',src='BG_NAFTALI',people=['naftali','raphael'],
  text='הר המנוחות, ירושלים. התמלול ב־BillionGraves ("כ\' בטבת") שגוי. על האבן כתוב י"ב בטבת.',fields=[('נוסח','פ"נ הר\' נפתלי הרץ / בהר"ר רפאל חיים ז"ל / מילר / יליד ירושלים / נלב"ע בש"ק י"ב טבת תשכ"ח')]),
 dict(id='isa1948',img='img/isa1948_rokach.jpg',kind='רשימת דיירים',date='1948',title='משפחת רוקח במאה שערים, מאי 1948',src='ISA_1948_ROKACH',people=['batsheva','gershon_r','dvora'],
  text='ארכיון המדינה, ועדת ירושלים והמושל הצבאי: רשימת הדיירים לפי בניין, 3–8.5.1948. זה תיאור התיק בקטלוג; התיק הסרוק עצמו לא נפתח. בת שבע עדיין בשם רוקח, בבית של גרשון ודבורה.',
  fields=[('מקום','מאה שערים, בית גינצברג (גוש 63, חלקה 58)'),('דיירים','רוקח גרשון · רוקח דבורה · רוקח בת שבע · רוקח מרדכי · רוקח איטה'),('תיק','⁦ג-1341/104⁩; אותם שמות גם ב⁦ג-1367/405⁩, אוגוסט 1948')]),
 dict(id='gershon_rokach',img='img/gershon_rokach.jpg',kind='דף הנצחה',date='1948',title='גרשון רוקח, דף ההנצחה',src='LAAD_GERSHON',people=['gershon_r','mordechai','dvora','batsheva'],
  text='אתר "לעד" של הביטוח הלאומי, לזכר אזרחים שנהרגו בפעולות איבה.',
  fields=[('נולד','ט"ז בניסן תרס"א (5.4.1901), ירושלים'),('אביו','מרדכי ראובן'),('מגורים','מאה שערים, עם אשתו דבורה וארבעת ילדיו'),('עבודה','חברה קדישא "קהילת ירושלים"'),('נהרג','9.7.1948, מאש ירדנית ליד גאולה, בדרכו לקבור הרוג בסנהדריה'),('קבור','הר המנוחות, חלקת קהילת ירושלים')]),
 dict(id='mc1875_gershon',img='img/mc1875_gershon.jpg',kind='מפקד',date='1875',title='מפקד מונטיפיורי: משפחת גרשון סופר',src='MC1875_GERSHON_SCAN',people=['gershon_sofer','batsheva_sofer','mordechai'],
  text='מפקד יהודי ירושלים שערך משה מונטיפיורי, 1875. כולל ווהלין, מס\' 4701. הבן ראובן הוא מרדכי ראובן.',
  fields=[('שם','Gershon Sofer'),('גיל','45'),('מקום לידה','Iași, רומניה'),('שנת עלייה','1866'),('מקצוע','סופר; ראש הישיבה בבית המדרש פועלי צדק'),('אשתו','Batsheva Sofer'),('ילדים','Miriam 15, Tzivia 9, Reuven 6'),('הערה','באותה שנה היו בירושלים עוד שני סופרים בשם גרשון: מביחוב (חב"ד) ומקלווריה (פרושים)')]),
 dict(id='mc1875_iz',img='img/mc1875_iz.jpg',kind='מפקד',date='1875',title='מפקד מונטיפיורי: ישראל זלמן',src='MC1875_IZ_SCAN',people=['israel_zalman','esther_hanna','haya'],
  text='כולל ורשה, מס\' 4520. הבת חיה רחל היא כנראה סבתא־רבתא של גרשון. הספק הוא אם היא אמו של נפתלי הרץ.',
  fields=[('שם','Yisrael Zalman'),('גיל','33'),('מקום לידה','Węgrów, פולין'),('שנת עלייה','1871'),('אשתו','Esther Hanna'),('ילדים','Sara Rivka (3), Haya Rahel (1)')]),
 dict(id='moo_iz',img=None,kind='כרטיס קבר',date='1897',title='הר הזיתים: ישראל זלמן מווגרוב',src='MOO_ISRAELZALMAN',people=['israel_zalman','haya'],
  text='המצבה מוסיפה את שם אביו, אלכסנדר, ואת עיר המוצא. התאריך זהה לתאריך הפטירה ב־Geni.',
  fields=[('נוסח המצבה','פ"נ ר\' ישראל זלמן ב"ר אלכסנדר חייט מווינגראווע נ\' ו\' ניסן תרנ"ז'),('תאריך','8.4.1897'),('חברה קדישא','הראשית והכללית (פרושים)')]),
 dict(id='moo_mordechai',img=None,kind='כרטיס קבר',date='1939',title='הר הזיתים: מרדכי ראובן רוקח',src='MOO_MORDECHAI',people=['mordechai','gershon_sofer'],
  text='מאגר איתור הקברים בהר הזיתים, כרטיס 40853.',fields=[('שם','ר\' מרדכי ראובן רוקח'),('שם האב','גרשון'),('תאריך בכרטיס','כ"ז באדר תרצ"ט (18.3.1939, שבת: כנראה יום הפטירה)'),('חלקה','חברה קדישא חסידים, שורה 7, קבר 11')]),
 dict(id='moo_liba',img=None,kind='כרטיס קבר',date='1948',title='הר הזיתים: ליבע רוקח',src='MOO_LIBA',people=['liba','moshe_yitzhak','mordechai'],
  text='כרטיס 179466.',fields=[('נוסח','פ"נ ליבע בת ר\' משה יצחק רוקח ע"ה / אלמנת ר\' מרדכי ראובן רוקח ע"ה / נלב"ע ט"ו שבט'),('נקברה','26.1.1948'),('חלקה','חסידים, חלקה א, שורה יט, קבר 7')]),
 dict(id='moo_zussman',img=None,kind='כרטיס קבר',date='1916',title='הר הזיתים: בנימין יצחק זוסמן',src='MOO_ZUSSMAN',people=['zussman','moshe_zussman'],
  text='כרטיס 71868.',fields=[('נוסח','הרב בנימין יצחק בהר משה זצ"ל זוסמן / נפ\' י"ג כסלו תרע"ז')]),
]
for d in docs: d['fields']=[list(f) for f in d['fields']]

events=[
 (1830,'גרשון נולד','בערך, לפי גילו במפקד 1875. לא הוכרע אם זה גרשון מיאשי או גרשון ב"ר מרדכי מביחוב (נולד בערך ב־1825).',['gershon_sofer'],'mc1875_gershon','MC1875_GERSHON_SCAN','iasi'),
 (1862,'בנימין יצחק זוסמן נולד בווילנה','לפי Geni.',['zussman'],None,'GENI_ZUSSMAN','vilna'),
 (1866,'גרשון עולה לירושלים','לפי מפקד 1875: גרשון מיאשי עלה ב־1866 לכולל ווהלין. המועמד השני, גרשון ב"ר מרדכי מביחוב, עלה ב־1865 לכולל חב"ד.',['gershon_sofer','batsheva_sofer'],'mc1875_gershon','MC1875_GERSHON_SCAN','iasi'),
 (1866,'רפאל חיים מילר נולד','לפי Geni. לפי אלבום המשפחה נולד בעיר העתיקה, אבל במפקדים של 1866 ו־1875 המשפחה לא בירושלים, כך שכנראה נולד בליטא.',['raphael'],None,'GENI_RAPHAEL','vabolnik'),
 (1869,'מרדכי ראובן רוקח נולד בירושלים','הדור הראשון בקו רוקח שנולד בירושלים.',['mordechai'],None,'GENI_MORDECHAI','jerusalem'),
 (1871,'ישראל זלמן עולה מוונגרוב','אביה של חיה רחל, שנולדה בירושלים ב־1874 והייתה לאמו של נפתלי הרץ.',['israel_zalman'],'mc1875_iz','MC1875_ISRAELZALMAN','wegrow'),
  (1875,'מפקד מונטיפיורי','גרשון סופר, בן 45, ראש ישיבת פועלי צדק, עם בת שבע, מרים, צביה, וראובן בן ה־6. במפקד אין עדיין אף מילר בירושלים.',['gershon_sofer','mordechai'],'mc1875_gershon','MC1875_GERSHON','jerusalem'),
 (1878,'משפחת נחום מילר מגיעה מליטא','לפי המשפחה, מוואבאלניק (Vabalninkas) שבמחוז וילנה. השנה משוערת, בין 1874 ל־1881: פיליפ נולד ב"קובנה" ב־1874, וקלרה בירושלים ב־1881.',['nochem','raphael'],None,'MC_VABALNINKAS','vabolnik'),
 (1906,'קלרה ומוריס פרידמן מגיעים לקנדה','לפי מפקדי 1916 ו־1921 הגיעו ב־1906, עם בן בשם Izrael, יליד רוסיה. אחר כך נולדו להם עוד שבעה ילדים, רובם בוויניפג.',['nochem','raphael'],'ca1931','CA1916_FREEDMAN',None),
 (1881,'קלרה (חנה חייקע) נולדת בירושלים','"בת ר\' נחום, נולדה בעיר ירושלים", לפי המצבה שלה בוויניפג; תאריך הלידה ברישום הפטירה: 13.8.1881. כלומר משפחת נחום מילר כבר הייתה בירושלים.',['nochem','raphael'],'clara_grave','FAG_CLARA','jerusalem'),
 (1895,'נפתלי הרץ נולד בירושלים','בב\' בטבת תרנ"ו (19.12.1895), לפי אלבום המשפחה. "יליד ירושלים", כך כתוב על מצבתו.',['naftali','haya','raphael'],'album_naftali','BG_NAFTALI','jerusalem'),
 (1888,'ברוך שפיגל נולד','ב־26.8.1888 ב־Nové Davidkovo, ליד מונקאץ\', לפי מפקד 1930. לימים סוחר ב־Velky Dobroň.',['bspiegel'],None,'SLK1930_BIEL',None),
 (1895,'ברית המילה של אהרן נחום','מרדכי ראובן רוקח מודיע בעיתון חבצלת על נדבה לכבוד ברית בנו, בח\' באב תרנ"ה.',['mordechai'],None,'HZT1895_BRIT','jerusalem'),
 (1896,'זכריה שפיגל נולד','בנם של ישראל מרדכי ורחל שפיגל, ואחיה של דבורה. ברישום הלידה האזרחי: Zsigmond, נולד ב־30.4.1896 במונקאץ\', בן Márton Spiegl מ־Nagy Lucska ו־Róza Weisz. לימים סוחר בסומוטור; במפקד 1930 הוא רשום שם כ־Zigmund, עם אשתו Helena ושישה ילדים.',['israel_mordechai_spiegel','rachel_weisz'],'jg_zsigmond','JG_SUBCARP_ZSIGMOND','lucky'),
 (1897,'ישראל זלמן נפטר','קבור בהר הזיתים, בחלקת הפרושים. המצבה נותנת את שם אביו, אלכסנדר.',['israel_zalman'],'moo_iz','MOO_ISRAELZALMAN','jerusalem'),
 (1901,'גרשון רוקח נולד בירושלים','ובאותה שנה נולדה בווישנייבה נחמה דובה זוסמן.',['gershon_r','nechama'],'gershon_rokach','LAAD_GERSHON','jerusalem'),
 (1909,'משפחת רוקח בפנקס המוכתר','מאה שערים, בית 143: מרדכי בן גרשון רוקח, הבנים אהרן נחום וגרשון, אמו בת שבע בת הרש, ואשתו ליבא בת משה.',['mordechai','liba','gershon_r','batsheva_sofer'],'warshavsky','FS_WARSHAVSKY_143','jerusalem'),
 (1914,'רפאל חיים מגויס לצבא הטורקי','לפי אלבום המשפחה, רפאל חיים, מלמד ב\'עץ חיים\', נלקח לצבא הטורקי במלחמת העולם הראשונה ועקבותיו אבדו. גם נפתלי שירת בצבא הטורקי, בים המלח ובדמשק.',['raphael','naftali'],'album_rafael',None,'jerusalem'),
 (1920,'חיה רחל וילדיה','תמונה משפחתית: חיה רחל עם נפתלי, ישראל, חנה, משה, שמואל ושרה הקטנה.',['haya','naftali'],'album_1920',None,'jerusalem'),
 (1916,'בנימין יצחק זוסמן נפטר','בימי הרעב של מלחמת העולם הראשונה. קבור בהר הזיתים. באותה שנה נולד בזמפלין אביגדור וייס.',['zussman','alexander'],'moo_zussman','MOO_ZUSSMAN','jerusalem'),
 (1898,'דבורה נולדה ב־Veľké Lučky','ב־28.2.1898, לפי מפקד 1930.',['dspiegel'],None,'SLK1930_BIEL','lucky'),
 (1919,'ברוך ודבורה נישאים','ב־2.11.1919, לפי מפקד 1930.',['bspiegel','dspiegel'],None,'SLK1930_BIEL',None),
 (1920,'טובה (Blanka) נולדת','לפי רישום הלידה, Blanka, בתם של Bernát ו־Teréz Spiegel (ברוך ודבורה), נולדה ב־30.8.1920 ב־Borhalom שליד מונקאץ\'. המשפחה קראה לטובה "בלונקו". לפי רחל, בתה, כשעלתה לארץ לא נמצאה תעודת הלידה שלה, והיא השתמשה בתעודה של אחותה הצעירה שרה. מאז נקראה "שרה טובה".',['tova','bspiegel','dspiegel'],'jg_blanka','JG_SUBCARP_BERNAT_TEREZ',None),
 (1921,'ילדי ברוך ודבורה נולדים','מרדכי (Izrael Márton) נולד ב־11.11.1921 ב־Beregújfalu, הוא Nové Selo שליד ברגסס; ברוך היה אז מנהל יערות. אחריו Piroska (1923) ו־Malvin (1924, נפטרה ב־1925). האחרים נולדו ב־Biel בין 1926 ל־1936. בהמשך עברה המשפחה ל־Velky Dobroň.',['bspiegel','dspiegel','tova'],'yv_eliezer_b','YV_ELIEZER_B','biel'),
 (1930,'Blanka גרה באימרג','במפקד 1930 היא לא בבית ההורים ב־Bieľ, אלא אורחת אצל משפחת פרהלינגר באימרג, ליד קישאוילוק, הכפר של אלכסנדר וייס.',['tova'],'cz1930_imbreg','JG_CZ1930_IMBREG',None),
 (1926,'המשפחה עוברת ל־Bieľ','ברוך רשום כמי שהגיע ל־Bieľ ב־10.2.1926.',['bspiegel','dspiegel'],None,'SLK1930_BIEL','biel'),
 (1921,'נפתלי הרץ נושא את דובה נחמה','ברשומת הנישואין בירושלים: "בן רפאל חיים וחיה רחל".',['naftali','nechama','haya','raphael'],None,'IGRA_MAR1921_NAFTALI','jerusalem'),
 (1926,'בנימין יצחק מילר נולד','"בן ירושלים", כך כתוב על מצבתו.',['binyamin'],'binyamin','BG_BINYAMIN','jerusalem'),
 (1930,'מפקד צ\'כוסלובקיה ב־Bieľ','ב־1.12.1930 גרים בבית 159 ברוך, דבורה וחמישה ילדים: מרדכי, אליעזר, שרה, מינדל ויהודה לייב. טובה לא רשומה בבית.',['bspiegel','dspiegel','tova'],None,'SLK1930_BIEL','biel'),
 (1930,'בת שבע רוקח נולדה','לפי Geni.',['batsheva'],None,'GENI_BATSHEVA','jerusalem'),
 (1939,'מרדכי ראובן רוקח נפטר','נקבר בהר הזיתים. כרטיס הקבר נותן את שם אביו, גרשון.',['mordechai'],'moo_mordechai','MOO_MORDECHAI','jerusalem'),
 (1940,'אלתר שטיינברג נפטר בירושלים','לפי מאגר הפטירות של ירושלים, 1939–1941. כנראה זה אלתר מנחם מנדל, אביה של דבורה רוקח.',['alter_mm'],None,'IGRA_DEATH_ALTER','jerusalem'),
 (1944,'השואה','אמו של סבא השל, חנה, ואחותו טובה נרצחו באושוויץ, ואחיו אביגדור נספה באוקראינה. הוריה של סבתא טובה, ברוך ודבורה שפיגל, נרצחו באושוויץ עם רוב ילדיהם.',['hena_handler','bspiegel','dspiegel','alexander','tova'],'yv_hena','YV_HENA','auschwitz'),
 (1946,'ברוך וייס נולד','בקישאוילוק, בנם הבכור של הרשו ובלנקה, שהכירו אחרי המלחמה בסומוטור.',['alexander','tova'],None,'TZAFRIA_HERSHU',None),
 (1948,'גרשון רוקח נהרג','ב־9 ביולי, מאש ירדנית, בדרכו לקבור הרוג. חצי שנה קודם, בינואר, נפטרה אמו ליבע.',['gershon_r','liba'],'gershon_rokach','LAAD_GERSHON','jerusalem'),
 (1949,'משפחת וייס עולה לארץ','הרשו, בלנקה וברוך עולים מצ\'כוסלובקיה ומתיישבים בבית נטוש בספריה. באותה שנה נולדת חנה דבורה, ש"נעלמה מוויצו" כתינוקת.',['alexander','tova'],None,'TZAFRIA_HERSHU','tzafria'),
 (1952,'גרשון מילר ורחל וייס נולדים','ההורים של יואב: גרשון, נכדם של משפחות מילר ורוקח, ורחל, בתם של השל וטובה וייס.',['gershon','rachel'],None,None,None),
 (1955,'מרדכי שפיגל ממלא דף עד','ביפו, על אביו ברוך. משם עולים שמות ההורים, אליעזר ואיטה.',['bspiegel','tova'],'yv_baruch','YV_BARUCH','telaviv'),
 (1968,'נפתלי הרץ נפטר','בשבת, י"ב בטבת תשכ"ח.',['naftali'],'naftali','BG_NAFTALI','jerusalem'),
 (1993,'בת שבע נפטרה','בהושענא רבה.',['batsheva'],'batsheva','BG_BATSHEVA','jerusalem'),
 (1993,'מרדכי שפיגל ממלא שוב דפי עד','בתל אביב, על אחיו ואחיותיו, על סבתו רחל ועל דודו זכריה. כך נודעו ההורים של דבורה.',['dspiegel','rachel_weisz','israel_mordechai_spiegel'],'yv_rachel','YV_RACHEL_SP','telaviv'),
 (1996,'יהושע השל וייס נפטר','ב־12 ביולי. קבור באחיעזר.',['alexander'],'heshel','BG_HESHEL','tzafria'),
 (1997,'טובה וייס נפטרת','ב־19 במאי, כעשרה חודשים אחרי בעלה. קבורה לידו באחיעזר.',['tova'],'tova','BG_TOVA','tzafria'),
 (2009,'בנימין יצחק מילר נפטר','שליח ציבור וקורא בתורה.',['binyamin'],'binyamin','BG_BINYAMIN','jerusalem'),
]
events+=[
 (1901,'לאון ספטל נולד','בטרנופול, לפי Geni.',['leon_seftel'],None,'GENI_SEFTEL','ternopil'),
 (1852,'משה אהרן פשדמייסקי נולד','בפיליפוב, מחוז סובאלק (לפי Geni).',['moshe_aharon_psh'],None,'GENI_SHADMI_TREE','filipow'),
 (1879,'אריה לייב פשדמייסקי נולד','בפיליפוב (לפי Geni).',['aryeh_shadmi','moshe_aharon_psh'],None,'GENI_AHARON_SHADMI','filipow'),
 (1882,'בתיה לאה בנימינוביץ נולדת','בקדאינייאי, ב־30 בדצמבר (לפי Geni).',['batya_leah_shadmi','israel_binyaminowitz','sarah_esther_lipman'],None,'GENI_AHARON_SHADMI','kedainiai'),
 (1910,'משפחת פשדמייסקי עוברת למינסק','משה, הבכור, נולד ב־1909 בקדאינייאי; האחים הבאים כבר במינסק (לפי Geni והמכלול).',['aryeh_shadmi','batya_leah_shadmi'],None,'HAMICHLOL_AVRAHAM_SHADMI','minsk'),
 (1918,'אהרן שדמי נולד','במינסק, בן אריה לייב ובתיה לאה פשדמייסקי.',['aharon_shadmi','aryeh_shadmi','batya_leah_shadmi'],None,'GENI_AHARON_SHADMI','minsk'),
 (1972,'אריה לייב שדמי נפטר','בד\' בניסן תשל"ב; קבור בחלקה המשפחתית בהר הזיתים (לפי Geni).',['aryeh_shadmi'],None,'GENI_AHARON_SHADMI','jerusalem'),
 (1974,'בתיה לאה שדמי נפטרת','בי"א בשבט תשל"ד; קבורה לצד בעלה בהר הזיתים (לפי Geni).',['batya_leah_shadmi'],None,'GENI_AHARON_SHADMI','jerusalem'),
 (1933,'אברהם שדמי בורח מברית המועצות ועולה','בכ"ג בשבט תרצ"ג חצה עם שני חברים את הגבול לפולין, ובעזרת הרב קוק קיבל סרטיפיקט לארץ ישראל (ויקיפדיה).',['aryeh_shadmi','batya_leah_shadmi'],None,'WIKI_AVRAHAM_SHADMI','minsk'),
 (1954,'חיה שדמי נולדת','ברחובות, ב־2 במרץ.',['chaya_tal','aharon_shadmi','miriam_shadmi'],None,'GENI_CHAYA_TAL','rehovot'),
 (1962,'חיים ספטל עולה לארץ','בגיל 12, באוניית צים "תיאודור הרצל". אחיו אהרן עלה לפניו.',['chaim_tal'],None,'JTA_1963_HERZL','buenosaires'),
 (1963,'שרה ספטל נפטרת בארגנטינה','ב־6 בדצמבר, אחרי שחיים כבר הפליג לארץ. נקברה בלה טבלדה שבבואנוס איירס.',['sara_seftel'],None,'JOWBR_SARA_TABLADA','buenosaires'),
 (1968,'לאון ספטל נפטר','בירושלים, לפי Geni.',['leon_seftel'],None,'GENI_SEFTEL','jerusalem'),
 (1984,'שרה ספטל מובאת לקבורה ברחובות','"הובאה ארצה ע"י משפחתה", בכ\' בתמוז תשד"מ. את הקבר העלה אחיינה דוד בורדוביץ\'.',['sara_seftel'],None,'BG_SARA_SEFTEL','rehovot'),
 (2008,'אהרן שדמי נפטר','ב־23 באוקטובר. קבור ברחובות מזרח.',['aharon_shadmi'],None,'BG_AHARON_SHADMI','rehovot'),
 (2026,'חיה טל נפטרת','ב־8 בספטמבר. קבורה ברחובות.',['chaya_tal'],None,'GENI_CHAYA_TAL','rehovot'),
]
events=[dict(y=y,title=a,text=b,people=c,doc=d,src=e,place=f) for (y,a,b,c,d,e,f) in events]
events.sort(key=lambda x:x['y'])

places={
 'jerusalem':dict(name='ירושלים',sub='מאה שערים, הר הזיתים, הר המנוחות',people=['gershon_sofer','mordechai','gershon_r','batsheva','naftali','binyamin','raphael','haya','zussman','liba','gershon','aryeh_shadmi','batya_leah_shadmi','leon_seftel']),
 'tzafria':dict(name='צפריה ואחיעזר',sub='המושב, ובית העלמין האזורי עמק לוד',people=['alexander','tova','rachel']),
 'iasi':dict(name='יאשי (Iași)',sub='רומניה. מכאן עלה ב־1866 גרשון "סופר", אחד משני המועמדים לאביו של מרדכי ראובן',people=['gershon_sofer','batsheva_sofer']),
 'bykhaw':dict(name='ביחוב (Bykhaw)',sub='בלארוס. מכאן עלה ב־1865 גרשון ב"ר מרדכי, סופר סת"ם בכולל חב"ד: המועמד השני',people=['gershon_sofer']),
 'telaviv':dict(name='תל אביב–יפו',sub='כאן מילא מרדכי שפיגל את דפי העד, ב־1955 וב־1993',people=['tova']),
 'vabolnik':dict(name='וואבאלניק? (Vabalninkas)',sub='ליטא, ליד פוניבז\'. המשפחה זוכרת "ובויניק" שבמחוז וילנה; וואבאלניק היא ההצעה שלי. מועמדות אחרות בפלך וילנה: דובינגיי (ביידיש דובינעק) וקובילניק',people=['nochem','naomi','raphael']),
 'wegrow':dict(name='ונגרוב',sub='פולין. מכאן עלה ישראל זלמן ב־1871',people=['israel_zalman']),
 'vilna':dict(name='וילנה',sub='ליטא. כאן נולד בנימין יצחק זוסמן',people=['zussman']),
 'vishnyeva':dict(name='וישנייבה',sub='בלארוס. כאן נולדו חנה היימן ונחמה דובה',people=['chana','nechama']),
 'kisujlak':dict(name='Kisújlak',sub='זמפלין, סלובקיה. העיירה של משפחת וייס',people=['avraham_weiss','hena_handler','alexander']),
 'homonna':dict(name='Homonna',sub='היום Humenné. כאן נולדה חנה הנדלר',people=['hena_handler','moshe_handler','lea_handler']),
 'dobrony':dict(name='Velky Dobroň',sub='היום באוקראינה. כאן גרה משפחת ברוך שפיגל ב־1944',people=['bspiegel','dspiegel','tova','eliezer_spiegel','ita_spiegel']),
 'biel':dict(name='Biel',sub='Bél שבזמפלין. כאן גרה משפחת ברוך שפיגל מ־1926, ונולדו רוב הילדים',people=['bspiegel','dspiegel','tova']),
 'somotor':dict(name='סומוטור',sub='Somotor, זמפלין. כאן גרו זכריה שפיגל (מ־1922) ואמו רחל',people=['rachel_weisz']),
 'lucky':dict(name='Velike Lučky',sub="ליד מונקאץ'. ביתם של ישראל מרדכי ורחל שפיגל",people=['israel_mordechai_spiegel','rachel_weisz']),
 'rehovot':dict(name='רחובות',sub='כאן היה הרב אריה לייב שדמי רב, וכאן גרו חיים וחיה טל, הוריה של דורית. בבית העלמין רחובות מזרח קבורים שרה ספטל (הועברה מבואנוס איירס ב־1984), אהרן ומרים מינדל שדמי, וחיה טל',people=['chaim_tal','chaya_tal','dorit','sara_seftel','aharon_shadmi','miriam_shadmi','aryeh_shadmi']),
 'ternopil':dict(name='טרנופול',sub='בירת המחוז בגליציה, היום באוקראינה. המשפחה אמרה תמיד "מטרנופול", והתברר שהכוונה למחוז ולא לעיר. ב־JRI-Poland יש 234 רשומות ספטל מהמחוז',people=['aron_seftel']),
 'mogielnica':dict(name='מוגילניצה (Mogielnica)',sub='כפר בנפת טרמבובלה שבמחוז טרנופול. כאן נולד לאון ספטל ב־29 בינואר 1901, לפי תעודת הרישום הצבאי הארגנטינית שלו. כאן כנראה גרו גם אביו אהרן ואמו בתיה, שנספתה בשואה',people=['leon_seftel','aron_seftel','batya_seftel']),
 'monasterzyska':dict(name='מונסטז׳יסקה (Monasterzyska)',sub='בנפת בוצ׳אץ׳ שבמחוז טרנופול. מכאן יצא לאון ספטל ב־22 באוגוסט 1937 לדרכו לארגנטינה, לפי יומן המסע שכתב בעצמו. כאן כנראה גרו גם אשתו הראשונה ושני ילדיו, שנספו',people=['leon_seftel','leon_wife1','leon_child1','leon_child2']),
 'kosow':dict(name='קוסוב (Kosów)',sub='בנפת צ׳ורטקוב שבמחוז טרנופול. מכאן אהרון פעפער, שנרצח ב־1940, אביו של חנניה זפטל מנתניה — קרוב של חיים שהקשר המדויק אליו עוד לא ברור',people=['aharon_fefer','sara_fefer','hanania_zeftel']),
 'buenosaires':dict(name="בואנוס איירס (מחוץ למפה) ←",sub='ארגנטינה (מחוץ למפה). לאון הגיע ב־1937 ושרה ב־1938 באונייה Pulaski; הם נישאו כאן ב־1950, וכאן נולדו שלושת הבנים. שרה פעלה בבית הספר התורני "היכל התורה", ונקברה ב־1963 בלה טבלדה. חיים הפליג לארץ באוקטובר 1963, ימים אחרי יום הולדתו ה־12',people=['leon_seftel','sara_seftel','chaim_tal','aharon_seftel_b','zvika_seftel']),
 'montefiore':dict(name="קולוניה מונטפיורי (מחוץ למפה) ←",sub='מושבה חקלאית יהודית של יק"א במחוז סנטה פה שבארגנטינה, ליד תחנת באאס. מכאן גלויה בפולנית מ־30 באוגוסט 1939, יומיים לפני פרוץ המלחמה, מבת אל אביה. בדרכונה של שרה בורדוביץ׳ המקצוע רשום "חקלאית", ולכן ייתכן שזו המושבה של משפחת בורדוביץ׳',people=['sara_seftel','avraham_bord','esther_bord']),
 'minsk':dict(name='מינסק',sub='בלארוס. כאן נולדו אהרן שדמי (1918) ואחיו הרב אברהם (1910), ילדי אריה לייב ובתיה לאה פשדמייסקי',people=['aryeh_shadmi','batya_leah_shadmi','aharon_shadmi','israel_binyaminowitz']),
 'seta':dict(name='שטה (Šėta)',sub='ליטא, ליד קדאינייאי. לפי Geni, כאן נולד ישראל הכהן בנימינוביץ ב־1851, אביה של בתיה לאה שדמי; הוא נפטר במינסק ב־1923',people=['israel_binyaminowitz','michel_binyaminowitz']),
 'boston':dict(name="בוסטון (מחוץ למפה) ←",sub='ארצות הברית. לפי Geni, כאן נפטרה ב־1949 שרה אסתר בנימינוביץ לבית ליפמן מקדאינייאי, אמה של בתיה לאה שדמי',people=['sarah_esther_lipman']),
 'filipow':dict(name='פיליפוב',sub='מחוז סובאלק, פולין. לפי Geni, כאן נולד אריה לייב פשדמייסקי ב־1879',people=['aryeh_shadmi','moshe_aharon_psh','avraham_psh']),
 'kedainiai':dict(name='קדאינייאי (קיידאן)',sub='ליטא. לפי Geni, כאן נולדה בתיה לאה בנימינוביץ ב־1882',people=['batya_leah_shadmi','sarah_esther_lipman','yehuda_leib_lipman','beyla_salzberg','israel_binyaminowitz']),
 'ciechanowiec':dict(name='צ\'כנוביץ (Ciechanowiec)',sub='ליד ביאליסטוק. מכאן ברוך גוטרמן, אביה של מרים מינדל: לוי ורב בפולין, שהיגר לאמריקה. בתו מרים הלכה לכיוון ההפוך — הייתה בבית"ר ועלתה לארץ דרך התנועה',people=['miriam_shadmi','baruch_gutterman','batya_gutterman']),
 'auschwitz':dict(name='אושוויץ',sub='כאן נרצחו בני משפחות וייס ושפיגל, 1944',people=['hena_handler','bspiegel','dspiegel']),
}
moves=[('iasi','jerusalem','#a24a2a','1866?'),('bykhaw','jerusalem','#a24a2a','1865?'),('vabolnik','jerusalem','#1f6b5e','1874–1881'),('vilna','jerusalem','#1f6b5e',''),('vishnyeva','jerusalem','#1f6b5e',''),('kisujlak','tzafria','#4a4f8c',''),('dobrony','tzafria','#a07a1c',''),('biel','dobrony','#a07a1c',''),('mogielnica','monasterzyska','#7a3f7a',''),('monasterzyska','buenosaires','#7a3f7a','1937'),('montefiore','buenosaires','#7a3f7a',''),('buenosaires','rehovot','#7a3f7a','1963'),('filipow','minsk','#2f6f93',''),('kedainiai','minsk','#2f6f93',''),('minsk','jerusalem','#2f6f93',''),('seta','minsk','#2f6f93',''),('kedainiai','boston','#2f6f93','')]
m=json.load(open(os.path.join(ROOT,'research/map.json')))
m['pts'].update({"rehovot": [718.7, 1005.9], "ternopil": [460.6, 348.8], "minsk": [515.9, 152.6], "filipow": [379.0, 139.3], "kedainiai": [415.2, 85.7], "ciechanowiec": [374.0, 209.6], "buenosaires": [14.0, 1088.0], "mogielnica": [462.3, 365.6], "monasterzyska": [454.0, 372.0], "kosow": [462.0, 369.3], "montefiore": [14.0, 1056.0], "seta": [423.8, 86.1], "boston": [14.0, 40.0]})
data=dict(people=people,sources=sources,docs=docs,events=events,places=places,moves=moves,map=m,basis_labels=t.get('basis_labels',{}),hypotheses=t.get('hypotheses',[]),ruled_out=t.get('ruled_out',[]))
links={}
for l in t.get('links',[]):
    rel='father' if P.get(l['child'],{}).get('father')==l['parent'] else 'mother'
    links.setdefault(l['child'],{})[rel]=dict(grade=l['grade'],why=l['why'],key=l.get('key') or None,conflict=l.get('conflict') or None)
RANK={'proven':0,'probable':1,'lead':2}
lines=[]
for ln in t.get('lines',[]):
    ch=ln['chain']; steps=[]
    for a,b in zip(ch,ch[1:]):
        rel='father' if P[a].get('father')==b else 'mother'
        g=links.get(a,{}).get(rel,{}).get('grade','lead'); steps.append(dict(child=a,parent=b,grade=g))
    worst=max(steps,key=lambda x:RANK[x['grade']])
    lines.append(dict(name=ln['name'],chain=ch,steps=steps,weakest=worst))
data.update(links=links,lines=lines,link_labels=t.get('link_grade_labels',{}),link_grade_rule=t.get('link_grade_rule',''),family_claims=t.get('family_claims',[]))
import os, re as _re
if os.environ.get('SHARE'):
    def _yrs(s):
        m=_re.findall(r'\d{4}',s or ''); d=_re.search(r'[–-]\s*(\d{4})',s or '')
        return (int(m[0]) if m and not (s or '').strip().startswith(('–','-')) else None), (int(d.group(1)) if d else None)
    hide={k for k,p in people.items() if p.get('living')}
    for k in hide:
        p=people[k]; p.update(name='בן/בת משפחה (חי/ה)', full=None, alt='Living', years=None, place=None, when=None, story='<p>פרטים של אנשים חיים הוסתרו בגרסה הזאת.</p>', siblings=None)
    for k,p in people.items():
        b,_=_yrs(p.get('years'))
        if p.get('siblings') and b and b>=1920:
            for s in p['siblings']:
                if not _yrs(s.get('years'))[1]: s.update(name='(חי/ה)', years=None, text='')
    data['events']=[ev for ev in data['events'] if not set(ev.get('people') or [])&hide]
    data['family_claims']=[]
    for k in hide:
        for v in data.get('links',{}).get(k,{}).values(): v['why']=''
    data['docs']=[d for d in data['docs'] if not set(d.get('people') or [])&hide]
    data['docs']=[d for d in data['docs'] if d['id'] not in ('dova_naftali','isa1948','jg_blanka','cz1930_imbreg')]  # isa1948 names Bat Sheva's siblings, who may be living  # unidentified boy, maybe living
    data['share']=True

open(os.environ.get('OUT') or os.path.join(ROOT,'docs/data.json'),'w').write(json.dumps(data,ensure_ascii=False))
print(len(json.dumps(data,ensure_ascii=False)))
