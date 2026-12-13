from collections import Counter

from definit_db.data.field import FieldName
from definit_db.data.field.index import get_index
from definit_db.data.group import get_groups


def test_groups_partition_all_definitions() -> None:
    """Every indexed definition belongs to exactly one group, and no group contains an unknown definition."""
    all_definition_keys = {definition_key for field in FieldName for definition_key in get_index(field)}
    group_memberships = Counter(definition.key for group in get_groups() for definition in group.definitions)

    assert set(group_memberships) == all_definition_keys
    assert all(count == 1 for count in group_memberships.values())


def test_groups_content() -> None:
    """Definitions of the "artificial_intelligence" category form the "LLM-based systems" group only."""
    groups = {group.name: group for group in get_groups()}

    assert set(groups) == {"Data Structures and Algorithms", "LLM-based systems"}
    assert len(groups["Data Structures and Algorithms"].definitions) == 380
    assert len(groups["LLM-based systems"].definitions) == 108
