import json, base64, os, subprocess
# Reads the hand-set fields written by ../fixes.py; no keyword rules here.
d = json.load(open('../providers-fixed.json'))
def logo(key):
    f = f'../logos/{key}.img'
    if not key or not os.path.exists(f): return ''
    m = subprocess.run(['file', '-b', '--mime-type', f], capture_output=True, text=True).stdout.strip()
    if m not in ('image/png', 'image/jpeg', 'image/gif', 'image/webp'): return ''
    return f'data:{m};base64,' + base64.b64encode(open(f, 'rb').read()).decode()
out = []
for p in d:
    af = str(p.get('ai_feature') or '')
    out.append({
      'n': p['name'], 'c': p['columns'], 'w': p.get('what', ''), 'e': p.get('ecosystem', ''),
      'l': p.get('licence', ''), 'k': p.get('lc', 'paid'), 'lu': bool(p.get('lu')), 'm': p.get('maintainer', ''), 's': p.get('status', ''),
      'dcb': str(p.get('dcb', '')), 'd': bool(p.get('dcb_flag')), 'af': af, 'a': bool(af),
      'rp': p.get('repo_model', ''), 'r': bool(p.get('repo_model')),
      'em': str(p.get('event_modeling_native', '')), 'i': p.get('integrations', ''),
      'o': bool(p.get('out')), 'wd': bool(p.get('wild')), 'tn': bool(p.get('tent')), 'fm': p.get('family', '') or '',
      'lg': logo(str(p.get('logo', ''))), 'u': p.get('url', ''), 'src': p.get('sources', []), 'dx': p.get('docs', {}), 'q': p.get('confidence', 'high'),
    })
data = json.dumps(out, ensure_ascii=False).replace('</', '<\\/')
fam = json.load(open('../families.json'))
names = {p['name'] for p in d}
for f in fam:
    for o in f['offerings']:
        if o.get('planted') and o['planted'] not in names: print('WARN planted name not found:', o['planted'])
famdata = json.dumps(fam, ensure_ascii=False).replace('</', '<\\/')
html = open('wheel.html').read().replace('/*DATA*/[]', data).replace('/*FAM*/[]', famdata).replace('/*PACK*/[]', json.dumps(json.load(open('../packets.json')), ensure_ascii=False).replace('</', '<\\/'))
open('index.html', 'w').write(html)
print(len(out), 'entries;', sum(1 for o in out if len(o['c']) == 2 and not (o['o'] or o['wd'] or o['tn'])), 'trees;',
      sum(o['o'] for o in out), 'over the wall;', sum(o['wd'] for o in out), 'not planted;', sum(1 for o in out if not o['lg']), 'without logo')
