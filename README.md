# DefinIT - Data Structures and Algorithms

## Install dev dependencies

```
uv sync --index https://pypi.org/simple --extra dev
```

## Run tests
```
uv run pytest
```

## Generate Markdown database
```
cd src
uv run python -m definit_db.serialize
```

Every definition embeds exactly one ABCD question at the end of its example,
after the standalone `---` separator:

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

The block must be the last part of the example, with options A-D in order, four
distinct nonempty options, and one `Correct: A` through `Correct: D` line after
them. Missing or malformed blocks fail serialization and `npm run gen:data`.
The generator removes the block from displayed content, attaches it as
`node.question`, and includes its references in dependency extraction.

A question may reference only transitive predecessors computed from the
explanation and example with the question block removed, so the learner has
already learned everything it mentions. Question text and options follow the
same reference and everyday-word guardrails as the rest of the definition.
`test/test_questions.py` enforces these rules and full coverage.

## Analyze non-definition words

Analyzes all words used in the definitions that are not definitions themselves
(case-insensitive, punctuation-free, lemmatized) and reports the base collection,
the most common words and candidates for new definitions:

```
cd src
uv run python -m definit_db.analyze_words [--db PATH] [--top N] [--min-definitions M] [--output PATH]
```

Use `--output ../docs/word_analysis.md` to write the Markdown report to a file
instead of stdout (requires the database to be generated first).

## Find missing references

Every definition declares the phrases that refer to it: its name, its aliases and
the `forms` of its module. A word that is an inflection of the word of a definition
is a form of it, whatever it means in a content: a plural, a verb form or a negation
(`scaling` for `scale`, `based` for the alias `base` of the radix, `unsorted` for
`sorting`). Such a word is never an everyday word. The mention becomes a reference
when the content means the concept (`[unsorted](mathematics/sorting)`), and it is
declared in `plain_mentions` when the word means something else there
(`plain_mentions = ("scaling",)` in `exponential`, where "growth or scaling" is not
the measurement `scale`). A word that is only derived from the word of a definition
and is another word (`perform` for `performance`) is an
everyday word; it is declared as a form when it names the concept somewhere
(`[isomorphic](mathematics/isomorphism)`, `[divisible](mathematics/divisor)`).
Nothing is searched for
before it is declared, but the check recognizes an inflection that is not declared
yet and names the definition it belongs to, so that the form is declared: a new
word that looks like a form (`queues` for `queue`), an everyday word that looks like
one (`scaling`), and the plural of a longer name or alias that nobody declared
(`whole numbers` for the alias `whole number`). Every other word of a
content is an everyday word: all of them are listed in
`src/definit_db/data/everyday_words.py`, no phrase of a definition is among them
(an acronym keeps its case: `AND` is a definition and `and` is an everyday word),
a reference may use one as a shorthand (`[time](mathematics/time_complexity)`),
and they are not searched for. A word that is in neither list is reported as a new
word: add it to the everyday words when it is an ordinary word, and give it a
definition when it is a specialized word. A word is a run of at least two letters,
whatever its capitalisation; numbers, single letters and inline code are not words.

```
cd src
uv run python -m definit_db.find_missing_references [--linkable] [--format report|list] [--context N] [--output PATH]
```

The phrases of all definitions are inverted into `phrase -> definitions` and every
definition is searched for them. A mention that is not a reference to one of the
definitions it names is reported together with the text around it. A mention of a
wording that means something else there (the verb "sets" for the definition `set`)
stays plain text and is declared in the module of the definition that contains it
(`plain_mentions = ("set",)`).

The database follows four rules, and `test/test_reference_guardrail.py` fails when
a definition breaks one:

- a reference uses a phrase of the definition it points to, or an everyday word;
- every mention of a phrase is a reference to one of its definitions or is declared
  in `plain_mentions`;
- every word of a content is part of a phrase of a definition or is an everyday
  word;
- the declarations are sound: no phrase is both an everyday word and a phrase of a
  definition, no everyday word looks like an inflection of the word of a definition,
  no form repeats a phrase of its definition, and every declared plain mention is
  used.

The report has two parts: missing references that can be added, and mentions
that would create a cycle (a definition has to be redefined before they can be
added). `--linkable` keeps only the first part. `--format list` prints one
`source -> target` line per missing reference instead of the Markdown report.
What is wrong in the declarations and in the words comes first, under "Problems in
the declarations and in the words".

A mention is not left out because it would create a cycle: the definition it
names is redefined so that the reference can be added. The field of a
definition plays no role: a definition may reference definitions of any
field.

Inline code, a phrase that is part of a longer phrase ("model" in "language
model"), a phrase inside a reference whose wording is a phrase of the definition it
points to, and a phrase of the definition it is written in are not reported. A
phrase that runs over the markup of a reference to another definition is a mention
("hash [function](mathematics/function)" mentions `hash function`); a reference to
the definition a phrase names covers it, in whole or in part ("function
[calls](mathematics/call)"). The
script does not know word senses, so check the text around each mention before
adding a reference or declaring it. It reads the definitions directly, so the
database does not have to be generated first.
