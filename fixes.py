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
# Emlang is a notation with its own toolchain (CLI: lint, fmt, parse, diagram; a browser editor): planted in the modeling bed, and its packet stays on the shelf
out.append({'name':'Emlang','columns':['modeling'],'what':"Event Modeling in YAML, with its own toolchain: you write slices, steps and Given/When/Then tests as text, the emlang CLI lints, formats and parses them and draws an HTML diagram, and a browser editor does the same live. It doesn't generate code or run the tests. An independent project; its notation is also on the seed-packet shelf.",
 'ecosystem':'CLI in Go (go install or prebuilt binaries); browser editor and playground','licence':'MIT','maintainer':'The Emlang Project (independent)','status':'active: toolchain v1.6.0 (1 Dec 2026), spec 1.2','dcb':'n/a',
 'event_modeling_native':True,'integrations':'Text files in your repo; HTML diagrams','url':'https://emlang-project.github.io/','sources':['https://emlang-project.github.io/','https://emlang-project.github.io/cli.html','https://emlang-project.github.io/repl.html','https://github.com/emlang-project/emlang'],'confidence':'high',
 'lc':'open','lu':False,'ai_feature':'','dcb_flag':False,'out':False,'wild':False,'family':'','logo':'emlang'})
# Event Modeling HCL and Mermaid's eventmodeling are notations: they live on the seed-packet shelf (packets.json)
out=[p for p in out if not p['name'].startswith('Mermaid')]
# Cratis review round (2026-12-02): vendor feedback, each claim checked against Cratis's own sites, docs, repos and NuGet
for p in out:
  if p['name']=='Cratis':
    p.update({
     'what':"Platform with an open-source (MIT) core: Chronicle (event store with projections and reactors), Arc (CQRS commands and queries with TypeScript proxies), Screenplay (a .play event-model language) and Stage, which runs a model as an app and drafts C# Arc + Chronicle apps (Stage.Axon, experimental, renders Java/Spring Boot/Axon apps). Paid per seat: Studio, a collaborative modeling workspace (event brainstorming, screens, Given/When/Then specs beside slices, Play to click through the model as a working app), and Direct, a control plane for coding agents (coming soon). Chronicle also covers PII protection with key erasure, event redaction, namespaces and multi-tenancy, migrations and webhooks. Over 15 million NuGet downloads.",
     'ecosystem':".NET first. Chronicle clients for .NET, TypeScript/Node, Kotlin/Java (Spring Boot starter), Elixir, Go (limited) and Python (pre-alpha); Arc on .NET, Spring Boot, Node.js, Go and Elixir/Phoenix. Storage: MongoDB (default), PostgreSQL, SQL Server, SQLite. CLI, Workbench, Narrator (VS Code), Lens (browser), templates, Aspire, Kubernetes, OpenTelemetry, Specifications (BDD).",
     'licence':"Open-source repos MIT (Chronicle, Arc, Screenplay, Stage, CLI, Cratis AI…); Studio and Direct paid per seat (Studio: 14-day trial)",
     'status':"active; Studio open for sign-up (no beta label); Screenplay v7.1.0 (27 Nov 2026); Cratis AI in preview; Direct coming soon",
     'dcb':"partial: DCB-style decisions through fresh reads and conditional appends guarded by concurrency scopes, using event source and stream metadata rather than tags (no tag-based query model)",
     'ai':"Cratis AI (MIT, preview): `cratis ai install`, a plugin for Claude Code, Codex, Copilot and Cursor, or @cratis/pi; its new-vertical-slice prompt scaffolds a whole slice. Chronicle MCP server inspects and operates a live store and turns plain-language requests into projections and read models. Studio has its own MCP server; Direct has a Claude plugin; Prompter answers docs questions on Discord.",
     'ai_feature':"Cratis AI (MIT, preview) for Claude Code, Codex, Copilot and Cursor; Chronicle and Studio MCP servers",
     'integrations':"Maintains the eventmodelers.ai Build Kits (C#, Java, Kotlin; MIT) that turn EM-Studio boards into Arc + Chronicle slices; Stage.Axon renders Screenplay to Java/Spring Boot/Axon; Screenplay.CritterStack reads Marten/Wolverine code into Screenplay",
     'maintainer':"Cratis, a Norwegian company founded by Einar Ingebrigtsen and Sindre Alstad Wilting (per cratis.no)",
     'sources': p.get('sources',[])+['https://www.cratis.io/eventmodelers-ai/','https://github.com/Cratis/Stage.Axon','https://www.cratis.io/chronicle-clients/','https://cratis.studio/pricing/','https://www.cratis.io/chronicle/dynamic-consistency-boundary/chronicle/','https://www.cratis.io/ai/','https://www.cratis.io/chronicle-mcp/','https://www.cratis.io/cli/','https://www.cratis.io/chronicle/compliance/','https://docs.cratis.studio/check/','https://cratis.no/about/','https://cratis.direct/'],
    })
  if p['name'].startswith('EM-Studio'):
    p['ecosystem']=p['ecosystem']+"; Cratis maintains build kits for Arc + Chronicle (C#, Java, Kotlin)"
    p['integrations']="Miro templates; open export formats; build kits target Axon, Kurrent, Marten, and Cratis Arc + Chronicle (Cratis's own kits)"
    p['what']=p['what'].replace("(Axon, Kurrent, Marten, Node, Python)","(Axon, Kurrent, Marten, Node, Python, and Cratis Arc + Chronicle through Cratis's kits)")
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
