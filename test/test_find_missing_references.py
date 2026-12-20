import re
from pathlib import Path

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.find_missing_references import Report
from definit_db.find_missing_references import Status
from definit_db.find_missing_references import build_list
from definit_db.find_missing_references import build_report
from definit_db.find_missing_references import find_missing_references
from definit_db.find_missing_references import form_pattern
from definit_db.find_missing_references import load_definitions
from definit_db.find_missing_references import main
from definit_db.find_missing_references import plural_forms
from definit_db.find_missing_references import word_forms


def _definition(
    name: str,
    content: str,
    aliases: tuple[str, ...] = (),
    field: str = "mathematics",
) -> Definition:
    return Definition(
        key=DefinitionKey(name=name, field=field),
        content=content,
        aliases=aliases,
    )


def _found(definitions: list[Definition]) -> list[tuple[str, str, str]]:
    """Source, candidates and wording of every finding, in the order they were found."""
    return [
        (finding.source.uid, " | ".join(key.uid for key in finding.candidates), finding.wording)
        for finding in find_missing_references(definitions=definitions).findings
    ]


def test_plural_forms_regular_and_irregular() -> None:
    assert plural_forms("element") == {"elements"}
    assert plural_forms("box") == {"boxes"}
    assert plural_forms("copy") == {"copies"}
    assert {"indices", "indexes"} <= plural_forms("index")
    assert "children" in plural_forms("child")
    assert "vertices" in plural_forms("vertex")


def test_word_forms_singular_and_plural() -> None:
    assert word_forms("element") == ("elements", "element")
    assert word_forms("class") == ("classes", "class")
    assert "indices" in word_forms("index")
    # A plural name or alias also matches its singular.
    assert "event" in word_forms("events")


def test_form_pattern_matches_equivalent_wordings() -> None:
    for wording in ("first in first out", "First-In-First-Out", "first_in_first_out", "FIRST IN FIRST OUT"):
        assert re.fullmatch(form_pattern("first in first out"), wording), wording
    assert re.fullmatch(form_pattern("hash map"), "hashmap")
    assert re.fullmatch(form_pattern("Kahn's algorithm"), "Kahn’s algorithm")
    assert re.fullmatch(form_pattern("element"), "Elements")
    assert re.fullmatch(form_pattern("index"), "indices")


def test_form_pattern_keeps_acronym_case_and_punctuation() -> None:
    assert re.fullmatch(form_pattern("AND"), "AND")
    assert not re.fullmatch(form_pattern("AND"), "and")
    assert re.fullmatch(form_pattern("LLM"), "LLMs")
    assert not re.fullmatch(form_pattern("LLM"), "llm")
    assert re.fullmatch(form_pattern("O(log n)"), "O(log n)")
    assert re.fullmatch(form_pattern("A*"), "A*")
    assert re.fullmatch(form_pattern("D&C"), "D&C")
    assert not re.fullmatch(form_pattern("D&C"), "D and C")


def test_form_pattern_needs_word_boundaries() -> None:
    content = "offset the settings, a set of sets, pre_set"
    assert [match.group() for match in re.finditer(form_pattern("set"), content)] == ["set", "sets"]


def test_linked_mention_is_not_a_missing_reference() -> None:
    definitions = [
        _definition(name="queue", content="A queue holds [elements](mathematics/element)."),
        _definition(name="element", content="An element is an item."),
    ]
    assert _found(definitions=definitions) == []


def test_unlinked_wording_is_reported_with_its_source() -> None:
    definitions = [
        _definition(name="queue", content="A queue holds Elements in order."),
        _definition(name="element", content="An element is an item."),
    ]
    report = find_missing_references(definitions=definitions)
    assert _found(definitions=definitions) == [("mathematics/queue", "mathematics/element", "Elements")]
    assert report.findings[0].status is Status.MISSING
    assert report.findings[0].snippet == "A queue holds Elements in order."


def test_mention_inside_a_reference_to_another_definition_is_reported() -> None:
    definitions = [
        _definition(name="mantissa", content="It stores the [number of bits](mathematics/bit)."),
        _definition(name="bit", content="A bit is 0 or 1."),
        _definition(name="number", content="A number counts."),
    ]
    assert _found(definitions=definitions) == [("mathematics/mantissa", "mathematics/number", "number")]


