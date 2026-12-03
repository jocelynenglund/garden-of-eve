"""Builds page/index.html from the garden's data.

Reads one file per plant (plants/*.json), one per seed packet (packets/*.json)
and the company groves (families.json), checks them with tools/validate.py,
and injects them into page/wheel.html. Run from anywhere:

    python3 -I page/build.py
"""
import base64, json, mimetypes, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import validate  # noqa: E402

plants, packets, families, notes, problems = validate.load_and_check(ROOT)
if problems:
    print('The garden has problems to fix first:\n')
    for p in problems: print('  -', p)
    sys.exit(1)


def logo(path):
    if not path: return ''
    mime = mimetypes.guess_type(path)[0]
    return f'data:{mime};base64,' + base64.b64encode(open(os.path.join(ROOT, path), 'rb').read()).decode()


# the page's short keys (page/wheel.html reads these)
D = []
for file, p in plants:
    at = p['placement']
    D.append({
        'n': p['name'], 'c': p['beds'], 'w': p['what'], 'e': p['ecosystem'],
        'l': p['licence']['text'], 'k': p['licence']['class'], 'lu': p['licence']['unconfirmed'],
        'm': p['maintainer'], 's': p['status'],
        'dcb': p['dcb']['text'], 'd': p['dcb']['mark'], 'af': p['ai'], 'a': bool(p['ai']),
        'rp': p['event_model_in_repo'], 'r': bool(p['event_model_in_repo']),
        'em': str(p['event_modeling_native']), 'i': p['integrations'],
        'o': at == 'over-the-wall', 'wd': at == 'not-planted', 'tn': at in ('tent', 'hammock'), 'sb': at == 'hammock', 'fm': p['family'],
        'lg': logo(p['logo']), 'u': p['url'], 'src': p['sources'], 'dx': p['docs'],
        'pp': p['people'], 'ct': p['contact'], 'nw': p['news'],
        'ln': p['languages'], 'ist': p['is_store'],
        'rs': p['researched'], 'mc': p['maintainer_checked'],
        'db': list(dict.fromkeys(x for s in p['storage'] for x in ([s] if isinstance(s, str) else s.get('db', [])))),
        'dd': [s for s in p['storage'] if isinstance(s, str)],
        'vx': [{'v': s['via'], 'db': s.get('db', []), 'nt': s.get('note', '')} for s in p['storage'] if isinstance(s, dict)],
        'file': file,
    })
PK = [{
    'n': q['name'], 'wn': q['short_name'], 'f': q['format'], 'w': q['what'], 'm': q['maintainer'], 'st': q['status'],
    'lc': q['licence']['class'], 'lic': q['licence']['text'], 'lu': q['licence']['unconfirmed'],
    'code': q['turns_into_code'], 'ai': q['ai'], 'g': q['grows_in'], 'tent': q['by_the_tent'], 'wheel': q['in_the_garden'],
    'docs': q['docs'], 'dcb': q['dcb']['mark'], 'dcbt': q['dcb']['text'], 'pp': q['people'], 'ct': q['contact'], 'nw': q['news'], 'file': file,
} for file, q in packets]

import html as _h, re as _re
def inline(t):
    x = _h.escape(' '.join(t.split()), quote=False)
    x = _re.sub(r'`([^`]+)`', r'<code>\1</code>', x)
    x = _re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', x)
    x = _re.sub(r'(?<![\w*])\*([^*\s][^*]*?)\*(?![\w*])', r'<i>\1</i>', x)
    x = _re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', lambda m: f'<a href="{_h.escape(m.group(2))}" target="_blank" rel="noopener">{m.group(1)} ↗</a>', x)
    return x
def md(text):
    out, code = [], []
    def keep(m):
        code.append(f'<pre class="nbcode" tabindex="0"><code>{_h.escape(m.group(2).strip(chr(10)), quote=False)}</code></pre>')
        return f'\n\n\x00{len(code) - 1}\x00\n\n'
    text = _re.sub(r'^```([\w#+-]*)\n(.*?)^```\s*$', keep, text, flags=_re.S | _re.M)
    for para in _re.split(r'\n\s*\n', text.strip()):
        if _re.fullmatch(r'\x00\d+\x00', para.strip()):
            out.append(code[int(para.strip()[1:-1])]); continue
        if all(l.startswith('- ') for l in para.strip().split('\n')):
            out.append('<ul>' + ''.join(f'<li>{inline(l[2:])}</li>' for l in para.strip().split('\n')) + '</ul>'); continue
        if para.startswith('## '):
            out.append(f'<h3>{_h.escape(para[3:].strip(), quote=False)}</h3>'); continue
        out.append(f'<p>{inline(para)}</p>')
    return ''.join(out)
NOTES = [{'t': n['title'], 'h': md(n['body']), 'file': f} for f, n in notes if 'chapter' not in n]
CHAP = {n['chapter']: (n['title'], md(n['body']), f) for f, n in notes if 'chapter' in n}

CH_ORDER = [('event-modeling', 'modeling', 'Event modeling', '#cfe6c4'), ('vertical-slices', 'slices', 'Vertical slices', '#c9daf0'), ('event-sourcing', 'sourcing', 'Event sourcing', '#efd3bd')]
assert set(CHAP) == {c[0] for c in CH_ORDER}, f'notebook/chapters should hold exactly {[c[0] for c in CH_ORDER]}, found {sorted(CHAP)}'
TABS = ''.join(f'<button type="button" role="tab" data-ch="{k}" aria-selected="{str(n == 0).lower()}"{"" if n == 0 else " tabindex=\"-1\""} style="--tc:{col}">{t}</button>' for n, (_, k, t, col) in enumerate(CH_ORDER))
PAGES = '\n'.join(f'  <div class="bpage" data-ch="{k}"{"" if n == 0 else " hidden"}><h2>{_h.escape(CHAP[f][0])}</h2><div class="chap">{CHAP[f][1]}</div><a class="ed" href="https://github.com/jocelynenglund/garden-of-eve/edit/main/{CHAP[f][2]}" target="_blank" rel="noopener">✎ Edit this page on GitHub ↗</a></div>' for n, (f, k, t, col) in enumerate(CH_ORDER))
js = lambda v: json.dumps(v, ensure_ascii=False).replace('</', '<\\/')
html = open(os.path.join(ROOT, 'page', 'wheel.html')).read()
html = html.replace('/*DATA*/[]', js(D)).replace('/*FAM*/[]', js(families)).replace('/*PACK*/[]', js(PK)).replace('/*NOTES*/[]', js(NOTES)).replace('<!--CHAPTER-TABS-->', TABS).replace('<!--CHAPTER-PAGES-->', PAGES)
open(os.path.join(ROOT, 'page', 'index.html'), 'w').write(html)

planted = [p for p in D if not (p['o'] or p['wd'] or p['tn'])]
print(f"{len(D)} plants: {sum(len(p['c']) == 2 for p in planted)} trees, {sum(len(p['c']) == 3 for p in planted)} in the centre, "
      f"{sum(p['o'] for p in D)} over the wall, {sum(p['wd'] for p in D)} not planted; {len(PK)} seed packets; "
      f"{sum(1 for p in D if not p['lg'])} without a logo")
