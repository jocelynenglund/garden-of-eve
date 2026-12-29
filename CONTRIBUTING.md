# Planting in the Garden of EVE

The garden is a community map. Anyone can suggest a change, and maintainers of the tools on it are especially welcome to keep their own plant up to date.

> The gardener tends this in their free time, so replies to issues and pull requests may be slow. Thanks for your patience.

## Three ways to help
1. **Open an issue:** [Plant a seed](https://github.com/jocelynenglund/garden-of-eve/issues/new?template=plant-a-seed.yml) for a missing tool, [Add a seed packet](https://github.com/jocelynenglund/garden-of-eve/issues/new?template=add-a-seed-packet.yml) for a missing notation, or **Fix a plant** for something wrong. Every card on the page has a *Suggest a fix* link with the name filled in.
2. **Edit a plant on GitHub:** every card also has *Edit this plant on GitHub*, which opens its file in GitHub's editor. Change it, then *Propose changes*: GitHub makes the pull request for you.
3. **Send a pull request** from your own clone (see "Build and check" below).

## Is this your tool?
Your plant is one file, `plants/<your-tool>.json`. Keep it current: what it does, its status and version, its licence, its DCB and AI marks, whether the event model lives in the repo, and links to your docs. Add the people to follow (you, your team), how to reach you, and where your news lands (blog, releases, LinkedIn page): they show on your card. Point `sources` at your own site, docs or repo for each claim; that's what the gardener checks. Logos go in `logos/`, named like the plant's file (`logos/<your-tool>.png`). If your company has several offerings, `families.json` holds the company tree (each card has an *Edit this tree on GitHub* link): one line per offering, with `n` (its name), `parts` (which of `modeling`, `slices`, `sourcing` it covers; these are its E·V·E fruits), `note` (one short line) and, when it's planted on the map, `planted` (the plant's exact `name`). Offerings without `planted` show as *not on the map*.

When you've gone over every field, add `"maintainer_checked": {"who": "your name or GitHub handle", "date": "YYYY-MM-DD"}` in the same pull request. Your card then carries the green **Grower's label ✓** instead of the gardener's wooden one. Say in the pull request how you're connected to the tool (a maintainer listed in its repo or on its site), so the gardener can see it's you.

Where your plant grows (bed, path or centre) follows the rules below, the same for everyone. If you think it's in the wrong place, say why in the pull request.

## How plants are placed
- **Event modeling bed:** a tool of its own where you draw or edit an event model. Reading someone else's board, or drawing existing code, doesn't count.
- **Vertical slices bed:** builds or hosts slices of a system (handlers, endpoints, generated slices).
- **Event sourcing bed:** stores events, or builds on an event store.
- **Mixed bed:** covers two beds (a tree, standing where they meet). **Centre:** its own Event Modeling tool that also builds slices and event-sourced code.
- **Over the wall** (`"placement": "over-the-wall"`): neighbouring methods that don't support Event Modeling itself, and things that aren't event stores.
- **Not planted** (`"placement": "not-planted"`): quiet tools and entries that couldn't be confirmed. They stay in the data but aren't shown.
- **Seed packets** (`packets/`): text languages for writing an event model. A packet isn't a plant; `grows_in` names the plants it grows in. A packet lights up under the garden's filters on its own facts: `dcb: {"mark": true, "text": "…"}` only when the notation itself can write down DCB (tags, consistency boundaries), `ai`, and its licence; languages and databases go through the plants it grows in.

## A plant's fields
Start from `plants/_template.json` (files starting with `_` are skipped).