def test_inline_code_own_name_and_part_of_longer_name_are_not_reported() -> None:
    definitions = [
        _definition(
            name="language_model",
            content="A language model predicts the next [token](mathematics/token) in `model.py`.",
        ),
        _definition(name="machine_learning_model", content="", aliases=("model",)),
        _definition(name="token", content="A token is a piece of text."),
    ]
    assert _found(definitions=definitions) == []


def test_longer_wording_of_the_same_definition_is_reported_once() -> None:
    definitions = [
        _definition(name="agent", content="It uses a machine learning model."),
        _definition(name="machine_learning_model", content="", aliases=("model",)),
    ]
    assert _found(definitions=definitions) == [
        ("mathematics/agent", "mathematics/machine_learning_model", "machine learning model")
    ]


def test_own_alias_is_not_a_mention_of_another_definition() -> None:
    definitions = [
        _definition(
            name="priority_queue",
            content="A priority queue, also called a heap, serves the largest element first.",
            aliases=("heap",),
        ),
        _definition(name="heap", content="A heap is a tree."),
        _definition(name="element", content="An element is an item."),
    ]
    assert _found(definitions=definitions) == [("mathematics/priority_queue", "mathematics/element", "element")]


def test_wording_running_over_a_reference_only_hides_shorter_wordings() -> None:
    # "Fibonacci sequence" is spread over a reference and plain text: it is not a mention
    # of "sequence", and it is linked to fibonacci by the reference.
    definitions = [
        _definition(name="term", content="The [Fibonacci](mathematics/fibonacci) sequence starts with 0."),
        _definition(name="fibonacci", content="", aliases=("fibonacci sequence",)),
        _definition(name="sequence", content="A sequence has an order."),
    ]
    assert _found(definitions=definitions) == []


def test_reference_to_another_definition_resolves_the_wording() -> None:
    # "rotation" names two definitions: a reference to one of them is not a missing
    # reference to the other, and a word inside a referenced name is not a mention.
    definitions = [
        _definition(
            name="avl_tree",
            content="The tree performs a [rotation](mathematics/tree_rotation) on a [greedy algorithm](mathematics/greedy_algorithm).",
        ),
        _definition(name="rotation", content="A rotation turns an object."),
        _definition(name="tree_rotation", content="A tree rotation moves a node down."),
        _definition(name="greedy_algorithm", content="A greedy algorithm chooses locally."),
        _definition(name="algorithm", content="An algorithm is a finite sequence of steps."),
    ]
    assert _found(definitions=definitions) == []


def test_word_inside_a_reference_phrase_that_is_no_name_is_reported() -> None:
    definitions = [
        _definition(name="mantissa", content="It stores the [number of bits](mathematics/bit) of a mantissa."),
        _definition(name="bit", content="A bit is 0 or 1."),
        _definition(name="number", content="A number counts."),
    ]
    assert _found(definitions=definitions) == [("mathematics/mantissa", "mathematics/number", "number")]


def test_wording_that_names_several_definitions_is_one_finding() -> None:
    definitions = [
        _definition(name="map", content="It stores a set per key.", field="computer_science"),
        _definition(name="set", content="A set has no order."),
        _definition(name="set", content="A set stores distinct elements.", field="computer_science"),
    ]
    assert _found(definitions=definitions) == [
        ("computer_science/map", "mathematics/set | computer_science/set", "set")
    ]

    # Linked to one of them, the wording is a reference.
    definitions[0] = _definition(
        name="map", content="It stores a [set](computer_science/set) per key.", field="computer_science"
    )
    assert _found(definitions=definitions) == []


def _tree_definitions() -> list[Definition]:
    return [
        _definition(name="tree", content="A tree has a root and one parent per node. It uses arrays."),
        _definition(name="root", content="The root of a [tree](mathematics/tree) is the top node."),
        _definition(name="parent", content="The parent of a node is closer to the [root](mathematics/root)."),
        _definition(name="array", content="An array indexes elements.", field="computer_science"),
        _definition(name="agent", content="It uses a machine learning model."),
        _definition(name="machine_learning_model", content="", aliases=("model",)),
    ]


