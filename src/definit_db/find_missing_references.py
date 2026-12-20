"""Find mentions of definition names and aliases that are not linked to the definition.

For every definition the script builds all wordings that are equivalent to its name or
to one of its aliases:

- any capitalisation (``Element``, ``element``); an acronym keeps its case (``BFS``,
  ``AND``), so that "and" is not a wording of ``AND``, and may take a plural "s" (``LLMs``);
- singular or plural, including irregular plurals (``index``, ``indices``);
- words joined by spaces, hyphens, underscores or nothing (``first in first out``,
  ``first-in-first-out``, ``first_in_first_out``; ``hash map`` and ``hashmap``).

Every definition content is searched for those wordings. A mention is linked when it sits
inside a reference to the definition. A wording that is not linked is a missing reference,
unless it is inline code, part of a longer wording of another definition ("model" in
"language model"), already inside a reference ("rotation" in a reference to ``tree_rotation``)
or a name or alias of the definition it is written in.

The report groups the missing references by the definition that mentions them, one
``source -> target`` line per wording with the text around each mention, in two parts:

- missing references that can be added;
- mentions that would create a cycle: a definition has to be redefined before they can
  be added (a definition may only reference definitions that are lower-level).

A mention is not skipped because it would create a cycle: the definition it names is
redefined so that the reference can be added. The field of a definition plays no role:
a definition may reference definitions of any field.

The script cannot tell word senses apart: a wording that means something else (the verb
"sets" for the definition ``set``) is listed too, so check the text around each mention.

Run it with:

    cd src
    uv run python -m definit_db.find_missing_references [--linkable] [--format report|list]
        [--context N] [--output PATH]
"""

import argparse
import re
import sys
import textwrap
from collections.abc import Iterator
from collections.abc import Sequence
from dataclasses import dataclass
from enum import StrEnum
from functools import lru_cache
from pathlib import Path

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.analyze_words import lemma
from definit_db.data.field.index import get_index

_DEFAULT_CONTEXT = 60
_WRAP_WIDTH = 118

# A word of a name or alias, a run of separators, an apostrophe or any other character.
_FORM_TOKEN = re.compile(r"(?P<word>[^\W_]+)|(?P<separator>[\s_-]+)|(?P<apostrophe>['’])|(?P<other>.)")
# A reference [phrase](target) and inline code `...`.
_MARKUP = re.compile(r"\[(?P<phrase>[^\]]*)\]\((?P<target>[^)]*)\)|(?P<code>`[^`\n]*`)")

_PLURALS = {
    "analysis": "analyses",
    "appendix": "appendices",
    "automaton": "automata",
    "axis": "axes",
    "basis": "bases",
    "child": "children",
    "codex": "codices",
    "crisis": "crises",
    "criterion": "criteria",
    "curriculum": "curricula",
    "datum": "data",
    "emphasis": "emphases",
    "focus": "foci",
    "foot": "feet",
    "genus": "genera",
    "goose": "geese",
    "half": "halves",
    "hypothesis": "hypotheses",
    "index": "indices",
    "knife": "knives",
    "leaf": "leaves",
    "locus": "loci",
    "man": "men",
    "matrix": "matrices",
    "medium": "media",
    "modulus": "moduli",
    "phenomenon": "phenomena",
    "radius": "radii",
    "radix": "radices",
    "thesis": "theses",
    "tooth": "teeth",
    "vertex": "vertices",
    "woman": "women",
}


class Status(StrEnum):
    """What keeps an unlinked wording from being a reference that can be added as it is."""

    MISSING = "missing"
    CYCLE = "cycle"


