# The Garden of EVE

See something missing or misplaced? [Plant a seed](https://github.com/jocelynenglund/garden-of-eve/issues/new/choose) or read [CONTRIBUTING](CONTRIBUTING.md).

A map of the tech providers in the **E**vent modeling · **V**ertical slices · **E**vent sourcing stack, drawn as a round garden seen from above.

Live: https://jocelynenglund.github.io/garden-of-eve/ (GitHub Pages, rebuilt and published by `.github/workflows/pages.yml` on every merge to main). A copy also lives at https://claude.ai/artifact/W29ndqDhti7qnjy7XCcKj6.

## How it's planted
- **Three beds:** Event modeling, Vertical slices, Event sourcing. A provider grows in each bed it covers.
- **Paths:** providers that span two beds stand as trees on the path between them.
- **The centre:** providers with an Event Modeling tool of their own that also build slices and event-sourced code (EM-Studio, prooph board, Cratis).
- **Event modeling bed rule:** a tool of your own where you draw or edit the event model. Reading someone else's board, or drawing existing code, doesn't count.
- **Over the wall:** neighbouring methods that don't support Event Modeling itself, and things that aren't event stores (Kafka).
- **The tent:** Event Book, a personal project, camping on the hedge by the Event modeling bed.
- **Not planted:** quiet tools and entries that couldn't be confirmed.
- **Groves:** a company's offerings grow together; hovering one links its siblings with a vine, and its card shows the company tree with E·V·E fruits.
- **Marks:** ring = licence class, red apple = DCB in the product itself, gold spark = AI features.

## Files
| File | What |
|---|---|
| `research.md` | The research write-up (2 Dec 2026) |
| `providers.json` | Raw research data, one entry per provider |
| `fixes.py` | Hand-set facts on top of the research: licence classes, AI and DCB marks, placement, merges, docs links. Writes `providers-fixed.json` |
| `families.json` | Companies and all their offerings, for the company trees |
| `docs-a.json`, `docs-b.json` | Checked links to each provider's docs, per part ("How it's built") |
| `logos/` | Logos, embedded into the page as data URIs |
| `page/wheel.html` | The page template (all CSS and JS inline) |
| `page/build.py` | Injects the data into the template, writes `page/index.html` |
| `page/index.html` | The built page (made by the workflows, not committed) |

## Rebuild
```sh
cd garden-of-eve && python3 -I fixes.py
cd page && python3 -I build.py
# or: npm install && npm run build && npm run check   (check: JS errors, broken images, label overlaps at desktop, dark and phone)
```
A merge to main rebuilds and publishes GitHub Pages; the claude.ai copy is republished by hand from the built `page/index.html`.
