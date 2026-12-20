"""Find mentions of definition phrases that are not linked to the definition.

Every definition declares the phrases that refer to it: its name, its aliases and the ``forms`` of
its module, plurals and verb forms included (``forms = ("sorted", "sorts")``). A form names the
concept in another grammatical shape: ``unsorted`` for ``sorting``, ``linked`` for ``edge``. A word
that only shares its spelling with the word of a definition and is another word in the contents is
an everyday word, not a form: the verb ``means`` for the alias ``mean`` of the expected value.
Nothing is derived.
Every other word of a content is an everyday word: the everyday words are listed in
``EVERYDAY_WORDS``, a reference may use one as a shorthand (``time`` for ``time complexity``), and
they are not searched for. A word that is neither a phrase of a definition nor an everyday word is
reported: it is added to the everyday words when it is an ordinary word, and it gets a definition
when it is specialized. A word is a run of at least two letters, whatever its capitalisation; numbers,
single letters and inline code are not words.

The phrases of all definitions are inverted into ``phrase -> definitions``. Every definition
content is searched for them. A mention is linked when it sits inside a reference to the
definition. A phrase that is not linked is a missing reference, unless it is inline code, part of
a longer phrase of another definition ("model" in "language model"), already inside a reference
("rotation" in a reference to ``tree_rotation``), a phrase of the definition it is written in, or
declared in the ``plain_mentions`` of the definition (``plain_mentions = ("ordering",)``): a wording
that means something else there.

The report groups the missing references by the definition that mentions them, one
``source -> target`` line per phrase with the text around each mention, in two parts:

- missing references that can be added;
- mentions that would create a cycle: a definition has to be redefined before they can be
  added (a definition may only reference definitions that are lower-level).

A mention is not skipped because it would create a cycle: the definition it names is redefined so
that the reference can be added. The field of a definition plays no role: a definition may
reference definitions of any field.

``check`` lists what keeps the database from satisfying the reference rules, one line each:

- a phrase used in a reference is a phrase of the definition it points to, or an everyday word;
- every mention of a phrase is a reference or a declared plain mention;
- every word of a content is part of a phrase of a definition or is an everyday word;
- the declarations are sound: no phrase is both a phrase of a definition and an everyday word,
  no form repeats a phrase of its definition, and every declared plain mention is used.

Run it with:

    cd src
    uv run python -m definit_db.find_missing_references [--linkable] [--format report|list]
        [--context N] [--output PATH]
"""

import argparse
import re
import sys
import textwrap
from collections import defaultdict
from collections.abc import Collection
from collections.abc import Iterator
from collections.abc import Sequence
from dataclasses import dataclass
from enum import StrEnum
from functools import lru_cache
from pathlib import Path

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.everyday_words import EVERYDAY_WORDS
from definit_db.data.field.index import get_index

_DEFAULT_CONTEXT = 60
_WRAP_WIDTH = 118

# A word (letters, digits and underscores), a run of spaces and hyphens, or any other character.
_TOKEN = re.compile(r"(?P<word>\w+)|(?P<separator>[\s-]+)|(?P<other>.)", re.S)
# A reference [phrase](target) and inline code `...`. A phrase has no bracket and no line break, so that an
# interval such as "[0, 1)" in the text is not read as the start of a reference.
_MARKUP = re.compile(r"\[(?P<phrase>[^\[\]\n]*)\]\((?P<target>[^()\s]+)\)|(?P<code>`[^`\n]*`)")

Key = tuple[str, str]

# Runs of spaces, hyphens and underscores separate the words of a phrase.
_SEPARATORS = re.compile(r"[\s\-]+")


class Status(StrEnum):
    """What keeps an unlinked phrase from being a reference that can be added as it is."""

    MISSING = "missing"
    CYCLE = "cycle"


