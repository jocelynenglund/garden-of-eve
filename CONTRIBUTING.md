# Planting in the Garden of EVE

Suggestions are welcome: open an issue with **Plant a seed** or **Fix a plant**, with a link that backs it up.

## How plants are placed
- **Event modeling bed:** a tool of its own where you draw or edit an event model. Reading someone else's board, or drawing existing code, doesn't count.
- **Vertical slices bed:** builds or hosts slices of a system (handlers, endpoints, generated slices).
- **Event sourcing bed:** stores events, or builds on an event store.
- **Paths:** covers two beds. **Centre:** its own Event Modeling tool that also builds slices and event-sourced code.
- **Over the wall:** neighbouring methods that don't support Event Modeling itself, and things that aren't event stores.
- **Seed packets:** text languages for writing an event model (`packets.json`). A packet isn't a plant; it says which tools it grows in.
- **Marks:** the ring is the licence class, a red apple means DCB in the product itself, a gold spark means AI features, and a page means the event model can live as text files in your own repo.

Facts are checked against the provider's own site, docs or repo before they're planted.

## Pull requests are welcome too
You can change the map directly. Each card on the page also has a **Suggest a fix** link that opens an issue with the plant's name filled in.

- **Where the data lives:** `providers.json` (one entry per tool), `families.json` (companies and their offerings), `packets.json` (notations on the seed-packet shelf), `docs-*.json` (docs links per part) and `fixes.py` (hand-set facts, licence classes and marks; it writes `providers-fixed.json`).
- **Every fact needs a source** from the provider's own site, docs or repository. Add the link to the entry's `sources`.
- **Don't commit build output:** `providers-fixed.json` and `page/index.html` are built by the workflows. To preview locally: `python3 -I fixes.py && (cd page && python3 -I build.py)`, then open `page/index.html`.
- **The check runs on every pull request:** it builds the page and looks for JS errors, broken images, overlapping labels and sideways scroll at desktop, dark and phone sizes (`npm ci && npm run check`, Google Chrome needed locally).
- **After merge** the page is rebuilt and published to GitHub Pages.
