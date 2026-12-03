"""Checks the garden's data and explains what to fix, in plain words.

    python3 -I tools/validate.py

page/build.py runs the same checks before it builds, and so does the check on
every pull request. Files whose name starts with "_" (like plants/_template.json)
are skipped.
"""
import json, os, re, sys

BEDS = ('modeling', 'slices', 'sourcing')
PLACEMENTS = ('garden', 'over-the-wall', 'not-planted', 'tent', 'hammock')
LICENCE_CLASSES = ('open', 'free', 'source', 'mixed', 'paid', 'none')
DOC_PARTS = BEDS + ('dcb',)
LOGO_TYPES = ('.png', '.jpg', '.jpeg', '.gif', '.webp')

PLANT = {  # key: (type, required)
    'name': (str, True), 'beds': (list, True), 'placement': (str, True), 'what': (str, True), 'url': (str, True),
    'maintainer': (str, True), 'family': (str, False), 'ecosystem': (str, False), 'status': (str, True),
    'licence': (dict, True), 'dcb': (dict, False), 'ai': (str, False), 'event_model_in_repo': (str, False),
    'event_modeling_native': ((str, bool), False), 'integrations': ((str, list), False),
    'logo': (str, False), 'docs': (dict, False), 'sources': (list, True),
    'people': (list, False), 'contact': (list, False), 'news': (list, False),
    'languages': (list, False), 'storage': (list, False), 'is_store': (bool, False),
    'researched': (str, False), 'maintainer_checked': (dict, False),
}
PLANT_DEFAULTS = {'family': '', 'ecosystem': '', 'dcb': {'mark': False, 'text': 'n/a'}, 'ai': '', 'event_model_in_repo': '',
                  'event_modeling_native': '', 'integrations': '', 'logo': '', 'docs': {},
                  'people': [], 'contact': [], 'news': [], 'languages': [], 'storage': [], 'is_store': False,
                  'researched': '', 'maintainer_checked': None}
PACKET = {
    'name': (str, True), 'short_name': (str, False), 'format': (str, True), 'what': (str, True), 'maintainer': (str, True),
    'status': (str, True), 'licence': (dict, True), 'turns_into_code': (bool, True), 'ai': (str, False),
    'grows_in': (list, False), 'by_the_tent': (bool, False), 'in_the_garden': (bool, False), 'docs': (list, True),
    'people': (list, False), 'contact': (list, False), 'news': (list, False), 'dcb': (dict, False),
}
PACKET_DEFAULTS = {'short_name': '', 'ai': '', 'dcb': {'mark': False, 'text': ''}, 'grows_in': [], 'by_the_tent': False, 'in_the_garden': False,
                   'people': [], 'contact': [], 'news': []}


LANGUAGES = ('C#', 'F#', 'Java', 'Kotlin', 'Scala', 'TypeScript', 'JavaScript', 'Python', 'PHP', 'Ruby', 'Go', 'Rust',
             'Elixir', 'Swift', 'Dart')
STORAGE = ('PostgreSQL', 'SQL Server', 'MySQL', 'MariaDB', 'SQLite', 'Oracle', 'MongoDB', 'Cosmos DB', 'DynamoDB', 'Cassandra',
           'Redis', 'Kafka', 'KurrentDB', 'EventSourcingDB', 'Axon Server', 'UmaDB', 'S3', 'File system', 'In the browser')


def is_link(u): return isinstance(u, str) and re.match(r'^https?://\S+$', u) is not None


def check_fields(where, obj, spec, defaults, out):
    if not isinstance(obj, dict):
        out.append(f'{where}: should hold one JSON object {{...}}'); return None
    for k in obj:
        if k not in spec: out.append(f'{where}: unknown field "{k}" (known fields: {", ".join(spec)})')
    for k, (typ, required) in spec.items():
        if k not in obj:
            if required: out.append(f'{where}: "{k}" is missing')
            continue
        if not isinstance(obj[k], typ):
            names = ' or '.join(t.__name__ for t in (typ if isinstance(typ, tuple) else (typ,)))
            out.append(f'{where}: "{k}" should be {names.replace("str", "text").replace("list", "a list").replace("dict", "an object").replace("bool", "true/false")}')
    return {**defaults, **obj}


def check_licence(where, lic, out):
    if not isinstance(lic, dict): return
    if lic.get('class') not in LICENCE_CLASSES:
        out.append(f'{where}: licence "class" should be one of {", ".join(LICENCE_CLASSES)} (got {lic.get("class")!r})')
    if not isinstance(lic.get('text'), str) or not lic.get('text'):
        out.append(f'{where}: licence "text" should say what the licence is, in words')
    lic.setdefault('unconfirmed', False)
    if not isinstance(lic['unconfirmed'], bool): out.append(f'{where}: licence "unconfirmed" should be true or false')


