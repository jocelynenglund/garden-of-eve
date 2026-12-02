# Hand-set facts on top of providers.json (after the critique, 2026-12-02). Writes providers-fixed.json.
import json, copy
d = json.load(open('providers.json'))
by = {p['name']: (i, p) for i, p in enumerate(d)}
def get(prefix): return next(p for p in d if p['name'].startswith(prefix))
def idx(prefix): return next(i for i, p in enumerate(d) if p['name'].startswith(prefix))
# licence class: open | free | source (source-available) | mixed (open core / dual) | paid | none (no licence yet)
LC = {'EM-Studio':'mixed','prooph board':'mixed','Qlerify':'paid','oNote':'paid','Evident Design':'paid','Modellution':'paid',
 'Event Modeling (eventmodeling':'free','Mermaid':'open','EventCatalog':'source','Context Mapper':'open','Egon':'open','ESDM':'free',
 'Wolverine':'open','MediatR':'mixed','Immediate':'open','FastEndpoints':'open','Brighter':'open','NServiceBus':'paid','Spring Modulith':'open',
 'Laravel Verbs':'open','Emmett':'none','Commanded':'open','Marten':'open','Polecat':'open','KurrentDB':'source','Axon Server':'paid',
 'EventSourcingDB':'paid','Eventuous':'open','Equinox':'open','Sekiban':'open','Rails Event Store':'open','Sequent':'open','Message DB':'open',
 'prooph event-store':'open','Akka':'source','Occurrent':'open','eventsourcing (Python)':'open','Other DCB':'open','Apache Kafka':'open',
 'Ambar':'paid','Evently':'none','Cratis':'mixed','Axon Framework':'mixed'}
LIC_UNCONFIRMED = {'Polecat','Occurrent','Context Mapper','Brighter','Laravel Verbs','Evently'}
# AI: built for AI agents or has AI features in the product itself; reason shown on the card
AI = {'EM-Studio':'agent kit lets your coding agents read and edit the board; build kits implement slices (no built-in AI)',
 'prooph board':'MCP API for coding agents; Vibe Cody (beta) builds and updates models from prompts','Qlerify':'AI model completion and code generation',
 'EventCatalog':'EventCatalog Assistant; MCP server','Wolverine':'JasperFx AI Skills (paid)','Marten':'JasperFx AI Skills (paid)',
 'EventSourcingDB':'MCP server, natural-language queries, Claude Code plugin','Cratis':'Chronicle MCP server, Cratis AI conventions',
 'Axon Framework':'Axoniq Platform Developer Agent generates features from specifications'}
DCB = {'Marten','Polecat','Axon Server','EventSourcingDB','Sekiban','Occurrent','eventsourcing (Python)','Other DCB','Cratis','Axon Framework'}
OUT = {'EventCatalog','Context Mapper','Egon','ESDM','NServiceBus','Spring Modulith','Apache Kafka'}
WILD = {'oNote','Evident Design','Modellution','Evently','Ambar'}
FAMILY = {'Wolverine':'JasperFx (Critter Stack)','Marten':'JasperFx (Critter Stack)','Polecat':'JasperFx (Critter Stack)',
 'Axon Server':'Axoniq','Axon Framework':'Axoniq','EM-Studio':'Nebulit','KurrentDB':'Kurrent','eventsourcing (Python)':'John Bywater'}
