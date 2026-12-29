"""Convert the Miller research (tree.json + family-page data) into an OurFamily.md v2 archive.

Usage: python3 to_ourfamily.py ARCHIVE_DIR
The archive must already exist (npm run init). Writes JSON records, copies document images,
preserves raw reports, and writes MIGRATION.md and OURFAMILY.md.
"""
import json, os, re, shutil, sys, glob, hashlib, collections

ARCH = sys.argv[1]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TREE = os.path.join(ROOT, 'research/tree.json')
DATA = os.path.join(ROOT, 'docs/data.json')
IMG = os.path.join(ROOT, 'docs/img')
VERS = os.path.join(ROOT, 'research/versions')
COORDS = json.load(open(os.path.join(ROOT, 'research/place_coords.json')))
BY = 'Claude, עם יואב מילר'

t = json.load(open(TREE)); d = json.load(open(DATA))
S = t['sources']; TP = t['people']; DP = d['people']
counts = collections.Counter(); review = []; left_out = []

def w(coll, rec):
    path = os.path.join(ARCH, coll, rec['id'] + '.json')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    rec = {k: v for k, v in rec.items() if v not in (None, '', [], {}) or (k in ('supporting', 'opposing') and v == [])}
    json.dump(rec, open(path, 'w'), ensure_ascii=False, indent=2)
    counts[coll] += 1

CITE = re.compile(r'\[([^\]]*)\]\(([A-Z0-9_,]+)\)')
def plain(s):
    s = CITE.sub(lambda m: m.group(1), s or '')
    return s.replace('{family}', '(לפי המשפחה)').strip()
def keys(*ss):
    out = []
    for s in ss:
        for m in CITE.finditer(s or ''):
            for k in m.group(2).split(','):
                if k in S and k not in out: out.append(k)
    return out

# ---- dates of first appearance, from the saved tree versions ----
vdate = {v['v']: v['date'] for v in t['versions']}
MONTHS = {'Dec': '12', 'Nov': '11'}
def iso(dstr):
    dd, mon, yy = dstr.split()
    return f'{yy}-{MONTHS[mon]}-{int(dd):02d}'
vfiles = []
for f in glob.glob(VERS + '/tree-v*.json'):
    m = re.match(r'.*/tree-v(\d+)\.json$', f)
    if m: vfiles.append((int(m.group(1)), f))
vfiles.sort()
vtexts = [(n, open(f).read()) for n, f in vfiles]
def first_seen(snippet, default='27 Dec 2026'):
    snippet = snippet[:40]
    for n, txt in vtexts:
        if snippet and json.dumps(snippet, ensure_ascii=False)[1:-1] in txt:
            return iso(vdate.get(n, default))
    return iso(default)
def at(day): return day + 'T00:00:00Z'

# ---- people ----
STATUS = {'strong': 'documented', 'ok': 'reported', 'lead': 'possible', 'living': 'reported'}
LIVING = {'yoav', 'gershon', 'rachel'}
def split_years(y):
    if not y: return None, None
    y = y.replace('~', 'c.')
    parts = re.split(r'\s*[–-]\s*', y, maxsplit=1)
    def fix(p):
        p = (p or '').strip()
        if not p: return None
        return re.sub(r'^c\.\s*', 'בערך ', p)
    return fix(parts[0]), fix(parts[1] if len(parts) > 1 else None)
def yr(s):
    m = re.search(r'\d{4}', s or ''); return int(m.group()) if m else None

people = {}
for k, p in DP.items():
    tp = TP.get(k, {})
    text = tp.get('text') or ''
    born, died = split_years(p.get('years'))
    life = 'living' if k in LIVING else ('deceased' if died or (yr(born) and yr(born) < 1925) or k not in TP else 'unknown')
    if k not in LIVING and not born and not died: life = 'deceased'
    names = [{'value': p['name'], 'kind': 'display', 'language': 'he', 'script': 'Hebr'}]
    if p.get('alt'): names.append({'value': p['alt'], 'kind': 'transliteration', 'language': 'en', 'script': 'Latn'})
    if p.get('full') and p['full'] != p['name']: names.append({'value': p['full'], 'kind': 'full', 'language': 'he', 'script': 'Hebr'})
    summary = plain(text) or plain(p.get('when') or '')
    if p.get('when') and plain(p['when']) not in summary: summary = (plain(p['when']) + '\n\n' + summary).strip()
    rec = dict(id=k, name=p['name'], aliases=[p['alt']] if p.get('alt') else None, names=names,
               born=born, died=died, life=life, status=STATUS.get(p.get('status'), 'reported'),
               summary=summary[:20000], sources=keys(text))
    people[k] = rec

# siblings become people, linked to the same parents
sib_rel = []
used = set(people)
def slug(base):
    i = 1
    while f'{base}{i}' in used: i += 1
    used.add(f'{base}{i}'); return f'{base}{i}'