@dataclass(frozen=True)
class Finding:
    """A phrase in a definition content that is not linked to the definition it names.

    ``candidates`` are the definitions whose phrase it is; a phrase that names several definitions
    ("set") has several of them. ``start`` and ``end`` are the positions of the phrase in the
    source content.
    """

    source: DefinitionKey
    candidates: tuple[DefinitionKey, ...]
    wording: str
    snippet: str
    status: Status
    start: int
    end: int


@dataclass(frozen=True)
class Report:
    """All unlinked phrases found in the definitions."""

    definition_count: int
    findings: tuple[Finding, ...]

    def with_status(self, *statuses: Status) -> list[Finding]:
        """Findings that have one of ``statuses``, in the order they were found."""
        return [finding for finding in self.findings if finding.status in statuses]


@dataclass(frozen=True)
class _Match:
    start: int
    end: int
    definition: Definition
    order: int


@dataclass(frozen=True)
class _Text:
    """A definition content prepared for searching.

    ``masked`` has the length of the content with references reduced to their phrase and
    inline code blanked. ``display`` is the content with references reduced to their phrase.
    ``offsets`` maps every character of ``masked`` to its position in ``display``, ``links``
    lists the references as ``(start, end, target)`` in ``masked`` and ``gaps`` the blanked
    spans, i.e. everything of a reference but its phrase, and inline code.
    """

    masked: str
    display: str
    offsets: list[int]
    links: list[tuple[int, int, str]]
    gaps: list[tuple[int, int]]


@dataclass(frozen=True)
class _Phrases:
    """The phrases of the definitions, inverted.

    ``keys`` holds the keys of every phrase of a definition, ``starts`` the keys a phrase can
    start with and ``width`` the number of tokens of the longest phrase.
    """

    by_spaced: dict[str, tuple[Definition, ...]]
    by_joined: dict[str, tuple[Definition, ...]]
    keys: dict[DefinitionKey, frozenset[Key]]
    starts: frozenset[str]
    width: int


def forms(definition: Definition) -> tuple[str, ...]:
    """Phrases declared in the module of a definition that refer to it besides its name and aliases."""
    return tuple(getattr(definition, "forms", ()))


def plain_mentions(definition: Definition) -> tuple[str, ...]:
    """Phrases declared in the module of a definition that its content uses as plain text on purpose."""
    return tuple(getattr(definition, "plain_mentions", ()))


def phrases(definition: Definition) -> tuple[str, ...]:
    """Every phrase that refers to a definition: its name, its aliases and their declared forms."""
    return (definition.key.name, *definition.aliases, *forms(definition))


def _kept(word: str) -> bool:
    """Whether a word keeps its case: an acronym does (``AND`` is not "and"), other words do not."""
    return len(word) > 1 and word.isupper()


def _key(token: str) -> Key:
    match = _TOKEN.fullmatch(token)
    if match is None:
        return "", ""
    if match["word"] is not None:
        parts = [part if _kept(part) else part.lower() for part in token.split("_") if part]
        return " ".join(parts), "".join(parts)
    if match["separator"] is not None:
        return " ", ""
    char = "'" if token == "’" else token
    return char, char


_key = lru_cache(maxsize=None)(_key)


@lru_cache(maxsize=None)
def _first(token: str) -> str:
    """The key of the first word of a token: what a phrase that starts with this token starts with."""
    match = _TOKEN.fullmatch(token)
    if match is not None and match["word"] is not None:
        part = next((part for part in token.split("_") if part), "")
        return part if _kept(part) else part.lower()
    return _key(token)[0]


@lru_cache(maxsize=None)
def canonical(phrase: str) -> Key:
    """The two keys of a phrase: its words in a run and its words joined ("hash map", "hashmap").

    Capitalisation does not matter except for an acronym, a word of several capital letters (``AND``,
    ``LLM``), so that "and" is not a mention of ``AND``. A hyphen, an underscore and a space are the
    same separator.
    """
    spaced = joined = ""
    for match in _TOKEN.finditer(phrase):
        piece = _key(match.group())
        spaced += piece[0]
        joined += piece[1]
    return spaced, joined