match = lambda name, keys: next((k for k in keys if name.startswith(k)), None)
# merges
neb, miro, em = next(p for p in d if p['name']=='Nebulit'), get('Nebulit Event Modeling app'), get('EM-Studio')
em['name'] = 'EM-Studio (Nebulit)'; em['columns'] = ['modeling','slices','sourcing']
em['what'] = 'Nebulit\'s Event Modeling board (eventmodelers.ai): screens, commands, events and read models on a timeline, cut into slices, with completeness checks and an Agent Cockpit. Build kits have coding agents implement each slice on the stack you pick (Axon, Kurrent, Marten, Node, Python), so it reaches all three beds without an event store of its own. Also a Miro app, the Accelerate package and training.'
em['sources'] = em.get('sources',[]) + [s for s in neb.get('sources',[]) + miro.get('sources',[]) if s not in em.get('sources',[])]
pb = get('prooph board'); pb['columns'] = ['modeling','slices','sourcing']
pb['what'] = 'Event Modeling board by prooph software, built as a spec for coding agents (MCP API for Claude Code, Codex, Copilot). Its code bot Cody turns a board into working software: Cody Engine (open source, MIT) generates a TypeScript/React app with commands, aggregates, read models, UI and an event store (Postgres or in-memory), and the Cody SDK lets you write your own generator for any stack (PHP Event Engine and NodeJS examples).'
pb['licence'] = 'Board: free up to 3 seats, Business EUR 6/seat/month, on-premise by offer. Cody Engine and the Cody SDKs: MIT'
pb['event_modeling_native'] = 'yes: its own Event Modeling board; Cody generates code from it'
pb['sources'] = pb.get('sources',[]) + ['https://wiki.prooph-board.com/cody/introduction.html','https://wiki.prooph-board.com/cody_engine/introduction.html','https://github.com/proophboard/cody-engine','https://github.com/proophboard/node-cody-server']
cs = get('Critter Stack')
for n in ('Marten','Wolverine','Polecat'):
    p = get(n); p['what'] += ' Part of the Critter Stack (JasperFx): paid AI Skills import an eventmodelers.ai board export into specs and scaffold slices; CritterWatch (paid, read-only mode free) monitors and draws the running system as an event model.'
    p['sources'] = p.get('sources',[]) + ['https://jasperfx.net/','https://jasperfx-ai-skills.pages.dev/skills/critterstack-sdd-event-model-import']
kd, kc = get('KurrentDB'), get('Kurrent (company)')
kd['what'] += ' Kurrent (the company) now leads with Capacitor, shared memory for coding agents built on KurrentDB (separate product).'
kd['sources'] = kd.get('sources',[]) + [s for s in kc.get('sources',[]) if s not in kd.get('sources',[])] + ['https://docs.kurrent.io/server']
ax = get('Axoniq'); ax['name'] = 'Axon Framework (Axoniq)'
ax['what'] += ' Modeling: no event modeling board of its own; the Platform\'s Developer Agent generates features from specifications; Capture/Clarity (private preview) mines legacy systems for business facts.'
asv = get('Axon Server'); asv['dcb'] = 'yes: DCB beta in Axon Server 2025.1 ("experimentation and early feedback"); full support with re-tagging in 2025.2'
asv['sources'] = asv.get('sources',[]) + ['https://docs.axoniq.io/axon-server-reference/v2025.1/rn-as-major-releases/']
get('Emmett')['licence'] = 'No licence yet: the README says one is pending (probably AGPLv3 and/or SSPL, open core), so nothing is granted for now'
get('Akka')['licence'] = 'BSL 1.1 since Akka 2.7 (2022): source-available; production needs a commercial licence; each version becomes Apache 2.0 after 3 years'
kd['licence'] = 'Kurrent License v1: source-available, "not an OSI-approved Open Source License"; enterprise features by key'
get('Apache Kafka')['what'] += ' Over the wall: Kafka is a log, not an event store (no per-entity streams or optimistic concurrency) (see its sources).'
drop = {id(neb), id(miro), id(cs), id(kc)}
out = []
for oi, p in enumerate(d):
    if id(p) in drop: continue
    n = p['name']
    q = copy.deepcopy(p)
    q['logo'] = str(oi)
    if not match(n, LC): print('NO LC', n)
    q['lc'] = LC.get(match(n, LC), 'paid')
    q['lu'] = bool(match(n, LIC_UNCONFIRMED))
    k = match(n, AI); q['ai_feature'] = AI[k] if k else ''
    q['dcb_flag'] = bool(match(n, DCB))
    q['out'] = bool(match(n, OUT)); q['wild'] = bool(match(n, WILD))
    k = match(n, FAMILY); q['family'] = FAMILY[k] if k else ''
    out.append(q)
