import re

from definit_db.data.field.index import get_index
from definit_db.data.questions import QUESTION_SCOPE
from definit_db.data.questions import QUESTIONS
from definit_db.serialize import _REFERENCE_PATTERN
from definit_db.serialize import topological_sort

_REFERENCE_RE = re.compile(r"\[(?:.*?)\]\((.*?)\)")


def _transitive_predecessors(uid: str, contents: dict[str, str]) -> set[str]:
    """All definitions that `uid` transitively references (its prerequisites)."""
    seen: set[str] = set()
    stack = [uid]
    while stack:
        current = stack.pop()
        for referenced in _REFERENCE_PATTERN.findall(contents[current]):
            if referenced in contents and referenced != current and referenced not in seen:
                seen.add(referenced)
                stack.append(referenced)
    return seen


def test_questions_cover_exactly_the_first_definitions_in_topological_order() -> None:
    """Questions exist for the first QUESTION_SCOPE definitions, in that order.

    The scope grows as more questions are written: add the questions and raise
    QUESTION_SCOPE together.
    """
    ordered_uids = [definition.key.uid for definition in topological_sort(list(get_index().values()))]

    assert list(QUESTIONS.keys()) == ordered_uids[:QUESTION_SCOPE]


def test_every_question_is_a_well_formed_abcd_question() -> None:
    for uid, question in QUESTIONS.items():
        assert question.text.strip(), f"{uid}: question text is empty"
        assert len(question.options) == 4, f"{uid}: expected exactly 4 options (A-D)"
        assert 0 <= question.correct <= 3, f"{uid}: correct index {question.correct} is out of range"
        for letter, option in zip("ABCD", question.options):
            assert option.strip(), f"{uid}: option {letter} is empty"
        assert len(set(question.options)) == 4, f"{uid}: options must be distinct"


def test_question_references_are_predecessors_of_the_definition() -> None:
    """The acyclic principle: a question may reference only predecessors.

    Every definition a question mentions (in its text or options) must be a
    transitive prerequisite of the definition the question belongs to, so the
    learner has already learned everything needed to answer. A reference to
    the definition itself or to any later definition fails here.
    """
    definitions = list(get_index().values())
    contents = {definition.key.uid: definition.content for definition in definitions}

    for uid, question in QUESTIONS.items():
        assert uid in contents, f"{uid}: no such definition"
        predecessors = _transitive_predecessors(uid, contents)
        mentioned = set()
        for text in (question.text, *question.options):
            mentioned.update(_REFERENCE_RE.findall(text))

        for referenced in mentioned:
            assert referenced in contents, f"{uid}: question references unknown definition {referenced}"
            assert referenced != uid, f"{uid}: question references its own definition"
            assert referenced in predecessors, (
                f"{uid}: question references {referenced}, which is not a predecessor of {uid}; "
                "a question may reference only definitions the learner has already learned"
            )
