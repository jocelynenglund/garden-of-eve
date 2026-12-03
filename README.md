# The Garden of EVE

See something missing or misplaced? [Plant a seed](https://github.com/jocelynenglund/garden-of-eve/issues/new?template=plant-a-seed.yml) for a tool, [add a seed packet](https://github.com/jocelynenglund/garden-of-eve/issues/new?template=add-a-seed-packet.yml) for a notation, or read [CONTRIBUTING](CONTRIBUTING.md).

A map of the tech providers in the **E**vent modeling · **V**ertical slices · **E**vent sourcing stack, drawn as a round garden seen from above.

Live: https://jocelynenglund.github.io/garden-of-eve/ (GitHub Pages, rebuilt and published by `.github/workflows/pages.yml` on every merge to main). A copy also lives at https://claude.ai/artifact/W29ndqDhti7qnjy7XCcKj6.

## How it's planted
- **Three beds:** Event modeling, Vertical slices, Event sourcing. A provider grows in each bed it covers.
- **Paths:** providers that span two beds stand as trees on the path between them.
- **The centre:** providers with an Event Modeling tool of their own that also build slices and event-sourced code (EM-Studio, prooph board, Cratis).
- **Event modeling bed rule:** a tool of your own where you draw or edit the event model. Reading someone else's board, or drawing existing code, doesn't count.
- **Over the wall:** neighbouring methods that don't support Event Modeling itself, and things that aren't event stores (Kafka).
- **The tent and the hammock:** the gardener's own projects camp outside the garden: Event Book in the tent, the EVE template in a hammock beside it, and the model.md seed packet by the tent.
- **Not planted:** quiet tools and entries that couldn't be confirmed.
- **Groves:** a company's offerings grow together; hovering one links its siblings with a vine, and its card shows the company tree with E·V·E fruits.
- **Marks:** ring = licence class, red apple = DCB in the product itself, gold spark = AI features, page = the event model can live as text files in your repo.
- **Underground:** roots run from each plant to the languages you write your app in, sometimes through an adapter (JPA, Marten…), and into the databases it keeps events in. Hover a plant to trace its roots; pick a stone to filter the garden.
- **The seed rack:** text notations for writing an event model (model.md, Emlang, EM HCL…) stand as seed packets in a wooden rack under the soil; hover one to read its back, click it for its card. A packet grows in the tools that read it.
- **Build your EVE stack:** the binder spine under the side panel opens a binder with three strips (Event modeling, Vertical slices, Event sourcing). Flip or search to your tools, then download a card image or copy the text and link to share with #evestack. A `?stack=` link opens the garden with that stack lit. A tool not in the garden can be typed by hand: it goes on the card, and the link then opens the plain garden. Nothing is stored.
- **Installable:** the garden is a web app with its own icon. Browsers that allow it show an Install button by the Night garden switch (on iPhone: Share → Add to Home Screen), and it opens offline from its last visit.
- **The gardener's notebook:** a second tab with index tabs: an explainer for each part of the stack (Event modeling, Vertical slices, Event sourcing, with small code samples, `notebook/chapters/`), the gardener's notes (Markdown files in `notebook/`, each editable on GitHub) and the plants not planted.
- **Plant labels:** every card carries the gardener's wooden label (researched from the provider's own site and docs, with the date) or, once the tool's maintainer has checked every field, the green Grower's label ✓. Maintainers: see [Is this your tool?](CONTRIBUTING.md#is-this-your-tool).

## Files
| Where | What |
|---|---|
| `plants/<tool>.json` | One file per plant: everything the map says about it, with its sources. `plants/_template.json` is a blank one |
| `notebook/NN-<note>.md` | One file per gardener's note, in the notebook tab |
| `notebook/chapters/<part>.md` | The notebook's explainer tabs: `event-modeling`, `vertical-slices`, `event-sourcing` (Markdown: `##` headings, `- ` lists, `*italic*`, code in ``` blocks) |
| `packets/<notation>.json` | One file per seed packet (a text notation for event models) |
| `families.json` | Companies and all their offerings, for the groves and company trees |
| `logos/<tool>.png` | Logos, named after the plant's file |
| `page/wheel.html` | The page template (all CSS and JS inline) |
| `page/build.py` | Checks the data, injects it into the template, writes `page/index.html` (not committed) |
| `tools/validate.py` | Checks every plant, packet and family and says what to fix |
| `tools/check.mjs` | Opens the built page in Chrome: JS errors, broken images, overlapping labels, sideways scroll at desktop, dark and phone |
| `research/` | The original research and review notes (history; not read by the build) |

## Build and check
```sh
python3 -I tools/validate.py     # the data, in plain words
python3 -I page/build.py         # writes page/index.html; open it in a browser
npm install && npm run check     # the page in Chrome (needs Google Chrome)
```
A merge to main rebuilds and publishes GitHub Pages; the claude.ai copy is republished by hand from the built `page/index.html`.

The garden is tended in free time, so replies to issues and pull requests may be slow. Thanks for your patience.