| Field | What to put there |
|---|---|
| `name` | The tool's name as people know it |
| `beds` | One to three of `modeling`, `slices`, `sourcing` |
| `placement` | `garden` (usually), `over-the-wall` or `not-planted`; `tent` and `hammock` are the gardener's own projects, camping outside |
| `what` | One or two plain sentences |
| `url` | The tool's own web address |
| `maintainer`, `family` | Who makes it; `family` shows as "by …" and grows a grove when `families.json` lists that company |
| `ecosystem`, `status` | Languages and platforms; activity and the latest version with its date |
| `licence` | `class` is one of `open` (open source), `free` (free to use), `source` (source-available), `mixed` (open core or dual), `paid`, `none` (no licence yet); `text` says it in words; `unconfirmed: true` draws a dashed ring |
| `dcb` | `mark: true` for DCB in the product itself (the red apple); `text` says how |
| `ai` | Empty, or what its AI features are |
| `ai_kind` | With `ai`: `built-in` (the product itself uses AI: filled spark), `agents` (works with your AI agent: MCP server, skills, plugins; outlined spark) or `both` |
| `event_model_in_repo` | Empty, or how the event model lives as text files in your repo ("Yes: …" or "Partly: …") |
| `docs` | Links per part: `modeling`, `slices`, `sourcing`, `dcb` (https only) |
| `sources` | Links that back up the facts, from the provider's own site, docs or repo |
| `logo` | `logos/<file>.png` (or .jpg, .gif, .webp), or empty |
| `researched` | The date the gardener last checked the plant against its sources; it shows as the *Gardener's label* |
| `maintainer_checked` | `{"who", "date"}`: the tool's maintainer has checked every field. Shows as the green *Grower's label ✓*. Only the maintainer sets it; anyone else changing a checked plant removes it |
| `languages`, `storage` | What it grows in underground: the languages you write your app in, and the databases it keeps events in, from the word lists in `tools/validate.py`. A database reached through an adapter is `{"via": "JPA", "db": ["PostgreSQL"]}`. Event stores set `"is_store": true` |
| `people` | People to follow for this tool, **opt-in only**: `{"name", "role", "url"}`, where `url` is a public profile (LinkedIn, GitHub, a homepage). Add yourself, or someone who has agreed to be listed; the gardener never adds people on their own |
| `contact` | How to reach them for more info: `{"label", "url"}`, such as a contact page, Discord, Slack, GitHub Discussions or a `mailto:` the provider publishes |
| `news` | Where to follow the latest news and updates: `{"label", "url"}`, such as a blog, changelog, releases, newsletter or LinkedIn page |

## A seed packet's fields
Start from `packets/_template.json`. A packet is a text notation for an event model; it stands on the seed rack and, with `in_the_garden`, also in the garden. Maintainers of a notation are welcome to keep their packet current, the same way as a plant.

| Field | What to put there |
|---|---|
| `name`, `short_name` | The notation's name; `short_name` is what fits on the packet (optional) |
| `format` | Markdown, YAML, JSON, XML, HCL, or Own DSL |
| `what` | One or two plain sentences: what you write in it, and what reads or draws it |
| `maintainer`, `status` | Who makes it; its version and date, or how active it is |
| `licence` | As for a plant: `class`, `text`, `unconfirmed` |
| `turns_into_code` | `true` when something generates code from it |
| `dcb` | `{"mark": true, "text": "how"}` only when the notation itself can write down DCB (tags, consistency boundaries) |
| `ai` | Empty, or what its AI features are |
| `ai_kind` | With `ai`: `built-in`, `agents` or `both`, as for plants |
| `grows_in` | The exact names of plants that read or write it |
| `by_the_tent`, `in_the_garden` | The gardener's own packet stands by the tent; `in_the_garden: true` also places it in the Event modeling bed |
| `docs` | Links (`label`, `url`): spec, site, repo, playground |
| `people`, `contact`, `news` | As for a plant; people are opt-in only |

## The gardener's notebook
The notebook tab holds an explainer for each part of the stack, one Markdown file each in `notebook/chapters/` (`event-modeling.md`, `vertical-slices.md`, `event-sourcing.md`): a `# Title` line, then paragraphs. `## Headings`, `- ` lists, `**bold**`, `*italic*`, `` `code` ``, ``` code blocks and `[links](https://…)` work; HTML doesn't. Every page has *Edit this page on GitHub*.

## Build and check
```sh
python3 -I tools/validate.py     # checks the data and says what to fix, in plain words
python3 -I page/build.py         # writes page/index.html; open it in a browser
npm ci && npm run check          # the page in Chrome at desktop, dark and phone sizes
npm run layout                   # only if labels overlap after planting: finds a clean arrangement, then build again
```
The same checks run on every pull request. Don't commit `page/index.html`: it is built after merge and published to GitHub Pages.
