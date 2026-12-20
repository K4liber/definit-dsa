from definit.definition.definition import Definition
from definit.definition.definition_key import DefinitionKey

from definit_db.data.field import FieldName
from definit_db.data.field.computer_science.definitions.data_structure.collection.list.list import LIST
from definit_db.data.field.computer_science.definitions.fundamental.data_type import DATA_TYPE
from definit_db.data.field.computer_science.definitions.fundamental.storage import STORAGE
from definit_db.data.field.mathematics.definitions.fundamental.index import INDEX
from definit_db.data.field.mathematics.definitions.fundamental.item import ITEM


class _Array(Definition):
    forms = ("arrays", "vectors")

    def _get_content(self) -> str:
        return f"""
Array is a {LIST.key.get_reference(phrase="list")} of {ITEM.key.get_reference(phrase="elements")} of the same 
{DATA_TYPE.key.get_reference(phrase="type")}, {STORAGE.key.get_reference(phrase="stored")} contiguously so that each 
{ITEM.key.get_reference(phrase="element")} can be accessed directly by its {INDEX.key.get_reference(phrase="index")}.

---

For example, an array holding the scores [72, 85, 90, 91] {STORAGE.key.get_reference(phrase="stores")} them in one contiguous block where the value at
{INDEX.key.get_reference(phrase="index")} 0 is 72, at {INDEX.key.get_reference(phrase="index")} 1 is 85, and so on.
Reading or replacing the value at a given {INDEX.key.get_reference(phrase="index")} takes the same time no matter where
it sits, because the {INDEX.key.get_reference(phrase="index")} directly determines the
{ITEM.key.get_reference(phrase="element")}'s position.
"""


ARRAY = _Array(
    key=DefinitionKey(
        name="array",
        field=FieldName.COMPUTER_SCIENCE,
    ),
    aliases=("vector",),
)