SPECIAL = {'קלרה פרידמן': 'clara', 'פיליפ מילר': 'philip', 'אדית מילר': 'edit_miller'}
for k, p in DP.items():
    for s in p.get('siblings') or []:
        sid = SPECIAL.get(s['name']) or slug(f'{k}-sib')
        used.add(sid)
        born, died = split_years(s.get('years'))
        life = 'deceased' if died or (yr(born) and yr(born) < 1925) else ('living' if k in LIVING or (yr(born) and yr(born) >= 1925) else 'unknown')
        if sid in people: continue
        people[sid] = dict(id=sid, name=s['name'], born=born, died=died, life=life, status='reported',
                           summary=plain(s.get('note') or '') or None,
                           sources=keys(s.get('note') or ''))
        sib_rel.append((k, sid))
# Clara's own sources (from Rafael's records)
if 'clara' in people:
    people['clara']['sources'] = [x for x in ['FAG_CLARA', 'MB_DEATH_CLARA', 'MB_BIRTH_HYMAE', 'CA1931_FREEDMAN', 'CA1916_FREEDMAN',
                                               'CA1921_FREEDMAN', 'CA1926_FREEDMAN', 'LA1939_ANNE', 'FS_TREE_CLARA'] if x in S]
    people['clara']['status'] = 'documented'
    people['clara']['aliases'] = ['Clara Freedman', 'Clara Miller', 'חנה חייקע']
for rec in people.values(): w('people', rec)

# ---- relationships ----
GRADE = {'proven': 'documented', 'probable': 'reported', 'lead': 'possible'}
GLABEL = t.get('link_grade_labels', {})
rels = []; seen = set(); n = 0
def rid():
    global n; n += 1; return f'r{n}'
for l in t['links']:
    if l['child'] not in people or l['parent'] not in people: continue
    st = 'possible' if l.get('conflict') else GRADE[l['grade']]
    note = f"ציון במחקר: {GLABEL.get(l['grade'], l['grade'])}. " + plain(l.get('why'))
    if l.get('conflict'): note += ' סתירה פתוחה: ' + l['conflict']
    w('relationships', dict(id=rid(), **{'from': l['parent'], 'to': l['child']}, kind='parent', status=st,
                            note=note[:20000], sources=keys(l.get('why'), l.get('key') and f"[x]({l['key']})")))
    seen.add((l['parent'], l['child']))
for k, p in DP.items():  # parents in the data without a graded link
    for rel in ('father', 'mother'):
        par = p.get(rel)
        if par and par in people and (par, k) not in seen:
            w('relationships', dict(id=rid(), **{'from': par, 'to': k}, kind='parent', status='possible',
                                    note='קשר מתוך נתוני העץ, בלי ציון נפרד.'))
            seen.add((par, k)); review.append(f'קשר {par} ← {k} בלי ציון במחקר; סומן possible')
for k, sid in sib_rel:
    p = DP[k]; pars = [p.get('father'), p.get('mother')]
    pars = [x for x in pars if x and x in people]
    if pars:
        for par in pars:
            w('relationships', dict(id=rid(), **{'from': par, 'to': sid}, kind='parent', status='reported',
                                    note=f'אח/ות של {DP[k]["name"]}, לפי רשימת האחים בעץ.', sources=people[sid].get('sources')))
    else:
        w('relationships', dict(id=rid(), **{'from': k, 'to': sid}, kind='sibling', status='reported',
                                note='אח/ות לפי רשימת האחים בעץ; ההורים לא ברשומות.'))
couples = set()
for k, p in DP.items():
    f, m = p.get('father'), p.get('mother')
    if f in people and m in people and (f, m) not in couples:
        couples.add((f, m))
        w('relationships', dict(id=rid(), **{'from': f, 'to': m}, kind='partner', status='reported',
                                note=f'הורים של {p["name"]}.'))

# ---- places ----
for k, pl in d['places'].items():
    lat, lng = COORDS.get(k, (None, None))
    country = None
    for c in ['רומניה', 'בלארוס', 'ליטא', 'פולין', 'סלובקיה', 'אוקראינה']:
        if c in (pl.get('sub') or ''): country = c
    if k in ('jerusalem', 'tzafria', 'telaviv'): country = 'ישראל'
    w('places', dict(id=k, name=pl['name'], country=country, lat=lat, lng=lng,
                     precision='town' if lat is not None else None))

# ---- sources ----
REPO = [('familysearch.org', 'FamilySearch'), ('geni.com', 'Geni'), ('montefioreendowment', 'Montefiore Endowment'),
        ('billiongraves', 'BillionGraves'), ('findagrave', 'Find a Grave'), ('genealogy.org.il', 'IGRA'),
        ('yadvashem', 'Yad Vashem'), ('cityofdavid', 'Mount of Olives grave cards (City of David)'),
        ('vitalstats.gov.mb.ca', 'Manitoba Vital Statistics'), ('jewishgen', 'JewishGen'), ('archives.gov.il', 'Israel State Archives'),
        ('opentree.earth', 'OpenTree'), ('nli.org.il', 'National Library of Israel'), ('kehilalinks', 'JewishGen KehilaLinks')]
