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
     'what':"Platform with an open-source (MIT) core: Chronicle (event store with projections and reactors), Arc (CQRS commands and queries with TypeScript proxies), Screenplay (a .play event-model language) and Stage, which runs a model as an app and drafts C# Arc + Chronicle apps (Stage.Axon, experimental, renders Java/Spring Boot/Axon apps). Paid per seat: Studio, a collaborative modeling workspace (event brainstorming, screens, Given/When/Then specs beside slices, Play to click through the model as a working app), and Direct, a control plane for coding agents (coming soon). Chronicle also covers PII protection with key erasure, event redaction, namespaces and multi-tenancy, migrations and webhooks. Prologue (MIT, experimental) captures an existing system's behaviour into an event model (SQL Server CDC, Postgres logical replication, an HTTP proxy, OTLP); AuthProxy and Identity (MIT) cover sign-in at the edge and OAuth 2.1. Over 2.5 million downloads across NuGet, npm, Docker Hub and Hex (Cratis's own count, October 2026).",
     'ecosystem':".NET first. Chronicle clients for .NET, TypeScript/Node, Kotlin/Java (Spring Boot starter), Elixir, Go (limited) and Python (pre-alpha); Arc on .NET, Spring Boot, Node.js, Go and Elixir/Phoenix. Storage: MongoDB (default), PostgreSQL, SQL Server, SQLite. CLI, Workbench, Narrator (VS Code), Lens (browser), templates, Aspire, Kubernetes, OpenTelemetry, Specifications (BDD).",
     'licence':"Open-source repos MIT (Chronicle, Arc, Screenplay, Stage, CLI, Cratis AI…); Studio and Direct paid per seat (Studio: 14-day trial)",
     'status':"active (2 Dec 2026): Chronicle v19.198, Arc v25.7, CLI v3.165, Chronicle MCP v3.2, Prologue v3.3 (experimental), Cratis AI v8.3 (preview), Screenplay v7.1.0 (27 Nov 2026); Studio open for sign-up (no beta label); Direct coming soon",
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
# Fact-check round (2026-12-02): licences and versions from a reader's fact-check, each re-checked on the project's own GitHub, site or registry
FC_LIC = {'Polecat':'MIT','Brighter':'MIT','Laravel Verbs':'MIT','Context Mapper':'Apache 2.0','Occurrent':'Apache 2.0',
 'eventsourcing (Python)':'BSD-3-Clause (eventsourcing); Apache 2.0 (UmaDB)','Sekiban':'Apache 2.0 (LICENSE file)','Egon':'GPLv3 per its README (the repo has no LICENSE file)'}
FC_STATUS = {'Axon Framework':'active: AF 5.0 (late 2025), 5.1 (28 Apr 2026; the commercial Axoniq Framework split off here), latest 5.4.2 (16 Nov 2026)',
 'Axon Server':'active (2026.1)','KurrentDB':'active; rename announced Dec 2024, first KurrentDB release 25.0 (2025); latest v26.2.3 (19 Oct 2026)',
 'Rails Event Store':'active: v3.3.0 (1 Dec 2026)','Laravel Verbs':'active (v0.9.0, 26 Jul 2026)','Spring Modulith':'active (2.2.0)',
 'prooph event-store':'maintenance: 7.12.3 (21 Apr 2025) latest, not archived; prooph event-sourcing lib deprecated since 2019',
 'Commanded':'active: v1.4.12 (24 Nov 2026)','Equinox':'active: Equinox 4.1.4 (22 Sep 2026), Propulsion 3.0.2 (Jun 2026)',
 'Sequent':'active: 8.2.0 (Apr 2025) is still the latest tag; commits continue (Dec 2026)','Context Mapper':'slow releases: v6.12.0 (Aug 2024) is still the latest; commits continue (Nov 2026)',
 'MediatR':'active, commercial since July 2025; v15.0.0 (12 Nov 2026)'}
for p in out:
  n=p['name']
  k=match(n, FC_LIC)
  if k: p['licence']=FC_LIC[k]; p['lu']=False
  k=match(n, FC_STATUS)
  if k: p['status']=FC_STATUS[k]
  if n=='MediatR': p['licence']='Dual: RPL-1.5 + commercial since 2 July 2025 (free Community edition under USD 5M revenue, for companies that never took more than USD 10M in outside capital)'