@dataclass(frozen=True)
class Finding:
    """A wording in a definition content that is not linked to the definition it names.

    ``candidates`` are the definitions whose name or alias the wording is; a wording that
    names several definitions ("set") has several of them. ``start`` and ``end`` are the
    positions of the wording in the source content.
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
    """All unlinked wordings found in the definitions."""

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


def plural_forms(word: str) -> set[str]:
    """Plural spellings of a lowercase English word (best effort)."""
    forms = {_PLURALS[word]} if word in _PLURALS else set()
    if word.endswith(("s", "x", "z", "ch", "sh")):
        forms.add(word + "es")
    elif len(word) < 2:
        forms.add(word + "s")
    elif word.endswith("y") and word[-2] not in "aeiou":
        forms.add(word[:-1] + "ies")
    else:
        forms.add(word + "s")
        if word.endswith("f"):
            forms.add(word[:-1] + "ves")
        elif word.endswith("fe"):
            forms.add(word[:-2] + "ves")
        elif word.endswith("o"):
            forms.add(word + "es")
    return forms


def word_forms(word: str) -> tuple[str, ...]:
    """Lowercase spellings of a word of a name or alias that are equivalent to it, longest first."""
    singular = lemma(word.lower())
    forms = {word.lower(), singular}
    for base in (word.lower(), singular):
        forms |= plural_forms(base)
    return tuple(sorted(forms, key=lambda form: (-len(form), form)))


def _word_pattern(word: str) -> str:
    if word.isupper():
        return rf"{re.escape(word)}s?"
    return "(?i:" + "|".join(re.escape(form) for form in word_forms(word)) + ")"


def form_pattern(form: str) -> str:
    """Regex that matches every wording equivalent to a definition name or alias."""
    parts = []
    for token in _FORM_TOKEN.finditer(form.strip()):
        if token.group("word") is not None:
            parts.append(_word_pattern(token.group()))
        elif token.group("separator") is not None:
            parts.append(r"[\s_-]*")
        elif token.group("apostrophe") is not None:
            parts.append(r"['’]?")
        else:
            parts.append(re.escape(token.group()))
    return r"(?<!\w)" + "".join(parts) + r"(?!\w)"


@dataclass(frozen=True)
class _Form:
    """A compiled name or alias and the text a content has to contain for it to match."""

    pattern: re.Pattern[str]
    needles: tuple[str, ...]
    case_sensitive: bool

    def possible(self, masked: str, folded: str) -> bool:
        """Whether ``masked`` (and its lowercase ``folded``) can contain a match at all."""
        if not self.needles:
            return True
        text = masked if self.case_sensitive else folded
        return any(needle in text for needle in self.needles)


@lru_cache(maxsize=None)
def _compile(form: str) -> _Form:
    first = _FORM_TOKEN.search(form.strip())
    word = first.group("word") if first is not None else None
    if word is None:
        needles, case_sensitive = (), False
    elif word.isupper():
        needles, case_sensitive = (word,), True
    else:
        needles, case_sensitive = tuple(sorted({word_form.lower() for word_form in word_forms(word)})), False
    return _Form(pattern=re.compile(form_pattern(form)), needles=needles, case_sensitive=case_sensitive)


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
            append(" ", " ")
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
    """Drop the matches that are part of a longer wording ("model" in "language model")."""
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
    """Group the matches wording by wording: equal spans name the same wording."""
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
    """Why an unlinked wording cannot be referenced as it is.

    A definition may only reference definitions that are lower-level, so a reference would
    close a cycle when the definition it names already references the mentioning definition,
    directly or through other definitions: it has to be redefined first.
    """
    if any(source.uid not in referenced[key.uid] for key in candidates):
        return Status.MISSING
    return Status.CYCLE


def find_missing_references(definitions: Sequence[Definition], context: int = _DEFAULT_CONTEXT) -> Report:
    """Find every wording in the definitions that is not linked to the definition it names.

    ``context`` is the number of characters of text kept around a mention in its snippet.
    """
    definitions = list(definitions)
    order = {definition.key: index for index, definition in enumerate(definitions)}
    forms = {
        definition.key.uid: tuple(_compile(form) for form in (definition.key.name, *definition.aliases))
        for definition in definitions
    }
    referenced = _referenced(definitions)

    findings: list[Finding] = []
    for source in definitions:
        text = _prepare(source.content)
        folded = text.masked.lower()
        matches = [
            _Match(start=match.start(), end=match.end(), definition=definition, order=order[definition.key])
            for definition in definitions
            for form in forms[definition.key.uid]
            if form.possible(masked=text.masked, folded=folded)
            for match in form.pattern.finditer(text.masked)
        ]
        # References whose phrase is a name or alias of the definition they point to.
        named = [
            (link_start, link_end)
            for link_start, link_end, target in text.links
            if target in forms
            and any(form.pattern.fullmatch(text.masked, link_start, link_end) for form in forms[target])
        ]
        for group in _grouped(_longest(matches)):
            start, end = group[0].start, group[0].end
            if any(start < gap_end and gap_start < end for gap_start, gap_end in text.gaps):
                continue  # the wording runs over a reference or inline code: it only hides shorter wordings
            if any(link_start == start and link_end == end for link_start, link_end, _ in text.links):
                continue  # the wording is a reference, to whichever definition
            if any(link_start < start and end < link_end for link_start, link_end in named):
                continue  # the wording is part of a longer name that is referenced
            if any(match.definition is source for match in group):
                continue
            candidates = tuple(dict.fromkeys(match.definition.key for match in group))
            uids = {key.uid for key in candidates}
            if any(
                link_start <= start and end <= link_end and target in uids
                for link_start, link_end, target in text.links
            ):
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
    return Report(definition_count=len(definitions), findings=tuple(findings))


_SECTIONS = (
    (Status.MISSING, "Missing references"),
    (Status.CYCLE, "Mentions that would create a cycle (redefine a definition before adding them)"),
)


def _selected_statuses(linkable_only: bool) -> tuple[Status, ...]:
    return (Status.MISSING,) if linkable_only else tuple(status for status, _ in _SECTIONS)


def _section(findings: Sequence[Finding]) -> list[str]:
    """One part of the report: the findings grouped by source and wording, each with its snippets."""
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
            f"{report.definition_count} definitions scanned, {sum(counts.values())} mentions of definition names or aliases"
            f" that are not linked to the definition: {counts.get(Status.MISSING, 0)} missing references and"
            f" {counts.get(Status.CYCLE, 0)} that would create a cycle.",
            width=_WRAP_WIDTH,
        ),
        "",
        textwrap.fill(
            "A mention is linked when it sits inside a reference to the definition. Inline code, a wording that is"
            ' part of a longer wording ("model" in "language model"), a wording that is already inside a reference'
            " and a name or alias of the definition it is written in are not mentions. A mention is not skipped"
            " because it would create a cycle: the definition it names is redefined so that the reference can be"
            " added. The field of a definition plays no role. The script cannot tell word"
            " senses apart: check the text around each mention before adding a reference.",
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
        description="Find mentions of definition names and aliases that are not linked to the definition.",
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

    report = find_missing_references(definitions=load_definitions(), context=args.context)
    build = build_list if args.format == "list" else build_report
    text = build(report=report, linkable_only=args.linkable)

    if args.output is None:
        sys.stdout.write(text if text.endswith("\n") else text + "\n")
    else:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text + "\n", encoding="utf-8")
        print(f"Report written to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
