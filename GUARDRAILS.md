# Definition guardrails

When creating or revising a definition, check both what a learner must already
know and how each concept is named in the explanation and examples.

## Keep prerequisites acyclic

`A → B` means that A references B, so a learner needs B before A. The reference
graph must be a directed acyclic graph (DAG): no definition may depend on itself,
directly or through any chain of prerequisites.

Before adding `A → B`, check whether B already depends on A. For example, if
`A → B → C` exists, adding `C → A` would leave no starting point for learning
those three concepts. Rewrite C using simpler concepts, or extract a shared
prerequisite that both A and C can use. Do not hide a dependency by dropping
the link or declaring a plain mention.

Definition modules live directly in `src/definit_db/data/field/<field>/`, for
example `src/definit_db/data/field/mathematics/avl_tree.py`. Do not add
`definitions/`, category, or group subdirectories.

Import each referenced definition from its own module, even across fields.
Never import the [central index](src/definit_db/data/field/index.py) from a
definition. Remove unused imports: they can create a Python import cycle even
when the reference graph is acyclic.

Register each new definition in the central index. It must be reachable from
at least one [learning group](src/definit_db/data/group.py), either as an
explicit objective or as a prerequisite. Groups may overlap.

## Embed questions in examples

Every definition has exactly one ABCD question at the end of its example, after
the standalone `---` separator:

```md
:::question
In this example, what is the circumference?
- A) 5 units
- B) 10 units
- C) 20 units
- D) 40 units
Correct: C
:::
```

Options A-D must be present in order, nonempty and distinct. One `Correct: A`
through `Correct: D` line follows all four options, and no prose follows the
block. Missing or malformed blocks fail Python serialization and
`npm run gen:data`.

Question references must be transitive predecessors computed from the
explanation and example **with the question block stripped**. This keeps the
question acyclic without letting its own references introduce a dependency.
Question text and options follow the same reference, form, plain-mention and
everyday-word rules as explanations and examples. Do not use inline code or a
plain mention to hide a concept that the question genuinely references.

## How to classify a phrase

The checker classifies **phrases before individual words**. A name, alias or form says
which concept a phrase can denote. A reference or plain mention says how that phrase
is used in a particular definition. These are not mutually exclusive lists of tokens.

| Category | Where to declare it | Example |
| --- | --- | --- |
| Definition name | `DefinitionKey.name` on the concept | `queue` |
| Alias | `aliases` on the concept | `DAG` for directed acyclic graph |
| Form | `forms` on the concept | `queues` for queue; `scaling` for scale |
| Plain mention | `plain_mentions` on the definition **using** the phrase | `scaling` in “growth or scaling” when it does not mean the defined scale |
| Everyday word | `EVERYDAY_WORDS` in [everyday_words.py](src/definit_db/data/everyday_words.py) | Ordinary prose and proper-name components such as `adelson` |

1. If the wording denotes a concept, link the **whole phrase** at every occurrence,
   including examples. Import the target and use `NAME.key.get_reference(phrase="...")`.
   An alias is another name, not a second definition. Do not repeat it just to introduce it.
2. Declare inflections as forms, not everyday words. A derived word with a different
   meaning can be everyday (`perform` versus `performance`). The checker flags likely
   missing forms, but a person must decide the meaning.
3. If a known phrase means something else here, leave it unlinked and declare a local
   plain mention. It must actually occur. Do not use this to avoid a dependency cycle;
   reword the definitions instead.
4. A definition can use its **own** phrases without linking to itself. A longer
   matched phrase covers its parts: `decimal expansion` does not require separate
   entries for `decimal` and `expansion`. A link label must be a phrase of its target
   or an everyday shorthand such as `time` for time complexity.
5. Every remaining prose word must be in the lowercase, sorted, duplicate-free
   everyday list. Give a specialized concept its own definition rather than
   adding it to that list.

## What counts as use

Every everyday entry must occur in at least one indexed definition's explanation,
example, question text, answer option or visible link label. An occurrence within a longer phrase counts as use,
but does not by itself require adding the individual words. Names, aliases and forms
alone do not count. Neither do link destinations or backtick-delimited inline code.
For example, `postfix notation` remains an alias even if `postfix` never occurs in prose.

The everyday-word scan counts alphabetic tokens of at least two letters, lowercased.
Hyphens split words. `Adelson-Velsky` in the [AVL tree explanation](src/definit_db/data/field/mathematics/avl_tree.py)
therefore contributes `adelson` and `velsky`. Proper names have no separate category.
Numbers, single letters, punctuation, mixed alphanumeric tokens and identifiers
containing underscores do not need everyday entries. Phrase matching is separate:
it recognizes spaces, hyphens and underscores as separators and preserves uppercase
acronyms so `AND` can differ from `and`.

## Validation

From the repository root, run:

```powershell
uv run python -m pytest -q test\test_reference_guardrail.py test\test_find_missing_references.py
uv run python -m pytest -q test\test_no_cycles.py test\test_definition_imports.py test\test_group.py
```

The second command checks the [reference graph](test/test_no_cycles.py),
[module imports](test/test_definition_imports.py) and [group coverage](test/test_group.py).

For a diagnostic report, run `uv run python -m definit_db.find_missing_references`
from `src`. The [checker](src/definit_db/find_missing_references.py) checks references,
phrase declarations and unknown words. The CLI and [database tests](test/test_reference_guardrail.py)
also check unused everyday words across the **entire** index. A subset cannot establish
that a word is unused everywhere. Review proposed additions manually; the vocabulary
helper produces candidates, not a list to copy over the curated vocabulary.
