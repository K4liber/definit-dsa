# Definit-DB BOARD

As much as possible, the items should be prioritized in order of importance. We split the items into 4 categories:
- IN PROGRESS: Items that are currently being worked on.
- BACKLOG: Items that are planned to be implemented in the future.
- DONE: Items that have been completed.
- ABANDONED: Items that are no longer being pursued, but are kept for historical purposes.

Each item should have a title, a description, and a list of tasks to be completed. The tasks should be checkboxes that can be checked off as they are completed. Each item should also have a category [FEATURE, BUG, DOCS, or OTHER] to indicate the type of work being done. If a task depends on another task, it should be indicated next to the category e.g. [FEATURE, depends on 1].

## IN PROGRESS

### 20. [CONTENT] Create a "LLM-based systems" definition group

- [x] Create a "LLM-based systems" definition group
- [x] Create a list of definitions that are related to LLM-based systems
- [x] Start creating definitions for the "LLM-based systems" group

The list of definitions is tracked in `llm_based_systems_index.md` (108 of 108 created). The definitions live in the `artificial_intelligence` category of the `computer_science` field (`src/definit_db/data/field/computer_science/definitions/artificial_intelligence/`), and the category `index.py` is the content of the group (`src/definit_db/data/group.py`).

## BACKLOG

### 8. [FEATURE] Create a json serializer compatible with the definit-visualization package

- [ ] Remove the JS-based serializer.
- [ ] Create a Python-based serializer that outputs a JSON file compatible with the definit-visualization package.

### 11. [FEATURE] Handling multiple definition sources/databases

### 10. [FEATURE] Limit number of nodes on visualization to 200

Add a pop-up window whenever filtering allows more than 200 nodes.

Figure out conditions for limiting the number of nodes displayed.

We could go for 200 most low-level (according to topological sorting) definitions after filters are applied. Then we could "cut-off" the already-learned definitions.

### 7. [FEATURE] Asking question instead of "Mark as learned"

## DONE

### 22. [BUG] References are missing

In a lot of definitions, there are references to other definitions that are not included in the definition content. We should add those missing references to the definition content. For example, if in a definition content there is a reference to the definition "element", we should add a reference to the definition "element" in the definition content. We should not omit any references. The 31 reported examples are kept in `missing-references.md`.

If we miss a definition for something that deserve to be a definition, we should create a new definition for that and add the reference.

- [x] All 31 reported references are linked. `element` (alias of `item`), `number`, `sequence`, `integer`, `randomness` and `efficiency` already existed; the other 17 targets had no definition and got one.
- [x] 19 new definitions in `mathematics` (the 17 missing concepts plus `constant` and `term`, which three of them build on): `order`, `symbol`, `output`, `variation`, `constant`, `mathematical constant`, `digit`, `exponent`, `coefficient`, `scale`, `angle`, `perpendicular`, `cosine`, `call`, `condition`, `term`, `resources`, `constant factor`, `lower-order term`.
- [x] `efficiency` sat above `complexity` (it referenced time and space complexity), so `complexity -> efficiency` would have been a cycle. `efficiency` is now defined only in terms of `resources`, and time and space complexity reference it from above.
- [x] The whole database was scanned for unlinked mentions of definition names, aliases and plural forms: 1,064 references added (4,757 → 5,821 links, 2,348 → 2,971 edges, still acyclic), including 167 more mentions of "model" in the "LLM-based systems" group.
- [x] What is still plain text is deliberate: a different sense of the word (verb "set", "means", phone "number", "base model"), a higher-level definition that would create a cycle (e.g. "parent" in `tree`) or a computer_science definition used by a mathematics one (e.g. "key" in `binary search tree`).
- [x] Tests updated: mathematics index has 271 definitions, the "Data Structures and Algorithms" group 399, DAG level histogram regenerated.

### 21. [CONTENT] Add duplicated references

If in a definition content there are multiple references to the same definition, we should add duplicated references to the definition content. For example, if in a definition content there are 3 references to the definition "element", we should add 3 duplicated references to the definition content. We should not ommit any references, even if they are duplicated. This will allow us to easier modify the definition content in the future, without having to worry about missing any references.

