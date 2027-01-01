import re
import unicodedata
from types import SimpleNamespace

import pytest

from definit_db.data.field.index import get_index
from definit_db.questions import QuestionParseError
from definit_db.questions import parse_question
from definit_db.questions import validate_questions
from definit_db.serialize import _REFERENCE_PATTERN

_UID = "mathematics/object"
_PREFIX = """# object

An object.

---

For example, one object.
"""
_QUESTION = """:::question
What is an object?
- A) One
- B) Two
- C) Three
- D) Four
Correct: A
:::"""
_VALID_CONTENT = f"{_PREFIX}\n{_QUESTION}\n"


def _normalize_effort_text(text: str) -> str:
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text).replace("`", "").lower()
    text = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9+./^%()\[\]{}<>=−-]+", " ", text)).strip()
    return re.sub(r"\.(?=\s|$)", "", text)


def _transitive_predecessors(uid: str, contents: dict[str, str]) -> set[str]:
    seen: set[str] = set()
    stack = [uid]
    while stack:
        current = stack.pop()
        for referenced in _REFERENCE_PATTERN.findall(contents[current]):
            if referenced in contents and referenced != current and referenced not in seen:
                seen.add(referenced)
                stack.append(referenced)
    return seen


def test_effort_normalization_preserves_mathematical_meaning() -> None:
    assert _normalize_effort_text("-1") == "-1"
    assert _normalize_effort_text("−1") == "−1"
    assert _normalize_effort_text("[2, 7]") == "[2 7]"
    assert _normalize_effort_text("O(n³)") == "o(n3)"
    assert _normalize_effort_text("0.5 units.") == "0.5 units"


def test_correct_answer_is_not_stated_verbatim_in_the_example() -> None:
    leaks = []
    for definition in get_index().values():
        uid = definition.key.uid
        parsed = parse_question(definition.content, uid)
        example = re.split(r"^\s*---\s*$", parsed.content, flags=re.M)[-1]
        correct = _normalize_effort_text(parsed.question.options[parsed.question.correct])
        if len(correct.replace(" ", "")) < 2:
            continue
        if f" {correct} " in f" {_normalize_effort_text(example)} ":
            leaks.append(uid)

    assert leaks == [], f"Correct answers stated verbatim in examples: {leaks}"


def test_parse_question_strips_the_embedded_block_from_display_content() -> None:
    parsed = parse_question(_VALID_CONTENT, _UID)

    assert parsed.content == _PREFIX.rstrip()
    assert parsed.question.text == "What is an object?"
    assert parsed.question.options == ("One", "Two", "Three", "Four")
    assert parsed.question.correct == 0


def test_every_definition_has_exactly_one_well_formed_embedded_question() -> None:
    definitions = list(get_index().values())

    assert definitions
    for definition in definitions:
        parsed = parse_question(definition.content, definition.key.uid)
        question = parsed.question
        assert question.text.strip(), definition.key.uid
        assert len(question.options) == 4, definition.key.uid
        assert len(set(question.options)) == 4, definition.key.uid
        assert all(option.strip() for option in question.options), definition.key.uid
        assert 0 <= question.correct <= 3, definition.key.uid


@pytest.mark.parametrize(
    "content",
    [
        _PREFIX,
        f"{_VALID_CONTENT}\n{_QUESTION}",
        _VALID_CONTENT.replace("\n---\n", "\n"),
        f"{_VALID_CONTENT}Trailing prose\n",
        _VALID_CONTENT.removesuffix(":::\n"),
        _VALID_CONTENT.replace("What is an object?", ""),
        _VALID_CONTENT.replace("- A) One\n- B) Two", "- B) Two\n- A) One"),
        _VALID_CONTENT.replace("- B) Two", "- B) One"),
        _VALID_CONTENT.replace("- B) Two", "- B) "),
        _VALID_CONTENT.replace("- D) Four", "- E) Four"),
        _VALID_CONTENT.replace("Correct: A\n", ""),
        _VALID_CONTENT.replace("Correct: A", "Correct: A\nCorrect: B"),
        _VALID_CONTENT.replace("Correct: A", "Extra text\nCorrect: A"),
        _VALID_CONTENT.replace("- A) One", "Correct: A\n- A) One"),
    ],
    ids=[
        "missing-block",
        "multiple-blocks",
        "missing-example-separator",
        "trailing-prose",
        "missing-closing-fence",
        "empty-text",
        "option-order",
        "duplicate-options",
        "empty-option",
        "unknown-option",
        "missing-correct",
        "multiple-correct",
        "text-after-options",
        "correct-before-options",
    ],
)
def test_parse_question_rejects_missing_or_malformed_blocks(content: str) -> None:
    with pytest.raises(QuestionParseError, match=_UID):
        parse_question(content, _UID)


def test_validate_questions_fails_before_serialization() -> None:
    definition = SimpleNamespace(key=SimpleNamespace(uid=_UID), content=_PREFIX)

    with pytest.raises(QuestionParseError, match="missing :::question"):
        validate_questions([definition])


def test_question_references_are_predecessors_of_the_stripped_definition() -> None:
    definitions = list(get_index().values())
    parsed = {definition.key.uid: parse_question(definition.content, definition.key.uid) for definition in definitions}
    contents = {uid: item.content for uid, item in parsed.items()}

    for uid, item in parsed.items():
        predecessors = _transitive_predecessors(uid, contents)
        question = item.question
        mentioned = set()
        for text in (question.text, *question.options):
            mentioned.update(_REFERENCE_PATTERN.findall(text))

        for referenced in mentioned:
            assert referenced in contents, f"{uid}: question references unknown definition {referenced}"
            assert referenced != uid, f"{uid}: question references its own definition"
            assert referenced in predecessors, (
                f"{uid}: question references {referenced}, which is not a predecessor of {uid}; "
                "a question may reference only definitions the learner has already learned"
            )


def test_reference_pattern_finds_embedded_question_references() -> None:
    content = _VALID_CONTENT.replace("What is an object?", "What is an [object](mathematics/object)?")

    assert re.findall(_REFERENCE_PATTERN, content) == ["mathematics/object"]