def _words(text: str) -> Iterator[str]:
    """The words of a text, in lowercase: runs of letters of at least two letters.

    Numbers, single letters and marks are not words, and neither is an identifier written with
    underscores ("bisect_left"). A hyphen and a space separate words.
    """
    for token in _TOKEN.finditer(text):
        if token["word"] is not None:
            word = token.group()
            if len(word) > 1 and word.isalpha():
                yield word.lower()


def _written_lowercase(text: str) -> Iterator[str]:
    """The words of a text as they are written when they are not capitalised as a whole ("and", not "AND")."""
    for token in _TOKEN.finditer(text):
        word = token.group()
        if token["word"] is not None and len(word) > 1 and word.isalpha() and not word.isupper():
            yield word.lower()


def everyday_words(definitions: Sequence[Definition]) -> tuple[str, ...]:
    """Every word of the definitions that is not a phrase of one, in alphabetical order.

    The words are taken from the contents (references included, inline code left out) and from the
    names, aliases and forms of the definitions. A phrase of a definition that is one word is not an
    everyday word, whatever its case: ``XOR`` is a definition, so "xor" is no everyday word. One
    exception: the contents write ``and``, ``or`` and ``not`` as ordinary words although ``AND``,
    ``OR`` and ``NOT`` are definitions, because an acronym keeps its case. A word that the contents
    only write in capitals is therefore left out, a word that they also write in small letters stays.
    """
    words: set[str] = set()
    written: set[str] = set()
    spellings: dict[str, set[str]] = defaultdict(set)  # lowercase word -> how a one-word phrase is written
    for definition in definitions:
        masked = _prepare(definition.content).masked
        words.update(_words(masked))
        written.update(_written_lowercase(masked))
        for phrase in phrases(definition):
            words.update(_words(phrase.replace("_", " ")))
            word = phrase.strip()
            if len(word) > 1 and word.isalpha():
                spellings[word.lower()].add(word)

    def everyday(word: str) -> bool:
        if word not in spellings:
            return True
        return all(_kept(form) for form in spellings[word]) and word in written

    return tuple(sorted(word for word in words if everyday(word)))


def _invert(definitions: Sequence[Definition]) -> _Phrases:
    spaced: dict[str, list[Definition]] = {}
    joined: dict[str, list[Definition]] = {}
    keys: dict[DefinitionKey, set[Key]] = {definition.key: set() for definition in definitions}
    starts: set[str] = set()
    width = 1

    for definition in definitions:
        for phrase in phrases(definition):
            phrase = phrase.strip()
            key = canonical(phrase)
            keys[definition.key].add(key)
            spaced.setdefault(key[0], []).append(definition)
            if key[1] != key[0]:
                joined.setdefault(key[1], []).append(definition)
            tokens = [match.group() for match in _TOKEN.finditer(phrase.replace("_", " "))]
            starts.add(_first(tokens[0]))
            width = max(width, len(tokens))

    return _Phrases(
        by_spaced={key: tuple(dict.fromkeys(found)) for key, found in spaced.items()},
        by_joined={key: tuple(dict.fromkeys(found)) for key, found in joined.items()},
        keys={key: frozenset(found) for key, found in keys.items()},
        starts=frozenset(starts),
        width=width,
    )


def _mentions(masked: str, inventory: _Phrases) -> list[tuple[int, int, tuple[Definition, ...]]]:
    """Every phrase of a definition in a masked content: ``(start, end, definitions)``, shortest first."""
    tokens = list(_TOKEN.finditer(masked))
    found: list[tuple[int, int, tuple[Definition, ...]]] = []
    for index, token in enumerate(tokens):
        head = _key(token.group())[1]
        # A phrase starts with this token, or ("hashmap") with a word it begins with.
        if head not in inventory.starts and not (
            token["word"] is not None and any(head[:length] in inventory.starts for length in range(1, len(head)))
        ):
            continue
        spaced = joined = ""
        adjacent = True  # the words so far are written directly next to each other ("hashmap")
        for last in range(index, min(len(tokens), index + inventory.width)):
            match = tokens[last]
            piece = _key(match.group())
            spaced += piece[0]
            joined += piece[1]
            definitions = inventory.by_spaced.get(spaced, ())
            if adjacent:
                definitions = (*definitions, *inventory.by_joined.get(joined, ()))
            if definitions:
                found.append((token.start(), match.end(), tuple(dict.fromkeys(definitions))))
            adjacent = adjacent and match["separator"] is None
    return found


