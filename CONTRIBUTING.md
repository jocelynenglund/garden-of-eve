# Planting in the Garden of EVE

Suggestions are welcome: open an issue with **Plant a seed** or **Fix a plant**, with a link that backs it up.

## How plants are placed
- **Event modeling bed:** a tool of its own where you draw or edit an event model. Reading someone else's board, or drawing existing code, doesn't count.
- **Vertical slices bed:** builds or hosts slices of a system (handlers, endpoints, generated slices).
- **Event sourcing bed:** stores events, or builds on an event store.
- **Paths:** covers two beds. **Centre:** its own Event Modeling tool that also builds slices and event-sourced code.
- **Over the wall:** neighbouring methods that don't support Event Modeling itself, and things that aren't event stores.
- **Seed packets:** text languages for writing an event model (`packets.json`). A packet isn't a plant; it says which tools it grows in.
- **Marks:** the ring is the licence class, a red apple means DCB in the product itself, a gold spark means AI features.

Facts are checked against the provider's own site, docs or repo before they're planted.

## For pull requests
Data lives in `providers.json` (research), `fixes.py` (hand-set facts; writes `providers-fixed.json`), `families.json` (companies) and `docs-*.json` (docs links) and `packets.json` (notations). Rebuild with `python3 -I fixes.py && (cd page && python3 -I build.py)` and include the rebuilt `page/index.html`.
