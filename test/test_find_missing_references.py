from collections.abc import Sequence
from pathlib import Path

from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.find_missing_references import Report
from definit_db.find_missing_references import Status
from definit_db.find_missing_references import build_list
from definit_db.find_missing_references import build_report
from definit_db.find_missing_references import canonical
from definit_db.find_missing_references import check
from definit_db.find_missing_references import everyday_words
from definit_db.find_missing_references import find_missing_references
from definit_db.find_missing_references import forms
from definit_db.find_missing_references import main
from definit_db.find_missing_references import plain_mentions


def _definition(
    name: str,
    content: str,
    aliases: tuple[str, ...] = (),
    field: str = "mathematics",
    declared_forms: Sequence[str] = (),
    declared_plain_mentions: Sequence[str] = (),
) -> Definition:
    """A definition that declares ``forms`` and ``plain_mentions`` like the modules of the database.

    The modules declare them as class attributes; they are set on the instance here so that no subclass of
    ``Definition`` outside the database exists (``test_index`` collects them).
    """
    definition = Definition(
        key=DefinitionKey(name=name, field=field),
        content=content,
        aliases=aliases,
    )
    definition.forms = tuple(declared_forms)
    definition.plain_mentions = tuple(declared_plain_mentions)
    return definition


def _checked(definitions: list[Definition]) -> list[str]:
    """``check`` with the words of the definitions as everyday words: only the other rules can speak."""
    return check(definitions, everyday_words(definitions))


def _found(definitions: list[Definition]) -> list[tuple[str, str, str]]:
    """Source, candidates and wording of every finding, in the order they were found."""
    return [
        (finding.source.uid, " | ".join(key.uid for key in finding.candidates), finding.wording)
        for finding in find_missing_references(definitions=definitions).findings
    ]


def test_canonical_ignores_case_and_the_kind_of_separator() -> None:
    assert canonical("Hash Map") == canonical("hash-map") == canonical("hash_map") == canonical("hash map")
    assert canonical("Kahn’s algorithm") == canonical("Kahn's algorithm")
    # The second key joins the words: "hashmap" is "hash map".
    assert canonical("hash map")[1] == canonical("hashmap")[1]
    assert canonical("hash map")[0] != canonical("hashmap")[0]
    assert canonical("hash, map")[0] != canonical("hashmap")[0]


def test_canonical_keeps_the_case_of_an_acronym() -> None:
    assert canonical("AND") != canonical("and")
    assert canonical("LLM") != canonical("llm")
    # A single capital letter is not an acronym: "Big O" is "big O".
    assert canonical("Big O notation") == canonical("big O notation")


def test_declarations_are_read_from_the_definition() -> None:
    definition = _definition(
        name="sorting", content="", declared_forms=("sorted",), declared_plain_mentions=("ordering",)
    )
    assert forms(definition) == ("sorted",)
    assert plain_mentions(definition) == ("ordering",)
    bare = Definition(key=DefinitionKey(name="merge", field="mathematics"), content="")
    assert forms(bare) == ()
    assert plain_mentions(bare) == ()


def test_linked_mention_is_not_a_missing_reference() -> None:
    definitions = [
        _definition(name="queue", content="A queue holds [elements](mathematics/element)."),
        _definition(name="element", content="An element is an item.", declared_forms=("elements",)),
    ]
    assert _found(definitions=definitions) == []


def test_unlinked_wording_is_reported_with_its_source() -> None:
    definitions = [
        _definition(name="queue", content="A queue holds Elements in order."),
        _definition(name="element", content="An element is an item.", declared_forms=("elements",)),
    ]
    report = find_missing_references(definitions=definitions)
    assert _found(definitions=definitions) == [("mathematics/queue", "mathematics/element", "Elements")]
    assert report.findings[0].status is Status.MISSING
    assert report.findings[0].snippet == "A queue holds Elements in order."


def test_only_declared_forms_are_searched() -> None:
    # Nothing is derived: a plural that the module does not declare is not a mention.
    definitions = [
        _definition(name="queue", content="A queue holds elements."),
        _definition(name="element", content="An element is an item."),
    ]
    assert _found(definitions=definitions) == []


def test_declared_plain_mention_is_not_reported() -> None:
    definitions = [
        _definition(name="matrix", content="A rectangular arrangement of numbers."),
        _definition(name="permutation", content="", aliases=("arrangement",)),
    ]
    assert _found(definitions=definitions) == [("mathematics/matrix", "mathematics/permutation", "arrangement")]
    definitions[0] = _definition(
        name="matrix", content="A rectangular arrangement of numbers.", declared_plain_mentions=("arrangement",)
    )
    assert _found(definitions=definitions) == []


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


