"""בדיקת כרונולוגיה ועקביות ל־tree.json.
הרצה: python3 tools/audit.py tree.json
בודק: גיל הורה בלידת ילד (13 עד 55 לאם, 13 עד 85 לאב), ילד שנולד אחרי מות אמו (או יותר משנה אחרי מות אביו),
אורך חיים מעל 110, אחים שנולדו כשהאם הייתה צעירה מ־13 או מבוגרת מ־55, ציטוטים למקורות שלא קיימים,
ומקורות שלא סומן להם basis.
בדיקות שנוספו בסבב 31:
- אחים מאותה אם שנולדו באותה שנה (פחות מ־9 חודשים ביניהם, או תאומים): כדאי לבדוק.
- ילד שנקרא בשם הפרטי של אב קדמון ישיר שעוד היה בחיים כשנולד. אצל אשכנזים נותנים שם על שם מי שנפטר,
  אז זה סימן לזיהוי שגוי או לשנה שגויה. כשתאריך הפטירה של האב הקדמון לא ידוע, זו רק הערה.
- קשר שמסומן conflict (סתירה פתוחה בזהות) לא יכול להיות 'מוכח'."""
import json, re, sys

MIN_PARENT, MAX_MOTHER, MAX_FATHER, MAX_LIFE = 13, 55, 85, 110

def years(s):
    """מחזיר (שנת לידה, שנת פטירה) מתוך מחרוזת כמו '1895–1968', 'c.1830–', '–1996'."""
    if not s:
        return None, None
    parts = re.split(r'\s*[–-]\s*', s, maxsplit=1)
    def y(x):
        m = re.search(r'(\d{4})', x or '')
        return int(m.group(1)) if m else None
    return y(parts[0]), (y(parts[1]) if len(parts) > 1 else None)

def main(path):
    t = json.load(open(path, encoding='utf-8'))
    P, S = t['people'], t['sources']
    out = []
    for k, p in P.items():
        b, d = years(p.get('years'))
        if b and d and d - b > MAX_LIFE:
            out.append(f'LIFESPAN {k}: {b}–{d}')
        if b and d and d < b:
            out.append(f'DEATH_BEFORE_BIRTH {k}: {b}–{d}')
        for rel, mx in (('father', MAX_FATHER), ('mother', MAX_MOTHER)):
            q = P.get(p.get(rel) or '')
            if not q:
                continue
            pb, pd = years(q.get('years'))
            if b and pb:
                age = b - pb
                if age < MIN_PARENT:
                    out.append(f'PARENT_TOO_YOUNG {p[rel]} → {k}: בן/בת {age}')
                if age > mx:
                    out.append(f'PARENT_TOO_OLD {p[rel]} → {k}: בן/בת {age}')
            if b and pd and b > pd + (1 if rel == 'father' else 0):
                out.append(f'BORN_AFTER_PARENT_DEATH {p[rel]} (נפטר {pd}) → {k} (נולד {b})')
        mb, _ = years((P.get(p.get('mother') or '') or {}).get('years'))
        for s in p.get('siblings') or []:
            sb, _ = years(s.get('years'))
            if sb and mb and not (MIN_PARENT <= sb - mb <= MAX_MOTHER):
                out.append(f'SIBLING_MOTHER_AGE {k}/{s["name"]}: נולד/ה {sb}, האם נולדה {mb}')
    out += siblings_same_year(P) + named_after_living(P) + conflict_grades(t)
    text = json.dumps(t, ensure_ascii=False)
    for key in sorted(set(re.findall(r'\]\(([A-Z0-9_]+)\)', text)) | set(re.findall(r'<<([A-Z0-9_,]+)>>', text))):
        for k in key.split(','):
            if k not in S:
                out.append(f'MISSING_SOURCE {k}')
    for k, s in S.items():
        if not s.get('basis'):
            out.append(f'NO_BASIS {k}')
    nob = [k for k, p in P.items() if not years(p.get('years'))[0] and not p.get('living')]
    notes = [o for o in out if o.startswith('NOTE_')]
    out = [o for o in out if not o.startswith('NOTE_')]
    print(f'{len(P)} אנשים, {len(S)} מקורות')
    print('\n'.join(out) if out else 'אין סתירות')
    if notes:
        print('הערות (לא שגיאות):\n' + '\n'.join(notes))
    print(f'בלי שנת לידה ({len(nob)}): ' + ', '.join(nob))
    return 1 if out else 0

def given(name):
    """השם הפרטי הראשון. 'בת שבע' נחשב שם אחד."""
    w = re.sub(r'\([^)]*\)', ' ', name or '').split()
    if not w:
        return None
    return ' '.join(w[:2]) if w[0] in ('בת', 'בן') and len(w) > 1 else w[0]

def siblings_same_year(P):
    out, by_mother = [], {}
    for k, p in P.items():
        m = p.get('mother')
        b, _ = years(p.get('years'))
        if m and b:
            by_mother.setdefault(m, []).append((p['name'], b))
        for s in p.get('siblings') or []:
            sb, _ = years(s.get('years'))
            if m and sb:
                by_mother.setdefault(m, []).append((s['name'], sb))
    for m, kids in by_mother.items():
        seen = {}
        for name, b in kids:
            if name in seen:
                continue
            seen[name] = b
        names = list(seen.items())
        for i in range(len(names)):
            for j in range(i + 1, len(names)):
                if names[i][1] == names[j][1]:
                    out.append(f'SIBLINGS_SAME_YEAR {names[i][0]} / {names[j][0]} ({names[i][1]}): תאומים או פחות מ־9 חודשים? לבדוק')
    return out

def named_after_living(P):
    out = []
    def ancestors(k, depth=0, path=()):
        p = P.get(k) or {}
        for rel in ('father', 'mother'):
            a = p.get(rel)
            if a and a in P and depth < 3:
                yield a, path + (rel,)
                yield from ancestors(a, depth + 1, path + (rel,))
    def check(name, b, start_key, who):
        g = given(name)
        if not g or not b:
            return
        for a, path in ancestors(start_key):
            if given(P[a]['name']) != g:
                continue
            ab, ad = years(P[a].get('years'))
            living = P[a].get('living')
            if living or (ad and ad > b):
                out.append(f'NAMED_AFTER_LIVING {who} (נולד/ה {b}) נקרא/ה כמו {a} ({P[a].get("years")}), שהיה/תה בחיים')
            elif not ad and ab and b - ab < 90:
                out.append(f'NOTE_NAMED_AS_ANCESTOR {who} ({b}) נקרא/ה כמו {a}; שנת הפטירה של {a} לא ידועה')
    for k, p in P.items():
        b, _ = years(p.get('years'))
        check(p.get('name'), b, k, k)
        for s in p.get('siblings') or []:
            sb, _ = years(s.get('years'))
            check(s.get('name'), sb, k, f'{s.get("name")} (אח/ות של {k})')
    return out

def conflict_grades(t):
    return [f'CONFLICT_BUT_PROVEN {l["child"]} → {l["parent"]}: {l["conflict"]}'
            for l in t.get('links', []) if l.get('conflict') and l.get('grade') == 'proven']

if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else 'tree.json'))