def _prepare(content: str) -> _Text:
    masked: list[str] = []
    display: list[str] = []
    offsets: list[int] = []
    links: list[tuple[int, int, str]] = []
    gaps: list[tuple[int, int]] = []

    def append(searched: str, shown: str) -> None:
        for position, char in enumerate(searched):
            masked.append(char)
            offsets.append(len(display) + min(position, len(shown)))
        display.extend(shown)

    position = 0
    for match in _MARKUP.finditer(content):
        plain = content[position : match.start()]
        append(plain, plain)
        markup = match.group()
        if match.group("code") is not None:
            gaps.append((len(masked), len(masked) + len(markup)))
            append(" " * len(markup), markup)
        else:
            gaps.append((len(masked), len(masked) + 1))
            masked.append(" ")  # the bracket
            offsets.append(len(display))
            start = len(masked)
            append(match["phrase"], match["phrase"])
            links.append((start, len(masked), match["target"]))
            blanked = " " * (len(markup) - len(match["phrase"]) - 1)
            gaps.append((len(masked), len(masked) + len(blanked)))
            append(blanked, "")
        position = match.end()
    plain = content[position:]
    append(plain, plain)
    return _Text(masked="".join(masked), display="".join(display), offsets=offsets, links=links, gaps=gaps)


def _snippet(text: _Text, start: int, end: int, context: int) -> str:
    """The ``context`` characters around a mention, cut at spaces and in one line."""
    first = text.offsets[start]
    last = text.offsets[end - 1] + 1
    window_start = max(0, first - context)
    window_end = min(len(text.display), last + context)
    while 0 < window_start < first and not text.display[window_start - 1].isspace():
        window_start += 1
    while last < window_end < len(text.display) and not text.display[window_end].isspace():
        window_end -= 1
    leading = "…" if window_start > 0 else ""
    trailing = "…" if window_end < len(text.display) else ""
    return leading + " ".join(text.display[window_start:window_end].split()) + trailing


def _longest(matches: list[_Match]) -> list[_Match]:
    """Drop the matches that are part of a longer phrase ("model" in "language model")."""
    matches.sort(key=lambda match: (match.start, -match.end, match.order))
    kept: list[_Match] = []
    for match in matches:
        shadowed = False
        for other in kept:
            if other.start >= match.end:
                break
            if other.end > match.start and (other.start, -other.end) != (match.start, -match.end):
                shadowed = True
                break
        if not shadowed:
            kept.append(match)
    return kept


def _grouped(matches: list[_Match]) -> Iterator[list[_Match]]:
    """Group the matches phrase by phrase: equal spans name the same phrase."""
    position = 0
    while position < len(matches):
        last = position + 1
        while last < len(matches) and (matches[last].start, matches[last].end) == (
            matches[position].start,
            matches[position].end,
        ):
            last += 1
        yield matches[position:last]
        position = last


def _referenced(definitions: Sequence[Definition]) -> dict[str, frozenset[str]]:
    """For every definition, the definitions it references, directly or through other definitions."""
    direct: dict[str, set[str]] = {definition.key.uid: set() for definition in definitions}
    for definition in definitions:
        for target in {
            match["target"] for match in _MARKUP.finditer(definition.content) if match.group("target") is not None
        }:
            if target in direct:
                direct[definition.key.uid].add(target)

    closing: set[str] = set()
    closed: dict[str, frozenset[str]] = {}

    def close(uid: str) -> frozenset[str]:
        if uid in closed:
            return closed[uid]
        if uid in closing:  # a cycle in the database: leave out the path that closes it
            return frozenset()
        closing.add(uid)
        references = set(direct[uid])
        for target in direct[uid]:
            references |= close(target)
        closing.discard(uid)
        closed[uid] = frozenset(references)
        return closed[uid]

    return {uid: close(uid) for uid in direct}


