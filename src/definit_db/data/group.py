from definit.definition.definition_group import DefinitionGroup

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science import computer_science_index
from definit_db.data.field.computer_science.definitions.artificial_intelligence.index import (
    artificial_intelligence_index,
)
from definit_db.data.field.mathematics import mathematics_index

LLM_BASED_SYSTEMS = DefinitionGroup(
    name="LLM-based systems",
    definitions=artificial_intelligence_index,
)

# "Data Structures and Algorithms" covers every definition that does not belong to the "LLM-based systems" group.
DATA_STRUCTURES_AND_ALGORITHMS = DefinitionGroup(
    name="Data Structures and Algorithms",
    definitions=[
        definition
        for definition in (*mathematics_index, *computer_science_index)
        if definition not in LLM_BASED_SYSTEMS.definitions
    ],
)

_GROUPS = [DATA_STRUCTURES_AND_ALGORITHMS, LLM_BASED_SYSTEMS]

_FIELD_NAMES = [FieldName.MATHEMATICS, FieldName.COMPUTER_SCIENCE]
assert {field for field in _FIELD_NAMES} == {
    definition.key.field for group in _GROUPS for definition in group.definitions
}


def get_groups() -> list[DefinitionGroup]:
    return _GROUPS