def load(root, folder, spec, defaults, out):
    items = []
    d = os.path.join(root, folder)
    for f in sorted(os.listdir(d)):
        if f.startswith('_') or not f.endswith('.json'): continue
        where = f'{folder}/{f}'
        if not re.match(r'^[a-z0-9]+(-[a-z0-9]+)*\.json$', f):
            out.append(f'{where}: name the file in lowercase words joined by hyphens, like "my-tool.json"')
        try:
            obj = json.load(open(os.path.join(d, f)))
        except json.JSONDecodeError as e:
            out.append(f'{where}: not valid JSON ({e.msg} at line {e.lineno}, column {e.colno})'); continue
        obj = check_fields(where, obj, spec, defaults, out)
        if obj is not None: items.append((where, obj))
    return items


def load_and_check(root):
    out = []
    plants = load(root, 'plants', PLANT, PLANT_DEFAULTS, out)
    packets = load(root, 'packets', PACKET, PACKET_DEFAULTS, out)
    for where, x in plants + packets:
        for l in x.get('people') or []:
            if not isinstance(l, dict) or not l.get('name') or not is_link(l.get('url')):
                out.append(f'{where}: each person needs a "name" and a "url" (a public profile), and may have a "role"')
        for key in ('contact', 'news'):
            for l in x.get(key) or []:
                if not isinstance(l, dict) or not l.get('label') or not (is_link(l.get('url')) or str(l.get('url', '')).startswith('mailto:')):
                    out.append(f'{where}: each "{key}" link needs a "label" and a "url" (https://… or, for contact, mailto:…)')
    try:
        families = json.load(open(os.path.join(root, 'families.json')))
    except json.JSONDecodeError as e:
        out.append(f'families.json: not valid JSON ({e.msg} at line {e.lineno})'); families = []
    names = {}
    for where, p in plants:
        if p.get('name') in names: out.append(f'{where}: "{p["name"]}" is already planted in {names[p["name"]]}')
        names[p.get('name')] = where
        beds = p.get('beds') or []
        if not beds or any(b not in BEDS for b in beds) or len(set(beds)) != len(beds):
            out.append(f'{where}: "beds" should list one to three of {", ".join(BEDS)} (got {beds})')
        if p.get('placement') not in PLACEMENTS:
            out.append(f'{where}: "placement" should be one of {", ".join(PLACEMENTS)} (got {p.get("placement")!r})')
        check_licence(where, p.get('licence'), out)
        for key, words in (('languages', LANGUAGES), ('storage', STORAGE)):
            for w in p.get(key) or []:
                if key == 'storage' and isinstance(w, dict):
                    if not isinstance(w.get('via'), str) or not w['via'] or not isinstance(w.get('db', []), list) or any(x not in STORAGE for x in w.get('db', [])):
                        out.append(f'{where}: a storage adapter is {{"via": "the adapter", "db": [databases from the garden\'s words], "note": "optional"}}')
                    continue
                if w not in words:
                    out.append(f'{where}: {key} "{w}" isn\'t one of the garden\'s words ({", ".join(words)}); use one of those, or add the word to tools/validate.py in the same pull request')
        date = re.compile(r'^\d{4}-\d{2}-\d{2}$')
        if p.get('researched') and not date.match(p['researched']):
            out.append(f'{where}: "researched" is a date like 2026-12-02')
        mc = p.get('maintainer_checked')
        if mc is not None and (not isinstance(mc, dict) or not mc.get('who') or not date.match(str(mc.get('date', '')))):
            out.append(f'{where}: "maintainer_checked" is {{"who": "your name or GitHub handle", "date": "2026-12-31"}}, set by the tool\'s maintainer')
        dcb = p.get('dcb')
        if not isinstance(dcb, dict) or not isinstance(dcb.get('mark'), bool) or not isinstance(dcb.get('text', ''), str):
            out.append(f'{where}: "dcb" should be {{"mark": true/false, "text": "what it supports"}}')
        if not is_link(p.get('url')): out.append(f'{where}: "url" should be the tool\'s own web address (https://...)')
        src = p.get('sources') or []
        if not src: out.append(f'{where}: "sources" needs at least one link, from the provider\'s own site, docs or repo')
        for u in src:
            if not is_link(u): out.append(f'{where}: source {u!r} is not a web address')
        lg = p.get('logo')
        if lg:
            if not lg.startswith('logos/') or not lg.lower().endswith(LOGO_TYPES):
                out.append(f'{where}: "logo" should be a file in logos/ ending in {", ".join(LOGO_TYPES)} (got {lg!r})')
            elif not os.path.exists(os.path.join(root, lg)):
                out.append(f'{where}: the logo file {lg} isn\'t there')
        for part, links in (p.get('docs') or {}).items():
            if part not in DOC_PARTS:
                out.append(f'{where}: docs part "{part}" should be one of {", ".join(DOC_PARTS)}')
            for l in links if isinstance(links, list) else []:
                if not isinstance(l, dict) or not l.get('label') or not str(l.get('url', '')).startswith('https://'):
                    out.append(f'{where}: each docs link needs a "label" and an https "url"')
    fam_names = {f.get('name') for f in families}
    # a plant's "family" is shown as "by ..."; it only grows a grove when families.json lists that company
    for f in families:
        for o in f.get('offerings', []):
            if o.get('planted') and o['planted'] not in names:
                out.append(f'families.json: {f.get("name")} offering "{o.get("n")}" says it is planted as "{o["planted"]}", but no plant has that name')
            if any(x not in BEDS for x in o.get('parts', [])):
                out.append(f'families.json: {f.get("name")} offering "{o.get("n")}" has parts outside {", ".join(BEDS)}')
    pk_names = set()
    for where, q in packets:
        if q.get('name') in pk_names: out.append(f'{where}: there is already a packet named "{q["name"]}"')
        pk_names.add(q.get('name'))
        check_licence(where, q.get('licence'), out)
        qd = q.get('dcb')
        if not isinstance(qd, dict) or not isinstance(qd.get('mark'), bool) or not isinstance(qd.get('text', ''), str):
            out.append(f'{where}: "dcb" should be {{"mark": true/false, "text": "how the notation writes DCB"}}; mark it only when the notation itself can express it')
        for g in q.get('grows_in', []):
            if g not in names: out.append(f'{where}: grows_in "{g}" should be the exact name of a plant')
        for l in q.get('docs', []):
            if not isinstance(l, dict) or not l.get('label') or not is_link(l.get('url')):
                out.append(f'{where}: each docs link needs a "label" and a "url"')
    for pl in ('tent', 'hammock'):
        if sum(1 for _, p in plants if p.get('placement') == pl) > 1: out.append(f'plants: only one plant can have placement "{pl}"')
    if sum(1 for _, q in packets if q.get('by_the_tent')) > 1: out.append('packets: only one packet can sit by the tent')
    packets.sort(key=lambda x: (not x[1].get('by_the_tent'), x[0]))
    notes = load_notes(root, out)
    return plants, packets, families, notes, out


