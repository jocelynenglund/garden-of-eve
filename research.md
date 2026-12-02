# EVE stack landscape: Event modeling · Vertical slices · Event sourcing

*Researched 2026-12-02 from vendors' own sites, docs, GitHub and dcb.events. 47 entries (one row groups the DCB long tail). Machine-readable copy: `providers.json` (same folder).*

## Summary

The three columns are lopsided. **Event modeling** tooling is small and mostly European: two dedicated Event-Modeling-native boards lead it, Nebulit's **EM-Studio** (eventmodelers.ai) and **prooph board**. Both have pivoted in 2026 to being a "spec" that AI coding agents read and update. EM-Studio does it with agent kits and build kits that implement slice by slice. prooph board has an MCP API. Around them sit Qlerify (AI, multi-notation, Sweden), the method's own home at eventmodeling.org with its Miro template (Adam Dymitruk / Adaptech), the older oNote / Evident Design line (Bobby Calderwood), and a brand-new text option: **Mermaid's Event Modeling diagram type (v11.15+)**. **Vertical slices** has no "event modeling framework" of its own. It is general handler/endpoint libraries (Wolverine, MediatR, Immediate.Handlers, FastEndpoints, Brighter, Spring Modulith), plus ES libraries whose decider style makes each slice a function (Emmett, Eventuous, Laravel Verbs, Commanded). MediatR going commercial (July 2025) pushed .NET teams toward Wolverine and Immediate.Handlers. **Event sourcing** is the crowded column, and the big shift there is **Dynamic Consistency Boundaries (DCB)**. Axon Server/Framework 5, EventSourcingDB, Marten (since v8), Polecat, Sekiban, Occurrent, UmaDB and about 25 smaller libraries implement it. KurrentDB, the largest stream-based store, shows no DCB support, and Kurrent's homepage now leads with an AI-agent memory product (Capacitor) rather than the database. **Cratis is the only vendor found that covers all three columns in one coherent product line**: modeling (Screenplay + Studio), slices (Arc), and event store (Chronicle). Axoniq, the Critter Stack and Nebulit each span two.

**"EVE stack" / #evestack:** web search found no public use of the term or hashtag, and no one who coined it. LinkedIn isn't indexed well by the search tool, so it may still exist there. The closest phrasing is Cratis's "Cratis stack" and Martin Dilger's "Event Modeling + Event Sourcing" book framing. Treat the name as ours unless someone shows prior use.

## Anchoring people (public roles only)

- **Adam Dymitruk:** creator of Event Modeling; founder/CEO of Adaptech Group (workshops); eventmodeling.org.
- **Martin Dilger:** Nebulit GmbH (EM-Studio, Miro app); author of *Understanding Eventsourcing*; hosts the Event Modeling Conference and podcast.
- **Oskar Dudycz:** Emmett (event-driven.io); previously a Marten maintainer.
- **Jeremy Miller:** JasperFx Software, the Critter Stack (Wolverine, Marten, Polecat, CritterWatch).
- **Einar Ingebrigtsen:** named with Sindre Alstad Wilting as founder of Cratis (Norway) in the Cratis GitHub org text. cratis.io and cratis.no name no people.
- **Sara Pellegrini (Axoniq):** introduced DCB ("Killing the Aggregate").
- **Golo Roden:** the native web (EventSourcingDB, ESDM).
- **Bobby Calderwood:** Evident Systems (oNote, Evident Design).
- **John Bywater:** Python eventsourcing, UmaDB.
- **Alexey Zimarev:** Eventuous.
- **Jimmy Bogard:** MediatR / Lucky Penny Software.
- **David Boyne:** EventCatalog.

## 1. Event modeling (modeling only)

