import os
import re
from heapq import heappop
from heapq import heappush
from pathlib import Path

from definit.db.md import DatabaseMd
from definit.definition.definition import Definition
from definit.definition.definition_group import DefinitionGroup
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field.index import get_index
from definit_db.data.group import get_groups
from definit_db.data.questions import QUESTIONS
from definit_db.data.questions import Question

_REFERENCE_PATTERN = re.compile(r"\[(?:.*?)\]\((.*?)\)")

_DEFINIT_DB_PACKAGE_ROOT = Path(os.path.dirname(__file__))
_PATH_DATA_MD = _DEFINIT_DB_PACKAGE_ROOT / "data_md"


def verify_definitions_package(definitions_path: Path) -> None:
    """Verify that a field package contains Python modules directly and has no subpackages."""
    if not definitions_path.exists():
        raise FileNotFoundError(f"Package path does not exist: {definitions_path}")

    if not definitions_path.is_dir():
        raise NotADirectoryError(f"Package path is not a directory: {definitions_path}")

    init_file = definitions_path / "__init__.py"
    if not init_file.exists():
        raise FileNotFoundError(f"Package is missing __init__.py: {init_file}")

    for item in definitions_path.iterdir():
        if item.name == "__pycache__":
            continue
        if item.is_dir():
            raise ValueError(f"Unexpected subdirectory in definitions package: {item}")
        if item.suffix != ".py":
            raise ValueError(f"Invalid file in definitions package: {item}")


def _serialize_question(key: DefinitionKey, question: Question) -> list[str]:
    """Render one question as Markdown lines (see serialize_questions)."""
    lines = [f"## {key.uid}", "", question.text, ""]
    for letter, option in zip("ABCD", question.options):
        lines.append(f"- {letter}) {option}")
    lines += ["", f"Correct: {'ABCD'[question.correct]}", ""]
    return lines


def serialize_questions(db_path: Path) -> Path:
    """Write the ABCD questions to `questions.md` in the Markdown database.

    Format per question:

        ## <definition uid>

        <question text, Markdown, possibly referencing predecessor definitions>

        - A) <option>
        - B) <option>
        - C) <option>
        - D) <option>

        Correct: <letter of the correct option>
    """
    lines = ["# Questions", ""]
    for key, question in QUESTIONS.items():
        lines.extend(_serialize_question(key, question))
    questions_path = db_path / "questions.md"
    questions_path.write_text("\n".join(lines), encoding="utf-8")
    return questions_path


def serialize() -> Path:
    # Write Markdown files for every definition
    all_definitions = topological_sort(definitions=list(get_index().values()))

    groups: set[DefinitionGroup] = set(get_groups())

    DatabaseMd.serialize(
        definitions=all_definitions,
        db_path=_PATH_DATA_MD,
        groups=groups,
    )
    serialize_questions(_PATH_DATA_MD)
    return _PATH_DATA_MD


def topological_sort(definitions: list[Definition]) -> list[Definition]:
    """Topologically sort definitions so that every referenced (lower-level) definition comes first.

    A definition that references another definition depends on it, so the referenced definition
    must appear earlier in the list. Ties are broken by the original input order to keep the
    output stable. Uses Kahn's algorithm.
    """
    uid_to_definition: dict[str, Definition] = {definition.key.uid: definition for definition in definitions}
    original_order: dict[str, int] = {definition.key.uid: index for index, definition in enumerate(definitions)}

    # dependencies[uid] = set of uids this definition references (must come before it)
    dependencies: dict[str, set[str]] = {}
    # dependents[uid] = set of uids that reference this definition
    dependents: dict[str, set[str]] = {uid: set() for uid in uid_to_definition}

    for definition in definitions:
        uid = definition.key.uid
        referenced_uids = {
            referenced_uid
            for referenced_uid in _REFERENCE_PATTERN.findall(definition.content)
            if referenced_uid in uid_to_definition and referenced_uid != uid
        }
        dependencies[uid] = referenced_uids

        for referenced_uid in referenced_uids:
            dependents[referenced_uid].add(uid)

    in_degree: dict[str, int] = {uid: len(deps) for uid, deps in dependencies.items()}
    # Min-heap keyed by original position so ties keep the original (stable) order.
    ready: list[tuple[int, str]] = []
    for definition in definitions:
        uid = definition.key.uid
        if in_degree[uid] == 0:
            heappush(ready, (original_order[uid], uid))

    ordered: list[Definition] = []

    while ready:
        _, uid = heappop(ready)
        ordered.append(uid_to_definition[uid])

        for dependent_uid in dependents[uid]:
            in_degree[dependent_uid] -= 1
            if in_degree[dependent_uid] == 0:
                heappush(ready, (original_order[dependent_uid], dependent_uid))

    if len(ordered) != len(definitions):
        remaining = [definition.key.uid for definition in definitions if in_degree[definition.key.uid] > 0]
        raise ValueError(f"Cycle detected in definition references; cannot topologically sort: {remaining}")

    return ordered


if __name__ == "__main__":
    serialize()