out.append({'name':'Event Book','columns':['modeling'],'what':"The map maker's own Event Modeling book: chapters, slices and Given/When/Then scenarios, built for working with coding agents, with build books made from the app's tests. Its MCP server (open source, MIT) lets your agent model events, commands, views and Given/When/Then scenarios while you watch the board grow live; it runs on your own machine, no account needed. A personal project, not offered commercially.",
 'ecosystem':'Web (local-first); MCP server for Claude Code, Claude Desktop, Cursor and others (Node 22)','licence':'Personal project, not offered commercially; the MCP server is MIT','maintainer':'The maker of this map','status':'active, personal','dcb':'n/a','ai':'MCP server: your agent models in Event Book and you watch it live',
 'event_modeling_native':True,'integrations':'Given/When/Then exports from .NET and JS tests','url':'https://eventbook.itsybit.se/','sources':['https://eventbook.itsybit.se/','https://github.com/jocelynenglund/event-book-mcp'],'confidence':'high',
 'lc':'none','lu':False,'ai_feature':'MCP server (MIT): your agent models events, commands, views and scenarios while you watch the board live','dcb_flag':False,'out':False,'wild':False,'tent':True,'family':'','logo':'eventbook'})
out.append({'name':'Event Modeling HCL','columns':['modeling'],'what':'A text language for writing event models in HCL (.em.hcl), with a CLI (emhcl) that validates, formats and renders them as an HTML canvas (model, compact, storming, slides and context-map views), and imports and exports slice-based Event Modeling JSON. Its plugin teaches Claude, Codex and ChatGPT the Event Modeling method and the language, and works on models in GitHub or GitLab through merge requests. No code generation.',
 'ecosystem':'Go CLI; works with any repo; Claude, Codex and ChatGPT plugin','licence':'Apache-2.0 (CLI and plugin)','maintainer':'The event-modeling-hcl GitHub org (no individual named)','status':'experimental: CLI v0.18.0, plugin v0.2.0; syntax can still change before 1.0','dcb':'n/a','ai':'plugin with 32 method skills and a language skill for Claude, Codex and ChatGPT; edits models via GitHub/GitLab MCP',
 'event_modeling_native':True,'integrations':'Event Modeling JSON import and export; GitHub and GitLab MCP servers','url':'https://event-modeling-hcl.github.io/','sources':['https://event-modeling-hcl.github.io/','https://event-modeling-hcl.github.io/plugin.html','https://github.com/event-modeling-hcl/eventmodeling-hcl','https://github.com/event-modeling-hcl/event-modeling-hcl-plugin'],'confidence':'high',
 'lc':'open','lu':False,'ai_feature':'Plugin teaches Claude, Codex and ChatGPT the method and the language; edits models via merge requests','dcb_flag':False,'out':False,'wild':False,'family':'','logo':'emhcl'})
import os
DOCS = {}
for f in ('docs-a.json','docs-b.json'):
    if os.path.exists(f): DOCS.update(json.load(open(f)))
for q in out:
    dd = DOCS.get(q['name']) or next((v for k,v in DOCS.items() if k.split(' (')[0]==q['name'].split(' (')[0]), {})
    q['docs'] = {k: [l for l in dd.get(k, []) if str(l.get('url','')).startswith('https://')] for k in ('modeling','slices','sourcing','dcb') if dd.get(k)}
FAM = json.load(open('families.json'))
for q in out:
    f = next((f for f in FAM if any(o.get('planted')==q['name'] for o in f['offerings'])), None)
    if f: q['family'] = f['name']
json.dump(out, open('providers-fixed.json','w'), ensure_ascii=False, indent=1)
print(len(out), 'entries;', sum(q['wild'] for q in out), 'wild;', sum(q['out'] for q in out), 'over the wall;', sum(len(q['columns'])==3 for q in out), 'centre;', sum(len(q['columns'])==2 for q in out), 'paths')
for q in out: print(f"{q['name'][:28]:28} {'+'.join(c[:3] for c in q['columns']):18} {q['lc']:6}{' ?' if q['lu'] else '  '} {'DCB' if q['dcb_flag'] else '   '} {'AI' if q['ai_feature'] else '  '} {'OUT' if q['out'] else ''}{'WILD' if q['wild'] else ''}")