def test_word_inside_a_declared_form_of_the_referenced_definition_is_not_reported() -> None:
    # "edge" is a phrase of edge and part of "directed edge", a form of edge.
    definitions = [
        _definition(name="graph", content="Every [directed edge](mathematics/edge) has a direction."),
        _definition(name="edge", content="An edge joins nodes.", declared_forms=("directed edge",)),
        _definition(name="directed_graph", content="", declared_forms=("directed",)),
    ]
    assert _found(definitions=definitions) == []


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


def test_word_boundaries_and_joined_words() -> None:
    definitions = [
        _definition(name="cache", content="Offset the settings; a hashmap; a hash, table."),
        _definition(name="hash_table", content="", aliases=("hash map",)),
        _definition(name="set", content="A set has no order.", declared_forms=("sets",)),
    ]
    # "settings" is not "set", "hashmap" is "hash map", and "hash, table" is neither.
    assert _found(definitions=definitions) == [("mathematics/cache", "mathematics/hash_table", "hashmap")]


def test_an_acronym_is_not_the_word_it_spells() -> None:
    definitions = [
        _definition(name="logic_gate", content="The AND gate and the OR gate."),
        _definition(name="conjunction", content="", aliases=("AND",)),
        _definition(name="disjunction", content="", aliases=("OR",)),
    ]
    assert _found(definitions=definitions) == [
        ("mathematics/logic_gate", "mathematics/conjunction", "AND"),
        ("mathematics/logic_gate", "mathematics/disjunction", "OR"),
    ]