src_day = {}
for k, s in S.items():
    url = s.get('url') or ''
    repo = next((r for h, r in REPO if h in url), None)
    day = first_seen(k)
    src_day[k] = day
    w('sources', dict(id=k, title=(s.get('title') or k)[:450], citation=s.get('title'), repository=repo,
                      kind=s.get('kind'), url=url if url.startswith('http') else None, accessed=day))

# ---- events ----
KIND = [('נולד', 'birth'), ('נפטר', 'death'), ('נהרג', 'death'), ('עולה', 'immigration'), ('מגיע', 'immigration'),
        ('עוברת', 'move'), ('נושא', 'marriage'), ('נישאים', 'marriage'), ('מפקד', 'census'), ('מגויס', 'military'),
        ('דף עד', 'testimony'), ('דפי עד', 'testimony'), ('השואה', 'deportation'), ('ברית', 'record'), ('פנקס', 'record')]
ev_by_doc = collections.defaultdict(list); events = []
for i, e in enumerate(d['events'], 1):
    kind = next((v for kk, v in KIND if kk in e['title']), 'record')
    ppl = [x for x in e.get('people', []) if x in people]
    if not ppl: left_out.append(f'אירוע "{e["title"]}" בלי אנשים ברשומות'); continue
    loc = [{'place': e['place'], 'role': 'site'}] if e.get('place') in d['places'] else None
    if kind == 'immigration' and e.get('place') in d['places']:
        loc = [{'place': e['place'], 'role': 'origin'}, {'place': 'jerusalem', 'role': 'destination'}]
    if 'קנדה' in e['title']: loc = None
    ev = dict(id=f'e{i}', kind=kind, year=e['y'], people=ppl, text=(e['title'] + ('. ' + plain(e['text']) if e.get('text') else ''))[:20000],
              sources=[e['src']] if e.get('src') in S else None, locations=loc,
              status='documented' if e.get('src') else 'reported')
    events.append(ev)
    if e.get('doc'): ev_by_doc[e['doc']].append(ev['id'])
# moves that no event covers become migration events
have = {(l['place']) for ev in events if ev['kind'] == 'immigration' for l in ev.get('locations') or [] if l['role'] == 'origin'}
j = len(d['events'])
for o, dst, _, label in d['moves']:
    if o in have or o not in d['places'] or dst not in d['places']: continue
    j += 1
    ppl = [x for x in d['places'][o].get('people', []) if x in people] or ['yoav']
    ys = [int(x) for x in re.findall(r'\d{4}', label)]
    ev = dict(id=f'e{j}', kind='migration', people=ppl, text=f'מעבר מ{d["places"][o]["name"]} ל{d["places"][dst]["name"]}' + (f' ({label})' if label else ''),
              locations=[{'place': o, 'role': 'origin'}, {'place': dst, 'role': 'destination'}], status='reported')
    if ys: ev['year'] = ys[0]
    if len(ys) > 1: ev['endYear'] = ys[1]
    events.append(ev)
for ev in events: w('events', ev)

# ---- media + documents ----
for doc in d['docs']:
    if not doc.get('img'):
        review.append(f'מסמך {doc["id"]} בלי תמונה: נשמר כקריאה בלבד'); continue
    src = os.path.join(IMG, os.path.basename(doc['img']))
    if not os.path.exists(src): left_out.append(f'קובץ חסר: {doc["img"]}'); continue
    fn = os.path.basename(doc['img'])
    os.makedirs(os.path.join(ARCH, 'documents', doc['id']), exist_ok=True)
    shutil.copy2(src, os.path.join(ARCH, 'documents', doc['id'], fn))
    ppl = [x for x in doc.get('people', []) if x in people]
    if not ppl: ppl = ['yoav']; review.append(f'מסמך {doc["id"]} בלי אנשים; שויך ליואב')
    kind = 'portrait' if doc['id'] == 'naftali_old' else ('photo' if 'תמונה' in (doc.get('kind') or '') or 'תצלום' in (doc.get('kind') or '') else 'document')
    if kind == 'portrait': ppl = ppl[:1]
    tr = '\n'.join(f'{a}: {b}' for a, b in doc.get('fields') or [])
    w('media', dict(id=doc['id'], caption=doc['title'], filename=fn, people=ppl, events=ev_by_doc.get(doc['id']),
                    sources=[doc['src']] if doc.get('src') in S else None, kind=kind,
                    transcription=((plain(doc.get('text')) + ('\n\n' + tr if tr else '')).strip() or None),
                    status='documented' if doc.get('src') else 'reported'))

