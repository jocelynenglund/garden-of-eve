# Three trees in the middle

The rule for the event modeling bed: a tool of your own where you draw or edit the event model. Reading someone else's board, or drawing the code you already have, doesn't count.

**EM-Studio (Nebulit)** builds onto any stack: the board holds the model, and its build kits have coding agents implement each slice on the stack you pick (Axon, Kurrent, Marten, Node, Python), without an event store of its own.

**prooph board** generates its own: Cody Engine (open source, MIT) turns the board into a TypeScript/React app with an event store (Postgres or in-memory), and the Cody SDK lets you write a generator for any other stack.

**Cratis** builds mostly into its own: Screenplay and Studio for modeling, Arc for slices and Chronicle (MIT) for sourcing, and Stage.Axon (experimental) also renders Screenplay into Java/Spring Boot/Axon. It maintains the eventmodelers.ai build kits that turn EM-Studio boards into Arc + Chronicle. Its DCB is partial: conditional appends guarded by concurrency scopes, without tag-based queries.

**Just outside the middle: the Critter Stack** (now folded into Marten, Wolverine and Polecat) reads models but has no modeling tool of its own: its paid AI Skills import an eventmodelers.ai board export into specs and scaffold the slices, and CritterWatch draws your running system as an event model.
