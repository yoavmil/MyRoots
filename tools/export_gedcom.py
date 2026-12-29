"""ייצוא tree.json ל־GEDCOM 5.5.1 (UTF-8), שאפשר לייבא ל־MyHeritage, ל־Geni, ל־FamilySearch ולתוכנות עץ.
הרצה: python3 tools/export_gedcom.py tree.json out.ged [--no-living]
--no-living מחליף כל מי שאולי חי ב־"Living", בלי פרטים. אולי חי = מסומן living, או שאין לו שנת פטירה ונולד
ב־1920 ואילך. אחים שאין להם שנים נחשבים חיים אם האח הרשום בעץ נולד ב־1920 ואילך."""
import json, re, sys, datetime

def years(s):
    if not s: return None, None, False
    parts = re.split(r'\s*[–-]\s*', s, maxsplit=1)
    y = lambda x: (int(re.search(r'\d{4}', x).group()) if x and re.search(r'\d{4}', x) else None)
    approx = bool(re.search(r'c\.|~|בערך', parts[0] or ''))
    return y(parts[0]), (y(parts[1]) if len(parts) > 1 else None), approx

def plain(s):
    s = re.sub(r'\[([^\]]*)\]\([A-Z0-9_,]+\)', r'\1', s or '')
    s = re.sub(r'<<[A-Z0-9_,]+>>', '', s).replace('{family}', '(זיכרון משפחתי)')
    return re.sub(r'\s+', ' ', s).strip()

def cites(s):
    keys = re.findall(r'\]\(([A-Z0-9_,]+)\)', s or '') + re.findall(r'<<([A-Z0-9_,]+)>>', s or '')
    return [k for g in keys for k in g.split(',')]

def split_name(n):
    n = re.sub(r'\s*\(.*?\)', '', n).strip()
    w = n.split()
    return (' '.join(w[:-1]), w[-1]) if len(w) > 1 else (n, '')

def main(src, dst, redact):
    t = json.load(open(src, encoding='utf-8')); P, S = t['people'], t['sources']
    L = []; w = L.append
    w('0 HEAD'); w('1 SOUR family-tree-research'); w('1 GEDC'); w('2 VERS 5.5.1'); w('2 FORM LINEAGE-LINKED')
    w('1 CHAR UTF-8'); w('1 DATE ' + datetime.date.today().strftime('%d %b %Y').upper())
    w('1 NOTE ' + (t.get('title') or '') + (' (בלי אנשים חיים)' if redact else ''))
    ids = {k: f'@I{i+1}@' for i, k in enumerate(P)}
    indis, fams, srcs_used = [], {}, set()
    sex = {}
    for k, p in P.items():
        for rel, sx in (('father', 'M'), ('mother', 'F')):
            if p.get(rel): sex[p[rel]] = sx
    sex.setdefault(t.get('root'), 'M')
    def living(p, ref_birth=None):
        b, d, _ = years(p.get('years'))
        if p.get('living'): return True
        if d: return False
        if b: return b >= 1920
        return bool(ref_birth and ref_birth >= 1920)
    extra = []
    for k, p in P.items():
        b, _, _ = years(p.get('years'))
        for j, s in enumerate(p.get('siblings') or []):
            sid = f'@X{len(extra)+1}@'
            extra.append((sid, s, p, b))
    def indi(xref, name, alt, yrs, note_parts, sx, cite_keys, hide):
        w(f'0 {xref} INDI')
        if hide:
            w('1 NAME Living //'); w('1 SEX ' + (sx or 'U')); return
        g, sn = split_name(name); w(f'1 NAME {g} /{sn}/')
        if alt:
            g2, s2 = split_name(alt); w(f'1 NAME {g2} /{s2}/'); w('2 TYPE aka')
        w('1 SEX ' + (sx or 'U'))
        b, d, approx = years(yrs)
        if b: w('1 BIRT'); w(f'2 DATE {"ABT " if approx else ""}{b}')
        if d: w('1 DEAT'); w(f'2 DATE {d}')
        elif yrs and re.search(r'[–-]\s*$', yrs or '') is None and not b: pass
        for n in note_parts:
            n = plain(n)
            if not n: continue
            chunks = [n[i:i+240] for i in range(0, len(n), 240)]
            w('1 NOTE ' + chunks[0])
            for c in chunks[1:]: w('2 CONC ' + c)
        for c in dict.fromkeys(cite_keys):
            if c in S: srcs_used.add(c); w(f'1 SOUR {src_ids[c]}')
    fam_ids = {}
    def fid(fk):
        return fam_ids.setdefault(fk, f'@F{len(fam_ids)+1}@')
    src_ids = {c: f'@S{i+1}@' for i, c in enumerate(S)}
    for k, p in P.items():
        hide = redact and living(p)
        notes = []
        if p.get('when'): notes.append(p['when'])
        if p.get('place'): notes.append('מקומות: ' + p['place'])
        if p.get('status'): notes.append('רמת ביטחון: ' + {'ok': 'מאושר', 'strong': 'חזק', 'lead': 'רמז'}.get(p['status'], p['status']))
        if p.get('text'): notes.append(p['text'])
        indi(ids[k], p.get('name', ''), p.get('alt'), p.get('years'), notes, sex.get(k), cites(p.get('text')), hide)
        fam_key = (p.get('father'), p.get('mother'))
        if any(fam_key):
            fams.setdefault(fam_key, []).append(ids[k])
            w(f'1 FAMC {fid(fam_key)}')
        for fk in fams_of(k, P):
            w(f'1 FAMS {fid(fk)}')
    for sid, s, p, b in extra:
        hide = redact and living({'years': s.get('years')}, b)
        indi(sid, s['name'], None, s.get('years'), [s.get('text', '')], None, cites(s.get('text')), hide)
        fam_key = (p.get('father'), p.get('mother'))
        if any(fam_key):
            fams.setdefault(fam_key, []).append(sid)
            w(f'1 FAMC {fid(fam_key)}')
    for (f, m), kids in fams.items():
        w(f'0 {fid((f, m))} FAM')
        if f: w(f'1 HUSB {ids[f]}')
        if m: w(f'1 WIFE {ids[m]}')
        for c in kids: w(f'1 CHIL {c}')
    for c in sorted(srcs_used):
        s = S[c]; w(f'0 {src_ids[c]} SOUR'); w('1 ABBR ' + c); w('1 TITL ' + s.get('title', '')[:240])
        if s.get('url'): w('1 PUBL ' + s['url'][:240])
        if s.get('basis'): w('1 NOTE ' + (t.get('basis_labels', {}).get(s['basis'], s['basis'])))
    w('0 TRLR')
    open(dst, 'w', encoding='utf-8', newline='\r\n').write('\n'.join(L) + '\n')
    n_hidden = sum(1 for l in L if l == '1 NAME Living //')
    print(f'{dst}: {len(P)+len(extra)} אנשים, {len(fams)} משפחות, {len(srcs_used)} מקורות, {n_hidden} הוסתרו')

def fams_of(k, P):
    out = []
    for p in P.values():
        fk = (p.get('father'), p.get('mother'))
        if k in fk and fk not in out: out.append(fk)
    return out

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    main(a[0] if a else 'tree.json', a[1] if len(a) > 1 else 'miller.ged', '--no-living' in sys.argv)