# ---- notes: family traditions ----
SUBJ = [('יואב', 'yoav'), ('נחום', 'nochem'), ('רפאל', 'raphael'), ('נפתלי', 'naftali'), ('תמונה', 'naftali'),
        ('רחל', 'rachel'), ('אברהם וייס', 'avraham_weiss'), ('חנה', 'hena_handler'), ('חנה דבורה', 'rachel'),
        ('אפטא', 'alexander'), ('טובה', 'tova'), ('השל', 'alexander'), ('מרדכי שפיגל', 'tova')]
for i, c in enumerate(t['family_claims'], 1):
    ppl = []
    for kk, v in SUBJ:
        if kk in c['claim'] and v in people and v not in ppl: ppl.append(v)
    w('notes', dict(id=f'tradition{i}', kind='memory', people=ppl or ['yoav'], by=c.get('who'), status='reported',
                    text=f"{c['claim']}\n\nמי אמר: {c.get('who') or 'לא ידוע'}. איך הוא יודע: {c.get('how') or 'לא ידוע'}.\nמה לשאול: {c.get('ask') or '-'}"))

# ---- research: questions ----
Q = [
 ('seventh-generation', ['people:yoav'], 'האם יואב הוא הדור השביעי בארץ?', 'in_progress', 'high',
  'לברר איפה נולדו ארבעה אבות קדמונים בדור 6: משה יצחק רוקח, אסתר חנה, ההורים של אלתר שטיינברג וההורים של ברכה. ראו את מסמך ההוכחה.'),
 ('gershon-identity', ['people:gershon_sofer', 'people:mordechai'], t['hypotheses'][0]['claim'] + '?', 'open', 'high', t['hypotheses'][0].get('test')),
 ('nachum-origin', ['people:nochem', 'people:raphael'], 'מאיזו עיירה הגיע נחום מילר, ומתי הגיע לירושלים?', 'open', 'high',
  "רשימות הנפשות של וובלניק מ־1858 ומ־1874 לא מאונדקסות ב־LitvakSIG; לחפש אותן בארכיון ההיסטורי של ליטא (LVIA, דרך EAIS). לשאול את ההורים איך בדיוק אומרים \"ובויניק\" (ו' או ד', יש ל'?)."),
 ('clara-family', ['people:clara', 'people:nochem'], 'מה עוד מסמכי קלרה פרידמן (לבית מילר) מגלים על משפחת נחום?', 'open', 'normal',
  'העתק רישום הפטירה של קלרה ממניטובה (12 דולר קנדי) או מייל לארכיונאית של JHCWC.'),
 ('raphael-birthplace', ['people:raphael'], t['hypotheses'][4]['claim'] + '?', 'open', 'normal', t['hypotheses'][4].get('test')),
 ('mordechai-birthplace', ['people:mordechai'], t['hypotheses'][5]['claim'] + '?', 'open', 'normal', t['hypotheses'][5].get('test')),
 ('liba-brother', ['people:liba'], t['hypotheses'][2]['claim'] + '?', 'open', 'low', t['hypotheses'][2].get('test')),
 ('steinberg', ['people:dvora', 'people:alter_mm'], t['hypotheses'][3]['claim'] + '?', 'open', 'normal', t['hypotheses'][3].get('test')),
 ('tova-sari', ['people:tova'], t['hypotheses'][1]['claim'] + '?', 'open', 'low', t['hypotheses'][1].get('test')),
 ('spiegel', ['people:dspiegel', 'people:bspiegel'], t['hypotheses'][6]['claim'] + '?', 'open', 'low', t['hypotheses'][6].get('test')),
 ('weiss-hungary', ['people:avraham_weiss', 'people:hena_handler'], 'מה אפשר למצוא על אברהם וייס מקישאוילוק ועל חנה הנדלר?', 'open', 'normal',
  'לשאול את רחל אם היו לאלכסנדר אחיות בשם אתל או טרז (ברשימות USHMM מקישאוילוק: Weisz Etel 1908, Terez 1910, Géza 1916). ארולסן, אחרי שיואב יאשר את הצהרת ההסכמה. ספרי הקהילות היהודיות של זמפלין ב־FamilySearch, גם בשם Fehér.'),
 ('death-years', ['people:alexander', 'people:tova'], 'באיזו שנה נפטרו השל וטובה וייס?', 'waiting', 'normal', 'לשאול את רחל.'),
 ('naftali-birth-year', ['people:naftali'], 'נפתלי הרץ נולד ב־1885 או ב־1895?', 'open', 'low', 'רשומת הנישואין מ־1921 (הגיל), ותעודת הזהות או רשומת הפטירה שלו.'),
 ('dova-name', ['people:nechama'], 'אמו של בנימין יצחק: דובה נחמה או רבקה נחמה?', 'resolved', 'low', None),
 ('chana-dvora', ['people:rachel'], 'מה קרה לחנה דבורה, אחותה של רחל שמתה כתינוקת?', 'open', 'low', 'לשאול את רחל על תעודות הלידה והפטירה.'),
 ('apta', ['people:alexander'], 'האם יש קרבה לרבי אברהם יהושע העשיל מאפטא?', 'open', 'low', 'לשאול ממי שמעו את המסורת.'),
 ('general', ['people:yoav'], 'חיפושים כלליים שלא נקשרו לשאלה מסוימת', 'open', 'low', 'לעבור על החיפושים כאן ולקשר כל אחד לשאלה המתאימה.'),
]
for qid, subj, q, state, pri, nxt in Q:
    subj = [s for s in subj if s.split(':')[1] in people]
    rec = dict(id=qid, by=BY, at=at('2026-12-28'), subjects=subj, question=q[:20000], state=state, priority=pri, next=plain(nxt) if nxt else None)
    if state == 'resolved':
        rec['resolution'] = 'לטובת דובה: כך ברשומת הנישואין של נפתלי מ־1921, וכנראה גם ברשימת הבוחרים של 1928 ("טובה"). הקריאה העיוורת "רבקה" כנראה שגויה.'
        rec.pop('next', None)
    w('research/questions', rec)

