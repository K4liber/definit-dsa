import re
from collections.abc import Iterable
from dataclasses import dataclass

from definit.definition.definition import Definition

_QUESTION_START = ":::question"
_QUESTION_END = ":::"
_OPTION_PATTERN = re.compile(r"^\s*-\s+([A-D])\)\s+(.*?)\s*$")
_CORRECT_PATTERN = re.compile(r"^\s*Correct:\s*([A-D])\s*$")


class QuestionParseError(ValueError):
    """Raised when a definition's embedded question does not follow the required format."""


@dataclass(frozen=True)
class Question:
    text: str
    options: tuple[str, str, str, str]
    correct: int


@dataclass(frozen=True)
class ParsedQuestion:
    content: str
    question: Question


def _error(uid: str, message: str) -> QuestionParseError:
    return QuestionParseError(f"{uid}: {message}")


def parse_question(content: str, uid: str) -> ParsedQuestion:
    """Parse and remove the single ABCD question block embedded after a definition's example separator."""
    lines = content.splitlines()
    starts = [index for index, line in enumerate(lines) if line.strip() == _QUESTION_START]
    if not starts:
        raise _error(uid, f"missing {_QUESTION_START} block in the example")
    if len(starts) != 1:
        raise _error(uid, f"expected exactly one {_QUESTION_START} block, found {len(starts)}")

    start = starts[0]
    fences = [index for index, line in enumerate(lines) if line.strip().startswith(":::")]
    ends = [index for index in fences if index > start and lines[index].strip() == _QUESTION_END]
    if len(ends) != 1 or fences != [start, ends[0]]:
        raise _error(uid, f"expected one closing {_QUESTION_END} line and no other question fences")
    end = ends[0]

    if any(line.strip() for line in lines[end + 1 :]):
        raise _error(uid, "the question block must be the last part of the example")
    if not any(line.strip() == "---" for line in lines[:start]):
        raise _error(uid, "the question block must follow a standalone --- example separator")

    text_lines: list[str] = []
    options: list[str] = []
    letters: list[str] = []
    correct: int | None = None
    seen_correct = False

    for index in range(start + 1, end):
        line = lines[index]
        stripped = line.strip()
        option_match = _OPTION_PATTERN.match(line)
        correct_match = _CORRECT_PATTERN.match(line)

        if seen_correct and stripped:
            raise _error(uid, f"unexpected content after Correct on line {index + 1}")
        if option_match is not None:
            letter, option = option_match.groups()
            if not option:
                raise _error(uid, f"empty option {letter} on line {index + 1}")
            letters.append(letter)
            options.append(option)
            continue
        if correct_match is not None:
            if correct is not None:
                raise _error(uid, "multiple Correct lines")
            if len(options) != 4:
                raise _error(uid, "Correct must follow all four options")
            correct = "ABCD".index(correct_match.group(1))
            seen_correct = True
            continue
        if stripped.startswith("-") or stripped.startswith("Correct:"):
            raise _error(uid, f"malformed question syntax on line {index + 1}")
        if options and stripped:
            raise _error(uid, f"unexpected question text after the options on line {index + 1}")
        text_lines.append(line)

    text = "\n".join(text_lines).strip()
    if not text:
        raise _error(uid, "question text is empty")
    if letters != list("ABCD"):
        raise _error(uid, f"expected options A, B, C and D in order, found {', '.join(letters) or 'none'}")
    if len(set(options)) != 4:
        raise _error(uid, "question options must be distinct")
    if correct is None:
        raise _error(uid, "missing Correct line")

    return ParsedQuestion(
        content="\n".join(lines[:start]).rstrip(),
        question=Question(text=text, options=tuple(options), correct=correct),
    )


def validate_questions(definitions: Iterable[Definition]) -> None:
    """Fail before serialization when any definition has a missing or malformed embedded question."""
    for definition in definitions:
        parse_question(definition.content, definition.key.uid)