def _status(
    source: DefinitionKey, candidates: Sequence[DefinitionKey], referenced: dict[str, frozenset[str]]
) -> Status:
    """Why an unlinked phrase cannot be referenced as it is.

    A definition may only reference definitions that are lower-level, so a reference would
    close a cycle when the definition it names already references the mentioning definition,
    directly or through other definitions: it has to be redefined first.
    """
    if any(source.uid not in referenced[key.uid] for key in candidates):
        return Status.MISSING
    return Status.CYCLE


def _find(
    definitions: Sequence[Definition], context: int, everyday_words: Collection[str] = EVERYDAY_WORDS
) -> tuple[Report, set[tuple[str, Key]], list[tuple[str, str]]]:
    """The unlinked phrases, the declared plain mentions that decided one, and the words that are in no list."""
    definitions = list(definitions)
    everyday = frozenset(everyday_words)
    order = {definition.key: index for index, definition in enumerate(definitions)}
    inventory = _invert(definitions)
    referenced = _referenced(definitions)
    keys = {definition.key.uid: definition.key for definition in definitions}

    findings: list[Finding] = []
    decided: set[tuple[str, Key]] = set()
    unlisted: list[tuple[str, str]] = []
    for source in definitions:
        text = _prepare(source.content)
        # What is not prose: the phrases of references (declared or everyday words) and inline code.
        covered = [(link_start, link_end) for link_start, link_end, _ in text.links] + list(text.gaps)
        matches = [
            _Match(start=start, end=end, definition=definition, order=order[definition.key])
            for start, end, definitions_of_phrase in _mentions(text.masked, inventory)
            for definition in definitions_of_phrase
        ]
        # References whose phrase is a phrase of the definition they point to.
        named = [
            (link_start, link_end)
            for link_start, link_end, target in text.links
            if target in keys and canonical(text.masked[link_start:link_end]) in inventory.keys[keys[target]]
        ]
        plain = {canonical(wording) for wording in plain_mentions(source)}
        for group in _grouped(_longest(matches)):
            start, end = group[0].start, group[0].end
            covered.append((start, end))  # a phrase of a definition, linked, declared or reported below
            if any(start < gap_end and gap_start < end for gap_start, gap_end in text.gaps):
                continue  # the phrase runs over a reference or inline code: it only hides shorter phrases
            if any(link_start == start and link_end == end for link_start, link_end, _ in text.links):
                continue  # the phrase is a reference, to whichever definition
            if any(link_start < start and end < link_end for link_start, link_end in named):
                continue  # the phrase is part of a longer phrase that is referenced
            if any(match.definition is source for match in group):
                continue
            candidates = tuple(dict.fromkeys(match.definition.key for match in group))
            uids = {key.uid for key in candidates}
            if any(
                link_start <= start and end <= link_end and target in uids
                for link_start, link_end, target in text.links
            ):
                continue
            key = canonical(text.masked[start:end])
            if key in plain:
                decided.add((source.key.uid, key))  # declared: the wording means something else here
                continue
            findings.append(
                Finding(
                    source=source.key,
                    candidates=candidates,
                    wording=" ".join(text.masked[start:end].split()),
                    snippet=_snippet(text=text, start=start, end=end, context=context),
                    status=_status(source=source.key, candidates=candidates, referenced=referenced),
                    start=start,
                    end=end,
                )
            )
        for token in _TOKEN.finditer(text.masked):
            if token["word"] is None or any(first <= token.start() and token.end() <= last for first, last in covered):
                continue
            unlisted.extend((source.key.uid, word) for word in _words(token.group()) if word not in everyday)
    return Report(definition_count=len(definitions), findings=tuple(findings)), decided, unlisted


