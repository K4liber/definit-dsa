# Copilot Instructions

## Definition Content Formatting

- Definition content is written as a Python multiline string in `_get_content()`.
- The visualization viewer does not render raw source spacing literally.
- Multiple spaces inside a paragraph are collapsed to a single displayed space.
- Single line breaks inside a paragraph are also collapsed to spaces.
- To create a visible new paragraph or line in the final UI, use an empty line between blocks of text.
- Keep source lines wrapped for Python style and readability, but do not rely on source wrapping for display formatting.
- Do not try to align content with extra spaces or single newlines; the viewer removes that formatting.

## Rendering Path In Visualization

- The definition body is passed from `node.content` into `renderMdToHtml()` in `visualization/src/components/DefinitionTab.tsx`.
- `renderMdToHtml()` first normalizes the markdown with `normalizeMdForViewer()` in `visualization/src/lib/graph.ts`.
- That normalization removes leading and trailing blank lines, collapses internal blank lines, and flattens each paragraph into a single line of text.
- Dependency references written as markdown links like `[label](definition_id)` are converted into clickable dependency spans in the viewer.
- Because of this pipeline, write examples in source as logically separated paragraphs and let the viewer handle the final presentation.

## References Between Definitions

- A reference is written as `{NAME.key.get_reference(phrase="...")}`, where `NAME` is the constant of the imported definition module. Always pass `phrase=`.
- A definition may reference definitions of any field. The reference is always the import of the referenced definition's module; never build the `DefinitionKey` of another definition by hand.
- Definition modules live directly in `src/definit_db/data/field/<field>/`, for example `src/definit_db/data/field/mathematics/avl_tree.py`. Do not add `definitions/`, category, or group subdirectories.
- `src/definit_db/data/field/index.py` is the central index. It imports every definition module and lists them in `DEFINITIONS`; the AI definitions come through the group ordering in `src/definit_db/data/field/computer_science/index.py`. A new definition is added there.
- A definition module or a field package never imports the index: importing a definition then only loads the definitions it references, of any field. `uv run lint-imports --config ../.importlinter` (from `src/`) checks this.
- The reference graph stays acyclic: when a reference would close a cycle, redefine one of the definitions so that the reference can be added, instead of leaving the mention as plain text.
- Every definition declares the phrases that refer to it: its name, its aliases and `forms = (...)` right below the class line (plurals, verb forms, short forms). Nothing is derived: declare a wording before the checker searches for it. A word that is an inflection of the word of a definition is a form of it whatever it means there (`scaling` for `scale`, `based` for the alias `base`, `unsorted` for `sorting`): it is never an everyday word, and each of its mentions is a reference or a declared plain mention; the checker names the definition when a new word, an everyday word or the plural of a longer name or alias looks like such a form. A word that is only derived from the word of a definition and is another word (`perform` for `performance`, `point` for `pointer`) is an everyday word; declare it as a form when it names the concept (`isomorphic` for `isomorphism`).
- A wording that means something else in a definition stays plain text and is declared there: `plain_mentions = (...)` below `forms`.
- `EVERYDAY_WORDS` in `src/definit_db/data/everyday_words.py` lists every word of the contents that is not a phrase of a definition (alphabetical order, lowercase). A content word that is in neither list is an error: add an ordinary word to the file, give a specialized word a definition. A reference may use an everyday word as a shorthand, nothing searches for them, and a phrase is never both an everyday word and a phrase of a definition.
- A wording is one reference as a whole: write `[hash function](mathematics/hash_function)`, not `[hash](mathematics/hash) [function](mathematics/function)`; the checker reports a phrase of a definition that runs over the markup of a reference to another definition.
- `cd src && uv run python -m definit_db.find_missing_references` must report nothing; `test/test_reference_guardrail.py` fails otherwise.

## Writing Examples

- Prefer clean, source-friendly prose with explicit paragraph breaks for example steps or result blocks.
- Use a blank line to separate each step or displayed result that should stay visually distinct.
- If an example should appear as one continuous paragraph in the UI, keep it as one paragraph in the source even if it is wrapped across multiple source lines.