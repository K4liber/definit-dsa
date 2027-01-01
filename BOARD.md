# Definit-DB BOARD

As much as possible, the items should be prioritized in order of importance. We split the items into 4 categories:
- IN PROGRESS: Items that are currently being worked on.
- BACKLOG: Items that are planned to be implemented in the future.
- DONE: Items that have been completed.
- ABANDONED: Items that are no longer being pursued, but are kept for historical purposes.

Each item should have a title, a description, and a list of tasks to be completed. The tasks should be checkboxes that can be checked off as they are completed. Each item should also have a category [FEATURE, BUG, DOCS, or OTHER] to indicate the type of work being done. If a task depends on another task, it should be indicated next to the category e.g. [FEATURE, depends on 1].

## IN PROGRESS

## BACKLOG

### 25. [FEATURE] The inner circle with number of definitions can have different states

We should enable to have different states for the inner circle, not only learned definitions. And then we should have a circle graph that shows the proportion of definitions in each state. For example, if 25 definitions are ready-to-learn, 75 defintions lerned in the inner circle levels, then the inner circle should be divided into 4 segments: 25% ready-to-learn, 75% learned, 0% pre-ready, and 0% not-ready. The colors of the segments should be the same as the colors used in the visualization for the three states: learned, ready-to-learn, and not-ready. The number in the circle should show the total number of definitions in all states.

### 8. [FEATURE] Create a json serializer compatible with the definit-visualization package

- [ ] Remove the JS-based serializer.
- [ ] Create a Python-based serializer that outputs a JSON file compatible with the definit-visualization package.

### 11. [FEATURE] Handling multiple definition sources/databases

### 10. [FEATURE] Limit number of nodes on visualization to 200

Add a pop-up window whenever filtering allows more than 200 nodes.

Figure out conditions for limiting the number of nodes displayed.

We could go for 200 most low-level (according to topological sorting) definitions after filters are applied. Then we could "cut-off" the already-learned definitions.

## DONE

### 24. [FEATURE] Flatten definition module directories

Move every definition module directly into its field package, for example `src/definit_db/data/field/mathematics/avl_tree.py`. Remove the `definitions/` directory and all category/group subdirectories without changing definition IDs, content, references, groups, or serialized output.

- [x] Move all definition modules directly into `field/mathematics/` and `field/computer_science/`.
- [x] Remove nested packages and empty obsolete modules, keeping the AI group ordering in `field/computer_science/index.py`.
- [x] Update imports, indexes, tests, and contributor documentation.
- [x] Add a structure regression test and verify definition/group equivalence, tests, Ruff, and import contracts.
- [x] Review and merge the flattening PR.

### 7. [FEATURE] Asking question instead of "Mark as learned"

- [x] Instead of "Mark as learned", a ready definition that has a question shows one ABCD question (four options A-D). Answering correctly marks the definition as learned (the usual green celebration); a wrong answer flashes a red glow around the whole bottom panel with an "Incorrect, try again" badge in the style of the green "Learned!" one, and learns nothing.
- [x] A question follows the acyclic principle: it may reference only definitions that are predecessors (transitive prerequisites) of its own definition, computed from the explanation and example with the question block removed, so the learner has already learned everything the question mentions. Enforced by `test/test_questions.py`, which also checks the ABCD shape (four distinct options, a valid correct index) and full coverage of all definitions.
- [x] Each question lives in a strict `:::question` block at the end of its own definition's example. Serialization and `parseQuestion` in `visualization/scripts/gen-data.mjs` reject missing or malformed blocks; the generator strips the block from displayed content, attaches it as `node.question`, and includes its references in dependency extraction.
- [x] Every definition has exactly one embedded question; a not-ready definition shows its question with disabled options.
- [x] Option buttons render references as plain text: a link inside a button would be a nested interactive element and would navigate away instead of answering when clicked. References in the question text stay clickable.
- [x] Tests: parser, malformed-block, coverage and predecessor tests in `test/test_questions.py`, unit tests of `parseQuestion` and of question attachment (`visualization/tests/unit/gen-data.test.ts`), integration tests of the question flow (`visualization/tests/integration/app.test.tsx`), an e2e test and a manual test scenario.
- [x] Review the experience and extend the questions to all definitions.