# Fact-check round, part 2 (2026-12-02): placement, flags and wording, each re-checked on the vendor's own site, docs or repo
for p in out:
  n=p['name']
  if n.startswith('KurrentDB'):
    p['what']=p['what'].replace(' Kurrent (the company) now leads with Capacitor, shared memory for coding agents built on KurrentDB (separate product).',' Kurrent (the company) now leads with kcap (formerly Capacitor, renamed Oct 2026), shared memory for coding agents built on KurrentDB (separate product).')
    p['dcb']='partial: since 26.1, appendRecords checks the state of other streams at write time ("enables Dynamic Consistency Boundary patterns"); stream-based, no tag queries'
    p['dcb_flag']=True
    p['ai_feature']='KurrentDB MCP server (MIT); coding-agent skills for Claude Code and Codex; kurrent-agents (Apache 2.0, early)'
    p['sources']+=['https://docs.kurrent.io/clients/node/v1.2/appending-events','https://github.com/kurrent-io/KurrentDB/pull/5498','https://github.com/kurrent-io/mcp-server','https://github.com/kurrent-io/coding-agent-skills','https://www.kurrent.io/docs/kcap/help/moving-from-capacitor-to-kcap']
  if n=='Evident Design':
    p.update({'name':'EvidentSource (formerly Evident Design)','columns':['modeling','sourcing'],'wild':False,'lc':'paid','lu':False,
     'what':"Evident Systems' bi-temporal event-sourcing platform, with EvidentSource Designer, a free browser Event Modeling workspace: draw commands, events and state views, then generate a Rust project with the decide and evolve functions. The platform deploys to your own AWS account through AWS Marketplace; a hosted sandbox is free. Successor to oNote.",
     'ecosystem':'Web (Designer); AWS Marketplace deployment; Rust (generated decide/evolve)','licence':'Commercial: AWS Marketplace with metered usage; Designer and a hosted sandbox are free; no public licence for the platform',
     'maintainer':'Evident Systems LLC','status':'active (2026)','dcb':'yes: append conditions over selectors (stream, subject, event type), per its docs','dcb_flag':True,
     'ai_feature':'MCP server; positions itself as the API platform for AI agents','event_modeling_native':'yes: EvidentSource Designer','url':'https://evidentsource.com/','confidence':'medium','logo':'evidentsource',
     'sources':['https://evidentsource.com/','https://docs.evidentsource.com/introduction/','https://docs.evidentsource.com/getting-started/design-your-first-system/','https://docs.evidentsource.com/deploy/aws-marketplace/','https://docs.evidentsource.com/reference/mcp/','https://docs.evidentsource.com/concepts/dcb/']})
  if n=='oNote':
    p['status']='retired: onote.com says "oNote has been retired" and points to EvidentSource Designer'
  if n=='Evently':
    p['status']='gone: the preview page found earlier now returns 404'
  if n.startswith('Akka'):
    p['ai_feature']='Akka SDK agent components; akka.io calls Akka "the Agentic AI Platform for Enterprises"'
  if n=='Eventuous':
    p['ai_feature']='Claude Code plugin (skills and an expert agent, .NET and Go)'
    p['sources']+=['https://github.com/Eventuous/eventuous-plugin','https://github.com/Eventuous/eventuous-go']
  if n=='Wolverine':
    p['dcb']='yes, via Marten or Polecat: a [DcbModel] handler parameter is built from the events matching a tag query, in the aggregate handler workflow'
    p['dcb_flag']=True
  if n in ('Marten','Wolverine','Polecat'):
    p['what']=p['what'].replace('CritterWatch (paid, read-only mode free) monitors and draws the running system as an event model.','CritterWatch (paid, read-only mode free) monitors and draws the running system as an event model, with MCP tools and LLM alert triage.')
  if n.startswith('EM-Studio'):
    p['licence']='Commercial SaaS with free start; build kits public under CC BY-NC 4.0 (non-commercial, not open source)'
    p['sources']+=['https://github.com/Nebulit-GmbH/Eventmodelers-Build-Kits']
  if n.startswith('ESDM'):
    p['lc']='open'; p['lu']=False; p['licence']='MIT'; p['status']='active: v0.15.0 (17 Sep 2026)'
    p['sources']+=['https://github.com/thenativeweb/esdm']
# Event model in repo (2026-12-02): the model can live as text files in your own repository; each checked on the tool's own docs or repo
REPO = {
 "EM-Studio (Nebulit)": "Partly: The board is the source of truth, but its CLI fetches each slice (with its specs) into .slices/ JSON files in your repo for the build agent; changes are made on the board.",
 "EventCatalog": "Partly: Domains, services, events, commands, queries and flows are Markdown files in your repo that EventCatalog renders; it is a documentation catalog, with no slices or Given/When/Then.",
 "Context Mapper": "Partly: Models are .cml text files in your repo (bounded contexts, aggregates, domain events, commands, flows); it is strategic DDD, with no slices or Given/When/Then.",
 "ESDM (Event-Sourced Domain Modeling)": "Yes: Models are YAML files next to your code, checked by a linter and reviewed in pull requests; an extension adds Given/When/Then scenarios.",
 "Cratis": "Yes: The model is a text .play file (Screenplay: commands, events, views, specifications) kept in your repo; VS Code, Studio and Stage read it.",
 "Event Book": "Partly: Reads and writes a plain-text model.md (events, commands, views, Given/When/Then) at a path you choose, and generates spec stubs into your repo; the live book itself is kept in the browser or the MCP store, not in the repo.",
 "Emlang": "Yes: Models are YAML files in your repo (slices, steps, Given/When/Then); the emlang CLI lints, formats and draws them."
}
REPO_SRC = {"EM-Studio (Nebulit)": ["https://eventmodelers.ai/", "https://github.com/Nebulit-GmbH/Eventmodelers-Build-Kits"], "EventCatalog": ["https://www.eventcatalog.dev/docs/development/getting-started/introduction", "https://www.eventcatalog.dev/docs/development/guides/domains/introduction"], "Context Mapper": ["https://contextmapper.org/", "https://contextmapper.org/docs/language-reference/"], "ESDM (Event-Sourced Domain Modeling)": ["https://www.esdm.io/", "https://github.com/thenativeweb/esdm"], "Cratis": ["https://raw.githubusercontent.com/Cratis/Screenplay/main/README.md", "https://www.cratis.io/"], "Event Book": ["https://adventvibes.itsybit.se/event-model.md", "https://github.com/jocelynenglund/event-book-mcp"], "Emlang": ["https://emlang-project.github.io/", "https://emlang-project.github.io/cli.html"]}
for p in out:
  if p['name'] in REPO:
    p['repo_model']=REPO[p['name']]
    p['sources']=p.get('sources',[])+[u for u in REPO_SRC[p['name']] if u not in p.get('sources',[])]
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