| Name | What it is | Ecosystem | Licence | Maintainer | Status | DCB | AI | EM-native / integrations | Conf. |
|---|---|---|---|---|---|---|---|---|---|
| [EM-Studio (eventmodelers.ai)](https://eventmodelers.ai/) | Web board for Event Modeling (screens, commands, events, read models on a timeline, cut into slices) with completeness checks, slice backlog/status and an Agent Cockpit; build kits let coding agents implement slices. | Web; build kits for Node.js, Axon+Java, Kurrent, Marten+.NET, Python | Commercial SaaS with free start; site says build kits are open source (no repo linked) | Nebulit GmbH (Germany); Martin Dilger | active (2026) | not stated | No built-in AI: bring your own agents; agents edit the board in real time (npm @eventmodelers/agent-modeling-kit) | yes; Miro templates; open export formats; build kits target Axon, Kurrent, Marten | high |
| [Nebulit Event Modeling app for Miro](https://miro.com/marketplace/eventmodeling/) | Miro marketplace app to build and navigate event models (eventmodeling.org lists it with code generation and information-completeness checks). | Miro | Free (Miro marketplace) | Nebulit GmbH | active | n/a | not stated | yes; Miro | high |
| [prooph board](https://prooph-board.com/) | Spec-driven development platform built on Event Modeling: visual specs and living documentation, AI sticky notes, agents tracking progress; MCP API for coding agents. | Web (SaaS, on-prem for Enterprise) | Commercial: Free up to 3 seats, Business EUR 6/seat/month, Enterprise on request | prooph software GmbH (Germany) | active (c. 2021-2026) | not stated | AI sticky notes, agent progress tracking, MCP API for Claude Code/Codex/Copilot | yes; MCP; Event Engine (prooph, separate project) | high |
| [Qlerify](https://www.qlerify.com/) | AI-powered collaborative modeler for Event Storming, Event Modeling, DDD and user story mapping; generates a domain model and code from it. | Web; exports Jira, Azure DevOps, JSON, OpenAPI | Commercial (free sign-up, 14-day trial) | Qlerify AB (Sweden; Techstars portfolio) | active | n/a | AI model completion and code generation from the domain model | partly (Event Modeling is one of several notations); Jira, Azure DevOps, OpenAPI | high |
| [oNote](https://onote.com) | Purpose-built collaborative Event Modeling canvas; generated Avro schemas/code from models (2021). | Web; Kafka/Avro | Commercial (free tier in 2021) | Evident Systems LLC (Bobby Calderwood) | superseded by Evident Design per eventmodeling.org; current status not confirmed | n/a | none known | yes; Kafka, Avro, event store codegen (webinar) | low |
| [Evident Design](https://evidentstack.com/) | Web-based Event Modeling canvas, listed as the next-generation successor to oNote. | Web | Commercial (not confirmed) | Evident Systems (Bobby Calderwood) | couldn't confirm current activity | n/a | not found | yes; not found | low |
| [Modellution](https://www.modellution.com) | Listed on eventmodeling.org as a beta web platform for modeling information systems with estimates, Jira/ClickUp integration and code generation; site now shows a Polish 'coming soon' page. | Web | Commercial (free version listed) | not found | placeholder page (2026): relaunch or dormant, unclear | n/a | not found | yes; Jira, ClickUp (per eventmodeling.org) | low |
| [Event Modeling (eventmodeling.org) + Miro template](https://eventmodeling.org/) | The method's home: Adam Dymitruk's Event Modeling, a Miro board template, implementation gist, Discord, podcast; Adaptech Group runs workshops. No own software tool found. | Method / Miro | free resources | Adam Dymitruk (Adaptech Group, creator of Event Modeling) | active | n/a | none | yes; Miro, Nebulit, oNote listed | high |
| [Mermaid Event Modeling diagram](https://mermaid.js.org/syntax/eventmodeling.html) | Event Modeling diagram type in Mermaid (text DSL: timeframes, swimlanes, data blocks); grammar maintained in lgazo/event-modeling-dsl. | Markdown/docs (Mermaid v11.15.0+) | MIT (Mermaid) | mermaid-js; DSL by lgazo | active, not marked beta | n/a | n/a (LLM-friendly text) | yes; GitHub/GitLab markdown, any Mermaid renderer | high |
| [EventCatalog](https://www.eventcatalog.dev/) | Architecture documentation catalog for domains, services and messages (events/commands/queries), flows, ubiquitous language, ADRs; documents what exists rather than drawing event models. | Static site (Node/Astro); OpenAPI, AsyncAPI, GraphQL, Avro, JSON Schema, Protobuf | Source-available; commercial annual licence for paid features | David Boyne | active | n/a | EventCatalog Assistant; MCP server | no; AsyncAPI, OpenAPI, Confluence, Miro, Slack | medium |
| [Context Mapper](https://contextmapper.org/) | DSL (CML) for strategic DDD: context maps, bounded contexts, service decomposition; generators for diagrams, MDSL, BPMN sketches, Freemarker code. | Java/Eclipse/VS Code | Open source (Apache 2.0 per GitHub, not re-checked) | Context Mapper project (Stefan Kapferer, Olaf Zimmermann) | last news item v6.12.0, Aug 2024: slow | n/a | none | no; PlantUML, MDSL, JHipster | medium |
| [Egon.io](https://egon.io/) | Free browser tool for Domain Storytelling (adjacent collaborative modeling, not Event Modeling). | Web | GPLv3 | WPS (wps.de) | active | n/a | none | no; none | high |
| [ESDM (Event-Sourced Domain Modeling)](https://heise.de/-11283335) | YAML language + CLI (linter, viewer) describing bounded contexts, aggregates, events, commands, read models next to the code; explicitly not a code generator. | Language-neutral CLI | free for commercial use (licence not named) | the native web GmbH (Golo Roden) | new (May 2026) | n/a | LLM-readable model in repo | no; EventSourcingDB family | medium |

## 2. Vertical slices (slices only)

| Name | What it is | Ecosystem | Licence | Maintainer | Status | DCB | AI | EM-native / integrations | Conf. |
|---|---|---|---|---|---|---|---|---|---|
| [Wolverine](https://wolverine.netlify.app/) | 'Next generation .NET mediator and message bus'; handlers, HTTP endpoints, outbox; documented as well suited to vertical slice architecture; deep Marten integration for CQRS+ES. | .NET | MIT; paid support from JasperFx Software | JasperFx Software (Jeremy Miller) | active | via Marten/Polecat (Wolverine integration was Phase 2 of the plan) | JasperFx AI skills (incl. vertical-slice skills) | no; Marten, Polecat, CritterWatch | high |
| [MediatR](https://mediatr.io/) | In-process mediator (request/handler) widely used for vertical slice architecture in .NET. | .NET | Dual: RPL-1.5 + commercial since 2 July 2025 (free Community edition under USD 5M revenue) | Lucky Penny Software (Jimmy Bogard) | active, commercial since July 2025 | n/a | none | no; ASP.NET Core | high |
| [Immediate.Handlers](https://github.com/ImmediatePlatform/Immediate.Handlers) | Source-generated mediator for .NET (compile-time pipelines); popular MIT alternative to MediatR for slice handlers. | .NET | MIT | ImmediatePlatform org | active | n/a | none | no; Immediate.Apis | high |
| [FastEndpoints](https://fast-endpoints.com/) | ASP.NET endpoint library built around REPR (Request-Endpoint-Response): one class per endpoint, which fits slice-per-feature. | .NET | MIT (community funded) | dj-nitehawk and contributors | active | n/a | none | no; FluentValidation | high |
| [Brighter](https://github.com/BrighterCommand/Brighter) | Command dispatcher/processor and task queue with handler pipelines, outbox/inbox and transports. | .NET | MIT (not re-checked) | Brighter / Paramore community (Ian Cooper) | active (v10.x) | n/a | none | no; RabbitMQ, Azure Service Bus, SQL outbox | medium |
| [NServiceBus](https://particular.net/nservicebus) | Commercial messaging framework (handlers, sagas); slice-friendly but a service bus, not a slice framework. Judged peripheral. | .NET | Commercial | Particular Software | active (not re-verified) | n/a | n/a | no; many transports | low |
| [Spring Modulith](https://spring.io/projects/spring-modulith) | Spring project for modular monoliths: application modules ('functional slices') that talk via events, with an event publication registry. Not event sourcing. | Java/Spring | Apache 2.0 | Spring team (Broadcom) | active (2.1.x) | n/a | none | no; Spring Boot | high |

## 3. Event sourcing (sourcing only)

| Name | What it is | Ecosystem | Licence | Maintainer | Status | DCB | AI | EM-native / integrations | Conf. |
|---|---|---|---|---|---|---|---|---|---|
| [Marten](https://martendb.io/) | Document DB + event store on PostgreSQL with projections and async daemon. | .NET / PostgreSQL | MIT; paid support from JasperFx | JasperFx Software (Jeremy Miller, Babu Annamalai et al.) | active (DCB docs reference Marten 8, 9, 10) | yes: tag-based DCB since Marten 8; HStore mode in 9; more in 10 | JasperFx AI skills | no; Wolverine, CritterWatch; EM-Studio build kit | high |
| [Polecat](https://jasperfx-polecat.pages.dev/) | Marten's sibling for SQL Server: document storage + event sourcing in the Critter Stack. | .NET / SQL Server | not confirmed (likely MIT like Marten) | JasperFx Software | active | yes (tags, tag queries, DcbConcurrencyException) | none stated | no; Wolverine | medium |
| [KurrentDB (formerly EventStoreDB)](https://kurrentdb.kurrent.io/kurrentdb) | Purpose-built event-native database with streams, subscriptions and projections; Kurrent Cloud (managed), Enterprise (self-managed), Community. | Server + clients (.NET, Java, Node, Go, Rust, Python...) | Kurrent License v1 (not OSI open source); enterprise features by key | Kurrent Inc. (formerly Event Store Ltd) | active; rename announced Dec 2024, first KurrentDB release 25.0 (2025); docs at v26.0 | not found (stream-based) | Kurrent's main site now leads with Capacitor (kcap), shared memory for coding agents built on KurrentDB (launched June 2026) | no; Eventuous, Emmett, Equinox, EM-Studio build kit | high |
| [Axon Server](https://www.axoniq.io/server) | Event store and message router (commands/queries/events) for Axon applications. | JVM | Commercial (part of Axoniq Platform); free edition not re-checked | Axoniq (formerly AxonIQ), NL | active (2026.0) | yes: DCB since Axon Server 2025.1; re-tagging in 2026.0; listed as DCB compliant on dcb.events | Axoniq Platform 'Agents' / AI Dev Assistant | no; Axon/Axoniq Framework | high |
| [EventSourcingDB](https://www.eventfoundation.io/products/eventsourcingdb) | Purpose-built event store with EventQL, event schemas, SDKs in 8 languages; MCP server and Claude Code plugin. | Server; SDKs .NET, Elixir, Go, Java, JS, PHP, Python, Rust | Proprietary; free up to 25,000 events; EUR 2,500/instance/year commercial | the native web GmbH (Golo Roden), via 'event foundation' initiative | active | yes: listed as DCB compliant event store on dcb.events | MCP server, natural-language queries, Claude Code plugin | no; ESDM, ArchitectureKit (Go/Rust) | high |
| [Equinox (+ Propulsion)](https://github.com/jet/equinox) | Low-dependency .NET/F# libraries for event-sourced decisions over stream stores (snapshots, caching, OCC); Propulsion handles projections. 'Not a framework'. | .NET/F#; CosmosDB, DynamoDB, EventStoreDB, MessageDB, SqlStreamStore | Apache 2.0 | jet org (Ruben Bartelink et al.) | active (release date not confirmed) | not stated | none | no; KurrentDB, Message DB, DynamoDB, Cosmos | medium |
| [Sekiban](https://github.com/J-Tech-Japan/Sekiban) | Event sourcing + CQRS framework on Orleans; Sekiban.Dcb (tag-based) is the recommended model for new projects. | .NET; Cosmos DB, PostgreSQL, DynamoDB | Apache 2.0 | J-Tech Japan | active (Pure/Core in maintenance mode) | yes (Sekiban.Dcb) | none stated | no; Orleans | high |
| [Rails Event Store](https://railseventstore.org/) | Event store + pub/sub + aggregates for Ruby/Rails on ActiveRecord. | Ruby/Rails | MIT | Arkency | active (2.19.x, 2026, heading to 3.0) | not stated | none | no; Rails | medium |
| [Sequent](https://github.com/zilverline/sequent) | CQRS and event sourcing framework for Ruby on Postgres. | Ruby | MIT | Zilverline | active (8.2.0, Apr 2025; newer not confirmed) | not stated | none | no; ActiveRecord/Postgres | medium |
| [Message DB + Eventide](https://github.com/message-db/message-db) | Pure-Postgres message/event store (Message DB) and the Ruby Eventide toolkit built on it. | PostgreSQL; Ruby (clients in other langs) | MIT | Eventide Project | quiet: last push seen Apr 2024, not archived | no | none | no; Equinox (MessageDB store) | medium |
| [prooph event-store](https://github.com/prooph/event-store) | PHP event store (v7 on PDO: MySQL/Postgres). | PHP | BSD-3-Clause | prooph | maintenance: 7.x latest (7.10.0 Feb 2025 per index), not archived; prooph event-sourcing lib deprecated since 2019 | no | none | no; prooph board (same people, separate product) | medium |
| [Akka Persistence](https://akka.io/) | Event-sourced actors (and Akka SDK event-sourced entities) with pluggable journals. | JVM (Scala/Java) | BSL 1.1 since Akka 2.7 (2022); production needs a commercial licence; releases convert to Apache 2.0 after 3 years | Akka (formerly Lightbend) | active | not stated | Akka positions itself for agentic AI (not checked in detail) | no; JDBC, Cassandra, R2DBC journals | medium |
| [Occurrent](https://occurrent.org/) | Unintrusive JVM event sourcing library storing CloudEvents; supports both streams and DCB deciders. | Java/Kotlin; MongoDB, in-memory | not confirmed (Apache 2.0 likely) | Johan Haleby | active (0.34.0) | yes (DCB decider + Kotlin query DSL) | none | no; Spring, Kafka, RabbitMQ | medium |
| [eventsourcing (Python) + UmaDB](https://umadb.io/) | The Python eventsourcing library (with DCB support) and UmaDB, a Rust DCB-native event store over gRPC with Python bindings. | Python; Rust | BSD-3 (eventsourcing, not re-checked); UmaDB open source | John Bywater | active | yes (UmaDB is DCB-native; library has dcb module) | none | no; eventsourcing-umadb | high |
| [Other DCB-native stores/libs (long tail)](https://dcb.events/resources/libraries/) | dcb.events lists: TamarackDB (Go), Tephra (Rust), Opossum (C#), Fact (Elixir), factos (Gleam), collie/fairway/go-crablet (Go), sliceworkz eventstore (Java), @dcb-es/event-store (Kraken Tech), boundless (TS), FactStore (Kotlin), wwwision/dcb-eventstore, gember, backslash (PHP), kroniko (Ruby), Disintegrate, Happenstance, skilj (Rust), dcb-store-scala. | many | mostly open source | various | mostly young (2024-2026) | yes | dcb-notation agent skill in dcb-playground | no; n/a | high (as listed) |
| [Apache Kafka (as event store)](https://kafka.apache.org/) | Log/streaming platform often proposed as an event store; caveats: no per-entity optimistic concurrency, costly per-entity reads, compaction/retention can destroy history. | JVM; Confluent and others | Apache 2.0 | Apache / Confluent | active | no | n/a | no; event bus beside a real event store | high |
| [Ambar](https://ambar.cloud/) | Was an event-streaming/outbox service for event-sourced projections; ambar.cloud now presents AI-assisted custom software development (only 'Streaming docs/portal' links remain). | Cloud | Commercial | Ambar | pivoted (2026); streaming product status unclear | n/a | AI dev service | no; n/a | low |
| [Evently](https://deploy-preview-49--evently-preview.netlify.app) | Hosted event ledger (atomic appends, event registry, hypermedia REST API); only a Netlify preview page found. | Cloud/REST | unknown | unknown | couldn't confirm | unknown | unknown | no; unknown | low |
| [Kurrent (company)](https://www.kurrent.io/) | KurrentDB + Kurrent Cloud + Capacitor (kcap), an agent-session memory product built on KurrentDB that now headlines kurrent.io. | Database + dev tooling | KLv1 (KurrentDB); Capacitor CLI open/source-available (conflicting), free tier 5 seats | Kurrent Inc. | active; strategic shift toward AI coding agents (2026) | not found | Capacitor: MCP tools, evals, team memory | no; Claude Code, Codex, Cursor, Gemini CLI | medium |

## 4. Spans several columns

| Name | Columns |
|---|---|
| Laravel Verbs | slices, sourcing |
| Emmett | slices, sourcing |
| Commanded | slices, sourcing |
| Eventuous | slices, sourcing |
| Cratis | modeling, slices, sourcing |
| Axoniq (Axon Framework, Axoniq Framework, Axon Server, Platform) | slices, sourcing |
| Critter Stack (JasperFx) | slices, sourcing |
| Nebulit | modeling, slices |

| Name | What it is | Ecosystem | Licence | Maintainer | Status | DCB | AI | EM-native / integrations | Conf. |
|---|---|---|---|---|---|---|---|---|---|
| [Laravel Verbs](https://verbs.thunk.dev/) | Event sourcing for Laravel with minimal boilerplate: events carry their own validate/apply/handle, so each verb reads as a slice. | PHP/Laravel | MIT (not re-checked) | Thunk (Daniel Coulbourne, co-creator) | active (v0.8.0, 2026-03-23) | not stated | none | no; Laravel 10-13 | high |
| [Emmett](https://event-driven-io.github.io/emmett/) | Event sourcing for Node.js/TypeScript built on Decider and Workflow patterns, with web API helpers and Given/When/Then testing; favours slice-style code. | TypeScript/Node.js; stores PostgreSQL, EventStoreDB/KurrentDB, MongoDB, SQLite, in-memory | README FAQ says licence pending (AGPLv3 and/or SSPL, open core) - check | Oskar Dudycz (event-driven.io) and contributors | active | not stated | none | no; KurrentDB, PostgreSQL, MongoDB, SQLite | medium |
| [Commanded](https://github.com/commanded/commanded) | CQRS/ES framework for Elixir: command dispatch, aggregates, event handlers, process managers; companion EventStore library on Postgres. | Elixir | MIT | Commanded org (Ben Smith, creator) | active (release date not confirmed) | not stated | none | no; EventStore (Postgres), in-memory | medium |
| [Eventuous](https://eventuous.dev/) | Production-grade event sourcing libraries implementing DDD tactical patterns: aggregates or functional command services, subscriptions, OpenTelemetry. | .NET and Go; KurrentDB, PostgreSQL, SQL Server | Apache 2.0 (Eventuous HQ OU) | Alexey Zimarev (Ubiquitous AS offers support) | active | not stated | none | no; KurrentDB | high |
| [Cratis](https://www.cratis.io/) | Platform: Chronicle (event store + projections + reactors), Arc (CQRS commands/queries + TS proxies), Components (React), Screenplay (.play event-model language + compiler/generator), Studio (paid collaborative modeling workspace, beta), Stage (renders models to running apps, experimental), Prologue (captures existing systems into event models, experimental), CLI/Workbench, Chronicle MCP server, Cratis AI, Cratis Direct. | .NET first; Chronicle clients for TypeScript, Kotlin/Java, Elixir; storage MongoDB (default), PostgreSQL, SQL Server, SQLite; React UI | Open source parts MIT (Chronicle, Arc...); Studio paid per seat (14-day trial) | Cratis (Norway; founders Einar Ingebrigtsen and Sindre Alstad Wilting per GitHub org) | active; Screenplay v7.1.0 (27 Nov 2026); Studio beta | partial: decision models and conditional appends, but 'does not implement the DCB specification's API' | Chronicle MCP server, Cratis AI conventions, Cratis Direct (agent governance) | yes: slice types mirror Event Modeling patterns (state change, state view, automation, translation); Screenplay generates code; Screenplay.CritterStack adapter reads Marten/Wolverine code into Screenplay (no renderer back) | high |
| [Axoniq (Axon Framework, Axoniq Framework, Axon Server, Platform)](https://www.axoniq.io/) | Axon Framework (Apache 2.0, 15 years) for CQRS/ES/messaging on the JVM; since 5.1 (Apr 2026) the commercial Axoniq Framework carries Axon Server connector, distributed buses, DLQ, Postgres extension; Axoniq Platform bundles Framework + Axon Server + Clarity/Insights + agents. | Java/Kotlin (Java 21+ for AF5) | Axon Framework Apache 2.0; Axoniq Framework/Server/Platform commercial | Axoniq B.V. (Netherlands) | active: AF 5.0 (late 2025), 5.1 (28 Apr 2026), 5.2 (9 Jul 2026) | yes: Axoniq claims to have originated DCB (Sara Pellegrini's 'Killing the Aggregate'); AF5 + Axon Server 2025.1+ | Axoniq Platform 'Agents', AI Dev Assistant, Clarity (maps existing systems) | no; EM-Studio build kit (Axon+Java); Martin Dilger's book uses Axon | high |
| [Critter Stack (JasperFx)](https://jasperfx.net/) | Umbrella for Wolverine (slices/messaging) + Marten (Postgres ES) + Polecat (SQL Server ES), plus commercial CritterWatch monitoring, AI skills and support. | .NET | MIT libraries; commercial support/CritterWatch | JasperFx Software (Jeremy Miller) | active | yes (Marten, Polecat) | paid JasperFx AI skills | no; EM-Studio build kit; Cratis Screenplay.CritterStack adapter | high |
| [Nebulit](https://nebulit.de/) | Event Modeling company: EM-Studio board + code generator, Miro app, 'slice-to-agent' workflow, Accelerate package (EUR 2,500/month/team), fixed-price builds, training; Event Modeling Conference, newsletter, podcast. | Tool + services; generated slices for Axon, Kurrent, Marten, Node, Python | Commercial services; free tool tier | Nebulit GmbH (Germany), Martin Dilger | active | n/a | agent-driven slice implementation | yes; Miro, Axon, Kurrent, Marten | high |

## Where Cratis lands

**Verdict: all three columns (modeling + slices + sourcing). It is the clearest "full EVE" vendor on the map.**

- **Event sourcing:** *Cratis Chronicle* is an event-sourcing database and runtime. It runs on an Orleans kernel with MongoDB (default), PostgreSQL, SQL Server or SQLite storage, and has clients for .NET, TypeScript, Kotlin/Java and Elixir. It provides projections and reactors, plus a Chronicle MCP server. MIT. ([GitHub org](https://github.com/cratis), [ecosystem post, 2026-08-28](https://blog.cratis.io/the-cratis-ecosystem-at-a-glance/))
- **Vertical slices:** *Cratis Arc* is a CQRS framework for ASP.NET Core: commands, queries, validation and authorization, with TypeScript proxy generation. *Components* adds React UI. Cratis's vertical-slices page maps each slice to one of the four Event Modeling patterns (State Change, State View, Automation, Translation), with C#, Kotlin, Java and TypeScript backends. ([vertical slices](https://www.cratis.io/scenarios/vertical-slices.md))
- **Event modeling:**
  - *Screenplay* is a declarative `.play` language for events, commands, read models, screens and specifications, with "typed slices aligned with Event Modeling". It compiles to an executable model, runs scenarios in memory and feeds code generation (`cratis screenplay generate`). It is at v7.1.0 (27 Nov 2026). ([Screenplay](https://www.cratis.io/screenplay/))
  - *Studio* is a paid, per-seat collaborative workspace for Screenplay event models (14-day trial, "live, in beta").
  - *Stage* (renders models to running Arc + Chronicle apps) and *Prologue* (captures existing systems' behaviour into event models) are experimental.
- **Caveats:**
  - Its DCB support is partial: decision models and conditional appends, but it "does not implement the DCB specification's API". ([DCB page](https://www.cratis.io/chronicle/dynamic-consistency-boundary/))
  - Screenplay uses Event Modeling *patterns* but its own text notation. We found no import or export with EM-Studio, prooph board or Miro.
  - A *Screenplay.CritterStack* adapter reads existing Marten/Wolverine code into a Screenplay model, but it does not generate Marten/Wolverine code.
  - Commercial products: Studio, Cratis Direct (agent governance, staged access) and Cratis Assurance (support). ([cratis.no](https://www.cratis.no/))

## Other multi-column players in brief

- **Axoniq** (slices + sourcing): Axon Framework (Apache 2.0) plus Axon Server. Since 5.1 (Apr 2026), a commercial *Axoniq Framework* holds the Axon Server connector, the distributed buses and the DLQ. It claims to have originated DCB. It has no modeling tool, but Martin Dilger's book and EM-Studio's Axon build kit tie it to Event Modeling.
- **Critter Stack / JasperFx** (slices + sourcing): Wolverine plus Marten and Polecat, with DCB in both stores. Commercial layer: CritterWatch, AI skills and support.
- **Nebulit** (modeling, and slices by generation): EM-Studio plus build kits that have agents implement slices on Axon, Kurrent, Marten, Node or Python.
- **Kurrent** (sourcing): still offers KurrentDB (KLv1, not OSI) and Kurrent Cloud. kurrent.io itself now headlines Capacitor (kcap), agent-session memory built on KurrentDB (launched June 2026).


## Uncertain / unverified items

- **"EVE stack" / #evestack:** found no public use. LinkedIn is not searchable with our tools.
- **onepagecrm:** no connection to event modeling found; likely not relevant. Dropped.
- **"Serge?":** couldn't identify a tool or person by that name in this space. Dropped.
- **Avanscoperta:** a training and events company (EventStorming workshops with Alberto Brandolini), not a tool. Left off the map; it could be a "community" marker.
- **oNote / Evident Design:** eventmodeling.org calls Evident Design oNote's successor. We couldn't confirm either is still actively sold.
- **Modellution:** the site is a Polish "coming soon" placeholder (2026). Status unclear.
- **Ambar:** it used to offer an event-streaming/outbox service for event sourcing. ambar.cloud now sells AI-assisted custom development, so the streaming product's status is unclear.
- **Evently:** only a Netlify preview page found.
- **Emmett licence:** the README FAQ says the licence is pending (AGPLv3 and/or SSPL, open core). Check before printing a licence on the map.
- **Polecat, Occurrent, Brighter, Laravel Verbs and Context Mapper licences:** not confirmed on their pages; the JSON marks guesses.
- **NServiceBus:** not re-verified. Included as peripheral, since it is a messaging bus.
- **Marten DCB version:** the docs say tag-based DCB "shipped in Marten 8". The brief said "Marten 9"; 9 added an HStore mode.
- **KurrentDB DCB:** no evidence of support. This is absence of evidence, not a confirmed "no".
- **EventSourcingDB DCB:** listed as "DCB compliant" on dcb.events, but its product page doesn't state it.
- **EM-Studio "open source":** the FAQ says the build kits are open source but links no repo. Its agent kit is on npm as `@eventmodelers/agent-modeling-kit`.
- **Context Mapper:** the homepage doesn't mention Event Storming. Its last news item is v6.12.0 (Aug 2024).
- **Intent Architect "Eventing modeler":** appeared in searches as an event/messaging designer (Intent.Modules.Modelers.Eventing). Not researched; probably not Event Modeling notation.
- **Release dates:** for Commanded, Equinox, Eventuous and Wolverine, the GitHub pages showed no release dates, so "active" for these is based on docs and site activity, not a dated release.


## Sources

- https://akka.io/blog/why-we-are-changing-the-license-for-akka
- https://ambar.cloud/
- https://awesome.ecosyste.ms/projects/github.com%2Fmessage-db%2Fmessage-db
- https://blog.cratis.io/the-cratis-ecosystem-at-a-glance/
- https://capacitor.kurrent.io/how-it-works/
- https://conduktor.io/blog/event-sourcing-kafka-patterns-pitfalls
- https://contextmapper.org/
- https://daily.dev/posts/railseventstore-2-19-starting-gun-for-3-0-u8am6ucpx.md
- https://dcb.events/
- https://dcb.events/resources/libraries/
- https://deploy-preview-49--evently-preview.netlify.app
- https://discuss.axoniq.io/t/axon-and-axoniq-framework-release-5-1-0/6684
- https://doc.akka.io/docs/akka/current/project/licenses.html
- https://docs.axoniq.io/axon-server-reference/v2026.0/rn-as-major-releases/
- https://docs.kurrent.io/server/v25.0/quick-start/whatsnew
- https://docs.spring.io/spring-modulith/reference/events.html
- https://egon.io/
- https://event-driven-io.github.io/emmett/
- https://eventmodelers.ai/
- https://eventmodeling.org/resources/
- https://eventsourcing.readthedocs.io/en/stable/topics/dcb.html
- https://eventuous.dev/
- https://evidentstack-website.pages.dev/blog/event-modeling-explained
- https://fast-endpoints.com/
- https://github.com/Eventuous/eventuous
- https://github.com/ImmediatePlatform/Immediate.Handlers
- https://github.com/J-Tech-Japan/Sekiban
- https://github.com/JasperFx/wolverine
- https://github.com/LuckyPennySoftware/MediatR/discussions/1123
- https://github.com/RailsEventStore/rails_event_store
- https://github.com/commanded/commanded
- https://github.com/cratis
- https://github.com/event-driven-io/emmett
- https://github.com/jet/equinox
- https://github.com/prooph/event-sourcing/blob/master/README.md
- https://github.com/prooph/event-store
- https://github.com/umadb-io/umadb
- https://github.com/zilverline/sequent
- https://heise.de/-11180592
- https://heise.de/-11283335
- https://jasperfx-ai-skills.pages.dev/skills/critterstack-arch-vertical-slice-fundamentals
- https://jasperfx-critterwatch.pages.dev/libraries/wolverine-critterwatch/
- https://jasperfx-polecat.pages.dev/events/dcb
- https://kurrentdb.kurrent.io/kurrentdb
- https://laravel-news.com/event-sourcing-verbs
- https://martendb.io/events/dcb.html
- https://medium.com/serialized-io/apache-kafka-is-not-for-event-sourcing-81735c3cf5c
- https://mermaid.js.org/syntax/eventmodeling.html
- https://miro.com/marketplace/eventmodeling/
- https://nebulit.de/
- https://occurrent.org/
- https://packagist.org/packages/hirethunk/verbs
- https://prooph-board.com/
- https://sessionize.com/dilger
- https://spring.io/projects/spring-modulith
- https://wolverine.netlify.app/tutorials/vertical-slice-architecture
- https://www.axoniq.io/
- https://www.axoniq.io/blog/axon-server-future-proof-event-store
- https://www.axoniq.io/blog/release-of-axon-framework-5-0
- https://www.businesswire.com/news/home/20260604607217/en/
- https://www.componentsource.com/product/mediatr/licensing
- https://www.cratis.io/
- https://www.cratis.io/chronicle/dynamic-consistency-boundary/
- https://www.cratis.io/scenarios/vertical-slices.md
- https://www.cratis.io/screenplay/
- https://www.cratis.io/screenplay/ecosystem-examples/critter-stack.md
- https://www.cratis.no/
- https://www.eventcatalog.dev/
- https://www.eventfoundation.io/products/eventsourcingdb
- https://www.github.com/message-db/message-db
- https://www.kurrent.io/
- https://www.modellution.com
- https://www.nuget.org/packages/Paramore.Brighter
- https://www.pkgstats.com/pkg:@eventmodelers/agent-modeling-kit
- https://www.qlerify.com/
- https://www.slideshare.net/slideshow/modeldriven-and-lowcode-development-for-eventbased-systems-bobby-calderwood-evident-systems-llc/250323987
- https://yowcon.com/sydney-2023/tags/1182