- [x] Every mention of a definition that the content already references is a reference: all occurrences are linked, in the body and in the example, including plural, capitalised and alias forms (e.g. "nodes", "Node", "elements").
- [x] A mention stays plain text when it is only part of something else: inline code, a longer definition name that is not referenced itself ("model" in "language model", "NP" in "NP-Hard") or the definition's own name ("algorithm" in "Kahn's Algorithm", "hash" in "hash function" inside the definition of hash function).
- [x] 1,812 references added in 398 definitions (2,945 → 4,757 links). No new edges: the reference graph still has 2,348 edges, so there are no cycles and the DAG levels are unchanged.
- [x] `prompt/review_definitions.md` (step 5) asks for a reference on every mention instead of only the first one.

### 15. [FEATURE] Update "Progress" button to show a progress bar

"Progress" button should show a progress bar indicating the percentage of definitions in each state out of all currently filtered definitions. We should have three colors, the same as the colors used in the visualization for the three states: learned, ready-to-learn, and not-ready. So starting from left, the "Progress" button should be dark green, dark yellow, dark grey and black. The width of each color should be proportional to the number of definitions in that state out of all currently filtered definitions. The progress bar should be updated whenever the user changes the filters or marks a definition as learned.

- [x] The "Progress" button shows a segmented bar: from the left, learned, ready-to-learn, pre-ready and not-ready. Each segment is as wide as its share of the definitions and uses a dark variant of the color of its nodes (dark green, dark yellow, dark grey, black). Hovering the button lists the count and percentage of every state.
- [x] The bar shows the learning track (groups, definitions and references), like the Progress tab: it updates when the track filters change or a definition is marked as learned, and it is not affected by the visualization checkboxes. An empty track shows the plain button.
- [x] Tests: unit tests of `computeStateShares` (`visualization/tests/unit/graph.test.ts`), integration tests of the bar (`visualization/tests/integration/app.test.tsx`), an e2e test of the rendered segments (`visualization/tests/e2e/app.spec.ts`) and manual test scenario #16.

### 19. [FEATURE] Add a script for generating a top-bottom DAG visualization for a specific definition and its dependencies 

### 18. [FEATURE] Analyze all words in the definitions that are not definitions

- [x] Create a collection of all words that are not definitions. It should be in a form of a script that takes the database as an input. The collection should be insesitive to the case and should not include any punctuation. Maybe there is some API available to convert words to their base form. The collection should be sorted alphabetically and should not contain any duplicates. This will be a "base" collection of words that are not definitions. We should also count the number of occurrences of each word in the definitions and create a list of the most common words that are not definitions.
- [x] Can any of the words in the "base" collection be definitions? If so, we should create a new definition for that word and add it to the database.

Implementation: `src/definit_db/analyze_words.py` (`cd src && uv run python -m definit_db.analyze_words --output ../docs/word_analysis.md`). Lemmatization is offline (plural-only heuristics + irregular plural forms), no external API. Words matching any definition name or alias are excluded. The analysis identified `parent` (21 occurrences in 11 definitions) and `child` (103 occurrences in 28 definitions) as missing tree-family definitions — added `mathematics/definitions/tree/parent.py` and `child.py`, registered in the field index and counted in `test/test_index.py`.

### 14. [BUG] Definition content locked into previous scroll

When marking as learned, the scroll position of the definition content is locked into the previous scroll position. This is a bug and it cannot be scroll up, one need to switch a tab (e.g. to "Filters" and back) to reset the scroll position. The scroll position should be automatically reset to the top of the definition content when marking as learned or doing any action that starts to display a definition content.

- [x] Fix: `DefinitionTab` resets the scroll of the `.bottomPanelContent` scroll container to the top whenever the displayed definition id changes (covers "Mark as learned" auto-select-next, dependency-link navigation, graph node clicks and filtering-result selection).
- [x] Integration test "resets the definition content scroll position when the displayed definition changes" (`visualization/tests/integration/app.test.tsx`).

### 17. [BUG] Ready-to-learn is wrongly calculated

### 16. [FEATURE] Routing for definitions