def _tree_definitions() -> list[Definition]:
    return [
        _definition(name="tree", content="A tree has a root and one parent per node. It uses arrays."),
        _definition(name="root", content="The root of a [tree](mathematics/tree) is the top node."),
        _definition(name="parent", content="The parent of a node is closer to the [root](mathematics/root)."),
        _definition(
            name="array", content="An array indexes elements.", field="computer_science", declared_forms=("arrays",)
        ),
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
    monkeypatch.setattr("definit_db.find_missing_references.EVERYDAY_WORDS", everyday_words(_tree_definitions()))
    assert main(argv=["--format", "list", "--output", str(output)]) == 0
    assert (
        output.read_text(encoding="utf-8").splitlines()
        == build_list(report=find_missing_references(definitions=_tree_definitions())).splitlines()
    )


def test_main_prints_the_problems_of_the_declarations_first(tmp_path: Path, monkeypatch) -> None:
    broken = [
        _definition(name="sorting", content="It [sorts](mathematics/sorting) a list."),
        _definition(name="list", content="A list keeps [items](mathematics/item)."),
    ]
    monkeypatch.setattr("definit_db.find_missing_references.load_definitions", lambda: broken)
    output = tmp_path / "report.txt"
    assert main(argv=["--output", str(output)]) == 0
    text = output.read_text(encoding="utf-8")
    assert text.startswith("# Problems in the declarations\n")
    assert "- mathematics/sorting: the reference [sorts](mathematics/sorting) uses a phrase that is neither" in text
    assert "- mathematics/list: the reference [items](mathematics/item) points to an unknown definition" in text


def test_check_is_empty_when_the_rules_hold() -> None:
    definitions = [
        _definition(name="sorting", content="[Sorted](mathematics/sorting) output.", declared_forms=("sorted",)),
        _definition(name="cache", content="It saves [time](mathematics/time_complexity) and keeps a lookup."),
        _definition(name="time_complexity", content="The time an algorithm needs."),
    ]
    assert _checked(definitions) == []


def test_check_reports_an_undeclared_mention_once() -> None:
    definitions = [
        _definition(name="matrix", content="An arrangement of numbers."),
        _definition(name="permutation", content="", aliases=("arrangement",)),
    ]
    assert _checked(definitions) == [
        "mathematics/matrix: 'arrangement' names mathematics/permutation: add the reference, or declare it in"
        " plain_mentions"
    ]


def test_check_reports_a_phrase_that_is_both_a_form_and_an_everyday_word() -> None:
    definitions = [_definition(name="efficiency", content="", declared_forms=("time",))]
    assert check(definitions, ("time",)) == [
        "mathematics/efficiency: 'time' is a phrase of the definition and an everyday word"
    ]


def test_check_reports_a_form_that_repeats_a_phrase_of_the_definition() -> None:
    definitions = [_definition(name="element", content="", aliases=("item",), declared_forms=("element",))]
    assert _checked(definitions) == ["mathematics/element: the form 'element' repeats a phrase of the definition"]


def test_check_reports_a_reference_whose_phrase_is_not_a_phrase_of_its_definition() -> None:
    neither = "uses a phrase that is neither a phrase of that definition nor an everyday word"
    definitions = [
        _definition(name="quick_sort", content="It [sorts](mathematics/sorting) a list."),
        _definition(name="merge_sort", content="It orders a list."),
        _definition(name="sorting", content="Sorted output."),
    ]
    # Nothing is declared: "sorts" is no wording of sorting, and "sorted" and "orders" are ordinary words.
    assert check(definitions, ("it", "list", "orders", "output", "sorted")) == [
        f"mathematics/quick_sort: the reference [sorts](mathematics/sorting) {neither}"
    ]

    # Declared as forms of sorting, the wordings are phrases of it: the reference is sound, and the
    # plain mention is now a missing reference.
    definitions[2] = _definition(name="sorting", content="Sorted output.", declared_forms=("sorts", "orders"))
    assert check(definitions, ("it", "list", "output", "sorted")) == [
        "mathematics/merge_sort: 'orders' names mathematics/sorting: add the reference, or declare it in plain_mentions"
    ]


def test_check_reports_a_plain_mention_that_is_not_used() -> None:
    definitions = [
        _definition(name="matrix", content="Numbers in rows.", declared_plain_mentions=("ordering",)),
        _definition(name="permutation", content="", aliases=("arrangement", "ordering")),
    ]
    assert _checked(definitions) == [
        "mathematics/matrix: 'ordering' is declared a plain mention, but the content has no unlinked mention of it"
    ]


def test_check_lets_a_reference_use_an_everyday_word_as_shorthand() -> None:
    definitions = [
        _definition(name="cache", content="It saves [time](mathematics/time_complexity)."),
        _definition(name="time_complexity", content="The time an algorithm needs."),
    ]
    assert _checked(definitions) == []


def test_everyday_words_are_the_words_no_definition_declares() -> None:
    definitions = [
        _definition(
            name="binary_search",
            content="It [searches](mathematics/binary_search) a sorted list: `x_1`, 42, 2^n.",
            declared_forms=("searches",),
        ),
        _definition(name="list", content="Lists keep items.", field="computer_science"),
        _definition(name="AND", content="AND is true when a and b are true.", aliases=("XOR",)),
    ]
    # Words of the contents (inline code left out) and of the names, aliases and forms; a phrase of a
    # definition that is one word is left out, however it is capitalised ("searches", "list", "xor").
    # An acronym keeps its case: "and" stays an everyday word because the content also writes it in small
    # letters, "xor" does not.
    assert everyday_words(definitions) == (
        "and",
        "are",
        "binary",
        "is",
        "it",
        "items",
        "keep",
        "lists",
        "search",
        "sorted",
        "true",
        "when",
    )


def test_check_reports_a_word_that_is_in_no_list() -> None:
    definitions = [_definition(name="widget", content="A frobnicator twirls Widgets twice.")]
    unlisted = "is a new word that is neither a phrase of a definition nor an everyday word"
    assert check(definitions, ("a", "twice")) == [
        "mathematics/widget: 'frobnicator' " + unlisted,
        "mathematics/widget: 'twirls' " + unlisted,
        "mathematics/widget: 'widgets' " + unlisted,
    ]
    assert check(definitions, ("a", "frobnicator", "twirls", "widgets", "twice")) == []


def test_numbers_single_letters_and_identifiers_are_not_words() -> None:
    definitions = [_definition(name="formula", content="In O(n): 2^n, a₁, a_out and bisect_left(5).")]
    assert check(definitions, ("in", "and")) == []


def test_words_of_a_reference_of_inline_code_and_of_a_declared_phrase_are_not_required() -> None:
    definitions = [
        _definition(
            name="cache",
            content="It [saves](mathematics/caching) `slots` for [sorted](mathematics/sorting) lists.",
        ),
        _definition(name="caching", content=""),
        _definition(name="sorting", content="", declared_forms=("sorted",)),
    ]
    assert check(definitions, ("it", "saves", "for", "lists")) == []
    # The wording of a reference is still a phrase of its definition or an everyday word.
    assert check(definitions, ("it", "for", "lists")) == [
        "mathematics/cache: the reference [saves](mathematics/caching) uses a phrase that is neither a phrase"
        " of that definition nor an everyday word"
    ]