### 20. [CONTENT] Create a "LLM-based systems" definition group

- [x] Create a "LLM-based systems" definition group
- [x] Create a list of definitions that are related to LLM-based systems
- [x] Start creating definitions for the "LLM-based systems" group

The list of definitions is tracked in `llm_based_systems_index.md` (108 of 108 created). The definitions live in the `artificial_intelligence` category of the `computer_science` field (`src/definit_db/data/field/computer_science/definitions/artificial_intelligence/`), and the category `index.py` is the content of the group (`src/definit_db/data/group.py`).

- [x] Glance review of the definitions

### 23. [FEATURE] Create script for automated finding of missing references

It should take each definition and create all wording combinations that are equivalent to the definition name or any of its aliases. Then it should search for those combinations in all definitions and check if they are linked to the definition. If not, it should add them to a list of missing references. The script should output a report of all missing references.

- [x] `cd src && uv run python -m definit_db.find_missing_references [--linkable] [--format report|list] [--context N] [--output PATH]` (`src/definit_db/find_missing_references.py`). It reads the definitions directly, so the database does not have to be generated first.
- [x] For every definition it builds all wordings that are equivalent to its name or to one of its aliases: any capitalisation (an acronym keeps its case, so "and" is not a wording of `AND`), singular and plural including irregular plurals, and words joined by spaces, hyphens, underscores or nothing ("first in first out", "first-in-first-out", "hash map" and "hashmap").
- [x] Every wording that is not a reference to the definition is reported with the text around it, grouped by the definition that mentions it: `source -> target ("wording")`. A wording that names several definitions (`set`) is one entry with all of them.
- [x] The report has two parts: missing references that can be added, and mentions that would create a cycle (a definition has to be redefined before they can be added). `--linkable` keeps only the first part, `--format list` prints one `source -> target` line per missing reference.
- [x] Not reported: inline code, a wording that is part of a longer wording ("model" in "language model"), a wording that is already inside a reference (also inside one to a definition with the same wording, e.g. "rotation" in `[rotation](mathematics/tree_rotation)`), and a name or alias of the definition it is written in.
- [x] The script does not know word senses. It lists 435 mentions today: 393 could be linked but mean something else (verb "sets", "the process of", phone "number", "code point", "P(…)" notation, "before backtracking") and 42 mean something else and would create a cycle as well. Check the context of a mention before adding a reference.
- [x] A reference is never left out because it would create a cycle: the definition it names is redefined instead. The 27 same-sense mentions that were blocked by a cycle were linked by redefining 8 definitions: `parent` and `child` are now relations between nodes and no longer reference `tree` and `root` (so `tree` and `root` reference them); `reflection` is defined across a line, point or plane instead of an axis (so `axis` references it); `interval` no longer calls its endpoints boundaries (so `boundary` and `bound` reference it); `input data` no longer references `information` (so `domain` references it); `pi` is defined only as the ratio of circumference to diameter (so `natural number`, `integer`, `real number` and `mathematical constant` reference it, and `irrational` lists it as an example); `natural number` is defined by counting instead of as a non-negative integer (so `integer` references it); `quadtree` no longer calls its regions quadrants (so `quadrant` references it). Still acyclic (6,001 links, 3,069 edges).
- [x] The field of a definition plays no role (2026-12-20): a `mathematics` definition may reference a `computer_science` one like any other. The 43 genuine mentions (21 definition pairs) are linked, e.g. "key" in `binary search tree` and `B-tree`, "data structure" in `quadtree`, "array" in `big O notation`, "boolean" in `logical operator`, "stack" in `last in first out`. Documented in `prompt/create_new_definitions.md`, `prompt/review_definitions.md` and `.github/copilot-instructions.md`.
- [x] One index instead of one per field: `src/definit_db/data/field/index.py` imports every definition and lists them in `DEFINITIONS` (same order as before). Each field package used to import its whole index from its `__init__.py`, so an import from one field into the other re-entered the index that was being built and failed with a circular `ImportError`. The field packages' `__init__.py` are empty now; a definition imports the modules of the definitions it references, and nothing but the tools imports the index. `get_index()` returns the whole index; the six constants that exist in both fields (`OBJECT`, `SET`, `INTEGER`, `OPERATION`, `COLLECTION`, `VARIABLE`) are imported there as `COMPUTER_SCIENCE_…` and `MATHEMATICS_…`. The import contract is now `DefinitionsDoNotImportTheIndex` (the old one forbade imports between the fields, i.e. the restriction itself), and `test/test_definition_imports.py` checks that no module under `data/field` imports the index, that the imports between definition modules form no cycle, and that a definition of either field imports on its own in a fresh interpreter. The serialized data is unchanged.
- [x] The mentions that a cycle still blocked were linked after redefining 17 `computer_science` definitions so that they no longer reference the definition that mentions them: `collection` (`abstract data type` → "container"), `character` (`primitive data type` → "characters"; `distinctness` → "strings", together with `string` no longer naming a character encoding), `stack` (`last in first out` → "stack"), `hexadecimal code` (`radix` → "hexadecimal"), `lopsided` (`unbalanced binary tree` → "unbalanced"), `assertion` (`division by zero` → "assertion"), `prompt` and `completion` (`context` → "prompt", `prompt` → "completion"), `prompt engineering` and `prompt template` ("prompt design"), `training` and `machine learning model` (`dataset`, `model parameter`, `machine learning` → "model"), `pretrained model` (`pretraining` → "pretrained model"), `language model` and `tokenizer` (`token` → "language model", `tokenization` → "tokenizer"), `role` (`message` → "role"). One exception: `volatile` said "if the machine loses power"; the path `machine` → `processor` → `computer memory` → `disk` → `volatile` cannot be cut without redefining what memory and disk are, so it now says "if the power is cut before you save".
- [x] The part that can be linked was re-checked against the conventions already used in the database (verb forms of the same concept such as `[computes](computation)` and `[Pass](iteration)`, the alias "link" of `edge`, "in terms of" → `term`): 23 more references in 16 definitions ("link" in `linked list` and `circular linked list`, "calls" in `call stack`, `stack memory`, `stack overflow` and `memoization`, "bottom-up" in `merge sort` and `divide and conquer`, "hashes" in `Rabin-Karp`, "passes" in `bubble sort`, "bound" in `red-black tree`, "links" in `bipartite graph`, "computation" in `assertion`, "in terms of" in `chunking`, `mutual exclusivity` and `hybrid search`). Still acyclic: 6,053 links, 3,086 edges, 36 DAG levels.
- [x] First run: 19 references that the earlier passes had missed were added (`square` in `variable` and `quadrant`, `π` in `natural_number`, `exponential` ×3 in `softmax`, "in terms of" → `term` in 3 definitions, `retrieval` in `trie` and `associative_array`, "training text" in `special_token`, bitwise `AND` and `OR` in `bit_manipulation`, `objects` in `deep_learning`, `digits` in `radix`, "the weights" in `open_weight_model`). 3 aliases added so that a referenced name variant is recognized as one: "topological sorting" (`topological_sort`), "tool call" (`tool_calling`), "sub-sequence" (`subsequence`).
- [x] Tests in `test/test_find_missing_references.py` (32), README section "Find missing references".
- [x] Guardrail (2026-12-20): the checker searched only names and aliases with generated plurals, so a plural, a verb form or a short name of a concept was caught only by luck. Every definition now declares the phrases that refer to it: `forms = (...)` below the class line (211 modules, 314 phrases: plurals that occur in the database, verb forms that references already used such as `[computed](mathematics/computation)`, short forms such as `runtime`, `precision`, `binary`). Nothing is derived: a plural that nobody has written yet is declared when it first occurs. Every word of a content that is not a phrase of a definition is an everyday word: the 2,830 of them are in `src/definit_db/data/everyday_words.py` (generated with `everyday_words()` from the contents and the names, aliases and forms); a word that is in neither list is reported as a new word (it is added to the file when it is an ordinary word, and it gets a definition when it is specialized), a reference may use one as a shorthand, and they are not searched for. A wording that means something else in a definition is declared there in `plain_mentions = (...)` (436 mentions in 229 modules: "the process of", verb "sets", "leaves", "means", phone "number", "code point", `P(…)` notation, "for instance"). Four rules are checked by `check()` and enforced by `test/test_reference_guardrail.py`: a reference uses a phrase of its definition or an everyday word; every mention is a reference or a declared plain mention; every word is part of a phrase of a definition or is an everyday word; the declarations are sound. The database passes: 296 references were added (text unchanged), none closed a cycle after eight small redefinitions that removed illustrative mentions (`distinctness` no longer uses strings as its example, `storage` writes its numbers into a document instead of a table, `floating point precision` speaks of a floating-point number instead of a float, `binary representation` says "each such symbol" instead of "each digit", `symbol` shows the word "seven" instead of "111" in binary, `edge` is "a connection between two nodes that may have a direction" instead of "a directed or undirected connection", `probability` draws one ball without "at random", `order` declares "arrangement" as a form). 6,343 links, 3,210 edges, 36 DAG levels.
- [x] No definition word among the everyday words (2026-12-20): `xor`, `llm` and `unsorted` were in the list. Three causes, all removed. The lowercase spelling of an acronym definition is a phrase of it too, so 39 words such as `xor`, `llm` and `cpu` left the list (exception: `and`, `or`, `not`, because the contents write them as ordinary words while `AND`, `OR`, `NOT` are the definitions). A form is declared when it names the concept in another grammatical shape: `called`, `ordered`, `indexing`, `computing`, `allocates`, `hashed`, `planning`, `merged`, `overfit`, `pretrained`, `neighbor`, `labeling`, `prompting`, `constrained`, `transformed`, `rooted`, `weighted`, `cached`, `deallocate`, `operating`, `trains`, `dp` (26 modules, 70 references; `constraint` no longer references `bound`, so `bound` can reference "constrains"), and `backtrack`, `branching`, `cluster`, `undirected`, `distributing`, `partitioned`, `floating-point number`, `free`, `grounded`, `labelling`, `unlabeled`, `linked`, `listed`, `programming`, `ranging`, `reordered`, `resulting`, `tested`, `unordered` (17 modules, 23 references: "unordered" in `set`, "branching" in `nondeterministic Turing machine`, "linked" in `abstract data type`, `linked list` and `circular linked list`, "free block" in `heap overflow`, "tested" in `benchmark`, …). Inflections of a definition word whose mention means something else (`based`, `means`, `measured`, `processed`, `scaling`) were at first left among the everyday words; the next entry corrects that. Two redefinitions so that a real mention could be linked: `backtracking` no longer ends with "follows the search pattern of depth-first search" (so `depth_first_search` references backtracking, backtrack and backtracks four times instead of declaring "backtracking" plain), `float` no longer references `mantissa` and `floating point precision` (so those two reference "floating-point number"). One plain mention added (`result`: "not listed" in a phone book). 371 forms in 222 modules, 346 plain mentions in 241 modules, 2,736 everyday words, 6,431 links, 3,241 edges, 36 DAG levels.
- [x] An inflection of a definition word is never an everyday word (2026-12-21): the user found `scaling` in the list ("we have a SCALE definition … Shouldn't we abandon scaling from everyday words if we have a definition for that?"). I had kept 40 such words as everyday because their mention meant something else. Every inflection (plural, verb form, negation) of the word of a definition is now declared as a form of it, whatever it means in a content: `scaling`, `scaled` (`scale`), `based` (`base` of `radix`), `means`, `meaning`, `meant` (`mean` of `expected value`), `measured`, `measuring` (`measure` of `metric`), `processed`, `processing` (`process`), `limited`, `limiting` (`limit`), `direct` (`directed`), `setting`, `settings`, `unset` (`set`), `passed`, `passing` (`pass` of `iteration`), `floating` (`float`), `reducing` (`reduction`), `shifted`, `shifting` (`shift` of `translation`), `stream`, `streams` (`streaming`), `stacked`, `stacking` (`stack`), `coded`, `coding` (`code`), `decoded` (`decoding`), `mapped` (`map`), `modeled` (`model`), `doubling` (`double`), `tries` (`trie`), `transpose` (`transposing`), `retraining` (`training`), `rebalances` (`balanced binary tree`), `nondeterministic` (`determinism`), `trace` (`tracing`), `symmetric` (`symmetry`), `agentic` (`agent`). 181 of their mentions mean something else and are declared plain ("based on" ×20, "means" ×21, "meaning" ×16, "processed" ×16, "measured" ×11, "direct" ×10, …, "growth or scaling" in `exponential`). Words that are only derived from the word of a definition and are other words stay everyday (`perform`/`performance`, `point`/`pointer`, `work`/`worker`, `contains`/`container`, `express`/`expression`, `combine`/`combination`, `determine`/`determinism`): declaring them would put the checker on ordinary text. A derived word became a form when it names the concept somewhere, which added 33 references in 26 definitions: "retrieved", "retrieves", "retrieve" → `retrieval` (`table`, `lookup table`, `cache`, `set`, `associative array`, `hash table`, `reranking`, `retrieval-augmented generation`), "isomorphic" → `isomorphism` (`isomorphic string` ×3), "divisible" → `divisor` (`criterion`, `prime number`, `sieve of Eratosthenes`, `special case`), "infinite" → `infinity` (`Turing machine`), "solvable" → `solution` (`P`, `polynomial reduction`), "calculate" → `computation` (`recursion` ×2), "reducible" and "computable" (`polynomial reduction`), "conditional" → `condition` (`division by zero`), "nondeterministic" → `determinism` (`NP`, `nondeterministic Turing machine`), "rebalances" → `balanced binary tree` (`AVL tree`), "retraining" → `training` (`retrieval-augmented generation`), "asymptotically" → `asymptotic behavior`, "tokenized" → `tokenizer`, "refers" → `pointer` (`null`, `deep copy`; the 13 other "refers" are the ordinary verb). `storage` says "accessed, read back, or modified later" instead of "retrieved" (161 paths lead from `retrieval` back to `storage`). "retrieve" in `computer` is the ordinary verb and stays plain: as a reference it put the graph at 45 levels because almost every basic definition references `computer`. 434 forms in 238 modules, 505 plain mentions in 285 modules, 2,677 everyday words, 6,464 links, 3,254 edges, 36 DAG levels. Of the 511 definitions, 129 declare forms and plain mentions, 109 only forms, 156 only plain mentions and 117 neither: a definition declares forms only when another content uses an inflected wording of it (127 of the 273 without forms are not referenced at all, the other 146 only by their exact name or an alias), and plain mentions only when its own content uses a phrase of another definition in another sense. Checked with an irregular-form audit, which found `meant`.
- [x] The checker names the definition of an undeclared inflection (2026-12-21): the user asked whether a new definition with a plain "queues" fails the test. It did, but by accident and with a misleading message ("'queues' is a new word"), and adding the word to the everyday words made it pass with the mention never reported. Now `check` recognizes an inflection of the name or an alias of a definition (plural, verb forms, negation, irregular forms) that is not declared and names that definition: a new word ("'queues' … looks like a form of 'queue' (computer_science/queue): declare it in the forms of that definition and reference the mention"), an everyday word (a new rule: "the everyday word 'scaling' looks like a form of 'scale'"), and the plural of a longer name or alias in a content ("'Priority queues' looks like a form of 'priority_queue' that is not declared"). A word that spells like a form and is another word stays everyday (`tried` is the past of "try", not of `trie`). A phrase that runs over the markup of a reference to another definition is a mention now instead of being skipped: that had hidden 14 mentions, which are 14 references to the whole phrase ("hash function" in `hash table`, "weighted graph" in `A*`, `Dijkstra` and `Floyd-Warshall`, "constant factor" in `coefficient`, "max-heap" in `heap sort`, "deterministic Turing machine" in `nondeterministic Turing machine`, "subset sum" in `NP`, "extra space" in `precomputation` and `time vs space trade-off`, "whole numbers" in `primitive data type` and `integer`); a reference to the definition the phrase names still covers it in part ("function [calls](call)"). One plain mention (`recursion`: "a function calling itself"). `radix` is "the base of a positional notation" instead of "a positional number system": that mention of `numeral system` closed a cycle, and `numeral system` needs radix in its own definition. Six tests added (44 in `test/test_find_missing_references.py`). 435 forms in 238 modules, 506 plain mentions in 285 modules, 2,677 everyday words, 6,457 links, 3,259 edges, 36 DAG levels.
- [x] `retrieval` is `context retrieval` now (2026-12-21): the user saw that "retrieve" is a common verb while the definition describes one mechanism of a language-model system, and chose the name `context retrieval` (they asked for "something like 'retrieval technique' of even with some more LLM specific word inside"). A one-word name that is a common verb gave the definition every form of that verb: `retrieved`, `retrieves`, `retrieving` and `retrieve` were forms of `retrieval`, so eight mentions in seven general definitions (`table`, `lookup table`, `cache`, `associative array` ×2, `hash table`, `set`, `trie`) linked the ordinary verb to the language-model definition, and `computer` and `heap tree` had to declare it plain. The module is `retrieval/context_retrieval.py` (constant `CONTEXT_RETRIEVAL`; the group folder keeps its name), without the alias "information retrieval" (it named the general field and no content referenced it) and without forms. Its first sentence is the language-model step itself: "Context retrieval is the step of a language model system that finds the pieces of data that are relevant to a query and gives them to the model in its context, for example with a semantic search over a knowledge base." `reranking`, `retrieval-augmented generation` and `grounding` reference "context retrieval"; the eight general mentions are plain text again, and the five words are everyday words again. `table`, `lookup table`, `cache` and `computer` are back to their committed state. The longest path into `retrieval` came through a general definition, so the retrieval definitions sit at lower DAG levels (histogram regenerated, still 36 levels). 431 forms in 237 modules, 503 plain mentions in 285 modules, 2,682 everyday words, 6,444 links, 3,252 edges. The site opens the first definition (`mathematics/object`) for an unknown `sel`, so an old link to `computer_science/retrieval` lands there.