We should be able to route to a specific definition by its id. The URL should be updated accordingly when the user navigates to a definition. The URL should be updated to the definition id when the user clicks on a definition in the visualization or in the definition list. Whenever we click "go back" in the browser, we should go back to the previous definition if we were viewing a parent definition and clicked on a child definition. It will allow a smooth navigation between definitions and their parents.

- [x] Route the selected definition through the `sel` query param (`visualization/src/lib/urlParams.ts`: `selectedIdFromSearchParams`, `withSelectedDefinition`; helpers preserve other filter params).
- [x] Clicking a definition in the visualization, a dependency link in the content or an item in the filtering results pushes a history entry (`selectLeaf` → PUSH), so browser back/forward navigates between visited definitions (child ↔ parent).
- [x] Browser back/forward (POP) applies the URL's selection via the `URL_SELECT` reducer action (reconciliation effect in `useAppState.ts` guarded by `useNavigationType()`).
- [x] A shared `?sel=<field>/<name>` link opens that definition directly; a lone `sel` param does not override persisted filters, and an unknown id falls back to auto-selection.
- [x] App-driven jumps (initial auto-select, auto-select next ready after marking learned, Focus mode) and filter changes keep `sel` in sync with `replace` (no history entries); re-clicking the current definition pushes no duplicate entry.
- [x] "Reset progress" clears `sel` from the URL; "Reset filters" keeps it (only the open definition is routed, filters are reset).
- [x] Unit tests for the `sel` helpers, integration tests for routing/back/forward/deep links (`tests/integration/app.test.tsx`), e2e tests for real browser back/forward and shared links (`tests/e2e/app.spec.ts`); README documents the `sel` param.

### 9. [FEATURE, depends on: 13] Introduce React Router

Apply filtering based on URL parameters and query strings. If no parameter is provided, use the default values. This will allow sharing links to specific filtered views. The filtering should be stored in the browser storage so that the user can return to the same filtered view after closing the browser. The "Reset filters" button should reset the filters to the default values, update the URL accordingly and clear the browser storage. Every time the user changes the filters, the URL should be updated accordingly. All the filtering options should be reflected in the URL parameters and query strings.

- [x] Introduce React Router (`BrowserRouter` in `main.tsx`, query string only, so it works on GitHub Pages without a `404.html` fallback).
- [x] Encode all filter options as query params, omitting values equal to the defaults (`ref`, `groups`, `defs`, `learned`, `ready`, `preready`, `notready` in `visualization/src/lib/urlParams.ts`).
- [x] Apply filters from the URL on load; URL params take precedence over stored filters.
- [x] Persist the active filters to browser storage on every change (and on load), so the view survives closing the browser.
- [x] Update the URL (via `replace`, no history entries) on every filter change.
- [x] "Reset filters" restores defaults, clears the query string and clears the stored filters.

### 13. [FEATURE, depends on: 12] Simplify filtering

We created two different types of filtering:
- [x] Track filtering. This is going to filter the definitions that we want to learn in the current "track".
- [x] Visualization filtering. This is going to filter the definitions that we want to visualize in the graph. It filters on top of the track filtering, so that we can visualize only a subset of the definitions that we want to learn in the current track.

"Track" filtering has only 3 options:
- [x] "Include references" (boolean, default: false) — include the definitions referenced by the track definitions (the more basic, low-level definitions to learn first), transitively
- [x] "Groups" (list of groups, default: "Data Structures and Algorithms" group)
- [x] "Definitions" (list of definitions, default: empty list)

"Visualization" filtering has 4 checkboxes:
- [x] Show learned definitions
- [x] Show ready-to-learn definitions
- [x] Show pre-ready definitions
- [x] Show not-ready definitions

At the end we made sure that we did:
- [x] Update the visualization package to use the new filtering options.
- [x] Add a button "Reset filters" to reset the filters to the default values.
- [x] "Search definition by id/title" is a multiple select input and the search takes into account the aliases.

### 12. [FEATURE] Add a new group

- [x] Create a "Data Structures and Algorithms" definition group with all the so far created definitions in it. Generate the json database with this new group included.

### 2. [FEATURE] Add definition aliases