QMAP = [(['Clara', 'קלרה', 'Freedman', 'Friedman', 'Manitoba', 'Winnipeg', 'וויניפג', 'Philip', 'פיליפ', 'B\'nay'], 'clara-family'),
        (['ובויניק', 'Vabalninkas', 'וואבאלניק', 'Soundex', 'LitvakSIG', 'נחום', 'Nachum', 'Nochem', 'ליטא'], 'nachum-origin'),
        (['ליבע', 'Liba', 'יוסף אליעזר'], 'liba-brother'),
        (['שטיינברג', 'Steinberg', 'אלתר'], 'steinberg'),
        (['Sári', 'שרי'], 'tova-sari'),
        (['תימן', 'כהן־קדמי', 'חנה דבורה', 'Kedmi'], 'chana-dvora'),
        (['אפטא', 'Apta'], 'apta'),
        (['זכריה', 'Zigmund', 'Spiegel', 'שפיגל'], 'spiegel'),
        (['Fehér', 'וייס', 'Weiss', 'Weisz', 'Handler', 'הנדלר', 'Kisújlak', 'Somotor', 'סומוטור', 'Homonna'], 'weiss-hungary'),
        (['גרשון', 'Gershon', 'סופר', 'כולל', 'Berenblum', 'ברנבלום', 'Bykhaw', 'ביחוב', 'רוקח', 'Rokach'], 'gershon-identity'),
        (['רפאל', 'Rafael', 'Raphael'], 'raphael-birthplace'),
        (['נפתלי', 'Naftali'], 'naftali-birth-year'),
        (['OpenTree', 'דור שביעי'], 'seventh-generation')]
def outcome(s):
    r = (s.get('result') or '')
    if re.search(r'התחברות|login|נחסם|חסם|CAPTCHA|רובוט|429|לא בוצע חיפוש', r): return 'blocked'
    if re.search(r'^(אין|לא |אפס|0 |No |לא נמצא)', r.strip()) or 'לא נמצא' in r[:40] or 'אפס תוצאות' in r:
        return 'negative' if s.get('control_status') == 'yes' else 'miss'
    if re.search(r'חלקי|עוד לא נקראו|לא נקרא', r): return 'partial'
    return 'found'
for i, s in enumerate(t['searched'], 1):
    what = s.get('what') or ''
    blob = what + ' ' + (s.get('result') or '')
    qid = next((q for ks, q in QMAP if any(k in blob for k in ks)), 'general')
    repo, _, query = what.partition(':')
    oc = outcome(s)
    if oc == 'found' and s.get('key') not in S:
        oc = 'partial'; review.append(f's{i:03d}: נמצא משהו אבל בלי מקור מקושר; סומן partial')
    method = 'browse' if re.search(r'דפדוף|תמונות|images|browse|קראתי בתמונה|דף המקורי|פנקס', blob) else 'index'
    w('research/searches', dict(id=f's{i:03d}', by=BY, at=at(first_seen(what)), question=qid,
        repository=repo.strip()[:450] or what[:450], scope=what[:20000], query=(query.strip() or what)[:20000], method=method,
        coverage=(('כיסוי לפי מה שנרשם בחיפוש: ' + what)[:20000] if oc == 'negative' else None),
        outcome=oc, result=plain(s.get('result') or '-')[:20000],
        control=(t.get('control_labels', {}).get(s.get('control_status'), '') + ': ' + plain(s.get('control') or '')).strip(': ')[:20000] or None,
        sources=[s['key']] if s.get('key') in S else None,
        resume=({'partial': 'בעץ הישן לא נרשם מקור לממצא או שהחיפוש לא הושלם. לחזור לאותו מאגר ולקשר את הרשומה שנמצאה.',
                 'blocked': 'נעצר בהתחברות, בחסימה או בבדיקת "אני לא רובוט". לחזור אחרי שיואב מתחבר, ולא לעקוף את החסימה.'}.get(oc))))

