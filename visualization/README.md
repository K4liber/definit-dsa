# DefinIT - Data Structures and Algorithms — Visualization

Visualization of the Data Structures and Algorithms definitions.

## Prerequisites

- Node.js (recommended: Node 18+)
- npm

## Install

From the repo root:

1. Go to the visualization folder:
   - `cd visualization`

2. Install dependencies:
   - `npm install`

## Generate graph data

Generate `public/defs.json` from the markdown database:

- `npm run gen:data`

This reads:
- `../src/definit_db/data_md/index.md`
- `../src/definit_db/data_md/definitions/**/*.md`

and writes:
- `visualization/public/defs.json`

If generation fails with a cycle error, it usually means dependency extraction is too permissive (e.g. self-references or non-definition links were interpreted as dependencies). See **Troubleshooting** below.

## Run the dev server

Start the app:

- `npm run dev`

Open the URL printed by Vite (typically `http://localhost:5173`).

## Filter URL parameters

The app uses React Router. All filtering options are reflected in the URL query
string, so a specific filtered view can be shared as a link. Only values that
differ from the defaults are included; an absent parameter means "use the
default".

| Parameter  | Meaning                                   | Values         | Default |
| ---------- | ----------------------------------------- | -------------- | ------- |
| `ref`      | Include prerequisites                     | `1`/`0`        | `1`     |
| `groups`   | Selected group ids                        | comma-separated | default group |
| `defs`     | Extra definition ids in the track         | comma-separated | (empty) |
| `levels`   | Recent levels to keep, including Focus    | integer >= 0   | `3`     |
| `learned`  | Show learned definitions                  | `1`/`0`        | `1`     |
| `ready`    | Show ready-to-learn definitions           | `1`/`0`        | `1`     |
| `preready` | Show pre-ready definitions                | `1`/`0`        | `0`     |
| `notready` | Show not-ready definitions                | `1`/`0`        | `0`     |
| `sel`      | Selected (routed) definition id            | `<field>/<name>` | (auto) |

**Filters → Visualization → Recent levels to keep** counts back from the next
ready definition selected by **Focus**, not the definition you are viewing.
At level 10, `levels=3` keeps levels 8–10 separate and groups completed levels
0–7 into a green circle. Its number counts the learned definitions in those
levels. Hover to see how many levels they represent. Clear the field or enter
`0` to group all completed levels. A level is complete only when every
definition in that level of the track is learned, even if some are hidden.
Grouping does not change progress, prerequisites or the list of filtering results.

Group counts show explicit course topics when **Include prerequisites** is off.
By default each count also includes all direct and indirect prerequisites.
Groups can overlap: a shared definition counts once in each group but only once in the combined track.
Together, the expanded groups must cover every definition.

Example: [Bubble sort without prerequisites](https://k4liber.github.io/definit-dsa/?ref=0&groups=&defs=mathematics%2Fbubble_sort&notready=1).

On load, URL parameters take precedence over filters persisted in browser
storage; the resolved view is then persisted, so it survives closing the
browser. Every filter change updates the URL (without adding history entries).
The "Reset filters" button restores the defaults, removes the filter query
string and clears the stored filters.

## Definition routing (`sel`)

The currently viewed definition is routed through the `sel` query parameter
(e.g. `?sel=computer_science/array`), which works on GitHub Pages since only
the query string is used. Clicking a node in the graph, a dependency link in a
definition or an item in the filtering results pushes a history entry, so
browser back/forward navigates between visited definitions (e.g. from a child
definition back to its parent). App-driven jumps (auto-select next ready,
"Focus" mode) and filter changes only replace the URL, keeping history clean.
A shared `?sel=...` link opens that definition directly without overriding the
recipient's persisted filters; an unknown id falls back to auto-selection.

## Questions instead of "Mark as learned"

Every definition asks one ABCD question instead of showing the "Mark as learned"
button. Answering correctly marks the definition as learned; a wrong answer
flashes a red glow around the whole bottom panel with an "Incorrect, try again"
badge in the style of the green "Learned!" one, and learns nothing. A question
references only predecessor definitions (the acyclic principle), so everything it
mentions has already been learned; references in the question text are clickable,
while options render them as plain text so the whole option stays one click
target. A not-ready definition shows its question with disabled options.

A learned definition shows a "Mark as unlearned" button instead. Activating it
removes only that definition from persisted learned progress, keeps it selected,
and shows its question again. The options are enabled when its prerequisites are
learned and disabled otherwise; other learned definitions are not changed.

Each question is embedded in a `:::question` block at the end of its own
definition's example; see the [format and validation rules](../README.md#generate-markdown-database).
`npm run gen:data` rejects missing or malformed blocks, removes them from the
displayed `node.content`, attaches them as `node.question`, and includes their
references in dependency extraction.

## Build + preview

- `npm run build`
- `npm run preview`

The build reads the graph data from `../docs/defs.json` (imported in
`src/hooks/useAppState.ts`) and outputs the production bundle to
`visualization/dist`.

## Update GitHub Pages (`docs/`)

GitHub Pages serves the repo-root `docs/` folder. To publish a new build:

1. (Only if the definition data changed) regenerate the graph data and refresh
   `docs/defs.json` so the build picks it up:
   - `npm run gen:data`
   - copy `visualization/public/defs.json` to `../docs/defs.json`

2. Build the app (outputs to `visualization/dist`):
   - `npm run build`

3. Replace the contents of `docs/` with the new build, keeping `docs/defs.json`:
   - delete `docs/assets` (removes the previous hashed bundles)
   - copy `dist/index.html` to `docs/index.html`
   - copy `dist/assets` to `docs/assets`

   PowerShell, from the repo root:

   ```powershell
   $dist = 'visualization\dist'
   $docs = 'docs'
   Remove-Item -Recurse -Force "$docs\assets"
   Copy-Item "$dist\index.html" "$docs\index.html" -Force
   Copy-Item -Recurse "$dist\assets" "$docs\assets" -Force
   ```

4. Confirm `docs/index.html` references the new hashed bundle under
   `/definit-dsa/assets/`, then commit and push `docs/`. GitHub Pages will pick
   up the change automatically.

## Tests

Directory `visualization\tests` contains tests of various types.

### Test groups

- **Unit**: verify isolated logic with small scope and minimal setup. In this repo that means pure helpers such as graph logic, storage helpers, and generator utilities.
- **Integration**: render React components or the whole app in `jsdom` and verify user-visible workflows across multiple parts working together.
- **E2E**: run the app in a real browser and verify behavior end to end, including browser-specific behavior that `jsdom` does not reproduce. These tests are currently disabled in CI and need to be fixed before they are re-enabled.
- **Manual**: for scenarios that are mostly about aesthetics, motion, or subjective usability.

### Debug e2e test

`npx playwright test --grep "persists bottom panel" --debug`

## Troubleshooting

### “Cycle detected …” during `npm run gen:data`

The generator enforces DAG constraints. A cycle error usually comes from one of:

- A real cycle in the underlying definition dependencies
- A **false-positive dependency** (most common), e.g. a definition linking to itself or using a generic markdown link that looks like a dependency.

The generator tries to reduce false positives by:

- Ignoring self-dependencies
- Only keeping dependencies that exist in `index.md`

## Bugs to be solved

No bugs, for now :)