- [x] Create a aliases_index.md listing all definitions. Each line should be "- [ ] <definition name>" where checkbox indicates if we created aliases for that definition or not. The list should be sorted alphabetically.
- [x] Use the aliases_index.md to track the current progress of adding aliases. Take next 10 definitions from the list that are not checked and propose aliases for them. Propose aliases for definitions that have a common name (e.g. "DFS" for "Depth-First Search", "BFS" for "Breadth-First Search", "element" for "item", "grid" for "matrix", etc.) Ask [HUMAN] to review and approve the proposed aliases. Once approved, add the aliases to the definitions and mark them as done in the aliases_index.md. If there are no alias added for a defintion, mark it as well, not all definitions have aliases, but we should try to add them for as many as possible.
- [x] Add aliases in the UI. Under the Definition tab, under the definition name, we have a key (field/defintion_name) html element. Instead of this element, we should have an element displaying: "field: xxx, aliases: x, y, z ...".

### 5. [FEATURE] Remove categories from definitions

- [x] Update the definitions and python scripts
- [x] Update the visualization package to not use categories anymore

### 4. Review all definitions

- [x] Create a `review_definition.md` instruction file for how to review a definition
- [x] Check if they are accurate, complete and have all possible references to other definitions
- [x] Read them all for the final time on the app

### 6. Fix slow `get_dag` in the `definit` library (upstream)

`DatabaseMd.get_dag` / `_update_dag_in_place` (in `definit/db/md.py`) is the root cause of the
slow `test_generate_and_load` test (minutes instead of seconds). It is not a cycle.

Two compounding flaws make the cost proportional to the number of directed walks counted with
link multiplicity, instead of `O(V + E)`:

- It keeps **no visited set**, so a shared subtree is re-expanded every time it is reached.
- It iterates **every regex link match, including duplicate links** in the same definition, and
  recurses per occurrence. Duplicate references (e.g. examples re-linking `tree`/`node`/`leaf`)
  add no new edge but multiply the work up the dependency chain.

Measured impact: walk count grew from ~35.5k (unique edges) to ~2.56M with duplicate links
(72x), driven entirely by the example sections.

Proper fix (in the `definit` library):

- [ ] Add a `visited: set[DefinitionKey]` guard to `_update_dag_in_place` so each subtree is
      expanded once, and/or deduplicate the child links before recursing.
- [ ] Optionally cache the parsed child references per definition instead of re-running
      `re.findall` + `Definition` construction on every visit.
- [ ] This makes `get_dag` linear (`O(V + E)`) regardless of how many times a term is referenced.

### 1. Add DSA definitions found during doing LeetCode exercises

- [x] Two Pointers Technique
- [x] palindrome
- [x] subsequence
- [x] subarray
- [x] random/randomness
- [x] Sliding Window Technique
- [x] index
- [x] transposing (matrix)
- [x] hash set
- [x] infinity
- [x] isomorphic (string)
- [x] bijection
- [x] isomorphism
- [x] anagram
- [x] interval
- [x] merge
- [x] Reverse Polish notation
- [x] Floyd's Tortoise and Hare algorithm
- [x] in-place
- [x] Head-insertion (or pre-pending)
- [x] partition
- [x] LRU cache
- [x] symmetry
- [x] preorder/inorder/postorder traversal
- [x] lowest common ancestor
- [x] deep copy
- [x] Kahn's Algorithm (https://www.geeksforgeeks.org/dsa/topological-sorting-indegree-based-solution/)
- [x] bidirectional BFS
- [x] trie
- [x] Backtracking
- [x] bitmask
- [x] height-balanced binary search tree
- [x] quadtree
- [x] Kadane's algorithm
- [x] peak
- [x] median
- [x] Hamming weight
- [x] commutative operation
- [x] XOR swap algorithm
- [x] Patience sorting
- [x] bisect
- [x] Levenshtein distance
- [x] 1D DP
- [x] Multidimensional DP

## ABANDONED

### 3. [FEATURE] New definitions

- [ ] unix-style file system (does it belong here? It seems more related to file systems and OS concepts)
- [ ] simplified canonical path (does it belong here? It seems more related to file systems and OS concepts)

Abandoned because those will wait until a whole new module is created.