def find_missing_references(definitions: Sequence[Definition], context: int = _DEFAULT_CONTEXT) -> Report:
    """Find every phrase in the definitions that is not linked to the definition it names.

    ``context`` is the number of characters of text kept around a mention in its snippet.
    """
    return _find(definitions, context)[0]


def _check(
    definitions: Sequence[Definition], context: int, everyday_words: Collection[str]
) -> tuple[list[str], Report]:
    """The violations of the rules, and the phrases that are not decided."""
    definitions = list(definitions)
    inventory = _invert(definitions)
    everyday = {canonical(word) for word in everyday_words}
    keys = {definition.key.uid: definition.key for definition in definitions}
    problems: list[str] = []

    for definition in definitions:
        uid = definition.key.uid
        declared: set[Key] = set()
        declared_forms = forms(definition)
        for phrase in phrases(definition):
            key = canonical(phrase)
            if key in everyday:
                problems.append(f"{uid}: {phrase!r} is a phrase of the definition and an everyday word")
            if key in declared and phrase in declared_forms:  # a form that repeats a name, an alias or a form
                problems.append(f"{uid}: the form {phrase!r} repeats a phrase of the definition")
            declared.add(key)

    for definition in definitions:
        uid = definition.key.uid
        for match in _MARKUP.finditer(definition.content):
            if match["code"] is not None:
                continue
            target, phrase = match["target"], match["phrase"]
            if target not in keys:
                problems.append(f"{uid}: the reference [{phrase}]({target}) points to an unknown definition")
            elif canonical(phrase) not in inventory.keys[keys[target]] and canonical(phrase) not in everyday:
                problems.append(
                    f"{uid}: the reference [{phrase}]({target}) uses a phrase that is neither"
                    " a phrase of that definition nor an everyday word"
                )

    report, decided, unlisted = _find(definitions, context, everyday_words)
    for definition in definitions:
        for wording in plain_mentions(definition):
            if (definition.key.uid, canonical(wording)) not in decided:
                problems.append(
                    f"{definition.key.uid}: {wording!r} is declared a plain mention,"
                    " but the content has no unlinked mention of it"
                )
    problems.extend(
        f"{uid}: {word!r} is a new word that is neither a phrase of a definition nor an everyday word"
        for uid, word in unlisted
    )
    return problems, report


def _line(finding: Finding) -> str:
    targets = " | ".join(key.uid for key in finding.candidates)
    rule = "redefine a definition first" if finding.status is Status.CYCLE else "add the reference"
    return f"{finding.source.uid}: {finding.wording!r} names {targets}: {rule}, or declare it in plain_mentions"


def check(definitions: Sequence[Definition], everyday_words: Collection[str] = EVERYDAY_WORDS) -> list[str]:
    """One line per violation of the reference rules; empty when the definitions are in order.

    ``everyday_words`` are the words a content may use as they are, ``EVERYDAY_WORDS`` by default.
    """
    problems, report = _check(definitions, _DEFAULT_CONTEXT, everyday_words)
    return problems + [_line(finding) for finding in report.findings]


_SECTIONS = (
    (Status.MISSING, "Missing references"),
    (Status.CYCLE, "Mentions that would create a cycle (redefine a definition before adding them)"),
)


def _selected_statuses(linkable_only: bool) -> tuple[Status, ...]:
    return (Status.MISSING,) if linkable_only else tuple(status for status, _ in _SECTIONS)


