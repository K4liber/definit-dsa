from definit_db.data.field.index import get_index
from definit_db.data.group import get_groups
from definit_db.find_missing_references import transitive_references


def test_groups_cover_all_definitions_with_references() -> None:
    references = transitive_references(list(get_index().values()))
    explicit = {definition.key.uid for group in get_groups() for definition in group.definitions}
    assert explicit <= references.keys()
    covered = explicit.union(*(references[uid] for uid in explicit))
    assert covered == references.keys(), f"Unreachable definitions: {sorted(references.keys() - covered)}"


def test_groups_content() -> None:
    groups = {group.name: {d.key.uid for d in group.definitions} for group in get_groups()}

    assert set(groups) == {"Data Structures and Algorithms", "LLM-based systems"}
    dsa = groups["Data Structures and Algorithms"]
    assert {"computer_science/stack", "computer_science/queue"} <= dsa
    assert len(groups["LLM-based systems"]) == 108
    references = transitive_references(list(get_index().values()))
    assert len(dsa) < len(dsa.union(*(references[uid] for uid in dsa))) == 408