### 22. [BUG] References are missing

In a lot of definitions, there are references to other definitions that are not included in the definition content. We should add those missing references to the definition content. For example, if in a definition content there is a reference to the definition "element", we should add a reference to the definition "element" in the definition content. We should not omit any references. The 31 reported examples are kept in `missing-references.md`.

If we miss a definition for something that deserve to be a definition, we should create a new definition for that and add the reference.

- [x] All 31 reported references are linked. `element` (alias of `item`), `number`, `sequence`, `integer`, `randomness` and `efficiency` already existed; the other 17 targets had no definition and got one.
- [x] 19 new definitions in `mathematics` (the 17 missing concepts plus `constant` and `term`, which three of them build on): `order`, `symbol`, `output`, `variation`, `constant`, `mathematical constant`, `digit`, `exponent`, `coefficient`, `scale`, `angle`, `perpendicular`, `cosine`, `call`, `condition`, `term`, `resources`, `constant factor`, `lower-order term`.
- [x] `efficiency` sat above `complexity` (it referenced time and space complexity), so `complexity -> efficiency` would have been a cycle. `efficiency` is now defined only in terms of `resources`, and time and space complexity reference it from above.
- [x] The whole database was scanned for unlinked mentions of definition names, aliases and plural forms: 1,064 references added (4,757 → 5,821 links, 2,348 → 2,971 edges, still acyclic), including 167 more mentions of "model" in the "LLM-based systems" group.
- [x] What is still plain text is deliberate: a different sense of the word (verb "set", "means", phone "number", "base model"), a higher-level definition that would create a cycle (e.g. "parent" in `tree`) or a computer_science definition used by a mathematics one (e.g. "key" in `binary search tree`).
- [x] Follow-up (2026-12-20): a reference is no longer left out because it would create a cycle; the blocked references were added after redefining the definitions they name (see #23). Only a different sense of the word and a computer_science definition used by a mathematics one were still plain text.
- [x] Follow-up (2026-12-20): the field restriction is dropped as well. A mathematics definition references computer_science definitions like any other ("key" in `binary search tree`), and the 17 computer_science definitions that stood in the way of a reference were redefined (see #23). Only a different sense of the word stays plain text.
- [x] Follow-up (next review pass): 4 more definitions in `mathematics`: `result`, `variable`, `weight` and `reciprocal`. 139 references to them added across the database (`output` is now "the result that something produces"; "weighted" and the attention "weights" link to `weight`).
- [x] Follow-up: the script of #23 found 19 more references in 14 definitions, now linked (5,989 links, 3,066 edges, still acyclic).
- [x] Tests updated: mathematics index has 275 definitions, the "Data Structures and Algorithms" group 403, DAG level histogram regenerated.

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