def _section(findings: Sequence[Finding]) -> list[str]:
    """One part of the report: the findings grouped by source and phrase, each with its snippets."""
    lines: list[str] = []
    previous: Finding | None = None
    for finding in findings:
        same_wording = previous is not None and (previous.source, previous.candidates, previous.wording) == (
            finding.source,
            finding.candidates,
            finding.wording,
        )
        if previous is None or previous.source != finding.source:
            lines += [f"### {finding.source.uid}", ""]
        if not same_wording:
            targets = " | ".join(key.uid for key in finding.candidates)
            lines += [f'- {finding.source.uid} -> {targets} ("{finding.wording}")']
        lines += [f"  - {finding.snippet}"]
        previous = finding
    return lines


def build_report(report: Report, linkable_only: bool = False) -> str:
    """Render the findings as a Markdown report."""
    statuses = _selected_statuses(linkable_only=linkable_only)
    counts = {status: len(report.with_status(status)) for status in statuses}
    lines = [
        "# Missing references report",
        "",
        textwrap.fill(
            f"{report.definition_count} definitions scanned, {sum(counts.values())} mentions of definition phrases"
            f" that are not linked to the definition: {counts.get(Status.MISSING, 0)} missing references and"
            f" {counts.get(Status.CYCLE, 0)} that would create a cycle.",
            width=_WRAP_WIDTH,
        ),
        "",
        textwrap.fill(
            "A mention is linked when it sits inside a reference to the definition. Inline code, a phrase that is"
            ' part of a longer phrase ("model" in "language model"), a phrase that is already inside a reference'
            " and a phrase of the definition it is written in are not mentions, and neither is a phrase declared"
            " in the plain_mentions of the definition. A mention is not skipped because it would create a cycle:"
            " the definition it names is redefined so that the reference can be added. The field of a definition"
            " plays no role. The script cannot tell word senses apart: check the text around each mention before"
            " adding a reference.",
            width=_WRAP_WIDTH,
        ),
        "",
    ]
    for status, title in _SECTIONS:
        if status not in statuses:
            continue
        findings = report.with_status(status)
        lines += [f"## {title} ({len(findings)})", ""]
        lines += (_section(findings=findings) if findings else ["None."]) + [""]
    return "\n".join(lines)


def build_list(report: Report, linkable_only: bool = False) -> str:
    """Render the findings as unique ``source -> target`` lines."""
    statuses = _selected_statuses(linkable_only=linkable_only)
    lines: list[str] = []
    for finding in report.findings:
        if finding.status not in statuses:
            continue
        line = f"{finding.source.uid} -> {' | '.join(key.uid for key in finding.candidates)}"
        if line not in lines:
            lines.append(line)
    return "\n".join(lines)


def load_definitions() -> list[Definition]:
    """Load every definition of the database, ``mathematics`` first."""
    return list(get_index().values())


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Find mentions of definition phrases that are not linked to the definition.",
    )
    parser.add_argument(
        "--format",
        choices=("report", "list"),
        default="report",
        help="Output format: a Markdown report or one `source -> target` line per missing reference (default: report).",
    )
    parser.add_argument(
        "--linkable",
        action="store_true",
        help=(
            "Leave out the mentions that cannot be linked as they are: they would create a cycle, so a definition"
            " has to be redefined first."
        ),
    )
    parser.add_argument(
        "--context",
        type=int,
        default=_DEFAULT_CONTEXT,
        help=f"Number of characters shown around each mention in the report (default: {_DEFAULT_CONTEXT}).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Write the report to this file instead of printing it to stdout.",
    )
    args = parser.parse_args(argv)

    definitions = load_definitions()
    problems, report = _check(definitions, args.context, EVERYDAY_WORDS)
    text = (
        build_list(report=report, linkable_only=args.linkable)
        if args.format == "list"
        else build_report(report=report, linkable_only=args.linkable)
    )
    if problems:  # what is wrong in the declarations comes first: it hides or fakes mentions
        text = "\n".join(
            ["# Problems in the declarations", "", *[f"- {problem}" for problem in problems], "", text.rstrip("\n")]
        )

    if args.output is None:
        sys.stdout.write(text if text.endswith("\n") else text + "\n")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text + "\n", encoding="utf-8")
        print(f"Report written to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
