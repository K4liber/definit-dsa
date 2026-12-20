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

For every definition, builds all wordings that are equivalent to its name or to
one of its aliases (any capitalisation, singular or plural, words joined by
spaces, hyphens, underscores or nothing; acronyms keep their case) and searches
every definition for them. A wording that is not linked to the definition is
reported together with the text around it:

```
cd src
uv run python -m definit_db.find_missing_references [--linkable] [--format report|list] [--context N] [--output PATH]
```

The report has two parts: missing references that can be added, and mentions
that would create a cycle (a definition has to be redefined before they can be
added). `--linkable` keeps only the first part. `--format list` prints one
`source -> target` line per missing reference instead of the Markdown report.

A mention is not left out because it would create a cycle: the definition it
names is redefined so that the reference can be added. The field of a
definition plays no role: a definition may reference definitions of any
field.

Inline code, a wording that is part of a longer wording ("model" in "language
model"), a wording that is already inside a reference and the name or alias of
the definition it is written in are not reported. The script does not know word
senses, so it also lists wordings that mean something else (the verb "sets" for
the definition `set`): check the text around each mention before adding a
reference. It reads the definitions directly, so the database does not have to
be generated first.