# ---- readings from the documents on the family page ----
BASIS_METHOD = {'original': 'visual', 'grave': 'visual', 'testimony': 'visual', 'index': 'index', 'tree': 'other', 'catalog': 'index', 'family': 'testimony'}
reading_for_src = collections.defaultdict(list)
for doc in d['docs']:
    if doc.get('src') not in S: continue
    tr = '\n'.join(f'{a}: {b}' for a, b in doc.get('fields') or [])
    rid_ = f'read-{doc["id"]}'
    w('research/readings', dict(id=rid_, by=BY, at=at(src_day.get(doc['src'], '2026-12-27')), source=doc['src'],
        media=doc['id'] if os.path.exists(os.path.join(ARCH, 'media', doc['id'] + '.json')) else None,
        locator=(S[doc['src']].get('title') or doc['src'])[:20000], transcript=tr or None,
        observation=plain(doc.get('text')) or doc['title'], method=BASIS_METHOD.get(S[doc['src']].get('basis'), 'other')))
    reading_for_src[doc['src']].append(rid_)
w('research/readings', dict(id='read-blind-binyamin', by='קורא עיוור (סוכן נפרד שלא ראה את העץ)', at=at('2026-12-26'),
    source='BG_BINYAMIN', locator=S['BG_BINYAMIN']['title'][:20000], method='visual',
    observation='קרא "בן נפתלי הרץ ורבקה נחמה". הקריאה שלנו: "ודובה נחמה". התמונה לא מכריעה.'))
w('research/readings', dict(id='read-leah-miller', by=BY, at=at('2026-12-27'), source='JOWBR_LEAH_MILLER',
    locator='JOWBR J_ISRAEL_0035769, בית העלמין סגולה, פתח תקווה, חלקה א יד 15', method='visual',
    transcript='פ"נ / לאה אר נחום / מילר / י"ח מנ"א תרע"ז / תנצב"ה', observation='לאה, אשת ר\' נחום מילר, נפטרה ב־6.8.1917. אם זו אשתו של נחום שלנו, לא הוכרע.'))

# readings for sources cited in hypotheses that have no document reading yet
def cite_readings(txt):
    out = []
    for m in CITE.finditer(txt or ''):
        for k in m.group(2).split(','):
            if k not in S: continue
            if not reading_for_src.get(k):
                rid_ = f'read-src-{k.lower().replace("_", "-")}'
                w('research/readings', dict(id=rid_, by=BY, at=at(src_day.get(k, '2026-12-27')), source=k,
                    locator=(S[k].get('title') or k)[:20000], observation=m.group(1)[:20000],
                    method=BASIS_METHOD.get(S[k].get('basis'), 'other')))
                reading_for_src[k].append(rid_)
            out += reading_for_src[k]
    return out
for h in t['hypotheses']: cite_readings(h.get('for')); cite_readings(h.get('against'))
for r in t['ruled_out']: cite_readings(r.get('why'))
# ---- claims: hypotheses and ruled-out identifications ----
H_SUBJ = ['people:gershon_sofer', 'people:tova', 'people:liba', 'people:alter_mm', 'people:raphael', 'people:mordechai', 'people:dspiegel']
H_Q = ['gershon-identity', 'tova-sari', 'liba-brother', 'steinberg', 'raphael-birthplace', 'mordechai-birthplace', 'spiegel']
H_STATE = {'פתוחה': 'hypothesis', 'חלשה': 'hypothesis', 'סבירה': 'supported'}
for i, h in enumerate(t['hypotheses']):
    sup = [r for k in keys(h.get('for')) for r in reading_for_src.get(k, [])]
    opp = [r for k in keys(h.get('against')) for r in reading_for_src.get(k, [])]
    if i == 0: opp = sorted(set(opp + ['read-mc1875_gershon'])) if os.path.exists(os.path.join(ARCH, 'research/readings/read-mc1875_gershon.json')) else opp
    rec = dict(id=f'hyp{i+1}', by=BY, at=at(first_seen(h['claim'])), question=H_Q[i], subject=H_SUBJ[i], predicate='השערה',
               value=h['claim'], state=H_STATE.get(h['status'], 'hypothesis'),
               rationale=f"בעד: {plain(h.get('for'))}\nנגד: {plain(h.get('against'))}"[:20000],
               supporting=sorted(set(sup)), opposing=sorted(set(o for o in opp if o not in sup)), next=plain(h.get('test')) or None)
    if i == 0: rec['supersedes'] = 'ruled1'
    if rec['opposing'] and rec['supporting']:
        if rec['state'] != 'disputed': review.append(f'hyp{i+1}: יש ראיות בעד ונגד; לפי הכללים שלהם סומנה disputed (במחקר: {h["status"]})')
        rec['state'] = 'disputed'
    elif rec['opposing']:
        review.append(f'hyp{i+1}: ראיות נגד בלי קריאה תומכת; הראיות נגד נשארו רק בנימוק')
        rec['opposing'] = []
    if rec['state'] == 'supported' and not rec['supporting']:
        rec['state'] = 'hypothesis'; review.append(f'hyp{i+1}: "סבירה" בלי קריאה תומכת; סומנה hypothesis')
    if rec['state'] == 'hypothesis' and not rec.get('next'):
        rec['next'] = 'לחפש מסמך שמכריע.'
    w('research/claims', rec)