def load_notes(root, out):
    """The gardener's notebook: notebook/NN-name.md, a '# Title' line, then paragraphs (**bold** and [links](https://...))."""
    notes, d = [], os.path.join(root, 'notebook')
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.startswith('_') or not f.endswith('.md'): continue
        where = f'notebook/{f}'
        if not re.match(r'^\d{2}-[a-z0-9]+(-[a-z0-9]+)*\.md$', f):
            out.append(f'{where}: name it with two digits for its place and lowercase words, like "11-my-note.md"')
        text = open(os.path.join(d, f), encoding='utf-8').read().strip()
        lines = text.split('\n')
        if not lines or not lines[0].startswith('# '):
            out.append(f'{where}: start with a title line, like "# What I noticed"'); continue
        body = '\n'.join(lines[1:]).strip()
        if not body: out.append(f'{where}: the note has a title but no text')
        prose = re.sub(r'`[^`\n]*`', '', re.sub(r'^```.*?^```\s*$', '', body, flags=re.S | re.M))  # code may hold < (it is shown as text)
        if '<' in prose: out.append(f'{where}: write plain Markdown, no HTML tags (code goes in ``` blocks)')
        if body.count('```') % 2: out.append(f'{where}: a ``` code block is not closed')
        for u in re.findall(r'\]\(([^)]*)\)', body):
            if not is_link(u): out.append(f'{where}: link {u!r} should be a web address (https://...)')
        notes.append((where, {'title': lines[0][2:].strip(), 'body': body}))
    cd = os.path.join(d, 'chapters')  # notebook/chapters/<name>.md: a notebook tab of its own
    for f in sorted(os.listdir(cd)) if os.path.isdir(cd) else []:
        if f.startswith('_') or not f.endswith('.md'): continue
        where = f'notebook/chapters/{f}'
        lines = open(os.path.join(cd, f), encoding='utf-8').read().strip().split('\n')
        if not lines or not lines[0].startswith('# '):
            out.append(f'{where}: start with a title line, like "# What a vertical slice is"'); continue
        body = '\n'.join(lines[1:]).strip()
        prose = re.sub(r'`[^`\n]*`', '', re.sub(r'^```.*?^```\s*$', '', body, flags=re.S | re.M))
        if '<' in prose: out.append(f'{where}: write plain Markdown, no HTML tags (code goes in ``` blocks)')
        if body.count('```') % 2: out.append(f'{where}: a ``` code block is not closed')
        notes.append((where, {'title': lines[0][2:].strip(), 'body': body, 'chapter': f[:-3]}))
    return notes


if __name__ == '__main__':
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    plants, packets, families, notes, problems = load_and_check(root)
    if problems:
        print(f'{len(problems)} thing(s) to fix:\n'); [print('  -', p) for p in problems]; sys.exit(1)
    print(f'All good: {len(plants)} plants, {len(packets)} seed packets, {len(families)} families, {len(notes)} notebook pages.')