def test_mention_of_a_higher_level_definition_and_of_another_field() -> None:
    report = find_missing_references(definitions=_tree_definitions())
    assert [(finding.wording, finding.status) for finding in report.findings] == [
        ("root", Status.CYCLE),
        ("parent", Status.CYCLE),
        ("arrays", Status.MISSING),
        ("machine learning model", Status.MISSING),
    ]
    assert [finding.wording for finding in report.with_status(Status.CYCLE)] == ["root", "parent"]


def test_field_of_the_referenced_definition_plays_no_role() -> None:
    # A mathematics definition may reference a computer_science one like any other.
    definitions = [
        _definition(name="binary_search_tree", content="Each key is compared with the key of the node."),
        _definition(name="key", content="A key identifies an item.", field="computer_science"),
    ]
    assert _found(definitions=definitions) == [
        ("mathematics/binary_search_tree", "computer_science/key", "key"),
        ("mathematics/binary_search_tree", "computer_science/key", "key"),
    ]
    definitions[0] = _definition(
        name="binary_search_tree",
        content="Each [key](computer_science/key) is compared with the [key](computer_science/key) of the node.",
    )
    assert _found(definitions=definitions) == []


def test_build_report_lists_the_findings_in_two_parts() -> None:
    report = find_missing_references(definitions=_tree_definitions())
    text = build_report(report=report)
    flat = " ".join(text.split())
    assert text.startswith("# Missing references report\n")
    assert "6 definitions scanned, 4 mentions" in flat
    assert "2 missing references and 2 that would create a cycle." in flat
    assert "The field of a definition plays no role." in flat
    assert "## Missing references (2)" in text
    assert '- mathematics/tree -> computer_science/array ("arrays")' in text
    assert '- mathematics/agent -> mathematics/machine_learning_model ("machine learning model")' in text
    assert "  - It uses a machine learning model." in text
    assert "## Mentions that would create a cycle (redefine a definition before adding them) (2)" in text
    assert '- mathematics/tree -> mathematics/root ("root")' in text
    assert "computer_science definition inside a mathematics" not in text

    linkable = build_report(report=report, linkable_only=True)
    assert "## Missing references (2)" in linkable
    assert "redefine a definition before adding them" not in linkable
    assert "computer_science/array" in linkable


def test_build_report_without_findings() -> None:
    report = Report(definition_count=1, findings=())
    text = build_report(report=report)
    assert "1 definitions scanned, 0 mentions" in " ".join(text.split())
    assert "## Missing references (0)\n\nNone." in text
    assert "## Mentions that would create a cycle (redefine a definition before adding them) (0)\n\nNone." in text
    assert build_list(report=report) == ""


def test_build_list_is_one_line_per_missing_reference() -> None:
    report = find_missing_references(definitions=_tree_definitions())
    assert build_list(report=report).splitlines() == [
        "mathematics/tree -> mathematics/root",
        "mathematics/tree -> mathematics/parent",
        "mathematics/tree -> computer_science/array",
        "mathematics/agent -> mathematics/machine_learning_model",
    ]
    assert build_list(report=report, linkable_only=True).splitlines() == [
        "mathematics/tree -> computer_science/array",
        "mathematics/agent -> mathematics/machine_learning_model",
    ]


def test_main_writes_the_report_to_a_file(tmp_path: Path, monkeypatch) -> None:
    output = tmp_path / "missing" / "report.txt"
    monkeypatch.setattr("definit_db.find_missing_references.load_definitions", lambda: _tree_definitions())
    assert main(argv=["--format", "list", "--output", str(output)]) == 0
    assert (
        output.read_text(encoding="utf-8").splitlines()
        == build_list(report=find_missing_references(definitions=_tree_definitions())).splitlines()
    )


def test_database_findings_are_unlinked_wordings() -> None:
    definitions = load_definitions()
    sources = {definition.key.uid: definition for definition in definitions}
    report = find_missing_references(definitions=definitions)

    assert report.definition_count == len(definitions) > 0
    assert report.findings
    for finding in report.findings:
        content = sources[finding.source.uid].content
        assert " ".join(content[finding.start : finding.end].split()) == finding.wording
        candidates = {key.uid for key in finding.candidates}
        for match in re.finditer(r"\[[^\]]*\]\(([^)]*)\)", content):
            inside = match.start() <= finding.start and finding.end <= match.end()
            assert not (inside and match.group(1) in candidates)