R_SUBJ = ['people:gershon_sofer', 'people:gershon_sofer', 'people:gershon_sofer', 'people:dvora', 'people:tova', 'people:rachel', 'people:avraham_weiss', 'people:hena_handler', 'people:tova']
R_Q = ['gershon-identity'] * 3 + ['steinberg', 'tova-sari', 'chana-dvora', 'weiss-hungary', 'weiss-hungary', 'tova-sari']
for i, r in enumerate(t['ruled_out']):
    st = 'hypothesis' if 'עוד לא נמצא' in (r.get('why') or '') else 'rejected'
    opp = [x for k in keys(r.get('why')) for x in reading_for_src.get(k, [])]
    if st == 'rejected' and not opp:
        w('notes', dict(id=f'ruled{i+1}', kind='research', people=[R_SUBJ[i].split(':')[1]], by=BY, status='reported',
                        text=f"זיהוי שנפסל: {plain(r['who'])}\n{plain(r.get('why'))}"))
        review.append(f'ruled{i+1}: זיהוי שנפסל בלי מקור מצוטט; נשמר כהערת מחקר'); continue
    if st == 'hypothesis': opp = []
    w('research/claims', dict(id=f'ruled{i+1}', by=BY, at=at(first_seen(r['who'])), question=R_Q[i], subject=R_SUBJ[i],
        predicate=('השערה' if i == 0 else 'זיהוי שנבדק'), value=plain(r['who']), state=st, rationale=plain(r.get('why')) or '-',
        supporting=[], opposing=opp, next='לחפש שוב בפנקס היהודי של הומונה כשהאתר לא חוסם.' if st == 'hypothesis' else None))

# ---- tasks ----
TASK_RESULTS = {'litvak-vabalninkas': 'אין התאמה: ב־121 הרשומות של מילר בוובלניק וב־192 רשומות מילר עם נוחום בכל ליטא אין משק בית של נחום עם רפאל חיים, פייבל או חנה חיה. רשימות הנפשות של וובלניק מ־1858 ו־1874 לא מאונדקסות, ולכן השאלה נשארת פתוחה.'}
TASKS = [
 ('ask-parents', 'seventh-generation', 'לשאול את גרשון ורחל את השאלות במסמך השאלות (שם העיירה, נפתלי ונחמה, שנות הפטירה, תעודות הזהות).', 'open', None,
  ['https://claude.ai/artifact/LMsavA46AVJHduTvSLxPqH']),
 ('clara-death-copy', 'clara-family', 'להזמין העתק של רישום הפטירה של קלרה (1936-016178) או של לידת Hymae (1907-007543) ממניטובה. 12 דולר קנדי, 4–6 שבועות.', 'open', 'Manitoba Vital Statistics', ['https://vitalstats.gov.mb.ca/Query.php']),
 ('jhcwc-email', 'clara-family', 'לכתוב לארכיונאית של JHCWC (Ava Garfinkel) ולבקש חיפוש באינדקס העיתונים היהודיים של וויניפג לאפריל 1936. לא נשלח.', 'open', 'Jewish Heritage Centre of Western Canada', None),
 ('berenblum-1905', 'gershon-identity', 'לעבור בפנקס ברנבלום של 1905 על תמונות 90–95 ולמצוא את מרדכי ראובן. עמודת הכולל שלו יכולה להכריע.', 'open', 'FamilySearch', None),
 ('igra-1905', 'liba-brother', 'לקרוא את הפרטים המלאים של יוסף אליעזר רוקח במפקד 1905 ב־IGRA (לחברים).', 'open', 'IGRA', None),
 ('litvak-ponevezh', 'nachum-origin', 'לקרוא את MILLER בדיוק ואת הרשימה המלאה של מחוז פוניבז\' ב־LitvakSIG.', 'open', 'JewishGen / LitvakSIG', None),
 ('litvak-vabalninkas', 'nachum-origin', 'לקרוא ב־LitvakSIG את כל רשומות מילר בוובלניק ואת רשומות מילר עם נוחום בכל ליטא.', 'resolved', 'JewishGen / LitvakSIG', None),
 ('eais-vabalninkas', 'nachum-origin', 'לבדוק ב־EAIS (הארכיון ההיסטורי של ליטא) אם רשימות הנפשות של וובלניק מ־1858 ומרשימות המשפחות של 1874/75 סרוקות, ולחפש בהן נחום מילר עם בנו רפאל חיים. האתר חוסם בבדיקת אדם: יואב צריך לפתוח אותו.', 'waiting', 'LVIA / EAIS', ['https://eais.archyvai.lt/']),
 ('isa-welfare-file', 'seventh-generation', 'להזמין או לצפות בתיק ארכיון המדינה גל-20862/3 (משרד הסעד, גרשון רוקח, 1948–1961). חשוף חלקית; אולי פרטי האלמנה והילדים.', 'open', 'ארכיון המדינה', None),
 ('isa-miller-1948', 'seventh-generation', 'להמשיך בארכיון המדינה: רשימות הדיירים של 1948 לנפתלי הרץ ודובה נחמה מילר, ולזוסמן והיימן בתיקי המנדט.', 'open', 'ארכיון המדינה', None),
 ('cza-j4', 'seventh-generation', 'מפקד יהודי ירושלים 1939 (הארכיון הציוני J4): בחדר העיון או דרך שירות המחקר המשפחתי (200 ₪), לכל משקי הבית של המשפחה.', 'open', 'הארכיון הציוני המרכזי', None),
 ('arolsen-consent', 'weiss-hungary', 'ארולסן: יואב מאשר את הצהרת ההסכמה בעצמו, ואז חיפוש שפיגל בנאג\'דוברון, סומוטור ונאג\'לוצ\'קה, ווייס בקישאוילוק.', 'waiting', 'Arolsen Archives', None),
 ('hungaricana-snippets', 'spiegel', 'לפתוח ב־Hungaricana את הקטעים שלא נקראו: שפיגל בנאג\'לוצ\'קה בספר הכתובות של 1892, Spiegel Izrael (עמ\' 1644), ו־Händler Mór ליד Nagymihály (עמ\' 825).', 'open', 'Hungaricana', None),
 ('leah-segula', 'nachum-origin', 'לברר בחברה קדישא של פתח תקווה את רישום הקבורה של לאה מילר (1917): גיל, מקום מגורים, קרובים.', 'open', 'Segula cemetery, Petach Tikva', None),
]
for tid, q, act, st, repo, links in TASKS:
    rec = dict(id=tid, by=BY, at=at('2026-12-28'), question=q, action=act, state=st, repository=repo, links=links)
    if st == 'resolved':
        rec['result'] = TASK_RESULTS.get(tid, act)
    w('research/tasks', rec)

# ---- identifiers ----
IDS = [('FS_TREE_CLARA', 'clara', 'FamilySearch Family Tree', 'GVVF-JQF'), ('FS_TREE_NAFTALI', 'naftali', 'FamilySearch Family Tree', 'GN4G-V52'),
       ('FAG_CLARA', 'clara', 'Find a Grave', '290548938')]
for k, p, sysn, val in IDS:
    if k in S and p in people:
        w('research/identifiers', dict(id=f'id-{k.lower()}', subject=f'people:{p}', system=sysn, value=val, url=S[k].get('url')))
for k, s in S.items():
    m = re.search(r'geni\.com/people/[^/]+/(\d+)', s.get('url') or '')
    if m:
        guess = k.split('_', 1)[1].lower() if '_' in k else None
        if guess in people:
            w('research/identifiers', dict(id=f'id-{k.lower()}', subject=f'people:{guess}', system='Geni', value=m.group(1), url=s['url'].split('?')[0]))

# ---- raw reports preserved ----
rep = os.path.join(ARCH, 'research', 'reports'); os.makedirs(rep, exist_ok=True)
for f in [os.path.join(ROOT, 'research', x) for x in ('tree.json', 'research-log.md', 'film-maps.json')] + sorted(glob.glob(os.path.join(ROOT, 'research/findings/*.md'))):
    if os.path.exists(f):
        name = {'reading.md': 'blind-reading.md'}.get(os.path.basename(f), os.path.basename(f))
        if 'r31/' in f: name = f.split('r31/')[1].replace('/', '-')
        if 'r32/' in f: name = 'r32-' + f.split('r32/')[1].replace('/', '-')
        shutil.copy2(f, os.path.join(rep, name))

json.dump(dict(counts=counts, review=review, left_out=left_out), open(os.path.join(ROOT, 'research/migration-stats.json'), 'w'), ensure_ascii=False, indent=1)
print(dict(counts)); print('review', len(review), review[:5]); print('left_out', left_out)
